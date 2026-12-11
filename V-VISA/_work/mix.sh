#!/bin/bash
# Usage: bash mix.sh VOICE.mp3 OUT.mp4   (run from V-VISA/_work)
V="$1"; OUT="$2"
ffmpeg -y -i study-visa-explainer_v2_silent.mp4 -i music.flac -i sfx.flac -i "$V" -filter_complex "\
[3:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,highpass=f=80,equalizer=f=3500:t=o:w=1.5:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,apad,aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,asplit=2[vo][vsc];\
[1:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.42[m];[m][vsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400[md];\
[2:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.75[fx];\
[vo][md][fx]amix=inputs=3:duration=first,volume=3,atrim=0:98.2,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 "$OUT"
