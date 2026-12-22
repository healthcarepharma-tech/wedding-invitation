"""Original SVG elements (painted blossoms, crepe fabric flower, watercolour background) -> svg-elements/.

Run:  python3 tools/make_svg_elements.py && bash tools/render_assets.sh
"""
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "svg-elements")
os.makedirs(OUT, exist_ok=True)


def save(name, w, h, defs, body, extra_attrs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{w}" height="{h}" viewBox="0 0 {w} {h}"{extra_attrs}>\n<defs>{defs}</defs>\n{body}\n</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def use(sym, x, y, size, rot=0, opacity=1):
    return (f'<use href="#{sym}" xlink:href="#{sym}" x="{-size / 2:.1f}" y="{-size / 2:.1f}" width="{size:.1f}" '
            f'height="{size:.1f}" opacity="{opacity}" transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"/>')


# ---------------------------------------------------------------------------
# Painted blossom: 5 broad, slightly ruffled petals, veins, long gold stamens
# ---------------------------------------------------------------------------
def broad_petal(rng, length=64, width=36):
    """Rounded petal with a softly ruffled tip, base at 0,0 pointing up."""
    tip = []
    n = 9
    for i in range(n + 1):
        t = i / n
        ang = math.pi * (1 - t)
        r = 1 + rng.uniform(-.06, .05)
        tip.append((math.cos(ang) * width * .78 * r, -length * .72 - math.sin(ang) * length * .28 * r))
    d = f"M0 0 C{-width * .7:.1f} {-length * .12:.1f} {-width * 1.02:.1f} {-length * .5:.1f} {tip[0][0]:.1f} {tip[0][1]:.1f} "
    d += " ".join(f"L{x:.1f} {y:.1f}" for x, y in tip[1:])
    d += f" C{width * 1.02:.1f} {-length * .5:.1f} {width * .7:.1f} {-length * .12:.1f} 0 0Z"
    return d


def blossom_symbol(sid, seed, light, mid, deep):
    rng = random.Random(seed)
    g = [f'<radialGradient id="{sid}G" cx="0" cy="0" r="70" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="{deep}"/><stop offset=".38" stop-color="{mid}"/>'
         f'<stop offset=".8" stop-color="{light}"/><stop offset="1" stop-color="{mid}"/></radialGradient>',
         f'<symbol id="{sid}" viewBox="-75 -75 150 150" overflow="visible"><g filter="url(#paint)">']
    for i in range(5):
        a = i * 72 + rng.uniform(-9, 9)
        s = rng.uniform(.9, 1.08)
        g.append(f'<g transform="rotate({a:.1f}) scale({s:.2f})">'
                 f'<path d="{broad_petal(rng)}" fill="url(#{sid}G)" stroke="{deep}" stroke-width="1.6" '
                 f'stroke-opacity=".45"/>')
        for k in range(6):
            x = rng.uniform(-22, 22)
            g.append(f'<path d="M0 -6 Q{x * .5:.1f} {-30 + rng.uniform(-4, 4):.1f} {x:.1f} {-56 + abs(x) * .3:.1f}" '
                     f'stroke="{deep}" stroke-width=".8" stroke-opacity=".32" fill="none"/>')
        g.append("</g>")
    g.append("</g>")
    g.append(f'<circle r="13" fill="{deep}" opacity=".7" filter="url(#soft2)"/>')
    for i in range(24):
        a = math.radians(i * 15 + rng.uniform(-6, 6))
        r = rng.uniform(15, 27)
        bend = rng.uniform(-4, 4)
        x2, y2 = math.cos(a) * r, math.sin(a) * r
        g.append(f'<path d="M0 0 Q{x2 * .5 + bend:.1f} {y2 * .5 - bend:.1f} {x2:.1f} {y2:.1f}" stroke="#F4E2B8" '
                 f'stroke-width=".9" fill="none" opacity=".9"/>'
                 f'<ellipse cx="{x2:.1f}" cy="{y2:.1f}" rx="2.3" ry="1.6" fill="#C9963F" '
                 f'transform="rotate({math.degrees(a):.0f} {x2:.1f} {y2:.1f})"/>')
    g.append('<circle r="5" fill="#B7A04E"/><circle r="2.4" fill="#E9D58A"/></symbol>')
    return "".join(g)


BLOSSOM_DEFS = (
    '<filter id="paint" x="-25%" y="-25%" width="150%" height="150%">'
    '<feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="6" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G" result="d"/>'
    '<feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="12" result="m"/>'
    '<feColorMatrix in="m" values="0 0 0 0 1  0 0 0 0 .92  0 0 0 0 .94  0 0 0 -.9 .45" result="spots"/>'
    '<feComposite in="spots" in2="d" operator="in" result="s"/>'
    '<feMerge><feMergeNode in="d"/><feMergeNode in="s"/></feMerge></filter>'
    '<filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>'
    + blossom_symbol("bA", 1, "#D97A93", "#B8486A", "#86253F")
    + blossom_symbol("bB", 2, "#E38FA6", "#C25677", "#8E2A47")
    + blossom_symbol("bC", 3, "#CF6C88", "#AA3B5D", "#7A1F3A")
    + '<symbol id="bud" viewBox="-20 -40 40 60" overflow="visible"><g filter="url(#paint)">'
      '<path d="M0 -36 C15 -26 14 -6 0 6 C-14 -6 -15 -26 0 -36Z" fill="#B8486A"/>'
      '<path d="M0 -30 C6 -22 6 -8 0 2" stroke="#E38FA6" stroke-width="2" fill="none" opacity=".6"/></g>'
      '<path d="M0 6 C-7 1 -11 -7 -9 -14 M0 6 C7 1 11 -7 9 -14 M0 6 L0 20" stroke="#7E4A45" stroke-width="1.6" fill="none"/>'
      '</symbol>'
)


def corner_cluster():
    """Big painted blossoms bleeding off the top-right corner of a 400 x 400 box."""
    return "".join([
        '<path d="M400 270 C340 240 280 200 240 130" stroke="#7E4A45" stroke-width="2.2" fill="none" opacity=".55"/>',
        use("bud", 95, 30, 56, -70),
        use("bC", 175, 70, 220, 18),
        use("bA", 320, 95, 330, 40),
        use("bB", 370, 300, 250, 10),
        use("bud", 230, 300, 52, -130),
    ])


def blossom_single():
    save("blossom.svg", 160, 160, BLOSSOM_DEFS, use("bA", 80, 80, 150))


def blossom_corners():
    save("blossom-corner-top-right.svg", 400, 400, BLOSSOM_DEFS, corner_cluster())
    save("blossom-corner-bottom-left.svg", 400, 400, BLOSSOM_DEFS,
         f'<g transform="rotate(180 200 200)">{corner_cluster()}</g>')


# ---------------------------------------------------------------------------
# Crepe-paper flower: lobed fan petals, lit crinkle texture, see-through layers
# ---------------------------------------------------------------------------
def fan_petal(rng, length, width, lobes):
    """Fan-shaped petal, base at 0,0 pointing up, with a wavy lobed top edge."""
    l, w = length, width
    d = (f"M0 0 C{-w * .32:.1f} {-l * .18:.1f} {-w * .62:.1f} {-l * .45:.1f} "
         f"{-w * .56:.1f} {-l * .78:.1f} ")
    x0, y0 = -w * .56, -l * .78
    span = w * 1.12
    for i in range(lobes):
        x1 = x0 + span / lobes
        peak = -l * rng.uniform(.95, 1.05) - rng.uniform(0, l * .06)
        dip = -l * rng.uniform(.8, .88)
        mx = (x0 + x1) / 2 + rng.uniform(-4, 4)
        d += (f"C{x0 - 2:.1f} {peak:.1f} {mx - span / lobes * .2:.1f} {peak - l * .04:.1f} {mx:.1f} {peak:.1f} "
              f"C{mx + span / lobes * .2:.1f} {peak + l * .02:.1f} {x1 + 2:.1f} {peak:.1f} {x1:.1f} "
              f"{(dip if i < lobes - 1 else -l * .78):.1f} ")
        x0 = x1
    d += f"C{w * .62:.1f} {-l * .45:.1f} {w * .32:.1f} {-l * .18:.1f} 0 0Z"
    return d


def petal_body(rng, pid, petal, ln, wd, grad, op):
    """One crepe petal: gradient fill, fanned pleat lines and paper grain, clipped to the petal."""
    out = [f'<clipPath id="{pid}"><path d="{petal}"/></clipPath>',
           f'<g clip-path="url(#{pid})" opacity="{op}">',
           f'<path d="{petal}" fill="url(#{grad})"/>',
           '<g filter="url(#pleatBlur)">']
    n = int(wd / 3.2)
    for k in range(n):
        t = k / max(1, n - 1) - .5
        ang = t * 70 + rng.uniform(-2.5, 2.5)
        x2 = math.sin(math.radians(ang)) * ln * 1.1
        y2 = -math.cos(math.radians(ang)) * ln * 1.1
        bend = rng.uniform(-6, 6)
        col = "#FBE0EA" if k % 2 else "#8E3D66"
        out.append(f'<path d="M0 0 Q{x2 * .5 + bend:.1f} {y2 * .5:.1f} {x2:.1f} {y2:.1f}" stroke="{col}" '
                   f'stroke-width="{rng.uniform(1.1, 2.2):.1f}" stroke-opacity="{rng.uniform(.14, .3):.2f}" fill="none"/>')
    out.append('</g>')
    out.append(f'<rect x="{-wd:.0f}" y="{-ln * 1.1:.0f}" width="{wd * 2:.0f}" height="{ln * 1.2:.0f}" '
               'filter="url(#grain)" opacity=".22" style="mix-blend-mode:multiply"/>')
    out.append('</g>')
    out.append(f'<path d="{petal}" fill="none" stroke="#F8D2E0" stroke-width="2.2" stroke-opacity=".55"/>')
    out.append(f'<path d="{petal}" fill="none" stroke="#83355D" stroke-width=".7" stroke-opacity=".3"/>')
    return "".join(out)


def fabric_flower():
    rng = random.Random(33)
    w, h = 580, 526
    defs = [
        '<radialGradient id="pOuter" cx="0" cy="0" r="200" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#7E2E58"/><stop offset=".35" stop-color="#AE5482"/>'
        '<stop offset=".75" stop-color="#CC78A0"/><stop offset="1" stop-color="#DE93B4"/></radialGradient>',
        '<radialGradient id="pMid" cx="0" cy="0" r="140" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#7A2C55"/><stop offset=".45" stop-color="#B85E8B"/>'
        '<stop offset="1" stop-color="#E09CB9"/></radialGradient>',
        '<radialGradient id="pInner" cx="0" cy="0" r="80" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#6E2650"/><stop offset=".5" stop-color="#BC6890"/>'
        '<stop offset="1" stop-color="#EBADC6"/></radialGradient>',
        '<filter id="pleatBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation=".7"/></filter>',
        '<filter id="grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
        '<feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="5" result="n"/>'
        '<feDiffuseLighting in="n" surfaceScale="1.2" diffuseConstant="1" lighting-color="#fff">'
        '<feDistantLight azimuth="225" elevation="60"/></feDiffuseLighting>'
        '</filter>',
        '<filter id="layerShadow" x="-10%" y="-10%" width="120%" height="125%">'
        '<feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#4A1530" flood-opacity=".4"/></filter>',
        '<filter id="warp" x="-10%" y="-10%" width="120%" height="120%">'
        '<feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="44" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G"/></filter>',
        '<filter id="flShadow" x="-15%" y="-15%" width="130%" height="140%">'
        '<feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#5A1A30" flood-opacity=".35"/></filter>',
    ]
    b = [f'<g filter="url(#flShadow)"><g filter="url(#warp)"><g transform="translate({w / 2} {h / 2 + 4})">']
    layers = [(7, 188, 200, 3, "pOuter", 0, .97), (7, 160, 175, 3, "pOuter", 26, .95),
              (6, 128, 145, 3, "pMid", 10, .94), (6, 96, 115, 2, "pMid", 38, .93),
              (5, 66, 84, 2, "pInner", 18, .95), (5, 42, 58, 2, "pInner", 52, .97)]
    pid = 0
    for count, length, width, lobes, grad, off, op in layers:
        b.append('<g filter="url(#layerShadow)">')
        for i in range(count):
            a = off + i * 360 / count + rng.uniform(-12, 12)
            ln = length * rng.uniform(.86, 1.06) * (1.07 if 45 < (a % 180) < 135 else .95)
            wd = width * rng.uniform(.85, 1.08)
            petal = fan_petal(rng, ln, wd, lobes)
            pid += 1
            b.append(f'<g transform="rotate({a:.1f})">{petal_body(rng, f"cp{pid}", petal, ln, wd, grad, op)}</g>')
        b.append('</g>')
    b.append('<g filter="url(#layerShadow)">')
    for i in range(9):
        r = 22 - i * 2
        pid += 1
        petal = fan_petal(rng, r * 1.6, r * 1.9, 1)
        b.append(f'<g transform="rotate({i * 47}) translate(0 {-r * .35:.1f})">'
                 f'{petal_body(rng, f"cp{pid}", petal, r * 1.6, r * 1.9, "pInner", .97)}</g>')
    b.append('</g><circle r="6" fill="#6A2048" opacity=".6"/></g></g></g>')
    save("fabric-flower.svg", w, h, "".join(defs), "".join(b))


# ---------------------------------------------------------------------------
# Watercolour background: composed pink/mauve washes, white space, sketched flowers
# ---------------------------------------------------------------------------
LINE = "#B98593"


def wash_filter(fid, seed, scale, blur):
    """Organic watercolour wash: feathered edges, mottled pigment, faint darker rim."""
    return (f'<filter id="{fid}" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB">'
            f'<feTurbulence type="fractalNoise" baseFrequency=".007" numOctaves="5" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="3" seed="{seed + 1}" result="m"/>'
            '<feColorMatrix in="m" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.6 0 0 0 -.75" result="mask"/>'
            '<feComposite in="d" in2="mask" operator="in" result="dm"/>'
            f'<feGaussianBlur in="dm" stdDeviation="{blur}" result="soft"/>'
            '<feMorphology in="dm" operator="erode" radius="4" result="er"/>'
            '<feComposite in="dm" in2="er" operator="out" result="rim"/>'
            '<feGaussianBlur in="rim" stdDeviation="3" result="rimSoft"/>'
            '<feColorMatrix in="rimSoft" values=".8 0 0 0 0  0 .66 0 0 0  0 0 .74 0 0  0 0 0 .16 0" result="rimDark"/>'
            '<feMerge><feMergeNode in="soft"/><feMergeNode in="rimDark"/></feMerge></filter>')


def lily(rng, x, y, s, rot, fill=False):
    """Line-drawn lily: six long pointed petals, curling tips and stamens."""
    g = [f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s:.2f})">']
    for i in range(6):
        a = -165 + i * 30 + rng.uniform(-7, 7)
        ln = rng.uniform(80, 120)
        wd = rng.uniform(11, 17)
        curl = rng.uniform(-14, 14)
        d = (f"M0 0 C{wd:.0f} {-ln * .35:.0f} {wd * .8:.0f} {-ln * .75:.0f} {curl:.0f} {-ln:.0f} "
             f"C{-wd * .8:.0f} {-ln * .75:.0f} {-wd:.0f} {-ln * .35:.0f} 0 0Z")
        g.append(f'<g transform="rotate({a + 90:.0f})">')
        if fill:
            g.append(f'<path d="{d}" fill="#F0BFCB" fill-opacity=".45"/>')
        g.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.3" stroke-opacity=".55"/>'
                 f'<path d="M0 -6 Q{curl * .3:.0f} {-ln * .5:.0f} {curl * .8:.0f} {-ln * .9:.0f}" stroke="{LINE}" '
                 'stroke-width=".7" stroke-opacity=".4" fill="none"/></g>')
    for i in range(6):
        a = math.radians(-90 + rng.uniform(-35, 35))
        r = rng.uniform(45, 75)
        ex, ey = math.cos(a) * r, math.sin(a) * r
        g.append(f'<path d="M0 0 Q{ex * .4 + 5:.0f} {ey * .5:.0f} {ex:.0f} {ey:.0f}" stroke="{LINE}" stroke-width=".8" '
                 f'stroke-opacity=".5" fill="none"/><ellipse cx="{ex:.0f}" cy="{ey:.0f}" rx="2.6" ry="1.4" '
                 f'fill="{LINE}" fill-opacity=".55" transform="rotate({math.degrees(a):.0f} {ex:.0f} {ey:.0f})"/>')
    g.append("</g>")
    return "".join(g)


