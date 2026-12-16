# SPINE: Kiko does the same jump on weaker and weaker worlds, so each jump lasts longer, until on a tiny comet gravity
# can't hold him and he never comes down.
"""EP66 - Where Could You Jump and NEVER Come Down? (Short, FORMATS.md 4d "YOU" EXTREME + ladder)
Topic family: space / gravity (escape speed). Yesterday's Shorts were animal hearts, earworms and Santa speed -> different.
Not a variant of ep34 (weight in pounds on every planet): different question (jump time, escape speed, a real lander's bounce).
Experiment (one variable): REAL-TIME RACE. Three Kikos jump at the same moment and the clocks run in true seconds, so the
viewer really waits ~10 s for the Pluto one to land.
Gate: curiosity 5, relatable 4, visual 5, certainty 4, freshness 3 = 21/25.
Facts (checked 2026-12-16):
- Same legs, same take-off speed, spacesuit weight ignored. Moon ~3 m / 10 ft, ~4 s; Pluto ~7.6 m / 25 ft, 9-10 s
  (ScienceAlert / Business Insider). Moon 3.6 m, ~4 s; Pluto 9 m from a 60 cm jump (Sky at Night, Space.com).
  Our animation: 0.5 m (20 in) jump = 3.13 m/s = 7 mph -> Earth 0.64 s, Moon 3.9 s / 3.0 m, Pluto 10.1 s / 7.9 m.
- Comet 67P escape velocity ~1 m/s = 2.2 mph, 'you could trip off the comet and never return' (Universe Today);
  'you'd just float off into the void of space' (ScienceAlert). 7 mph > 2 mph.
- Philae, 12 Nov 2014: first bounce lasted 1 h 50 min and travelled ~1 km at 38 cm/s (ESA; ScienceDaily reprint).
Generic drawings only: no agency logos, no real people."""
import math
import numpy as np
import sound as S
from shortkit import *
from thumbkit import burst, big_text, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Where could you jump, and never come down?", cap="Where could you JUMP, and NEVER come down?", gap=0.1),
    dict(who=N, text="Same jump, three worlds. Go!", cap="Same jump, THREE worlds. GO!", gap=0.12),
    dict(who=N, text="Earth? Down in under a second.", cap="EARTH? Down in under a second.", gap=0.1),
    dict(who=N, text="The Moon? Ten feet up, four seconds!", cap="The MOON? 10 feet up, 4 SECONDS!", gap=0.15),
    dict(who=K_, text="Hey! Pluto me is still up here!", cap="Hey! PLUTO me is STILL up here!", gap=0.12),
    dict(who=N, text="Twenty five feet high! And ten whole seconds in the air!", cap="25 feet HIGH! And TEN whole seconds in the air!", gap=0.55),
    dict(who=N, text="But on this tiny comet? You never come down!", cap="But on this tiny COMET? You NEVER come down!", gap=0.12),
    dict(who=N, text="It lets go at two miles an hour. Your jump does seven!", cap="It lets go at 2 miles an hour. Your jump does SEVEN!", gap=0.12),
    dict(who=N, text="In 2014, a real robot bounced here for nearly two hours!", cap="In 2014, a REAL robot BOUNCED here for nearly 2 HOURS!", gap=0.12),
    dict(who=K_, text="So, how do I get home? Would you jump? Comment below!", cap="So... how do I get HOME? Would YOU jump? Comment below!", gap=1.2),
]
META = dict(
    id='ep66_jump_into_space', loop=True, follow=False, our_set='space', par_set='space', our_palette=OUR, par_palette=PAR,
    title="Where Could You Jump and NEVER Come Down? \U0001F300 #Swirlverse",
    description=("Where could you jump and never come down? Same jump, different worlds! ☄️\n"
                 "• Earth: back down in under a second\n"
                 "• The Moon: about 10 feet (3 m) up, about 4 seconds\n"
                 "• Pluto: about 25 feet (7.6 m) up, about 10 seconds\n"
                 "• Comet 67P: you never come down! Its escape speed is only about 2 mph (1 m/s). A normal jump leaves the "
                 "ground at about 7 mph (3 m/s).\n"
                 "In November 2014 the European lander Philae touched down on that comet and bounced for 1 hour 50 minutes "
                 "before touching it again.\n"
                 "The clocks in the race run in real time. Numbers are for a 20 inch (50 cm) jump and ignore a heavy spacesuit.\n"
                 "Would YOU jump? Comment below \U0001F447\n\n"
                 "Sources: ESA, ScienceAlert, Space.com, BBC Sky at Night Magazine, Universe Today.\n\n"
                 "#shorts #science #space #gravity #sciencefacts #swirlverse"),
    tags=['how high can you jump on the moon', 'jump on pluto', 'jump off a comet', 'gravity on other planets', 'escape velocity',
          'comet 67p', 'philae lander', 'low gravity', 'space facts', 'planets', 'science shorts', 'science facts', 'swirlverse', 'animation'],
    topic="where could you jump and never come down / same-jump hang-time race (Earth 0.6 s, Moon ~10 ft ~4 s, Pluto ~25 ft ~10 s - ScienceAlert, Sky at Night, Space.com; comet 67P escape speed ~1 m/s 2 mph - Universe Today; Philae bounced 1 h 50 min Nov 2014 - ESA)",
    category='space / gravity + escape speed',
)
DROPS = []
EXTRA_SFX = []
GOLD = '#ffd43b'; ICE = '#8ff0ff'; RED = '#ff4a5f'
V0 = 3.13
WORLDS = [('EARTH', 9.81), ('MOON', 1.62), ('PLUTO', 0.62)]
AIR = [2*V0/g for _, g in WORLDS]
TGO = [0.0]

