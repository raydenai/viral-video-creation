#!/bin/bash
set -e
cd /Users/sezars/projects/agency-ai-system/projects/viral-video-creation/clients/bitnaly-song/audio

# ─── 35s INSPIRATIONAL TRANSFORMATION SCORE ───────────────
# Arc:
#  0-4s   (Beat 1, BEFORE):     quiet, contemplative — anticipatory minor
#  4-5.5s (Beat 2, hook):       tempo-shift sting, the call to action
#  5.5-13s (Beat 3, process):   percussion driving, building energy in major
#  13-18s (Beat 4, REVEAL):     BIG HIT at 13s + triumphant chord
#  18-26s (Beat 5, details):    warmth, melodic plucks, hopeful
#  26-31s (Beat 6, inspire):    PEAK emotional resolution — sustained major
#  31-35s (Beat 7, CTA):        soft outro with final chime

# Sub-bass A2 = 110 Hz, full 35s, ducked in early beats, swells at reveal
ffmpeg -y -loglevel error -f lavfi -t 35 \
  -i "sine=f=110:sample_rate=48000" \
  -af "volume='0.10+0.15*if(gte(t,13),1,0)':eval=frame,afade=t=in:d=2,afade=t=out:st=32:d=3" \
  v2-sub-bass.wav

# A minor (A3 + C4 + E4) - opening contemplation, 0-5.5s
ffmpeg -y -loglevel error -f lavfi -t 6 \
  -i "aevalsrc='0.4*sin(2*PI*220.0*t)+0.22*sin(2*PI*440.0*t)+0.4*sin(2*PI*261.63*t)+0.22*sin(2*PI*523.25*t)+0.4*sin(2*PI*329.63*t)+0.22*sin(2*PI*659.25*t)':sample_rate=48000" \
  -af "lowpass=f=3000,volume=0.16,afade=t=in:d=2,afade=t=out:st=4.5:d=1.5" \
  v2-amin-pad.wav

# F major (F3 + A3 + C4) - process montage, 5.5-13s — driving + hopeful
ffmpeg -y -loglevel error -f lavfi -t 7.5 \
  -i "aevalsrc='0.4*sin(2*PI*174.61*t)+0.22*sin(2*PI*349.23*t)+0.4*sin(2*PI*220.0*t)+0.22*sin(2*PI*440.0*t)+0.4*sin(2*PI*261.63*t)+0.22*sin(2*PI*523.25*t)':sample_rate=48000" \
  -af "lowpass=f=3800,volume=0.20,afade=t=in:d=1,afade=t=out:st=6:d=1.5" \
  v2-fmaj-pad.wav

# C major (C3 + E3 + G3) - reveal + details, 13-26s — triumphant + warm
ffmpeg -y -loglevel error -f lavfi -t 13 \
  -i "aevalsrc='0.45*sin(2*PI*130.81*t)+0.22*sin(2*PI*261.63*t)+0.45*sin(2*PI*164.81*t)+0.22*sin(2*PI*329.63*t)+0.45*sin(2*PI*196.0*t)+0.22*sin(2*PI*392.0*t)':sample_rate=48000" \
  -af "lowpass=f=4200,volume=0.22,afade=t=in:d=1.5,afade=t=out:st=11.5:d=1.5" \
  v2-cmaj-pad.wav

# G major (G3 + B3 + D4) - emotional peak, 26-35s
ffmpeg -y -loglevel error -f lavfi -t 9 \
  -i "aevalsrc='0.5*sin(2*PI*196.0*t)+0.22*sin(2*PI*392.0*t)+0.5*sin(2*PI*246.94*t)+0.22*sin(2*PI*493.88*t)+0.5*sin(2*PI*293.66*t)+0.22*sin(2*PI*587.33*t)':sample_rate=48000" \
  -af "lowpass=f=4500,volume=0.25,afade=t=in:d=1.5,afade=t=out:st=7:d=2" \
  v2-gmaj-pad.wav

# Kick drum (60Hz, sharp envelope) - process drive
ffmpeg -y -loglevel error -f lavfi -t 0.4 \
  -i "sine=f=60:sample_rate=48000" \
  -af "volume='1.0*exp(-t*8)':eval=frame,lowpass=f=180,volume=0.6" \
  v2-kick.wav

# Hi-hat (filtered white noise burst)
ffmpeg -y -loglevel error -f lavfi -t 0.15 \
  -i "anoisesrc=color=white:duration=0.15:sample_rate=48000" \
  -af "highpass=f=8000,volume='1.0*exp(-t*30)':eval=frame,volume=0.3" \
  v2-hat.wav

# Snare (mid-band noise + tone)
ffmpeg -y -loglevel error -f lavfi -t 0.25 \
  -i "anoisesrc=color=white:duration=0.25:sample_rate=48000" \
  -af "bandpass=f=2000:width_type=h:width=2000,volume='1.0*exp(-t*15)':eval=frame,volume=0.4" \
  v2-snare.wav

# Big reveal thump (low sine + crash)
ffmpeg -y -loglevel error -f lavfi -t 2.5 \
  -i "sine=f=55:sample_rate=48000" \
  -af "volume='1.0*exp(-t*1.8)':eval=frame,lowpass=f=180,volume=0.95" \
  v2-reveal-thump.wav

