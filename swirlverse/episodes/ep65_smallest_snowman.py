# SPINE: Kiko's magnifier zooms from the tallest snowman ever down through a pinhead, a hair and a blood cell in one
# continuous true-scale dive, so the 3-micron snowman standing on the cell finally becomes visible.
"""EP65 - How SMALL Is the World's Smallest Snowman? (Short, FORMATS.md 4d LADDER, scale / microscopy family)
Topic family: size scale / nanotechnology (first one). Yesterday's last Short was Santa speed physics -> different.
Experiment (one variable): ONE CONTINUOUS TRUE-SCALE ZOOM. Pinhead -> hair -> blood cell -> snowman all sit in one
nested scene drawn in micrometres; the lens dives x600 without a cut (no separate rung boards).
Share trigger / poll: 'he's not even snow: is he a REAL snowman?'
Gate: curiosity 5, relatable 4 (snowmen, your own blood cells), visual 5, certainty 5, freshness 3 = 22/25.
Facts (checked 2026-12-16, 2+ sources each):
- Smallest snowman: 3 micrometres tall, Todd Simpson, Western University (Ontario), 16 Dec 2016 - Guinness World Records;
  Scientific American / Chemistry World (3 silica spheres, 0.9 um each, focused ion beam carved eyes + mouth, platinum
  arms + nose 'grown' with the same beam); Global News. (We don't name him in the video, only in the description.)
- Tallest: snow woman 37.21 m / 122 ft 1 in, Bethel, Maine, 2008 - Guinness; Bangor Daily News 2024 (still stands; the
  2020 Austrian one was not verified). Arms = spruce trees, buttons = truck tires, nose = carrot (Bangor Daily News).
- Pinhead 1-2 mm - NIST/DOE Scale of Things. Hair ~80-100 um - nano.gov; 60-120 - NIST/DOE. -> 'about 80 microns'.
- Red blood cell ~7-8 um - NIST/DOE; 6-10 - UW-Madison MRSEC. -> 'about eight microns'.
- 37.21 m / 3 um = 12.4 million -> '12 MILLION x SHORTER'.
- Silica (silicon dioxide) is what most sand is made of -> 'the stuff in sand'.
No real people shown, no brands; all drawings original."""
import math
import numpy as np
import sound as S
from shortkit import *
from thumbkit import burst, big_text, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How small is the world's smallest snowman?", cap="How SMALL is the world's smallest snowman?", gap=0.06),
    dict(who=N, text="The tallest? A hundred and twenty two feet!", cap="The TALLEST? 122 feet!", gap=0.08),
    dict(who=N, text="Now zoom in! A pinhead? Way too big!", cap="Now ZOOM IN! A pinhead? Way too big!", gap=0.08),
    dict(who=N, text="A human hair? Eighty microns. Still too big!", cap="A human HAIR? 80 microns. Still too big!", gap=0.08),
    dict(who=N, text="One of your blood cells? About eight microns.", cap="One of your BLOOD CELLS? About 8 microns.", gap=0.08),
    dict(who=N, text="And there he is! Three microns tall!", cap="And THERE he is! 3 microns tall!", gap=0.12),
    dict(who=N, text="An ion beam carved his face, and grew his platinum arms!", cap="An ION BEAM carved his face, and grew his PLATINUM arms!", gap=0.1),
    dict(who=K_, text="Won't he melt?", cap="Won't he MELT?", gap=0.06),
    dict(who=N, text="Nope! He isn't snow. He's silica, the stuff in sand!", cap="Nope! He isn't SNOW. He's silica, the stuff in SAND!", gap=0.1),
    dict(who=K_, text="So is he a real snowman? Yes or no? Comment below!", cap="So is he a REAL snowman? Yes or no? Comment below!", gap=1.3),
]
META = dict(
    id='ep65_smallest_snowman', loop=True, follow=False, our_set='beach', par_set='beach', our_palette=OUR, par_palette=PAR,
    title="How SMALL Is the World's Smallest Snowman? \U0001F300 #Swirlverse",
    description=("How small is the world's smallest snowman? Let's zoom in! ⛄\n"
                 "• The tallest ever: 122 ft 1 in (37.21 m), a snow woman in Bethel, Maine, 2008. Her arms were whole trees!\n"
                 "• A pinhead: about 1-2 mm. Too big!\n"
                 "• A human hair: roughly 80-100 microns wide. Too big!\n"
                 "• One red blood cell: about 7-8 microns\n"
                 "• The smallest snowman: 3 microns tall (0.003 mm), made at Western University in Canada by Todd Simpson. "
                 "That's about 12 million times shorter than the tallest!\n"
                 "He isn't snow: he's three tiny silica balls. An ion beam carved his eyes and mouth and grew his platinum "
                 "arms and nose.\n"
                 "So is he a REAL snowman? Yes or no? Comment below \U0001F447 Send this to someone who builds giant snowmen!\n\n"
                 "Sources: Guinness World Records, Scientific American, Chemistry World, Global News, Bangor Daily News, "
                 "nano.gov, NIST/DOE Scale of Things.\n\n"
                 "#shorts #science #snowman #winter #sciencefacts #swirlverse"),
    tags=['smallest snowman in the world', 'worlds smallest snowman', 'tallest snowman', 'size comparison', 'snowman',
          'microscope', 'how small is a micron', 'blood cell size', 'nanotechnology', 'winter science', 'science shorts',
          'science facts', 'swirlverse', 'animation'],
    topic="how small is the world's smallest snowman / true-scale zoom ladder (3 um, Western University, 16 Dec 2016 - Guinness, Scientific American, Chemistry World, Global News; three 0.9 um silica spheres, ion-beam face, platinum arms; tallest 37.21 m Bethel Maine 2008 - Guinness, Bangor Daily News; pinhead 1-2 mm, red blood cell 7-8 um - NIST/DOE, MRSEC; hair 80-100 um - nano.gov)",
    category='size scale / nanotechnology (winter)',
)
DROPS = []
EXTRA_SFX = []
GOLD = '#ffd43b'
ICE = '#bff1ff'
PUNCH_BG = ('#3fb0ff', '#141a5e')

