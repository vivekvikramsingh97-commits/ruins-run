"""Ruins Run app icon: a mossy stone archway at golden hour with Mossflit flying through.
Drawn on a 64x64 pixel grid and scaled up with nearest-neighbour so it matches the 32px sprites.
Run from the repo root: python3 tools/make_icon.py
"""
import math, os
from PIL import Image, ImageDraw

G = 64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'outputs', 'assets', 'icons')
SPRITE = os.path.join(ROOT, 'outputs', 'assets', 'creatures', '001_mossflit.png')

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def ramp(stops, t, x, y):
    """Pick a colour from a stepped palette with ordered dithering between steps."""
    t = max(0.0, min(1.0, t)) * (len(stops) - 1)
    i = int(t); f = t - i
    if i >= len(stops) - 1: return stops[-1]
    return stops[i + 1] if f * 16 > BAYER[y % 4][x % 4] + 0.5 else stops[i]

GLOW = [hexc(c) for c in ('#fff6d0', '#ffe9a6', '#f6cf78', '#e3ac5e', '#a9a05c', '#5f8456', '#346650', '#21503f', '#183f35', '#133530', '#102c28')]
SKY = [hexc(c) for c in ('#0f2724', '#163a33', '#1f5245', '#3f7556', '#8a9a5b', '#d9a85a', '#f4cf7a', '#fff0b8')]
STONE_L, STONE_M, STONE_D, MORTAR = hexc('#c9bd97'), hexc('#9d9375'), hexc('#6e6853'), hexc('#3d3b30')
MOSS = [hexc('#2f5a34'), hexc('#4f8a3f'), hexc('#8fbf55'), hexc('#c8e07a')]
LEAF_D, LEAF_M = hexc('#0b1d1a'), hexc('#14302a')
OUTLINE = hexc('#0a1613')

def scene(with_creature=True):
    im = Image.new('RGB', (G, G)); px = im.load()
    cx, cy = 37, 30  # glow centre, behind the creature
    for y in range(G):
        for x in range(G):
            d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            band = d / 4.2
            i = int(band)
            if band - i > 0.78 and (x + y) % 2 == 0: i += 1  # one-pixel checker seam between bands
            px[x, y] = GLOW[min(i, len(GLOW) - 1)]
    draw_arch(px)
    draw_foliage(px)
    if with_creature: draw_creature(im, (21, 14))
    sparkles(px)
    return im

def in_arch_stone(x, y):
    """Stone of the archway: two pillars and a semicircular head, 5 cells thick."""
    ox, oy, r_in, r_out = 32, 30, 20, 26
    if y >= oy:
        return (6 <= x < 12) or (52 <= x < 58)
    d = math.hypot(x + 0.5 - ox, y + 0.5 - oy)
    return r_in <= d < r_out