def blossom_sketch(rng, x, y, s, rot):
    """Five-petal blossom: pale pink fill with a loose double outline."""
    g = [f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s:.2f})">']
    for i in range(5):
        a = i * 72 + rng.uniform(-6, 6)
        d = "M0 0 C-24 -10 -30 -44 -12 -56 C-5 -60 0 -54 0 -50 C0 -54 5 -60 12 -56 C30 -44 24 -10 0 0Z"
        g.append(f'<g transform="rotate({a:.0f})"><path d="{d}" fill="#F3C7D2" fill-opacity=".5"/>'
                 f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.2" stroke-opacity=".5"/>'
                 f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width=".7" stroke-opacity=".3" '
                 f'transform="rotate(4) scale(.96)"/></g>')
    for i in range(10):
        a = math.radians(i * 36)
        g.append(f'<line x1="0" y1="0" x2="{math.cos(a) * 16:.0f}" y2="{math.sin(a) * 16:.0f}" stroke="{LINE}" '
                 f'stroke-width=".7" stroke-opacity=".55"/><circle cx="{math.cos(a) * 16:.0f}" cy="{math.sin(a) * 16:.0f}" '
                 f'r="1.6" fill="{LINE}" fill-opacity=".6"/>')
    g.append("</g>")
    return "".join(g)