def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()

def stars(T, t, n=90, seed=3, drift=0.0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x, y, r = rng.uniform(0, 1080), rng.uniform(0, 1920), rng.uniform(2.5, 6)
        T.dot(x, (y + drift*(0.5 + r/6)) % 1920, r*(0.8 + 0.3*math.sin(t*3 + i)), '#ffffff')

def dome(T, P):
    """glass bubble helmet around Kiko's head (follows rot / scale)"""
    s, rot = P['s'], P.get('rot', 0.0); cx, cy = 0, -545
    X = P['x'] + (cx*math.cos(rot) - cy*math.sin(rot))*s; Y = P['y'] + (cx*math.sin(rot) + cy*math.cos(rot))*s
    R = 245*s; lw = max(4, 9*min(1, s*1.3))
    T.shape(ellipse_pts(X, Y, R, R, 50), '#bfefff', lw=0, line=False, alpha=0.16)
    c = T.c; x, y = T.xf((X, Y)); R2 = R*T.z
    c.new_path(); c.arc(x, y, R2, 0, 2*math.pi); c.set_source_rgb(*LINE); c.set_line_width(lw*1.9); c.stroke()
    c.arc(x, y, R2, 0, 2*math.pi); c.set_source_rgb(0.85, 0.97, 1); c.set_line_width(lw*0.8); c.stroke()
    c.arc(x, y, R2*0.84, math.pi*1.1, math.pi*1.35); c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(lw*1.3); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.new_path()

def skiko(K, T, t, helmet=True, **P):
    K.kiko(T, t, **P)
    if helmet: dome(T, P)

FLY = dict(legL=(-34, -42), legR=(30, -14))
def flykiko(K, T, t, x, y, s, rot, emo='shock', **kw):
    P = pose(emo, 'arms_up', x=x, y=y, s=s, rot=rot, look=(0.3, 0.8), **FLY); P['sweat'] = False; P.update(kw)
    skiko(K, T, t, **P)

def lobe(x, y, r, seed, rot=0.0, sy=0.85):
    rng = np.random.default_rng(seed); ks = rng.uniform(0.88, 1.1, 14); out = []
    for i in range(56):
        a = i/56*2*math.pi; q = i/4.0; j = int(q); f = ease(q - j); k = ks[j % 14]*(1 - f) + ks[(j + 1) % 14]*f
        px, py = r*k*math.cos(a), r*sy*k*math.sin(a)
        out.append((x + px*math.cos(rot) - py*math.sin(rot), y + px*math.sin(rot) + py*math.cos(rot)))
    return out

def comet(T, x, y, s, t=0, face=None):
    """two-lobed comet. (x, y) = top of the big lobe where Kiko stands"""
    for i in range(5):                                           # soft gas jets
        a = -2.5 + i*0.42; L = (620 + 60*math.sin(t*2 + i))*s
        bx, by = x + 330*s, y + 330*s
        T.flat([(bx, by), (bx + L*1.5*math.cos(a - 0.07), by + L*1.5*math.sin(a - 0.07)), (bx + L*1.5*math.cos(a + 0.07), by + L*1.5*math.sin(a + 0.07))], '#bfe6ff', 0.10)
    cy = y + 330*s
    T.shape(lobe(x + 560*s, cy - 70*s, 300*s, 5, 0.5), '#9a8fb5', shadow='#6b6088', shade_dir=(1, 0.8), shade_w=0.22, lw=9)
    T.shape([(x + 150*s, cy - 190*s), (x + 420*s, cy - 170*s), (x + 440*s, cy + 130*s), (x + 150*s, cy + 220*s)], '#8d82a8', lw=0, line=False)
    T.shape(lobe(x, cy, 430*s, 9, 0.0, 0.78), '#a99dc6', shadow='#74689a', shade_dir=(1, 0.8), shade_w=0.2, lw=9)
    for (dx, dy, r) in ((-230, -60, 62), (150, 120, 80), (-70, 190, 48), (230, -110, 40), (620, -150, 50), (520, 40, 62)):
        T.shape(ellipse_pts(x + dx*s, cy + dy*s, r*s, r*0.62*s, 24), '#7d719f', lw=max(4, 6*s))
    if face is not None:
        for sx in (-1, 1):
            ex, ey = x + sx*95*s, cy - 40*s
            T.shape(ellipse_pts(ex, ey, 62*s, 66*s, 30), '#ffffff', lw=8); T.dot(ex + face[0]*24*s, ey + face[1]*26*s, 20*s)
            T.stroke([(ex - 60*s, ey - 92*s + sx*18*s), (ex + 60*s, ey - 92*s - sx*18*s)], lw=11)
        T.shape(ellipse_pts(x, cy + 95*s, 42*s, 34*s, 24), '#4a2a4a', lw=8)

# ------------------------------------------------------------------ punch / loop frame
def punchshot(K, T, t, u):
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    g = cairo.RadialGradient(540, 950, 50, 540, 950, 1250)
    g.add_color_stop_rgb(0, *hexc('#7a3cff')[:3]); g.add_color_stop_rgb(1, *hexc('#120830')[:3]); c.set_source(g); c.paint()
    stars(T, t, 70)
    T.cx = 540 + 6*math.sin(u*40)*math.exp(-u*3); T.z = 1.0 + 0.025*min(u, 1.5)
    comet(T, 330, 1400, 0.8, t)
    for i in range(6):                                           # dashed launch trail
        T.stroke([(415 + i*7, 1400 - i*34), (419 + i*7, 1382 - i*34)], lw=16, col=GOLD)
    up = 26*min(u, 1.5)
    flykiko(K, T, t, 500, 1270 - up, 0.98, 0.13)
    for (x, y0, y1) in ((235, 900, 1080), (165, 1050, 1180), (860, 960, 1150), (930, 800, 930)): T.stroke([(x, y0), (x, y1)], lw=13, col='#ffffff', alpha=0.8)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, '1 JUMP = SPACE', 540, 290, 128, '#ffffff', -0.03, 1 + 0.02*math.sin(u*6))
    label(c, 'NEVER COMES DOWN!', 540, 435, 92, GOLD, 0.02)

