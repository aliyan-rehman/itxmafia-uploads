# SPINE: ONE race lane marked in the runner's OWN body lengths and ONE live 'BODY LENGTHS / SECOND' counter: you run
# (about 6), a cheetah runs (16), a tiger beetle runs (171), so the lane ticks blur faster each rung, until the winner
# is a dot you can barely see: a sesame-seed mite at 322 ... so if YOU moved like it, you'd hit 1,300 MPH.
"""EP88 - Which Animal Is REALLY the Fastest? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('FASTEST ANIMAL?!' / 'NOT THE CHEETAH!' + mite under a magnifier + counter 322) and a
seamless loop (loop=True).
Topic family: ANIMAL SPEED / SIZE SCALING (first speed-by-body-length topic). Different family from yesterday's last
Short (ep86 tallest tree: plants / height) and from ep87 (turkey: food + body).
Experiment (one variable): RELATIVE-SCALE LANE. The lane ticks are spaced one body length of THAT runner, so every
rung is drawn at the same on-screen size and only the counter and the tick blur change; the winner starts as an
almost invisible dot and a magnifier reveals it. Compare 40-90% retention with ep83 (loudness meter) and ep86 (zoom-out).
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 4, freshness 4 = 22/25.
People wonder: 'what is the fastest animal' is a top school-age search; the mite record made TIME, Smithsonian,
Science News and CS Monitor (2014). Fresh angle: the ladder by body lengths (not by mph) ending on 'what if YOU did'.
Facts (checked 2026-12-25):
- Paratarsotomus macropalpis, a sesame-seed-sized mite from Southern California, 322 body lengths per second
  (Science News 2014; Smithsonian Magazine 2014; TIME 2014; CS Monitor 2014). Study: Rubin & Wright (Pomona College /
  Pitzer College), FASEB Journal 28 supp. 878.1, Experimental Biology 2014.
- Cheetah: about 16 body lengths per second (TIME 2014).  Australian tiger beetle: 171 body lengths per second
  (TIME 2014; CS Monitor 2014). Smithsonian gives 122 for the beetle, so the description says 'up to 171'.
- Fastest human sprinters: about 6 body lengths per second (CS Monitor 6.2; Smithsonian 'six body lengths per
  second'), at about 28 mph (Smithsonian, Science News). No athlete is named or drawn.
- A human at the mite's relative pace: about 1,300 mph (CS Monitor; Smithsonian) = about 2,100 km/h. Science News
  gives 1,440 mph with a different body size, so we say 'about 1,300' and 'over 2,000 km/h'.
Not used: the mite's real speed in cm/s (one source only), the running-surface temperature (no source), any
cheetah mph figure, sound-barrier or jet comparisons."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal is really the fastest?", cap="Which animal is REALLY the fastest?!", gap=0.2),
    dict(who=N, text="Count it in body lengths per second. The fastest humans? About six.",
         cap="Count BODY LENGTHS per second. Fastest humans? About 6.", gap=0.12),
    dict(who=N, text="A cheetah? Sixteen body lengths, every second!", cap="A CHEETAH? 16 body lengths, every second!", gap=0.12),
    dict(who=N, text="This tiger beetle? A hundred and seventy one!", cap="This TIGER BEETLE? 171!", gap=0.12),
    dict(who=N, text="But the winner is a mite the size of a sesame seed. Three hundred and twenty two!",
         cap="But the WINNER is a MITE the size of a sesame seed... 322!", gap=0.12),
    dict(who=K_, text="Wait, what if I ran like that?", cap="Wait... what if I ran like THAT?!", gap=0.12),
    dict(who=N, text="You'd go about thirteen hundred miles per hour!", cap="You'd go about 1,300 MPH! (over 2,000 km/h)", gap=0.15),
    dict(who=K_, text="Cheetah or mite, who would you race?", cap="CHEETAH or MITE... who would YOU race?!", gap=1.9),
]
META = dict(
    id='ep88_fastest_animal', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Animal Is REALLY the Fastest? \U0001F300 #Swirlverse",
    description=("Which animal is REALLY the fastest? \U0001F3C3 Not in mph, but in BODY LENGTHS per second:\n"
                 "• The fastest human sprinters: about 6 body lengths per second\n"
                 "• Cheetah: about 16 body lengths per second\n"
                 "• Australian tiger beetle: up to 171 body lengths per second\n"
                 "• Paratarsotomus macropalpis, a mite the size of a sesame seed from Southern California: 322 body lengths per second, the record (2014 study)!\n"
                 "If a person ran at the mite's pace for their size, they'd go about 1,300 mph (over 2,000 km/h).\n"
                 "Cheetah or mite, who would you race? \U0001F447 Send this to the fastest person you know!\n\n"
                 "Sources: Science News, Smithsonian Magazine, TIME, The Christian Science Monitor "
                 "(Rubin & Wright, Experimental Biology 2014, FASEB Journal).\n\n"
                 "#shorts #science #animals #funfacts #fastest #swirlverse"),
    tags=['fastest animal', 'fastest animal in the world', 'fastest land animal', 'cheetah speed', 'tiger beetle',
          'fastest mite', 'body lengths per second', 'animal facts', 'science shorts', 'fun facts', 'swirlverse',
          'animation'],
    topic="which animal is really the fastest / body-lengths-per-second ladder (fastest human sprinters ~6 - CS Monitor, Smithsonian; cheetah ~16 - TIME; Australian tiger beetle 171 (Smithsonian 122) - TIME, CS Monitor; mite Paratarsotomus macropalpis 322, sesame-seed size, Southern California, Rubin & Wright 2014 - Science News, Smithsonian, TIME, CS Monitor; a human at that pace ~1,300 mph - CS Monitor, Smithsonian)",
    category='animals / speed + size scaling',
    hook="K.punch 'FASTEST ANIMAL?!' / 'NOT THE CHEETAH!' + mite under a magnifier + 322 counter at frame 0 -> 4 hidden '?' lanes -> ONE body-length lane + ONE counter: you 6 -> cheetah 16 -> tiger beetle 171 -> mite 322 (starts as a dot, magnifier reveal) -> Kiko runs at mite pace: MPH gauge to 1,300 -> punch frame with TEAM CHEETAH / TEAM MITE chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ORANGE, GREEN, CYAN = '#ffd43b', '#ff3d4f', '#ff8a1f', '#3fb950', '#4fd8ff'
T_RUNG = [0.0, 0.0, 0.0, 0.0]
T_REV = [0.0, 0.0, 0.0, 0.0]
RUNGS = [('FASTEST HUMANS', 6, 'ABOUT 6'), ('CHEETAH', 16, '16'), ('TIGER BEETLE', 171, '171'), ('MITE', 322, '322')]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def legs(T, x, y, s, t, n, span, ln, rate, col='#2b2735', lw=9):
    """n running legs under a body; alternate swing"""
    for j in range(n):
        fx = x - span/2 + span*j/max(1, n - 1)
        a = math.sin(t*rate + j*math.pi)*0.6
        T.stroke([(fx, y), (fx + ln*math.sin(a)*s, y + ln*math.cos(a)*s)], lw=lw, col=col)

def cheetah(T, x, y, s, t=0.0, run=1.0):
    """cheetah facing right, (x, y) = body centre, about 600*s long"""
    b = 10*math.sin(t*18)*run*s
    for side, sh in ((-1, 0.5), (1, 0.0)):
        a = math.sin(t*18*run + (0 if side < 0 else math.pi))*0.8*run
        for fx in (-200, 190):
            T.stroke([(x + fx*s, y + 40*s + b), (x + fx*s + 120*s*math.sin(a), y + 190*s + b)], lw=26*s + 4, col='#c98a2a' if sh else '#e0a83a')
    T.stroke([(x - 260*s, y - 10*s + b), (x - 400*s, y - 80*s + b + 20*math.sin(t*9)*s), (x - 470*s, y - 30*s + b)], lw=24*s + 4, col='#e0a83a')
    T.shape(ellipse_pts(x, y + b, 270*s, 95*s, 40), '#f0b84a', shadow='#c98a2a', shade_dir=(0.2, 1), shade_w=0.3, lw=8)
    for (dx, dy) in ((-150, -30), (-80, 20), (-10, -40), (60, 10), (130, -30), (-190, 30), (20, 50), (100, 55)):
        T.dot(x + dx*s, y + dy*s + b, 13*s + 2, '#3a2a1a')
    hx, hy = x + 300*s, y - 70*s + b
    T.shape(ellipse_pts(hx, hy, 95*s, 80*s, 30), '#f0b84a', shadow='#c98a2a', shade_w=0.3, lw=8)
    for ex in (-40, 40):
        T.shape(ellipse_pts(hx + ex*s - 20*s, hy - 75*s, 22*s, 20*s, 12), '#e0a83a', lw=6)
    T.shape(ellipse_pts(hx + 70*s, hy + 22*s, 40*s, 30*s, 16), '#ffe2ad', lw=5)
    T.dot(hx + 104*s, hy + 10*s, 12*s + 1, '#2b2735')
    T.shape(ellipse_pts(hx + 30*s, hy - 18*s, 18*s, 20*s, 12), '#ffffff', lw=4); T.dot(hx + 36*s, hy - 16*s, 9*s + 1, '#2b2735')
    T.stroke([(hx + 30*s, hy + 4*s), (hx + 54*s, hy + 50*s)], lw=7, col='#2b2735')      # tear mark

def beetle(T, x, y, s, t=0.0, run=1.0):
    """shiny tiger beetle facing right, (x, y) = body centre, about 600*s long"""
    for j in range(3):
        fx = x - 120*s + 120*s*j
        for side in (-1, 1):
            a = math.sin(t*30*run + j*2.1 + (side > 0)*math.pi)*0.7*run
            T.stroke([(fx, y + 30*s), (fx + 140*s*math.sin(a) + 40*s*side, y + 170*s)], lw=14*s + 3, col='#1f3a2a')
    T.shape(ellipse_pts(x - 40*s, y, 230*s, 110*s, 40), '#2bb673', shadow='#157a4a', shade_dir=(0.2, 1), shade_w=0.35, lw=8)
    T.stroke([(x - 260*s, y), (x + 180*s, y)], lw=6, col='#157a4a')
    for (dx, dy) in ((-150, -50), (-60, 45), (40, -55)):
        T.dot(x + dx*s, y + dy*s, 14*s + 2, '#f5f0c8')
    T.shape(ellipse_pts(x - 80*s, y - 40*s, 90*s, 22*s, 20), '#8ff0c0', line=False, alpha=0.6)
    hx = x + 230*s
    T.shape(ellipse_pts(hx, y - 10*s, 70*s, 62*s, 24), '#2bb673', shadow='#157a4a', shade_w=0.3, lw=8)
    for ey in (-40, 25):
        T.shape(ellipse_pts(hx + 30*s, y + ey*s, 26*s, 24*s, 14), '#ffffff', lw=5); T.dot(hx + 40*s, y + ey*s, 12*s + 1, '#2b2735')
    for ey in (-1, 1):
        T.shape([(hx + 55*s, y - 10*s + ey*20*s), (hx + 140*s, y - 10*s + ey*45*s), (hx + 90*s, y - 10*s + ey*8*s)], '#f5f0c8', lw=5)
    for ey in (-1, 1):
        T.stroke([(hx + 30*s, y - 40*s), (hx + 160*s, y - 140*s if ey < 0 else y - 110*s)], lw=6, col='#2b2735')

def mite(T, x, y, s, t=0.0, run=1.0):
    """round red mite facing right, (x, y) = body centre, about 600*s long incl. legs"""
    for j in range(4):
        for side in (-1, 1):
            a = math.sin(t*40*run + j*1.7 + (side > 0)*math.pi)*0.6*run
            ax = x - 120*s + 80*s*j
            T.stroke([(ax, y + 40*s*side*0 + 30*s), (ax + 150*s*math.sin(a) + 30*s*side, y + 170*s)], lw=14*s + 3, col='#7a1a1a')
    T.shape(ellipse_pts(x - 20*s, y, 210*s, 150*s, 40), '#e8353a', shadow='#a3191f', shade_dir=(0.2, 1), shade_w=0.35, lw=8)
    T.shape(ellipse_pts(x - 70*s, y - 60*s, 70*s, 30*s, 20), '#ff8a8e', line=False, alpha=0.7)
    hx = x + 190*s
    T.shape(ellipse_pts(hx, y + 10*s, 60*s, 55*s, 24), '#e8353a', shadow='#a3191f', shade_w=0.3, lw=7)
    for ey in (-22, 22):
        T.shape(ellipse_pts(hx + 20*s, y + ey*s, 20*s, 20*s, 12), '#ffffff', lw=4); T.dot(hx + 27*s, y + ey*s, 10*s + 1, '#2b2735')
    for ey in (-1, 1):
        T.stroke([(hx + 45*s, y + 10*s + ey*20*s), (hx + 120*s, y + 10*s + ey*70*s)], lw=11*s + 3, col='#7a1a1a')

def magnifier(T, x, y, r, inner=None):
    c = T.c
    X, Y = T.xf((x, y)); R = r*T.z
    c.save(); c.arc(X, Y, R, 0, 2*math.pi); c.clip()
    c.set_source_rgba(0.85, 0.95, 1.0, 0.25); c.paint()
    if inner: inner()
    c.restore()
    T.stroke(ellipse_pts(x, y, r, r, 60), lw=26, col='#2b2735')
    T.stroke([(x - r*0.72, y + r*0.72), (x - r*1.35, y + r*1.35)], lw=60, col='#2b2735')
    T.stroke([(x - r*0.78, y + r*0.78), (x - r*1.3, y + r*1.3)], lw=34, col='#8a5a3a')

def lane(c, t, y, spacing, rate, top='#3b2a6a', blur=0.0):
    """the race lane: ticks spaced one body length apart, scrolling left at `rate` px/s; blur 0..1 smears them"""
    c.save()
    c.rectangle(0, y, 1080, 150); c.set_source_rgb(*hexc(top)[:3]); c.fill()
    c.rectangle(0, y, 1080, 10); c.set_source_rgb(1, 1, 1); c.fill()
    off = (t*rate) % spacing
    xx = -off
    while xx < 1080 + spacing:
        if blur > 0.05:
            c.rectangle(xx, y + 30, spacing*0.7*blur + 12, 90); c.set_source_rgba(1, 1, 1, 0.35 - 0.2*blur); c.fill()
        c.rectangle(xx, y + 30, 12, 90); c.set_source_rgba(1, 1, 1, 0.9 - 0.5*blur); c.fill()
        xx += spacing
    c.restore()

def speed_lines(c, t, n, y0, y1, col='#ffffff'):
    for j in range(n):
        ph = (t*2.2 + j*0.618) % 1
        yy = y0 + (y1 - y0)*((j*0.37) % 1)
        x = 1180 - ph*1400
        c.move_to(x, yy); c.line_to(x + 260, yy); c.set_line_width(8); c.set_source_rgba(*hexc(col)[:3], 0.5*(1 - ph)); c.stroke()

def counter(c, val, k=1.0, col=GOLD_, unit='BODY LENGTHS / SEC'):
    if k <= 0.01: return
    c.save(); c.translate(540, 380); c.scale(k, k)
    w, h = 820, 250
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(0.08, 0.05, 0.14, 0.92); c.fill_preserve()
    c.set_line_width(10); c.set_source_rgb(*hexc(col)[:3]); c.stroke()
    c.restore()
    label(c, val, 540, 410, (150 if len(val) < 6 else 900/len(val))*k, col, 0, 1.0)
    label(c, unit, 540, 300, 54*k, '#ffffff', 0, 1.0)

def rollv(a, b, u): return a + (b - a)*ease(u)

RUNNERS = [None, cheetah, beetle, mite]

# ------------------------------------------------------------------ shots
def sh_lineup(K, T, t, u):
    c = T.c
    grad(c, '#3a1f6a', '#a33b7a')
    for i in range(4):
        y = 700 + i*190
        c.rectangle(0, y, 1080, 120); c.set_source_rgba(0.1, 0.05, 0.2, 0.55); c.fill()
        c.rectangle(0, y, 1080, 6); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
        k = back((u + 0.2 - 0.12*i)/0.25, 1.6)
        if k > 0.01:
            T.cx, T.cy, T.z = 540, 960, 1.0
            T.shape(ellipse_pts(220 + 40*math.sin(t*3 + i), y + 60, 52*k, 52*k, 24), '#2b2735', lw=6, alpha=0.9)
            label(c, '?', 220 + 40*math.sin(t*3 + i), y + 88, 80*k, GOLD_, 0, 1.0)
            label(c, '? BODY LENGTHS/S', 690, y + 82, 54*k, '#ffffff', 0, 1.0)
    K.kiko(T, t, **pose('confused', 'shrug', x=540, y=1760, s=0.42, look=(0, -0.7)))
    label(c, 'FASTEST?', 540, 330, 160, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    label(c, 'BY BODY SIZE!', 540, 520, 80, GOLD_, 0.03, back((u - 0.3)/0.25, 1.6))

def rung_at(t): return max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])

def sh_ladder(K, T, t, u):
    i = rung_at(t)
    c = T.c
    bgs = [('#5aa0e6', '#2a4f9a'), ('#f0a040', '#8a3a1a'), ('#3fa87a', '#12452f'), ('#6a3ad8', '#1a0f40')]
    grad(c, *bgs[i])
    tt = t - T_RUNG[i]; tr = t - T_REV[i]
    prev = RUNGS[i - 1][1] if i else 0
    v = rollv(prev, RUNGS[i][1], tr/0.7) if tr > 0 else prev
    spacing = 420                                   # one body length on screen, every rung
    rate = spacing*min(v, 60)*0.18 + 30             # visual scroll (capped so it reads)
    blur = clamp((v - 10)/150)
    speed_lines(c, t, 4 + int(min(v, 322)/18), 620, 1300)
    lane(c, t, 1180, spacing, rate, blur=blur)
    T.cx, T.cy, T.z = 540, 960, 1.0
    k = 0.55 + 0.45*back((tt + 0.02)/0.3, 1.6)
    run = 1.0
    if i == 0:
        bob = 14*abs(math.sin(t*12))
        K.kiko(T, t, **pose('excited', 'point', x=520, y=1180 - bob, s=0.5*k, look=(1, 0), jit=jitter(t, 3)))
    elif i < 3:
        RUNNERS[i](T, 520, 1000, 0.7*k, t, run)
    else:
        # the winner: an almost invisible dot, then a magnifier reveal
        rev = clamp((t - K.at(4, 0.28))/0.35)
        T.dot(560 + 6*math.sin(t*50), 1168, 7, '#e8353a')
        if rev > 0:
            r = 300*back(rev, 1.5)
            magnifier(T, 600, 900, r, inner=lambda: (lane(c, t + 0.3, 1060, 300, 900, top='#2a1d55', blur=0.9),
                                                    mite(T, 600, 900, 0.55, t, 1.0)))
            T.stroke([(560, 1160), (560, 1210)], lw=6, col='#ffffff')
            label(c, 'SESAME-SEED SIZE!', 330, 1420, 60, '#ffffff', 0.02, back((t - K.at(4, 0.45))/0.25, 1.7))
    if i > 0:
        P = pose('shock', 'hands_head', look=(-0.6, -0.4), o=0.6) if i >= 2 else pose('excited', 'point', look=(-0.6, -0.3))
        K.kiko(T, t, **dict(P, x=880, y=1700, s=0.4))
    T.cx, T.cy, T.z = 540, 960, 1.0
    txt = RUNGS[i][2] if tr > 0.7 else str(int(round(v)))
    counter(c, txt, 1.0, GOLD_ if i < 3 else RED)
    label(c, RUNGS[i][0], 540, 610, 96 if len(RUNGS[i][0]) < 12 else 1150/len(RUNGS[i][0]), '#ffffff', -0.02, 0.6 + 0.4*back((tt - 0.05)/0.25, 1.7))
    label(c, '1 TICK = 1 BODY LENGTH', 540, 1390 if i < 3 else 1490, 50, '#ffffff', 0, 0.9 if i == 0 else 0.0)

def sh_you(K, T, t, u):
    c = T.c
    grad(c, '#ff6a3d', '#3a0f3a')
    mph = rollv(0, 1300, (t - K.at(6, 0.15))/1.6)
    speed_lines(c, t*2.5, 26, 560, 1500, '#ffe9a8')
    lane(c, t, 1300, 420, 9000, top='#3a1a3a', blur=1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    sh = jitter(t, 6 + 10*mph/1300)
    # flame trail behind Kiko
    for j in range(6):
        ph = (t*4 + j/6) % 1
        T.shape(ellipse_pts(330 - ph*400 + sh, 1150 + 30*math.sin(j*2.3), 110*(1 - ph) + 20, 50*(1 - ph) + 10, 18),
                ORANGE if j % 2 else GOLD_, line=False, alpha=0.75*(1 - ph))
    emo = 'shock' if t > K.S(6) else 'excited'
    K.kiko(T, t, **pose(emo, 'arms_up' if emo == 'shock' else 'point', x=520 + sh, y=1300, s=0.58, look=(1, -0.2)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    if t > K.S(6) - 0.1:
        counter(c, '{:,} MPH'.format(int(round(mph/10.0))*10) if mph < 1295 else '1,300 MPH', 1.0, RED, unit='YOU, AT MITE PACE')
        label(c, 'OVER 2,000 KM/H!', 540, 610, 76, '#ffffff', 0.02, back((t - K.at(6, 0.75))/0.25, 1.7))
    else:
        label(c, 'YOU x MITE?!', 540, 380, 140, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

PUNCH_BG = ('#6a3ad8', '#1a0f40')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    speed_lines(c, 0.4, 14, 620, 1200)
    magnifier(T, 470, 900, 300, inner=lambda: (lane(c, 0.4, 1060, 300, 900, top='#2a1d55', blur=0.9),
                                              mite(T, 470, 900, 0.55, 0.3, 1.0)))
    label(c, '322', 820, 700, 150, RED, 0.06, 1.0)
    label(c, 'BODY LENGTHS/S', 800, 795, 52, '#ffffff', 0.06, 1.0)

def shots(K):
    P = dict(sub='NOT THE CHEETAH!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    for j in range(4): T_RUNG[j] = K.L(j + 1); T_REV[j] = K.at(j + 1, 0.4)
    T_REV[0] = K.at(1, 0.75); T_REV[3] = K.at(4, 0.75)
    K.punch(0.0, 'FASTEST ANIMAL?!', **P)
    K.custom(K.S(0) + 1.1, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_ladder, sfx='swoop')
    K.custom(K.L(5), sh_you, sfx='swoop')
    def zoom(d=0.9):
        return S.norm(S.whoosh(d, 300, 6000, 5), 0.7)
    EXTRA_SFX[:] = [(T_REV[j] - 0.1, zoom(), 0.14 + 0.03*j) for j in range(4)] + [(K.at(6, 0.1), S.norm(S.riser(1.6), 0.7), 0.16)]
    K.sfx += [(T_REV[j] + 0.7, 'chime4', 0.2 + 0.01*j) for j in range(4)]
    K.sfx += [(K.S(0) + 1.1 + 0.12*j, 'pop', 0.16) for j in range(4)]
    K.sfx += [(K.at(4, 0.28), 'pop2', 0.22)]
    t_end = K.L(7); K.punch(t_end, 'FASTEST ANIMAL?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1470, 'TEAM CHEETAH!', '#ff8a1f', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1605, 'TEAM MITE!', '#e8353a', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#6a3ad8', '#1a0f40', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    speed_lines(c, 0.4, 14, 700, 1300)
    magnifier(T, 430, 1060, 330, inner=lambda: (lane(c, 0.4, 1230, 300, 900, top='#2a1d55', blur=0.9),
                                               mite(T, 430, 1060, 0.6, 0.3, 1.0)))
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=840, y=2080, s=0.8))
    big_text(c, 'FASTEST', 540, 240, 200, max_w=1000)
    big_text(c, 'ANIMAL?!', 540, 450, 210, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 820, 720, 150, '322!', '#ff3d4f', 0.08)
