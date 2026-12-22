"""Wrap the site's raster images in SVG files, pixel for pixel.

Each <name>.webp listed below gets a <name>.svg beside it that embeds the original bytes
unchanged (no re-encoding), sized to the image's real width and height. The page loads the
.svg files; the .webp files stay as their sources. Re-run after replacing any source image:

    python3 -I tools/wrap_svgs.py
"""
import base64
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGES = os.path.join(HERE, '..', 'images', 'templates', 'faroza-abusaeed')

SOURCES = [
    'watercolour-background.webp',      # cover (envelope screen)
    'blossom-corner-top-right.webp',    # corner flowers: cover, card, Nikah Day
    'blossom-corner-bottom-left.webp',
    'fabric-flower.webp',               # envelope seal
    'lace.webp',                        # Hero and Nikah Day background
    'lace-tall.webp',
    'couple-strip.webp',                # Hero flowers + couple
    'petals.webp',                      # Quran verse band
    'petal-paper.webp',                 # Salam section
    'petal-paper-tall.webp',
    'rose-paper.webp',                  # countdown band, desktop backdrop
    'blooms.webp',                      # Venue section
    'watercolour.webp',                 # Du'a & Wishes section
    'bloom.webp',                       # closing section
]

MIME = {'WEBP': 'image/webp', 'PNG': 'image/png', 'JPEG': 'image/jpeg'}


def wrap(name):
    path = os.path.join(IMAGES, name)
    with open(path, 'rb') as f:
        data = f.read()
    with Image.open(path) as im:
        fmt, (w, h) = im.format, im.size
    mime = MIME[fmt]
    b64 = base64.b64encode(data).decode('ascii')
    svg = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" preserveAspectRatio="none">\n'
        f'  <image x="0" y="0" width="{w}" height="{h}" preserveAspectRatio="none" '
        f'xlink:href="data:{mime};base64,{b64}"/>\n'
        '</svg>\n'
    )
    out = os.path.splitext(path)[0] + '.svg'
    with open(out, 'w', encoding='ascii') as f:
        f.write(svg)
    print(f'{name} ({w}x{h}) -> {os.path.basename(out)}')


if __name__ == '__main__':
    for source in SOURCES:
        wrap(source)