# ------------------------------------------------------------------ the real-time race
GY, PX = 1545, 116.0          # ground line, pixels per metre
def jy(i, tt):
    """height in metres after tt seconds on world i"""
    g = WORLDS[i][1]; return max(0.0, V0*tt - g*tt*tt/2) if 0 < tt < AIR[i] else 0.0

def panel(K, T, t, i):
    c = T.c; x0 = i*360; xc = x0 + 180; tt = t - TGO[0]
    c.save(); c.new_path(); c.rectangle(x0, 0, 360, 1920); c.clip()
    if i == 0:
        for k, col in enumerate(OUR['sky']): T.flat(rect(x0, k*270, 360, 272), col)
        T.shape([(x0 + 40, 800), (x0 + 60, 755), (x0 + 130, 730), (x0 + 200, 755), (x0 + 220, 800)], '#ffffff', lw=6)
        T.shape([(x0 + 160, 1080), (x0 + 185, 1040), (x0 + 250, 1020), (x0 + 310, 1045), (x0 + 330, 1080)], '#ffffff', lw=6)
        T.shape(rect(x0 - 30, GY - 8, 420, 500), '#5cc46b', lw=8)
    elif i == 1:
        T.flat(rect(x0, 0, 360, 1920), '#191536')
        for k in range(24): T.dot(x0 + (k*97) % 350, 60 + (k*211) % 1350, 3 + k % 3, '#ffffff')
        T.shape(ellipse_pts(x0 + 85, 640, 52, 52, 30), '#4fa4ff', lw=6); T.shape([(x0 + 60, 620), (x0 + 100, 612), (x0 + 95, 650), (x0 + 70, 660)], '#5cc46b', lw=0, line=False)
        T.shape(rect(x0 - 30, GY - 8, 420, 500), '#c9c8d8', lw=8)
        for (dx, r) in ((70, 34), (290, 26)): T.shape(ellipse_pts(x0 + dx, GY + 110, r, r*0.4, 18), '#9c9ab2', lw=5)
    else:
        T.flat(rect(x0, 0, 360, 1920), '#3a1458'); T.flat(rect(x0, 900, 360, 700), '#51206f')
        for k in range(20): T.dot(x0 + (k*113) % 350, 50 + (k*187) % 1300, 3 + k % 3, '#ffffff')
        T.shape(ellipse_pts(x0 + 290, 1180, 66, 66, 30), '#b9a6a0', shadow='#8d7a78', lw=6)
        T.shape(rect(x0 - 30, GY - 8, 420, 500), '#f3d9bd', lw=8)
        T.shape([(x0 + 40, GY + 10), (x0 + 110, GY - 70), (x0 + 150, GY + 10)], '#dff3ff', lw=6)
    # ruler ticks for the record heights
    for h_, txt in ((3.05, '10 FT'), (7.62, '25 FT')):
        if (h_ < 4 and i == 1 and tt > 1.3) or (h_ > 4 and i == 2 and tt > 4.3):
            yy = GY - h_*PX; k = back((tt - (1.3 if i == 1 else 4.3))/0.3, 1.6)
            T.stroke([(x0 + 10, yy), (x0 + 350, yy)], lw=8, col=GOLD); label(c, txt, x0 + 265 if i == 1 else x0 + 92, yy + 52, 62*1.0, GOLD, 0, k)
    h = jy(i, tt); up = 0 < tt < AIR[i]
    sh = 70*(1 - min(h, 7.9)/11)
    T.flat(ellipse_pts(xc, GY + 8, sh, sh*0.22, 20), '#000000', 0.25)
    y = GY + 8 - h*PX
    if tt <= 0: P = pose('excited', 'rest', sq=1 - 0.2*ease((tt + 0.55)/0.4), look=(0, -0.6))
    elif up: P = pose('shock' if i else 'excited', 'arms_up', look=(0, 0.7 if i else -0.5), rot=0.10*math.sin(tt*1.3)*(i > 0), **FLY)
    else: P = pose('confused' if i == 0 else 'happy', 'shrug' if i == 0 else 'rest', sq=land_sq(tt, AIR[i]), look=(0.8, -0.8) if i < 2 else (0, 0))
    P['sweat'] = False; P.update(x=xc, y=y, s=0.34)
    skiko(K, T, t, helmet=i > 0, **P)
    u = tt - AIR[i]
    if 0 <= u < 0.4:
        for s_ in (-1, 1):
            for q in range(3): T.dot(xc + s_*(50 + 150*u + q*24), GY - 10 - q*14 - 50*u, 18*(1 - u/0.4), '#ffffff')
    c.restore()
    label(c, WORLDS[i][0], xc, 1625, 72, '#ffffff', 0)
    val = clamp(tt, 0, AIR[i])
    done = tt >= AIR[i]
    k = 1 + 0.35*math.exp(-u*7) if done else 1
    label(c, f'{val:.1f}', xc, 235, 132, GOLD if done else '#ffffff', 0, k)
    label(c, 'SECONDS', xc, 325, 50, '#ffffff', 0, 1, FONT, 9)

