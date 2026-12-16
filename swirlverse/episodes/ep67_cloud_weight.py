# SPINE: a fluffy cloud goes on a giant balance, so elephants keep piling on the other side (1 -> 10 -> 100) until it
# finally levels, so Kiko fears it will fall, so we zoom in and see it is only tiny droplets riding on heavier air.
"""EP67 - How HEAVY Is a Cloud? (Short, FORMATS.md §4d LADDER, guess-first)
Format: LADDER on one shared yardstick (elephants on a balance). Mandatory K.punch frame 0 ('100 ELEPHANTS' /
'OVER YOUR HEAD?!' + elephants standing on a cloud above Kiko) and a seamless loop (loop=True).
Topic family: WEIGHT / clouds. Today's earlier Shorts were size scale (smallest snowman) and space gravity (jump race).
Not a variant of 'See your breath' (12-14: why vapour becomes visible) or 'Your weight on planets' (12-03).
Experiment (one variable): GUESS FIRST. A three-card quiz (1 / 10 / 100 elephants) is on screen by ~3 s, the balance answers
it card by card, and the last line asks 'did you guess right?'.
Gate score: curiosity 5, relatable 5, visual 5, fact certainty 5, freshness 3 (the elephant number is a known fact; the
guess-first balance and the 'air is heavier' flip are our take) = 23/25.
Facts (checked 2026-12-16, 2+ sources each):
- An ordinary fluffy cumulus ~1 km (0.6 mi) wide, 0.5 g water per m3 -> ~500,000 kg = ~1.1 million lb: USGS Water Science
  School, Library of Congress, Live Science / Mental Floss (Peggy LeMone, NCAR).
- = about 100 elephants: LeMone via Live Science and Mental Floss; NPR 2010; Discover 2010.
- 0.5 g in a 1 m box = 0.5 mL = ~10 drops (standard 20 drops per mL; our division), split into tiny droplets
  (Live Science: ~1 million make one raindrop). 0.5 g / a ~10-micron-radius droplet = ~100 million -> told as 'millions'.
- Droplets fall so slowly that rising air holds them up: Scientific American (updrafts cm/s to m/s), Mental Floss.
- Air in 1 km3 at cloud height ~1 billion kg (Scientific American) / 500,000 kg of droplets = ~2,000x (our division).
Left out: storm-cloud and hurricane elephant counts (published estimates disagree widely)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How heavy is a cloud?", cap="How HEAVY is a cloud?!", gap=0.5),
    dict(who=N, text="Take a guess! One elephant? Ten? Or a hundred?", cap="Take a guess! ONE elephant? TEN? Or a HUNDRED?", gap=0.12),
    dict(who=N, text="Let's weigh one! One elephant? Nope. Ten? Still nope!", cap="Let's weigh one! 1 elephant? NOPE. 10? Still NOPE!", gap=0.15),
    dict(who=N, text="A hundred elephants! Over a million pounds of water!", cap="A HUNDRED elephants! Over a MILLION pounds of water!", gap=0.15),
    dict(who=K_, text="Then why doesn't it fall on us?", cap="Then why doesn't it FALL on us?!", gap=0.12),
    dict(who=N, text="It's spread super thin. A box this big holds about ten drops.",
         cap="It's spread super THIN. A box this big holds about 10 DROPS.", gap=0.15),
    dict(who=N, text="Split into millions of droplets so tiny, rising air holds them up!",
         cap="Split into MILLIONS of droplets so tiny, rising air HOLDS them up!", gap=0.12),
    dict(who=N, text="And the weird part? The air in the same space is two thousand times heavier!",
         cap="And the WEIRD part? The AIR in the same space is 2,000 times HEAVIER!", gap=0.15),
    dict(who=K_, text="Did you guess right? Comment below!", cap="Did YOU guess right? Comment below!", gap=1.0),
]
META = dict(
    id='ep67_cloud_weight', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How HEAVY Is a Cloud? \U0001F300 #Swirlverse",
    description=("How heavy is a cloud? Take a guess: 1 elephant, 10, or 100? ☁️\U0001F418\n"
                 "An ordinary fluffy white cloud about 1 km (0.6 miles) wide holds around 500,000 kg (1.1 million pounds) of "
                 "water. That's about 100 elephants over your head!\n"
                 "So why doesn't it fall? The water is spread super thin: a box 1 metre (3.3 ft) on each side holds only about "
                 "half a gram, around 10 drops, split into millions of tiny droplets. They sink so slowly that rising air holds them up.\n"
                 "And the weird part: the AIR in the same space is roughly 2,000 times heavier than the cloud's water!\n"
                 "Did you guess right? Comment below \U0001F447 Send this to someone who loves cloud watching!\n\n"
                 "Sources: USGS Water Science School, Library of Congress, Live Science, Mental Floss (Dr. Peggy LeMone, NCAR), "
                 "NPR, Scientific American. The 10-drop and 2,000x figures are our own sums from their numbers.\n\n"
                 "#shorts #science #clouds #weather #elephant #swirlverse"),
    tags=['how heavy is a cloud', 'how much does a cloud weigh', 'cloud weight', 'why do clouds float', 'why dont clouds fall',
          'clouds', 'weather science', 'elephants', '100 elephants', 'weight comparison', 'science facts', 'science shorts',
          'fun facts', 'swirlverse', 'animation'],
    topic="how heavy is a cloud / cloud weight in elephants (fluffy ~1 km cumulus ~500,000 kg, 1.1 million lb, 0.5 g per m3 - USGS, Library of Congress, Live Science, Mental Floss; ~100 elephants - LeMone/NCAR, NPR, Discover; droplets held by rising air - Scientific American; air in the same km3 ~1 billion kg = ~2,000x - Scientific American, our division)",
    category='weight / clouds (atmosphere)',
    hook="K.punch '100 ELEPHANTS' / 'OVER YOUR HEAD?!' + elephants on a cloud above shocked Kiko at frame 0 -> Kiko points at a giant cloud -> quiz cards 1 / 10 / 100 -> balance: 1 NOPE, 10 NOPE, 100 levels it, 1.1 MILLION LB -> Kiko under an umbrella -> 1 m box with 10 drops -> magnifier: droplets riding rising air -> balance: AIR slams down, 2,000x -> punch frame rebuilt with GOT IT! / NO WAY! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE = '#ffd43b', '#ff3d4f', '#7fd8ff'
G, Gs, EAR = '#a9a8c4', '#83809f', '#c9b6d2'

# ------------------------------------------------------------------ elephant sprite (cached: 100 of them per frame)
def elephant(T, x, y, s):
    """side view facing left, feet at y"""
    lw = max(2.5, 8*min(1, s*1.5)); y = y - 235*s
    T.stroke([(x + 215*s, y - 20*s), (x + 262*s, y + 80*s)], lw=max(3, 14*s), col='#1b1422')
    for lx in (-70, 130): T.shape(rect(x + (lx - 34)*s, y + 60*s, 68*s, 172*s), Gs, lw=lw)
    for lx in (-130, 70):
        T.shape(rect(x + (lx - 36)*s, y + 60*s, 72*s, 175*s), G, lw=lw)
        for j in (-18, 6): T.dot(x + (lx + j)*s, y + 224*s, 9*s, '#f4eee2')
    T.shape(ellipse_pts(x, y, 225*s, 150*s, 36), G, shadow=Gs, shade_dir=(0, 1), shade_w=0.25, lw=lw)
    hx, hy = x - 215*s, y - 70*s
    tr = [(hx - 60*s, hy + 20*s), (hx - 108*s, hy + 110*s), (hx - 100*s, hy + 200*s), (hx - 145*s, hy + 225*s), (hx - 170*s, hy + 190*s)]
    T.stroke(tr, lw=56*s + lw, col='#1b1422'); T.stroke(tr, lw=56*s - lw*0.6, col=G)
    T.shape(ellipse_pts(hx, hy, 122*s, 112*s, 30), G, lw=lw)
    T.stroke([(hx - 50*s, hy + 72*s), (hx - 85*s, hy + 108*s)], lw=max(3, 24*s), col='#fff8e8')
    T.shape(ellipse_pts(hx + 92*s, hy + 6*s, 92*s, 132*s, 26), EAR, shadow=Gs, shade_dir=(-1, 0.2), shade_w=0.2, lw=lw)
    T.shape(ellipse_pts(hx - 44*s, hy - 28*s, 25*s, 29*s, 14), '#ffffff', lw=max(2, 6*s)); T.dot(hx - 50*s, hy - 24*s, 13*s, '#1b1422')

_SPR = {}
def stamp(T, x, y, s, flip=False, rot=0.0):
    key = (round(s, 3), T.frame)
    if key not in _SPR:
        w, h = int(760*s) + 40, int(520*s) + 40
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); t2 = Toon(cairo.Context(sf), T.frame/12 + 0.01)
        elephant(t2, 20 + 420*s, 20 + 490*s, s); _SPR[key] = sf
    X, Y = T.xf((x, y)); c = T.c
    c.save(); c.translate(X, Y); c.rotate(rot); c.scale(-T.z if flip else T.z, T.z)
    c.set_source_surface(_SPR[key], -(20 + 390*s), -(20 + 490*s)); c.paint(); c.restore()

# ------------------------------------------------------------------ cloud
PUFF = [(-0.78, 0.10, 0.30), (-0.45, -0.18, 0.42), (0.0, -0.36, 0.50), (0.45, -0.16, 0.42), (0.80, 0.10, 0.29)]
def cloud_pts(x, y, w, t=0, flat=1.0):
    """single outline: flat bottom at y, bumpy top; w = half width"""
    out = []
    for i in range(121):
        a = math.pi + math.pi*i/120                       # left -> over the top -> right
        dx, dy = math.cos(a), math.sin(a); best = 0.3
        for (px, py, r) in PUFF:
            py2 = py + 0.015*math.sin(t*2 + px*5)
            b = dx*px + dy*(py2 - 0.05); d = b*b - (px*px + (py2 - 0.05)**2 - r*r)
            if d > 0: best = max(best, b + math.sqrt(d))
        out.append((x + w*best*dx, y - 0.28*w + w*best*dy))
    xs = out[0][0], out[-1][0]
    out += [(xs[1] - 0.02*w, y - 0.12*w), (xs[1] - 0.14*w, y - 0.01*w)] + [(x + w*q, y) for q in (0.5, 0, -0.5)] + [(xs[0] + 0.14*w, y - 0.01*w), (xs[0] + 0.02*w, y - 0.12*w)]
    return [(px, y + (py - y)*flat) for px, py in out]

def cloud(T, x, y, w, t, face='happy', look=(0, 0), col='#ffffff', sh='#cfe0f5', flat=1.0):
    T.shape(cloud_pts(x, y, w, t, flat), col, shadow=sh, shade_dir=(0.1, 1), shade_w=0.22, lw=9)
    if not face: return
    fy = y - 0.36*w*min(1, flat*1.15)
    for dx in (-0.2, 0.2):
        T.shape(ellipse_pts(x + dx*w, fy, 0.095*w, 0.115*w, 20), '#ffffff', lw=7); T.dot(x + (dx + look[0]*0.04)*w, fy + look[1]*0.05*w, 0.05*w, '#1b1422')
        T.shape(ellipse_pts(x + dx*1.75*w, fy + 0.15*w, 0.07*w, 0.04*w, 14), '#ffb3c8', line=False, amp=0)
    if face == 'happy': T.stroke([(x - 0.09*w, fy + 0.14*w), (x, fy + 0.2*w), (x + 0.09*w, fy + 0.14*w)], lw=8)
    else: T.shape(ellipse_pts(x, fy + 0.19*w, 0.07*w, 0.08*w, 18), '#5a1630', lw=7)

def skybg(T, top='#2f7fe0', bot='#c9ecff'):
    c = T.c; g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3]); c.set_source(g); c.paint()

def field(T, y=1400):
    T.shape([(-300, y - 40)] + [(x, y - 70 - 35*math.sin(x/190)) for x in range(-300, 1500, 40)] + [(1480, 2300), (-300, 2300)], '#3f9c62', lw=7)
    T.shape([(-300, y)] + [(x, y + 12*math.sin(x/150)) for x in range(-300, 1500, 40)] + [(1480, 2300), (-300, 2300)], '#5cc46b', lw=8)

# ------------------------------------------------------------------ the balance
PX, PY, BL = 540, 1120, 265
def plate_xy(side, a):                                       # side -1 left, +1 right; a > 0 -> left is down
    return PX + side*BL*math.cos(a), PY - side*BL*math.sin(a) - 34
def balance(T, a):
    T.shape([(PX - 34, PY), (PX + 34, PY), (PX + 120, 1650), (PX - 120, 1650)], '#ff9a3d', shadow='#cf6f1c', lw=9)
    ca, sa = math.cos(a), math.sin(a)
    def R(x, y): return PX + x*ca + y*sa, PY - x*sa + y*ca
    T.shape([R(-500, -26), R(500, -26), R(500, 22), R(-500, 22)], '#ffcf5a', shadow='#e0a02e', shade_dir=(0, 1), lw=9)
    T.shape(ellipse_pts(PX, PY, 50, 50, 24), RED, lw=8)
def wob(t, hits, k=0.07):
    return sum(k*math.exp(-(t - h)*5)*math.sin((t - h)*17) for h in hits if t >= h)

def pile(T, t, n, x, y, t0, cols=10, s=0.135, dx=49, dy=56, dur=0.9, drop=900):
    """n elephants rain down row by row starting at t0, resting on y"""
    order = []
    for i in range(n):
        r, q = divmod(i, cols); m = min(cols, n - r*cols)
        order.append((i, x + (q - (m - 1)/2)*dx + (14 if r % 2 else -14)*(cols > 4), y - r*dy))
    for i, ex, ey in reversed(order):
        u = t - t0 - dur*i/max(1, n)
        if u < 0: continue
        v = clamp(u/0.22); ey2 = ey - drop*(1 - v*v)
        stamp(T, ex, ey2, s, flip=False)

# ------------------------------------------------------------------ shots
def sh_ask(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    skybg(T); cloud(T, 590 + 14*u, 960, 430 + 10*u, t, 'happy', (-0.3, 1)); field(T, 1480)
    K.kiko(T, t, **pose('excited', 'finger_up', x=330, y=1680, s=0.95, look=(0.5, -0.9)))
    K.nova(T, t, **pose('happy', 'finger_up', x=790, y=1680, s=0.95, look=(-0.2, -0.8)))
    label(T.c, 'HOW HEAVY?!', 540, 330, 150, '#ffffff', -0.04, back((u + 0.05)/0.25, 1.6))

CARD_T = [0, 0, 0]
def sh_quiz(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a3f9a', '#3450b8'); c = T.c
    label(c, 'TAKE A GUESS!', 540, 300, 130, GOLD_, -0.03, back((u + 0.06)/0.22, 1.5))
    for i, (n, col) in enumerate(((1, '#ff6f91'), (10, '#ff9a3d'), (100, '#37b36b'))):
        k = back((t - CARD_T[i])/0.25, 1.6)
        if t < CARD_T[i]: continue
        y = 595 + i*375
        c.save(); c.translate(540, y); c.scale(k, k); c.translate(-540, -y)
        T.shape(rect(70, y - 165, 940, 330), col, lw=11)
        label(c, 'ABC'[i], 155, y, 120, '#ffffff')
        label(c, str(n), 385, y, 180 if n < 100 else 160, GOLD_)
        if n == 1: stamp(T, 760, y + 105, 0.42)
        elif n == 10:
            for j in range(10): stamp(T, 610 + (j % 5)*82, y - 5 + (j//5)*110, 0.17)
        else:
            for j in range(100): stamp(T, 560 + (j % 20)*21.5, y - 78 + (j//20)*48, 0.085)
        c.restore()

H1 = [0, 0, 0]                                               # landing times: 1, 10, 100
NOPE = [0, 0]
def crew(K, T, t, ke, ne):
    K.kiko(T, t, **dict(ke, x=150, y=1660, s=0.6)); K.nova(T, t, **dict(ne, x=925, y=1660, s=0.6))

def sh_weigh(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    skybg(T, '#3a6fe0', '#d4efff'); field(T, 1560)
    drop = clamp((u - 0.05)/0.25)
    a = 0.30*ease((u - 0.25)/0.2) + wob(t, [K.S(2) + 0.2], 0.05)
    if t >= H1[0]: a += wob(t, [H1[0]], 0.05) - 0.02*ease((t - H1[0])/0.2)
    if t >= H1[1]: a += wob(t, [H1[1] + 0.2], 0.05) - 0.05*ease((t - H1[1])/0.4)
    balance(T, a)
    lx, ly = plate_xy(-1, a); rx, ry = plate_xy(1, a)
    cloud(T, lx + 5, ly + 12 - 700*(1 - drop*drop), 245, t, 'happy', (0.8, 0.1))
    if t < H1[1] - 0.12:
        if t >= H1[0] - 0.25:
            v = clamp((t - H1[0] + 0.25)/0.25); stamp(T, rx + 30, ry + 10 - 900*(1 - v*v), 0.46)
    else: pile(T, t, 10, rx + 15, ry + 10, H1[1] - 0.12, cols=4, s=0.25, dx=118, dy=108, dur=0.4)
    crew(K, T, t, pose('shock' if t > NOPE[0] else 'excited', 'hands_head' if t > NOPE[0] else 'rest', look=(0.7, -0.8)), pose('excited', 'finger_up', look=(-0.6, -0.6)))
    c = T.c
    if t < H1[0] - 0.2: label(c, 'CLOUD  VS  ???', 540, 320, 118, '#ffffff', -0.02, back((u + 0.05)/0.2, 1.4))
    elif t < NOPE[0]: label(c, '1 ELEPHANT?', 540, 320, 140, '#ffffff', -0.03, 1.0)
    elif t < H1[1] - 0.12: label(c, 'NOPE!', 540, 320, 210, RED, -0.06, back((t - NOPE[0])/0.2, 2))
    elif t < NOPE[1]: label(c, '10 ELEPHANTS?', 540, 320, 125, '#ffffff', 0.03, 1.0)
    else: label(c, 'STILL NOPE!', 540, 320, 155, RED, -0.05, back((t - NOPE[1])/0.2, 2))

T_LB = [0.0]
def sh_hundred(K, T, t, u):
    T.cx, T.cy, T.z = 540 + (jitter(t, 10) if u < 1.0 else 0), 960, 1.0
    skybg(T, '#5a3fd0', '#ffd9ec'); field(T, 1560)
    a = 0.25*(1 - ease((u - 0.15)/0.9)) + wob(t, [t - u + 1.0], 0.035)
    balance(T, a)
    lx, ly = plate_xy(-1, a); rx, ry = plate_xy(1, a)
    cloud(T, lx + 5, ly + 12, 245, t, 'shock', (0.8, -0.2))
    pile(T, t, 100, rx - 2, ry + 10, t - u - 0.1, dur=0.95)
    crew(K, T, t, pose('shock', 'hands_head', look=(0.7, -0.8)), pose('proud', 'arms_up'))
    c = T.c
    if t < T_LB[0]: label(c, '100!!!', 540, 310, 230, GOLD_, -0.05, back((u + 0.05)/0.25, 1.9))
    else:
        label(c, '1.1 MILLION LB', 540, 260, 132, GOLD_, -0.03, back((t - T_LB[0])/0.25, 1.8))
        label(c, '(500,000 KG) OF WATER', 540, 395, 70, '#ffffff', 0, back((t - T_LB[0] - 0.2)/0.25, 1.5), FONT, 12)

def umbrella(T, hx, hy, s=1.0):
    T.stroke([(hx, hy + 40*s), (hx, hy - 230*s)], lw=20*s + 5, col='#1b1422'); T.stroke([(hx, hy + 40*s), (hx, hy - 230*s)], lw=14*s, col='#c58a4a')
    top = ellipse_pts(hx, hy - 190*s, 240*s, 170*s, 24, math.pi, 2*math.pi)
    bot = [(hx + 240*s - i*20*s, hy - 190*s - 24*s*abs(math.sin(math.pi*i/6))) for i in range(25)]
    T.shape(top + bot, RED, shadow='#b81f33', shade_dir=(1, 0.2), shade_w=0.25, lw=9)

def sh_fear(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    skybg(T, '#33407e', '#9fb2d8'); field(T, 1520)
    T.shape(ellipse_pts(540, 1640, 420, 60, 40), '#3a8f55', line=False, amp=0)          # shadow on the grass
    sag = 26*ease(u/1.6)
    for i, (ex, s) in enumerate(((215, 0.36), (440, 0.42), (680, 0.42), (900, 0.36))): stamp(T, ex, (640, 570, 575, 645)[i] + sag, s, flip=i % 2 == 1)
    cloud(T, 540, 900 + sag, 520, t, 'happy', (-0.1, 1), '#f3f7ff', '#b8c6e2', 0.62)
    x, y, s = 560, 1670, 0.95; j = jitter(t, 8)
    umbrella(T, x - 106*s + j, y - 560*s, 0.85)
    K.kiko(T, t, **pose('shock', 'finger_up', x=x, y=y, s=s, look=(-0.2, -1), jit=j))
    label(T.c, 'IS IT GONNA FALL?!', 540, 215, 102, GOLD_, -0.02, back((u - 0.1)/0.25, 1.6))

DROP_T = [0.0]
def drop_shape(T, x, y, r, col='#4fb4ff'):
    T.shape([(x, y - 1.7*r)] + [(x + r*math.cos(a), y + r*math.sin(a)) for a in np.linspace(-0.5, math.pi + 0.5, 18)], col, shadow='#2a7fd0', shade_dir=(1, 0.4), shade_w=0.25, lw=6)
    T.dot(x - r*0.35, y - r*0.1, r*0.22, '#ffffff')

def sh_box(K, T, t, u):
    """a 1 m box cut out of the cloud; Nova beside it for scale (adult ~1.7 m, box ~1 m)"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    skybg(T, '#7db6f2', '#eef8ff')
    for (cx, cy, w) in ((120, 720, 300), (930, 660, 330), (520, 590, 260)): cloud(T, cx, cy + 130, w, t, None, col='#ffffff', sh='#e2edfa', flat=0.6)
    T.shape([(-100, 1580), (1180, 1580), (1180, 2200), (-100, 2200)], '#ffffff', lw=8)
    x0, x1, y0, y1, d = 70, 560, 1090, 1580, 90
    k = back((u - 0.1)/0.3, 1.2)
    if k > 0.02:
        T.shape([(x0, y0), (x0 + d, y0 - d), (x1 + d, y0 - d), (x1 + d, y1 - d), (x1, y1), (x0, y1)], '#d9f1ff', lw=9, alpha=0.75)
        T.stroke([(x0, y0), (x1, y0), (x1, y1)], lw=9); T.stroke([(x1, y0), (x1 + d, y0 - d)], lw=9)
        label(T.c, '1 METER (3.3 FT)', (x0 + x1)/2 + 20, y0 - d - 60, 60, '#ffffff', 0, k, FONT, 12)
    n = int(clamp((t - DROP_T[0])/0.9)*10 + 0.001) if t >= DROP_T[0] else 0
    for i in range(n):
        q, r = i % 5, i//5; v = clamp((t - DROP_T[0] - i*0.09)/0.2)
        drop_shape(T, x0 + 60 + q*92, y0 + 190 + r*190 - 60*(1 - ease(v)) + 6*math.sin(t*3 + i), 30)
    K.nova(T, t, **pose('excited', 'present', x=850, y=1640, s=1.0, look=(-0.8, 0), face=1, armF=((-100, 30), 30)))
    if n: label(T.c, f'{n} DROPS' if n > 1 else '1 DROP', 540, 310, 180, GOLD_, -0.03, 1.0)
    else: label(T.c, 'SPREAD THIN!', 540, 310, 145, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def sh_droplets(K, T, t, u):
    """magnifier view: cute droplets bob on rising air"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    skybg(T, '#2f6fd8', '#8fd0ff'); c = T.c
    cx, cy, R = 540, 960, 480
    c.save(); c.arc(cx, cy, R, 0, 2*math.pi); c.clip(); T.flat(rect(0, 400, 1080, 1100), '#e8f6ff')
    for i in range(7):                                       # rising air arrows
        x = 130 + i*137; y = 1500 - ((t*420 + i*260) % 1250)
        pts = [(x + 16*math.sin((y + q)/60), y + q) for q in range(0, 200, 20)]
        T.stroke(pts, lw=22, col='#ffb35c'); T.shape([(pts[0][0] - 42, y + 12), (pts[0][0], y - 52), (pts[0][0] + 42, y + 12)], '#ffb35c', line=False, amp=0)
    rng = np.random.default_rng(4)
    for i in range(46): T.shape(ellipse_pts(rng.uniform(80, 1000), rng.uniform(480, 1440) + 12*math.sin(t*3 + i), 13, 13, 12), '#4fb4ff', lw=4)
    for i, (x, y, r) in enumerate(((330, 800, 78), (690, 720, 70), (560, 1010, 88), (800, 1060, 66), (300, 1130, 72), (640, 1290, 70))):
        y += 22*math.sin(t*3.2 + i*1.3)
        T.shape(ellipse_pts(x, y, r, r, 28), '#4fb4ff', shadow='#2a86d8', shade_dir=(1, 0.5), shade_w=0.25, lw=8); T.dot(x - r*0.4, y - r*0.45, r*0.15, '#ffffff')
        for dx in (-0.28, 0.28): T.dot(x + dx*r, y - 0.02*r, r*0.12, '#1b1422')
        T.stroke([(x - r*0.22, y + r*0.25), (x, y + r*0.4), (x + r*0.22, y + r*0.25)], lw=6)
    c.restore()
    T.shape(ellipse_pts(cx, cy, R, R, 80), None, lw=44); T.stroke(ellipse_pts(cx, cy, R, R, 80), lw=26, col=GOLD_)
    label(c, 'MILLIONS OF THEM!', 540, 300, 106, '#ffffff', -0.02, back((u - 0.15)/0.25, 1.6))
    if u > 1.6: label(c, 'RISING AIR', 540, 1530, 120, '#ffb35c', 0.02, back((u - 1.6)/0.25, 1.7))

SLAM = [0.0]
def air_box(T, x, y, t):
    """same-size block of see-through air, flat bottom at y"""
    w, h, d = 350, 320, 56
    T.shape([(x - w/2, y - h), (x - w/2 + d, y - h - d), (x + w/2 + d, y - h - d), (x + w/2, y - h)], '#c9f7ee', lw=9)
    T.shape([(x + w/2, y - h), (x + w/2 + d, y - h - d), (x + w/2 + d, y - d), (x + w/2, y)], '#55bfb0', lw=9)
    T.shape(rect(x - w/2, y - h, w, h), '#8fe6d8', lw=9)
    for j in range(3):
        yy = y - h + 45 + j*118
        if j == 1: continue
        T.stroke([(x - 130 + q*13, yy + 13*math.sin(q*0.75 + t*6 + j)) for q in range(21)], lw=12, col='#ffffff')
    label(T.c, 'AIR', *T.xf((x, y - h/2 - 4)), 130, '#ffffff', 0, 1.0)

def sh_air(K, T, t, u):
    v = t - SLAM[0]
    T.cx, T.cy, T.z = 540 + (jitter(t, 22) if 0 < v < 0.35 else 0), 960, 1.0
    skybg(T, '#0f8f8a', '#d8fff2'); field(T, 1560)
    a = 0.02*math.sin(t*3)*(v < 0)
    if v >= 0: a = -0.25*ease(v/0.12) + wob(t, [SLAM[0] + 0.1], 0.05)
    balance(T, a)
    lx, ly = plate_xy(-1, a); rx, ry = plate_xy(1, a)
    fly = 0 if v < 0.05 else 230*abs(math.sin(min(v - 0.05, 0.95)*math.pi/0.95))
    cloud(T, lx + 5, ly + 12 - fly, 245, t, 'happy' if v < 0 else 'shock', (0.8, -0.2) if v < 0 else (0.5, 0.8))
    if v > -0.28:
        q = clamp((v + 0.28)/0.28); air_box(T, rx - 10, ry + 10 - 1000*(1 - q*q), t)
    crew(K, T, t, pose('shock' if v > 0 else 'confused', 'hands_head' if v > 0 else 'shrug', look=(0.8, -0.7)), pose('excited', 'arms_up' if v > 0 else 'finger_up', look=(-0.5, -0.6)))
    c = T.c
    if t < K.at(7, 0.63): label(c, 'CLOUD VS AIR', 540, 310, 142, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    else:
        u2 = t - K.at(7, 0.63)
        label(c, '2,000x', 540, 270, 220, GOLD_, -0.04, back(u2/0.25, 1.8)); label(c, 'HEAVIER!', 540, 462, 120, '#ffffff', 0.02, back((u2 - 0.2)/0.25, 1.6))

PUNCH_BG = ('#58b4ff', '#1a2f9a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.9, look=(-0.4, -1))
def punch_hero(T, t, x, y, k):
    b = 5*math.sin(t*2)
    for i, (ex, ey, s) in enumerate(((330, 735, 0.36), (545, 690, 0.36), (765, 735, 0.36))): stamp(T, ex, ey + b, s, flip=i == 0)
    for i, (ex, ey, s) in enumerate(((165, 885, 0.40), (415, 800, 0.42), (670, 800, 0.42), (925, 890, 0.40))): stamp(T, ex, ey + b, s, flip=i < 2)
    cloud(T, 540, 1095 + b, 485*k, t, 'happy', (0.2, 1), flat=0.62)

def shots(K):
    P = dict(sub='OVER YOUR HEAD?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    for i, f in enumerate((0.30, 0.56, 0.74)): CARD_T[i] = K.at(1, f)
    H1[0], NOPE[0], H1[1], NOPE[1] = K.at(2, 0.32), K.at(2, 0.55), K.at(2, 0.68), K.at(2, 0.80)
    T_LB[0] = K.at(3, 0.42); DROP_T[0] = K.at(5, 0.70); SLAM[0] = K.at(7, 0.34)
    K.punch(0.0, '100 ELEPHANTS', **P)
    K.custom(1.2, sh_ask, sfx='swoop')
    K.custom(K.L(1), sh_quiz, sfx='swoop')
    K.custom(K.L(2), sh_weigh, sfx='swoop')
    t3 = K.L(3); K.custom(t3, sh_hundred, sfx='whistle_down')
    K.custom(K.L(4), sh_fear, sfx='boing')
    K.custom(K.L(5), sh_box, sfx='swoop')
    K.custom(K.L(6), sh_droplets, sfx='bubble')
    K.custom(K.L(7), sh_air, sfx='swoop')
    K.sfx += [(x, 'pop2', 0.24) for x in CARD_T] + [(H1[0], 'fwump', 0.4), (NOPE[0], 'nope', 0.2), (H1[1] + 0.15, 'fwump', 0.4), (NOPE[1], 'nope', 0.2),
              (T_LB[0], 'chime', 0.22), (SLAM[0], 'fwump', 0.5), (K.at(7, 0.63), 'chime4', 0.22)]
    K.sfx += [(t3 + 0.1 + j*0.1, 'fwump', 0.2) for j in range(9)] + [(DROP_T[0] + j*0.09, 'bloop', 0.14) for j in range(0, 10, 2)]
    t_end = K.L(8)
    K.punch(t_end, '100 ELEPHANTS', **P)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1168)
        poll_chip(T.c, 260, 1400, 'I GOT IT!', '#1f8a5a', back((u - 0.15)/0.3, 1.6)*out)
        poll_chip(T.c, 260, 1545, 'NO WAY!', '#d4253a', back((u - 0.6)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.15, 'pop', 0.22), (t_end + 0.6, 'pop', 0.22)]
    EXTRA_SFX[:] = [(SLAM[0], S.impact(1.4), 0.3), (t3 + 1.0, S.impact(1.4), 0.25)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1000, '#58b4ff', '#14206e', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    punch_hero(T, 0.0, 540, 860, 1.03)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=760, y=1920, s=1.05))
    big_text(c, 'HOW HEAVY?!', 540, 245, 170, hl=1, hl_col='#ffd43b', max_w=1010)
    big_text(c, '100 ELEPHANTS!', 540, 425, 150, max_w=1010)
    emoji_burst(c, 250, 1530, 205, '1.1M LB!', '#ff3d4f', -0.12)
