# SPINE: a neat coil of Christmas lights tumbles in a box for 10 seconds, so its loose end weaves over and under the other
# loops and ties a knot by itself, so the fix is to stop the end moving (wrap on cardboard, tape the ends), then loop to the tangle.
"""EP73 - Why Do Christmas Lights ALWAYS Tangle? (Short, FORMATS.md WHY, everyday physics / knot maths, December)
Mandatory K.punch frame 0 ('TIES ITSELF?!' / 'IN 10 SECONDS!' + glowing tangled light ball) and a seamless loop (loop=True).
Topic family: EVERYDAY PHYSICS / KNOTS (first one). Yesterday: geology (deepest hole) + ice growth (icicle ripples);
today SHORT-A: animals (longest life). US prime-time slot, December holiday hook.
Experiment (one variable): LIVE STOPWATCH DEMO - the study's 10-second tumble is shown happening in a spinning box with an on-screen
stopwatch while the coil turns into a knot (show-it-happening), instead of a ladder.
Gate score: curiosity 5, relatable 5, visual 5, fact certainty 5, freshness 3 = 23/25.
Facts (checked 2026-12-19):
- Raymer & Smith 2007, PNAS 104(42):16432 (UC San Diego): a string dropped in a 30 cm (0.30 m) cubic box, box rotated at
  1 revolution per second for 10 s; 3,415 trials. 'Complex knots often form within seconds.' (PNAS abstract, PMC2034230)
- 'No knots were obtained for L < 0.46 m' (46 cm, ~1.5 ft) (PNAS; Physics Today 2007: 'That threshold was 46 cm').
- Knot probability rose quickly up to ~1.5 m, then saturated at about 50% (PNAS; Physics Today 'about 0.5').
- '120 different types, having minimum crossing numbers up to 11' (PNAS abstract; Live Science 'more than 120 types').
- Mechanism: the string tends to coil; knots start at one END, which weaves under and over adjacent parallel strands (PNAS model;
  Physics Today 'Knots nucleate at one end of a string', 'coil like a garden hose').
- Stiffer string knotted less (20% vs ~50%) (PNAS). Christmas lights: bulbs sticking out of the cord add friction and catch on each
  other, 'even worse than a regular piece of string' (Smith, Live Science). Fix: wrap lights around cardboard and tape down the ends
  (Raymer, Live Science: 'The ends are really what get a knot to form').
Not used: Live Science's '100% guaranteed' line (conflicts with the PNAS ~50% plateau)."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="I packed these lights perfectly last year!", cap="I packed these lights PERFECTLY last year!", gap=0.2),
    dict(who=N, text="Scientists tested this! They tumbled a string in a box over three thousand times.",
         cap="Scientists tested this! They tumbled a string in a box over 3,000 times.", gap=0.1),
    dict(who=N, text="After just ten seconds, about half had tied themselves in knots!",
         cap="After just 10 SECONDS, about HALF had tied themselves in KNOTS!", gap=0.15),
    dict(who=K_, text="All by themselves?!", cap="All by THEMSELVES?!", gap=0.1),
    dict(who=N, text="The cord curls up, and the loose end weaves over and under. Knot!",
         cap="The cord curls up, and the loose END weaves over and under. KNOT!", gap=0.15),
    dict(who=N, text="Shorter than forty six centimeters? Never knotted. Longer ones made a hundred and twenty kinds of knots!",
         cap="Shorter than 46 cm? Never knotted. Longer ones made 120 KINDS of knots!", gap=0.15),
    dict(who=N, text="And the bulbs stick out and snag, so lights tangle even worse.",
         cap="And the BULBS stick out and SNAG, so lights tangle even WORSE.", gap=0.15),
    dict(who=N, text="The fix? Wrap them on cardboard, and tape the ends down!", cap="The fix? Wrap them on CARDBOARD, and TAPE the ends down!", gap=0.3),
    dict(who=K_, text="So, team cardboard, or team chaos?", cap="So... team CARDBOARD or team CHAOS?", gap=1.0),
]
META = dict(
    id='ep73_lights_tangle', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Do Christmas Lights ALWAYS Tangle? \U0001F300 #Swirlverse",
    description=("Why do Christmas lights always get tangled? \U0001F384 You pack them neatly, and next year they're one giant knot!\n"
                 "• Scientists at UC San Diego tumbled a string in a 30 cm (1 ft) box more than 3,400 times\n"
                 "• After just 10 seconds of tumbling, about HALF of the longer strings had knotted themselves\n"
                 "• The cord curls into loops, and the loose END weaves over and under them: that's a knot\n"
                 "• Strings shorter than 46 cm (about 1.5 ft) never knotted; longer ones made 120 different kinds of knots\n"
                 "• Christmas lights are even worse: the bulbs stick out and snag on each other\n"
                 "• The fix: wrap your lights around a piece of cardboard and tape the ends down\n"
                 "Team cardboard or team chaos? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: Raymer & Smith 2007, PNAS ('Spontaneous knotting of an agitated string'); Physics Today 2007; Live Science.\n\n"
                 "#shorts #science #christmas #christmaslights #physics #swirlverse"),
    tags=['why do christmas lights tangle', 'christmas lights tangled', 'why do cords get tangled', 'why do things tangle',
          'knot science', 'spontaneous knotting', 'christmas science', 'christmas lights', 'physics shorts', 'science facts',
          'fun facts', 'science shorts', 'swirlverse'],
    topic="why christmas lights always tangle / spontaneous knotting (string tumbled in a 30 cm box at 1 rev/s for 10 s, 3,415 trials; ~50% knot above ~1.5 m; none under 46 cm; 120 knot types up to 11 crossings; knots start at the loose end weaving over/under coiled strands - Raymer & Smith 2007 PNAS, Physics Today 2007; bulbs snag + cardboard/tape-the-ends fix - Live Science)",
    category='everyday physics / knots (Christmas)',
    hook="K.punch 'TIES ITSELF?!' / 'IN 10 SECONDS!' + glowing tangled light ball at frame 0 -> Kiko opens the storage box, tangle springs out -> spinning lab box, 3,415 TESTS, live 0-10 s stopwatch while a neat coil turns into a knot, KNOTTED! ~50% -> Kiko BY THEMSELVES?! -> board: the END weaves OVER, UNDER, OVER = KNOT -> 46 CM never vs 120 KINDS grid -> bulbs SNAG -> cardboard wrap + tape the ends -> punch frame rebuilt with CARDBOARD / CHAOS chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, PINK = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff4fa3'
CORD, CORD_S = '#1f6b3a', '#124726'
BULBS = ['#ff3d4f', '#ffd43b', '#4fd8ff', '#7dff6a', '#ff7fd0']
BOX, BOX_S = '#d9a45e', '#b07a3a'

# ------------------------------------------------------------------ geometry helpers
def walk(pts, step):
    """arc-length samples along a polyline: list of (x, y, tx, ty)"""
    out = []; acc = 0.0; nxt = 0.0
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        d = math.hypot(x1 - x0, y1 - y0)
        if d < 1e-6: continue
        while nxt <= acc + d:
            f = (nxt - acc)/d; out.append((x0 + (x1 - x0)*f, y0 + (y1 - y0)*f, (x1 - x0)/d, (y1 - y0)/d)); nxt += step
        acc += d
    return out

def rell(x, y, rx, ry, ang, n=18):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(x + rx*math.cos(a)*ca - ry*math.sin(a)*sa, y + rx*math.cos(a)*sa + ry*math.sin(a)*ca) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]

S_PAR = np.linspace(0, 2*math.pi*0.92, 300)
def tangle_xy(cx, cy, R, seed=1, sq=1.0):
    rng = np.random.default_rng(seed); x = np.zeros_like(S_PAR); y = np.zeros_like(S_PAR)
    for k, a in zip((1, 2, 3, 4, 5, 7), (1.0, 0.8, 0.6, 0.45, 0.3, 0.2)):
        p1, p2 = rng.uniform(0, 2*math.pi, 2)
        x += a*np.cos(k*S_PAR + p1); y += a*np.sin(k*S_PAR + p2)
    m = max(np.abs(x).max(), np.abs(y).max())
    return cx + R*x/m, cy + R*sq*y/m

def coil_xy(cx, cy, R):
    s = S_PAR/S_PAR[-1]
    return cx + R*0.85*np.cos(3*2*math.pi*s*0.97 + 0.4) + R*0.25*(s - 0.5), cy + R*0.42*np.sin(3*2*math.pi*s*0.97 + 0.4) + R*0.75*(s - 0.5)

def morph(cx, cy, R, m, seed=1, rot=0.0):
    ax, ay = coil_xy(cx, cy, R); bx, by = tangle_xy(cx, cy, R*0.92, seed)
    x = ax + (bx - ax)*m; y = ay + (by - ay)*m
    if rot:
        ca, sa = math.cos(rot), math.sin(rot); dx, dy = x - cx, y - cy; x, y = cx + dx*ca - dy*sa, cy + dx*sa + dy*ca
    return list(zip(x.tolist(), y.tolist()))

def plug(T, x, y, ang, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def Q(a, b): return (x + s*(a*ca - b*sa), y + s*(a*sa + b*ca))
    T.shape([Q(0, -22), Q(54, -26), Q(54, 26), Q(0, 22)], '#f2f2f2', shadow='#c8c8d0', lw=6)
    for b in (-12, 12): T.stroke([Q(54, b), Q(80, b)], lw=8*s, col='#c9a227')

def lights(T, pts, t, lw=14, bs=1.0, step=62, on=True, ph=0, plug_end=True):
    T.stroke(pts, lw=lw + 8, col='#0e2a18'); T.stroke(pts, lw=lw, col=CORD)
    for i, (x, y, tx, ty) in enumerate(walk(pts, step*bs)):
        if i == 0: continue
        side = 1 if i % 2 else -1; nx, ny = -ty*side, tx*side
        col = BULBS[(i + ph) % len(BULBS)]
        bx, by = x + nx*30*bs, y + ny*30*bs; ang = math.atan2(ny, nx)
        if on:
            tw = 0.75 + 0.25*math.sin(t*5 + i*1.7)
            T.glow(bx + nx*6*bs, by + ny*6*bs, 26*bs*tw, col, ((1.8, 0.10), (1.35, 0.16)))
        T.shape(rell(x + nx*10*bs, y + ny*10*bs, 12*bs, 11*bs, ang, 10), CORD_S, lw=5)
        T.shape(rell(bx, by, 24*bs, 15*bs, ang), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(1, 0.4), shade_w=0.3, lw=5)
    if plug_end and len(pts) > 2:
        (x0, y0), (x1, y1) = pts[1], pts[0]; plug(T, x1, y1, math.atan2(y1 - y0, x1 - x0), 0.9*bs)

def grad(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def cbox(T, x, y, w, h, open_k=1.0):
    """open cardboard storage box (front face + two flaps)"""
    T.shape(rect(x - w/2, y - h, w, h), BOX, shadow=BOX_S, shade_dir=(1, 0.2), shade_w=0.25, lw=9)
    T.stroke([(x - w*0.32, y - h*0.55), (x + w*0.32, y - h*0.55)], lw=6, col=BOX_S)
    label(T.c, 'LIGHTS', T.xf((x, y - h*0.35))[0], T.xf((x, y - h*0.35))[1], 70*T.z, '#ffffff', -0.03, 1.0)
    a = 1.2*open_k
    T.shape([(x - w/2, y - h), (x - w/2 - 150*math.sin(a), y - h - 150*math.cos(a)), (x - w/2 - 150*math.sin(a) + 20, y - h - 150*math.cos(a) + 10), (x - w/2 + 30, y - h)], BOX, shadow=BOX_S, lw=8)
    T.shape([(x + w/2, y - h), (x + w/2 + 150*math.sin(a), y - h - 150*math.cos(a)), (x + w/2 + 150*math.sin(a) - 20, y - h - 150*math.cos(a) + 10), (x + w/2 - 30, y - h)], BOX, shadow=BOX_S, lw=8)

def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z

def stopwatch(c, x, y, r, sec, k=1.0):
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.arc(0, -r - 22, 22, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    c.arc(0, 0, r, 0, 2*math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke()
    c.move_to(0, 0); c.arc(0, 0, r - 14, -math.pi/2, -math.pi/2 + 2*math.pi*min(sec, 10)/10); c.close_path()
    c.set_source_rgba(*hexc(PINK, 0.85)); c.fill()
    a = -math.pi/2 + 2*math.pi*(sec % 1)
    c.move_to(0, 0); c.line_to((r - 22)*math.cos(a), (r - 22)*math.sin(a)); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke()
    c.restore()
    label(c, f'{min(sec, 10.0):.1f} SEC', x, y + (r + 70)*k, 84*k, '#ffffff', 0, 1.0)

# ------------------------------------------------------------------ shots
def sh_open(K, T, t, u):
    """line 0: Kiko opens last year's box, the tangle springs out"""
    T.cx, T.cy, T.z = 540, 1050, 1.05 + 0.02*u
    K.world(T, t, False)
    pop = back((u - 0.25)/0.35, 1.8)
    cbox(T, 600, 1500, 520, 330, clamp(u/0.2))
    if pop > 0.01:
        lights(T, morph(620, 1150 - 120*pop, 230*pop + 1, 1.0, seed=4, rot=0.2*math.sin(t*3)), t, bs=max(0.3, pop))
    K.kiko(T, t, **pose('shock' if u > 0.4 else 'happy', 'hands_head' if u > 0.4 else 'arms_up', x=200, y=1640, s=0.85, look=(0.8, -0.4)))
    home(T); c = T.c
    if u > 0.35: label(c, 'TANGLED AGAIN?!', 540, 300, 120, GOLD_, -0.04, back((u - 0.35)/0.25, 1.7))
    else: label(c, 'PACKED PERFECTLY...', 540, 300, 95, '#ffffff', -0.02, back((u + 0.02)/0.22, 1.5))