def stem(rng, x1, y1, x2, y2, leaves=2):
    mx, my = (x1 + x2) / 2 + rng.uniform(-90, 90), (y1 + y2) / 2
    out = [f'<path d="M{x1:.0f} {y1:.0f} Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}" stroke="{LINE}" '
           f'stroke-width="{rng.uniform(1, 1.6):.1f}" stroke-opacity=".45" fill="none"/>']
    for k in range(leaves):
        t = rng.uniform(.25, .75)
        lx = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t ** 2 * x2
        ly = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t ** 2 * y2
        la = math.radians(rng.choice([-1, 1]) * rng.uniform(30, 60) - 90)
        ll = rng.uniform(70, 140)
        ex, ey = lx + math.cos(la) * ll, ly + math.sin(la) * ll
        nx, ny = -(ey - ly) * .2, (ex - lx) * .2
        cx, cy = (lx + ex) / 2, (ly + ey) / 2
        out.append(f'<path d="M{lx:.0f} {ly:.0f} Q{cx + nx:.0f} {cy + ny:.0f} {ex:.0f} {ey:.0f} '
                   f'Q{cx - nx:.0f} {cy - ny:.0f} {lx:.0f} {ly:.0f}Z" fill="#EDC0CB" fill-opacity=".2" '
                   f'stroke="{LINE}" stroke-width="1" stroke-opacity=".4"/>')
    return "".join(out)