def sh_race(K, T, t, u):
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    for i in range(3): panel(K, T, t, i)
    for x in (360, 720): T.stroke([(x, -20), (x, 1940)], lw=14, col='#1b1422')
    tt = t - TGO[0]
    if tt < 0:
        label(c, 'SAME JUMP!', 540, 720, 170, GOLD, -0.04, back((u + 0.12)/0.28, 1.6))
        label(c, 'WHO LANDS LAST?', 540, 890, 104, '#ffffff', 0.02, back((u - 0.3)/0.28, 1.6))
    elif tt < 0.55: label(c, 'GO!', 540, 760, 260, GOLD, -0.06, back(tt/0.15, 1.6)*(1 - ease((tt - 0.4)/0.15)))
    if tt > AIR[2]: label(c, 'PLUTO WINS!', 540, 760, 160, GOLD, -0.04, back((tt - AIR[2])/0.2, 1.7))

def sh_pluto(K, T, t, u):
    """close-up: still hanging above Pluto, the same real clock"""
    c = T.c; tt = t - TGO[0]; T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#2a0d45', '#7a3a8a'); stars(T, t, 60, 8, drift=(tt - 5)*20)
    gy = 1600 + 25*(jy(2, tt) - 7.9)*-1
    T.shape([(-100, gy)] + [(x, gy - 30*math.sin(x/210 + 1)) for x in range(-100, 1250, 50)] + [(1250, 2200), (-100, 2200)], '#f3d9bd', lw=9)
    for (x, w, h) in ((130, 120, 110), (900, 150, 140), (700, 80, 60)): T.shape([(x - w/2, gy + 20), (x, gy - h), (x + w/2, gy + 20)], '#dff3ff', lw=7)
    T.shape(ellipse_pts(900, 560, 110, 110, 40), '#b9a6a0', shadow='#8d7a78', lw=8)
    flykiko(K, T, t, 520, 1440 + 14*math.sin(t*2.2), 1.08, 0.12*math.sin(t*1.5), emo='excited', look=(0.1, 0.2))
    label(c, f'{tt:.1f}', 540, 270, 220, '#ffffff'); label(c, 'SECONDS... STILL UP!', 540, 425, 84, GOLD, -0.02, back((u + 0.05)/0.25, 1.5))

