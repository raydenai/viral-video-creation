#!/bin/bash
set -e
cd /Users/sezars/projects/agency-ai-system/projects/viral-video-creation/clients/mercilessnature/2026-05/dragons-hunt-part-1/audio

# ─── 30s bardic medieval music bed for Dragon's Hunt ─────────────
# Beats:
#  0-5s  (Shot 1, chase):   tense low strings, building dread
#  5-10s (Shot 2, dragon):  BIG taiko + brass stab on dragon reveal
#  10-15s (Shot 3, caught): sustained minor chord, building tension
#  15-20s (Shot 4, roar):   second taiko crash on roar
#  20-25s (Shot 5, swallow):IMPACT at 20s, near-silence after
#  25-30s (Shot 6, glow):   soft melodic resolve with sword chime

# Sub-bass drone D2 = 73.42 Hz, 30s
ffmpeg -y -loglevel error -f lavfi -t 30 \
  -i "sine=f=73.42:sample_rate=48000" \
  -af "volume=0.30,afade=t=in:d=2,afade=t=out:st=27:d=3" \
  sub-bass.wav

# D minor chord drone (D3=146.83 + F3=174.61 + A3=220.0) - tense, 0-20s
ffmpeg -y -loglevel error -f lavfi -t 20 \
  -i "aevalsrc='0.4*sin(2*PI*146.83*t)+0.25*sin(2*PI*293.66*t)+0.18*sin(2*PI*440.0*t)+0.4*sin(2*PI*174.61*t)+0.25*sin(2*PI*349.23*t)+0.4*sin(2*PI*220.0*t)+0.25*sin(2*PI*440.0*t)':sample_rate=48000" \
  -af "lowpass=f=3500,volume=0.16,afade=t=in:d=2" \
  dmin-chord.wav

# B♭ major chord resolution (B♭2=116.54 + D3=146.83 + F3=174.61) - lifting, 25-30s
ffmpeg -y -loglevel error -f lavfi -t 5 \
  -i "aevalsrc='0.45*sin(2*PI*116.54*t)+0.25*sin(2*PI*233.08*t)+0.45*sin(2*PI*146.83*t)+0.25*sin(2*PI*293.66*t)+0.45*sin(2*PI*174.61*t)+0.25*sin(2*PI*349.23*t)':sample_rate=48000" \
  -af "lowpass=f=3000,volume=0.20,afade=t=in:d=1.5,afade=t=out:st=3.5:d=1.5" \
  bbmaj-resolve.wav

# Taiko drum hit (60Hz sine + sharp envelope)
ffmpeg -y -loglevel error -f lavfi -t 1.5 \
  -i "sine=f=60:sample_rate=48000" \
  -af "volume='1.0*exp(-t*3)':eval=frame,lowpass=f=200,volume=0.65" \
  taiko-hit.wav

# Cymbal/crash swell (filtered white noise burst)
ffmpeg -y -loglevel error -f lavfi -t 2 \
  -i "anoisesrc=color=white:duration=2:sample_rate=48000" \
  -af "highpass=f=4000,volume='0.4*exp(-(t-0.1)*4)':eval=frame,volume=0.5" \
  cymbal-crash.wav

# Sword chime (FM bell, A5=880Hz + harmonics)
ffmpeg -y -loglevel error -f lavfi -t 3 \
  -i "aevalsrc='0.4*sin(2*PI*880*t)*exp(-t*2)+0.2*sin(2*PI*1760*t)*exp(-t*3)+0.15*sin(2*PI*2640*t)*exp(-t*4)':sample_rate=48000" \
  -af "volume=0.45,aecho=0.6:0.5:120:0.4" \
  sword-chime.wav

# ─── Compose 30s ─────────────────────────────
ffmpeg -y -loglevel error \
  -i sub-bass.wav \
  -i dmin-chord.wav \
  -i bbmaj-resolve.wav \
  -i taiko-hit.wav \
  -i taiko-hit.wav \
  -i taiko-hit.wav \
  -i cymbal-crash.wav \
  -i sword-chime.wav \
  -filter_complex "
    [0]volume=1.0[sub];
    [1]adelay=0|0,volume=1.0[dmin];
    [2]adelay=25000|25000,volume=1.0[bb];
    [3]adelay=5000|5000,volume=1.0[t1];
    [4]adelay=15000|15000,volume=1.0[t2];
    [5]adelay=20000|20000,volume=1.25[t3];
    [6]adelay=20000|20000,volume=1.0[crash];
    [7]adelay=27000|27000,volume=0.8[chime];
    [sub][dmin][bb][t1][t2][t3][crash][chime]
      amix=inputs=8:normalize=0:dropout_transition=0,
      aecho=0.7:0.5:80:0.32,
      lowpass=f=8500,
      volume=0.85,
      aformat=channel_layouts=stereo
  " -ar 48000 -ac 2 music.wav

# Generate a soft rain ambient bed (filtered pink noise)
ffmpeg -y -loglevel error -f lavfi -t 30 \
  -i "anoisesrc=color=pink:duration=30:sample_rate=48000" \
  -af "lowpass=f=2500,highpass=f=200,volume=0.20,afade=t=in:d=1,afade=t=out:st=28:d=2" \
  rain.wav

dur=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 music.wav)
echo "music.wav: ${dur}s"
ls -la *.wav