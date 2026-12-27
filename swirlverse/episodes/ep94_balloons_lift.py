# SPINE: ONE live BALLOON COUNTER and ONE balloon cluster that grows over each load until it LIFTS OFF:
# a phone (15), a 10-lb cat (300+), Kiko (about 4,000), a car (100,000+), so the cluster swells from a bunch to a
# sky-filling cloud while the camera pulls back, and the reason lands last: 1 litre of helium lifts only 1 gram.
"""EP94 - How Many BALLOONS to Lift YOU? (Short, FORMATS.md §4d LADDER + "YOU" extreme)
Mandatory K.punch frame 0 ('4,000 BALLOONS?!' / 'TO LIFT ONE KID!' + a giant cluster with Kiko hanging) and a seamless loop.
Topic family: PHYSICS / BUOYANCY (first lift / helium topic). Different family from yesterday's live Shorts
(ep90 New Year time zones, ep92 oldest thing: geology / deep time) and from ep93 (animal anatomy, in ready/).
Experiment (one variable): LIFT-OFF PAYOFF. Every rung ends with a visible lift-off at the exact moment the counter
reaches the number (cause -> effect on screen), with a camera that pulls back rung by rung. Compare 40-90% retention
with ep93 (grow-as-you-count) and ep92 (off-the-chart break).
Gate score: curiosity 5, relatable 5, visual 5, fact certainty 4, freshness 3 = 22/25.
People wonder: 'how many balloons to lift a person' is a classic question with dedicated pages at HowStuffWorks,
Union University's Science Guys, Omni Calculator, Interesting Engineering and Make; New Year party balloons make it
seasonal. Fresh angle: one cluster growing over a ladder of loads, ending on the car and the 1 litre = 1 gram reason.
Facts (checked 2026-12-27):
- Helium lifts about 1 gram per litre at sea level (Smithsonian NASM 'How Things Fly': 'one gram per liter';
  UCSB physics lecture demos: (1.18 - 0.164) = 1.02 g per litre, balloon skin included; HowStuffWorks).
  Union University Science Guys: 0.069 lb per cubic foot (= about 1.1 g/L, arithmetic).
- A normal ~30 cm (1 ft) party balloon holds about 14 L and lifts about 14 g, ignoring balloon and string weight
  (HowStuffWorks). 14 g = about half an ounce (arithmetic, 0.49 oz).
- A 50 kg (110 lb) person: 3,571 balloons, about 4,000 to really rise (HowStuffWorks); Union University: over 2,754
  1-ft balloons for 100 lb total. 'About 4,000' for a 110-lb kid is the HowStuffWorks figure.
- Arithmetic at 14 g per balloon: phone ~200 g -> about 15; 10 lb (4.5 kg) cat -> about 324 ('over 300');
  1.5-tonne (3,300 lb) car -> about 107,000 ('over 100,000').
Not used: the lawn-chair / cluster-ballooning stories (real people), the movie with a balloon house (copyrighted),
balloon-skin weight details, altitude effects."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How many balloons would it take to lift me?", cap="How many BALLOONS to lift ME?!", gap=0.2),
    dict(who=N, text="One party balloon lifts about fourteen grams. Half an ounce!", cap="One party balloon lifts about 14 grams. Half an ounce!", gap=0.12),
    dict(who=N, text="Your phone? About fifteen balloons.", cap="Your PHONE? About 15 balloons.", gap=0.12),
    dict(who=N, text="A ten pound cat? Over three hundred!", cap="A 10-pound CAT? Over 300!", gap=0.12),
    dict(who=N, text="And a hundred and ten pound kid like you? About four thousand!", cap="A 110-pound kid like YOU? About 4,000!", gap=0.12),
    dict(who=K_, text="Four thousand? What about a car?", cap="4,000?! What about a CAR?!", gap=0.12),
    dict(who=N, text="Over a hundred thousand! Each litre of helium lifts just one gram.",
         cap="Over 100,000! Each litre of helium lifts just 1 gram.", gap=0.15),
    dict(who=K_, text="Would you float away with four thousand balloons? Yes or no?", cap="Would YOU float away with 4,000 balloons? YES or NO?!", gap=1.9),
]
META = dict(
    id='ep94_balloons_lift', loop=True, follow=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How Many BALLOONS to Lift YOU? \U0001F300 #Swirlverse",
    description=("How many balloons would it take to lift YOU? \U0001F388\n"
                 "• One normal party balloon (about 30 cm / 1 ft) lifts only about 14 grams, half an ounce\n"
                 "• A phone: about 15 balloons\n"
                 "• A 10-lb (4.5 kg) cat: over 300\n"
                 "• A 110-lb (50 kg) kid: about 4,000\n"
                 "• A 1.5-tonne (3,300 lb) car: over 100,000!\n"
                 "Why so many? Each litre of helium lifts only about 1 gram, because it is just a little lighter than "
                 "the air it pushes away. (Please don't try it, it's a thought experiment!)\n"
                 "Would you float away with 4,000 balloons? \U0001F447 Send this to someone who loves balloons!\n\n"
                 "Sources: Smithsonian National Air and Space Museum (How Things Fly); UC Santa Barbara Physics lecture "
                 "demos; HowStuffWorks; Union University Science Guys. Phone, cat and car counts are our arithmetic at "
                 "14 g per balloon.\n\n"
                 "#shorts #science #physics #funfacts #balloons #swirlverse"),
    tags=['how many balloons to lift a person', 'balloons lift', 'helium balloons', 'how many balloons to lift me',
          'helium lift', 'balloon science', 'physics', 'buoyancy', 'science shorts', 'fun facts', 'what if',
          'swirlverse', 'animation'],
    topic="how many balloons to lift you / helium lift ladder (party balloon ~14 L lifts ~14 g - HowStuffWorks; helium ~1 g per litre - Smithsonian How Things Fly, UCSB physics demos 1.02 g/L, Union Univ 0.069 lb/ft3; 50 kg / 110 lb person 3,571 -> about 4,000 to rise - HowStuffWorks, Union Univ 2,754 for 100 lb; phone ~15, 10-lb cat 300+, 1.5 t car 100,000+ = arithmetic at 14 g)",
    category='physics / buoyancy',
    hook="K.punch '4,000 BALLOONS?!' / 'TO LIFT ONE KID!' + giant cluster with Kiko hanging at frame 0 -> one balloon + 14 g weight -> ONE live BALLOON COUNTER + ONE cluster growing over each load that LIFTS OFF when the count is reached: phone 15 -> cat 300+ -> Kiko 4,000 -> car 100,000+ (camera pulls back rung by rung, cluster fills the sky) -> '1 LITRE = 1 GRAM' card -> punch frame with FLY AWAY! / NO WAY! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ORANGE, GREEN, CYAN = '#ffd43b', '#ff3d4f', '#ff8a1f', '#3fb950', '#4fd8ff'
INK = (0.17, 0.15, 0.21)
BCOLS = ['#ff4f6d', '#ffd43b', '#4fd8ff', '#ff8a1f', '#b06bff', '#3fd07a', '#ff6bd6', '#ffffff']
GROUND = 1500

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def rollv(a, b, u): return a + (b - a)*ease(u)
def fmt(v): return '{:,}'.format(int(round(v)))

GOLDEN = math.pi*(3 - math.sqrt(5))
def cluster(c, cx, cy, R, n, t, attach=None, maxdraw=240, wob=1.0):
    """balloon cluster centred (cx, cy), radius R; n balloons (draws min(n, maxdraw)); strings to `attach`"""
    m = int(max(1, min(maxdraw, round(n))))
    rb = R*1.05/math.sqrt(m) if m > 1 else R
    pts = []
    for i in range(m):
        rr = R*math.sqrt((i + 0.5)/m) if m > 1 else 0
        a = i*GOLDEN
        x = cx + rr*math.cos(a) + wob*rb*0.06*math.sin(t*2.3 + i)
        y = cy + rr*math.sin(a)*0.92 + wob*rb*0.06*math.cos(t*2.0 + i*1.3)
        pts.append((x, y, i))
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if attach is not None:
        ax, ay = attach
        low = sorted(pts, key=lambda p: -p[1])[:min(14, m)]
        c.new_path()
        for (x, y, i) in low:
            c.move_to(x, y + rb*1.05); c.curve_to(x, y + rb*2, ax + (x - ax)*0.2, ay - 40, ax, ay)
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(max(1.5, rb*0.06)); c.stroke()
    pts.sort(key=lambda p: p[1])
    lw = max(2.0, rb*0.09)
    for (x, y, i) in pts:
        col = hexc(BCOLS[(i*5) % len(BCOLS)])
        c.save(); c.translate(x, y); c.scale(1, 1.15)
        c.arc(0, 0, rb, 0, 2*math.pi); c.restore()
        c.set_source_rgb(*INK); c.set_line_width(lw*2); c.stroke_preserve()
        c.set_source_rgb(*col[:3]); c.fill()
        c.save(); c.translate(x - rb*0.35, y - rb*0.45); c.scale(1, 1.5)
        c.arc(0, 0, rb*0.2, 0, 2*math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
        c.move_to(x - rb*0.14, y + rb*1.22); c.line_to(x + rb*0.14, y + rb*1.22); c.line_to(x, y + rb*1.08); c.close_path()
        c.set_source_rgb(*col[:3]); c.fill()
    c.restore()

def outline_fill(c, col, lw=6):
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke_preserve(); c.set_source_rgb(*hexc(col)[:3]); c.fill()

def rrect(c, x, y, w, h, r):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi/2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    c.arc(x + r, y + h - r, r, math.pi/2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5*math.pi); c.close_path()

def phone(c, x, y):        # (x, y) = bottom centre; 120 tall
    rrect(c, x - 36, y - 120, 72, 120, 12); outline_fill(c, '#2b2f3a', 6)
    rrect(c, x - 28, y - 110, 56, 96, 6); c.set_source_rgb(*hexc('#4fd8ff')[:3]); c.fill()
    c.arc(x, y - 8, 4, 0, 2*math.pi); c.set_source_rgb(0.8, 0.8, 0.85); c.fill()

def cat(c, x, y, t=0.0):   # (x, y) = bottom centre; ~200 tall, original cartoon cat
    c.new_path(); c.move_to(x + 90, y - 30)
    sw = 20*math.sin(t*3)
    c.curve_to(x + 170, y - 40, x + 170 + sw, y - 150, x + 130 + sw, y - 190)
    c.set_source_rgb(*INK); c.set_line_width(30); c.stroke()
    c.move_to(x + 90, y - 30); c.curve_to(x + 170, y - 40, x + 170 + sw, y - 150, x + 130 + sw, y - 190)
    c.set_source_rgb(*hexc('#ff9a3c')[:3]); c.set_line_width(18); c.stroke()
    c.save(); c.translate(x + 20, y - 60); c.scale(1.25, 0.8); c.arc(0, 0, 80, 0, 2*math.pi); c.restore(); outline_fill(c, '#ff9a3c', 7)
    for ex in (-1, 1):
        c.new_path(); c.move_to(x - 60 + ex*40 - 30, y - 170); c.line_to(x - 60 + ex*40 - 6*ex - 10, y - 235); c.line_to(x - 60 + ex*40 + 26, y - 175); c.close_path()
        outline_fill(c, '#ff9a3c', 7)
    c.new_path(); c.arc(x - 60, y - 140, 62, 0, 2*math.pi); outline_fill(c, '#ff9a3c', 7)
    for ex in (-22, 22):
        c.new_path(); c.save(); c.translate(x - 60 + ex, y - 148); c.scale(0.8, 1.1); c.arc(0, 0, 13, 0, 2*math.pi); c.restore()
        c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.arc(x - 60 + ex, y - 146, 6, 0, 2*math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(x - 68, y - 118); c.line_to(x - 52, y - 118); c.line_to(x - 60, y - 110); c.close_path(); c.set_source_rgb(*hexc('#ff6b8a')[:3]); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(3)
    for sd in (-1, 1):
        for dy in (-6, 6):
            c.move_to(x - 60 + sd*24, y - 112 + dy); c.line_to(x - 60 + sd*70, y - 116 + dy*2.2); c.stroke()
    for sx in (-40, 40):
        c.save(); c.translate(x + 20 + sx, y - 8); c.scale(1.4, 0.8); c.arc(0, 0, 18, 0, 2*math.pi); c.restore(); outline_fill(c, '#ffc27a', 5)

def car(c, x, y):          # (x, y) = bottom centre; ~360 tall, 1000 wide, generic (no brand)
    c.new_path(); c.move_to(x - 500, y - 70); c.line_to(x - 500, y - 190); c.line_to(x - 330, y - 210)
    c.line_to(x - 200, y - 340); c.line_to(x + 170, y - 340); c.line_to(x + 320, y - 210); c.line_to(x + 490, y - 185)
    c.line_to(x + 500, y - 70); c.close_path(); outline_fill(c, '#e8423f', 10)
    c.new_path(); c.move_to(x - 300, y - 215); c.line_to(x - 190, y - 315); c.line_to(x - 20, y - 315); c.line_to(x - 20, y - 215); c.close_path(); outline_fill(c, '#bfe9ff', 8)
    c.new_path(); c.move_to(x + 10, y - 215); c.line_to(x + 10, y - 315); c.line_to(x + 160, y - 315); c.line_to(x + 270, y - 215); c.close_path(); outline_fill(c, '#bfe9ff', 8)
    c.rectangle(x + 440, y - 170, 50, 36); outline_fill(c, '#fff3a0', 6)
    for wx in (-300, 300):
        c.new_path(); c.arc(x + wx, y - 70, 80, 0, 2*math.pi); outline_fill(c, '#2b2735', 10)
        c.new_path(); c.arc(x + wx, y - 70, 34, 0, 2*math.pi); outline_fill(c, '#c9c9d6', 6)

def counter(c, val, k=1.0, col=GOLD_, unit='BALLOONS', y=300):
    if k <= 0.01: return
    c.save(); c.translate(540, y); c.scale(k, k)
    w, h = 900, 220
    rrect(c, -w/2, -h/2, w, h, 40); c.set_source_rgba(0.08, 0.05, 0.14, 0.92); c.fill_preserve()
    c.set_line_width(10); c.set_source_rgb(*hexc(col)[:3]); c.stroke()
    c.restore()
    label(c, val, 360, y + 10, 130*k, col, 0, 1.0)
    label(c, unit, 790, y + 10, 62*k, '#ffffff', 0, 1.0)

def sky_bg(c, t, a=0.0):
    grad(c, '#5ab0ff', '#d8f0ff')
    for (cx, cy, s) in ((200, 760, 1.0), (860, 980, 0.8), (520, 1180, 0.6)):
        for (dx, dy, r) in ((-60, 10, 60), (0, -20, 80), (70, 10, 60)):
            c.arc(cx + dx*s + 20*math.sin(t*0.3 + cy), cy + dy*s, r*s, 0, 2*math.pi)
        c.set_source_rgba(1, 1, 1, 0.75); c.fill()

def ground(c):
    c.rectangle(0, GROUND, 1080, 1920 - GROUND); c.set_source_rgb(*hexc('#5cc46b')[:3]); c.fill()
    c.rectangle(0, GROUND, 1080, 14); c.set_source_rgb(*hexc('#3e9c4e')[:3]); c.fill()

# ------------------------------------------------------------------ the ladder scene (lines 2-6)
# rung: (line, n0, need, scale, obj_h, attach_y, name, sub)
RUNGS = [
    (2, 1, 15, 1.7, 120, -120, 'PHONE', '~200 G / 7 OZ'),
    (3, 15, 324, 1.05, 240, -200, '10-LB CAT', '4.5 KG'),
    (4, 324, 4000, 0.55, 660, -560, 'YOU!', '110 LB / 50 KG'),
    (5, 4000, 107000, 0.3, 340, -340, 'A CAR!', '3,300 LB / 1.5 TONNES'),
]
T_REV = {}
GROW = {2: 1.0, 3: 1.2, 4: 1.5, 5: 2.0}
def R_of(n): return 24*max(1, n)**0.36

def rung_state(K, t):
    k = 0
    for j, r in enumerate(RUNGS):
        if t >= K.L(r[0]): k = j
    line, n0, need, sc, oh, ay, name, sub = RUNGS[k]
    t0 = T_REV[line]; d = GROW[line]
    n = rollv(n0, need, (t - t0)/d) if t > t0 else n0
    lift = 0.0
    if t > t0 + d: lift = 170*ease((t - t0 - d)/1.0) + 15*(t - t0 - d)
    return k, n, lift

def sh_ladder(K, T, t, u):
    c = T.c
    sky_bg(c, t)
    k, n, lift = rung_state(K, t)
    line, n0, need, sc, oh, ay, name, sub = RUNGS[k]
    # smooth camera scale between rungs
    tk = K.L(line)
    prev = RUNGS[k - 1][3] if k > 0 else sc
    s = sc   # hard cut per rung (a tween made the old cluster jump into the counter)
    ground(c)
    c.save(); c.translate(540, GROUND); c.scale(s, s)
    oy = -lift
    R = R_of(n)
    cy = oy + ay - 260 - R*1.1
    # draw object
    if k == 0: phone(c, 0, oy)
    elif k == 1: cat(c, 0, oy, t)
    elif k == 3:
        car(c, 0, oy)
    c.restore()
    if k == 2:      # Kiko himself (toon rig in screen space)
        T.cx, T.cy, T.z = 540, 960, 1.0
        kp = pose('shock' if lift < 1 else 'excited', 'arms_up', look=(0, -0.8), o=0.5 if lift < 1 else 0.7)
        K.kiko(T, t, **dict(kp, x=540, y=GROUND - lift*s, s=s*0.95, legs=True))
    if k == 3:      # tiny Kiko on the ground for scale
        T.cx, T.cy, T.z = 540, 960, 1.0
        K.kiko(T, t, **pose('shock', 'hands_head', x=900, y=GROUND + 8, s=0.22, look=(-0.6, -0.8), o=0.7))
    c.save(); c.translate(540, GROUND); c.scale(s, s)
    cluster(c, 0, cy, R, n, t, attach=(0, oy + ay), maxdraw=260)
    c.restore()
    over = n >= need - 0.5
    col = GREEN if over else GOLD_
    pk = 1.0 + (0.1*math.exp(-(t - T_REV[line] - GROW[line])*6) if over else 0)
    counter(c, fmt(n), pk, col)
    pa = clamp((t - K.L(line))/0.2)
    if pa > 0:
        rrect(c, 140, 440, 800, 210, 36); c.set_source_rgba(0.08, 0.05, 0.14, 0.6*pa); c.fill()
    label(c, name, 540, 500, 92 if len(name) < 10 else 900/len(name)*1.3, '#ffffff', -0.02, back((t - K.L(line))/0.25, 1.6))
    label(c, sub, 540, 600, 56, '#2b2735' if False else '#ffffff', 0.0, back((t - K.L(line) - 0.15)/0.25, 1.6), lw=12)
    if over:
        kk = back((t - T_REV[line] - GROW[line])/0.25, 1.8)
        label(c, 'LIFT-OFF!', 850, 1400, 80*kk, GREEN, 0.08, 1.0) if k < 3 else None
    # the reason card (line 6, second half)
    if k == 3 and t >= K.at(6, 0.42):
        kk = back((t - K.at(6, 0.42))/0.3, 1.6)
        c.save(); c.translate(540, 1080); c.rotate(-0.05); c.scale(kk, kk)
        rrect(c, -430, -150, 860, 300, 40); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
        if kk > 0.05:
            label(c, '1 LITRE OF HELIUM', 540, 1030, 70*kk, '#3a3f8f', -0.05, 1.0, lw=12)
            label(c, '= LIFTS 1 GRAM', 540, 1140, 86*kk, RED, -0.05, 1.0, lw=14)

def sh_one(K, T, t, u):
    """line 1: one balloon holding a tiny 14 g weight (half an ounce)"""
    c = T.c
    sky_bg(c, t); ground(c)
    bob = 12*math.sin(t*2.5)
    wy = 1240 + bob
    cluster(c, 540, 820 + bob, 150, 1, t, attach=(540, wy - 40), wob=0)
    c.new_path(); c.move_to(470, wy + 60); c.line_to(495, wy - 40); c.line_to(585, wy - 40); c.line_to(610, wy + 60); c.close_path()
    outline_fill(c, '#9aa0b0', 8)
    label(c, '14 G', 540, wy + 12, 62, '#ffffff', 0, 1.0, lw=12)
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.kiko(T, t, **pose('confused', 'shrug', x=880, y=GROUND + 10, s=0.42, look=(-0.6, -0.6)))
    counter(c, '1', 1.0)
    k = back((t - K.at(1, 0.55))/0.3, 1.6)
    label(c, 'HALF AN OUNCE!', 540, 520, 84, GOLD_, -0.03, max(0.01, k))

PUNCH_BG = ('#ff5fa0', '#3a1060')
PUNCH_KIKO = pose('shock', 'arms_up', o=0.85, look=(-0.3, -0.8), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    # Kiko (drawn by punch at x=760, y=1900, s=1) hangs from the cluster with arms up: hands near (700-800, ~1350)
    cluster(c, 470, 820, 330, 260, 0.3, attach=(735, 1340), maxdraw=260)

def shots(K):
    P = dict(sub='TO LIFT ONE KID!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    for r in RUNGS:
        T_REV[r[0]] = K.at(r[0], 0.3 if r[0] != 5 else 0.6)
    T_REV[5] = K.at(5, 0.6)
    K.punch(0.0, '4,000 BALLOONS?!', **P)
    K.custom(1.3, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_one, sfx='swoop')
    K.custom(K.L(2), sh_ladder, sfx='swoop')
    for r in RUNGS[1:]:
        K.custom(K.L(r[0]), sh_ladder, sfx=None)
    tick = S.tick(); EXTRA_SFX[:] = []
    for line in (2, 3, 4, 5):
        d = GROW[line]; nt = int(8 + 4*d)
        EXTRA_SFX.extend([(T_REV[line] + d*j/nt, tick, 0.22) for j in range(nt)])
        EXTRA_SFX.append((T_REV[line] - 0.05, S.norm(S.drum_roll(d), 0.6), 0.10))
        EXTRA_SFX.append((T_REV[line] + d, S.norm(S.slide_whistle(0.6, True), 0.6), 0.16))
    K.sfx += [(T_REV[l] + GROW[l], 'chime4', 0.2) for l in (2, 3, 4, 5)]
    K.sfx += [(K.at(1, 0.55), 'pop', 0.2), (K.at(6, 0.42), 'pop2', 0.25)]
    t_end = K.L(7); K.punch(t_end, '4,000 BALLOONS?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 250, 1430, 'FLY AWAY!', '#3a8fd8', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 250, 1565, 'NO WAY!', '#ff4f6d', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def sh_lineup(K, T, t, u):
    """line 0: the hidden ladder, 4 loads with '?' balloon counts"""
    c = T.c
    grad(c, '#3a1f6a', '#a33b7a')
    names = ['PHONE', 'CAT', 'YOU', 'CAR']
    for i in range(4):
        y = 640 + i*170
        k = back((u + 0.15 - 0.1*i)/0.25, 1.6)
        if k <= 0.01: continue
        c.rectangle(90, y, 900, 130); c.set_source_rgba(0.1, 0.05, 0.2, 0.6); c.fill()
        c.rectangle(90, y, 900, 6); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
        label(c, names[i], 320, y + 75, 70*k, '#ffffff', 0, 1.0)
        label(c, '? BALLOONS', 720, y + 75, 62*k, GOLD_, 0, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.kiko(T, t, **pose('confused', 'shrug', x=880, y=1700, s=0.34, look=(-0.6, -0.6)))
    label(c, 'LIFT ME?', 540, 380, 150, '#ffffff', -0.03, 1.0)

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff5fa0', '#3a1060', spin=0.1)
    cluster(c, 470, 1020, 360, 260, 0.3, attach=(760, 1450), maxdraw=260)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=2010, s=0.9))
    big_text(c, 'HOW MANY', 540, 230, 170, max_w=1000)
    big_text(c, 'BALLOONS?!', 540, 430, 170, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 820, 700, 150, '4,000!', '#ff3d4f', 0.08)
