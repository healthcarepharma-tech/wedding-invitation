"""Build the "tint layer" of artwork that mixes themed colour with fixed cream lace.

The couple strip has the lace painted behind its flowers. The page shows the strip untinted
(so its lace matches the fixed lace background), and on top of it this tint layer: the same
pixels, but only where they are colourful (flowers, gown, butterflies). The theme filter
recolours just this layer. In the default theme both layers are identical, so nothing changes.

    python3 -I tools/make_tint_layers.py && python3 -I tools/wrap_svgs.py
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGES = os.path.join(HERE, '..', 'images', 'templates', 'faroza-abusaeed')

# chroma = max(R,G,B) - min(R,G,B). Lace stays below ~24, flowers and gown sit above ~49.
LOW, HIGH = 26, 44

LAYERS = []  # (source, tint) pairs, e.g. ('couple-strip.webp', 'couple-strip-tint.webp')


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def build(src_name, out_name):
    im = Image.open(os.path.join(IMAGES, src_name)).convert('RGBA')
    ramp = [round(255 * smooth((c - LOW) / (HIGH - LOW))) for c in range(256)]
    alpha = []
    for r, g, b, a in im.getdata():
        alpha.append(ramp[max(r, g, b) - min(r, g, b)] * a // 255)
    mask = Image.new('L', im.size)
    mask.putdata(alpha)
    im.putalpha(mask)
    # lossy colour at 95 + exact alpha: ~100 KB instead of ~300 KB lossless, difference invisible
    im.save(os.path.join(IMAGES, out_name), 'WEBP', quality=95, alpha_quality=100, method=6)
    print(f'{src_name} -> {out_name}')


if __name__ == '__main__':
    for src, out in LAYERS:
        build(src, out)
