# SPINE: each rung is an older animal, so its birthday cake needs more and more candles (80 -> 194 -> 211 -> ~400 -> 507),
# so when the winner turns out to be a tiny jellyfish that turns back into a baby, the whole video REWINDS to the start.
"""EP72 - Which Animal Lives the LONGEST? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('LIVES FOREVER?!' / 'THIS TINY JELLY!' + glowing jellyfish with a birthday cake) and a seamless
loop (loop=True).
Topic family: ANIMALS / LIFESPAN + AGEING (first one). Today's earlier Shorts: geology (deepest hole, SHORT-A) and ice crystal
growth (icicle ripples, SHORT-C).
Experiment (one variable): REWIND LOOP - the jellyfish 'starts again' and the picture literally rewinds (VHS rewind lines + sound)
back into the punch frame, so the replay is part of the story.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 4, freshness 3 = 21/25.
Facts (checked 2026-12-18):
- Jonathan, a Seychelles giant tortoise on St Helena, reached an estimated 194th birthday in 2026 (believed hatched c. 1832);
  Guinness World Records: oldest living land animal, 'at least 194 years old in 2026' (GWR record 511806; Gray News / WCAX 14 Dec 2026).
- Bowhead whale: oldest one studied was about 211 years old at death, from eye-lens aspartic acid dating (Scripps / Bada);
  old harpoon points found in living bowheads (Alaska Science Forum, UAF Geophysical Institute; Guinness 'oldest mammal').
- Greenland shark: eye-lens radiocarbon, 28 sharks; the largest ~392 years old, 95% range 272-512; 'at least 272 years';
  females mature at about 150 years (Nielsen et al. 2016, Science; National Geographic; University of Oxford).
- Ming, an ocean quahog clam collected off Iceland in 2006, was 507 years old, counted from the yearly bands in its shell
  (Bangor University via National Geographic 2013; Guinness 'oldest animal ever').
- Turritopsis dohrnii, the 'immortal jellyfish', about 4.5 mm across; when damaged or starving it turns back into a polyp
  (its baby stage) and can start its life again (AMNH; Smithsonian Magazine 2024). It can still be eaten or get sick,
  so the video says 'turn back into a baby and start again', not 'never dies'.
- 'You: maybe 80 years' is a rounded long human life (global average about 73, many countries about 80)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal lives the longest?", cap="Which animal lives the LONGEST?!", gap=0.3),
    dict(who=N, text="You? Maybe eighty years. Jonathan the tortoise just turned one hundred ninety-four!",
         cap="YOU? Maybe 80 years. Jonathan the TORTOISE just turned 194!", gap=0.15),
    dict(who=N, text="A bowhead whale? About two hundred and eleven!", cap="A BOWHEAD WHALE? About 211!", gap=0.15),
    dict(who=N, text="The Greenland shark? Maybe four hundred! It's not even grown up until about one fifty.",
         cap="The GREENLAND SHARK? Maybe 400! It's not even grown up until about 150.", gap=0.15),
    dict(who=K_, text="That's a lot of candles!", cap="That's a LOT of CANDLES!", gap=0.15),
    dict(who=N, text="A clam named Ming lived five hundred and seven years! Scientists counted the rings on its shell.",
         cap="A CLAM named Ming lived 507 YEARS! Scientists counted the RINGS on its shell.", gap=0.2),
    dict(who=N, text="But the winner is tiny. This jellyfish can turn back into a baby, and start again!",
         cap="But the WINNER is TINY. This JELLYFISH can turn back into a BABY, and START AGAIN!", gap=0.15),
    dict(who=K_, text="Start again? Rewind!", cap="Start AGAIN?! REWIND!", gap=1.9),
]
META = dict(
    id='ep72_longest_life', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Animal Lives the LONGEST? \U0001F300 #Swirlverse",
    description=("Which animal lives the longest? \U0001F382 Let's count the birthday candles:\n"
                 "• You: maybe 80 years\n"
                 "• Jonathan the giant tortoise: about 194, the oldest living land animal (2026)\n"
                 "• Bowhead whale: about 211 years\n"
                 "• Greenland shark: maybe 400 years! It isn't grown up until about 150\n"
                 "• Ming the clam: 507 years, counted from the yearly rings on its shell\n"
                 "• The 'immortal jellyfish' (about 4.5 mm wide) can turn back into a baby polyp and start its life again. "
                 "It can still be eaten or get sick, so it isn't truly unbeatable, but no other animal can hit rewind like it!\n"
                 "Would YOU hit rewind? \U0001F447 Send this to the oldest person you know!\n\n"
                 "Sources: Guinness World Records, University of Alaska Fairbanks (Alaska Science Forum), "
                 "Nielsen et al. 2016 (Science) via National Geographic, Bangor University via National Geographic, "
                 "American Museum of Natural History, Smithsonian Magazine.\n\n"
                 "#shorts #science #animals #funfacts #jellyfish #swirlverse"),
    tags=['which animal lives the longest', 'longest living animal', 'oldest animal', 'immortal jellyfish', 'greenland shark',
          'jonathan the tortoise', 'bowhead whale', 'ming the clam', 'animal lifespan', 'animal facts', 'fun facts',
          'science shorts', 'swirlverse', 'animation'],
    topic="which animal lives the longest / lifespan ladder (you ~80; Jonathan tortoise ~194 in 2026 - Guinness, Gray News; bowhead whale ~211 - UAF Alaska Science Forum, Guinness; Greenland shark ~392 (272-512), mature ~150 - Nielsen 2016 Science, NatGeo; Ming clam 507 shell bands - Bangor via NatGeo, Guinness; Turritopsis dohrnii reverts to polyp - AMNH, Smithsonian)",
    category='animals / lifespan',
    hook="K.punch 'LIVES FOREVER?!' / 'THIS TINY JELLY!' + glowing jellyfish over a birthday cake at frame 0 -> you 80 candles -> tortoise 194 -> whale 211 -> shark ~400 'grown up at 150' -> Kiko blows a giant cake -> clam rings count to 507 -> jelly shrinks into a baby polyp -> VHS REWIND back into the punch frame with REWIND! / NO WAY! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, PINK = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7ab8'

# ------------------------------------------------------------------ the gauge: a birthday cake
def cake(T, x, y, n, t, w=None, label_n=True, lit=1.0):
    """cake whose top holds n candles; (x, y) = bottom centre. Width grows with n."""
    w = w or min(900, 300 + 1.15*n); h = 150
    T.shape(rect(x - w/2 - 30, y - 24, w + 60, 34), '#ffffff', shadow='#d9d4e8', shade_dir=(0, 1), shade_w=0.4, lw=8)      # plate
    T.shape(rect(x - w/2, y - h - 20, w, h), '#ff9ec7', shadow='#e3709f', shade_dir=(0, 1), shade_w=0.3, lw=9)
    drip = [(x - w/2, y - h - 20)] + [(x - w/2 + w*i/16, y - h + (30 if i % 2 else 8)) for i in range(17)] + [(x + w/2, y - h - 20)]
    T.shape([(x - w/2, y - h - 46), (x + w/2, y - h - 46)] + drip[::-1], '#fff4fa', lw=8)
    for i in range(int(w/70)):
        T.dot(x - w/2 + 40 + i*70, y - 70, 9, ('#ffd43b', '#7fd8ff', '#6ee08f')[i % 3])
    c = T.c; top = y - h - 40
    if n <= 0: return
    cols = max(1, int((w - 30)/13)); rows = int(math.ceil(n/cols))
    for r in range(rows):
        m = min(cols, n - r*cols); dy = r*13
        for j in range(m):
            cx = x - (m - 1)*6.5 + j*13 + (6 if r % 2 else 0); cy = top - dy
            X0, Y0 = T.xf((cx - 3.5, cy - 38)); X1, Y1 = T.xf((cx + 3.5, cy))
            c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.set_source_rgba(*hexc(('#7fd8ff', '#ffd43b', '#6ee08f', '#ffffff')[(r + j) % 4])); c.fill_preserve()
            c.set_source_rgb(0.1, 0.08, 0.13); c.set_line_width(2*T.z); c.stroke()
            if lit > 0.05:
                fl = 1 + 0.25*math.sin(t*17 + j*1.7 + r)
                fx, fy = T.xf((cx, cy - 46)); c.save(); c.translate(fx, fy); c.scale(1, 1.6*fl)
                c.arc(0, 0, 5*T.z*lit, 0, 2*math.pi); c.restore(); c.set_source_rgba(1, 0.62, 0.15, 0.95*lit); c.fill()
    if label_n:
        label(c, f'{n}', *T.xf((x, y - 95)), 84*T.z, '#ffffff', -0.02)

def count(t, t0, n, d=0.9):
    """number that counts up from 0 to n starting at t0"""
    return int(n*ease((t - t0)/d)) if t >= t0 else 0

# ------------------------------------------------------------------ animals
def tortoise(T, x, y, s, t, hat=True):
    nod = 6*math.sin(t*2.5)
    for lx in (-150, -60, 60, 140):
        T.shape(rect(x + lx*s, y - 90*s, 70*s, 90*s), '#9fae6a', shadow='#7d8c4c', lw=8)
    T.shape(rect(x - 230*s, y - 120*s, 460*s, 50*s), '#c08a4a', shadow='#9a6a34', shade_dir=(0, 1), lw=9)
    shell = ellipse_pts(x, y - 110*s, 225*s, 215*s, 44, math.pi, 2*math.pi)
    T.shape(shell, '#a0703c', shadow='#7a5028', shade_dir=(1, 0.3), shade_w=0.25, lw=10)
    for (hx, hy, r) in ((0, -230, 62), (-120, -175, 48), (120, -175, 48), (-60, -300, 40), (60, -300, 40)):
        T.shape([(x + (hx + r*math.cos(a))*s, y + (hy + r*math.sin(a))*s) for a in np.linspace(0, 2*math.pi, 7)[:-1] + math.pi/6], '#c99358', lw=6)
    nk = [(x - 200*s, y - 150*s), (x - 300*s, y - 220*s + nod), (x - 340*s, y - 260*s + nod)]
    T.stroke(nk, lw=86*s + 16); T.stroke(nk, lw=86*s, col='#9fae6a')
    hx, hy = x - 360*s, y - 290*s + nod
    T.shape(ellipse_pts(hx, hy, 82*s, 64*s, 28), '#9fae6a', shadow='#7d8c4c', lw=9)
    for k in range(3): T.stroke([(hx + (10 + k*18)*s, hy + 40*s), (hx + (22 + k*18)*s, hy + 56*s)], lw=4)
    T.shape(ellipse_pts(hx - 22*s, hy - 18*s, 19*s, 21*s, 16), '#ffffff', lw=6); T.dot(hx - 28*s, hy - 16*s, 9*s, '#1b1422')
    T.stroke([(hx - 70*s, hy + 18*s), (hx - 40*s, hy + 30*s), (hx - 12*s, hy + 22*s)], lw=6)
    if hat:
        T.shape([(hx - 50*s, hy - 50*s), (hx + 40*s, hy - 66*s), (hx - 20*s, hy - 200*s)], '#ff4fa3', shadow='#d02f7f', lw=8)
        T.dot(hx - 20*s, hy - 205*s, 18*s, GOLD_)

def whale(T, x, y, s, t):
    """bowhead whale facing left; (x, y) = body centre"""
    b = 10*math.sin(t*1.6)
    tail = [(x + 330*s, y - 20*s + b), (x + 520*s, y - 30*s - b)]
    T.stroke(tail, lw=110*s + 16); T.stroke(tail, lw=110*s, col='#2b3a55')
    T.shape([(x + 500*s, y - 30*s - b), (x + 640*s, y - 170*s - b), (x + 610*s, y - 40*s - b), (x + 660*s, y + 90*s - b)], '#2b3a55', lw=9)
    body = ellipse_pts(x, y, 380*s, 190*s, 50)
    T.shape(body, '#2b3a55', shadow='#1e2940', shade_dir=(0, 1), shade_w=0.3, lw=10)
    T.shape([(x - 400*s, y - 40*s), (x - 300*s, y - 230*s), (x - 120*s, y - 200*s), (x - 60*s, y + 20*s), (x - 260*s, y + 160*s), (x - 380*s, y + 120*s)],
            '#2b3a55', lw=9)                                                                       # huge bow-shaped head
    T.shape([(x - 380*s, y + 40*s), (x - 260*s, y + 160*s), (x - 120*s, y + 150*s), (x - 200*s, y + 60*s)], '#f2f2f2', lw=8)  # white chin
    T.stroke([(x - 395*s, y - 20*s), (x - 300*s, y + 40*s), (x - 140*s, y + 30*s)], lw=8)            # arched mouth line
    T.shape(ellipse_pts(x - 150*s, y - 40*s, 20*s, 22*s, 14), '#ffffff', lw=6); T.dot(x - 156*s, y - 38*s, 10*s, '#1b1422')
    T.shape([(x + 20*s, y + 120*s), (x + 150*s, y + 250*s + b), (x + 120*s, y + 120*s)], '#1e2940', lw=8)

def shark(T, x, y, s, t):
    """Greenland shark facing left, slow"""
    b = 8*math.sin(t*1.2)
    body = [(x - 420*s, y + 10*s)] + [(x - 420*s + 840*u*s, y - (120*math.sin(math.pi*min(1, u*1.25)**0.8))*s) for u in np.linspace(0.05, 1, 14)] + \
           [(x + 480*s, y - 120*s + b), (x + 470*s, y + 80*s + b)] + [(x + 420*s - 840*u*s, y + (90*math.sin(math.pi*min(1, (1 - u)*1.25)**0.8))*s) for u in np.linspace(0, 0.95, 14)]
    T.shape(body, '#6b7480', shadow='#4f5762', shade_dir=(0, 1), shade_w=0.3, lw=10)
    T.shape([(x - 60*s, y - 100*s), (x + 10*s, y - 200*s), (x + 60*s, y - 90*s)], '#5b6470', lw=8)
    T.shape([(x - 150*s, y + 60*s), (x - 60*s, y + 190*s + b), (x - 40*s, y + 60*s)], '#5b6470', lw=8)
    for k in range(4): T.stroke([(x - 250*s + k*22*s, y - 40*s), (x - 256*s + k*22*s, y + 30*s)], lw=5, col='#3d444d')
    T.shape(ellipse_pts(x - 330*s, y - 30*s, 16*s, 16*s, 12), '#cfe8ff', lw=5); T.dot(x - 332*s, y - 30*s, 7*s, '#1b1422')
    T.stroke([(x - 415*s, y + 20*s), (x - 340*s, y + 36*s)], lw=6)

def clam(T, x, y, s, t, rings=30, open_=0.15):
    """ocean quahog: shell with yearly growth bands (rings = how many drawn)"""
    pts = [(x + 260*s*math.cos(a), y - 210*s*abs(math.sin(a))**0.9 + 40*s) for a in np.linspace(0, math.pi, 40)]
    T.shape(pts + [(x - 240*s, y + 60*s), (x + 240*s, y + 60*s)][::-1], '#6b4a36', shadow='#4f3424', shade_dir=(1, 0.5), shade_w=0.25, lw=10)
    for i in range(1, rings + 1):
        q = i/(rings + 1)
        arc = [(x + 255*s*q*math.cos(a), y + 40*s - 205*s*q*abs(math.sin(a))**0.9) for a in np.linspace(0.05, math.pi - 0.05, 22)]
        T.stroke(arc, lw=3 if rings > 20 else 5, col='#9a7258' if i % 2 else '#4a3020')
    T.shape(ellipse_pts(x, y + 62*s + 26*s*open_, 250*s, 30*s + 30*s*open_, 30), '#4f3424', lw=8)
    T.shape(ellipse_pts(x - 70*s, y + 64*s + 20*s*open_, 18*s, 14*s*(0.4 + open_), 12), '#ffffff', lw=5)
    T.shape(ellipse_pts(x + 70*s, y + 64*s + 20*s*open_, 18*s, 14*s*(0.4 + open_), 12), '#ffffff', lw=5)

def jelly(T, x, y, s, t, g=1.0, glow=True):
    """immortal jellyfish: g=1 adult bell -> 0 a round blob"""
    if glow: T.glow(x, y, 300*s, '#ffb3e6', rings=((1.6, 0.10), (1.25, 0.16)))
    pul = 1 + 0.06*math.sin(t*4)
    for i in range(10):
        q = (i + 0.5)/10; ox = x + (q - 0.5)*300*s*pul*g
        tl = [(ox + 22*s*math.sin(t*3 + i + k*0.8)*g, y + 50*s + k*45*s*g) for k in range(8)]
        if g > 0.1: T.stroke(tl, lw=7, col='#ffd0ec', alpha=g)
    for k in range(4):
        ox = x + (k - 1.5)*70*s*g; arm = [(ox + 16*s*math.sin(t*2 + k + j)*g, y + 50*s + j*36*s*g) for j in range(5)]
        if g > 0.1: T.stroke(arm, lw=20*s, col='#ff8fc8')
    rx, ry = 180*s*pul*(0.55 + 0.45*g), 150*s*(0.6 + 0.4*g)
    bell = ellipse_pts(x, y + 50*s, rx, ry*(1 + 0.4*(1 - g)), 44, math.pi, 2*math.pi) + ellipse_pts(x, y + 50*s, rx, 30*s + 120*s*(1 - g), 20, 0, math.pi)[::-1][::-1]
    T.shape(bell, '#ffe1f3', shadow='#ffb3dd', shade_dir=(0.6, 0.6), shade_w=0.25, lw=9, alpha=0.95)
    T.shape(ellipse_pts(x, y - 10*s, 70*s*(0.5 + 0.5*g), 60*s, 24), '#ff4d6d', shadow='#d02f4f', lw=7)     # its famous red stomach
    T.shape(ellipse_pts(x - 50*s, y - 40*s, 18*s, 21*s, 14), '#ffffff', lw=5); T.dot(x - 50*s, y - 36*s, 9*s, '#1b1422')
    T.shape(ellipse_pts(x + 50*s, y - 40*s, 18*s, 21*s, 14), '#ffffff', lw=5); T.dot(x + 50*s, y - 36*s, 9*s, '#1b1422')
    T.stroke([(x - 24*s, y + 6*s), (x, y + 20*s), (x + 24*s, y + 6*s)], lw=6)

def polyp(T, x, y, s, t, k=1.0):
    """baby stage: a little stalk colony on a rock"""
    T.shape(ellipse_pts(x, y + 30*s, 260*s, 70*s, 30, math.pi, 2*math.pi), '#7a6a8f', shadow='#5c4d70', lw=9)
    for i, (dx, h) in enumerate(((-120, 170), (0, 250), (110, 190))):
        hh = h*k; top = (x + dx*s + 10*math.sin(t*2 + i), y - hh*s)
        T.stroke([(x + dx*s, y - 10*s), top], lw=18*s + 12); T.stroke([(x + dx*s, y - 10*s), top], lw=18*s, col='#ffd0ec')
        T.shape(ellipse_pts(top[0], top[1], 34*s*k + 1, 26*s*k + 1, 16), '#ff8fc8', lw=6)
        for a in np.linspace(-2.6, -0.5, 5):
            T.stroke([top, (top[0] + 60*s*k*math.cos(a + 0.1*math.sin(t*3)), top[1] + 60*s*k*math.sin(a))], lw=5, col='#ffd0ec')

# ------------------------------------------------------------------ backgrounds
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def party(T, t, col='#ffe9c9'):
    T.flat(rect(-600, -600, 2300, 3000), col)
    for i in range(-5, 20): T.flat(rect(i*110, -600, 46, 3000), '#ffdcae')
    pts = [(x, 560 + 50*math.sin(x/170)) for x in range(-60, 1160, 40)]
    T.stroke(pts, lw=6)
    for i, x in enumerate(range(0, 1100, 120)):
        y0 = 560 + 50*math.sin(x/170); T.shape([(x, y0), (x + 90, y0 + 4), (x + 45, y0 + 90)], ('#ff4fa3', '#ffd43b', '#4fb4ff', '#6ee08f')[i % 4], lw=6)
    T.shape(rect(-600, 1540, 2300, 900), '#c98a5a', lw=8)

def island(c, T, t):
    grad(c, '#7fd0ff', '#e6f7ff', 1300)
    T.shape([(-300, 1100), (200, 900), (520, 980), (800, 860), (1400, 1100), (1400, 2300), (-300, 2300)], '#6ccf7a', shadow='#4fae5e', shade_dir=(0, 1), shade_w=0.08, lw=9)
    T.shape(rect(-300, 1520, 1800, 900), '#8fd06a', lw=8)

def sea(c, T, t, deep=0.0):
    grad(c, mixc('#3fa0e0', '#0d2350', deep), mixc('#0d4f8a', '#040b24', deep))
    rng = np.random.default_rng(3)
    for i in range(22):
        x0, v, r = rng.uniform(0, 1080), rng.uniform(60, 160), rng.uniform(6, 16)
        y = 1920 - ((t*v + rng.uniform(0, 1920)) % 1960)
        c.arc(x0 + 12*math.sin(t + i), y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def snow_float(c, t):
    rng = np.random.default_rng(9)
    for i in range(40):
        x0, v = rng.uniform(0, 1080), rng.uniform(20, 60)
        c.arc(x0, (rng.uniform(0, 1920) + v*t) % 1920, 3, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def age_tag(c, t, t0, txt, sub='', col=GOLD_):
    if t >= t0:
        label(c, txt, 540, 270, 170 if len(txt) < 11 else 1700/len(txt), col, -0.03, back((t - t0)/0.25, 1.8))
        if sub: label(c, sub, 540, 440, 76 if len(sub) < 18 else 1300/len(sub), '#ffffff', 0.02, back((t - t0 - 0.15)/0.25, 1.7))

# ------------------------------------------------------------------ shots
T_80, T_194, T_211, T_400, T_150, T_507, T_TINY, T_BABY, T_RW = ([0.0] for _ in range(9))

def sh_you(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    party(T, t)
    K.kiko(T, t, **pose('happy', 'present', x=250, y=1600, s=0.9, look=(0.6, 0.3), hat=True))
    cake(T, 690, 1580, count(t, T_80[0], 80), t, w=560)
    age_tag(T.c, t, T_80[0], 'YOU: ~80', 'A LONG HUMAN LIFE')

def sh_tort(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    island(T.c, T, t)
    tortoise(T, 640, 1120, 1.0, t)
    cake(T, 560, 1580, count(t, T_194[0], 194, 1.0), t)
    age_tag(T.c, t, T_194[0], '194 YEARS!', 'OLDEST ON LAND')
    if t < T_194[0]: label(T.c, 'JONATHAN', 540, 300, 140, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def sh_whale(K, T, t, u):
    T.cx, T.cy, T.z = 540 + 20*u, 960, 1.0
    sea(T.c, T, t, 0.2)
    T.shape([(-200, 560), (1300, 560), (1300, 700), (-200, 700)], '#f4faff', shadow='#cfe2f5', shade_dir=(0, 1), shade_w=0.3, lw=9)   # sea ice above
    whale(T, 520, 1000, 0.95, t)
    cake(T, 540, 1580, count(t, T_211[0], 211, 0.8), t)
    age_tag(T.c, t, T_211[0], '211 YEARS!', 'BOWHEAD WHALE')

def sh_shark(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    sea(T.c, T, t, 0.75); snow_float(T.c, t)
    shark(T, 560 - 30*u, 1010, 1.0, t)
    cake(T, 540, 1580, count(t, T_400[0], 400, 1.0), t)
    age_tag(T.c, t, T_400[0], '~400 YEARS!', 'GREENLAND SHARK')
    if t >= T_150[0]:
        k = back((t - T_150[0])/0.25, 1.8); x, y = 820, 720
        T.c.save(); T.c.translate(x, y); T.c.rotate(0.12); T.c.scale(k, k)
        T.shape([(x - 190, y - 70), (x + 190, y - 70), (x + 190, y + 70), (x - 190, y + 70)], RED, lw=8)
        T.c.restore()
        label(T.c, 'ADULT AT 150!', x, y, 54, '#ffffff', 0.12, k)

def sh_blow(K, T, t, u):
    T.cx, T.cy, T.z = 540, 1050, 1.15
    party(T, t, '#ffe1f0')
    puff = clamp((u - 0.5)/0.6)
    K.kiko(T, t, **pose('shock', 'arms_up', x=540, y=1520, s=0.85, look=(0, 0.6), jit=jitter(t, 6)))
    cake(T, 540, 1600, 400, t, w=900, label_n=False, lit=1 - 0.5*puff)
    for i in range(4):
        q = (u*1.4 + i/4) % 1; label(T.c, '~', *T.xf((540 + (i - 1.5)*120, 1250 + 200*q)), 90, '#ffffff', 0, (1 - q)*puff)
    label(T.c, 'TOO MANY!', 540, 300, 150, RED, -0.04, back((u - 0.15)/0.25, 1.8))

def sh_clam(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    sea(T.c, T, t, 0.45)
    T.shape([(-200, 1330), (1300, 1310), (1300, 2300), (-200, 2300)], '#d8c28a', shadow='#b9a26c', shade_dir=(0, -1), shade_w=0.05, lw=9)
    t0c = K.S(5) + 0.4; n = count(t, t0c, 507, max(0.6, T_507[0] - t0c))
    clam(T, 540, 1020, 1.25, t, rings=max(6, min(48, n//10 + 6)))
    # magnifier
    mx, my = 760, 860
    T.stroke([(mx + 90, my + 90), (mx + 190, my + 200)], lw=36); T.stroke([(mx + 90, my + 90), (mx + 190, my + 200)], lw=22, col='#a0703c')
    T.shape(ellipse_pts(mx, my, 120, 120, 36), '#dff4ff', lw=10, alpha=0.45)
    cake(T, 540, 1580, n, t, w=900, label_n=True)
    if t < T_507[0]: label(T.c, f'RING {n}', 540, 280, 130, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    age_tag(T.c, t, T_507[0], '507 YEARS!', 'MING THE CLAM')

def sh_jelly(K, T, t, u):
    tb = T_BABY[0]; g = 1 - ease((t - tb)/1.0) if t >= tb else 1.0
    T.cx, T.cy, T.z = 540, 960, 1.0
    sea(T.c, T, t, 0.15)
    if t < T_TINY[0]:
        jelly(T, 540, 900, 1.2, t)
        label(T.c, 'THE WINNER?', 540, 300, 140, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    elif t < tb:
        # true size: smaller than a fingernail
        v = t - T_TINY[0]; z = 1.0 - 0.75*ease(v/0.6)
        jelly(T, 540, 900, 1.2*z, t)
        if v > 0.4:
            T.shape(rect(240, 1180, 600, 70), '#ffe066', lw=8)
            for i in range(13): T.stroke([(260 + i*45, 1180), (260 + i*45, 1210 + (15 if i % 2 == 0 else 0))], lw=4)
            label(T.c, 'ONLY 4.5 MM!', 540, 1330, 86, GOLD_, 0.02, back((v - 0.4)/0.25, 1.7))
        label(T.c, 'TINY!', 540, 300, 170, PINK, -0.04, back(v/0.25, 1.8))
    else:
        jelly(T, 540, 830 + 280*(1 - g), 0.4 + 0.3*g, t, g=g)
        polyp(T, 540, 1300, 1.2, t, k=ease((t - tb - 0.6)/0.8))
        age_tag(T.c, t, tb + 0.3, 'BABY AGAIN!', 'AND IT STARTS OVER', PINK)

PUNCH_BG = ('#ff7ab8', '#2a0f4a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.7, -0.3), blink=False)
def punch_hero(T, t, x, y, k):
    cake(T, 330, 1440, 507, 0.0, w=560, label_n=False)
    jelly(T, 330, 800, 1.2, 0.0)
    label(T.c, '\u221e', *T.xf((330, 1350)), 150, GOLD_, -0.05)

def sh_rewind(K, T, t, u, f_punch, t_end):
    """the picture rewinds: earlier rungs flash by backwards with VHS lines, then lands on the punch frame"""
    c = T.c; d = t_end - T_RW[0]; q = clamp(u/d)
    seq = [sh_clam, sh_shark, sh_whale, sh_tort, sh_you]
    i = min(len(seq) - 1, int(q*len(seq)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    seq[i](K, T, T_507[0] + 0.8 if i == 0 else 99, 1 - (q*len(seq) % 1))
    rng = np.random.default_rng(int(t*24))
    for k in range(7):
        y = rng.uniform(0, 1920); c.rectangle(0, y, 1080, rng.uniform(4, 16)); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    c.rectangle(0, 0, 1080, 1920); c.set_source_rgba(0.2, 0.1, 0.35, 0.25); c.fill()
    c.rectangle(0, 860, 1080, 220); c.set_source_rgba(0.08, 0.04, 0.16, 0.85); c.fill()
    for k in range(2):
        x0 = 150 + k*90; c.move_to(x0, 970); c.line_to(x0 + 90, 910); c.line_to(x0 + 90, 1030); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    label(c, 'REWIND', 640, 970, 150, '#ffffff', 0, 1.0 + 0.04*math.sin(t*20))

def shots(K):
    P = dict(sub='THIS TINY JELLY!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_80[0] = K.at(1, 0.14); T_194[0] = K.at(1, 0.88)
    T_211[0] = K.at(2, 0.62); T_400[0] = K.at(3, 0.38); T_150[0] = K.at(3, 0.86)
    T_507[0] = K.at(5, 0.40); T_TINY[0] = K.at(6, 0.14); T_BABY[0] = K.at(6, 0.55); T_RW[0] = K.at(7, 0.45)
    K.punch(0.0, 'LIVES FOREVER?!', **P)
    K.custom(K.L(1), sh_you, sfx='swoop')
    K.custom(K.at(1, 0.40), sh_tort, sfx='swoop')
    K.custom(K.L(2), sh_whale, sfx='swoop')
    K.custom(K.L(3), sh_shark, sfx='swoop')
    K.custom(K.L(4), sh_blow, sfx='boing')
    K.custom(K.L(5), sh_clam, sfx='swoop')
    K.custom(K.L(6), sh_jelly, sfx='swoop')
    K.sfx += [(T_80[0], 'chime', 0.22), (T_194[0], 'chime4', 0.24), (T_211[0], 'chime4', 0.24), (T_400[0], 'chime4', 0.24),
              (T_150[0], 'pop2', 0.3), (K.at(4, 0.5), 'fwump', 0.3), (T_507[0], 'chime4', 0.26), (T_TINY[0], 'whistle_down', 0.25),
              (T_BABY[0], 'bubble', 0.3), (K.at(7, 0.05), 'boing', 0.2)]
    K.sfx += [(T_507[0] - 0.6 + 0.1*j, 'tick', 0.18) for j in range(6)]
    # rewind -> punch frame (loop)
    t_end = T_RW[0] + 0.9
    K.custom(T_RW[0], lambda K_, T, t, u: sh_rewind(K_, T, t, u, None, t_end), sfx=None)
    K.punch(t_end, 'LIVES FOREVER?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 290, 1600, 'REWIND!', '#1f8a5a', back((u - 0.15)/0.3, 1.6)*out)
        poll_chip(T.c, 290, 1750, 'NO WAY!', '#d4253a', back((u - 0.6)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t2 + 0.15, 'pop', 0.22), (t2 + 0.6, 'pop', 0.22)]
    EXTRA_SFX[:] = [(T_RW[0], S.rewind(0.9), 0.35), (T_507[0], S.impact(1.4), 0.2)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1000, '#ff7ab8', '#2a0f4a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    cake(T, 330, 1500, 507, 0.0, w=560, label_n=False)
    jelly(T, 330, 880, 1.3, 0.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1950, s=0.95))
    big_text(c, 'LIVES', 540, 245, 190, max_w=1000)
    big_text(c, 'FOREVER?!', 540, 450, 210, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 770, 1100, 260, 'BABY AGAIN?!', '#ff3d4f', 0.1)
