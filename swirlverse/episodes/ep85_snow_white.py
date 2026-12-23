# SPINE: ONE clear ice crystal lets a light beam pass straight through, so when it multiplies into a pile of millions
# of tiny crystals the beam bounces off every edge in every direction with all colours at once and the pile turns
# WHITE on screen; then a hole poked deep into that white snow glows BLUE, because ice soaks up the red light.
"""EP85 - Why Is Snow WHITE If Ice Is Clear? (Short, FORMATS.md WHY, winter optics)
Mandatory K.punch frame 0 ('SNOW ISN'T WHITE?!' / 'IT'S CLEAR ICE!' + giant clear crystal on a snow pile with a blue
glowing hole) and a seamless loop (loop=True).
Topic family: WINTER OPTICS / COLOUR OF SNOW (first snow-colour topic). Different family from today's earlier Shorts
(ep83 loudest animal: animals / sound; ep84 drive to the Moon: space distance) and today's long (animal lifespan).
Timely: Christmas week, snow in the US (our biggest audience).
Experiment (one variable): ONE OBJECT TURNS INTO MANY. The same clear crystal from shot 2 shrinks into a pile that
builds up crystal by crystal while the pile's colour goes from glass-clear to white live, so the answer is watched
happening (no stat card at all). Then a 'second twist' (blue hole) at ~70% to fight the late drop-off.
Gate score: curiosity 4, relatable 5, visual 4, fact certainty 5, freshness 3 = 21/25.
People wonder: 'why is snow white if ice is clear' is answered by Live Science, Popular Science (Jan 2026), Union
University 'Science Guys', HowStuffWorks, Gizmodo, CBS Pittsburgh 'Hey Ray' (search results 2026-12-23) - a classic
people-also-ask question that returns every snowfall.
Fresh angle: the same crystal becomes the pile on screen + the blue-hole second twist most answers skip.
Facts (checked 2026-12-23):
- Clear ice: light striking a smooth surface 'generally pass[es] straight through' (Live Science); a clear ice cube
  lets light 'go straight through it' (Popular Science).
- Snow: many irregular crystal surfaces, light 'reflects and scatters in all directions' and the reflected rays
  'include all of the composite wavelength colors of visible light', which look white (Live Science); 'snow isn't
  actually white. It's just tiny ice crystals', each crystal 'scatters the colors like a tiny prism', 'all those
  colors shine equally in all directions' (Popular Science, Mark Serreze, NSIDC).
- Blue: 'the red (long wavelengths) part of white light is absorbed by ice and the blue ... transmitted and
  scattered', 'the longer the path light travels in ice, the more blue it appears' (USGS FAQ); in holes in snow the
  light goes from yellowish through greenish-blue to 'vivid blue' (UAF Alaska Science Forum, 1986); water and ice
  'preferentially absorb more red light than blue light', NSIDC suggests at least a few feet for a tint (Live
  Science). So the script says 'a DEEP hole'.
- Left out: 'millions' is said as 'millions of tiny crystals' only loosely (a snow pile clearly holds that many);
  albedo 0.85 (one source only) not used."""