# ------------------------------------------------------------------ comet shots
def space_bg(T, c, t, a='#1a1250', b='#0a0624', drift=0):
    grad(c, a, b); stars(T, t, 90, 4, drift)

def sh_leap(K, T, t, u):
    """crouch, hop, and he just keeps going"""
    c = T.c; d = K.E(6) - K.L(6); tj = 0.55*d*0.75
    T.cx, T.cy, T.z = 540, 960, 1.0
    space_bg(T, c, t)
    z = ease((u - tj)/1.6); T.z = 1.15 - 0.35*z; T.cy = 1060 - 150*z
    comet(T, 420, 1420, 0.95, t)
    if u < tj:
        skiko(K, T, t, **pose('excited', 'rest', x=420, y=1432, s=0.62, sq=1 - 0.25*ease((u - tj + 0.4)/0.35), look=(0.3, -0.8)))
    else:
        v = u - tj; x, y = 420 + 95*v, 1432 - 420*v
        for q in range(9):
            w = v*q/9; T.dot(420 + 95*w, 1432 - 420*w - 20, 9, GOLD)
        flykiko(K, T, t, x, y, 0.62*(1 - 0.10*v), 0.12 + 0.25*v)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'COMET 67P', 540, 270, 140, ICE, -0.02, back((u - 0.15)/0.28, 1.6))
    t2 = K.at(6, 0.6) - K.L(6)
    label(c, 'NEVER COMES DOWN!', 540, 415, 94, GOLD, 0.02, back((u - t2)/0.28, 1.7))

