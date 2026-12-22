#!/usr/bin/env bash
# Rasterises tools/svg/*.svg to images/templates/faroza-abusaeed/*.webp with headless Chrome + Pillow.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SVG_DIR="$ROOT/tools/svg"
PNG_DIR="$ROOT/tools/png"
OUT_DIR="$ROOT/images/templates/faroza-abusaeed"
mkdir -p "$PNG_DIR" "$OUT_DIR"

for svg in "$SVG_DIR"/*.svg; do
  name="$(basename "$svg" .svg)"
  size="$(grep -o 'width="[0-9]*" height="[0-9]*"' "$svg" | head -1 | tr -dc '0-9 ' )"
  w="$(echo "$size" | awk '{print $1}')"
  h="$(echo "$size" | awk '{print $2}')"
  google-chrome --headless=new --disable-gpu --hide-scrollbars \
    --default-background-color=00000000 --window-size="$w,$h" \
    --screenshot="$PNG_DIR/$name.png" "file://$svg" >/dev/null 2>&1
  python3 -I -c "from PIL import Image; import sys; Image.open(sys.argv[1]).save(sys.argv[2], 'WEBP', quality=88, method=6)" \
    "$PNG_DIR/$name.png" "$OUT_DIR/$name.webp"
  echo "$name.webp  ${w}x${h}"
done

# Elements drawn by tools/make_svg_elements.py (svg-elements/), rendered at 2x for sharp screens
ELEM_DIR="$ROOT/svg-elements"
for name in blossom-corner-top-right blossom-corner-bottom-left fabric-flower watercolour-background; do
  svg="$ELEM_DIR/$name.svg"
  size="$(grep -o 'width="[0-9]*" height="[0-9]*"' "$svg" | head -1 | tr -dc '0-9 ' )"
  w="$(echo "$size" | awk '{print $1}')"
  h="$(echo "$size" | awk '{print $2}')"
  google-chrome --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
    --default-background-color=00000000 --window-size="$w,$h" \
    --screenshot="$PNG_DIR/$name.png" "file://$svg" >/dev/null 2>&1
  python3 -I -c "from PIL import Image; import sys; Image.open(sys.argv[1]).save(sys.argv[2], 'WEBP', quality=86, method=6)" \
    "$PNG_DIR/$name.png" "$OUT_DIR/$name.webp"
  echo "$name.webp  $((w * 2))x$((h * 2))"
done
rm -rf "$PNG_DIR"
