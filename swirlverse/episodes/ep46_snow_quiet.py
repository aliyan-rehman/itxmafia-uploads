# SPINE: a loud sound wave rolls over fresh fluffy snow, dives into the tiny air gaps between the crystals and bounces
# around until it fades, so the whole street goes quiet; but once the snow freezes hard and icy, the wave bounces back out.
"""EP46 - Why Is It So QUIET After It Snows? (Short, WHY format)
Format: WHY (everyday winter mystery, sound / acoustics). Mandatory K.punch frame-0 hook ('SNOW EATS SOUND!' + a sound
wave being swallowed by a snow bank + shocked Kiko, fully visible at 0.0 s) and a seamless loop (last frame = frame 0).
Topic family: sound / everyday physics (winter). Yesterday's / today's earlier Shorts were animals (penguin feet) and
space (Earth rings), so this is a different family. December + US audience (47.6% US, first big snows) = seasonal.
Experiment (one variable): a real MUSIC DROP (near-silence) while the wave fades inside the snow, so the viewer HEARS the
hush. Compare likes/views and the 31-71% retention with Mint / Penguin / Rings.
Gate score: curiosity 4 (everyone noticed it, few know why), relatable 5 (snow days in the US/UK), visual 4 (wave rings
swallowed by snow, zig-zag inside the air gaps, ice bouncing it back), fact certainty 4 (acoustics professors quoted by
several outlets agree), freshness 3 (some explainers exist; our in-the-gaps animation + icy flip + music drop) = 20/25.
Facts (checked, 2+ sources each):
- Fresh snow is porous and absorbs sound like the foams/fibres used in cars and buildings: LPM 2016 (David Herrin, Univ. of
  Kentucky: 'comparable to many of the foams and fibers'), AccuWeather (Herrin: 'porous materials such as fibers and foams'),
  CBC Quirks & Quarks (Corjan Buma, Univ. of Alberta lab: like acoustic treatment on arena / gym walls).
- Absorption coefficient of fresh snow ~0.5-0.9 (more than half the sound that hits it; thick fresh snow ~0.9): AccuWeather
  ('in between 0.5 to 0.9'), Fox Weather / LPM (~0.6), CBC ('about zero point nine' for a thick fresh blanket).
- A couple / few inches is needed for a noticeable effect: AccuWeather ('usually it takes a couple of inches'), Forest
  Preserve District of Will County ('a few inches of snow is needed').
- When snow melts and refreezes hard/icy it reflects sound, so sounds travel farther and clearer: AccuWeather (citing NSIDC),
  LPM, Fox Weather ('do a 180 from absorptive to reflective'), Will County (citing Michigan State Univ. Extension).
Sources: AccuWeather, Louisville Public Media (WFPL), Fox Weather, CBC Quirks & Quarks, Forest Preserve District of Will County.
No real people, no brands. Generic cartoon houses, lamp post and studio foam (our own drawings)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why is it so quiet after it snows?", cap="Why is it so QUIET after it SNOWS?", gap=0.1),
    dict(who=N, text="Because fresh snow eats sound! It soaks up more than half the sound that hits it.",
         cap="Because fresh snow EATS sound! It soaks up MORE THAN HALF the sound that hits it!", gap=0.12),
    dict(who=N, text="Snow is full of tiny air gaps. Sound dives in, bounces around, and fades away.",
         cap="Snow is full of TINY AIR GAPS. Sound dives in... bounces around... and FADES away.", gap=0.25),
    dict(who=K_, text="Like the foam in a music studio?", cap="Like the FOAM in a music studio?", gap=0.1),
    dict(who=N, text="Exactly! Thick fresh snow can soak up ninety percent. A couple of inches can hush a whole street.",
         cap="EXACTLY! Thick fresh snow can soak up 90%! A couple of INCHES can hush a whole street.", gap=0.12),
    dict(who=N, text="But when snow melts and freezes hard, it flips! Icy snow bounces sound back, so noises travel farther.",
         cap="But when snow melts and freezes HARD, it FLIPS! ICY snow bounces sound BACK... so noises travel FARTHER!", gap=0.12),
    dict(who=K_, text="Fluffy snow or icy snow? Comment below, and send this to someone who loves snow days!",
         cap="FLUFFY snow or ICY snow? Comment below... and send this to someone who loves SNOW DAYS!", gap=1.3),
]
META = dict(
    id='ep46_snow_quiet', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Is It So QUIET After It Snows? \U0001F300 #Swirlverse",
    description=("Why is it so quiet after it snows? ❄️ Because fresh snow EATS sound! Fluffy snow is full of tiny air "
                 "gaps, so sound waves dive in, bounce around and fade away, just like the foam on a music studio wall. "
                 "Acoustics experts measure fresh snow soaking up more than half the sound that hits it, and a thick fresh "
                 "blanket up to about 90%. A couple of inches (about 5 cm) is enough to hush a street.\n"
                 "But when snow melts and refreezes into a hard, icy crust, it flips: ice bounces sound back, so noises "
                 "travel farther and sound clearer.\n"
                 "Team FLUFFY snow or team ICY snow? Comment below \U0001F447\n\n"
                 "Sources: AccuWeather (Prof. David Herrin, University of Kentucky), Louisville Public Media, Fox Weather, "
                 "CBC Quirks & Quarks, Forest Preserve District of Will County.\n\n"
                 "#shorts #science #snow #winter #funfacts #swirlverse"),
    tags=['why is it so quiet after it snows', 'why is it quiet when it snows', 'snow absorbs sound', 'snow science',
          'winter science', 'sound waves', 'acoustics', 'snow day', 'why facts', 'science facts', 'science shorts',
          'christmas science', 'physics', 'swirlverse', 'animation'],
    topic="why is it so quiet after it snows / snow absorbs sound (fresh snow is porous like acoustic foam, absorption ~0.5-0.9 - AccuWeather/Herrin Univ. of Kentucky, LPM, Fox Weather, CBC Quirks & Quarks; a couple of inches needed; melted + refrozen icy snow reflects sound so noises travel farther - NSIDC via AccuWeather, LPM, MSU Extension via Will County)",
    category='sound / everyday physics (winter)',
    hook="K.punch SNOW EATS SOUND! + sound rings swallowed by a snow bank + shocked Kiko at frame 0 -> quiet snowy street, Kiko whispers (SO QUIET?!) -> Kiko shouts HEY!, rings roll out and sink into the snow (MORE THAN HALF GONE) -> board: snow cross-section, a sound zig-zag bounces between crystals and fades (TINY AIR GAPS / GONE) with a music drop -> split: studio foam vs snow (SAME TRICK!) -> street with a 2 IN / 5 cm ruler, UP TO 90%! -> snow turns to shiny ice, rings bounce back and fly far (ICY = BOUNCE!) -> punch frame rebuilt with FLUFFY SNOW / ICY SNOW chips (loop=True, last frame = frame 0)",
)
DROPS = []   # filled in shots(K) once the line timing is known

SNOW, SNOW2 = '#ffffff', '#cfe6f7'
ICE, ICE2 = '#bfe8ff', '#7cc6ee'
WAVE = '#ffd43b'
NIGHT = ('#1b2a5e', '#6f8fd0')
FOAM, FOAM2 = '#4a5378', '#2f3654'

# ------------------------------------------------------------------ props
def snowfall(T, t, n=22, seed=0, x0=-40, w=1160):
    for i in range(n):
        r = ((i*7919 + seed) % 997)/997.0; q = ((i*104729 + seed) % 991)/991.0
        T.dot(x0 + w*r, (q*2000 + tq(t)*80*(0.6 + r)) % 2000 - 40, 5 + 7*r, '#ffffff')

def house(T, x, y, w, h, col, roof_snow=True, lit=True):
    T.shape(rect(x, y - h, w, h), col, shadow=mixc(col, '#000000', 0.3), shade_dir=(1, 0.2), shade_w=0.25, lw=7)
    T.shape([(x - 30, y - h), (x + w/2, y - h - w*0.45), (x + w + 30, y - h)], '#6b3b4a', lw=7)
    if roof_snow:
        T.shape([(x - 40, y - h + 4), (x + w/2, y - h - w*0.45 - 14), (x + w + 40, y - h + 4), (x + w + 20, y - h + 26),
                 (x + w/2, y - h - w*0.45 + 16), (x - 20, y - h + 26)], SNOW, shadow=SNOW2, lw=6)
    for i in range(2):
        wx = x + w*0.18 + i*w*0.42
        T.shape(rect(wx, y - h*0.72, w*0.24, h*0.26), '#ffe58a' if lit else '#3a4a7a', lw=6)

def lamp(T, x, y, h=640):
    T.stroke([(x, y), (x, y - h)], lw=16, col='#2a2c3d')
    T.glow(x + 50, y - h + 20, 70, '#fff2a8', rings=((2.0, 0.08), (1.4, 0.14)))
    T.shape(rect(x - 10, y - h - 10, 120, 50), '#2a2c3d', lw=5)
    T.shape(ellipse_pts(x + 50, y - h + 50, 40, 18), '#fff2a8', lw=5)

def street(T, t, floor=1640, icy=0.0, depth=1.0):
    """night snowy street: gradient sky, houses with lit windows, lamp, fluffy snow ground (icy>0 -> shiny ice crust)"""
    for i, col in enumerate(bands(*NIGHT)):
        T.flat(rect(-1500, -1500 + i*560, 4200, 580), col)
    house(T, -60, floor - 240, 330, 380, '#c96a5a')
    house(T, 380, floor - 260, 300, 330, '#5a8fc9')
    house(T, 780, floor - 240, 360, 400, '#8fae5a')
    lamp(T, 700, floor - 60, 760)
    gcol = mixc(SNOW, ICE, icy); g2 = mixc(SNOW2, ICE2, icy)
    top = floor - 300*depth
    pts = [(-1500, top + 40)] + [(x, top + 40 - (1 - icy)*(26*math.sin(x/90) + 14*math.sin(x/37))) for x in range(-1500, 2700, 30)] + \
          [(2700, 4000), (-1500, 4000)]
    T.shape(pts, gcol, shadow=g2, shade_dir=(0, 1), shade_w=0.45, lw=7)
    if icy > 0:
        for i in range(7):   # shine streaks on the ice crust
            x = -40 + i*170
            T.stroke([(x, top + 110 + 30*(i % 2)), (x + 110, top + 95 + 30*(i % 2))], lw=9, col='#ffffff', alpha=icy)

def rings(T, t, x, y, n=4, speed=420.0, rmax=900.0, a0=-2.6, a1=0.5, col=WAVE, fade=0.0, lw=16, start=0.0):
    """expanding sound arcs from (x, y). fade>0: arcs lose strength fast (eaten by snow)."""
    if t < start: return
    for i in range(n):
        r = ((t - start)*speed + i*rmax/n) % rmax
        if r < 30: continue
        life = r/rmax
        a = (1 - life)*(1 - fade*min(1, life*1.2))
        if a <= 0.03: continue
        T.stroke(ellipse_pts(x, y, r, r*0.9, 28, a0, a1), lw=lw*(1 - 0.5*life*fade), col=col, alpha=a)

def sink_dots(T, t, x0, x1, y, k=1.0, col=WAVE, seed=0):
    """little sound blobs sinking into the snow surface and vanishing"""
    if k <= 0: return
    for i in range(9):
        ph = (t*0.9 + i*0.29 + seed) % 1.0
        xx = x0 + (x1 - x0)*((i*0.37 + seed) % 1.0)
        T.dot(xx, y - 40 + 120*ph, 14*(1 - ph)*k, col)

def crystal(T, cx, cy, s, col='#ffffff', lw=9, alpha=1.0, rot=0.0):
    for j in range(3):
        b = j*math.pi/3 + rot
        T.stroke([(cx - s*math.cos(b), cy - s*math.sin(b)), (cx + s*math.cos(b), cy + s*math.sin(b))], lw=lw, col=col, alpha=alpha)
        for sgn in (-1, 1):
            ex, ey = cx + sgn*s*0.6*math.cos(b), cy + sgn*s*0.6*math.sin(b)
            for d in (-0.6, 0.6):
                T.stroke([(ex, ey), (ex + sgn*s*0.28*math.cos(b + d*sgn), ey + sgn*s*0.28*math.sin(b + d*sgn))], lw=lw*0.7, col=col, alpha=alpha)

def foam_panel(T, x, y, w, h):
    T.shape(rect(x, y, w, h), FOAM2, lw=7)
    n = 5
    for i in range(n):
        for j in range(4):
            cx = x + w*(i + 0.5)/n; cy = y + h*(j + 0.5)/4
            T.shape([(cx - w/(2*n) + 6, cy + h/8 - 6), (cx, cy - h/8 + 6), (cx + w/(2*n) - 6, cy + h/8 - 6)], FOAM, shadow=FOAM2, lw=5)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#8fd0ff', '#0f2350')

def snow_hero(T, t, x, y, k):
    """punch hero: a big snow bank (left/bottom) swallowing loud yellow sound rings coming from the top left"""
    snowfall(T, t, 16, 3)
    T.shape([(-120, 1250), (120, 1120), (420, 1150), (640, 1230), (700, 1500), (-120, 1500)], SNOW, shadow=SNOW2, shade_dir=(0, 1), shade_w=0.4, lw=9)
    for i in range(4):   # rings dive into the bank, each one weaker
        r = 170 + i*130
        T.stroke(ellipse_pts(300, 1150, r, r*0.62, 32, math.pi + 0.2, 2*math.pi - 0.2), lw=34 - 6*i, col=WAVE, alpha=1.0 - 0.2*i)
    for i in range(6):
        T.dot(140 + i*80, 1235 + 30*(i % 2), 13 - i, WAVE)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.5, 0.1))

def sh_quiet(K, T, t, u):
    """quiet snowy street at night, snow falling. Kiko (right) tiptoes in the deep snow: SO QUIET?!"""
    T.cx, T.cy, T.z = 540, 1120, 1.08 - 0.04*ease(u/1.8)
    street(T, t)
    snowfall(T, t, 26, 7)
    K.kiko(T, t, **pose('confused', 'shrug', x=760, y=1660, s=0.9, face=-1, look=(-0.4, -0.3)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SO QUIET?!', 540, 320, 140, '#ffffff', -0.04, back(u/0.12, 1.6))

def sh_shout(K, T, t, u):
    """Kiko shouts HEY!: yellow sound rings roll out over the snow and die fast, blobs sink into the snow"""
    T.cx, T.cy, T.z = 540, 1150, 1.1 + 0.02*u
    street(T, t)
    snowfall(T, t, 14, 9)
    K.kiko(T, t, **pose('excited', 'arms_up', x=800, y=1660, s=0.92, face=-1, o=0.9 if u > 0.3 else 0.2, look=(-0.8, -0.1)))
    rings(T, t, 700, 1240, n=5, speed=460, rmax=760, a0=math.pi*0.55, a1=math.pi*1.35, fade=1.0, start=t - u + 0.3, lw=24)
    sink_dots(T, t, 150, 650, 1380, ease((u - 0.8)/0.5))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HEY!', 760, 760, 110, WAVE, 0.08, back((u - 0.3)/0.2, 1.8))
    label(T.c, 'SNOW EATS SOUND!', 540, 300, 110, '#ffffff', -0.04, back((u - 0.05)/0.25, 1.6))
    label(T.c, 'MORE THAN HALF: GONE', 540, 450, 78, '#9fe3ff', 0.03, back((u - 2.4)/0.3, 1.6))

def sh_gaps(K, T, t, u):
    """board: cross-section of fresh snow (crystals + dark air gaps). A sound zig-zag enters from the top, bounces between
    crystals, gets thinner and fades: TINY AIR GAPS -> GONE"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.04*u
    board(T, t, '#0f2350', '#183070')
    for i in range(6):
        for j in range(5):
            cx = 140 + i*160 + (80 if j % 2 else 0); cy = 720 + j*190
            crystal(T, cx, cy, 70, '#e9f6ff', 10, 1.0, rot=0.3*((i + j) % 3))
    # the zig-zag path through the gaps
    path = [(540, 420), (620, 630), (470, 810), (650, 1000), (500, 1190), (700, 1370), (560, 1520)]
    prog = clamp((u - 0.3)/2.6)
    seglen = len(path) - 1
    upto = prog*seglen
    for s in range(seglen):
        if s >= upto: break
        a, b = path[s], path[s + 1]
        f = min(1.0, upto - s)
        e = (a[0] + (b[0] - a[0])*f, a[1] + (b[1] - a[1])*f)
        strength = 1 - s/seglen
        T.stroke([a, e], lw=30*strength + 4, col=WAVE, alpha=0.25 + 0.75*strength)
        if f >= 1: T.glow(b[0], b[1], 26*strength + 6, WAVE, rings=((1.6, 0.18*strength),))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'TINY AIR GAPS', 540, 280, 110, '#ffffff', -0.03, back(u/0.25, 1.6))
    label(T.c, 'BOUNCE... BOUNCE...', 540, 1580, 74, WAVE, 0.02, back((u - 1.0)/0.3, 1.5))
    label(T.c, 'GONE!', 860, 1480, 100, '#9fe3ff', -0.06, back((u - 3.0)/0.3, 1.8))