def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()

# ------------------------------------------------------------------ props
def micro(T, x, y, h, face=1.0, arms=1.0, nose=1.0, dark=False, happy=True):
    """the real one's build: three equal silica balls, carved eyes + mouth, platinum arms + nose. y = feet, h = height"""
    r = h/6*1.04
    col, sh, ln = ('#2a2348', '#1d1838', 0) if dark else ('#e6ecff', '#a9b4e6', 8)
    lw = 8 if h > 160 else max(2, h*0.04)
    ys = [y - r, y - h/2, y - h + r]
    if arms > 0.01 and not dark:
        for sx in (-1, 1):
            a = (x + sx*r*0.8, ys[1] - r*0.1); b = (a[0] + sx*r*1.35*arms, a[1] - r*0.8*arms)
            T.stroke([a, b], lw=max(5, h*0.05)*T.z + 8, col='#1b1422'); T.stroke([a, b], lw=max(3, h*0.05)*T.z, col='#cfd6df')
            if arms > 0.85:
                for d in (-0.5, 0.45):
                    e = (b[0] + sx*r*0.3*math.cos(d), b[1] - r*0.45*math.sin(d + 0.5))
                    T.stroke([b, e], lw=max(3, h*0.028)*T.z, col='#cfd6df')
    for yy in ys:
        T.shape(ellipse_pts(x, yy, r, r, 40), col, shadow=sh, shade_dir=(1, 0.6), shade_w=0.22, lw=lw)
        if not dark: T.shape(ellipse_pts(x - r*0.4, yy - r*0.48, r*0.2, r*0.12, 12), '#ffffff', lw=0, line=False)
    hy = ys[2]
    if dark or h < 60: return
    if face > 0.01:
        for j, sx in enumerate((-1, 1)):
            k = clamp(face*3 - j)
            if k > 0: T.shape(ellipse_pts(x + sx*r*0.36, hy - r*0.18, r*0.15*k, r*0.2*k, 16), '#1b1422', lw=0, line=False)
        k = clamp(face*3 - 2)
        if k > 0:
            q = [(x + r*0.55*(-1 + 2*v*k)*0.9, hy + r*(0.34 + 0.26*math.sin(math.pi*v*k))) for v in np.linspace(0, 1, 14)]
            T.stroke(q, lw=max(4, r*0.11)*T.z)
    if nose > 0.01:
        T.shape([(x - r*0.1, hy), (x + r*0.65*nose, hy + r*0.14), (x - r*0.05, hy + r*0.24)], '#cfd6df', lw=max(3, lw*0.7))