def sh_grip(K, T, t, u):
    """the comet's gravity as a weak hand: it grabs his shoe and slips off"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    space_bg(T, c, t, '#3a1a6a', '#0f0730')
    t2 = K.at(7, 0.6) - K.L(7)
    held = u < t2; v = max(0.0, u - t2)
    pull = 25*math.sin(u*14) if held else 0
    fx, fy = 610, 1130 + pull*0.6 - 105*(1 - math.exp(-5*v)) - 35*v
    comet(T, 400, 1330, 0.85, t, face=(0.5, -0.8))
    a = (560, 1390)
    b = (fx - 8, fy + 14) if held else (620 + 30*math.sin(v*9), 1170 + 120*ease(v/0.5))
    T.shape(noodle_pts(a, b, 60 if held else 130, 60, 44), '#a99dc6', lw=9)
    T.shape(ellipse_pts(b[0], b[1], 52, 44, 24), '#a99dc6', lw=8)
    for q in (-1, 0, 1): T.shape(ellipse_pts(b[0] + q*36, b[1] - 36, 17, 30, 16), '#a99dc6', lw=7)
    if fy > -400:
        flykiko(K, T, t, fx, fy, 0.72, 0.06*math.sin(u*14) if held else 0.1, emo='worried' if held else 'shock', look=(-0.2, 0.9))
    if not held:
        for (x, y) in ((500, 900), (720, 860), (760, 1080), (470, 1090)): T.stroke([(x, y), (x, y + 150)], lw=14, col='#ffffff', alpha=0.8*(1 - clamp(v/1.2)))
        if v < 0.6: label(c, 'SLIP!', 330, 1120, 120, '#ffffff', -0.15, back(v/0.15, 1.7))
    label(c, "COMET'S GRIP: 2 MPH", 540, 260, 92, ICE, -0.01, back((u - 0.15)/0.28, 1.6))
    label(c, 'YOUR JUMP: 7 MPH', 540, 385, 104, GOLD, 0.015, back((u - t2)/0.28, 1.7))

def lander(T, x, y, s, rot=0.0):
    cr, sr = math.cos(rot), math.sin(rot); R = lambda pts: [(x + (a*cr - b*sr)*s, y + (a*sr + b*cr)*s) for a, b in pts]
    for lx, w in ((-150, -1), (0, 0), (150, 1)):
        T.stroke(R([(lx*0.3, -60), (lx, 10)]), lw=15*s + 8); T.stroke(R([(lx*0.3, -60), (lx, 10)]), lw=15*s, col='#cfd6df')
        T.shape(R(ellipse_pts(lx, 14, 34, 13, 16)), '#cfd6df', lw=6)
    T.shape(R([(-105, -70), (-120, -170), (-70, -230), (70, -230), (120, -170), (105, -70)]), '#3f5fd0', shadow='#2c3f9a', shade_dir=(1, 0), shade_w=0.25, lw=8)
    for gx in (-60, 0, 60): T.stroke(R([(gx, -75), (gx*0.8, -225)]), lw=5, col='#8fb0ff')
    T.stroke(R([(-112, -150), (112, -150)]), lw=5, col='#8fb0ff')
    T.shape(R(rect(-22, -262, 44, 34)), GOLD, lw=6)
    T.stroke(R([(60, -230), (80, -310)]), lw=8); T.shape(R(ellipse_pts(80, -316, 14, 14, 14)), RED, lw=5)

def sh_robot(K, T, t, u):
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0; d = K.E(8) - K.L(8)
    space_bg(T, c, t, '#123a6a', '#070a26')
    comet(T, 330, 1330, 1.0, t)
    t1 = 0.95; tb = u - t1
    if tb < 0: x, y, r = 250, 1350 - 900*(1 - u/t1), 0.08; sq = 0
    else:
        v = clamp(tb/(d - t1 + 0.1)); x = 250 + 560*v; y = 1350 - 430*4*v*(1 - v)*0.95 - 10*v; r = 0.08 + 0.5*math.sin(v*math.pi*2)
    if tb > 0:
        n = int(v*22)
        for q in range(n):
            w = q/22; T.dot(250 + 560*w, 1330 - 430*4*w*(1 - w)*0.95 - 60, 8, GOLD)
        if tb < 0.35:
            for s_ in (-1, 1):
                for q in range(4): T.dot(250 + s_*(80 + 260*tb + q*30), 1340 - q*18 - 80*tb, 20*(1 - tb/0.35), '#d9d0ee')
    lander(T, x, y, 1.0, r)
    label(c, '2014: REAL ROBOT!', 540, 260, 104, '#ffffff', -0.02, back((u - 0.1)/0.28, 1.6))
    t2 = K.at(8, 0.52) - K.L(8)
    if u > t2:
        m = int(110*ease((u - t2)/(d - t2 - 0.35)))
        label(c, f'{m//60} H {m%60:02d} MIN', 540, 410, 140, GOLD, 0.01, back((u - t2)/0.25, 1.6))
        label(c, 'IN ONE BOUNCE', 540, 535, 72, GOLD, 0.0, back((u - t2 - 0.2)/0.25, 1.6))

def sh_home(K, T, t, u):
    """adrift: the comet is already tiny, Earth far away"""
    c = T.c; T.cx, T.cy, T.z = 540, 960, 1.0
    space_bg(T, c, t, '#2a1466', '#0a0624', drift=u*60)
    T.shape(ellipse_pts(860, 520, 62, 62, 30), '#4fa4ff', lw=7); T.shape([(830, 500), (875, 488), (885, 525), (845, 540)], '#5cc46b', lw=0, line=False)
    label(c, 'HOME', 860, 630, 62, '#ffffff', 0, back((u - 0.15)/0.25, 1.6))
    T.stroke([(640, 690), (720, 640), (790, 575)], lw=12, col=GOLD)
    comet(T, 170, 1540 + 40*u, 0.24, t)
    skiko(K, T, t, **pose('sad', 'shrug', x=500 + 12*u, y=1390 - 30*u, s=1.0, rot=-0.2 + 0.12*u, look=(0.8, -0.8), **FLY))
    label(c, 'UM... HELP?', 540, 290, 150, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.6))

def shots(K):
    K.custom(0.0, punchshot, sfx='pop2')
    TGO[0] = K.E(1) - 0.2
    K.custom(1.35, sh_race, sfx='swoop')
    K.custom(K.L(4), sh_pluto, sfx='boing')
    K.custom(K.L(5), sh_race, sfx='swoop')
    K.custom(K.L(6), sh_leap, sfx='swoop')
    K.custom(K.L(7), sh_grip, sfx='swoop')
    K.custom(K.L(8), sh_robot, sfx='swoop')
    K.custom(K.L(9), sh_home, sfx='whistle_down')
    g = TGO[0]
    K.sfx += [(g, 'boing', 0.28), (g + AIR[0], 'fwump', 0.24), (g + AIR[1], 'fwump', 0.26), (g + AIR[2], 'fwump', 0.3), (g + AIR[2] + 0.08, 'chime4', 0.24)]
    K.sfx += [(g + s_, 'tick', 0.16) for s_ in range(1, 11)]
    K.sfx += [(K.L(6) + 0.41*(K.E(6) - K.L(6)), 'boing', 0.26), (K.at(6, 0.6), 'pop2', 0.2), (K.at(7, 0.6), 'squeak', 0.22), (K.at(7, 0.62), 'whistle_up', 0.2),
              (K.L(8) + 0.95, 'boing', 0.26), (K.at(8, 0.52), 'pop2', 0.2)]
    EXTRA_SFX[:] = [(K.L(8) + 0.95, S.thud(0.3), 0.3)]
    t_end = K.at(9, 0.5)
    def loop_shot(K, T, t, u):
        punchshot(K, T, t, min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        out = clamp((K.TOTAL - 0.2 - t)/0.2)
        if out > 0: follow_badge(T.c, t, K.TOTAL, y=1392)
        poll_chip(T.c, 270, 1545, "I'D JUMP!", '#1f8a5a', back((u - 0.1)/0.3, 1.6)*out)
        poll_chip(T.c, 800, 1545, 'NO WAY!', '#d4253a', back((u - 0.5)/0.3, 1.6)*out)
    K.custom(t_end, loop_shot, sfx='swoop')
    K.sfx += [(t_end + 0.1, 'pop', 0.22), (t_end + 0.5, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1000, '#8a4cff', '#150a3a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0)); stars(T, 0.3, 40)
    comet(T, 330, 1440, 0.95, 0)
    for i in range(6): T.stroke([(400 + i*9, 1440 - i*38), (405 + i*9, 1420 - i*38)], lw=20, col=GOLD)
    flykiko(K, T, 0.3, 590, 1370, 1.12, 0.14)
    big_text(c, '1 JUMP = SPACE?!', 540, 210, 150, hl=2, hl_col='#ffd43b', max_w=1010)
    big_text(c, 'YOU NEVER LAND!', 540, 385, 130, max_w=1000)
    emoji_burst(c, 220, 1640, 190, 'COMET!', '#e0405a', -0.12)
