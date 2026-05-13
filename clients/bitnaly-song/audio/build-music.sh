#!/bin/bash
set -e
cd /Users/sezars/projects/agency-ai-system/projects/viral-video-creation/clients/bitnaly-song/audio

# ─── 28s luxury renovation reveal score ───────────────────
# Arc:
#  0-3s  (Beat 1, hook):   soft piano + sub-bass, anticipatory
#  3-6s  (Beat 2, process):percussion enters, building energy
#  6-12s (Beat 3, reveal): BIG CHORD HIT on reveal moment + warm pad
#  12-21s (Beat 4, details):smooth flow, light percussion + warm chords
#  21-25s (Beat 5, wide):  full chord progression, hopeful resolve
#  25-28s (Beat 6, CTA):   resolve to soft tag, sword chime moment

# Sub-bass A2 = 110 Hz, 28s
ffmpeg -y -loglevel error -f lavfi -t 28 \
  -i "sine=f=110:sample_rate=48000" \
  -af "volume=0.18,afade=t=in:d=1.5,afade=t=out:st=26:d=2" \
  sub-bass.wav

# C major chord pad (C3 + E3 + G3) - warm, hopeful, 0-12s
ffmpeg -y -loglevel error -f lavfi -t 12 \
  -i "aevalsrc='0.4*sin(2*PI*130.81*t)+0.22*sin(2*PI*261.63*t)+0.4*sin(2*PI*164.81*t)+0.22*sin(2*PI*329.63*t)+0.4*sin(2*PI*196.0*t)+0.22*sin(2*PI*392.0*t)':sample_rate=48000" \
  -af "lowpass=f=3500,volume=0.18,afade=t=in:d=2,afade=t=out:st=10.5:d=1.5" \
  c-pad.wav

# F major chord (F3 + A3 + C4) - lift, 12-21s detail beat
ffmpeg -y -loglevel error -f lavfi -t 9 \
  -i "aevalsrc='0.4*sin(2*PI*174.61*t)+0.22*sin(2*PI*349.23*t)+0.4*sin(2*PI*220.0*t)+0.22*sin(2*PI*440.0*t)+0.4*sin(2*PI*261.63*t)+0.22*sin(2*PI*523.25*t)':sample_rate=48000" \
  -af "lowpass=f=3800,volume=0.20,afade=t=in:d=1,afade=t=out:st=7:d=2" \
  f-pad.wav

# G major resolve (G3 + B3 + D4) - 21-28s wide+CTA
ffmpeg -y -loglevel error -f lavfi -t 7 \
  -i "aevalsrc='0.45*sin(2*PI*196.0*t)+0.22*sin(2*PI*392.0*t)+0.45*sin(2*PI*246.94*t)+0.22*sin(2*PI*493.88*t)+0.45*sin(2*PI*293.66*t)+0.22*sin(2*PI*587.33*t)':sample_rate=48000" \
  -af "lowpass=f=4000,volume=0.22,afade=t=in:d=1,afade=t=out:st=5:d=2" \
  g-pad.wav

# Kick drum (60Hz, sharp envelope) - quad kick on process beats
ffmpeg -y -loglevel error -f lavfi -t 0.4 \
  -i "sine=f=60:sample_rate=48000" \
  -af "volume='1.0*exp(-t*8)':eval=frame,lowpass=f=180,volume=0.55" \
  kick.wav

# Reveal hit — sub-bass thump + crash for the reveal moment at 6s
ffmpeg -y -loglevel error -f lavfi -t 2 \
  -i "sine=f=55:sample_rate=48000" \
  -af "volume='1.0*exp(-t*2)':eval=frame,lowpass=f=180,volume=0.85" \
  reveal-thump.wav

ffmpeg -y -loglevel error -f lavfi -t 2.5 \
  -i "anoisesrc=color=white:duration=2.5:sample_rate=48000" \
  -af "highpass=f=3500,volume='0.5*exp(-(t-0.05)*2.5)':eval=frame,volume=0.4" \
  reveal-cymbal.wav

# Piano-like pluck (FM bell, A4) for detail beats and outro
ffmpeg -y -loglevel error -f lavfi -t 2 \
  -i "aevalsrc='0.4*sin(2*PI*440*t)*exp(-t*1.5)+0.2*sin(2*PI*880*t)*exp(-t*2.5)':sample_rate=48000" \
  -af "volume=0.4,aecho=0.5:0.4:100:0.3" \
  pluck.wav

# Closing chime (C5 = 523.25)
ffmpeg -y -loglevel error -f lavfi -t 3 \
  -i "aevalsrc='0.4*sin(2*PI*523.25*t)*exp(-t*1.5)+0.2*sin(2*PI*1046.5*t)*exp(-t*2.5)':sample_rate=48000" \
  -af "volume=0.45,aecho=0.6:0.5:150:0.4" \
  chime.wav

# Compose 28s
ffmpeg -y -loglevel error \
  -i sub-bass.wav \
  -i c-pad.wav \
  -i f-pad.wav \
  -i g-pad.wav \
  -i kick.wav -i kick.wav -i kick.wav -i kick.wav \
  -i reveal-thump.wav \
  -i reveal-cymbal.wav \
  -i pluck.wav -i pluck.wav -i pluck.wav \
  -i chime.wav \
  -filter_complex "
    [0]volume=1.0[sub];
    [1]adelay=0|0,volume=1.0[c];
    [2]adelay=12000|12000,volume=1.0[f];
    [3]adelay=21000|21000,volume=1.0[g];
    [4]adelay=3000|3000,volume=1.0[k1];
    [5]adelay=3800|3800,volume=1.0[k2];
    [6]adelay=4600|4600,volume=1.0[k3];
    [7]adelay=5400|5400,volume=1.0[k4];
    [8]adelay=6000|6000,volume=1.0[rt];
    [9]adelay=6000|6000,volume=1.0[rc];
    [10]adelay=13500|13500,volume=0.7[p1];
    [11]adelay=16500|16500,volume=0.7[p2];
    [12]adelay=19500|19500,volume=0.7[p3];
    [13]adelay=25500|25500,volume=0.9[ch];
    [sub][c][f][g][k1][k2][k3][k4][rt][rc][p1][p2][p3][ch]
      amix=inputs=14:normalize=0:dropout_transition=0,
      aecho=0.7:0.5:80:0.32,
      lowpass=f=9000,
      volume=0.85,
      aformat=channel_layouts=stereo
  " -ar 48000 -ac 2 music.wav

d=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 music.wav)
echo "music.wav: ${d}s"