def cell(T, x, y, rx, t=0):
    """red blood cell seen at an angle; y = top surface centre"""
    ry = rx*0.3
    lw = 9 if rx > 100 else 4
    T.shape(ellipse_pts(x, y + rx*0.13, rx, ry, 60), '#a3122e', lw=lw)
    T.shape(ellipse_pts(x, y, rx, ry, 60), '#ff4a5f', shadow='#e02e48', shade_dir=(0, -1), shade_w=0.2, lw=lw)
    T.shape(ellipse_pts(x, y + ry*0.06, rx*0.5, ry*0.46, 40), '#d42a45', lw=0, line=False)
    T.shape(ellipse_pts(x - rx*0.55, y - ry*0.5, rx*0.18, ry*0.1, 14), '#ffb0ba', lw=0, line=False)

def snow_ground(T, y=1480):
    T.shape([(-600, y)] + [(x, y - 22*math.sin(x/150)) for x in range(-600, 1700, 50)] + [(1700, 2600), (-600, 2600)], '#f3f9ff', lw=8)

def snowfall(T, t, n=36):
    for i in range(n):
        x = (i*197.3 + 40*math.sin(t*1.1 + i)) % 1140 - 30; y = (i*283.7 + t*(130 + i % 5*35)) % 1980 - 30
        T.dot(x, y, 5 + i % 4*2, '#ffffff')

# ------------------------------------------------------------------ nested micro-world, coordinates in micrometres (TRUE SCALE)
# origin = the snowman's feet; he stands on a blood cell (8 um) lying on a hair (80 um) lying on a pinhead (2 mm)
LEV = dict(A=(0.36, 515, 690), B=(7.2, 560, 760), C=(76.0, 540, 985), D=(228.0, 540, 1240))
def lerp_lev(a, b, k):
    k = ease(k); A, B = LEV[a], LEV[b]
    return (math.exp(math.log(A[0])*(1 - k) + math.log(B[0])*k), A[1]*(1 - k) + B[1]*k, A[2]*(1 - k) + B[2]*k)

def nested(T, t, s, ox, oy, show, bg=None):
    """draw the nested scene at s px per um with the origin at (ox, oy). show: 0 = dark silhouette, 1 = the snowman"""
    P = lambda x, y: (ox + x*s, oy + y*s)
    T.flat(rect(-200, -200, 1500, 2400), bg or '#3c5fc9')
    if bg is None:
        for i in range(7): T.flat(rect(-200, -60 + i*300, 1500, 130), '#4a70dd')
    # pinhead (2 mm wide) + shaft
    if s < 6:
        px, py = P(70, 560)
        T.shape(rect(px - 190*s, py + 800*s, 380*s, 2600*s), '#c9d2e3', shadow='#8f9bb8', shade_dir=(1, 0), shade_w=0.3, lw=8)
        T.shape(ellipse_pts(px, py, 1000*s, 1000*s, 80), '#ffc233', shadow='#e08a12', shade_dir=(1, 0.6), shade_w=0.2, lw=9)
        T.shape(ellipse_pts(px - 450*s, py - 560*s, 190*s, 100*s, 24), '#fff0b8', lw=0, line=False)
    else:
        T.flat(rect(-200, -200, 1500, 2400), mixc('#ffc233', '#f09a1a', clamp((s - 6)/30)))
    # hair (80 um wide), gently sloping band with cuticle scales
    y0, y1 = P(0, -32)[1], P(0, 48)[1]
    far = s > 40
    if not far:
        T.shape([(-300, y0), (1400, y0), (1400, y1), (-300, y1)], '#7a4a2e', shadow='#5a3320', shade_dir=(0, 1), shade_w=0.5, lw=8)
        if s > 1.5:
            step = 24*s; n0 = int((-300 - ox)/step) - 1; n1 = int((1400 - ox)/step) + 1
            for k in range(n0, n1):
                X = ox + k*step
                T.stroke([(X, y0 + 4), (X + 8*s, (y0*2 + y1)/3), (X + 2*s, (y0 + 2*y1)/3), (X + 9*s, y1 - 4)], lw=6, col='#4f2c1a')
            T.stroke([(-300, y0 + 14*s), (1400, y0 + 14*s)], lw=max(4, 2*s), col='#a56f4a')
    else:
        T.flat(rect(-200, -200, 1500, 2400), '#8f5c3e')
        step = 24*s
        for k in range(-3, 4):
            X = ox + k*step + 5*s
            T.stroke([(X, -200), (X + 2*s, 700), (X - 1.5*s, 1300), (X + 1*s, 2200)], lw=16, col='#714429')
        if show: T.glow(ox, oy - 1.6*s, 1.9*s, '#ffe9b0', rings=((1.5, 0.16), (1.2, 0.2), (0.9, 0.25)))
    if s > 1.2:
        cell(T, ox, oy + 0.35*s, 4*s)
        if show: micro(T, ox, oy, 3*s)
        else: micro(T, ox, oy, 3*s, dark=True)