T_TIMER = [0.0, 1.0]
def sh_lab(K, T, t, u):
    """lines 1-2: the PNAS test: a string in a 30 cm box spun at 1 rev/s; live stopwatch while the coil knots itself"""
    home(T); c = T.c; grad(c, '#2a2f6e', '#6a3f9a')
    for k in range(9): T.stroke([(-50, 200 + 220*k), (1150, 200 + 220*k)], lw=3, col='#3e4a8f')
    t0, t1 = T_TIMER; sec = 10*clamp((t - t0)/(t1 - t0))
    spin = 2*math.pi*(1.0*sec) if t >= t0 else 0.25*math.sin(t*2)
    m = ease(sec/9.0)
    cx, cy, side = 540, 1020, 600
    ca, sa = math.cos(spin), math.sin(spin)
    sqp = [(cx + a*ca - b*sa, cy + a*sa + b*ca) for a, b in ((-side/2, -side/2), (side/2, -side/2), (side/2, side/2), (-side/2, side/2))]
    T.shape(sqp, '#cfe8ff', shadow='#9cc4ea', lw=12, alpha=0.35)
    lights(T, morph(cx, cy, 225, m, seed=7, rot=spin), t, bs=0.75, step=60, on=True)
    T.stroke(sqp + [sqp[0]], lw=12, col='#ffffff', alpha=0.9)
    # spin arrows
    for j in range(2):
        a0 = spin*0 + t*2.4 + j*math.pi
        T.stroke([(cx + 420*math.cos(a), cy + 420*math.sin(a)) for a in np.linspace(a0, a0 + 0.9, 12)], lw=12, col=GOLD_)
    if t < t0:
        n = int(3415*ease((u - 0.3)/2.2))
        label(c, f'{n:,} TESTS', 540, 260, 130, GOLD_, -0.03, back((u + 0.02)/0.22, 1.6))
        label(c, '30 CM BOX = 1 FT', 540, 1440, 70, '#ffffff', 0.02, back((u - 0.6)/0.25, 1.5))
    else:
        stopwatch(c, 540, 250, 95, sec, 1.0)
        label(c, 'FAST-FORWARD', 900, 120, 44, '#c9b8ff', 0.05, 1.0)
        if sec >= 10:
            v = t - t1
            label(c, 'KNOTTED!', 540, 1450, 170, PINK, -0.05, back(v/0.22, 1.9))
            label(c, 'ABOUT 1 IN 2!', 540, 1610, 80, GOLD_, 0.03, back((v - 0.3)/0.22, 1.6))

