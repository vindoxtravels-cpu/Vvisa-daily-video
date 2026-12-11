#!/bin/bash
# Generates the study-visa voiceover with ElevenLabs (Bunty voice).
cd "$(dirname "$0")"
KEY=$(cut -d= -f2- "../API's/Eleven_labs_API" | tr -d '\r\n ')
curl -s https://api.elevenlabs.io/v1/voices -H "xi-api-key: $KEY" -o voices.json
VID=$(grep -o '"voice_id":"[^"]*","name":"Bunty' voices.json | head -1 | cut -d'"' -f4)
[ -z "$VID" ] && VID=CwhRBWXzGAHq8TQ4Fs17 && echo "Bunty not found, using Roger"
echo "voice: $VID"
curl -s -X POST "https://api.elevenlabs.io/v1/text-to-speech/$VID/with-timestamps?output_format=mp3_44100_128" \
  -H "xi-api-key: $KEY" -H "Content-Type: application/json" --data @body.json -o tts.json
ls -la tts.json && head -c 200 tts.json; echo; echo DONE