LX, LY, LR = 540, 905, 420
def lens_scene(K, T, t, lev, show=0, kiko=None, nova=None, bg=('#8fd3ff', '#3565c9')):
    """Kiko holds a giant magnifier; everything inside the lens is the nested true-scale world"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, *bg); snowfall(T, t, 26); snow_ground(T, 1560)
    K.nova(T, t, **dict(pose('excited', 'finger_up'), x=815, y=1870, s=0.72, look=(-0.5, -0.6), **(nova or {})))
    for lw, col in ((64, '#1b1422'), (46, '#8a4a2a')): T.stroke([(262, 1225), (205, 1500)], lw=lw, col=col)
    c.save(); c.new_path(); c.arc(LX, LY, LR, 0, 2*math.pi); c.clip()
    nested(T, t, *lev, show)
    c.restore(); c.new_path()
    for lw, col in ((52, (0.106, 0.078, 0.133)), (34, hexc(GOLD)[:3])):
        c.arc(LX, LY, LR, 0, 2*math.pi); c.set_line_width(lw); c.set_source_rgb(*col); c.stroke()
    c.arc(LX, LY, LR - 45, math.pi*1.08, math.pi*1.32); c.set_line_width(16); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    K.kiko(T, t, **dict(pose('excited', 'point'), x=365, y=1860, s=0.74, look=(0.2, -0.7), **(kiko or {})))

def too_big(c, t, t0, y=1185, txt='TOO BIG!'):
    if t < t0: return
    u = t - t0; k = 1 + 1.4*(1 - ease(u/0.15)) if u < 0.15 else 1.0
    label(c, txt, 540, y, 120, '#ff4a5f', -0.09, k)

# ------------------------------------------------------------------ shots
PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.5, -0.7))
def punch_hero(T, t, x, y, k):
    cell(T, 540, 1100, 505*k)
    micro(T, 470, 1075, 505*k)

def sh_ladder(K, T, t, u):
    """the whole shrinking ladder, sizes hidden"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#3f7de0', '#161a5c'); snowfall(T, t, 26)
    label(c, 'HOW SMALL?', 540, 290, 140, '#ffffff', -0.03)
    rows = ['TALLEST EVER', 'A PINHEAD', 'A HAIR', 'A BLOOD CELL', 'SMALLEST']
    for i, nm in enumerate(rows):
        y = 530 + i*245; w = 960 - i*80
        T.shape(rect(540 - w/2, y - 100, w, 200), ('#5f8fe8', '#ffb52e', '#9a6240', '#e0405a', '#7a4fe0')[i], lw=9)
        ix = 540 - w/2 + 100
        if i == 0: bigwoman(T, ix, y + 88, 176)
        elif i == 1:
            T.shape(rect(ix - 9, y, 18, 92), '#c9d2e3', lw=5); T.shape(ellipse_pts(ix, y - 25, 50, 50, 24), '#ffe08a', lw=7)
        elif i == 2: T.stroke([(ix - 40, y + 70), (ix + 25, y + 20), (ix - 20, y - 25), (ix + 40, y - 75)], lw=14, col='#3a2014')
        elif i == 3: cell(T, ix, y - 8, 72)
        else: micro(T, ix, y + 80, 160, dark=True)
        label(c, nm, ix + (w - 330)/2 + 75, y, 66 if i else 68, '#ffffff', 0, 1, 'Luckiest Guy', 12)
        label(c, '?', 540 + w/2 - 60, y, 130, GOLD, 0.08*math.sin(t*6 + i))

