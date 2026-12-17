# SPINE: a small rusty lid hides the deepest hole on Earth, so Kiko is shrunk and falls past a mine, Everest and the ocean floor,
# so the rock gets hotter and softer, so the hole closes up and the diggers quit... after only 0.2% of the way to the centre.
"""EP70 - What's Under This Lid? The DEEPEST Hole on Earth (Short, FORMATS.md §4d LADDER + YOU EXTREME)
Mandatory K.punch frame 0 ('DEEPEST HOLE' / 'UNDER THIS LID?!' + rusty cap) and a seamless loop (loop=True).
Topic family: GEOLOGY / DRILLING (first one). Today's others: big numbers (SHORT-A), green polar bear (SHORT-C), dead stars (LONG).
Experiment (one variable): MYSTERY OBJECT + ONE CONTINUOUS FALL. A humble object holds the secret at frame 0, then a single
uncut drop (~10 s) past the rungs with a live depth counter.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 5, freshness 3 = 22/25.
Facts (checked 2026-12-17):
- Kola Superdeep Borehole (Arctic Russia): 12,262 m = 40,230 ft = 7.62 mi; 9 in (23 cm) wide (Earthdate/BEG Univ. of Texas, Scientific
  American, ZME Science, Atlas Obscura). Still the deepest by vertical depth (Scientific American; Earthdate). Longer oil wells in Qatar and
  Sakhalin are drilled at an angle and are not deeper. China's Shenditake 1 (2025) is 10,910 m (gov.cn/Xinhua).
- Bottom rock 180 C / 356 F instead of the expected 100 C; behaved 'more like plastic than rock' (Scientific American), 'oozing back into the
  borehole' (Earthdate). Started May 1970, drilling stopped 1992 (Scientific American, Earthdate) = more than 20 years. Welded shut (SA, ZME).
- One third of the local crust, 0.19% of the way to Earth's centre (Earthdate). 6,371 - 12 km = ~3,950 miles to go (our arithmetic).
- Mponeng gold mine, South Africa: deepest mine, 4 km = 2.5 mi (Guinness World Records). Everest 8,849 m = 5.5 mi. Deepest ocean ~10.9-11.0 km
  = 6.8 mi (Earthdate: the hole is deeper than the Challenger Deep)."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="The deepest hole on Earth is under this lid?", cap="The DEEPEST hole on Earth is under THIS lid?!", gap=0.2),
    dict(who=N, text="Yep! It's only nine inches wide. So let's shrink you, and drop in!",
         cap="Yep! It's only NINE INCHES wide. So let's SHRINK you, and drop in!", gap=0.5),
    dict(who=N, text="Two and a half miles: the deepest gold mine!", cap="Two and a half miles: the deepest GOLD MINE!", gap=0.3),
    dict(who=N, text="Five and a half: deeper than Everest is tall!", cap="Five and a half: deeper than EVEREST is tall!", gap=0.25),
    dict(who=N, text="Seven: deeper than the deepest ocean!", cap="Seven: deeper than the deepest OCEAN!", gap=0.3),
    dict(who=N, text="The bottom! The rock is three hundred fifty-six degrees!", cap="The BOTTOM! The rock is 356 DEGREES!", gap=0.15),
    dict(who=K_, text="I can bake cookies down here!", cap="I can bake COOKIES down here!", gap=0.2),
    dict(who=N, text="The rock went soft, like plastic, and oozed back in. After twenty years, they quit!",
         cap="The rock went SOFT, like plastic, and oozed back in. After 20 years, they QUIT!", gap=0.2),
    dict(who=N, text="And that's just zero point two percent of the way to the center!",
         cap="And that's just 0.2% of the way to the CENTER!", gap=0.2),
    dict(who=N, text="So, would you open it?", cap="So... would YOU open it?", gap=1.0),
]
META = dict(
    id='ep70_deepest_hole', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How DEEP Is the Deepest Hole on Earth? \U0001F300 #Swirlverse",
    description=("How deep is the deepest hole on Earth? \U0001F573️ It's hiding under a small rusty lid in the Arctic, and it's only 9 inches (23 cm) wide!\n"
                 "• 2.5 miles (4 km): as deep as the world's deepest gold mine\n"
                 "• 5.5 miles (8.8 km): deeper than Mount Everest is tall\n"
                 "• 6.8 miles (11 km): deeper than the deepest ocean\n"
                 "• 7.6 miles (12,262 m): the bottom of the Kola Superdeep Borehole\n"
                 "Down there the rock is 356°F (180°C), hot enough to bake cookies. It turned soft like plastic and oozed back into the hole, so drilling "
                 "stopped after more than 20 years. And it's only about 0.2% of the way to Earth's center!\n"
                 "(Some oil wells are longer, but they run sideways, so they aren't deeper.)\n"
                 "Would you open the lid? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: Scientific American, Earthdate (University of Texas), ZME Science, Atlas Obscura, Guinness World Records (deepest mine).\n\n"
                 "#shorts #science #geology #earth #deepesthole #swirlverse"),
    tags=['how deep is the deepest hole on earth', 'deepest hole on earth', 'kola superdeep borehole', 'deepest hole', 'what is under the earth',
          'deepest mine', 'mount everest', 'mariana trench', 'geology', 'earth facts', 'center of the earth', 'fun facts', 'science shorts', 'swirlverse'],
    topic="how deep is the deepest hole on Earth / Kola Superdeep Borehole (12,262 m, 9 in wide, 180 C, plastic rock, 1970-1992, 0.19% of the way to the centre - Scientific American, Earthdate, ZME; deepest mine 4 km - Guinness)",
    category='geology / drilling (inside the Earth)',
    hook="K.punch 'DEEPEST HOLE' / 'UNDER THIS LID?!' + rusty cap at frame 0 -> 9 INCHES, Kiko shrinks and hops in -> one uncut fall with a depth counter: gold mine 2.5 mi, upside-down Everest 5.5 mi, ocean trench 6.8 mi, glowing bottom 7.6 mi / 356F -> cookies -> soft rock swallows the drill, THEY QUIT -> Earth cutaway 0.2% -> punch frame rebuilt with OPEN IT / NO WAY chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, HOT = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7a2f'
RUST, RUST_S = '#c8693a', '#8f4220'

def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z
def pop_(v, k=1.7): return back((v + 0.03)/0.22, k)

# ------------------------------------------------------------------ props
def lid(T, x, y, w, op=0.0):
    """rusty welded cap on a pipe stub; (x, y) = centre of the top plate, w = plate width, op 0..1 flips it open"""
    h = w*0.17; pw = w*0.36
    T.shape([(x - pw, y + h*0.4), (x + pw, y + h*0.4), (x + pw*1.02, y + w*0.42), (x - pw*1.02, y + w*0.42)], RUST_S, shadow='#5f2a14', shade_dir=(1, 0), shade_w=0.25, lw=9)
    T.shape(ellipse_pts(x, y + w*0.42, pw*1.35, h*0.55, 30), '#7d8798', lw=8)
    if op > 0.02:
        T.shape(ellipse_pts(x, y + h*0.4, pw, h*0.62, 30), '#1b1422', lw=9)
        a = -2.0*op; ca, sa = math.cos(a), math.sin(a); px = x + w*0.46
        pl = [(px + (q - px)*ca - (r - y)*sa, y + (q - px)*sa + (r - y)*ca) for q, r in ellipse_pts(x, y, w/2, h*(1 + 0.8*op), 36)]
        T.shape(pl, RUST, shadow=RUST_S, shade_dir=(0, 1), lw=9); return
    T.shape([(x - w/2, y), (x - w/2, y + h*0.7)] + ellipse_pts(x, y + h*0.7, w/2, h, 26, math.pi, 0) + [(x + w/2, y)], RUST_S, lw=9)
    T.shape(ellipse_pts(x, y, w/2, h, 44), RUST, shadow=RUST_S, shade_dir=(0.4, 1), shade_w=0.10, lw=9)
    for i in range(10):
        a = i*math.pi/5 + 0.2; bx, by = x + w*0.41*math.cos(a), y + h*0.80*math.sin(a)
        T.shape(ellipse_pts(bx, by - w*0.012, w*0.036, h*0.14, 14), '#e8a06a', shadow='#a05a30', lw=6)
    for dx, dy, r in ((-0.16, 0.1, 0.05), (0.12, -0.25, 0.035), (0.02, 0.35, 0.03)): T.flat(ellipse_pts(x + dx*w, y + dy*h, r*w, r*w*0.4, 16), '#e59a55')

def arctic(T, t):
    T.flat(rect(-600, -600, 2300, 1900), '#8ccdf5'); T.flat(rect(-600, 620, 2300, 500), '#bfe6fb')
    for px, ph, pw in ((130, 330, 420), (900, 420, 470), (520, 230, 330)):
        T.shape([(px - pw, 1180), (px, 1180 - ph), (px + pw, 1180)], '#86a7cf', shadow='#6689b8', lw=9)
        T.shape([(px - pw*0.3, 1180 - ph*0.7), (px, 1180 - ph), (px + pw*0.3, 1180 - ph*0.7), (px + pw*0.1, 1180 - ph*0.6), (px - pw*0.1, 1180 - ph*0.74)], '#ffffff', lw=7)
    T.shape([(-300, 1150)] + [(x, 1140 + 16*math.sin(x/120)) for x in range(-300, 1500, 40)] + [(1500, 2300), (-300, 2300)], '#eef6fd', shadow='#cbdff0', shade_dir=(0, -1), shade_w=0.02, lw=9)
    for x, y in ((90, 1300), (960, 1260), (860, 1600), (150, 1660)): T.shape(ellipse_pts(x, y, 46, 24, 18), '#93a0b5', shadow='#6f7c92', shade_dir=(0, 1), lw=7)

def miner(T, t, x, y, s, f=1):
    """original little mine worker: round head, yellow helmet with a lamp"""
    q = lambda pts: [(x + a*s*f, y + b*s) for a, b in pts]
    T.shape(q([(-50, 0), (-44, -110), (44, -110), (50, 0)]), '#3a8fd8', shadow='#2767a3', lw=8)
    sw = 0.5*math.sin(t*10); a = -0.9 + sw; hx, hy = 40 + 80*math.cos(a), -80 + 80*math.sin(a)
    T.stroke(q([(hx, hy), (hx + 16, hy - 96)]), lw=20*s + 6); T.stroke(q([(hx, hy), (hx + 16, hy - 96)]), lw=20*s, col='#b07a45')
    T.shape(q([(hx - 42, hy - 70), (hx + 14, hy - 114), (hx + 80, hy - 70), (hx + 14, hy - 90)]), '#c9d2e0', lw=7)
    T.shape(q(noodle_pts((34, -84), (hx, hy), 10, 30, 28)), '#3a8fd8', lw=7)
    T.shape(q(ellipse_pts(0, -172, 72, 68, 30)), '#f7f5ef', lw=8)
    for e in (-10, 34): T.shape(q(ellipse_pts(e, -164, 18, 20, 16)), '#ffffff', lw=6); T.dot(*q([(e + 5, -162)])[0], 7*s, '#1b1422')
    T.stroke(q([(-4, -128), (14, -122), (32, -130)]), lw=7)
    T.shape(q(ellipse_pts(0, -196, 80, 62, 20, math.pi, 2*math.pi) + [(96, -192), (-84, -192)]), GOLD_, shadow='#dda31c', lw=8)
    T.shape(q(ellipse_pts(40, -226, 18, 18, 14)), '#fffbe0', lw=6)

def nugget(T, x, y, r): T.shape([(x + r*k*math.cos(a), y + r*k*math.sin(a)) for a, k in zip(np.linspace(0, 5.6, 8), (1, .8, 1.05, .82, 1, .85, 1.08, .8))], GOLD_, shadow='#d99a1c', lw=7)

def fish(T, t, x, y, s):
    """original goofy deep-sea fish with a lamp"""
    y += 12*math.sin(t*3)
    T.shape([(x + 95*s, y), (x + 170*s, y - 60*s), (x + 150*s, y), (x + 170*s, y + 60*s)], '#6a4fc9', lw=8)
    T.shape(ellipse_pts(x, y, 112*s, 86*s, 32), '#8a6ae8', shadow='#5f43b8', shade_dir=(0, 1), lw=8)
    T.stroke([(x - 20*s, y - 82*s), (x - 60*s, y - 150*s), (x - 120*s, y - 130*s)], lw=8); T.glow(x - 125*s, y - 125*s, 24*s, '#fff27a'); T.shape(ellipse_pts(x - 125*s, y - 125*s, 20*s, 20*s, 14), '#fff27a', lw=6)
    T.shape(ellipse_pts(x - 45*s, y - 20*s, 30*s, 32*s, 18), '#ffffff', lw=7); T.dot(x - 54*s, y - 16*s, 11*s, '#1b1422')
    T.stroke([(x - 100*s, y + 26*s), (x - 60*s, y + 42*s), (x - 20*s, y + 32*s)], lw=8)
    for i in range(3): T.shape([(x + (-84 + 26*i)*s, y + 34*s), (x + (-76 + 26*i)*s, y + 8*s), (x + (-66 + 26*i)*s, y + 38*s)], '#ffffff', lw=5)

# ------------------------------------------------------------------ shot 1: the lid
T_W, T_SH, T_HOP = [0.0], [0.0], [0.0]
def sh_lid(K, T, t, u):
    home(T, 1.0 + 0.01*u); arctic(T, t); c = T.c
    sh = t - T_SH[0]; hp = t - T_HOP[0]; X, Y = 520, 1440
    lid(T, X, Y, 200, ease(sh/0.35))
    k = 1 - ease(sh/0.45); s = 0.28 + 0.57*k
    if hp < 0.46:
        q = clamp(hp/0.46); x = 225 + (X - 225)*q if hp > 0 else 225; y = 1690 + (Y + 70 - 1690)*q - 330*math.sin(math.pi*q) if hp > 0 else 1690
        if q > 0.85:
            c.save(); X1, Y1 = T.xf((0, Y + 8)); c.rectangle(0, 0, W, Y1); c.clip()
        P = pose('shock' if sh > 0 else 'confused', 'arms_up' if sh > 0 else 'rest', x=x, y=y, s=s, look=(0.8, 0.1), jit=jitter(t, 7) if 0 < sh < 0.5 else 0)
        K.kiko(T, t, **P)
        if q > 0.85: c.restore()
    K.nova(T, t, **pose('excited', 'clicker', x=860, y=1690, s=0.85, look=(-0.7, 0.2), press=1.0 if 0 < sh < 0.3 else 0.0))
    if 0 < sh < 0.55:
        for i in range(10):
            a = i*0.63; r = 60 + 420*ease(sh/0.5); T.shape(star(225 + r*math.cos(a), 1480 + r*math.sin(a), 34*(1 - sh/0.55) + 4, 12, 4, 0.4), ('#7cf3ff', '#ff6bd6', GOLD_)[i % 3], lw=6)
    if t < T_W[0]: label(c, 'YEP!', 540, 330, 230, '#ffffff', -0.03, pop_(u))
    elif sh < 0:
        v = t - T_W[0]; label(c, '9 INCHES', 540, 310, 190, GOLD_, -0.03, pop_(v)); label(c, '(23 CM)', 540, 470, 96, '#ffffff', 0.01, pop_(v - 0.15))
        for sg in (-1, 1): T.stroke([(X, 1340), (X + sg*96*clamp(v/0.2), 1340)], lw=16, col=RED); T.stroke([(X + sg*100, 1305), (X + sg*100, 1375)], lw=14, col=RED)
    else: label(c, 'SHRINK!', 540, 330, 200, '#7cf3ff', -0.03, pop_(sh, 2))

# ------------------------------------------------------------------ shots 2-5: one uncut fall
PXM, EYE, FX, HWD = 1000, 1060, 540, 165            # px per mile, screen y of the current depth, shaft centre, half width
KN = []                                             # (time, miles)
def depth(t):
    for (a, p), (b, q) in zip(KN, KN[1:]):
        if t <= b: return p + (q - p)*ease((t - a)/(b - a))
    return KN[-1][1]
COLS = [(0, '#a8794f'), (1.2, '#8d6a5a'), (2.6, '#7b7488'), (4.0, '#66688e'), (5.6, '#6a527f'), (6.7, '#8f4258'), (7.6, '#d4502c'), (9, '#ff8a2a')]
def rock(m):
    for (a, p), (b, q) in zip(COLS, COLS[1:]):
        if m <= b: return mixc(p, q, clamp((m - a)/(b - a)))
    return COLS[-1][1]
TB = [0.0]
def sh_fall(K, T, t, u):
    home(T); c = T.c; D = depth(t); v = (depth(t + 0.04) - depth(t - 0.04))/0.08
    Yd = lambda m: EYE + (m - D)*PXM
    m0 = math.floor((D - 1.2)*5)/5
    for i in range(12):                                         # strata
        m = m0 + i*0.2; y = Yd(m)
        col = rock(m); col = mixc(col, '#000000', 0.10) if round(m*5) % 2 else col
        T.shape([(-80, y)] + [(x, y + 26*math.sin(x/140 + m*9)) for x in range(-80, 1200, 60)] + [(1200, y + 260), (-80, y + 260)], col, lw=6, seed=int(round(m*5)) + 50)
        rng = np.random.default_rng(int(round(m*5)) + 100)
        for j in range(4):
            x = rng.uniform(30, 330) if j % 2 else rng.uniform(750, 1050); r = rng.uniform(14, 34); yy = y + rng.uniform(60, 180)
            T.flat(ellipse_pts(x, yy, r*1.3, r, 14), mixc(col, '#ffffff' if j < 2 else '#000000', 0.16))
    # rung 1: the gold mine (both sides of the hole)
    y = Yd(2.5)
    if -500 < y < 2500:
        T.shape([(-60, y - 330), (330, y - 300), (350, y + 160), (-60, y + 160)], '#33283f', lw=11); T.shape([(1140, y - 330), (750, y - 300), (730, y + 160), (1140, y + 160)], '#33283f', lw=11)
        for x in (40, 1040): T.shape(rect(x - 18, y - 310, 36, 470), '#9a6a40', lw=7)
        miner(T, t, 170, y + 158, 1.0, -1); miner(T, t + 0.4, 880, y + 158, 1.0, 1)
        for x, yy, r in ((290, 120, 34), (70, 130, 40), (780, 125, 32), (1000, 128, 42), (250, -220, 26), (820, -230, 30)): nugget(T, x, y + yy, r)
    # rung 2: Everest hanging upside down, tip at 5.5 mi
    y = Yd(5.5)
    if -300 < y < 3300:
        ms = [(-260, y - 1700), (700, y - 1700), (330, y - 360), (262, y - 250), (215, y), (120, y - 200), (40, y - 330)]
        T.shape(ms, '#7f9cc9', shadow='#5c7aab', lw=11); T.shape([(330, y - 360), (262, y - 250), (215, y), (120, y - 200), (40, y - 330), (110, y - 300), (170, y - 390), (240, y - 310)], '#ffffff', lw=9)
    # rung 3: ocean trench, floor at 6.8 mi
    y = Yd(6.8)
    if -300 < y < 3300:
        T.shape([(700, y - 1500), (1200, y - 1500), (1200, y - 20), (960, y), (880, y), (770, y - 330)], '#2f7fd0', shadow='#1d569c', shade_dir=(0, 1), lw=11)
        for i in range(6):
            q = (t*0.6 + i/6) % 1; T.shape(ellipse_pts(880 + 34*i, y - 60 - 700*q, 13, 13, 12), '#a9dcff', lw=5)
        fish(T, t, 925, y - 210, 0.82)
    # the hole
    yb = Yd(7.62) + 190
    top = max(-60, Yd(0)); bot = min(2000, yb)
    gl = clamp((D - 6.9)/0.7)
    T.shape([(FX - HWD, top)] + [(FX - HWD + 8*math.sin(yy/47), yy) for yy in range(int(top), int(bot), 60)] + [(FX - HWD, bot), (FX + HWD, bot)] + [(FX + HWD + 8*math.sin(yy/53), yy) for yy in range(int(bot), int(top), -60)] + [(FX + HWD, top)], mixc('#20182e', '#7a1f14', gl), lw=12)
    if yb < 2000:
        for i in range(9):
            q = (t*0.9 + i/9) % 1; T.dot(FX - 130 + 260*((i*0.37) % 1), yb - 560*q, 9*(1 - q) + 3, ('#ffd43b', '#ff8a2a')[i % 2])
        T.shape([(FX - HWD, yb)] + [(FX - HWD + 33*j, yb - 14 - 12*math.sin(t*5 + j)) for j in range(11)] + [(FX + HWD, yb), (FX + HWD, yb + 60), (FX - HWD, yb + 60)], '#ffb02e', lw=8)
    vv = min(1, abs(v)/1.5)
    if vv > 0.08:                                               # wind streaks
        for i in range(12):
            q = (t*3.4 + i*0.37) % 1; x = FX - 140 + (i*71) % 280; yy = 1950 - 2100*q; T.stroke([(x, yy), (x, yy + 170*vv)], lw=7, col='#ffffff', alpha=0.55*vv)
    land = t >= KN[-1][0]
    fl = 0 if land else 18*math.sin(t*9)
    P = pose('shock', 'arms_up', x=FX + fl*0.6, y=(yb - 12 if land else EYE + 178), s=0.52, look=(0, 0.5), rot=0 if land else 0.10*math.sin(t*7), sq=land_sq(t, KN[-1][0]),
             o=0.75 if not land else 0.4, legL=(-14, -20*abs(math.sin(t*14))), legR=(14, -20*abs(math.cos(t*14)))) if not land else pose('shock', 'hands_head', x=FX, y=yb - 12 - 34*abs(math.sin((t - KN[-1][0])*9)), s=0.52, look=(0, 0.6), sq=land_sq(t, KN[-1][0]))
    K.kiko(T, t, **P)
    # rung titles
    if t >= TB[0]: v2 = t - TB[0]; label(c, '356°F', 540, 330, 250, GOLD_, -0.03, pop_(v2, 1.9)); label(c, '(180°C)', 540, 510, 110, '#ffffff', 0.01, pop_(v2 - 0.12))
    else:
        label(c, f'{D:.1f} MILES', 540, 300, 185, '#ffffff' if vv > 0.3 else GOLD_, -0.02, 1.0); label(c, f'{D*1.609:.1f} KM', 540, 445, 92, '#ffffff', -0.02, 1.0)
        for ln, f, txt, col in ((2, 0.55, 'GOLD MINE!', GOLD_), (3, 0.42, 'EVEREST!', '#ffffff'), (4, 0.55, 'OCEAN FLOOR!', ICE)):
            t1 = K.at(ln, f); t2 = K.E(ln) + 0.12
            if t1 <= t < t2: label(c, txt, 540 if len(txt) < 12 else 440, 600, 120 if len(txt) < 12 else 96, col, 0.02, pop_(t - t1))

# ------------------------------------------------------------------ cookies
def sh_cookie(K, T, t, u):
    home(T, 1.0 + 0.015*u); c = T.c; burst(c, W, H, 540, 1200, '#ff9a2e', '#8a1c14', spin=t*0.1)
    T.shape([(-60, 1560)] + [(x, 1545 + 20*math.sin(x/90 + t*2)) for x in range(-60, 1200, 40)] + [(1200, 2100), (-60, 2100)], '#ff6a1f', shadow='#c93a14', shade_dir=(0, -1), shade_w=0.04, lw=10)
    P = pose('happy', 'arms_up', x=540, y=1690, s=1.15, look=(0.1, -0.9), er=46, armF=((-170, -150), 40), armB=((170, -150), -40)); K.kiko(T, t, **P)
    HYt = 800                                                 # tray held above the cap
    T.shape([(170, HYt), (910, HYt), (870, HYt + 62), (210, HYt + 62)], '#c9d2e0', shadow='#8f9bb0', shade_dir=(0, 1), lw=10)
    for i in range(4):
        x = 270 + i*180; k = back((u + 0.1 - i*0.12)/0.4, 1.5); k = max(0.35, k)
        T.shape(ellipse_pts(x, HYt - 24*k, 84*k, 44*k, 24), '#e0a05a', shadow='#b87436', shade_dir=(0, 1), lw=8)
        for dx, dy in ((-34, -30), (6, -46), (36, -22), (-4, -14)): T.dot(x + dx*k, HYt + dy*k + 2, 10*k, '#5a2c16')
        for j in (0, 1):
            q = (t*0.9 + i*0.3 + j*0.5) % 1; T.stroke([(x + 12*math.sin(q*9), HYt - 90 - 120*q), (x + 12*math.sin(q*9 + 1.4), HYt - 130 - 120*q)], lw=11, col='#ffffff', alpha=0.8*(1 - q))
    label(c, 'DING!', 540, 400, 230, GOLD_, -0.05, pop_(u - 0.1, 2))

# ------------------------------------------------------------------ soft rock
T_OZ, T_QT = [0.0], [0.0]
def sh_soft(K, T, t, u):
    q = ease((t - T_OZ[0] + 0.35)/1.5); home(T); c = T.c; qt = t - T_QT[0]
    T.flat(rect(-50, -50, 1200, 2050), '#4a1420')
    jt = jitter(t, 9) if 0.1 < q < 0.98 else 0
    T.shape(rect(502 + jt, -60, 76, 1150), '#aab6c8', shadow='#74819a', shade_dir=(1, 0), shade_w=0.3, lw=9)     # drill string + bit
    for i in range(6): T.stroke([(504 + jt, 60 + 180*i), (576 + jt, 100 + 180*i)], lw=8)
    T.shape([(430 + jt, 1080), (650 + jt, 1080), (680 + jt, 1230), (540 + jt, 1370), (400 + jt, 1230)], '#ffd43b', shadow='#d08a1c', shade_dir=(1, 0.3), lw=11)
    for dx in (-70, 0, 70): T.shape([(505 + dx + jt, 1230), (575 + dx + jt, 1230), (540 + dx + jt, 1310)], '#eef3fa', lw=7)
    for sg in (-1, 1):                                          # oozing walls
        pts = [(540 + sg*700, -80)]
        for yy in range(-80, 2040, 50):
            b = 320 - q*(225 + 45*math.sin(yy/120 + t*2 + sg))*math.exp(-((yy - 1130)/560)**2) + 14*math.sin(yy/70 + t*3)
            pts.append((540 + sg*max(b, 48), yy))
        pts.append((540 + sg*700, 2040)); T.shape(pts, '#ff7a3a', shadow='#d4481f', shade_dir=(-sg, 0), shade_w=0.06, lw=12)
        ex = 540 + sg*(415 - 70*q)
        for d in (-48, 48): T.shape(ellipse_pts(ex + d, 1080, 40, 44, 20), '#ffffff', lw=8); T.dot(ex + d - sg*16, 1088, 17, '#1b1422')
        for d in (-48, 48): T.stroke([(ex + d - 34, 1012 - sg*d*0.18), (ex + d + 34, 1012 + sg*d*0.18)], lw=11)
        T.shape(ellipse_pts(ex, 1180, 46, 16 + 16*abs(math.sin(t*5)), 18), '#7a1c12', lw=8)
        for i in range(3): T.flat(ellipse_pts(540 + sg*(470 - 30*i), 760 + 330*i + (500 if i else 0)*0.4, 34, 20, 14), '#ffab6b')
    if t < T_OZ[0]: label(c, 'TOO HOT!', 540, 330, 200, GOLD_, -0.03, pop_(u))
    elif qt < 0: label(c, 'SOFT ROCK!', 540, 330, 175, '#ffffff', -0.03, pop_(t - T_OZ[0]))
    else: label(c, '20 YEARS...', 540, 300, 150, '#ffffff', -0.03, pop_(qt)); label(c, 'THEY QUIT!', 540, 490, 180, RED, 0.02, pop_(t - K.at(7, 0.90), 2))
    K.kiko(T, t, **pose('shock', 'hands_head', x=190, y=1700, s=0.60, look=(0.6, -0.8), jit=jitter(t, 5))); K.nova(T, t, **pose('worried', 'present', x=890, y=1700, s=0.58, look=(-0.6, -0.8), sweat=False))

# ------------------------------------------------------------------ Earth cutaway
T_PC = [0.0]
def sh_earth(K, T, t, u):
    home(T, 1.0 + 0.01*u); c = T.c; T.flat(rect(-200, -200, 1500, 2400), '#150c36')
    rng = np.random.default_rng(3)
    for i in range(70): T.dot(rng.uniform(0, 1080), rng.uniform(0, 1920), rng.uniform(2, 5), '#ffffff')
    X, Y, R = 540, 1290, 450
    T.shape(ellipse_pts(X, Y, R, R, 70), '#3d8ff0', shadow='#2a63b8', lw=11)
    for g in ([(150, 1150), (260, 1010), (330, 1090), (270, 1230), (180, 1260)], [(200, 1440), (300, 1400), (330, 1530), (260, 1590)]): T.shape(g, '#4fc57a', lw=8)
    wa0, wa1 = -math.pi/2 - 0.10, -math.pi/2 + 1.75
    for r, col in ((1.0, '#a8794f'), (0.975, '#ff7a3a'), (0.55, '#ffb02e'), (0.20, '#fff2a8')):
        T.shape([(X, Y)] + ellipse_pts(X, Y, R*r, R*r, 40, wa0, wa1), col, lw=8)
    q = ease((t - T_PC[0])/0.9)
    for i in range(14):                                         # dashed way still to go
        y0 = Y - R + 26 + i*30
        if i/14 < q: T.stroke([(X + 22, y0), (X + 22, y0 + 15)], lw=12, col='#ffffff')
    T.stroke([(X + 22, Y - R - 4), (X + 22, Y - R + 6)], lw=14, col=RED)
    arrow(c, 800, 690, X + 60, Y - R - 22, RED, 26); label(c, 'THE HOLE', 800, 650, 88, '#ffffff', 0.03, pop_(u - 0.05))
    label(c, '0.2%', 540, 330, 290, GOLD_, -0.03, pop_(t - T_PC[0], 1.9))
    label(c, '3,950 MILES', 822, 1215, 68, '#ffffff', 0, pop_(t - T_PC[0] - 0.6)); label(c, 'TO GO!', 822, 1295, 68, '#ffffff', 0, pop_(t - T_PC[0] - 0.7))
    K.kiko(T, t, **pose('shock', 'hands_head', x=290, y=930, s=0.50, look=(0.7, 0.3), rot=-0.35))

# ------------------------------------------------------------------ punch
PUNCH_BG = ('#4fb9ff', '#1b2a7a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.8, 0.45), blink=False)
def punch_hero(T, t, x, y, k, mark=True):
    T.shape([(-200, 1560)] + [(x_, 1545 + 14*math.sin(x_/110)) for x_ in range(-200, 1400, 40)] + [(1400, 2300), (-200, 2300)], '#eef6fd', shadow='#cbdff0', shade_dir=(0, -1), shade_w=0.02, lw=9, seed=77)
    lid(T, 300, 1380, 470)
    if t is not None and mark: label(T.c, '?', 300, 1060, 380, GOLD_, -0.08)

def shots(K):
    P = dict(sub='UNDER THIS LID?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_W[0] = K.at(1, 0.24); T_SH[0] = K.at(1, 0.66); T_HOP[0] = K.E(1) - 0.32
    t0 = K.L(2) - 0.05
    KN[:] = [(t0 - 0.1, 0.15), (K.at(2, 0.50), 2.40), (K.E(2) + 0.1, 2.52), (K.at(3, 0.45), 5.42), (K.E(3) + 0.05, 5.55), (K.at(4, 0.55), 6.86), (K.E(4) + 0.1, 7.02), (K.S(5) + 0.15, 7.62)]
    TB[0] = K.at(5, 0.50); T_OZ[0] = K.at(7, 0.12); T_QT[0] = K.at(7, 0.70); T_PC[0] = K.at(8, 0.22)
    K.punch(0.0, 'DEEPEST HOLE', **P)
    K.custom(K.L(1), sh_lid, sfx='swoop')
    K.custom(t0, sh_fall, sfx='whistle_down')
    K.custom(K.L(6), sh_cookie, sfx='chime4')
    K.custom(K.L(7), sh_soft, sfx='swoop')
    K.custom(K.L(8), sh_earth, sfx='swoop')
    K.sfx += [(T_W[0], 'pop2', 0.3), (T_SH[0], 'whistle_down', 0.3), (T_HOP[0], 'boing', 0.3), (K.at(2, 0.55), 'chime', 0.22), (K.at(3, 0.42), 'pop2', 0.3),
              (K.at(4, 0.55), 'bloop', 0.35), (KN[-1][0], 'fwump', 0.45), (TB[0], 'chime4', 0.22), (T_OZ[0], 'bloop', 0.3), (T_OZ[0] + 0.5, 'bloop', 0.3),
              (K.at(7, 0.90), 'nope', 0.3), (T_PC[0], 'pop2', 0.3), (K.E(2) + 0.2, 'swoop', 0.2), (K.E(3) + 0.1, 'swoop', 0.2)]
    t_end = K.L(9); K.punch(t_end, 'DEEPEST HOLE', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=790)
        poll_chip(T.c, 270, 640, 'OPEN IT!', '#1f8a5a', back((u - 0.15)/0.3, 1.6)*out)
        poll_chip(T.c, 800, 640, 'NO WAY!', '#d4253a', back((u - 0.7)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.15, 'pop', 0.22), (t_end + 0.7, 'pop', 0.22)]
    EXTRA_SFX[:] = [(KN[-1][0], S.impact(1.4), 0.25), (K.at(7, 0.90), S.impact(1.2), 0.18)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1000, '#4fb9ff', '#14206a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0)); punch_hero(T, 0.3, 0, 0, 1, False)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=790, y=2060, s=1.3))
    big_text(c, "WHAT'S UNDER", 540, 250, 150, max_w=1000)
    big_text(c, 'THIS LID?!', 540, 450, 215, hl=1, hl_col='#ffd43b', max_w=1010)
    arrow(c, 320, 980, 290, 1210, '#ff3d4f', 40)
    emoji_burst(c, 300, 780, 250, ' ', '#ff3d4f', -0.10); label(c, '7.6', 296, 730, 170, '#ffffff', -0.1); label(c, 'MILES!', 308, 860, 100, GOLD_, -0.1)
