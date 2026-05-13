#!/bin/bash
set -e
cd /Users/sezars/projects/agency-ai-system/projects/viral-video-creation/clients/bitnaly-song/audio

# ─── V4 MUSIC: 28s cinematic build with HARD DROP at 17s ───
# Style: dark cinematic electronic. ~130 BPM = 0.4615s per beat.
# Structure follows playbook:
#  0-2s    : ambient pad + low piano note (hero hold)
#  2-6s    : soft kick on every beat starts
#  6-14s   : build accelerates, drums + sub-bass + risers
#  14-16.5s: heavy riser into FREEZE — most of the mix DROPS OUT
#  16.5-17s: near-silence, whoosh tail
#  17s     : BIG KICK + sub-bass slam + full triumphant chord = THE DROP
#  17-22s  : full mix on the beat (reveal hold + detail montage start)
#  22-27s  : detail montage continues, music sustains
#  27-28s  : loop-clean tail

# Sub-bass A2 = 110Hz, ducked early, slams at 17s
ffmpeg -y -loglevel error -f lavfi -t 28 \
  -i "sine=f=110:sample_rate=48000" \
  -af "volume='0.08+0.20*if(gte(t,17),1,0)+0.15*if(between(t,6,14),1,0)':eval=frame,afade=t=in:d=2,afade=t=out:st=26:d=2" \
  v4-sub-bass.wav

# A minor (A3 + C4 + E4) - pad through 0-14s
ffmpeg -y -loglevel error -f lavfi -t 14 \
  -i "aevalsrc='0.4*sin(2*PI*220.0*t)+0.22*sin(2*PI*440.0*t)+0.4*sin(2*PI*261.63*t)+0.22*sin(2*PI*523.25*t)+0.4*sin(2*PI*329.63*t)+0.22*sin(2*PI*659.25*t)':sample_rate=48000" \
  -af "lowpass=f=3000,volume=0.14,afade=t=in:d=1.5,afade=t=out:st=13.5:d=0.5" \
  v4-amin-pad.wav

# C major chord (C3 + E3 + G3) - DROP and post-drop, 17-28s
ffmpeg -y -loglevel error -f lavfi -t 11 \
  -i "aevalsrc='0.5*sin(2*PI*130.81*t)+0.25*sin(2*PI*261.63*t)+0.5*sin(2*PI*164.81*t)+0.25*sin(2*PI*329.63*t)+0.5*sin(2*PI*196.0*t)+0.25*sin(2*PI*392.0*t)':sample_rate=48000" \
  -af "lowpass=f=4200,volume=0.24,afade=t=in:d=0.5,afade=t=out:st=9:d=2" \
  v4-cmaj-pad.wav

# Kick drum (60Hz, sharp envelope)
ffmpeg -y -loglevel error -f lavfi -t 0.4 \
  -i "sine=f=60:sample_rate=48000" \
  -af "volume='1.0*exp(-t*8)':eval=frame,lowpass=f=180,volume=0.6" \
  v4-kick.wav

# Big drop kick (lower freq, longer tail)
ffmpeg -y -loglevel error -f lavfi -t 1.0 \
  -i "sine=f=55:sample_rate=48000" \
  -af "volume='1.0*exp(-t*3)':eval=frame,lowpass=f=180,volume=1.0" \
  v4-drop-kick.wav

# Snare
ffmpeg -y -loglevel error -f lavfi -t 0.25 \
  -i "anoisesrc=color=white:duration=0.25:sample_rate=48000" \
  -af "bandpass=f=2000:width_type=h:width=2000,volume='1.0*exp(-t*15)':eval=frame,volume=0.45" \
  v4-snare.wav

# Hi-hat
ffmpeg -y -loglevel error -f lavfi -t 0.12 \
  -i "anoisesrc=color=white:duration=0.12:sample_rate=48000" \
  -af "highpass=f=8000,volume='1.0*exp(-t*35)':eval=frame,volume=0.35" \
  v4-hat.wav