def sh_self(K, T, t, u):
    """line 3: Kiko reacts holding nothing, the tangle hangs in front"""
    T.cx, T.cy, T.z = 420, 1180, 1.6 + 0.04*u
    K.world(T, t, False)
    K.kiko(T, t, **pose('shock', 'hands_head', x=270, y=1600, s=0.92, look=(0.7, -0.3), jit=jitter(t, 6)))
    home(T)
    lights(T, morph(760, 1050, 210, 1.0, seed=4, rot=0.15*math.sin(t*4)), t, bs=0.8)
    for i in range(3):
        label(T.c, '?!', 600 + 160*i, 360 + 40*math.sin(t*5 + i), 140, (GOLD_, PINK, ICE)[i], 0.15*math.sin(t*3 + i), back((u - 0.1*i)/0.22, 1.8))

def sh_weave(K, T, t, u):
    """line 4: three coiled strands + the loose end weaving OVER, UNDER, OVER = KNOT"""
    home(T); board(T, t); c = T.c
    ys = (760, 1000, 1240)
    strands = [[(x, y + 26*math.sin(x/120 + i)) for x in range(-40, 1130, 30)] for i, y in enumerate(ys)]
    q = ease((u - 0.6)/2.6)                       # the end travels top -> bottom
    path = [(540 + 120*math.sin(s*7.0), 560 + 790*s) for s in np.linspace(0, 1, 80)]
    n = max(2, int(len(path)*q))
    for i, sp in enumerate(strands): T.stroke(sp, lw=34, col='#0e2a18'); T.stroke(sp, lw=24, col=CORD)
    seg = path[:n]
    T.stroke(seg, lw=34, col='#0e2a18'); T.stroke(seg, lw=24, col='#2f9e5a')
    # re-draw the middle strand over the end where it goes UNDER
    if q > 0.3:
        T.stroke(strands[1][13:24], lw=48, col='#2a1f4a'); T.stroke(strands[1][13:24], lw=34, col='#0e2a18'); T.stroke(strands[1][13:24], lw=24, col=CORD)
    hx, hy = seg[-1]; (px, py) = seg[-2]
    plug(T, hx, hy, math.atan2(hy - py, hx - px), 1.3)
    label(c, 'THE LOOSE END', 540, 300, 110, GOLD_, -0.03, back((u + 0.02)/0.22, 1.6))
    for i, (w, col) in enumerate((('OVER', ICE), ('UNDER', PINK), ('OVER', ICE))):
        yv = ys[i]; reached = 560 + 790*q > yv + 30
        if reached: label(c, w, 880 if i % 2 == 0 else 200, yv - 70, 80, col, 0.04*(1 - 2*(i % 2)), back((u - 0.6 - 2.6*((yv - 560 + 30)/790))/0.22, 1.7))
    if q >= 1: label(c, 'KNOT!', 540, 1580, 180, '#ffffff', -0.05, back((u - 3.25)/0.22, 1.9))

