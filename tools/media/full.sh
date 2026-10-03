#!/usr/bin/env bash
# 抽取全分辨率帧（用于精确取色 / 细节查看）
#
# 用法：
#   wsl -- bash /mnt/f/workspace/DKZ4/tools/media/full.sh <帧率> <视频文件名...>
# 例：
#   wsl -- bash .../full.sh 1 VID_20241003_112034.mp4 VID_20241003_152350.mp4
#
# 输出：photos/_frames_full/<视频名>/f_NNNNN.jpg
# 说明：HDR (PQ/HLG) 源会先做色调映射，否则抽出来发灰。

set -u

RATE="${1:-1}"
shift || true

if [ "$#" -eq 0 ]; then
  echo "用法: full.sh <帧率> <视频文件名...>"
  exit 1
fi

PHOTOS=/mnt/f/workspace/DKZ4/photos
cd "$PHOTOS" || { echo "找不到 $PHOTOS"; exit 1; }

TONEMAP="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

total=0
for f in "$@"; do
  [ -e "$f" ] || { echo "跳过（不存在）: $f"; continue; }
  base="${f%.mp4}"
  out="_frames_full/${base}"
  mkdir -p "$out"

  tf=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$f")
  case "$tf" in
    smpte2084|arib-std-b67) VF="${TONEMAP},fps=${RATE}"; tag="HDR" ;;
    *)                      VF="fps=${RATE}";             tag="SDR" ;;
  esac

  ffmpeg -y -loglevel error -i "$f" -vf "$VF" -q:v 2 "${out}/f_%05d.jpg"
  n=$(ls "${out}"/f_*.jpg 2>/dev/null | wc -l)
  total=$((total + n))
  printf '%-42s %-4s -> %4s 帧\n' "$f" "$tag" "$n"
done

echo
echo "合计 ${total} 帧，输出：${PHOTOS}/_frames_full/"