ffmpeg -y -loglevel error -f lavfi -t 3 \
  -i "anoisesrc=color=white:duration=3:sample_rate=48000" \
  -af "highpass=f=3500,volume='0.55*exp(-(t-0.05)*2)':eval=frame,volume=0.45" \
  v2-reveal-crash.wav

# Piano pluck for detail beats (FM bell A4)
ffmpeg -y -loglevel error -f lavfi -t 2.5 \
  -i "aevalsrc='0.4*sin(2*PI*440*t)*exp(-t*1.2)+0.22*sin(2*PI*880*t)*exp(-t*2)':sample_rate=48000" \
  -af "volume=0.45,aecho=0.5:0.4:120:0.35" \
  v2-pluck.wav

# Higher chime (C5) for the inspire peak
ffmpeg -y -loglevel error -f lavfi -t 3.5 \
  -i "aevalsrc='0.4*sin(2*PI*523.25*t)*exp(-t*1.0)+0.22*sin(2*PI*1046.5*t)*exp(-t*2.0)':sample_rate=48000" \
  -af "volume=0.5,aecho=0.6:0.5:150:0.4" \
  v2-chime-high.wav

# CTA chime (G5)
ffmpeg -y -loglevel error -f lavfi -t 3 \
  -i "aevalsrc='0.4*sin(2*PI*783.99*t)*exp(-t*1.5)+0.2*sin(2*PI*1567.98*t)*exp(-t*3)':sample_rate=48000" \
  -af "volume=0.45,aecho=0.6:0.5:150:0.4" \
  v2-chime-cta.wav

# Compose 35s
ffmpeg -y -loglevel error \
  -i v2-sub-bass.wav \
  -i v2-amin-pad.wav \
  -i v2-fmaj-pad.wav \
  -i v2-cmaj-pad.wav \
  -i v2-gmaj-pad.wav \
  -i v2-kick.wav -i v2-kick.wav -i v2-kick.wav -i v2-kick.wav -i v2-kick.wav -i v2-kick.wav -i v2-kick.wav -i v2-kick.wav \
  -i v2-snare.wav -i v2-snare.wav -i v2-snare.wav -i v2-snare.wav \
  -i v2-hat.wav -i v2-hat.wav -i v2-hat.wav -i v2-hat.wav -i v2-hat.wav -i v2-hat.wav -i v2-hat.wav -i v2-hat.wav \
  -i v2-reveal-thump.wav \
  -i v2-reveal-crash.wav \
  -i v2-pluck.wav -i v2-pluck.wav -i v2-pluck.wav -i v2-pluck.wav \
  -i v2-chime-high.wav \
  -i v2-chime-cta.wav \
  -filter_complex "
    [0]volume=1.0[sub];
    [1]adelay=0|0,volume=1.0[am];
    [2]adelay=5500|5500,volume=1.0[fm];
    [3]adelay=13000|13000,volume=1.0[cm];
    [4]adelay=26000|26000,volume=1.0[gm];
    [5]adelay=5800|5800[k1];
    [6]adelay=6800|6800[k2];
    [7]adelay=7800|7800[k3];
    [8]adelay=8800|8800[k4];
    [9]adelay=9800|9800[k5];
    [10]adelay=10800|10800[k6];
    [11]adelay=11800|11800[k7];
    [12]adelay=12500|12500[k8];
    [13]adelay=6300|6300[s1];
    [14]adelay=8300|8300[s2];
    [15]adelay=10300|10300[s3];
    [16]adelay=12300|12300[s4];
    [17]adelay=5800|5800[h1];
    [18]adelay=6300|6300[h2];
    [19]adelay=6800|6800[h3];
    [20]adelay=7300|7300[h4];
    [21]adelay=7800|7800[h5];
    [22]adelay=8300|8300[h6];
    [23]adelay=8800|8800[h7];
    [24]adelay=9300|9300[h8];
    [25]adelay=13000|13000,volume=1.0[rt];
    [26]adelay=13000|13000,volume=1.0[rc];
    [27]adelay=18500|18500,volume=0.8[p1];
    [28]adelay=20500|20500,volume=0.8[p2];
    [29]adelay=22500|22500,volume=0.8[p3];
    [30]adelay=24500|24500,volume=0.8[p4];
    [31]adelay=26500|26500,volume=1.0[cmh];
    [32]adelay=32000|32000,volume=0.9[cmcta];
    [sub][am][fm][cm][gm][k1][k2][k3][k4][k5][k6][k7][k8][s1][s2][s3][s4][h1][h2][h3][h4][h5][h6][h7][h8][rt][rc][p1][p2][p3][p4][cmh][cmcta]
      amix=inputs=33:normalize=0:dropout_transition=0,
      aecho=0.7:0.5:80:0.32,
      lowpass=f=9500,
      volume=0.85,
      aformat=channel_layouts=stereo
  " -ar 48000 -ac 2 music-v2.wav

d=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 music-v2.wav)
echo "music-v2.wav: ${d}s"