def sh_length(K, T, t, u):
    """line 5: 46 cm never knotted vs longer strings: 120 kinds of knots"""
    home(T); board(T, t); c = T.c; v = t - K.S(5)
    split = K.at(5, 0.52)
    if t < split:
        L = 380
        lights(T, [(540 - L/2 + x, 900 + 18*math.sin(x/40 + t*3)) for x in np.linspace(0, L, 30)], t, bs=0.9, step=70)
        c.set_source_rgba(1, 0.83, 0.23, 0.95); c.rectangle(540 - L/2, 1040, L, 50); c.fill()
        for i in range(0, 47, 5):
            xx = 540 - L/2 + L*i/46; c.move_to(xx, 1040); c.line_to(xx, 1070); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
        label(c, '46 CM = 1.5 FT', 540, 1160, 80, GOLD_, 0.02, back((v - 0.2)/0.25, 1.6))
        label(c, 'SHORT STRING', 540, 300, 110, '#ffffff', -0.03, back((v + 0.02)/0.22, 1.6))
        label(c, 'NEVER KNOTTED', 540, 1380, 110, ICE, -0.04, back((v - 1.4)/0.22, 1.8))
    else:
        w = t - split
        label(c, '120 KINDS', 540, 290, 170, PINK, -0.04, back((w + 0.02)/0.22, 1.8))
        label(c, 'OF KNOTS!', 540, 450, 120, '#ffffff', 0.03, back((w - 0.15)/0.22, 1.7))
        for i in range(6):
            gx, gy = 260 + 280*(i % 3) + 280*0, 760 + 380*(i//3)
            gx = (270, 540, 810)[i % 3]
            k = back((w - 0.15*i)/0.3, 1.6)
            if k > 0.05:
                lights(T, morph(gx, gy, 115*k, 1.0, seed=11 + i, rot=0.3*math.sin(t*2 + i)), t, lw=9, bs=0.45*k + 0.05, step=70, plug_end=False)

def sh_snag(K, T, t, u):
    """line 6: two cords slide past each other and the bulbs hook: SNAG"""
    T.cx, T.cy, T.z = 540, 960, 1.0; c = T.c; grad(c, '#1b2a5e', '#3d2a6e')
    slide = 260*ease(u/1.2)
    top = [(x - 120 + slide, 905) for x in np.linspace(-200, 1300, 40)]
    bot = [(x + 120 - slide, 1000) for x in np.linspace(-200, 1300, 40)]
    lights(T, top, t, bs=1.5, step=150, ph=1, plug_end=False)
    lights(T, bot, t, bs=1.5, step=150, ph=3, plug_end=False)
    label(c, 'BULBS STICK OUT', 540, 300, 105, GOLD_, -0.03, back((u + 0.02)/0.22, 1.6))
    if u > 1.2:
        k = back((u - 1.2)/0.22, 2.0)
        T.glow(540, 952, 70*k, '#ffffff'); T.shape(star(540, 952, 110*k, 50*k, 8, 0.2), GOLD_, lw=6, alpha=0.85)
        label(c, 'SNAG!', 540, 1400, 230, RED, -0.06 + 0.03*math.sin(u*30)*math.exp(-(u - 1.2)*5), k)

def card(T, x, y, w, h):
    T.shape(rect(x - w/2, y - h/2, w, h), BOX, shadow=BOX_S, shade_dir=(1, 0.3), shade_w=0.2, lw=9)
    for k in range(3): T.stroke([(x - w/2 + 20, y - h/2 + 60 + k*h/3), (x + w/2 - 20, y - h/2 + 60 + k*h/3)], lw=3, col=BOX_S, alpha=0.5)

def sh_fix(K, T, t, u):
    """line 7: lights wrapped round a cardboard sheet, both ends taped down"""
    home(T); c = T.c; grad(c, '#7fd0ff', '#3a8fd8')
    x0, y0, w, h = 470, 1000, 560, 760
    card(T, x0, y0, w, h)
    rows = 8; wr = ease((u - 0.3)/2.0)
    zig = []
    for r in range(rows + 1):
        yy = y0 - h/2 + 60 + r*(h - 120)/rows
        a, b = (x0 - w/2 - 20, x0 + w/2 + 20) if r % 2 == 0 else (x0 + w/2 + 20, x0 - w/2 - 20)
        zig += [(a + (b - a)*f, yy + 10*f) for f in np.linspace(0, 1, 10)]
    n = max(3, int(len(zig)*wr))
    lights(T, zig[:n], t, bs=0.7, step=58, plug_end=True)
    if wr >= 1:
        for (tx, ty, k0) in ((x0 - w/2 - 10, zig[0][1], 0.0), (zig[-1][0], zig[-1][1], 0.35)):
            k = back((u - 2.4 - k0)/0.2, 1.6)
            if k > 0.05: T.shape(rell(tx, ty, 80*k, 34*k, -0.5), '#fff3a0', shadow='#e0c860', lw=7, alpha=0.95)
        label(c, 'TAPE THE ENDS!', 470, 1560, 100, GOLD_, 0.03, back((u - 2.5)/0.22, 1.7))
    label(c, 'THE FIX', 540, 300, 160, '#ffffff', -0.04, back((u + 0.02)/0.22, 1.7))
    K.nova(T, t, **pose('proud', 'finger_up', x=950, y=1720, s=0.55, look=(-0.6, -0.4)))

PUNCH_BG = ('#ff8a3d', '#3a0f4a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    lights(T, morph(400, 1040, 340, 1.0, seed=4, rot=0.0), 0.3, bs=1.2, step=64)   # fixed t: frame 0 == last frame

def shots(K):
    P = dict(sub='IN 10 SECONDS!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_TIMER[0], T_TIMER[1] = K.S(2) + 0.1, K.E(2) - 0.2
    K.punch(0.0, 'TIES ITSELF?!', **P)
    K.custom(1.3, sh_open, sfx='swoop')
    K.custom(K.L(1), sh_lab, sfx='swoop')
    K.custom(K.L(3), sh_self, sfx='boing')
    K.custom(K.L(4), sh_weave, sfx='swoop')
    K.custom(K.L(5), sh_length, sfx='swoop')
    K.custom(K.L(6), sh_snag, sfx='swoop')
    K.custom(K.L(7), sh_fix, sfx='whistle_up')
    sp = K.at(5, 0.52)
    K.sfx += [(K.S(1) + 0.3 + 0.25*j, 'tick', 0.18) for j in range(8)]
    K.sfx += [(T_TIMER[0] + 0.3*j, 'tick', 0.26) for j in range(int((T_TIMER[1] - T_TIMER[0])/0.3))]
    K.sfx += [(T_TIMER[1], 'chime4', 0.26), (K.S(4) + 3.3, 'pop2', 0.3), (K.S(5) + 1.4, 'pop2', 0.26), (sp, 'chime', 0.22),
              (K.S(6) + 1.2, 'boing', 0.24), (K.S(7) + 2.4, 'pop', 0.22), (K.S(7) + 2.75, 'pop', 0.22)]
    K.sfx += [(sp + 0.15*i, 'bloop', 0.14) for i in range(6)]
    t_end = K.L(8); K.punch(t_end, 'TIES ITSELF?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1140)
        poll_chip(T.c, 290, 640, 'CARDBOARD', '#c98a3a', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 800, 640, 'CHAOS', '#ff4fa3', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]
    EXTRA_SFX[:] = [(T_TIMER[0], S.whoosh(T_TIMER[1] - T_TIMER[0], 200, 900, 2)*0.5, 0.12)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff8a3d', '#3a0f4a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    lights(T, morph(420, 1080, 330, 1.0, seed=4), 0.3, bs=1.1)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=880, y=1990, s=0.85))
    big_text(c, 'TIES ITSELF', 540, 250, 165, max_w=1000)
    big_text(c, 'IN 10 SEC?!', 540, 450, 190, hl=1, hl_col=GOLD_, max_w=1010)
    arrow(c, 860, 760, 680, 880)