def bigwoman(T, x, y, h, t=0):
    """generic giant snow woman: tree arms, tyre buttons, carrot nose, hat, scarf. y = feet"""
    s = h/1000.0; lw = 8 if h > 400 else 4
    for sx in (-1, 1):                                         # spruce-tree arms
        a = (x + sx*165*s, y - 560*s); b = (x + sx*395*s, y - 665*s)
        T.stroke([a, b], lw=max(4, 20*s), col='#6a4128')
        if h > 400:
            for j in range(6):
                f = 0.25 + j*0.14; px, py = a[0] + (b[0] - a[0])*f, a[1] + (b[1] - a[1])*f
                L = 62*(1.1 - f)*s + 12*s
                T.shape([(px - sx*12*s, py - L), (px + sx*40*s, py - 16*s), (px + sx*4*s, py + L), (px - sx*8*s, py)], '#2f8a5a', lw=5)
    for (cy, r) in ((-215, 250), (-560, 180), (-815, 118)):
        T.shape(ellipse_pts(x, y + cy*s, r*s*(1.15 if r == 250 else 1), min(r, 215)*s, 48), '#ffffff', shadow='#c3d6f2', shade_dir=(1, 0.5), shade_w=0.2, lw=lw)
    if h > 400:
        for cy in (-640, -560, -480):
            T.shape(ellipse_pts(x, y + cy*s, 24*s, 24*s, 20), '#2b2b38', lw=5); T.shape(ellipse_pts(x, y + cy*s, 10*s, 10*s, 12), '#8a8aa0', lw=0, line=False)
        T.shape(rect(x - 120*s, y - 735*s, 240*s, 42*s), '#ff4f7a', lw=7); T.shape(rect(x + 50*s, y - 710*s, 46*s, 170*s), '#ff4f7a', lw=7)
        for sx in (-1, 1): T.dot(x + sx*42*s, y - 840*s, 13*s)
        T.stroke([(x - 45*s, y - 775*s), (x, y - 757*s), (x + 45*s, y - 775*s)], lw=9, col='#d4253a')
        T.shape([(x - 12*s, y - 822*s), (x + 78*s, y - 806*s), (x - 10*s, y - 792*s)], '#ff8a1f', lw=6)
    T.shape(ellipse_pts(x, y - 905*s, 150*s, 24*s, 28), '#7a4fe0', lw=lw); T.shape(rect(x - 75*s, y - 1000*s, 150*s, 95*s), '#7a4fe0', lw=lw)