# Big riser (rising volume swell, 2.5s)
ffmpeg -y -loglevel error -f lavfi -t 2.5 \
  -i "anoisesrc=color=white:duration=2.5:sample_rate=48000" \
  -af "highpass=f=2000,volume='0.6*t/2.5':eval=frame,volume=0.55" \
  v4-riser.wav

# Whoosh (brown noise burst, 0.4s, for the cut moment)
ffmpeg -y -loglevel error -f lavfi -t 0.5 \
  -i "anoisesrc=color=brown:duration=0.5:sample_rate=48000" \
  -af "bandpass=f=1500:width_type=h:width=2800,volume='1.0*exp(-(t-0.25)*8)':eval=frame,volume=0.6" \
  v4-whoosh.wav

# Impact hit (deep sub-bass thump for the drop)
ffmpeg -y -loglevel error -f lavfi -t 1.5 \
  -i "sine=f=40:sample_rate=48000" \
  -af "volume='1.0*exp(-t*2)':eval=frame,lowpass=f=120,volume=1.1" \
  v4-impact.wav

# Cymbal crash on drop
ffmpeg -y -loglevel error -f lavfi -t 3 \
  -i "anoisesrc=color=white:duration=3:sample_rate=48000" \
  -af "highpass=f=4000,volume='0.55*exp(-(t-0.05)*1.8)':eval=frame,volume=0.5" \
  v4-crash.wav

# Pluck/chime (FM bell A4) for detail beats
ffmpeg -y -loglevel error -f lavfi -t 2 \
  -i "aevalsrc='0.4*sin(2*PI*440*t)*exp(-t*1.2)+0.22*sin(2*PI*880*t)*exp(-t*2)':sample_rate=48000" \
  -af "volume=0.45,aecho=0.5:0.4:120:0.35" \
  v4-pluck.wav

# Loop-tail chime (G5 for clean loop)
ffmpeg -y -loglevel error -f lavfi -t 2 \
  -i "aevalsrc='0.35*sin(2*PI*783.99*t)*exp(-t*1.5)':sample_rate=48000" \
  -af "volume=0.4,aecho=0.6:0.5:150:0.4" \
  v4-tail-chime.wav

# ─── Compose 28s ───
# Kick pattern at 130 BPM (0.4615s per beat):
# Start kicks at 2s, every beat: 2.0, 2.46, 2.92, 3.38, 3.85, 4.31, 4.77, 5.23, 5.69, 6.15, ...
# Build intensity through 6-14s
# Stop kicks at 14s (the freeze)
# DROP at 17s with: big-drop-kick + impact + crash + cmaj-pad + all hats
# Continue kicks 17-27s on every beat