def sh_foam(K, T, t, u):
    """split: STUDIO FOAM (left) vs fresh SNOW (right), the same sound rings die in both: SAME TRICK!"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#2b1f4a'); T.flat(rect(540, -500, 1100, 3000), '#16336b')
    foam_panel(T, 60, 760, 420, 640)
    T.shape([(560, 1400), (600, 900), (760, 820), (940, 880), (1040, 960), (1060, 1400)], SNOW, shadow=SNOW2, shade_dir=(1, 0.2), shade_w=0.35, lw=8)
    for (cx, a0, a1) in ((520, math.pi*0.7, math.pi*1.3), (520, -0.3, 0.3)):
        pass
    rings(T, t, 520, 1080, n=4, speed=300, rmax=420, a0=math.pi*0.7, a1=math.pi*1.3, fade=1.0, start=t - u + 0.15, lw=22)
    rings(T, t, 560, 1080, n=4, speed=300, rmax=420, a0=-0.3, a1=0.3, fade=1.0, start=t - u + 0.15, lw=22)
    T.shape(ellipse_pts(540, 1080, 46, 46), WAVE, lw=6)
    label(T.c, 'STUDIO FOAM', 270, 600, 72, '#d8c8ff', -0.03, back((u - 0.05)/0.25, 1.6))
    label(T.c, 'SNOW', 810, 600, 96, '#9fe3ff', 0.03, back((u - 0.4)/0.25, 1.6))
    label(T.c, 'SAME TRICK!', 540, 320, 130, '#ffffff', -0.04, back((u - 0.9)/0.3, 1.6))

def ruler(T, x, top, bot, k):
    if k <= 0: return
    T.shape(rect(x - 34, top, 68, bot - top), '#ffd43b', lw=7, alpha=k)
    for i in range(6):
        yy = top + (bot - top)*i/5
        T.stroke([(x - 34, yy), (x + 6, yy)], lw=6, col='#1d1420', alpha=k)

def sh_hush(K, T, t, u):
    """wide street, a 2 IN / 5 cm ruler stuck in the snow, Nova (left) and Kiko (right) in the hush: UP TO 90%!"""
    T.cx, T.cy, T.z = 540, 1100, 1.0 + 0.03*u
    street(T, t)
    snowfall(T, t, 22, 13)
    ruler(T, 540, 1300, 1420, ease((u - 1.6)/0.4))
    K.nova(T, t, **pose('excited', 'present', x=250, y=1660, s=0.8, face=1, look=(0.6, -0.1)))
    K.kiko(T, t, **pose('happy', 'rest', x=840, y=1660, s=0.8, face=-1, look=(-0.6, -0.1)))
    rings(T, t, 540, 1150, n=4, speed=360, rmax=520, a0=-math.pi, a1=0, fade=1.0, start=t - u, lw=22)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'UP TO 90%!', 540, 310, 150, WAVE, -0.04, back((u - 0.4)/0.3, 1.7))
    label(T.c, '2 INCHES (5 cm)', 540, 480, 84, '#ffffff', 0.03, back((u - 2.0)/0.3, 1.6))

def sh_ice(K, T, t, u):
    """the snow melts and freezes into a shiny ice crust; now the rings BOUNCE off and fly far to the right house: ICY = BOUNCE!"""
    T.cx, T.cy, T.z = 540, 1150, 1.08 - 0.03*u
    icy = ease((u - 0.4)/1.2)
    street(T, t, icy=icy, depth=1.0 - 0.35*icy)
    K.kiko(T, t, **pose('shock' if icy > 0.6 else 'worried', 'hands_head' if icy > 0.6 else 'rest', x=200, y=1660, s=0.85, face=1,
                        look=(0.7, -0.1), jit=jitter(t, 4) if icy > 0.6 else 0))
    if icy > 0.6:
        st = t - u + 1.7
        rings(T, t, 300, 1240, n=4, speed=480, rmax=1300, a0=-0.7, a1=0.45, fade=0.0, start=st, lw=30)
        if t > st:   # bounce path: Kiko -> off the ice -> up to the far house; bright pulses run along it
            P0, P1, P2 = (330, 1300), (700, 1520), (1000, 1120)
            T.stroke([P0, P1, P2], lw=10, col=WAVE, alpha=0.45)
            for i in range(3):
                ph = ((t - st)*0.9 + i/3.0) % 1.0
                q = ph*2
                if q < 1: A, B, f0, f1 = P0, P1, max(0, q - 0.25), q
                else: A, B, f0, f1 = P1, P2, max(0, q - 1.25), q - 1
                pa = (A[0] + (B[0] - A[0])*f0, A[1] + (B[1] - A[1])*f0); pb = (A[0] + (B[0] - A[0])*f1, A[1] + (B[1] - A[1])*f1)
                T.stroke([pa, pb], lw=26, col=WAVE, alpha=1.0)
        T.glow(710, 1520, 50, '#ffffff', rings=((1.8, 0.25),))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'MELT + FREEZE', 540, 300, 104, '#bfe8ff', -0.03, back((u - 0.05)/0.25, 1.6))
    label(T.c, 'ICY = BOUNCE!', 540, 450, 124, WAVE, 0.03, back((u - 2.2)/0.3, 1.7))
    label(T.c, 'HEY!', 900, 760, 96, WAVE, 0.08, back((u - 3.0)/0.25, 1.8))
    label(T.c, 'TRAVELS FARTHER', 600, 1620, 78, '#ffffff', -0.02, back((u - 3.6)/0.3, 1.5))

def shots(K):
    K.punch(0.0, 'SNOW EATS SOUND!', sub='UP TO 90%!', hero=snow_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_quiet, sfx='swoop')
    K.custom(K.L(1), sh_shout, sfx='pop')
    K.sfx += [(K.L(1) + 0.3, 'boing', 0.18)]
    K.custom(K.L(2), sh_gaps, sfx='whistle_down')
    K.sfx += [(K.L(2) + 1.0, 'bubble', 0.16), (K.L(2) + 2.0, 'bubble', 0.12)]
    # EXPERIMENT: real music drop while the wave fades inside the snow (the viewer hears the hush)
    DROPS[:] = [(K.S(2) + (K.E(2) - K.S(2))*0.55, K.L(3) + 0.1)]
    K.custom(K.L(3), sh_foam, sfx='pop')
    K.custom(K.L(4), sh_hush, sfx='chime')
    K.sfx += [(K.L(4) + 1.6, 'pop2', 0.2)]
    K.custom(K.L(5), sh_ice, sfx='swoop')
    K.sfx += [(K.L(5) + 1.7, 'boing', 0.2), (K.L(5) + 2.2, 'pop2', 0.2)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(6)
    K.punch(t_end, 'SNOW EATS SOUND!', sub='UP TO 90%!', hero=snow_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 290, 1400, 'FLUFFY SNOW', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 290, 1540, 'ICY SNOW', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'SNOW EATS SOUND' + snow bank swallowing yellow sound rings (shown in the video) + shocked Kiko + sticker"""
    burst(c, W, H, 540, 1150, '#e6f6ff', '#1c4f9a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    snow_hero(T, 0.3, 540, 860, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=790, y=1930, s=1.0, face=-1))
    big_text(c, 'SNOW EATS', 540, 240, 170, max_w=1010)
    big_text(c, 'SOUND?!', 540, 430, 190, hl=0, hl_col='#9fdcff', max_w=1010)
    emoji_burst(c, 820, 720, 120, 'SHHH...', '#3a8fd8', 0.12)