def sh_giant(K, T, t, u):
    """true scale: 1000 px = 37 m. House 8 m, Kiko 1.3 m"""
    c = T.c; k = ease(u/1.5)
    grad(c, '#4f9cf0', '#dff2ff')
    T.cx, T.cy, T.z = 540 - 225*(1 - k), 960 + 420*(1 - k), 2.1 - 1.1*k    # start on tiny Kiko, pull back to reveal her
    snow_ground(T, 1490)
    for hx, col in ((120, '#ffd166'), (880, '#7bdff2')):
        T.shape(rect(hx - 95, 1500 - 135, 190, 135), col, lw=6); T.shape([(hx - 115, 1368), (hx, 1284), (hx + 115, 1368)], '#ffffff', lw=6)
        T.shape(rect(hx - 20, 1440, 40, 60), '#8a5a3c', lw=4); T.shape(rect(hx + 40, 1400, 34, 34), '#fff6d8', lw=4)
    bigwoman(T, 540, 1520, 1000)
    K.kiko(T, t, **pose('shock', 'arms_up', x=290, y=1545, s=0.055, look=(0.5, -0.8)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    snowfall(T, t, 30)
    ka = back((u - 1.2)/0.3, 1.6)
    if ka > 0.05:
        label(c, 'KIKO', 275, 1640, 60, GOLD, 0, ka); T.stroke([(283, 1605), (288, 1562)], lw=10, col=GOLD)
    t1 = K.at(1, 0.42) - K.L(1)
    label(c, '122 FEET!', 540, 250, 150, GOLD, -0.03, back((u - t1)/0.3, 1.7))
    label(c, '37 METRES TALL', 540, 385, 74, '#ffffff', 0.01, back((u - t1 - 0.35)/0.3, 1.6))

def sh_zoom(K, T, t, u):
    """the continuous dive: pinhead -> hair -> blood cell, no cut. Labels change as each object fills the lens"""
    c = T.c
    tb, tc = K.L(3), K.L(4)
    d = 0.75
    if t < tb: lev = lerp_lev('A', 'B', (t - (tb - 0.1))/d)
    if t < tb - 0.1:
        k = ease(u/0.8); a = LEV['A']; lev = (a[0]*(0.12 + 0.88*k), 540 + (a[1] - 540)*k, 905 + (a[2] - 905)*k)
    elif t < tc - 0.1: lev = lerp_lev('A', 'B', (t - tb + 0.1)/d)
    else: lev = lerp_lev('B', 'C', (t - tc + 0.1)/d)
    stage = 0 if t < tb + 0.2 else 1 if t < tc + 0.2 else 2
    t0 = (K.L(2), tb + 0.2, tc + 0.2)[stage]
    emo = [dict(brow=1.0, er=44), dict(brow=-0.8, er=48, sm=-0.2), dict(brow=-1.0, er=52, sm=-0.6)][stage]
    lens_scene(K, T, t, lev, 0, kiko=emo, bg=(('#8fd3ff', '#3565c9'), ('#ffc9a0', '#b0533a'), ('#ffb0c4', '#8a1f4a'))[stage])
    nm, sz = (('A PINHEAD', '2 MILLIMETRES'), ('A HUMAN HAIR', '80 MICRONS'), ('YOUR BLOOD CELL', '8 MICRONS'))[stage]
    ks = 1 if stage == 0 and u < 0 else back((t - t0)/0.25, 1.6)
    label(c, nm, 540, 245, 112 if len(nm) < 13 else 100, '#ffffff', -0.02, ks)
    label(c, sz, 540, 370, 84, GOLD, 0.01, back((t - t0 - 0.2)/0.25, 1.6))
    if stage == 0: too_big(c, t, K.at(2, 0.72))
    if stage == 1: too_big(c, t, K.at(3, 0.68))
    if stage == 2 and t > tc + 0.95:                             # something is standing on it
        kk = back((t - tc - 0.95)/0.25, 1.8)
        label(c, 'WHO IS THAT?!', 540, 590, 84, ICE, 0.03*math.sin(t*8), kk)

def sh_reveal(K, T, t, u):
    """full frame: dive through the lens, the silhouette lights up"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    lev = lerp_lev('C', 'D', u/0.6)
    lev = (lev[0]*(1 + 0.02*u), lev[1], lev[2])
    nested(T, t, *lev, 1 if u > 0.12 else 0)
    label(c, '3 MICRONS!', 540, 245, 150, GOLD, -0.03, back((t - K.at(5, 0.45))/0.28, 1.7))
    label(c, '12 MILLION x SHORTER', 540, 385, 78, '#ffffff', 0.01, back((t - K.at(5, 0.75))/0.28, 1.6))
    label(c, 'DRAWN TO SCALE', 640, 1655, 52, '#ffffff', 0, back((t - K.at(5, 0.75))/0.28, 1.6), FONT, 9)
    K.kiko(T, t, **pose('excited', 'arms_up', x=215, y=1900, s=0.72, look=(0.6, -0.8)))

def sh_beam(K, T, t, u):
    """blank stack -> the beam carves eyes + mouth -> arms and nose grow"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    grad(c, '#3a2a8a', '#0d0826')
    for r in (900, 660, 420): T.shape(ellipse_pts(540, 900, r, r, 60), '#4a38a8', lw=0, line=False, alpha=0.35)
    d = K.E(6) - K.L(6)
    f = clamp((u - 0.35)/(d*0.42)); a = clamp((u - d*0.55)/(d*0.3))
    H_ = 760; fx, fy = 540, 1370; r = H_/6*1.04; hy = fy - H_ + r
    T.shape(ellipse_pts(540, 1395, 420, 70, 50), '#6a58c8', lw=8)
    # beam column
    T.shape([(455, 440), (625, 440), (575, 560), (505, 560)], '#8f9bb8', shadow='#5f6a88', lw=9)
    micro(T, fx, fy, H_, face=f, arms=ease(a), nose=ease(a))
    if 0 < f < 1:
        j = min(2, int(f*3)); tx, ty = [(fx - r*0.36, hy - r*0.18), (fx + r*0.36, hy - r*0.18), (fx - r*0.5 + r*(f*3 - 2), hy + r*0.5)][j]
    elif 0 < a < 1: sx = 1 if int(t*10) % 2 else -1; tx, ty = fx + sx*r*(0.8 + 1.35*a), fy - H_/2 - r*(0.1 + 0.8*a)
    else: tx = None
    if tx is not None:
        for lw, col, al in ((34, '#b07aff', 0.45), (12, '#ffffff', 1)): T.stroke([(540, 560), (tx, ty)], lw=lw, col=col, alpha=al)
        T.glow(tx, ty, 34, '#d9b8ff', rings=((2.0, 0.3), (1.2, 0.6)))
        for q in range(6):
            an = q*1.05 + t*9; T.stroke([(tx + 22*math.cos(an), ty + 22*math.sin(an)), (tx + 58*math.cos(an), ty + 58*math.sin(an))], lw=7, col=GOLD)
    label(c, 'ION BEAM' if a <= 0 else 'PLATINUM', 540, 240, 130, '#d9b8ff' if a <= 0 else '#e6edf5', -0.03, back((u - 0.05)/0.28, 1.6) if a <= 0 else back(a*3, 1.6))
    label(c, 'CARVES HIS FACE' if a <= 0 else 'ARMS + NOSE!', 540, 372, 78, '#ffffff', 0.01, back((u - 0.3)/0.28, 1.6) if a <= 0 else back(a*3 - 0.4, 1.6))
    K.nova(T, t, **pose('excited', 'finger_up', x=850, y=1900, s=0.72, look=(-0.6, -0.6)))

def melting(T, x, y, h, m):
    """ordinary snowman, melt m 0..1"""
    s = h/700.0; q = 1 - 0.62*m
    T.shape(ellipse_pts(x, y, (150 + 130*m)*s, (20 + 26*m)*s, 40), '#8fd8ff', lw=7)
    for (cy, r) in ((-150, 165), (-390, 125), (-570, 92)):
        T.shape(ellipse_pts(x, y + cy*s*q, r*s*(1 + 0.16*m), r*s*(1 - 0.36*m), 36), '#ffffff', shadow='#bcd8f5', shade_dir=(1, 0.5), shade_w=0.2, lw=8)
    hy = y - 570*s*q
    for sx in (-1, 1): T.dot(x + sx*32*s, hy - 12*s, 10*s)
    T.stroke([(x - 28*s, hy + 46*s), (x, hy + 32*s), (x + 28*s, hy + 46*s)], lw=8)
    T.shape([(x - 5*s, hy + 4*s), (x + 70*s, hy + 16*s + 26*m), (x, hy + 22*s)], '#ff8a1f', lw=6)

def sh_beach(K, T, t, u):
    """the melt test: ordinary snowman vs the silica one on a hot beach. (Silica one drawn huge: label says so)"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    K.world(T, t, False)
    T.glow(820, 300, 95, '#fff6b0', rings=((2.3 + 0.1*math.sin(t*5), 0.25), (1.6, 0.35)))
    m = ease((u - 0.5)/3.0)
    melting(T, 280, 1420, 640, m)
    micro(T, 770, 1420, 560)
    t2 = K.at(8, 0.28)
    label(c, 'SNOW', 275, 1530, 80, '#8fd8ff', -0.03, back((u - 0.2)/0.25, 1.6))
    if t < t2: label(c, 'MELT TEST!', 540, 300, 140, '#ffffff', -0.03, back((u - 0.05)/0.28, 1.6))
    else:
        label(c, 'NOT SNOW!', 540, 290, 140, '#ff4a5f', -0.03, back((t - t2)/0.28, 1.7))
    k = back((t - K.at(8, 0.55))/0.28, 1.7)
    label(c, 'SILICA', 785, 1530, 80, GOLD, 0.03, k)
    label(c, 'THE STUFF IN SAND!', 540, 430, 80, GOLD, 0.01, back((t - K.at(8, 0.72))/0.28, 1.6))
    K.kiko(T, t, **pose('shock' if u > 0.9 else 'worried', 'rest', x=520, y=1880, s=0.6, look=(-0.5, -0.5) if t < t2 else (0.7, -0.6)))

def sh_choice(K, T, t, u):
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#3f7de0', '#161a5c'); snowfall(T, t, 30); snow_ground(T, 1500)
    micro(T, 540, 1560, 900)
    label(c, 'REAL SNOWMAN?', 540, 290, 118, '#ffffff', -0.03, back((u - 0.05)/0.28, 1.6))
    K.kiko(T, t, **pose('confused', 'shrug', x=250, y=1840, s=0.85, look=(0.5, -0.6)))
    K.nova(T, t, **pose('smug', 'shrug', x=830, y=1840, s=0.82, look=(-0.5, -0.6)))

def shots(K):
    P = dict(sub='A BLOOD CELL?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'SMALLER THAN', **P)
    K.custom(1.2, sh_ladder, sfx='swoop')
    K.custom(K.L(1), sh_giant, sfx='whistle_up')
    K.custom(K.L(2), sh_zoom, sfx='swoop')
    K.custom(K.L(5), sh_reveal, sfx='swoop')
    K.custom(K.L(6), sh_beam, sfx='swoop')
    K.custom(K.L(7), sh_beach, sfx='boing')
    K.custom(K.L(9), sh_choice, sfx='swoop')
    K.sfx += [(K.at(1, 0.42), 'pop2', 0.24), (K.at(2, 0.72), 'nope', 0.24), (K.at(3, 0.68), 'nope', 0.24), (K.L(4) + 0.95, 'pop', 0.22),
              (K.L(5) + 0.15, 'chime4', 0.26), (K.at(5, 0.75), 'pop2', 0.22), (K.at(8, 0.28), 'nope', 0.2), (K.at(8, 0.55), 'pop2', 0.22)]
    dive = lambda dur: S.whoosh(dur, 3500, 300, 5)
    tt = np.arange(int(1.0*S.SR))/S.SR
    buzz = (np.sin(2*np.pi*110*tt) + 0.6*np.sign(np.sin(2*np.pi*220*tt + 2*np.sin(2*np.pi*31*tt))))*0.25*np.minimum(1, tt/0.05)*np.minimum(1, (1.0 - tt)/0.1)
    buzz = S.filt(buzz, 'lowpass', 1800)
    EXTRA_SFX[:] = [(K.L(3) - 0.1, dive(0.75), 0.3), (K.L(4) - 0.1, dive(0.75), 0.3), (K.L(5), dive(0.6), 0.3), (K.L(6) + 0.35, buzz, 0.2)]
    t_end = K.at(9, 0.52)
    K.punch(t_end, 'SMALLER THAN', **P)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1180)
        poll_chip(T.c, 225, 1450, 'YES!', '#1f8a5a', back((u - 0.1)/0.3, 1.6)*out)
        poll_chip(T.c, 225, 1590, 'NO WAY!', '#d4253a', back((u - 0.5)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.1, 'pop', 0.22), (t_end + 0.5, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 900, *PUNCH_BG, spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    cell(T, 540, 1180, 520); micro(T, 440, 1150, 600)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1950, s=1.0))
    big_text(c, 'SMALLEST SNOWMAN', 540, 230, 140, hl=0, hl_col='#ffd43b', max_w=1010)
    big_text(c, 'SMALLER THAN A CELL?!', 540, 400, 130, max_w=1010)
    emoji_burst(c, 235, 1560, 205, '3 MICRONS!', '#e0405a', -0.12)
