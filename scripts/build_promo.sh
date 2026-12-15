#!/usr/bin/env bash
# Build the Billboard Slots promo from the real UI recording in demo-output/promo-raw/.
# Usage: bash scripts/build_promo.sh
set -euo pipefail
cd "$(dirname "$0")/.."
RAW=demo-output/promo-raw/raw.webm
MARKS=demo-output/promo-raw/marks.json
WORK=demo-output/promo-raw/work
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
FONTB=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
mkdir -p "$WORK"
rm -f "$WORK"/seg_*.mp4 "$WORK"/list.txt

m() { python3 -c "import json,sys; d={x['step']:x['t'] for x in json.load(open('$MARKS'))}; print(d['$1'])"; }

# segment <name> <start> <end> <speed> <caption>
seg() {
  local name=$1 start=$2 end=$3 speed=$4 caption=$5
  local label=""
  if [ -n "$caption" ]; then
    label=",drawtext=fontfile=$FONTB:text='$caption':fontsize=26:fontcolor=white:box=1:boxcolor=0x0a0e17@0.82:boxborderw=14:x=(w-text_w)/2:y=h-text_h-28"
  fi
  ffmpeg -y -loglevel error -ss "$start" -to "$end" -i "$RAW" \
    -vf "setpts=PTS/$speed,fps=30,scale=1280:720,setsar=1,format=yuv420p$label" \
    -an -c:v libx264 -preset medium -crf 20 "$WORK/seg_$name.mp4"
  echo "file 'seg_$name.mp4'" >> "$WORK/list.txt"
}

card() {
  local name=$1 dur=$2 line1=$3 line2=$4 logo=$5
  local logo_in=()
  local logo_f=""
  if [ "$logo" = "logo" ]; then
    ffmpeg -y -loglevel error -i client/public/logo.svg -vf scale=140:140 "$WORK/logo.png" || true
  fi
  if [ "$logo" = "logo" ] && [ -f "$WORK/logo.png" ]; then
    ffmpeg -y -loglevel error -f lavfi -i "color=c=0x0a0e17:s=1280x720:r=30:d=$dur" -i "$WORK/logo.png" \
      -filter_complex "[0][1]overlay=(W-w)/2:150,drawtext=fontfile=$FONTB:text='$line1':fontsize=84:fontcolor=white:x=(w-text_w)/2:y=330,drawtext=fontfile=$FONT:text='$line2':fontsize=34:fontcolor=0xa5b4fc:x=(w-text_w)/2:y=440,fade=in:st=0:d=0.4,format=yuv420p" \
      -t "$dur" -an -c:v libx264 -preset medium -crf 20 "$WORK/seg_$name.mp4"
  else
    ffmpeg -y -loglevel error -f lavfi -i "color=c=0x0a0e17:s=1280x720:r=30:d=$dur" \
      -vf "drawtext=fontfile=$FONTB:text='$line1':fontsize=84:fontcolor=white:x=(w-text_w)/2:y=290,drawtext=fontfile=$FONT:text='$line2':fontsize=34:fontcolor=0xa5b4fc:x=(w-text_w)/2:y=400,fade=in:st=0:d=0.4,format=yuv420p" \
      -t "$dur" -an -c:v libx264 -preset medium -crf 20 "$WORK/seg_$name.mp4"
  fi
  echo "file 'seg_$name.mp4'" >> "$WORK/list.txt"
}

L=$(m landing); U0=$(m upload_start); U1=$(m upload_done); P0=$(m processing_start); R=$(m result_ready)
PB0=$(m playback_start); PB1=$(m playback_end); SS=$(m scene_selection); PL=$(m placement)
F0=$(m find_start); F1=$(m find_done); S1=$(m similar_done); E=$(m end)

card title 2.5 "Billboard Slots" "Billboard Slots" logo
seg upload "$L" "$U1" 1 "1  Upload a video and a product image"
seg process "$P0" "$R" 6 "2  AI analyses the video and picks the best scene"
seg playback "$R" "$PB1" 1 "3  Rendered video with the product pop-up during the scene"
seg scene "$SS" "$PL" 1 "4  Scene selection\: shot scoring and reasoning"
seg place "$PL" "$F0" 1 "5  Placement box, critic checks and AI blending"
seg find "$F0" "$F1" 2 "6  Find this object - shopping search"
seg similar "$F1" "$E" 1.5 "7  Similar products - shopping search"
card end 3 "Billboard Slots" "Billboard Slots" logo

ffmpeg -y -loglevel error -f concat -safe 0 -i "$WORK/list.txt" -c:v libx264 -preset slow -crf 23 \
  -pix_fmt yuv420p -movflags +faststart -an demo-output/billboard-slots-promo.mp4

# poster: a frame from the playback segment showing the scene pop-up
ffmpeg -y -loglevel error -ss 6.5 -i "$WORK/seg_playback.mp4" -frames:v 1 demo-output/billboard-slots-promo-poster.png

# web-optimised copy for the landing-page header video
ffmpeg -y -loglevel error -i demo-output/billboard-slots-promo.mp4 -vf scale=1280:720 -c:v libx264 -preset slow -crf 27 \
  -pix_fmt yuv420p -movflags +faststart -an client/public/billboard-slots-promo.mp4
cp demo-output/billboard-slots-promo-poster.png client/public/billboard-slots-promo-poster.png

for f in demo-output/billboard-slots-promo.mp4 client/public/billboard-slots-promo.mp4; do
  echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f") $(ffprobe -v error -select_streams v -show_entries stream=codec_name,width,height -of csv=p=0 "$f")"
done
