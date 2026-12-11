ffmpeg -v error -y -i "$1" -i "$2" -i "$3" -i "$4" -filter_complex "\
[3:a]atempo=1.10,aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,adelay=120|120,highpass=f=90,equalizer=f=300:t=o:w=1:g=-2.5,equalizer=f=3500:t=o:w=1.4:g=3,highshelf=f=9000:g=2,acompressor=threshold=-22dB:ratio=3.5:attack=4:release=110:makeup=3,apad,asplit=2[vo][vsc];\
[1:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,equalizer=f=2500:t=o:w=2:g=-4,volume=0.24[m];[m][vsc]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=400[md];\
[2:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.55[fx];\
[vo][md][fx]amix=inputs=3:normalize=0:duration=first,atrim=0:$6,loudnorm=I=-14:TP=-1.5:LRA=9[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -t $6 -movflags +faststart "$5"
