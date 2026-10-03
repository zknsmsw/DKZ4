#!/usr/bin/env bash
# 为 photos/ 下的实车视频生成"总览图"（contact sheet）。
# 用法：wsl -- bash /mnt/f/workspace/DKZ4/tools/media/sheets.sh [每题间隔秒数]
#
# 输出：photos/_frames/<视频名>/sheet_NNN.jpg
#   每张图 = TILE_COLS x TILE_ROWS 帧，默认 5x4 = 20 帧。
#   间隔 5 秒时，一张图覆盖约 100 秒视频。

set -u

INTERVAL="${1:-5}"          # 抽帧间隔（秒）
TILE_COLS=5
TILE_ROWS=4
FRAME_W=480                 # 每帧宽度（高按比例）
QUALITY=3                   # mjpeg 质量，越小越好

PHOTOS=/mnt/f/workspace/DKZ4/photos
cd "$PHOTOS" || { echo "找不到 $PHOTOS"; exit 1; }

VF="fps=1/${INTERVAL},scale=${FRAME_W}:-2,tile=${TILE_COLS}x${TILE_ROWS}"

# HDR (PQ / HLG) 需要先色调映射到 SDR，否则抽出来一片灰白
TONEMAP="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

total_sheets=0
for f in *.mp4; do
  [ -e "$f" ] || continue
  base="${f%.mp4}"
  out="_frames/${base}"
  mkdir -p "$out"

  # 检测是否为 HDR
  tf=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$f")
  case "$tf" in
    smpte2084|arib-std-b67)
      VF_USE="${TONEMAP},${VF}"
      tag="HDR→SDR"
      ;;
    *)
      VF_USE="${VF}"
      tag="SDR"
      ;;
  esac

  ffmpeg -y -loglevel error -i "$f" -vf "$VF_USE" -q:v "$QUALITY" "${out}/sheet_%03d.jpg"
  rc=$?
  n=$(ls "${out}"/sheet_*.jpg 2>/dev/null | wc -l)
  total_sheets=$((total_sheets + n))
  printf '%-40s %-8s -> %2s 张\n' "$f" "$tag" "$n"
  [ $rc -ne 0 ] && printf '   !! ffmpeg 退出码 %s\n' "$rc"
done

echo
echo "总览图合计：${total_sheets} 张"
echo "输出目录：${PHOTOS}/_frames/"