def draw_arch(px):
    ox, oy = 32, 30
    for y in range(2, 58):
        for x in range(4, 60):
            if not in_arch_stone(x, y): continue
            # block pattern: radial voussoirs on the head, courses on the pillars
            if y < oy:
                ang = math.atan2(y + 0.5 - oy, x + 0.5 - ox)
                seg = (ang + math.pi) / math.pi * 13
                d = math.hypot(x + 0.5 - ox, y + 0.5 - oy)
                mortar = abs(seg - round(seg)) < 0.09 or abs(d - 23) < 0.5
                lit = math.cos(ang + 2.2)  # light from upper right
            else:
                course = (y - oy) // 4
                off = 3 if course % 2 else 0
                mortar = (y - oy) % 4 == 3 or ((x + off) % 6 == 0)
                lit = 0.6 if x in (11, 57) else (-0.6 if x in (6, 52) else 0)
            if mortar: px[x, y] = MORTAR
            else: px[x, y] = STONE_L if lit > 0.35 else STONE_D if lit < -0.35 else STONE_M
    # outline
    pts = [(x, y) for y in range(G) for x in range(G) if in_arch_stone(x, y)]
    s = set(pts)
    for x, y in pts:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in s and 0 <= n[0] < G and 0 <= n[1] < G and n[1] < 58:
                px[n] = OUTLINE
    # moss cap on the crown and pillar tops, with hanging vines
    for x in range(5, 60):
        top = None
        for y in range(1, 40):
            if in_arch_stone(x, y): top = y; break
        if top is None: continue
        depth = 2 + (x * 7 % 3 == 0)
        for k in range(depth):
            px[x, top - 1 + k] = MOSS[2] if k == 0 else MOSS[1]
        px[x, max(0, top - 2)] = MOSS[3] if x % 3 == 0 else px[x, max(0, top - 2)]
    for vx, ln in ((8, 12), (13, 7), (19, 5), (45, 6), (51, 9), (55, 14)):
        top = next(y for y in range(1, 40) if in_arch_stone(vx, y))
        for k in range(ln):
            y = top + 2 + k
            if y < G: px[vx + (k // 5) % 2 * (1 if vx < 32 else -1), y] = MOSS[1] if k % 3 else MOSS[2]
        px[vx, top + 2 + ln] = hexc('#e7c35e')  # tiny flower at the vine tip

def draw_foliage(px):
    for x in range(G):
        h = 6 + int(3 * math.sin(x * 0.55) + 2 * math.sin(x * 1.7 + 1))
        if x < 12 or x > 52: h += 5
        for y in range(G - h, G):
            px[x, y] = LEAF_M if y < G - h + 2 else LEAF_D
        px[x, G - h] = MOSS[0] if x % 2 else LEAF_M
    for x0 in (4, 11, 57, 61):
        for k in range(6):
            px[min(G - 1, x0 + k // 2), G - 13 - k] = MOSS[1]

def draw_creature(im, pos):
    spr = Image.open(SPRITE).convert('RGBA').rotate(12, resample=Image.NEAREST, expand=False)
    # dark rim so it pops against the bright sun
    a = spr.split()[3]
    rim = Image.new('RGBA', spr.size, OUTLINE + (0,))
    rp, ap = rim.load(), a.load()
    for y in range(32):
        for x in range(32):
            if ap[x, y] == 0 and any(0 <= x + dx < 32 and 0 <= y + dy < 32 and ap[x + dx, y + dy] > 0
                                     for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                rp[x, y] = OUTLINE + (255,)
    # speed trail
    p = im.load()
    for i, (tx, ty) in enumerate(((19, 41), (16, 43), (14, 44), (12, 46))):
        c = (hexc('#fff0b8'), hexc('#f4cf7a'), hexc('#a9bd70'), hexc('#8ec3ae'))[i]
        p[tx, ty] = c
        if i < 2: p[tx + 1, ty] = c
    im.paste(rim, pos, rim)
    im.paste(spr, pos, spr)

def sparkles(px):
    for x, y, big in ((52, 13, True), (16, 18, False), (46, 47, False), (24, 50, False)):
        c = hexc('#fff6d0'); px[x, y] = c
        if big:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): px[x + dx, y + dy] = hexc('#f4cf7a')

def up(im, size):
    return im.resize((size, size), Image.NEAREST) if size % G == 0 else \
        im.resize((G * (size // G + 1),) * 2, Image.NEAREST).resize((size, size), Image.LANCZOS)

def main():
    full = scene()
    up(full, 1024).save(os.path.join(OUT, 'icon-1024.png'))
    for s in (512, 192, 180): up(full, s).save(os.path.join(OUT, f'icon-{s}.png'))
    # maskable: the creature already sits inside the 80% safe circle, so the full-bleed art works as is
    up(full, 512).save(os.path.join(OUT, 'icon-maskable-512.png'))
    # Android adaptive: background is the scene, foreground the creature in the 66% safe zone
    back = up(scene(False), 448).resize((432, 432), Image.LANCZOS)
    back.save(os.path.join(OUT, 'android-background.png'))
    fg = Image.new('RGBA', (G, G), (0, 0, 0, 0)); draw_creature(fg, (16, 15))
    fg = up(fg, 448).resize((432, 432), Image.NEAREST)
    fg.save(os.path.join(OUT, 'android-foreground.png'))
    res = os.path.join(ROOT, 'android', 'app', 'src', 'main', 'res')
    if os.path.isdir(res):
        for d, s in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
            f = os.path.join(res, 'mipmap-' + d)
            sq = up(full, 1024).resize((s, s), Image.LANCZOS)
            sq.save(os.path.join(f, 'ic_launcher.png'))
            mask = Image.new('L', (s * 4, s * 4), 0); ImageDraw.Draw(mask).ellipse((0, 0, s * 4 - 1, s * 4 - 1), 255)
            rnd = sq.convert('RGBA'); rnd.putalpha(mask.resize((s, s), Image.LANCZOS))
            rnd.save(os.path.join(f, 'ic_launcher_round.png'))
            a = s * 9 // 4
            back.resize((a, a), Image.LANCZOS).save(os.path.join(f, 'ic_launcher_background.png'))
            fg.resize((a, a), Image.NEAREST).save(os.path.join(f, 'ic_launcher_foreground.png'))
    ios = os.path.join(ROOT, 'ios', 'App', 'App', 'Assets.xcassets', 'AppIcon.appiconset', 'AppIcon-512@2x.png')
    if os.path.exists(ios): up(full, 1024).save(ios)

if __name__ == '__main__':
    main()