import math
import random
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait, why is snow white, if ice is clear?", cap="Why is SNOW WHITE if ICE is CLEAR?!", gap=0.2),
    dict(who=N, text="One ice crystal is clear. Light goes straight through.",
         cap="ONE ice crystal is CLEAR. Light goes STRAIGHT THROUGH!", gap=0.12),
    dict(who=N, text="But snow is millions of tiny crystals, with millions of edges.",
         cap="But SNOW is MILLIONS of tiny crystals!", gap=0.12),
    dict(who=N, text="Light bounces off every edge, in every direction, all colors at once.",
         cap="Light BOUNCES every direction, ALL COLORS at once!", gap=0.12),
    dict(who=N, text="All colors mixed together look white!", cap="ALL colors mixed = WHITE!", gap=0.12),
    dict(who=K_, text="So snow isn't really white?", cap="So snow isn't REALLY white?!", gap=0.12),
    dict(who=N, text="Nope! And poke a deep hole in it, the light inside glows blue.",
         cap="Poke a DEEP HOLE... the light glows BLUE!", gap=0.12),
    dict(who=N, text="Ice soaks up the red light, so the blue gets out.", cap="Ice soaks up RED, so BLUE gets out!", gap=0.15),
    dict(who=K_, text="Snow fort, or snowball fight?", cap="SNOW FORT or SNOWBALL FIGHT?!", gap=1.9),
]
META = dict(
    id='ep85_snow_white', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Is Snow WHITE If Ice Is Clear? \U0001F300 #Swirlverse",
    description=("Why is snow white if ice is clear? \u2744\ufe0f\n"
                 "\u2022 One ice crystal is clear: light goes straight through it.\n"
                 "\u2022 Snow is a huge pile of tiny crystals with countless edges. Light bounces off them in every direction, "
                 "with all its colors at once, and all colors mixed together look white.\n"
                 "\u2022 So snow isn't really white: it's clear ice playing tricks with light.\n"
                 "\u2022 Bonus: poke a deep hole in snow and the light inside glows blue, because ice soaks up red light "
                 "(that's why glaciers look blue too).\n"
                 "Snow fort or snowball fight? \U0001F447 Send this to someone who loves snow days!\n\n"
                 "Sources: Live Science, Popular Science (NSIDC), USGS, University of Alaska Fairbanks Alaska Science Forum.\n\n"
                 "#shorts #science #snow #winter #funfacts #swirlverse"),
    tags=['why is snow white', 'snow is not white', 'why is ice clear', 'why is snow white if ice is clear',
          'blue snow', 'why is glacier ice blue', 'winter science', 'snow science', 'light scattering',
          'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="why is snow white if ice is clear / colour of snow (clear ice lets light pass straight through - Live Science, Popular Science; many crystal surfaces scatter all colours in all directions = white - Live Science, Popular Science/NSIDC Serreze; deep holes in snow and glacier ice glow blue because ice absorbs red light - USGS, UAF Alaska Science Forum, Live Science/NSIDC)",
    category='winter optics / colour of snow',
    hook="K.punch 'SNOW ISN'T WHITE?!' / 'IT'S CLEAR ICE!' + giant clear crystal on a snow pile with a blue hole -> ONE clear crystal, light beam passes straight through -> the same crystal shrinks into a pile that builds up while beams bounce out in red/green/blue/yellow and the pile turns WHITE live -> Kiko 'not really white?' -> hole poked into a snowbank, light inside shifts yellow -> green-blue -> vivid blue with a RED bar shrinking by depth -> punch frame with SNOW FORT / SNOWBALL FIGHT chips (loop=True)",
)
GOLD_, RED, GREEN, BLUE, CYAN = '#ffd43b', '#ff3d4f', '#3fb950', '#3a7bff', '#4fd8ff'
RAY_COLS = ['#ff3d4f', '#ffd43b', '#3fb950', '#3a7bff', '#ff8a1f', '#b06bff']

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def snowfall(c, t, a=0.8, n=60):
    for i in range(n):
        x = (i*397.3 + 40*math.sin(t*0.8 + i)) % 1080; y = (i*211.7 + t*90*(1 + (i % 3)*0.4)) % 1920
        c.arc(x, y, 3 + (i % 3)*2, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.55*a); c.fill()

def glow(c, x, y, r, col, a=0.8):
    g = cairo.RadialGradient(x, y, r*0.2, x, y, r*2.2)
    g.add_color_stop_rgba(0, *hexc(col)[:3], a); g.add_color_stop_rgba(1, *hexc(col)[:3], 0)
    c.set_source(g); c.arc(x, y, r*2.2, 0, 2*math.pi); c.fill()

def crystal(T, x, y, r, rot=0.0, white=0.0, lw=7):
    """hexagonal ice plate: glass-clear (white=0) .. snow-white (white=1)"""
    c = T.c
    pts = [(x + r*math.cos(rot + k*math.pi/3), y + r*math.sin(rot + k*math.pi/3)) for k in range(6)]
    col = mixc('#bfeaff', '#ffffff', white)
    T.shape(pts, col, alpha=0.28 + 0.72*white, lw=lw)
    if r > 30:   # inner facet lines + shine
        inner = [(x + r*0.55*math.cos(rot + k*math.pi/3), y + r*0.55*math.sin(rot + k*math.pi/3)) for k in range(6)]
        T.stroke(inner + [inner[0]], lw=max(3, lw*0.5), col='#7fc8ee', alpha=0.7*(1 - white) + 0.25)
        T.stroke([(x - r*0.45, y - r*0.55), (x - r*0.1, y - r*0.75)], lw=max(4, lw*0.7), col='#ffffff', alpha=0.9)

def beam(c, pts, col, w=18, a=1.0, prog=1.0):
    """polyline light beam drawn up to fraction prog of its length, with a soft halo"""
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = sum(math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in segs); left = L*clamp(prog)
    if left <= 0: return
    path = [pts[0]]
    for a_, b in segs:
        d = math.hypot(b[0] - a_[0], b[1] - a_[1])
        if left >= d: path.append(b); left -= d
        else: f = left/d; path.append((a_[0] + (b[0] - a_[0])*f, a_[1] + (b[1] - a_[1])*f)); break
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, al in ((w*2.6, 0.22), (w, 1.0)):
        c.new_path(); c.move_to(*path[0])
        for p in path[1:]: c.line_to(*p)
        c.set_source_rgba(*hexc(col)[:3], al*a); c.set_line_width(lw); c.stroke()
    c.restore()

def sun(T, x, y, r, t):
    glow(T.c, x, y, r, '#ffe27a', 0.7)
    T.shape(star(x, y, r*1.25, r*1.05, 14, rot=t*0.3), '#ffd43b', line=False)
    T.shape(ellipse_pts(x, y, r, r, 40), '#ffe066', shadow='#ffb82e', shade_dir=(1, 0.4), shade_w=0.3, lw=7)

# pile of crystals: deterministic positions inside a mound, sorted so they fill in bottom-up
_rng = random.Random(85)
PILE = []
while len(PILE) < 150:
    x = _rng.uniform(150, 930); y = _rng.uniform(900, 1560)
    top = 1560 - 620*math.exp(-((x - 540)/300.0)**2)
    if y > top: PILE.append((x, y, _rng.uniform(26, 44), _rng.uniform(0, 1)))
PILE.sort(key=lambda p: (-p[1] + 0.25*abs(p[0] - 540)))

def pile(T, n, white, t=0.0):
    c = T.c
    k = int(n)
    # base mound body fades from clear to white
    mound = [(120, 1580)] + [(x, 1560 - 620*math.exp(-((x - 540)/300.0)**2) - 10) for x in range(120, 961, 30)] + [(960, 1580)]
    T.shape(mound, mixc('#bfeaff', '#ffffff', white), alpha=clamp(k/150)*(0.15 + 0.85*white), lw=8)
    for j, (x, y, r, rr) in enumerate(PILE[:k]):
        crystal(T, x, y, r, rot=rr, white=white, lw=4)

def snowbank(T, t, hole_d, glowk=1.0, out=0.0):
    """cross-section of a snowbank, hole of depth hole_d (0..1) poked down from the top"""
    c = T.c
    top = 640; bot = 1600
    bank = [(0, bot), (0, top + 40)] + [(x, top + 25*math.sin(x/120.0)) for x in range(0, 1081, 40)] + [(1080, bot)]
    T.shape(bank, '#f4f8ff', shadow='#d6e4f5', shade_dir=(0, 1), shade_w=0.35, lw=8)
    # layer lines
    for yy in (900, 1150, 1400):
        T.stroke([(40, yy), (1040, yy + 10)], lw=4, col='#d6e4f5', alpha=0.8)
    hx, hw = 470, 120
    y1 = top + 20 + (bot - 140 - top)*hole_d
    if hole_d > 0.01:
        # glowing light inside the hole: yellowish at the top -> greenish-blue -> vivid blue at depth
        g = cairo.LinearGradient(0, top, 0, bot - 120)
        g.add_color_stop_rgb(0.0, *hexc('#fff2b8')[:3]); g.add_color_stop_rgb(0.35, *hexc('#b8f0c8')[:3])
        g.add_color_stop_rgb(0.65, *hexc('#5ad0e6')[:3]); g.add_color_stop_rgb(1.0, *hexc('#1f6dff')[:3])
        c.save(); c.rectangle(hx - hw/2, top + 10, hw, y1 - top - 10); c.arc(hx, y1, hw/2, 0, math.pi)
        c.set_source(g); c.fill(); c.restore()
        c.save(); c.set_source_rgb(*LINE); c.set_line_width(7)
        c.move_to(hx - hw/2, top + 12); c.line_to(hx - hw/2, y1); c.arc_negative(hx, y1, hw/2, math.pi, 0); c.line_to(hx + hw/2, top + 12); c.stroke(); c.restore()
        # blue glow bleeding into the snow around the deep part
        if hole_d > 0.45:
            glow(c, hx, y1 - 60, 110, '#3a8bff', 0.35*glowk*clamp((hole_d - 0.45)/0.4))
    # stick that pokes the hole (pulled out afterwards so the glow is visible)
    so = -1000*out
    if out < 0.99: T.shape([(hx - 14, y1 - 10 + so), (hx + 14, y1 - 10 + so), (hx + 30, top - 170 + so), (hx + 2, top - 170 + so)], '#8a5a2b', shadow='#6b4320', lw=6)

def depth_bars(c, x, y0, y1, k):
    """R/G/B bars at 3 depths: red shrinks as light goes deeper"""
    if k <= 0.01: return
    rows = [(y0, (1.0, 0.95, 0.9)), ((y0 + y1)/2, (0.45, 0.85, 0.95)), (y1, (0.08, 0.45, 1.0))]
    for j, (yy, (r, g, b)) in enumerate(rows):
        a = clamp(k*3 - j)
        if a <= 0: continue
        for m, (v, col) in enumerate(((r, RED), (g, GREEN), (b, BLUE))):
            bx = x + m*70
            c.rectangle(bx, yy - 150*v*a, 52, 150*v*a); c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve()
            c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()

# ------------------------------------------------------------------ shots
def sh_one(K, T, t, u):
    """lines 0-1: ONE clear crystal, a beam goes straight through"""
    c = T.c
    grad(c, '#0d1f5a', '#3a78c8')
    snowfall(c, t, 0.5)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*min(u, 4)/4
    sun(T, 120, 300, 70, t)
    cx, cy = 560, 880
    # beam: enters from the left, passes straight through, exits right (tiny refraction kink)
    tb = t - K.at(1, 0.45)
    prog = clamp(tb/0.9) if tb > 0 else 0.0
    beam(c, [(0, 820), (cx - 240, 860), (cx + 240, 900), (1080, 940)], '#fff6c8', 22, 1.0, prog)
    crystal(T, cx, cy, 250, rot=0.1 + 0.05*math.sin(t*0.8), white=0.0, lw=9)
    if prog > 0.99:
        label(c, 'STRAIGHT THROUGH!', 540, 1180, 84, GOLD_, -0.02, back((tb - 0.9)/0.25, 1.7))
    label(c, 'ONE ICE CRYSTAL', 540, 470, 92, '#ffffff', 0.0, back((t - K.S(1))/0.25, 1.7) if t >= K.S(1) else 0)
    q = K.S(1) - 0.2
    if t < q:
        label(c, 'SNOW = WHITE', 540, 330, 96, '#ffffff', -0.03, 1.0)
        label(c, 'ICE = CLEAR ?!', 540, 480, 96, CYAN, 0.03, 1.0)
    P = pose('shock', 'hands_head', look=(0.3, -0.6)) if t < K.S(1) else pose('happy', 'wave', look=(0.2, -0.6))
    K.kiko(T, t, **dict(P, x=850, y=1640, s=0.48))

def sh_pile(K, T, t, u):
    """lines 2-4: the crystal shrinks into a pile, beams bounce out in all colours, the pile turns WHITE"""
    c = T.c
    grad(c, '#0d1f5a', '#3a78c8')
    snowfall(c, t, 0.4)
    T.cx, T.cy, T.z = 540, 960, 1.0
    sun(T, 120, 300, 70, t)
    t2, t3, t4 = K.S(2), K.S(3), K.S(4)
    # 1) the big crystal shrinks into its place in the pile
    sk = ease((t - t2 + 0.1)/0.7)
    n = 24 + 126*ease((t - t2 - 0.3)/(K.E(2) - t2 - 0.1))
    white = ease((t - K.at(3, 0.3))/(K.at(4, 0.6) - K.at(3, 0.3)))
    pile(T, n, white, t)
    bx, by, br, brr = PILE[0]
    crystal(T, 560 + (bx - 560)*sk, 880 + (by - 880)*sk, 250 + (br - 250)*sk, rot=0.1 + (brr - 0.1)*sk, white=white, lw=9 - 5*sk)
    # 2) beams: one white beam in, bounces between crystals, colours fly out everywhere
    tb = t - K.at(3, 0.05)
    if tb > 0:
        hits = [(PILE[j][0], PILE[j][1]) for j in (40, 12, 77, 5, 101)]
        beam(c, [(130, 330), hits[0], hits[1], hits[2], hits[3]], '#fff6c8', 14, 1.0, clamp(tb/0.9))
        for m in range(6):
            a = -math.pi*0.95 + m*math.pi*0.38
            p0 = hits[m % 5]
            L = 900
            p1 = (p0[0] + L*math.cos(a), p0[1] + L*math.sin(a))
            beam(c, [p0, p1], RAY_COLS[m], 12, 0.9, clamp((tb - 0.6 - 0.12*m)/0.6))
    label(c, 'MILLIONS OF CRYSTALS', 540, 470, 80, '#ffffff', 0.0, back((t - t2 - 0.4)/0.25, 1.7) if t < t3 else 0)
    if t >= t3 and t < t4:
        label(c, 'EVERY DIRECTION!', 540, 470, 90, GOLD_, -0.02, back((t - t3 - 0.2)/0.25, 1.7))
    if t >= t4:
        # colour chips merge into WHITE
        f = ease((t - t4)/0.7)
        for m in range(6):
            a = m*math.pi/3 + t*0.5
            x = 540 + (1 - f)*230*math.cos(a); y = 560 + (1 - f)*120*math.sin(a)
            c.arc(x, y, 42, 0, 2*math.pi); c.set_source_rgba(*hexc(RAY_COLS[m])[:3], 1 - f); c.fill()
        label(c, 'ALL COLORS = WHITE!', 540, 780, 92, '#ffffff', -0.02, back((t - t4 - 0.4)/0.25, 1.7))
        glow(c, 540, 560, 70, '#ffffff', 0.9*f)
    K.kiko(T, t, **pose('shock', 'hands_head', x=900, y=1660, s=0.42, look=(-0.6, -0.4), o=0.7))

def sh_kiko(K, T, t, u):
    """line 5: Kiko holding a snowball, close"""
    c = T.c
    grad(c, '#1a3a8a', '#7ab4ea')
    snowfall(c, t, 0.8)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.04*min(u, 1.5)
    T.shape([(0, 1920), (0, 1380)] + [(x, 1380 + 30*math.sin(x/150.0)) for x in range(0, 1081, 40)] + [(1080, 1920)],
            '#f4f8ff', shadow='#d6e4f5', shade_dir=(0, 1), lw=8)
    K.kiko(T, t, **pose('shock', 'shrug', x=540, y=1780, s=0.85, look=(0, -0.3), o=0.7))
    label(c, 'NOT REALLY WHITE?!', 540, 330, 100, '#ffffff', -0.03, back((u - 0.1)/0.25, 1.7))

def sh_hole(K, T, t, u):
    """lines 6-7: poke a deep hole, the light inside glows blue; red bar shrinks with depth"""
    c = T.c
    grad(c, '#1a3a8a', '#7ab4ea')
    snowfall(c, t, 0.5)
    T.cx, T.cy, T.z = 540, 960, 1.0
    t6, t7 = K.S(6), K.S(7)
    d = ease((t - K.at(6, 0.3))/(K.E(6) - K.at(6, 0.3) + 0.3))
    snowbank(T, t, d, out=ease((t - K.at(6, 0.72))/0.45))
    kk = back((t - t7)/0.3, 1.4) if t >= t7 else 0
    if kk > 0.01:
        c.save(); c.rectangle(660, 760, 360, 760); c.set_source_rgba(0.05, 0.04, 0.12, 0.8); c.fill(); c.restore()
        depth_bars(c, 735, 920, 1440, ease((t - t7)/1.2))
        label(c, 'TOP', 840, 962, 52, '#ffffff', 0, kk)
        label(c, 'DEEP', 840, 1482, 52, CYAN, 0, kk)
        label(c, 'RED GETS SOAKED UP!', 540, 360, 84, RED, -0.02, kk)
    else:
        label(c, 'POKE A DEEP HOLE...', 540, 360, 86, '#ffffff', -0.02, back((t - t6 - 0.1)/0.25, 1.7))
    if d > 0.85:
        label(c, 'IT GLOWS BLUE!', 540, 210, 100, CYAN, 0.03, back((t - K.at(6, 0.85))/0.25, 1.7))
    K.kiko(T, t, **pose('shock', 'hands_head', x=210, y=665, s=0.36, look=(0.6, 0.5), o=0.7))

PUNCH_BG = ('#3a78c8', '#0a1240')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    snowfall(c, 0.3, 0.7, 40)
    # snow pile (white) with a glowing blue hole, big clear crystal floating above
    mound = [(60, 1500)] + [(xx, 1500 - 380*math.exp(-((xx - 420)/260.0)**2)) for xx in range(60, 1021, 30)] + [(1020, 1500)]
    T.shape(mound, '#ffffff', shadow='#d6e4f5', shade_dir=(0, 1), shade_w=0.3, lw=8)
    g = cairo.LinearGradient(0, 1180, 0, 1440)
    g.add_color_stop_rgb(0, *hexc('#b8f0c8')[:3]); g.add_color_stop_rgb(1, *hexc('#1f6dff')[:3])
    c.save(); c.rectangle(370, 1180, 100, 220); c.arc(420, 1400, 50, 0, math.pi); c.set_source(g); c.fill(); c.restore()
    glow(c, 420, 1360, 80, '#3a8bff', 0.35)
    crystal(T, 420, 820, 230, rot=0.1, white=0.0, lw=9)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub="IT'S CLEAR ICE!", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, "SNOW ISN'T WHITE?!", **P)
    K.custom(K.S(0) + 1.1, sh_one, sfx='swoop')
    K.custom(K.L(2), sh_pile, sfx='swoop')
    K.custom(K.L(5), sh_kiko, sfx='swoop')
    K.custom(K.L(6), sh_hole, sfx='swoop')
    K.sfx += [(K.at(1, 0.45) + 0.9, 'chime', 0.2), (K.S(4) + 0.4, 'chime4', 0.22), (K.at(6, 0.85), 'chime4', 0.22),
              (K.S(7), 'pop', 0.2)]
    t_end = K.L(8); K.punch(t_end, "SNOW ISN'T WHITE?!", **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 330, 1470, 'SNOW FORT!', '#3a7bff', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 330, 1605, 'SNOWBALL FIGHT!', '#ff3d4f', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a78c8', '#0a1240', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    snowfall(c, 0.3, 0.6, 40)
    mound = [(0, 1920), (0, 1700)] + [(xx, 1700 - 300*math.exp(-((xx - 360)/280.0)**2)) for xx in range(0, 1081, 30)] + [(1080, 1920)]
    T.shape(mound, '#ffffff', shadow='#d6e4f5', shade_dir=(0, 1), shade_w=0.3, lw=8)
    crystal(T, 330, 1060, 250, rot=0.1, white=0.0, lw=10)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=790, y=1920, s=0.95, o=0.85, look=(-0.6, -0.4), blink=False))
    big_text(c, "SNOW ISN'T", 540, 240, 190, max_w=1000)
    big_text(c, 'WHITE?!', 540, 450, 230, hl=0, hl_col=GOLD_, max_w=1000)
    emoji_burst(c, 300, 720, 140, 'CLEAR ICE!', '#3a7bff', -0.08)
