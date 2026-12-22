"""Draws the section artwork as SVG (tools/svg/), sized to the spec's natural sizes.
Cover blossoms, fabric flower and cover background come from tools/make_svg_elements.py.

Run:  python3 tools/make_assets.py && python3 tools/make_svg_elements.py && bash tools/render_assets.sh
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "svg")
os.makedirs(OUT, exist_ok=True)

ROSE = "#8E3554"
DEEP = "#732843"
PETAL = "#C4607F"
BLUSH = "#EBB6C3"
LEAF = "#7F9C78"
LEAF_DARK = "#5E7D5A"


def write(name, w, h, body, defs=""):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f"<defs>{COMMON_DEFS}{defs}</defs>{body}</svg>"
    )
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def petal_path(length, width):
    l, w = length, width
    return (
        f"M0 0 C{-w:.1f} {-l*0.25:.1f} {-w*0.9:.1f} {-l*0.95:.1f} 0 {-l:.1f} "
        f"C{w*0.9:.1f} {-l*0.95:.1f} {w:.1f} {-l*0.25:.1f} 0 0Z"
    )


def rose_symbol(sid, light, mid, dark, edge):
    """A layered rose drawn in a -50..50 box."""
    parts = [f'<symbol id="{sid}" viewBox="-50 -50 100 100" overflow="visible">']
    parts.append(f'<circle r="44" fill="{dark}" opacity=".35"/>')
    layers = [(7, 44, 26, light, 0), (6, 36, 22, mid, 25), (5, 27, 17, light, 10),
              (5, 19, 12, mid, 45), (4, 12, 8, dark, 20)]
    for count, length, width, fill, offset in layers:
        for i in range(count):
            ang = offset + i * 360 / count
            parts.append(
                f'<path d="{petal_path(length, width)}" fill="{fill}" stroke="{edge}" '
                f'stroke-width=".8" stroke-opacity=".55" transform="rotate({ang:.1f})"/>'
            )
    parts.append(
        f'<path d="M0 1 q5 -6 0 -9 q-8 0 -8 8 q0 11 12 11 q14 0 14 -14" fill="none" '
        f'stroke="{dark}" stroke-width="1.6" stroke-linecap="round"/>'
    )
    parts.append("</symbol>")
    return "".join(parts)


COMMON_DEFS = (
    rose_symbol("rose", "#F2BFCB", "#DE8EA5", "#A9425F", "#8E3554")
    + rose_symbol("roseDeep", "#D9839B", "#C4607F", "#7C2E49", "#5A1A30")
    + rose_symbol("roseWhite", "#FFF8F4", "#F6E3E0", "#E3BFC3", "#C99AA3")
    + '<symbol id="leaf" viewBox="0 -15 50 30" overflow="visible">'
    f'<path d="M0 0 C12 -14 36 -14 50 0 C36 14 12 14 0 0Z" fill="{LEAF}"/>'
    f'<path d="M2 0 L46 0" stroke="{LEAF_DARK}" stroke-width="1.2" fill="none"/></symbol>'
    + '<symbol id="blossom" viewBox="-20 -20 40 40" overflow="visible">'
    + "".join(
        f'<ellipse cx="0" cy="-9" rx="6.5" ry="9" fill="#FFFDFB" stroke="#EAD3D6" '
        f'stroke-width=".6" transform="rotate({i*72})"/>'
        for i in range(5)
    )
    + '<circle r="3.2" fill="#E9C46A"/></symbol>'
    + '<symbol id="bud" viewBox="-10 -16 20 32" overflow="visible">'
    f'<path d="M0 -14 C8 -8 7 4 0 8 C-7 4 -8 -8 0 -14Z" fill="{PETAL}"/>'
    f'<path d="M0 8 C-6 4 -8 -2 -6 -6 M0 8 C6 4 8 -2 6 -6 M0 8 L0 16" stroke="{LEAF_DARK}" '
    'stroke-width="1.4" fill="none"/></symbol>'
)


def use(sym, cx, cy, size, rot=0, opacity=1):
    return (
        f'<use href="#{sym}" xlink:href="#{sym}" x="{-size/2:.1f}" y="{-size/2:.1f}" '
        f'width="{size:.1f}" height="{size:.1f}" opacity="{opacity}" '
        f'transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f})"/>'
    )


def leaf(x, y, length, rot):
    return (
        f'<use href="#leaf" xlink:href="#leaf" x="0" y="{-length*0.3:.1f}" width="{length:.1f}" '
        f'height="{length*0.6:.1f}" transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"/>'
    )


def lace(name, w, h):
    defs = (
        '<pattern id="laceDots" width="28" height="28" patternUnits="userSpaceOnUse">'
        '<circle cx="14" cy="14" r="5" fill="none" stroke="#FFFFFF" stroke-width="1.6" opacity=".9"/>'
        '<circle cx="0" cy="0" r="2" fill="#FFFFFF" opacity=".85"/><circle cx="28" cy="0" r="2" fill="#FFFFFF" opacity=".85"/>'
        '<circle cx="0" cy="28" r="2" fill="#FFFFFF" opacity=".85"/><circle cx="28" cy="28" r="2" fill="#FFFFFF" opacity=".85"/>'
        '<path d="M14 2 L14 9 M14 19 L14 26 M2 14 L9 14 M19 14 L26 14" stroke="#FFFFFF" stroke-width=".9" opacity=".7"/>'
        '</pattern>'
        '<linearGradient id="laceBg" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#F2D6DC"/><stop offset="1" stop-color="#EDC7D0"/></linearGradient>'
    )
    m = w * 0.13
    top = h * 0.30
    r = (w - 2 * m) / 2
    arch = f"M{m:.1f} {h} L{m:.1f} {top:.1f} A{r:.1f} {r:.1f} 0 0 1 {w-m:.1f} {top:.1f} L{w-m:.1f} {h}"
    inner_m = m + 26
    ir = (w - 2 * inner_m) / 2
    inner = f"M{inner_m:.1f} {h} L{inner_m:.1f} {top:.1f} A{ir:.1f} {ir:.1f} 0 0 1 {w-inner_m:.1f} {top:.1f} L{w-inner_m:.1f} {h}"
    b = [
        f'<rect width="{w}" height="{h}" fill="url(#laceBg)"/>',
        f'<rect width="{w}" height="{h}" fill="url(#laceDots)"/>',
        f'<path d="{arch}" fill="#FFFFFF" fill-opacity=".55"/>',
        f'<path d="{arch}" fill="none" stroke="#FFFFFF" stroke-width="30" stroke-dasharray="0 26" stroke-linecap="round"/>',
        f'<path d="{arch}" fill="#F3ECE4"/>',
        f'<path d="{inner}" fill="none" stroke="#A57C3C" stroke-opacity=".45" stroke-width="1.4"/>',
        f'<path d="{arch}" fill="none" stroke="#E8CBD1" stroke-width="3"/>',
    ]
    write(name, w, h, "".join(b), defs)


def couple_strip():
    w, h = 736, 618
    defs = (
        '<linearGradient id="gown" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#F3C3CF"/><stop offset="1" stop-color="#D9849C"/></linearGradient>'
        '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#F3ECE4" stop-opacity="0"/><stop offset=".55" stop-color="#F3ECE4" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#F7DCE3" stop-opacity=".9"/></linearGradient>'
    )
    rng = random.Random(3)
    b = [f'<rect width="{w}" height="{h}" fill="url(#fade)"/>']
    # groom (black suit)
    b.append('<g fill="#2A1A20">'
             '<circle cx="408" cy="232" r="21"/>'
             '<path d="M392 222 q16 -22 34 -2 q-4 -16 -18 -16 q-14 0 -16 18Z"/>'
             '<path d="M374 268 q34 -16 68 0 l10 120 l-10 4 l-6 160 l-22 0 l-6 -150 l-6 150 l-22 0 l-6 -164 l-10 -4Z"/>'
             '</g>'
             '<path d="M402 262 l6 22 l6 -22Z" fill="#FFF8F2"/>'
             '<path d="M404 266 l4 6 l4 -6Z" fill="#8E3554"/>')
    # bride (pink gown + veil)
    b.append('<path d="M330 236 q-40 40 -64 300 l60 0 q-6 -150 22 -270Z" fill="#FFFFFF" opacity=".6"/>'
             '<circle cx="340" cy="244" r="18" fill="#F1D3C4"/>'
             '<path d="M322 240 q4 -26 30 -20 q12 6 8 20 q-4 -12 -20 -10 q-12 2 -18 10Z" fill="#3A2229"/>'
             '<circle cx="330" cy="228" r="7" fill="#FFFFFF"/>'
             '<path d="M326 266 q14 -6 28 0 l4 56 q-2 6 -18 6 q-16 0 -18 -6Z" fill="#F3C3CF"/>'
             '<path d="M352 272 q22 12 40 26 l-4 6 q-22 -10 -38 -18Z" fill="#F1D3C4"/>'
             '<path d="M322 322 l36 0 q50 140 76 236 l-190 0 q34 -110 78 -236Z" fill="url(#gown)"/>'
             '<path d="M330 340 q-20 100 -50 210 M342 340 q0 110 -8 214 M352 340 q30 110 54 216" '
             'stroke="#C4607F" stroke-opacity=".4" stroke-width="2" fill="none"/>')
    # butterflies
    for x, y, s in [(190, 150, 1), (560, 110, .8), (620, 230, .6)]:
        b.append(f'<g transform="translate({x} {y}) scale({s})" fill="{PETAL}" opacity=".85">'
                 '<path d="M0 0 C-18 -24 -34 -6 -20 6 C-30 14 -14 26 0 4Z"/>'
                 '<path d="M0 0 C18 -24 34 -6 20 6 C30 14 14 26 0 4Z"/>'
                 '<path d="M0 -6 L0 10" stroke="#5A1A30" stroke-width="2"/></g>')
    # flower bed
    for i in range(26):
        x = rng.uniform(-20, w + 20)
        y = rng.uniform(470, 600)
        b.append(leaf(x, y, rng.uniform(50, 90), rng.uniform(180, 360)))
    for i in range(40):
        x = rng.uniform(-30, w + 30)
        edge = min(x, w - x)
        y = rng.uniform(430, 600) - max(0, 120 - edge) * 1.2
        sym = rng.choice(["rose", "roseDeep", "roseWhite", "rose"])
        s = rng.uniform(55, 110) + max(0, 150 - edge) * 0.4
        if 230 < x < 470 and y < 520:
            y = rng.uniform(530, 600)
        b.append(use(sym, x, y, s, rng.uniform(0, 70)))
    for i in range(22):
        b.append(use("blossom", rng.uniform(0, w), rng.uniform(450, 600), rng.uniform(22, 34), rng.uniform(0, 70)))
    write("couple-strip", w, h, "".join(b), defs)


def petals():
    w, h = 800, 800
    rng = random.Random(5)
    b = []
    for i in range(60):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        s = rng.uniform(10, 28)
        col = rng.choice([PETAL, BLUSH, "#D98AA0", "#F4CBD5", "#FFFFFF"])
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s*0.55:.1f}" ry="{s:.1f}" fill="{col}" '
                 f'opacity="{rng.uniform(.35, .8):.2f}" transform="rotate({rng.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>')
    write("petals", w, h, "".join(b))


def torn_edge(points, rng, amp):
    out = []
    for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
        steps = int(max(abs(x2 - x1), abs(y2 - y1)) / 9) + 1
        for s in range(steps):
            t = s / steps
            out.append((x1 + (x2 - x1) * t + rng.uniform(-amp, amp), y1 + (y2 - y1) * t + rng.uniform(-amp, amp)))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in out) + "Z"


def petal_paper(name, w, h):
    rng = random.Random(9)
    defs = ('<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>'
            '<filter id="shadow" x="-10%" y="-10%" width="120%" height="120%">'
            '<feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#5A1A30" flood-opacity=".25"/></filter>'
            '<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#FBE4E9"/><stop offset="1" stop-color="#F4CFD8"/></linearGradient>')
    b = [f'<rect width="{w}" height="{h}" fill="#D9C9E3"/>', '<g filter="url(#soft)">']
    for i in range(900):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        col = rng.choice(["#B9A6D6", "#A9BCE0", "#E7B9CC", "#F3DCE7", "#C7D5EE", "#FFFFFF"])
        r = rng.uniform(8, 18)
        b.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({rng.uniform(0,90):.0f})" fill="{col}" opacity=".85">'
                 f'<rect x="{-r:.1f}" y="{-r:.1f}" width="{r:.1f}" height="{r:.1f}" rx="{r*0.45:.1f}"/>'
                 f'<rect x="0" y="0" width="{r:.1f}" height="{r:.1f}" rx="{r*0.45:.1f}"/>'
                 f'<rect x="{-r:.1f}" y="0" width="{r:.1f}" height="{r:.1f}" rx="{r*0.45:.1f}"/>'
                 f'<rect x="0" y="{-r:.1f}" width="{r:.1f}" height="{r:.1f}" rx="{r*0.45:.1f}"/></g>')
    b.append("</g>")
    mx, top, bot = w * 0.1, h * 0.06, h * 0.94
    pts = [(mx, top), (w - mx, top), (w - mx, bot), (mx, bot)]
    b.append(f'<path d="{torn_edge(pts, rng, 4)}" fill="#FFFFFF" filter="url(#shadow)"/>')
    pts2 = [(mx + 8, top + 8), (w - mx - 8, top + 8), (w - mx - 8, bot - 8), (mx + 8, bot - 8)]
    b.append(f'<path d="{torn_edge(pts2, rng, 3)}" fill="url(#paper)"/>')
    write(name, w, h, "".join(b), defs)


def rose_paper():
    w, h = 800, 800
    rng = random.Random(21)
    defs = ('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="2"/>'
            '<feColorMatrix values="0 0 0 0 .55  0 0 0 0 .2  0 0 0 0 .3  0 0 0 .08 0"/></filter>')
    b = [f'<rect width="{w}" height="{h}" fill="#EFC3CE"/>']
    for i in range(14):
        b.append(use("rose", rng.uniform(0, w), rng.uniform(0, h), rng.uniform(90, 180), rng.uniform(0, 90), .18))
    b.append(f'<rect width="{w}" height="{h}" filter="url(#grain)"/>')
    write("rose-paper", w, h, "".join(b), defs)


def big_bloom(cx, cy, scale, opacity):
    b = [f'<g transform="translate({cx} {cy}) scale({scale})" opacity="{opacity}" filter="url(#wash)">']
    for count, length, width, fill, offset in [(8, 300, 170, BLUSH, 0), (7, 230, 140, "#E49AB0", 20),
                                               (6, 160, 100, PETAL, 8), (5, 90, 60, "#A9425F", 40)]:
        for i in range(count):
            b.append(f'<path d="{petal_path(length, width)}" fill="{fill}" fill-opacity=".55" '
                     f'transform="rotate({offset + i*360/count:.1f})"/>')
    b.append("</g>")
    return "".join(b)


WASH = ('<filter id="wash" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>'
        '<filter id="blur40" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>')


def blooms():
    w, h = 736, 1308
    b = [f'<rect width="{w}" height="{h}" fill="#F7E9EA"/>', big_bloom(368, 470, 1.15, .75),
         big_bloom(90, 1180, .55, .5), big_bloom(680, 120, .4, .45)]
    write("blooms", w, h, "".join(b), WASH)


def watercolour():
    w, h = 736, 1308
    rng = random.Random(13)
    b = [f'<rect width="{w}" height="{h}" fill="#FAEEEE"/>', '<g filter="url(#blur40)">']
    for x, y, r, c in [(60, 80, 220, "#F0B4C4"), (700, 160, 200, "#F6CFB8"), (650, 1180, 260, "#EBA3B8"),
                       (80, 1240, 240, "#F4C6D2"), (720, 650, 140, "#F7D9CF"), (20, 640, 130, "#EFC0CC")]:
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".85"/>')
    b.append("</g>")
    for i in range(30):
        x, y = rng.choice([rng.uniform(0, 180), rng.uniform(556, 736)]), rng.uniform(0, h)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(2, 7):.1f}" fill="{PETAL}" opacity="{rng.uniform(.15,.4):.2f}"/>')
    write("watercolour", w, h, "".join(b), WASH)


def bloom():
    w, h = 736, 1308
    b = [f'<rect width="{w}" height="{h}" fill="#F8ECEA"/>', big_bloom(640, 520, 1.25, .7),
         big_bloom(560, 1180, .6, .5), big_bloom(80, 120, .35, .35)]
    write("bloom", w, h, "".join(b), WASH)


if __name__ == "__main__":
    lace("lace", 736, 1266)
    lace("lace-tall", 736, 1600)
    couple_strip()
    petals()
    petal_paper("petal-paper", 831, 1248)
    petal_paper("petal-paper-tall", 831, 1600)
    rose_paper()
    blooms()
    watercolour()
    bloom()
    print("svg written to", OUT)
