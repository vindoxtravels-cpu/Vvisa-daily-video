#!/bin/bash
# Usage: bash add_voice.sh "/path/to/elevenlabs_clip.mp3"
cd "$(dirname "$0")/.."
ffmpeg -y -i Existing_Video/study-visa-explainer_silent.mp4 -i "$1" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest Existing_Video/study-visa-explainer.mp4