def painted_flower(rng, x, y, size, col, op, petals=6, rot=0):
    """Large see-through watercolour flower: overlapping soft petals with pooled edges."""
    g = [f'<g transform="translate({x} {y}) rotate({rot})" opacity="{op}" filter="url(#petalWash)">']
    for i in range(petals):
        a = i * 360 / petals + rng.uniform(-12, 12)
        ln = size * rng.uniform(.75, 1.05)
        wd = ln * rng.uniform(.55, .75)
        d = (f"M0 0 C{-wd:.0f} {-ln * .2:.0f} {-wd * 1.05:.0f} {-ln * .85:.0f} {-wd * .2:.0f} {-ln:.0f} "
             f"C{wd * .15:.0f} {-ln * 1.04:.0f} {wd * .6:.0f} {-ln * .96:.0f} {wd * .85:.0f} {-ln * .8:.0f} "
             f"C{wd * 1.05:.0f} {-ln * .5:.0f} {wd * .7:.0f} {-ln * .15:.0f} 0 0Z")
        g.append(f'<path d="{d}" fill="{col}" fill-opacity="{rng.uniform(.35, .6):.2f}" transform="rotate({a:.0f})"/>')
    g.append("</g>")
    return "".join(g)


def watercolour_background():
    rng = random.Random(4)
    w, h = 1280, 800
    defs = (wash_filter("washA", 7, 170, 14) + wash_filter("washB", 23, 130, 8) + wash_filter("washC", 41, 210, 24)
            + '<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="9"/>'
              '<feColorMatrix values="0 0 0 0 .55  0 0 0 0 .35  0 0 0 0 .4  0 0 0 .06 0"/></filter>'
            + '<filter id="whiteOut" x="-40%" y="-40%" width="180%" height="180%">'
              '<feTurbulence type="fractalNoise" baseFrequency=".01" numOctaves="4" seed="77" result="n"/>'
              '<feDisplacementMap in="SourceGraphic" in2="n" scale="140" xChannelSelector="R" yChannelSelector="G" result="d"/>'
              '<feGaussianBlur in="d" stdDeviation="14"/></filter>'
            + '<filter id="petalWash" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">'
              '<feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="3" seed="61" result="n"/>'
              '<feDisplacementMap in="SourceGraphic" in2="n" scale="26" xChannelSelector="R" yChannelSelector="G" result="d"/>'
              '<feGaussianBlur in="d" stdDeviation="3" result="soft"/>'
              '<feMorphology in="d" operator="erode" radius="3" result="er"/>'
              '<feComposite in="d" in2="er" operator="out" result="rim"/>'
              '<feGaussianBlur in="rim" stdDeviation="1.5" result="rimS"/>'
              '<feColorMatrix in="rimS" values=".8 0 0 0 0  0 .65 0 0 0  0 0 .72 0 0  0 0 0 .35 0" result="rimD"/>'
              '<feMerge><feMergeNode in="soft"/><feMergeNode in="rimD"/></feMerge></filter>')
    b = [f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>']
    # large soft mauve-pink masses (composition: heavy top-left, top band, lower-left, bottom centre)
    masses = [
        ("washC", "#E8A9BA", .9, [(180, 120, 300, 210), (430, 40, 260, 120), (80, 420, 230, 260),
                                   (640, 120, 240, 150), (380, 690, 300, 170), (900, 60, 240, 110)]),
        ("washA", "#D88AA2", .85, [(250, 260, 210, 170), (120, 640, 200, 150), (560, 520, 170, 120),
                                  (820, 230, 150, 110), (1010, 140, 140, 90)]),
        ("washB", "#D58FA6", .6, [(330, 170, 120, 90), (60, 300, 120, 140), (470, 610, 140, 80),
                                   (700, 40, 120, 60)]),
        ("washC", "#BFB2C0", .85, [(860, 330, 170, 130), (640, 520, 190, 130), (500, 330, 130, 170), (640, 760, 220, 90)]),
        ("washA", "#F3D2DB", .7, [(1150, 760, 230, 140), (980, 560, 160, 120), (1220, 40, 160, 120)]),
    ]
    for fid, col, op, blobs in masses:
        b.append(f'<g filter="url(#{fid})" opacity="{op}">')
        for x, y, rx, ry in blobs:
            b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" '
                     f'transform="rotate({rng.uniform(-25, 25):.0f} {x} {y})"/>')
        b.append("</g>")
    # big see-through painted flowers
    b.append(painted_flower(rng, 400, 430, 170, "#D9CCD6", .9, 7, 10))
    b.append(painted_flower(rng, 1110, 640, 150, "#EDB4C4", .85, 6, 25))
    b.append(painted_flower(rng, 650, 60, 130, "#E9AFC0", .75, 6, -15))
    b.append(painted_flower(rng, 160, 560, 150, "#E3A3B6", .8, 6, 40))
    b.append(painted_flower(rng, 1180, 150, 110, "#F0C3CF", .7, 5, 0))
    b.append(painted_flower(rng, 870, 690, 120, "#E8B9C6", .6, 6, 15))
    # bright white open space (right side and around the centre)
    b.append('<g filter="url(#whiteOut)" fill="#FFFFFF">'
             '<ellipse cx="1050" cy="380" rx="200" ry="170" opacity=".95"/>'
             '<ellipse cx="760" cy="330" rx="90" ry="140" opacity=".7"/>'
             '<ellipse cx="1240" cy="470" rx="120" ry="130" opacity=".9"/>'
             '<ellipse cx="900" cy="700" rx="140" ry="80" opacity=".6"/></g>')
    # sketched flowers and stems
    b.append(stem(rng, 270, 800, 250, 40, 3))
    b.append(stem(rng, 140, 800, 330, 120, 2))
    b.append(stem(rng, 420, 800, 380, 90, 2))
    b.append(stem(rng, 600, 800, 640, 470, 2))
    b.append(stem(rng, 1080, 800, 1050, 560, 2))
    b.append(stem(rng, 1180, 800, 1120, 520, 1))
    b.append(stem(rng, 980, 0, 1060, 230, 2))
    b.append(lily(rng, 250, 40, 1.0, -10))
    b.append(lily(rng, 330, 120, .8, 20))
    b.append(lily(rng, 380, 90, .7, -25, fill=True))
    b.append(lily(rng, 1060, 230, .75, 160, fill=True))
    b.append(blossom_sketch(rng, 1050, 545, 1.05, 10))
    b.append(blossom_sketch(rng, 1120, 600, .85, 40))
    b.append(blossom_sketch(rng, 1150, 520, .7, -20))
    b.append(blossom_sketch(rng, 640, 470, .6, 15))
    b.append(blossom_sketch(rng, 380, 230, .55, 30))
    # dense wiry sketch strokes, top-left
    for _ in range(26):
        x0, y0 = rng.uniform(120, 460), rng.uniform(260, 520)
        x1, y1 = x0 + rng.uniform(-160, 160), y0 - rng.uniform(180, 420)
        b.append(f'<path d="M{x0:.0f} {y0:.0f} C{x0 + rng.uniform(-80, 80):.0f} {y0 - 120:.0f} '
                 f'{x1 + rng.uniform(-80, 80):.0f} {y1 + 100:.0f} {x1:.0f} {y1:.0f}" stroke="{LINE}" '
                 f'stroke-width="{rng.uniform(.6, 1.2):.1f}" stroke-opacity="{rng.uniform(.25, .5):.2f}" fill="none"/>')
    # paint splatter right of the envelope
    for cx, cy, n in [(950, 400, 30), (1000, 330, 14), (880, 470, 12)]:
        for _ in range(n):
            b.append(f'<circle cx="{cx + rng.gauss(0, 26):.0f}" cy="{cy + rng.gauss(0, 30):.0f}" '
                     f'r="{rng.uniform(.8, 3.6):.1f}" fill="#C88598" opacity="{rng.uniform(.25, .6):.2f}"/>')
    b.append(f'<rect width="{w}" height="{h}" filter="url(#paper)"/>')
    save("watercolour-background.svg", w, h, defs, "".join(b), ' preserveAspectRatio="xMidYMid slice"')


if __name__ == "__main__":
    blossom_single()
    blossom_corners()
    fabric_flower()
    watercolour_background()
    print("written to", OUT)
