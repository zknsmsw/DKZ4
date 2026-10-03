#!/usr/bin/env bash
# 从图片提取色值，用于做贴图取色。
#
# 用法：
#   palette.sh grid   <图片> [列数] [行数]      # 按网格逐格输出平均色（含像素坐标）
#   palette.sh region <图片> <名称:x:y:w:h ...> # 采样指定矩形区域
#   palette.sh pal    <图片> [颜色数]           # 整图主调色板
#
# 说明：region 的 x,y 是左上角像素坐标，w,h 是宽高。
#       grid 让你在不看图的情况下，按"上/下/左/右"推断色值对应哪个部位。

set -u
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

hexof() { read -r r g b < <(od -An -tu1 -N3 "$1" | tr -s ' '); printf '#%02X%02X%02X' "$r" "$g" "$b"; }

avg() { # $1=img $2=w $3=h $4=x $5=y
  ffmpeg -v error -y -i "$1" -vf "crop=$2:$3:$4:$5,scale=1:1" -frames:v 1 -f rawvideo -pix_fmt rgb24 "$TMP/px" 2>/dev/null
  hexof "$TMP/px"
}

mode="${1:-pal}"; img="${2:-}"
[ -n "$img" ] && [ -e "$img" ] || { echo "找不到图片: $img"; exit 1; }

# 读取图片尺寸（csv 输出 "1920,1080"，转成空格分隔）
read -r IW IH < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$img" | tr ',' ' ')

case "$mode" in
  region)
    shift 2
    echo "== 区域平均色  (图片 ${IW}x${IH}) =="
    for r in "$@"; do
      n="${r%%:*}"; IFS=':' read -r x y w h <<< "${r#*:}"
      printf '  %-12s %s\n' "$n" "$(avg "$img" "$w" "$h" "$x" "$y")"
    done
    ;;
  grid)
    C="${3:-6}"; R="${4:-4}"
    cw=$((IW / C)); ch=$((IH / R))
    echo "== 网格平均色  ${C}x${R}  (图片 ${IW}x${IH}, 每格 ${cw}x${ch}) =="
    echo "   行\\列 $(seq -s'        ' 1 "$C")"
    for ((r = 0; r < R; r++)); do
      line="   $(printf '%2d ' $((r + 1)))"
      for ((c = 0; c < C; c++)); do
        line="$line $(avg "$img" "$cw" "$ch" $((c * cw)) $((r * ch)))"
      done
      echo "$line"
    done
    echo "   (行 1 = 画面顶部, 列 1 = 画面左侧)"
    ;;
  pal)
    N="${3:-8}"
    echo "== 主调色板 前 ${N} 色（按占比降序）=="
    ffmpeg -v error -y -i "$img" -vf "palettegen=max_colors=${N}:reserve_transparent=0" "$TMP/pal.png"
    ffmpeg -v error -y -i "$TMP/pal.png" -f rawvideo -pix_fmt rgb24 "$TMP/pal.raw"
    for ((i = 0; i < N; i++)); do
      dd if="$TMP/pal.raw" bs=3 skip="$i" count=1 of="$TMP/px" status=none
      printf '  %2d  %s\n' "$((i + 1))" "$(hexof "$TMP/px")"
    done
    ;;
  *) echo "未知模式: $mode（可用 grid / region / pal）"; exit 1 ;;
esac
