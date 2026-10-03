#!/usr/bin/env bash
# 抽取视频【指定时间段】的全分辨率帧（HDR 源自动色调映射）
#
# 用法: segment.sh <视频文件名> <起始秒> <时长秒> [帧率]
# 例:   segment.sh VID_20260806_095847_HDR10PLUS.mp4 290 60 1

set -u
f="${1:?缺视频文件名}"; ss="${2:?缺起始秒}"; dur="${3:?缺时长秒}"; rate="${4:-1}"

PHOTOS=/mnt/f/workspace/DKZ4/photos
cd "$PHOTOS" || { echo "找不到 $PHOTOS"; exit 1; }
[ -e "$f" ] || { echo "找不到视频: $f"; exit 1; }

TONEMAP="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

base="${f%.mp4}"
out="_frames_full/${base}_s${ss}"
mkdir -p "$out"

tf=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$f")
case "$tf" in
  smpte2084|arib-std-b67) VF="${TONEMAP},fps=${rate}"; tag="HDR→SDR" ;;
  *)                      VF="fps=${rate}";             tag="SDR" ;;
esac

echo "抽取 ${f}  起点 ${ss}s  时长 ${dur}s  帧率 ${rate}fps  [${tag}]"
ffmpeg -y -loglevel error -ss "$ss" -t "$dur" -i "$f" -vf "$VF" -q:v 2 "${out}/f_%05d.jpg"
rc=$?
n=$(ls "${out}"/f_*.jpg 2>/dev/null | wc -l)
echo "完成：${n} 帧（ffmpeg rc=${rc}）"
echo "输出：${PHOTOS}/${out}/"
