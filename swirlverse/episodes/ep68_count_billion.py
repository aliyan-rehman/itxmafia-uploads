# SPINE: Kiko counts one number per second, so the rungs get longer (17 min -> 11.5 days -> 32 years -> Ice Age),
# so his beard grows from nothing to the whole room, so when he finally gets close... he loses count and must start again.
"""EP68 - How Long Would It Take to Count to a BILLION? (Short, FORMATS.md §4d LADDER + YOU EXTREME)
Mandatory K.punch frame 0 ('1 BILLION' / 'STILL COUNTING?!' + old Kiko with a giant beard) and a seamless loop (loop=True).
Topic family: MATH / BIG NUMBERS (first one). Yesterday's last Short was cloud weight; before it space jump, snowman size.
Experiment (one variable): AGEING CHARACTER AS THE GAUGE. The same Kiko visibly ages on every rung (beard = time), and the
ending is a fail gag (he loses count) that is the reason to start the video again.
Gate score: curiosity 5, relatable 5, visual 5, fact certainty 5, freshness 3 = 23/25.
Facts (checked 2026-12-17):
- One number per second, non-stop: 1,000 s = 16.7 min; 1,000,000 s = 11.57 days; 1,000,000,000 s = 31.7 years (University of
  British Columbia 'How much time is 1 billion seconds?': 11,574 days, ~31.7 years; our arithmetic agrees);
  1,000,000,000,000 s = ~31,700 years (our arithmetic, 1,000x the billion).
- Real counting is slower because big numbers are long to say: CSIRO Double Helix and Maths Is Fun (over 100 years for a
  billion with breaks). So the video states the rule 'one number every second, no sleep'.
- Guinness World Records: highest number counted out loud = 1,070,000, 70 consecutive days (8 Oct - 16 Dec 2025), around 14 h
  a day (GWR record page + GWR news 5 Mar 2026; WDBO; Oddity Central). The old '1 million in 89 days' record is out of date.
- Woolly mammoths lived ~300,000 to ~10,000 years ago, so ~32,000 years ago is inside the last ice age (National Geographic
  Kids, World History Encyclopedia)."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose, _mouth
from thumbkit import burst, big_text, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How long to count to a billion?", cap="How long to count to a BILLION?!", gap=0.35),
    dict(who=N, text="One number every second. No sleep! A thousand? Seventeen minutes. Easy!",
         cap="One number every SECOND. NO sleep! A thousand? 17 MINUTES. Easy!", gap=0.15),
    dict(who=N, text="A million? Eleven and a half days! With sleep, the world record took seventy!",
         cap="A MILLION? 11 and a half DAYS! With sleep, the WORLD RECORD took 70!", gap=0.55),
    dict(who=N, text="But a billion? Almost thirty-two years!", cap="But a BILLION? Almost 32 YEARS!", gap=0.45),
    dict(who=K_, text="There's a bird in my beard!", cap="There's a BIRD in my BEARD!", gap=0.15),
    dict(who=N, text="And a trillion? Thirty-two thousand years! You'd have to start in the Ice Age!",
         cap="And a TRILLION? 32 THOUSAND years! You'd have to start in the ICE AGE!", gap=0.15),
    dict(who=K_, text="Nine hundred million, and one. Uh oh. I lost count!", cap="Nine hundred million and ONE... Uh oh. I LOST COUNT!", gap=0.12),
    dict(who=N, text="Start again! Or would you quit?", cap="START AGAIN! Or would YOU quit?", gap=1.0),
]
META = dict(
    id='ep68_count_billion', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How Long to Count to a BILLION? \U0001F300 #Swirlverse",
    description=("How long would it take to count to a billion? \U0001F522 One number every second, no sleep, no breaks:\n"
                 "• 1 thousand = about 17 minutes\n• 1 million = about 11.5 days\n• 1 billion = almost 32 YEARS\n"
                 "• 1 trillion = about 32,000 years. You'd have to start in the Ice Age, with woolly mammoths!\n"
                 "In real life it's even slower, because big numbers take longer to say. The Guinness World Record for counting "
                 "out loud is 1,070,000, and it took 70 days at around 14 hours a day.\n"
                 "You lost count at 900 million. Do you start again, or quit? \U0001F447 Send this to someone with way too much patience!\n\n"
                 "Sources: University of British Columbia (a billion seconds = about 31.7 years), Guinness World Records, "
                 "CSIRO Double Helix, National Geographic Kids. The other times are our own arithmetic.\n\n"
                 "#shorts #science #math #numbers #billion #swirlverse"),
    tags=['how long to count to a billion', 'count to a billion', 'million vs billion', 'how big is a billion', 'how big is a trillion',
          'billion seconds', 'counting world record', 'big numbers', 'math facts', 'ice age', 'fun facts', 'science shorts',
          'swirlverse', 'animation'],
    topic="how long would it take to count to a billion / big-number time ladder at 1 number per second (1,000 = 16.7 min; 1 million = 11.57 days; 1 billion = ~31.7 years - UBC; 1 trillion = ~31,700 years, ice age + mammoths - NatGeo Kids, World History Encyclopedia; Guinness record 1,070,000 in 70 days, 2025)",
    category='math / big numbers',
    hook="K.punch '1 BILLION' / 'STILL COUNTING?!' + old Kiko with a giant beard under a 900,000,001 counter at frame 0 -> ladder board with '?' -> 17 MIN -> million: day/night window, stubble, 11.5 DAYS -> trophy: record 70 DAYS -> beard + plant grow through 32 YEARS of seasons -> bird in the beard -> Ice Age mammoth, 32,000 YEARS -> loses count -> punch frame rebuilt with START AGAIN / I QUIT chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE = '#ffd43b', '#ff3d4f', '#7fd8ff'
BRD, BRD_S = '#ece8f7', '#c3bbdc'

# ------------------------------------------------------------------ beard (time gauge)
def ribbon(pts, w0, w1, n=44):
    """outline of a tapering ribbon along a smooth curve through pts (Catmull-Rom)"""
    P = [pts[0]] + list(pts) + [pts[-1]]; C = []
    for i in range(1, len(P) - 2):
        a, b, c_, d = (np.array(q, float) for q in P[i-1:i+3])
        for u in np.linspace(0, 1, n//(len(P) - 3) + 1, endpoint=False):
            C.append(0.5*((2*b) + (c_ - a)*u + (2*a - 5*b + 4*c_ - d)*u*u + (3*b - a - 3*c_ + d)*u**3))
    C.append(np.array(pts[-1], float)); C = np.array(C); d = np.gradient(C, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9
    nrm = np.stack([-d[:, 1], d[:, 0]], 1); u = np.linspace(0, 1, len(C)); w = (w0 + (w1 - w0)*u**1.3)[:, None]/2
    return [tuple(p) for p in C + nrm*w] + [tuple(p) for p in (C - nrm*w)[::-1]], C, w[:, 0], nrm

def beard(T, t, P, L, path=None, stub=False, o=0.0):
    """P: the same dict given to K.kiko. L = length below the chin (local px). path: extra world points the beard flows through."""
    P = dict(dict(x=270, y=FEET, s=0.92, face=1), **P); Q = Pose(P); HY = -520*(1 + 0.012*math.sin(t*3)) + P.get('nod', 0); s = P['s']
    if stub:
        rng = np.random.default_rng(5)
        for i in range(46):
            a = rng.uniform(0.12, math.pi - 0.12); r = rng.uniform(0.80, 0.95); x, y = 140*r*math.cos(a), HY + 135*r*math.sin(a)
            if y > HY + 62: T.stroke(Q([(x, y), (x + 2, y + 10)]), lw=5)
        return
    if L < 4 and not path: return
    sway = 14*math.sin(t*2.1)*min(1, L/300)
    if path:
        a = Q.p(0, HY + 120); pts = [a] + path; out, C, w, nrm = ribbon(pts, 235*s, 30*s, 60)
        T.shape(out, BRD, shadow=BRD_S, shade_dir=(0.6, 0.8), shade_w=0.06, lw=9)
        for q in (-0.5, 0.0, 0.5):
            st = [tuple(C[i] + nrm[i]*w[i]*q) for i in range(8 + int(abs(q)*6), len(C) - 5)]; T.stroke(st, lw=5, col=BRD_S)
    ll = L if not path else 120
    side = [(-134, HY + 18), (-140, HY + 70), (-118, HY + 120 + 0.25*ll)]
    tip = [(-70 + sway*0.5, HY + 130 + 0.75*ll), (sway, HY + 135 + ll), (70 + sway*0.5, HY + 130 + 0.75*ll)]
    top = [(134, HY + 18), (104, HY + 72), (52, HY + 78), (0, HY + 70), (-52, HY + 78), (-104, HY + 72)]
    T.shape(Q(side + tip + [(118, HY + 120 + 0.25*ll), (140, HY + 70)] + top), BRD, shadow=None if path else BRD_S, shade_dir=(1, 0.2), shade_w=0.15, lw=8)
    if path:                                                  # hide the seam between face part and ribbon
        T.shape(Q([(-95, HY + 100), (95, HY + 100), (88, HY + 260), (-88, HY + 260)]), BRD, line=False, amp=0)
    for dx in (-62, 0, 62): T.stroke(Q([(dx, HY + 150), (dx*0.8 + sway*0.5, HY + 140 + ll*0.65)]), lw=5, col=BRD_S)
    _mouth(T, qf(Q), 5, HY + 104, 27, o, -0.3)
    T.shape(Q([(-84, HY + 96), (-40, HY + 70), (0, HY + 80), (40, HY + 70), (84, HY + 96), (40, HY + 92), (0, HY + 88), (-40, HY + 92)]), '#ffffff', lw=6)
    b = P.get('brow', -0.6)
    for sg in (-1, 1): T.stroke(Q([(sg*88, HY - 10 + b*8), (sg*22, HY - 18 - b*4)]), lw=24*s + 6); T.stroke(Q([(sg*88, HY - 10 + b*8), (sg*22, HY - 18 - b*4)]), lw=22*s, col='#ffffff')

def qf(Q):
    h = lambda pts: Q(pts); h.f, h.s, h.p = Q.f, Q.s, Q.p; return h

def old_kiko(K, T, t, P, L=0, path=None, stub=False):
    o = K.lip('KIKO', t)*1.1; P = dict(P); P.setdefault('o', o); P.setdefault('nod', o*7); K.kiko(T, t, **P); beard(T, t, P, L, path, stub, P['o'])

# ------------------------------------------------------------------ props
def odo(T, x, y, txt, w=960, col=GOLD_, k=1.0):
    """mechanical counter: one tile per digit"""
    if k <= 0.01: return
    units = sum(1.0 if ch != ',' else 0.36 for ch in txt); tw = (w - 50)/units*k; h = tw*1.5
    T.shape(rect(x - w*k/2, y - h/2 - 24*k, w*k, h + 48*k), '#2a2140', shadow='#171026', shade_dir=(0, 1), lw=9)
    px = x - units*tw/2; c = T.c
    for ch in txt:
        if ch == ',':
            X, Y = T.xf((px + 0.18*tw, y + h*0.42)); label(c, ',', X, Y - tw*0.2, tw*0.9*T.z, '#ffffff', 0, 1, lw=4); px += 0.36*tw; continue
        T.shape(rect(px + 4, y - h/2, tw - 8, h), '#fff8e8', shadow='#e3d8c0', shade_dir=(0, 1), shade_w=0.5, lw=6, amp=0.8)
        X, Y = T.xf((px + tw/2, y)); c.select_font_face('Luckiest Guy'); c.set_font_size(tw*1.08*T.z); e = c.text_extents(ch)
        c.move_to(X - e.x_advance/2, Y + tw*0.39*T.z); c.set_source_rgb(*LINE); c.show_text(ch); c.new_path(); px += tw
def fmt(v): return f'{int(v):,}'

SEAS = [('#9fe0ff', '#ffb7d8', '#ff9cc8'), ('#58b8ff', '#49b46a', '#3a9c58'), ('#ffd9a0', '#ff8a3d', '#e0651c'), ('#cfe4f7', '#ffffff', '#dbe9f7')]
def room(T, t, mode='day', yr=0.0):
    """counting room; mode 'day', 'daynight' (yr = day number) or 'season' (yr = years)"""
    FL = 1440
    T.flat(rect(-600, -600, 2300, FL + 600), '#ffe9c9')
    for i in range(-5, 20): T.flat(rect(i*110, -600, 46, FL + 600), '#ffdcae')
    x, y, w, h = 560, 800, 420, 400
    T.shape(rect(x - 22, y - 22, w + 44, h + 44), '#ffffff', lw=8)
    if mode == 'season':
        q = int(yr*4) % 4; sk, leaf, lf2 = SEAS[q]
        T.shape(rect(x, y, w, h), sk, lw=6, amp=0); T.shape([(x, y + 310), (x + w, y + 290), (x + w, y + h), (x, y + h)], '#ffffff' if q == 3 else '#6ccf7a', lw=6, amp=0)
        T.stroke([(x + 210, y + 330), (x + 210, y + 190)], lw=26, col='#8a5a3c'); T.shape(ellipse_pts(x + 210, y + 150, 120, 100, 30), leaf, shadow=lf2, lw=7)
    else:
        night = mode == 'daynight' and (yr % 1) > 0.5
        T.shape(rect(x, y, w, h), '#1d2260' if night else '#8fd6ff', lw=6, amp=0)
        a = (yr % 0.5)*2*math.pi if mode == 'daynight' else 1.2; cx, cy = x + w/2 - 150*math.cos(a), y + 280 - 200*math.sin(a)
        if night: T.shape(ellipse_pts(cx, cy, 44, 44, 24), '#fff2c8', lw=6); [T.dot(x + 50 + (i*97) % 330, y + 40 + (i*61) % 230, 6, '#ffffff') for i in range(8)]
        else: T.shape(ellipse_pts(cx, cy, 50, 50, 24), '#ffe066', lw=6)
        T.shape([(x, y + 320), (x + w, y + 300), (x + w, y + h), (x, y + h)], '#2d7f58' if night else '#6ccf7a', lw=6, amp=0)
    T.stroke([(x + w/2, y), (x + w/2, y + h)], lw=14, col='#ffffff'); T.stroke([(x, y + h/2), (x + w, y + h/2)], lw=14, col='#ffffff')
    T.shape(rect(-600, FL, 2300, 900), '#c98a5a', lw=8); T.shape(rect(-600, FL - 24, 2300, 26), '#ffffff', lw=6)

def plant(T, x, y, g):
    """g 0 sprout -> 1 small tree"""
    h = 50 + 430*g
    T.stroke([(x, y - 90), (x + 8, y - 90 - h)], lw=14 + 26*g, col='#1b1422'); T.stroke([(x, y - 90), (x + 8, y - 90 - h)], lw=6 + 22*g, col='#7a9a3c' if g < 0.3 else '#9a6a40')
    n = 2 + int(7*g)
    for i in range(n):
        a = -math.pi/2 + (i - (n - 1)/2)*(0.55 if n > 3 else 1.2); r = 46 + 70*g
        cx, cy = x + 8 + r*math.cos(a), y - 90 - h + r*0.8*math.sin(a) + 20*g
        T.shape(ellipse_pts(cx, cy, 34 + 46*g, 26 + 44*g, 18), '#3fb56a', shadow='#2b8f50', lw=7)
    T.shape([(x - 80, y - 110), (x + 80, y - 110), (x + 60, y), (x - 60, y)], '#e4572e', shadow='#b83f1c', lw=8); T.shape(rect(x - 92, y - 132, 184, 34), '#ff7a4d', lw=8)

def bubbles(T, t, x, y, n0, dx=1, rate=1.0, size=70, n=3):
    """spoken numbers floating up from the mouth"""
    for i in range(n):
        q = (t*rate + i/n) % 1; k = min(1, q*5)*min(1, (1 - q)*4)
        label(T.c, n0(i), *T.xf((x + dx*(60 + 220*q), y - 260*q + 20*math.sin(q*9 + i))), size, '#ffffff', 0.08*math.sin(q*6 + i), k)

def bird(T, x, y, s, t):
    fl = abs(math.sin(t*9))*16*s
    T.shape(ellipse_pts(x, y, 62*s, 52*s, 26), '#4fb4ff', shadow='#2a86d8', lw=7)
    T.shape([(x - 10*s, y - 5*s), (x + 45*s, y - 18*s - fl), (x + 30*s, y + 26*s)], '#2a86d8', lw=6)
    T.shape([(x - 56*s, y - 12*s), (x - 96*s, y + 2*s), (x - 54*s, y + 14*s)], '#ff9a3d', lw=6)
    T.shape(ellipse_pts(x - 26*s, y - 16*s, 15*s, 17*s, 14), '#ffffff', lw=5); T.dot(x - 30*s, y - 14*s, 7*s, '#1b1422')

def mammoth(T, x, y, s, t):
    """woolly mammoth facing left, feet at y"""
    B, Bs, D = '#9a5f38', '#74431f', '#5f3618'; sw = 10*math.sin(t*2)
    for lx in (-150, 190): T.shape(rect(x + lx*s, y - 260*s, 100*s, 260*s), Bs, lw=9)
    for lx in (-230, 100):
        T.shape(rect(x + lx*s, y - 260*s, 108*s, 260*s), B, lw=9)
        for j in (24, 54, 84): T.shape(ellipse_pts(x + (lx + j)*s, y - 12*s, 14*s, 14*s, 10), '#f4e7cf', lw=4)
    fr = []
    for i in range(23):                                     # shaggy hem
        u = i/22; fr.append((x + (330 - 660*u)*s, y - (170 if i % 2 else 110)*s - 60*s*abs(u - 0.5)))
    T.shape([(x - 330*s, y - 420*s), (x - 250*s, y - 590*s), (x - 60*s, y - 640*s), (x + 170*s, y - 590*s), (x + 310*s, y - 440*s), (x + 335*s, y - 260*s)] + fr, B, shadow=Bs, shade_dir=(0, 1), shade_w=0.25, lw=10)
    hx, hy = x - 320*s, y - 560*s
    tr = [(hx - 70*s, hy + 90*s), (hx - 130*s, hy + 250*s), (hx - 120*s, hy + 400*s), (hx - 190*s + sw, hy + 440*s), (hx - 235*s + sw, hy + 380*s)]
    T.stroke(tr, lw=80*s + 16, col='#1b1422'); T.stroke(tr, lw=80*s, col=B)
    T.shape([(hx - 130*s, hy + 120*s), (hx - 150*s, hy - 40*s), (hx - 80*s, hy - 190*s), (hx + 20*s, hy - 215*s), (hx + 120*s, hy - 130*s), (hx + 140*s, hy + 60*s), (hx + 50*s, hy + 190*s), (hx - 70*s, hy + 190*s)], B, shadow=Bs, shade_dir=(1, 0.4), shade_w=0.15, lw=10)
    mop = [(hx - 112*s, hy - 95*s), (hx - 84*s, hy - 205*s), (hx - 20*s, hy - 262*s), (hx + 60*s, hy - 240*s), (hx + 125*s, hy - 150*s)]
    T.shape(mop + [(hx + (125 - 237*i/10)*s, hy - (60 if i % 2 else 118)*s) for i in range(1, 10)], D, lw=9)      # shaggy mop of hair
    for off in (40, -50):
        tk = [(hx + (off - 20)*s, hy + 150*s), (hx + (off - 80)*s, hy + 330*s), (hx + (off - 250)*s, hy + 390*s), (hx + (off - 350)*s, hy + 250*s)]
        out, *_ = ribbon(tk, 60*s, 10*s); T.shape(out, '#fff6dc', shadow='#e2d2a8', shade_dir=(0, 1), shade_w=0.15, lw=8)
    T.shape(ellipse_pts(hx + 80*s, hy + 10*s, 48*s, 72*s, 20), D, lw=8)
    T.shape(ellipse_pts(hx - 62*s, hy - 10*s, 34*s, 38*s, 18), '#ffffff', lw=7); T.dot(hx - 72*s, hy - 4*s, 16*s, '#1b1422')

def snowfall(T, t, n=60):
    rng = np.random.default_rng(8)
    for i in range(n):
        x0, v, r = rng.uniform(-40, 1120), rng.uniform(160, 360), rng.uniform(5, 13)
        T.c.arc((x0 + 40*math.sin(t*1.5 + i)), (rng.uniform(0, 1920) + v*t) % 1960 - 20, r, 0, 2*math.pi); T.c.set_source_rgba(1, 1, 1, 0.95); T.c.fill()

# ------------------------------------------------------------------ shots
ROWS = (('1 THOUSAND', '#37b36b', '17 MINUTES'), ('1 MILLION', '#3a8fd8', ''), ('1 BILLION', '#ff9a3d', ''), ('1 TRILLION', '#ff4f7a', ''))
T17 = [0.0]
def sh_ladder(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0; c = T.c
    board(T, t, '#2a2f8f', '#343ba6')
    label(c, '1 NUMBER = 1 SECOND', 540, 265, 82, GOLD_, -0.02, 1 + 0.04*math.exp(-((t*1.0) % 1)*8))
    for i, (nm, col, val) in enumerate(ROWS):
        y = 1085 - i*212; k = back((u + 0.25 - i*0.10)/0.25, 1.4)
        if k <= 0.01: continue
        on = i == 0 and t >= T17[0]; c.save(); c.translate(540, y); c.scale(k, k); c.translate(-540, -y)
        T.shape(rect(50, y - 94, 980, 188), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(0, 1), shade_w=0.2, lw=10)
        label(c, nm, 310, y, 76, '#ffffff')
        if on: label(c, '17 MIN', 805, y, 112*back((t - T17[0])/0.22, 2)+1, GOLD_)
        else: label(c, '?', 805, y, 160, '#ffffff', 0.12*math.sin(t*5 + i))
        c.restore()
    n = int(u*1) + 1
    K.kiko(T, t, **pose('excited', 'finger_up', x=230, y=1750, s=0.66, look=(0.5, -0.8)))
    K.nova(T, t, **pose('excited', 'present', x=880, y=1750, s=0.62, look=(-0.5, -0.5)))
    label(c, f'{n}...', 530, 1400, 120, '#ffffff', -0.05, back(((u % 1) + 0.05)/0.2, 1.8))

T_11 = [0.0]
def sh_million(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    d = max(0.01, T_11[0] - t + u); q = clamp(u/d); day = 11.57*q
    room(T, t, 'daynight', day)
    P = pose('deadpan', 'rest', x=300, y=1680, s=1.05, look=(0.3, -0.4), lid=0.25 + 0.3*q, o=0.35*abs(math.sin(t*9)))
    old_kiko(K, T, t, P, stub=True)
    odo(T, 540, 590, fmt(1e6*q))
    if t >= T_11[0]: label(T.c, '11.5 DAYS', 540, 330, 185, GOLD_, -0.03, back((t - T_11[0])/0.25, 1.8))
    else: label(T.c, f'DAY {int(day)}', 540, 330, 165, '#ffffff', -0.03)

def sh_record(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u; c = T.c
    burst(c, W, H, 540, 960, '#ffb13d', '#7a1f6a', spin=t*0.15)
    x, y = 540, 1130                                        # trophy
    for sg in (-1, 1): T.stroke([(x + sg*170, y - 190), (x + sg*300, y - 170), (x + sg*270, y - 20), (x + sg*120, y + 20)], lw=44); T.stroke([(x + sg*170, y - 190), (x + sg*300, y - 170), (x + sg*270, y - 20), (x + sg*120, y + 20)], lw=26, col='#ffcf3d')
    T.shape([(x - 200, y - 240), (x + 200, y - 240), (x + 170, y - 20), (x + 60, y + 90), (x - 60, y + 90), (x - 170, y - 20)], '#ffd43b', shadow='#e09b1a', lw=11)
    T.shape(rect(x - 34, y + 90, 68, 90), '#e09b1a', lw=9); T.shape(rect(x - 170, y + 175, 340, 100), '#6a3a22', lw=10)
    label(c, '123', x, y - 110, 130, '#ffffff', 0, 1)
    label(c, 'WORLD RECORD', 540, 290, 112, '#ffffff', -0.02, back((u + 0.08)/0.22, 1.5))
    odo(T, 540, 560, '1,070,000', 800, k=min(1, back((u + 0.05)/0.2, 1.2)))
    if t > K.at(2, 0.86): label(c, '70 DAYS!', 540, 770, 170, GOLD_, -0.04, back((t - K.at(2, 0.86))/0.22, 1.9))
    K.kiko(T, t, **pose('shock', 'hands_head', x=180, y=1720, s=0.72, look=(0.6, -0.8))); K.nova(T, t, **pose('excited', 'arms_up', x=900, y=1720, s=0.70, look=(-0.6, -0.6)))

T_32 = [0.0]
def sh_billion(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    d = max(0.1, T_32[0] - t + u + 0.1); q = clamp(u/d); q = q*q*(1.6 - 0.6*q); yr = 31.7*q
    room(T, t, 'season', yr*0.45)
    plant(T, 905, 1660, q)
    P = pose('shock' if q > 0.9 else 'worried', 'hands_head' if q > 0.9 else 'rest', x=360, y=1690, s=1.05, look=(0.1, 0.7), o=0.4*abs(math.sin(t*10)))
    if q < 0.10: old_kiko(K, T, t, P, stub=True)
    else: old_kiko(K, T, t, P, L=20 + 560*((q - 0.10)/0.9))
    odo(T, 540, 590, fmt(1e9*q))
    if t >= T_32[0]: label(T.c, '32 YEARS!', 540, 330, 200, GOLD_, -0.03, back((t - T_32[0])/0.25, 1.9))
    else: label(T.c, f'YEAR {int(yr)}', 540, 330, 165, '#ffffff', -0.03)

def sh_bird(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    room(T, t, 'season', 14.2)
    P = pose('shock', 'arms_up', x=540, y=1960, s=1.75, look=(0.05, 1), jit=jitter(t, 7))
    old_kiko(K, T, t, P, L=470)
    bx, by = 555, 1480 - 14*abs(math.sin(t*8))
    T.shape(ellipse_pts(bx, 1560, 150, 62, 28), '#9a6a40', shadow='#74431f', lw=9)
    for i in range(7): T.stroke([(bx - 130 + i*36, 1535 + (i % 2)*20), (bx - 80 + i*34, 1580 - (i % 3)*14)], lw=7, col='#5f3618')
    bird(T, bx, by, 1.35, t)
    label(T.c, 'TWEET!', 840, 1290, 92, ICE, 0.12, back((u - 0.25)/0.2, 1.9))

T_ICE, T_32K = [0.0], [0.0]
def sh_ice(K, T, t, u):
    T.cx, T.cy, T.z = 540 - 30*math.sin(u*0.5), 960, 1.0 + 0.012*u; c = T.c
    g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, *hexc('#3f6fd0')[:3]); g.add_color_stop_rgb(1, *hexc('#e4f3ff')[:3]); c.set_source(g); c.paint()
    for (px, ph, pw) in ((120, 420, 360), (820, 520, 420), (470, 300, 300)):
        T.shape([(px - pw, 1330), (px, 1330 - ph), (px + pw, 1330)], '#8fb4e6', shadow='#6b93cf', lw=9); T.shape([(px - pw*0.3, 1330 - ph*0.7), (px, 1330 - ph), (px + pw*0.3, 1330 - ph*0.7), (px + pw*0.1, 1330 - ph*0.62), (px - pw*0.1, 1330 - ph*0.74)], '#ffffff', lw=7)
    T.shape([(-300, 1310)] + [(x, 1300 + 22*math.sin(x/130)) for x in range(-300, 1500, 40)] + [(1500, 2300), (-300, 2300)], '#f4faff', shadow='#cfe2f5', shade_dir=(0, -1), shade_w=0.02, lw=9)
    mammoth(T, 760 - 14*u, 1600, 0.92, t)
    P = pose('worried', 'rest', x=215, y=1700, s=0.78, look=(0.6, -0.4), o=0.4*abs(math.sin(t*9)), jit=jitter(t, 5))
    K.kiko(T, t, **P); Q = Pose(P)                           # caveman fur over the hoodie
    T.shape(Q([(-100, -180), (-84, -300), (-40, -385), (30, -340), (84, -300), (100, -180), (60, -205), (30, -170), (-10, -205), (-50, -168)]), '#b9783f', shadow='#8f5728', lw=8)
    for (fx, fy) in ((-45, -250), (25, -280), (50, -225)): T.shape(Q(ellipse_pts(fx, fy, 14, 11, 10)), '#6b3f1d', lw=0, line=False)
    snowfall(T, t)
    bubbles(T, t, 95, 1190, lambda i: ('1', '2', '3')[i], 0.12, 0.7, 92, 2)
    if t < T_32K[0]: odo(T, 540, 330, '1,000,000,000,000', 1000)
    else:
        label(c, '32,000 YEARS!', 540, 270, 142, GOLD_, -0.03, back((t - T_32K[0])/0.25, 1.8))
        if t >= T_ICE[0]: label(c, 'IN THE ICE AGE!', 540, 440, 100, '#ffffff', 0.02, back((t - T_ICE[0])/0.25, 1.7))

T_UH = [0.0]
def sh_lost(K, T, t, u):
    uh = t >= T_UH[0]; v = t - T_UH[0]
    T.cx, T.cy, T.z = 540 + (jitter(t, 18) if 0 < v < 0.3 else 0), 960, 1.0 + (0.06*ease(v/0.25) if uh else 0)
    room(T, t, 'season', 14.8)
    P = pose('shock' if uh else 'excited', 'hands_head' if uh else 'finger_up', x=540, y=1740, s=1.25, look=(0.2, -0.9) if not uh else (0, 0.1), jit=jitter(t, 8) if uh else 0)
    old_kiko(K, T, t, P, path=[(500, 1500), (330, 1640), (120, 1560), (110, 1360), (230, 1330)])
    odo(T, 540, 590, '900,000,001' if t >= K.at(6, 0.30) else '900,000,000')
    if uh:
        label(T.c, 'UH OH!', 540, 330, 210, RED, -0.05, back(v/0.2, 2.0))
        for i, (x, y, r) in enumerate(((190, 860, -0.25), (900, 830, 0.2), (960, 1100, 0.3), (130, 1080, -0.2))): label(T.c, '?', x, y + 14*math.sin(t*6 + i), 190, GOLD_, r, back((v - 0.1 - i*0.08)/0.2, 2))
    else: label(T.c, 'ALMOST THERE!', 540, 330, 130, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

PUNCH_BG = ('#ffb13d', '#8a1f5c')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.35, -0.9), blink=False)
PATH = [(715, 1690), (520, 1800), (290, 1730), (170, 1500), (270, 1290), (440, 1330), (430, 1480), (330, 1500)]
def punch_hero(T, t, x, y, k): odo(T, 540, 760, '900,000,001', 980)
def hero_beard(T, u, t):
    T.cx, T.cy, T.z = 540 + 6*math.sin(u*40)*math.exp(-u*3), 960, 1.0 + 0.03*min(u, 1.5)
    P = dict(PUNCH_KIKO, x=760, y=1900, s=1.0); beard(T, t, P, 0 + 10, PATH, o=0.85)
    bird(T, 215, 1245, 0.95, t); T.cx, T.cy, T.z = 540, 960, 1.0

def shots(K):
    P = dict(sub='STILL COUNTING?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T17[0] = K.at(1, 0.66); T_11[0] = K.at(2, 0.18); T_32[0] = K.at(3, 0.52)
    T_32K[0], T_ICE[0] = K.at(5, 0.24), K.at(5, 0.82); T_UH[0] = K.at(6, 0.56)
    def punch(t0):
        K.punch(t0, '1 BILLION', **P); t1, f = K.edl[-1]
        def g(T, t): f(T, t); hero_beard(T, t - t1, t)
        K.edl[-1] = (t1, g); return g
    punch(0.0)
    K.custom(K.L(1), sh_ladder, sfx='swoop')
    K.custom(K.L(2), sh_million, sfx='swoop')
    t_rec = K.at(2, 0.47); K.custom(t_rec, sh_record, sfx='chime')
    K.custom(K.E(2) + 0.12, sh_billion, sfx='whistle_up')
    K.custom(K.L(4), sh_bird, sfx='boing')
    K.custom(K.L(5), sh_ice, sfx='swoop')
    K.custom(K.L(6), sh_lost, sfx='swoop')
    K.sfx += [(K.S(1) + j, 'tick', 0.3) for j in range(3)] + [(T17[0], 'chime', 0.22), (T_11[0], 'chime', 0.22), (K.at(2, 0.86), 'pop2', 0.3),
              (T_32[0], 'chime4', 0.24), (K.S(4) + 0.3, 'squeak', 0.25), (T_32K[0], 'pop2', 0.3), (T_ICE[0], 'fwump', 0.35), (T_UH[0], 'nope', 0.3)]
    K.sfx += [(K.E(2) + 0.2 + 0.11*j, 'tick', 0.2) for j in range(16)]
    t_end = K.L(7); f2 = punch(t_end); t2 = t_end
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=952)
        poll_chip(T.c, 285, 1120, 'START AGAIN!', '#1f8a5a', back((u - 0.15)/0.3, 1.6)*out)
        poll_chip(T.c, 800, 1120, 'I QUIT!', '#d4253a', back((u - 0.7)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.15, 'pop', 0.22), (t_end + 0.7, 'pop', 0.22)]
    EXTRA_SFX[:] = [(T_32[0], S.impact(1.4), 0.25), (T_ICE[0], S.impact(1.4), 0.2)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1000, '#ffb13d', '#6a164e', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    odo(T, 540, 780, '900,000,001', 1000)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=760, y=1900, s=1.0)); hero_beard(T, 9.0, 0.3)
    big_text(c, 'COUNT TO', 540, 245, 170, max_w=1000)
    big_text(c, '1 BILLION?!', 540, 445, 200, hl=1, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 500, 1090, 178, 'HOW LONG?', '#ff3d4f', -0.12)
