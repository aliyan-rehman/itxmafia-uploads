# SPINE: ONE live LEG COUNTER and ONE creature that grows leg by leg on screen: you (2), a spider (8), the leggiest
# centipede (382), a California millipede (750) ... 'millipede' means a thousand feet, but none had 1,000 until 2021,
# so the last body grows until it fills the screen and the counter smashes past 1,000 to 1,306.
"""EP93 - Which Animal Has the MOST Legs? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('MOST LEGS?!' / '1,306 LEGS!' + a coiled pale millipede + counter) and a seamless loop.
Topic family: ANIMAL ANATOMY / BUGS (first leg-count / millipede topic). Different family from yesterday's last Short
(ep92 oldest thing: geology / deep time) and from ep91 (human body / nose).
Experiment (one variable): GROW-AS-YOU-COUNT. The creature's body is drawn growing segment by segment along a
serpentine path while the counter rolls, so the number is SEEN as length (382 = one row, 750 = two rows,
1,306 = fills the whole board). Compare 40-90% retention with ep88 (relative lane) and ep92 (off-the-chart break).
Gate score: curiosity 5, relatable 3, visual 5, fact certainty 5, freshness 4 = 22/25.
People wonder: 'how many legs does a millipede have' / 'does a millipede have 1000 legs' are classic kid and
'People also ask' questions; the 2021 discovery made NatGeo, Scientific American and the NHM news. Fresh angle: the
name-vs-reality twist (none lived up to the name until 2021) told as a growing ladder.
Facts (checked 2026-12-27):
- Eumillipes persephone: 1,306 legs (largest female), the first millipede with more than 1,000 legs; found about
  60 m (200 ft) underground in a mineral-exploration drill hole in the Goldfields of Western Australia; about 95 mm
  long, under 1 mm wide; no eyes. Published 16 Dec 2021 (Marek et al., Scientific Reports 11:23126 / PMC8677783;
  NHM London news 20 Dec 2021; National Geographic; Scientific American).
- Before it, no millipede had been described with more than 750 legs (Scientific Reports); 'millipede' = thousand feet
  and none lived up to the name (NHM). Previous record Illacme plenipes, up to 750 legs, California (Scientific Reports,
  NHM, National Geographic, Live Science 2012).
- Leggiest centipede: Gonibregmatus plurimipes, Fiji, 382 legs (Scientific Reports; NHM).
- Spider 8 legs, human 2 (common knowledge). Many millipede species have fewer than 100 legs (Scientific American).
Not used: male counts (818 etc.), depth range 15-60 m detail, the Puerto Rico 742 species, 'always odd pairs' claim
(not in the sources read)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal has the most legs?", cap="Which animal has the MOST legs?!", gap=0.2),
    dict(who=N, text="You've got two. A spider? Eight.", cap="You've got 2. A SPIDER? 8.", gap=0.12),
    dict(who=N, text="The leggiest centipede? Three hundred and eighty two!", cap="The leggiest CENTIPEDE? 382!", gap=0.12),
    dict(who=N, text="This millipede from California? Seven hundred and fifty!", cap="This MILLIPEDE from California? 750!", gap=0.12),
    dict(who=K_, text="Wait, doesn't millipede mean a thousand feet?", cap="Wait... doesn't MILLIPEDE mean a THOUSAND feet?!", gap=0.12),
    dict(who=N, text="It does. But none had a thousand legs, until twenty twenty one.",
         cap="It does. But NONE had 1,000 legs... until 2021!", gap=0.12),
    dict(who=N, text="Sixty metres underground in Australia: one thousand three hundred and six legs!",
         cap="60 metres underground in Australia: 1,306 LEGS!", gap=0.15),
    dict(who=K_, text="Spider or millipede, which one scares you more?", cap="SPIDER or MILLIPEDE... which scares YOU more?!", gap=1.9),
]
META = dict(
    id='ep93_most_legs', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Animal Has the MOST Legs? \U0001F300 #Swirlverse",
    description=("Which animal has the MOST legs? \U0001F41B\n"
                 "• You: 2  • Spider: 8\n"
                 "• The leggiest centipede (Gonibregmatus plurimipes, Fiji): 382\n"
                 "• Illacme plenipes, a millipede from California: up to 750, the record for years\n"
                 "• Eumillipes persephone: 1,306 legs! Found about 60 m (200 ft) underground in a drill hole in Western Australia, "
                 "described in 2021. It is under 1 mm wide, about 9.5 cm long, and has no eyes.\n"
                 "'Millipede' means 'a thousand feet', but no millipede had 1,000 legs until this one.\n"
                 "Spider or millipede, which one scares you more? \U0001F447 Send this to someone who hates bugs!\n\n"
                 "Sources: Marek et al. 2021, Scientific Reports; Natural History Museum London; National Geographic; "
                 "Scientific American; Live Science.\n\n"
                 "#shorts #science #animals #funfacts #millipede #swirlverse"),
    tags=['most legs animal', 'animal with the most legs', 'millipede legs', 'how many legs does a millipede have',
          'eumillipes persephone', '1306 legs', 'centipede', 'animal facts', 'bug facts', 'science shorts', 'fun facts',
          'swirlverse', 'animation'],
    topic="which animal has the most legs / leg-count ladder (you 2, spider 8; leggiest centipede Gonibregmatus plurimipes 382 - Marek 2021 Sci Rep, NHM; Illacme plenipes up to 750, California, old record - Sci Rep, NHM, NatGeo, Live Science; Eumillipes persephone 1,306, first >1,000-leg millipede, ~60 m underground drill hole, Western Australia, eyeless, <1 mm wide, 2021 - Sci Rep, NHM, NatGeo, Sci Am; 'millipede' = thousand feet, none lived up to it before - NHM)",
    category='animals / anatomy (bugs)',
    hook="K.punch 'MOST LEGS?!' / '1,306 LEGS!' + coiled pale millipede filling the board at frame 0 -> ONE live LEG COUNTER + ONE serpentine body growing leg by leg: you 2 -> spider 8 (legs pop) -> centipede 382 (one row) -> California millipede 750 (two rows) -> 'MILLI = 1,000?' goal line + NONE UNTIL 2021! stamp -> soil cross-section, ghost-white eyeless millipede grows to 1,306 and fills the board, counter smashes the 1,000 line -> punch frame with TEAM SPIDER / TEAM MILLIPEDE chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ORANGE, GREEN, CYAN = '#ffd43b', '#ff3d4f', '#ff8a1f', '#3fb950', '#4fd8ff'
INK = (0.17, 0.15, 0.21)

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

_PATHS = {}
def serp(x0, x1, y0, rowh, rows):
    """serpentine path sampled every 1 px: arrays x, y, angle; rows run left->right, right->left ... with U-turns"""
    key = (x0, x1, y0, rowh, rows)
    if key in _PATHS: return _PATHS[key]
    P = []
    r = rowh/2
    for k in range(rows):
        y = y0 + k*rowh
        n = int(x1 - x0)
        xs = np.linspace(x0, x1, n) if k % 2 == 0 else np.linspace(x1, x0, n)
        for xx in xs: P.append((xx, y))
        if k < rows - 1:
            cx = x1 if k % 2 == 0 else x0
            m = int(math.pi*r)
            for j in range(1, m):
                a = -math.pi/2 + math.pi*j/m
                if k % 2 == 0: P.append((cx + r*math.cos(a), y + r + r*math.sin(a)))
                else: P.append((cx - r*math.cos(a), y + r + r*math.sin(a)))
    P = np.array(P)
    d = np.diff(P, axis=0, append=P[-1:] + (P[-1:] - P[-2:-1]))
    ang = np.arctan2(d[:, 1], d[:, 0])
    _PATHS[key] = (P[:, 0], P[:, 1], ang)
    return _PATHS[key]

def critter(c, path, nlegs, spacing, t, body='#e8a060', dark='#8a4a1a', leg='#5a2a10', bw=34, ll=30, eyes=True, glow=False):
    """a many-legged body along `path`, long enough to carry `nlegs` legs (one pair per `spacing` px); head at the
    growing end. Drawn with plain cairo (one path) so 1,306 legs stay fast."""
    xs, ys, an = path
    pairs = int(nlegs)//2
    if nlegs < 1: return
    L = int(min(len(xs) - 1, max(8, pairs*spacing + 10)))
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # legs
    c.new_path()
    for k in range(pairs):
        i = int(min(L, 6 + k*spacing))
        x, y, a = xs[i], ys[i], an[i]
        nx, ny = -math.sin(a), math.cos(a); tx, ty = math.cos(a), math.sin(a)
        sw = 7*math.sin(k*0.55 - t*14)
        for sd in (-1, 1):
            bx, by = x + nx*sd*bw*0.45, y + ny*sd*bw*0.45
            c.move_to(bx, by); c.line_to(bx + nx*sd*ll + tx*sw, by + ny*sd*ll + ty*sw)
    c.set_source_rgb(*hexc(leg)[:3]); c.set_line_width(5.5); c.stroke()
    # body
    c.new_path(); c.move_to(xs[0], ys[0])
    for i in range(0, L, 3): c.line_to(xs[i], ys[i])
    c.line_to(xs[L], ys[L])
    if glow:
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(bw + 26); c.stroke_preserve()
    c.set_source_rgb(*INK); c.set_line_width(bw + 8); c.stroke_preserve()
    c.set_source_rgb(*hexc(body)[:3]); c.set_line_width(bw); c.stroke()
    # segment rings
    c.new_path()
    for i in range(10, L - 6, 9):
        x, y, a = xs[i], ys[i], an[i]
        nx, ny = -math.sin(a), math.cos(a)
        c.move_to(x - nx*bw*0.42, y - ny*bw*0.42); c.line_to(x + nx*bw*0.42, y + ny*bw*0.42)
    c.set_source_rgb(*hexc(dark)[:3]); c.set_line_width(2.5); c.stroke()
    # head + antennae
    x, y, a = xs[L], ys[L], an[L]
    tx, ty = math.cos(a), math.sin(a); nx, ny = -ty, tx
    hx, hy = x + tx*6, y + ty*6
    for sd in (-1, 1):
        wig = 0.25*math.sin(t*9 + sd)
        c.move_to(hx + tx*8, hy + ty*8)
        c.line_to(hx + tx*30 + nx*sd*14 + nx*wig*10, hy + ty*30 + ny*sd*14 + ny*wig*10)
        c.line_to(hx + tx*44 + nx*sd*28, hy + ty*44 + ny*sd*28)
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.arc(hx, hy, bw*0.72, 0, 2*math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(hx, hy, bw*0.72 - 4, 0, 2*math.pi); c.set_source_rgb(*hexc(body)[:3]); c.fill()
    if eyes:
        for sd in (-1, 1):
            c.arc(hx + tx*5 + nx*sd*7, hy + ty*5 + ny*sd*7, 3.6, 0, 2*math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()

def spider(T, x, y, s, nlegs=8, t=0.0):
    """cartoon spider, (x, y) = body centre; legs appear one by one (nlegs 0..8)"""
    order = [0, 4, 1, 5, 2, 6, 3, 7]
    shown = set(order[:int(nlegs)])
    for j in range(8):
        if j not in shown: continue
        sd = -1 if j < 4 else 1; q = j % 4
        a0 = (-0.75 + q*0.45)
        w = 0.06*math.sin(t*8 + j)
        kx, ky = x + sd*s*170*math.cos(a0 + w), y + s*(-120 + q*70)
        fx, fy = x + sd*s*300*math.cos(a0*0.6 + w), y + s*(40 + q*55)
        T.stroke([(x + sd*40*s, y + (q - 1.5)*20*s), (kx, ky), (fx, fy)], lw=20*s + 4, col='#2b2735')
    T.shape(ellipse_pts(x, y + 60*s, 130*s, 115*s, 36), '#4a3a6a', shadow='#2a1f40', shade_w=0.35, lw=8)
    T.shape(ellipse_pts(x, y - 70*s, 80*s, 70*s, 30), '#5a4a7a', shadow='#2a1f40', shade_w=0.3, lw=8)
    for ex in (-28, 28):
        T.shape(ellipse_pts(x + ex*s, y - 80*s, 24*s, 26*s, 14), '#ffffff', lw=5); T.dot(x + ex*s, y - 76*s, 11*s + 1, '#2b2735')
    T.shape(ellipse_pts(x - 40*s, y + 30*s, 40*s, 20*s, 16), '#8a7ab0', line=False, alpha=0.6)

def counter(c, val, k=1.0, col=GOLD_, unit='LEGS', y=380):
    if k <= 0.01: return
    c.save(); c.translate(540, y); c.scale(k, k)
    w, h = 760, 240
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(0.08, 0.05, 0.14, 0.92); c.fill_preserve()
    c.set_line_width(10); c.set_source_rgb(*hexc(col)[:3]); c.stroke()
    c.restore()
    label(c, val, 470, y + 45, 150*k, col, 0, 1.0)
    label(c, unit, 830, y + 30, 64*k, '#ffffff', 0, 1.0)

def fmt(v): return '{:,}'.format(int(round(v)))

def soil(c, t, a=1.0):
    grad(c, '#5a3a22', '#1e120a')
    for j, (yy, col) in enumerate([(640, '#6b4528'), (900, '#4e321c'), (1180, '#3e2716'), (1420, '#2c1b0e')]):
        c.new_path(); c.move_to(0, yy)
        for x in range(0, 1100, 40): c.line_to(x, yy + 14*math.sin(x*0.013 + j*1.7))
        c.line_to(1080, 1920); c.line_to(0, 1920); c.close_path(); c.set_source_rgba(*hexc(col)[:3], a); c.fill()
    rng = np.random.default_rng(4)
    for _ in range(40):
        px, py, r = rng.uniform(0, 1080), rng.uniform(560, 1650), rng.uniform(5, 16)
        c.arc(px, py, r, 0, 2*math.pi); c.set_source_rgba(0.55, 0.45, 0.38, 0.5*a); c.fill()

def rollv(a, b, u): return a + (b - a)*ease(u)

# board geometry (the serpentine where the bodies grow)
BOARD = (130, 860, 790, 128, 6)          # x0, x1, y0, row height, rows
SPACING = 8.5                             # px of body per pair of legs
BW, LL = 34, 30

T_REV = [0.0]*7
def growth(t, i, n0, n1, d=1.3):
    return rollv(n0, n1, (t - T_REV[i])/d) if t > T_REV[i] else n0

# ------------------------------------------------------------------ shots
def sh_you(K, T, t, u):
    c = T.c
    grad(c, '#5aa0e6', '#2a4f9a')
    T.cx, T.cy, T.z = 540, 960, 1.0
    sp = t >= K.at(1, 0.45)
    if not sp:
        K.kiko(T, t, **pose('excited', 'point', x=540, y=1450, s=0.62, look=(0, 0.4)))
        for j, lx in enumerate((470, 610)):
            k = back((t - K.at(1, 0.08 + 0.12*j))/0.25, 1.7)
            if k > 0.01:
                c.arc(lx, 1350, 52*k, 0, 2*math.pi); c.set_source_rgb(*hexc(GOLD_)[:3]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
                label(c, str(j + 1), lx, 1375, 72*k, '#2b2735', 0, 1.0)
        v = 2
        label(c, 'YOU', 540, 610, 110, '#ffffff', -0.02, 1.0)
    else:
        n = clamp((t - K.at(1, 0.5))/0.9)*8
        spider(T, 540, 980, 0.95, n, t)
        K.kiko(T, t, **pose('worried', 'hands_head', x=880, y=1640, s=0.36, look=(-0.7, -0.3)))
        v = max(2, n)
        label(c, 'SPIDER', 540, 610, 110, '#ffffff', -0.02, 1.0)
    counter(c, fmt(v), 1.0)

def sh_board(K, T, t, u):
    """centipede (line 2) -> California millipede (line 3) -> name question + NONE UNTIL 2021 (lines 4-5)"""
    c = T.c
    path = serp(*BOARD)
    T.cx, T.cy, T.z = 540, 960, 1.0
    if t < K.L(3):
        grad(c, '#f0a040', '#8a3a1a')
        n = growth(t, 2, 8, 382)
        critter(c, path, n, SPACING, t, body='#ff6a3d', dark='#a3291a', leg='#5a1a10')
        name, col = 'LEGGIEST CENTIPEDE', GOLD_
        kp = pose('shock', 'hands_head', look=(-0.6, -0.5), o=0.6)
    else:
        grad(c, '#3fa87a', '#12452f')
        n = growth(t, 3, 382, 750)
        critter(c, path, n, SPACING, t, body='#f3e2c0', dark='#b09a70', leg='#6a5638')
        name, col = 'CALIFORNIA MILLIPEDE', GOLD_
        kp = pose('shock', 'arms_up', look=(-0.6, -0.5), o=0.6)
    if t >= K.L(4):
        kp = pose('confused', 'finger_up', look=(-0.5, -0.6))
    K.kiko(T, t, **dict(kp, x=965, y=1640, s=0.3))
    T.cx, T.cy, T.z = 540, 960, 1.0
    counter(c, fmt(n), 1.0, col)
    if t < K.L(4):
        label(c, name, 540, 640, 1150/len(name)*1.15, '#ffffff', -0.02, 1.0)
    # the name question: MILLI = 1,000?
    if t >= K.L(4):
        k = back((t - K.at(4, 0.4))/0.3, 1.6)
        label(c, 'MILLI-PEDE = 1,000 FEET?', 540, 680, 72, '#ffffff', 0.0, max(0.6, k))
        # goal bar under the counter: 750 of 1,000
        g = back((t - K.at(4, 0.6))/0.3, 1.5)
        if g > 0.01:
            c.save(); c.translate(540, 560); c.scale(g, g)
            c.rectangle(-380, -36, 760, 72); c.set_source_rgba(0.08, 0.05, 0.14, 0.95); c.fill_preserve(); c.set_source_rgb(*hexc(GOLD_)[:3]); c.set_line_width(6); c.stroke()
            c.rectangle(-374, -30, 748*0.75, 60); c.set_source_rgb(*hexc('#f3e2c0')[:3]); c.fill()
            c.restore()
            label(c, '750 / 1,000', 540, 582, 56*g, '#ffffff', 0, 1.0)
    if t >= K.L(5):
        k = back((t - K.at(5, 0.62))/0.25, 1.8)
        if k > 0.01:
            c.save(); c.translate(540, 1000); c.rotate(-0.12); c.scale(k, k)
            c.rectangle(-430, -110, 860, 220); c.set_source_rgba(1, 1, 1, 0.9); c.fill_preserve()
            c.set_source_rgb(*hexc(RED)[:3]); c.set_line_width(16); c.stroke(); c.restore()
            label(c, 'NONE...', 540, 980, 96*k, RED, -0.12, 1.0)
            label(c, 'UNTIL 2021!', 560, 1080, 96*k, RED, -0.12, 1.0)

def sh_champ(K, T, t, u):
    c = T.c
    soil(c, t)
    path = serp(*BOARD)
    T.cx, T.cy, T.z = 540, 960, 1.0
    n = growth(t, 6, 0, 1306, 1.9)
    critter(c, path, n, SPACING*0.92, t, body='#fbf6ee', dark='#cfc4b4', leg='#8a7a6a', eyes=False, glow=True)
    over = n >= 1000
    col = RED if over else GOLD_
    sh = jitter(t, 8) if 1000 <= n < 1306 else 0
    c.save(); c.translate(sh, 0); counter(c, fmt(n), 1.0 + (0.08*math.exp(-(t - T_REV[6] - 1.2)*6) if over else 0), col); c.restore()
    label(c, '60 M UNDERGROUND!', 540, 640, 76, '#ffffff', -0.02, back((t - K.at(6, 0.02))/0.25, 1.7))
    k = back((t - K.at(6, 0.85))/0.25, 1.8)
    if k > 0.01:
        label(c, 'NO EYES!', 760, 1580, 76*k, CYAN, 0.06, 1.0)
    K.kiko(T, t, **pose('shock', 'hands_head', x=965, y=1640, s=0.3, look=(0.6, -0.5), o=0.7, jit=jitter(t, 3)))

PUNCH_BG = ('#6a3ad8', '#1a0f40')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
PUNCH_PATH = (150, 740, 745, 118, 4)
def punch_hero(T, t, x, y, k):
    c = T.c
    path = serp(*PUNCH_PATH)
    critter(c, path, 1306, 4.6, 0.3, body='#fbf6ee', dark='#cfc4b4', leg='#8a7a6a', bw=30, ll=26, eyes=False, glow=True)

def shots(K):
    P = dict(sub='1,306 LEGS!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_REV[2] = K.at(2, 0.3); T_REV[3] = K.at(3, 0.35); T_REV[6] = K.at(6, 0.4)
    K.punch(0.0, 'MOST LEGS?!', **P)
    K.custom(1.3, sh_you, sfx='swoop')
    K.custom(K.L(2), sh_board, sfx='swoop')
    K.custom(K.L(6), sh_champ, sfx='swoop')
    # rolling-counter ticks while each body grows
    tick = S.tick(); EXTRA_SFX[:] = []
    for i, d, n in ((2, 1.3, 10), (3, 1.3, 10), (6, 1.9, 16)):
        EXTRA_SFX.extend([(T_REV[i] + d*j/n, tick, 0.22) for j in range(n)])
        EXTRA_SFX.append((T_REV[i] - 0.05, S.norm(S.drum_roll(d), 0.6), 0.10))
    K.sfx += [(T_REV[i] + d, 'chime4', 0.2) for i, d in ((2, 1.3), (3, 1.3), (6, 1.9))]
    K.sfx += [(K.at(1, 0.08), 'pop', 0.18), (K.at(1, 0.2), 'pop', 0.18)]
    K.sfx += [(K.at(1, 0.5) + 0.9*j/8, 'pop', 0.12) for j in range(8)]
    K.sfx += [(K.at(5, 0.62), 'pop2', 0.25), (K.at(6, 0.85), 'pop', 0.2)]
    t_end = K.L(7); K.punch(t_end, 'MOST LEGS?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1470, 'TEAM SPIDER!', '#7a5ab0', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 330, 1605, 'TEAM MILLIPEDE!', '#e0a050', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def sh_lineup(K, T, t, u):
    """line 0: the hidden ladder, 5 '?' rungs"""
    c = T.c
    grad(c, '#3a1f6a', '#a33b7a')
    names = ['YOU', 'SPIDER', 'CENTIPEDE', 'MILLIPEDE', '???']
    for i in range(5):
        y = 640 + i*150
        k = back((u + 0.15 - 0.1*i)/0.25, 1.6)
        if k <= 0.01: continue
        c.rectangle(90, y, 900, 112); c.set_source_rgba(0.1, 0.05, 0.2, 0.6); c.fill()
        c.rectangle(90, y, 900, 6); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
        label(c, names[i], 340, y + 80, 60*k, '#ffffff', 0, 1.0)
        label(c, '? LEGS', 790, y + 80, 60*k, GOLD_, 0, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.kiko(T, t, **pose('confused', 'shrug', x=880, y=1700, s=0.36, look=(-0.6, -0.6)))
    label(c, 'MOST LEGS?', 540, 380, 150, '#ffffff', -0.03, 1.0)

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#6a3ad8', '#1a0f40', spin=0.1)
    path = serp(90, 640, 760, 118, 6)
    critter(c, path, 1306, 6.9, 0.3, body='#fbf6ee', dark='#cfc4b4', leg='#8a7a6a', bw=30, ll=26, eyes=False, glow=True)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=840, y=2080, s=0.8))
    big_text(c, 'MOST', 540, 240, 210, max_w=1000)
    big_text(c, 'LEGS?!', 540, 450, 220, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 800, 700, 150, '1,306!', '#ff3d4f', 0.08)