ffmpeg -y -loglevel error \
  -i v4-sub-bass.wav \
  -i v4-amin-pad.wav \
  -i v4-cmaj-pad.wav \
  -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav -i v4-kick.wav \
  -i v4-snare.wav -i v4-snare.wav -i v4-snare.wav -i v4-snare.wav -i v4-snare.wav -i v4-snare.wav -i v4-snare.wav -i v4-snare.wav \
  -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav -i v4-hat.wav \
  -i v4-riser.wav \
  -i v4-whoosh.wav \
  -i v4-drop-kick.wav \
  -i v4-impact.wav \
  -i v4-crash.wav \
  -i v4-pluck.wav -i v4-pluck.wav -i v4-pluck.wav \
  -i v4-tail-chime.wav \
  -filter_complex "
    [0]volume=1.0[sub];
    [1]adelay=0|0,volume=1.0[am];
    [2]adelay=17000|17000,volume=1.0[cm];
    [3]adelay=2000|2000,volume=0.5[k1];
    [4]adelay=2462|2462,volume=0.5[k2];
    [5]adelay=2923|2923,volume=0.5[k3];
    [6]adelay=3385|3385,volume=0.6[k4];
    [7]adelay=3846|3846,volume=0.6[k5];
    [8]adelay=4308|4308,volume=0.6[k6];
    [9]adelay=4769|4769,volume=0.65[k7];
    [10]adelay=5231|5231,volume=0.65[k8];
    [11]adelay=6000|6000,volume=0.7[k9];
    [12]adelay=6923|6923,volume=0.75[k10];
    [13]adelay=7846|7846,volume=0.8[k11];
    [14]adelay=8769|8769,volume=0.85[k12];
    [15]adelay=9692|9692,volume=0.9[k13];
    [16]adelay=10615|10615,volume=0.95[k14];
    [17]adelay=11538|11538,volume=1.0[k15];
    [18]adelay=12462|12462,volume=1.0[k16];
    [19]adelay=13385|13385,volume=1.05[k17];
    [20]adelay=17500|17500,volume=1.0[k18];
    [21]adelay=18000|18000,volume=1.0[k19];
    [22]adelay=18923|18923,volume=1.0[k20];
    [23]adelay=19846|19846,volume=1.0[k21];
    [24]adelay=20769|20769,volume=1.0[k22];
    [25]adelay=21692|21692,volume=0.95[k23];
    [26]adelay=22615|22615,volume=0.9[k24];
    [27]adelay=4769|4769,volume=0.4[s1];
    [28]adelay=6692|6692,volume=0.5[s2];
    [29]adelay=8615|8615,volume=0.5[s3];
    [30]adelay=10538|10538,volume=0.55[s4];
    [31]adelay=12462|12462,volume=0.55[s5];
    [32]adelay=17923|17923,volume=0.55[s6];
    [33]adelay=19846|19846,volume=0.5[s7];
    [34]adelay=21769|21769,volume=0.5[s8];
    [35]adelay=4538|4538,volume=0.3[h1];
    [36]adelay=5000|5000,volume=0.3[h2];
    [37]adelay=5462|5462,volume=0.3[h3];
    [38]adelay=5923|5923,volume=0.3[h4];
    [39]adelay=6385|6385,volume=0.4[h5];
    [40]adelay=6846|6846,volume=0.4[h6];
    [41]adelay=7308|7308,volume=0.4[h7];
    [42]adelay=7769|7769,volume=0.4[h8];
    [43]adelay=8231|8231,volume=0.45[h9];
    [44]adelay=8692|8692,volume=0.45[h10];
    [45]adelay=9154|9154,volume=0.45[h11];
    [46]adelay=9615|9615,volume=0.45[h12];
    [47]adelay=10077|10077,volume=0.5[h13];
    [48]adelay=10538|10538,volume=0.5[h14];
    [49]adelay=11000|11000,volume=0.5[h15];
    [50]adelay=11462|11462,volume=0.5[h16];
    [51]adelay=14000|14000,volume=0.9[riser];
    [52]adelay=16500|16500,volume=1.0[whoosh];
    [53]adelay=17000|17000,volume=1.2[bigkick];
    [54]adelay=17000|17000,volume=1.0[impact];
    [55]adelay=17000|17000,volume=1.0[crash];
    [56]adelay=19000|19000,volume=0.75[p1];
    [57]adelay=21000|21000,volume=0.75[p2];
    [58]adelay=23000|23000,volume=0.75[p3];
    [59]adelay=25500|25500,volume=0.7[tail];
    [sub][am][cm][k1][k2][k3][k4][k5][k6][k7][k8][k9][k10][k11][k12][k13][k14][k15][k16][k17][k18][k19][k20][k21][k22][k23][k24][s1][s2][s3][s4][s5][s6][s7][s8][h1][h2][h3][h4][h5][h6][h7][h8][h9][h10][h11][h12][h13][h14][h15][h16][riser][whoosh][bigkick][impact][crash][p1][p2][p3][tail]
      amix=inputs=60:normalize=0:dropout_transition=0,
      aecho=0.7:0.5:80:0.32,
      lowpass=f=10000,
      volume=0.65,
      aformat=channel_layouts=stereo
  " -ar 48000 -ac 2 music-v4.wav

d=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 music-v4.wav)
echo "music-v4.wav: ${d}s"