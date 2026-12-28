# SPINE: Kiko sits perfectly still on his couch, but ONE speedometer keeps climbing as the camera zooms out rung by rung
# (Earth's spin 1,000 mph -> around the Sun 67,000 -> the Sun around the galaxy 500,000 -> the galaxy through space
# 1.3 million), so the stillest kid on Earth turns out to be on the fastest ride, and he can't feel it because
# everything moves with him (and this year alone he rode about 584 million miles around the Sun).
"""EP97 - How FAST Are YOU Moving Right Now? (Short, FORMATS.md §4d LADDER + "YOU", space / motion)
Mandatory K.punch frame 0 ('MILLION MPH?!' / "AND YOU'RE SITTING STILL!" + maxed speedometer + Earth + galaxy) and loop=True.
Topic family: SPACE / MOTION (first 'how fast are we moving' topic). Different family from yesterday's last Short
ep96 (human body / blinking) and ep95 (heat / particle physics).
Experiment (one variable): STILL SUBJECT, CLIMBING GAUGE. The character never moves (sits on a couch) while one
speedometer climbs and the camera zooms out one level per rung; then we cut back to the same still couch at 1.3 MILLION.
Gate score: curiosity 5, relatable 4, visual 4, fact certainty 4, freshness 3 = 20/25.
People wonder: 'how fast is the earth moving' / 'why can't we feel the earth spinning' are People-Also-Ask staples with
pages from Live Science, Space.com, Scientific American, BBC Science Focus (Jun 2026) and Sky at Night; New Year timing
(one lap of the Sun = one year) gives a seasonal hook. Fresh angle: one gauge + 'you never left the couch'.
Facts (checked 2026-12-29):
- Earth's surface at the equator spins at about 1,000 mph: 460 m/s 'roughly 1,000 miles per hour' (Scientific American),
  1,037 mph / 1,670 km/h (Live Science), max 1,670 km/h / 1,040 mph (BBC Science Focus). Less away from the equator,
  so the line says 'about'.
- Earth orbits the Sun at about 67,000 mph: Live Science (67,000 mph, 110,000 km/h), StarDate (average 67,000 mph),
  Scientific American (nearly 30 km/s, 67,000 mph). Shown as 67,000 MPH / about 108,000 KM/H (= 67,000 mph converted).
- The Sun orbits the galaxy's centre at about 500,000 mph: Scientific American 220 km/s / 490,000 mph; BBC Science Focus
  828,000 km/h / 514,000 mph; StarDate 140 mi/s (~225 km/s). (Live Science gives a lower 447,000 mph.) Shown as
  'about half a million' / 500,000 MPH / about 800,000 KM/H. One lap takes about 200 million (StarDate) to 230 million
  years (Chandra / Harvard-Smithsonian): shown as '200+ MILLION YEARS'.
- The galaxy moves through space (relative to the cosmic microwave background) at about 600 km/s: NASA APOD 2005 (Local
  Group ~600 km/s); BBC Science Focus (Milky Way 2,257,200 km/h / 1,402,560 mph). 600 km/s = 1.34 million mph = 2.16
  million km/h (arithmetic). Spoken as 'over a million', shown as 1.3 MILLION MPH / 2 MILLION+ KM/H.
- Why we don't feel it: everything around us moves at the same speed and direction, like passengers in a smooth plane;
  you feel changes in speed, not speed (Live Science; BBC Science Focus 'motion is relative').
- One lap of the Sun ~ 2 x pi x 93 million miles = about 584 million miles / 940 million km (Live Science's method,
  our arithmetic)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How fast am I moving right now? I'm sitting still!", cap="How FAST am I moving? I'm sitting STILL!", gap=0.25),
    dict(who=N, text="Earth spins you around at about a thousand miles an hour.", cap="Earth SPINS you at about 1,000 MPH!", gap=0.2),
    dict(who=N, text="It circles the Sun at sixty seven thousand!", cap="Around the SUN: 67,000 MPH!", gap=0.2),
    dict(who=N, text="The Sun circles our galaxy at about half a million!", cap="Around the GALAXY: about 500,000 MPH!", gap=0.2),
    dict(who=N, text="And the whole galaxy races through space at over a million!", cap="The whole GALAXY: over 1 MILLION MPH!", gap=0.3),
    dict(who=K_, text="Then why don't I feel it?", cap="Then why don't I FEEL it?!", gap=0.2),
    dict(who=N, text="Because you, the air, and everything around you move together, at a steady speed.",
         cap="You, the AIR and EVERYTHING move TOGETHER, at a steady speed!", gap=0.25),
    dict(who=N, text="This year alone, you rode about five hundred eighty four million miles around the Sun!",
         cap="This YEAR you rode about 584 MILLION MILES around the Sun!", gap=0.3),
    dict(who=K_, text="Fastest couch potato ever! Wow, or no way?", cap="FASTEST couch potato EVER! WOW or NO WAY?!", gap=2.4),
]
META = dict(
    id='ep97_how_fast_moving', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How FAST Are YOU Moving Right Now? \U0001F300 #Swirlverse",
    description=("How fast are you moving while you sit still? \U0001F680 The speed ladder:\n"
                 "• Earth's spin: about 1,000 mph (1,670 km/h) at the equator\n"
                 "• Earth around the Sun: about 67,000 mph (108,000 km/h)\n"
                 "• The Sun around our galaxy: about 500,000 mph (800,000 km/h), one lap takes 200+ million years\n"
                 "• Our whole galaxy through space: over 1 million mph (about 600 km/s)\n"
                 "So why can't you feel it? You, the air and everything around you move together at a steady speed, like passengers in a smooth plane. You only feel changes in speed.\n"
                 "And one lap around the Sun = one year: this year you rode about 584 million miles (940 million km). Happy New Year, space traveller! \U0001F386\n"
                 "Wow, or no way? \U0001F447 Send this to the laziest person you know: they're the fastest too \U0001F604\n\n"
                 "Sources: Scientific American, Live Science, BBC Science Focus, StarDate (McDonald Observatory), Chandra X-ray Center (Harvard-Smithsonian), NASA APOD. (Unit conversions and the yearly distance are rounded arithmetic.)\n\n"
                 "#shorts #science #space #earth #funfacts #swirlverse"),
    tags=['how fast is the earth moving', 'how fast are we moving', 'why cant we feel the earth spin', 'earth speed',
          'milky way speed', 'space facts', 'earth orbit', 'new year science', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="how fast are you moving right now / speed ladder (Earth spin ~1,000 mph at the equator - Scientific American 460 m/s, Live Science 1,037 mph 1,670 km/h, BBC Science Focus max 1,670 km/h; orbit ~67,000 mph - Live Science, StarDate, Scientific American ~30 km/s; Sun around the galaxy ~500,000 mph - Scientific American 220 km/s 490,000 mph, BBC Science Focus 514,000 mph, StarDate ~225 km/s, lap 200-230 Myr - StarDate, Chandra; galaxy vs the CMB ~600 km/s ~1.3 million mph - NASA APOD 2005 Local Group, BBC Science Focus Milky Way 1.40 million mph; why we don't feel it = same velocity as everything around us, only acceleration is felt - Live Science; one lap ~584 million mi / 940 million km = arithmetic)",
    category='space / motion',
    hook="K.punch 'MILLION MPH?!' / \"AND YOU'RE SITTING STILL!\" + maxed speedometer + streaking Earth + galaxy -> ONE speedometer panel + hidden 4-row ladder (SPIN ? / SUN ? / GALAXY ? / SPACE ?) while the camera zooms out one level per rung: Kiko still on the couch 0 MPH? -> spinning Earth + YOU pin 1,000 -> Earth orbiting the Sun 67,000 -> Sun orbiting the spiral galaxy 500,000 (200+ MILLION YEARS A LAP) -> the galaxy streaking past other galaxies 1.3 MILLION -> back on the same still couch, gauge still maxed ('why don't I feel it?') -> smooth plane cabin with clouds racing and a calm cup (STEADY SPEED = FEELS STILL) -> one full Earth lap of the Sun with a miles odometer to 584 MILLION + 2026 -> 2027 -> punch frame with WOW! / NO WAY! chips (loop=True)",
)
GOLD_, RED, CYAN, PINK, GREEN = '#ffd43b', '#ff3d4f', '#4fd8ff', '#ff4fa3', '#7dff9a'
# rung: (ladder name, mph, readout, km/h line)
RUNGS = [('SPIN', 1000, '1,000', '1,670 KM/H'), ('SUN', 67000, '67,000', '108,000 KM/H'),
         ('GALAXY', 500000, '500,000', '800,000 KM/H'), ('SPACE', 1340000, '1.3 MILLION', '2 MILLION+ KM/H')]
SHORT_V = ['1,000', '67,000', '500K', '1.3M']
R_T = [0.0]*4
ROLL = 0.8
PANEL_Y0, PANEL_Y1 = 110, 600
SC = (540, 1110)          # scene centre

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def glow(c, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rgb = hexc(col)[:3]
    g.add_color_stop_rgba(0, *rgb, 0.85*a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def fmt(v): return '{:,}'.format(int(round(v)))

def stars_bg(c, t, seed=5, n=110, drift=0.0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = (rng.uniform(0, W) - drift*t*rng.uniform(0.5, 1.5)) % W; y = rng.uniform(0, H); r = rng.uniform(1.5, 4.5)
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, rng.uniform(0.4, 0.95)); c.fill()

# ------------------------------------------------------------------ props
def gauge(c, x, y, r, v, t, maxed=False):
    """speedometer: log scale 1 .. 2,000,000 mph over a 240 degree arc"""
    a0, a1 = math.radians(150), math.radians(390)
    c.arc(x, y, r + 18, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*hexc('#f4f1ff')[:3]); c.fill()
    # coloured zones
    for k, col in enumerate(('#7dff9a', '#ffd43b', '#ff9f4a', '#ff3d4f')):
        s, e = a0 + (a1 - a0)*k/4, a0 + (a1 - a0)*(k + 1)/4
        c.new_path(); c.arc(x, y, r*0.86, s, e); c.set_source_rgb(*hexc(col)[:3]); c.set_line_width(r*0.16); c.stroke()
    for k in range(13):
        a = a0 + (a1 - a0)*k/12
        c.move_to(x + r*0.68*math.cos(a), y + r*0.68*math.sin(a)); c.line_to(x + r*0.76*math.cos(a), y + r*0.76*math.sin(a))
        c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()
    f = clamp(math.log10(max(v, 1))/math.log10(2e6))
    a = a0 + (a1 - a0)*f + (0.04*math.sin(t*40) if maxed else 0)
    c.move_to(x - r*0.12*math.cos(a), y - r*0.12*math.sin(a)); c.line_to(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a))
    c.set_source_rgb(*hexc(RED)[:3]); c.set_line_width(r*0.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.arc(x, y, r*0.12, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    if maxed: glow(c, x + r*0.8*math.cos(a), y + r*0.8*math.sin(a), r*0.5, RED, 0.5)

def panel(c, t, j, u_roll, final=False):
    """top: speedometer + readout on the left, hidden 4-rung ladder on the right"""
    c.save(); c.rectangle(30, PANEL_Y0, 1020, PANEL_Y1 - PANEL_Y0); c.set_source_rgba(0.05, 0.04, 0.14, 0.92); c.fill_preserve()
    c.set_source_rgb(*hexc(CYAN)[:3]); c.set_line_width(8); c.stroke(); c.restore()
    if j < 0: v = 0
    else:
        prev = RUNGS[j - 1][1] if j else 0
        v = prev + (RUNGS[j][1] - prev)*ease(u_roll) if not final else RUNGS[3][1]
    gauge(c, 270, 330, 165, v, t, maxed=(j == 3 and u_roll >= 1) or final)
    if j < 0: txt, sub = '0 MPH?', 'SITTING STILL'
    elif u_roll < 1 and not final: txt, sub = fmt(v) + ' MPH', ''
    else: txt, sub = RUNGS[j][2] + ' MPH', RUNGS[j][3]
    pop = 1.0 + (0.08*math.exp(-(t - R_T[j] - ROLL)*8) if j >= 0 and u_roll >= 1 and not final else 0)
    label(c, txt, 270, 505, min(62, 470/(0.6*len(txt))), GOLD_, 0, pop)
    if sub: label(c, sub, 270, 566, 48, '#ffffff', 0, 1.0, FONT, 9)
    # ladder rows
    for k, (name, _, _, _) in enumerate(RUNGS):
        y = 175 + k*112
        on = j >= k and (u_roll >= 1 or j > k or final)
        cur_ = j == k and not final
        if cur_:
            c.rectangle(530, y - 50, 500, 100); c.set_source_rgba(*hexc(CYAN)[:3], 0.25); c.fill()
        label(c, name, 650, y, 54, CYAN if not on else '#ffffff', 0, 1.0)
        label(c, SHORT_V[k] if on else '?', 895, y, 60, GOLD_ if on else '#8f86c0', 0,
              back((t - R_T[k] - ROLL)/0.25, 1.8) if on and not final and j == k else 1.0)

def couch(c, x, y, s=1.0):
    """front of a couch (drawn OVER Kiko's lower body so he looks seated)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    def rr(x0, y0, w, h, r, col):
        c.new_path(); c.arc(x0 + r, y0 + r, r, math.pi, 1.5*math.pi); c.arc(x0 + w - r, y0 + r, r, 1.5*math.pi, 2*math.pi)
        c.arc(x0 + w - r, y0 + h - r, r, 0, 0.5*math.pi); c.arc(x0 + r, y0 + h - r, r, 0.5*math.pi, math.pi); c.close_path()
        c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    rr(-330, -40, 660, 170, 40, '#d24f7a')            # seat front
    rr(-400, -150, 130, 300, 50, '#b23d66')            # arms
    rr(270, -150, 130, 300, 50, '#b23d66')
    for lx in (-360, 330): rr(lx, 140, 30, 50, 10, '#6a3b2a')
    c.restore()

def couch_back(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.rectangle(-360, -420, 720, 420); c.set_source_rgb(*hexc('#e0628d')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    c.move_to(0, -420); c.line_to(0, -40); c.set_line_width(6); c.stroke()
    c.restore()

def earth(c, x, y, r, t, spin=0.0, night=False):
    c.save(); c.arc(x, y, r, 0, 2*math.pi); c.clip()
    c.set_source_rgb(*hexc('#2f7fe0')[:3]); c.paint()
    for k, (lat, w, h) in enumerate(((-0.35, 0.55, 0.32), (0.25, 0.4, 0.45), (-0.05, 0.3, 0.25), (0.5, 0.5, 0.2))):
        for wrap in (-1, 0, 1):
            cx = x + r*(((k*0.8 + spin) % 2.4) - 1.2 + wrap*2.4); cy = y + r*lat
            c.save(); c.translate(cx, cy); c.scale(r*w, r*h); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
            c.set_source_rgb(*hexc('#47c26b')[:3]); c.fill()
    g = cairo.RadialGradient(x - r*0.4, y - r*0.4, r*0.1, x, y, r*1.05)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.25); g.add_color_stop_rgba(0.6, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.55)
    c.set_source(g); c.paint()
    c.restore()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*LINE); c.set_line_width(max(4, r*0.05)); c.stroke()

def sun(c, x, y, r, t):
    glow(c, x, y, r*2.4, '#ffb347', 0.8)
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*hexc('#ffd43b')[:3]); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(max(4, r*0.06)); c.stroke()
    c.arc(x - r*0.3, y - r*0.3, r*0.35, 0, 2*math.pi); c.set_source_rgba(1, 1, 0.85, 0.6); c.fill()

def galaxy(c, x, y, r, t, rot=0.0, alpha=1.0, seed=2, n=420):
    glow(c, x, y, r*0.55, '#fff0c0', 0.9*alpha)
    rng = np.random.default_rng(seed)
    for i in range(n):
        arm = i % 2; d = rng.uniform(0.08, 1.0)
        a = arm*math.pi + d*4.2 + rot + rng.normal(0, 0.22)
        px, py = x + r*d*math.cos(a), y + r*d*math.sin(a)*0.62
        col = ('#cfd8ff', '#ffd0f0', '#9fe3ff')[i % 3]
        c.arc(px, py, rng.uniform(3.5, 8)*r/420, 0, 2*math.pi); c.set_source_rgba(*hexc(col)[:3], alpha*rng.uniform(0.5, 1)); c.fill()

def pin(c, x, y, txt, col=PINK, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, 0); c.curve_to(-46, -60, -46, -120, 0, -120); c.curve_to(46, -120, 46, -60, 0, 0); c.close_path()
    c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
    c.arc(0, -84, 16, 0, 2*math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    label(c, txt, x, y - 120*s - 45, 54, '#ffffff', 0, 1.0)

def trail(c, pts, col, w):
    for i in range(1, len(pts)):
        k = i/len(pts)
        c.move_to(*pts[i - 1]); c.line_to(*pts[i]); c.set_source_rgba(*hexc(col)[:3], 0.8*k); c.set_line_width(w*k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ------------------------------------------------------------------ scenes (each returns the 'you' point for the zoom)
def scene_room(K, T, t, emo='confused', gest='shrug'):
    T.cx, T.cy, T.z = 540, 1050, 1.0
    K.world(T, t, False)
    c = T.c
    couch_back(c, 540, 1560)
    K.kiko(T, t, **pose(emo, gest, x=540, y=1730, s=0.95, legs=False, look=(0.0, -0.5)))
    couch(c, 540, 1520)
    return (540, 1200)

def scene_earth(K, T, t, u):
    c = T.c; grad(c, '#0c0a2e', '#1b1050'); stars_bg(c, t)
    x, y = SC; r = 380
    for k in range(3):                                    # spin arrows
        a = -0.4 + k*0.35 + (u*0.6 % 0.35)
        c.new_path(); c.arc(x, y, r + 60, math.pi - a - 0.25, math.pi - a); c.set_source_rgba(*hexc(CYAN)[:3], 0.8); c.set_line_width(14); c.stroke()
    earth(c, x, y, r, t, spin=u*0.9)
    c.move_to(x - r, y + 20); c.curve_to(x - r*0.5, y + 70, x + r*0.5, y + 70, x + r, y + 20)
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(6); c.set_dash([20, 14]); c.stroke(); c.set_dash([])
    px = x - r*0.6 + (u*0.9*r/1.2*0.9) % (r*1.2)
    pin(c, px, y + 50, 'YOU', PINK, 0.9)
    label(c, '1 SPIN = 1 DAY', 540, 1600 - 10, 60, '#ffffff', 0, 1.0)
    return (px, y)

def scene_sun(K, T, t, u):
    c = T.c; grad(c, '#0c0a2e', '#1b1050'); stars_bg(c, t, 7)
    x, y = SC; R = 380
    c.save(); c.translate(x, y); c.scale(1, 0.78); c.arc(0, 0, R, 0, 2*math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(5); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    sun(c, x, y, 120, t)
    a0 = 2.2 + u*0.9
    pts = [(x + R*math.cos(a0 - 0.9 + 0.9*i/30), y + 0.78*R*math.sin(a0 - 0.9 + 0.9*i/30)) for i in range(31)]
    trail(c, pts, CYAN, 26)
    ex, ey = pts[-1]
    earth(c, ex, ey, 56, t, spin=t)
    pin(c, ex, ey - 60, 'YOU', PINK, 0.75)
    label(c, 'AROUND THE SUN', 540, 1590, 62, '#ffffff', 0, 1.0)
    return (ex, ey)

def scene_galaxy(K, T, t, u):
    c = T.c; grad(c, '#080620', '#160c40'); stars_bg(c, t, 9, 70)
    x, y = SC
    galaxy(c, x, y, 450, t, rot=u*0.15, n=700)
    R = 260; a0 = 0.6 + u*0.7
    pts = [(x + R*math.cos(a0 - 0.8 + 0.8*i/30), y + 0.62*R*math.sin(a0 - 0.8 + 0.8*i/30)) for i in range(31)]
    trail(c, pts, GOLD_, 22)
    sx, sy = pts[-1]
    glow(c, sx, sy, 60, '#ffd43b', 1.0); c.arc(sx, sy, 16, 0, 2*math.pi); c.set_source_rgb(*hexc('#ffd43b')[:3]); c.fill()
    pin(c, sx, sy - 22, 'SUN', GOLD_, 0.75)
    label(c, '1 LAP: 200+ MILLION YEARS', 540, 1590, 56, '#ffffff', 0, 1.0)
    return (sx, sy)

def scene_space(K, T, t, u):
    c = T.c; grad(c, '#05041a', '#120a33'); stars_bg(c, t, 11, 90, drift=600)
    rng = np.random.default_rng(4)
    for i in range(14):                                   # other galaxies streaming past
        gx = (rng.uniform(0, W*1.4) - u*900*rng.uniform(0.7, 1.3)) % (W*1.4) - 150
        gy = rng.uniform(680, 1560)
        if abs(gy - SC[1]) < 240 and abs(gx - SC[0]) < 330: continue
        c.save(); c.translate(gx, gy); c.rotate(rng.uniform(0, 3)); c.scale(rng.uniform(30, 70), rng.uniform(12, 26)); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
        c.set_source_rgba(*hexc(('#cfa8ff', '#9fe3ff', '#ffd0f0')[i % 3])[:3], 0.7); c.fill()
    x, y = SC
    for k in range(9):                                    # speed streaks behind our galaxy
        yy = y - 160 + k*40
        c.move_to(x + 220, yy); c.line_to(x + 520 + 80*math.sin(k*2.1 + t*9), yy)
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    galaxy(c, x, y, 300, t, rot=u*0.2, n=500)
    pin(c, x, y - 140, 'US', GREEN, 0.8)
    label(c, 'THE WHOLE GALAXY!', 540, 1590, 64, '#ffffff', 0, 1.0)
    return (x, y)

SCENES = [scene_earth, scene_sun, scene_galaxy, scene_space]
FOCUS = [(540, 1200), (SC[0], SC[1]), (SC[0], SC[1]), (SC[0], SC[1])]

def cur(t):
    r = -1
    for j in range(4):
        if t >= R_T[j] > 0: r = j
    return r

def sh_ride(K, T, t, u):
    c = T.c
    j = cur(t)
    if j < 0:
        scene_room(K, T, t)
    else:
        ut = t - R_T[j]
        z = 1 + 2.6*(1 - ease(ut/0.55))                   # zoom OUT from the previous level
        fx, fy = FOCUS[j]
        c.save(); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy)
        SCENES[j](K, T, t, ut)
        c.restore()
        flash(c, t, R_T[j], 0.1, 0.35)
    ur = clamp((t - R_T[j])/ROLL) if j >= 0 else 0
    panel(c, t, j, ur)

def sh_back(K, T, t, u):
    """back on the same still couch, gauge still maxed"""
    c = T.c
    z = 1.0 + 0.6*(1 - ease(u/0.5))
    c.save(); c.translate(540, 1200); c.scale(z, z); c.translate(-540, -1200)
    scene_room(K, T, t, emo='shock', gest='shrug')
    c.restore()
    panel(c, t, 3, 1.0, final=True)
    label(c, 'STILL?!', 860, 900, 90, PINK, 0.1, back((u - 0.3)/0.25, 1.8))

def sh_plane(K, T, t, u):
    c = T.c
    grad(c, '#f3ead8', '#d8c8b0')
    # windows with racing clouds
    for k in range(3):
        wx, wy = 200 + k*340, 520
        c.save(); c.translate(wx, wy); c.scale(110, 150); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
        c.save(); c.clip_preserve(); c.set_source_rgb(*hexc('#6fb8ff')[:3]); c.fill()
        for m in range(4):
            cx = wx + 160 - ((u*900 + m*110 + k*70) % 330); cy = wy - 80 + m*55
            c.save(); c.translate(cx, cy); c.scale(60, 24); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
            c.set_source_rgb(1, 1, 1); c.fill()
        c.restore()
        c.save(); c.translate(wx, wy); c.scale(110, 150); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
        c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke()
    c.rectangle(0, 1440, W, 480); c.set_source_rgb(*hexc('#5a5f8f')[:3]); c.fill()
    T.cx, T.cy, T.z = 540, 960, 1.0
    for (x, who) in ((330, 'k'), (770, 'n')):
        c.new_path(); c.rectangle(x - 170, 980, 340, 520); c.set_source_rgb(*hexc('#3a8fd8')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
        if who == 'k': K.kiko(T, t, **pose('confused', 'rest', x=x, y=1640, s=0.85, legs=False, look=(0.4, -0.3)))
        else: K.nova(T, t, **pose('happy', 'present', x=x, y=1640, s=0.85, legs=False))
        c.new_path(); c.rectangle(x - 190, 1380, 380, 150); c.set_source_rgb(*hexc('#2f6fb0')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    # tray + calm cup
    c.rectangle(380, 1330, 340, 26); c.set_source_rgb(*hexc('#8a8fb0')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
    c.new_path(); c.move_to(500, 1210); c.line_to(600, 1210); c.line_to(588, 1330); c.line_to(512, 1330); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
    c.move_to(504, 1235); c.line_to(596, 1235); c.set_source_rgb(*hexc('#8a4a2a')[:3]); c.set_line_width(12); c.stroke()
    label(c, 'CALM!', 550, 1150, 56, GREEN, 0, back((u - 0.8)/0.25, 1.6))
    label(c, 'STEADY SPEED', 540, 215, 84, '#ffffff', -0.02, back((u - 0.05)/0.3, 1.5))
    label(c, '= FEELS STILL!', 540, 330, 84, GOLD_, 0.02, back((u - 0.5)/0.3, 1.5))

def sh_lap(K, T, t, u):
    c = T.c; grad(c, '#0c0a2e', '#1b1050'); stars_bg(c, t, 7)
    L = K.E(7) - K.S(7) + 0.2
    p = ease(clamp(u/L))
    x, y = 540, 1090; R = 360
    c.save(); c.translate(x, y); c.scale(1, 0.78); c.arc(0, 0, R, 0, 2*math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(5); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    sun(c, x, y, 110, t)
    a0 = math.pi/2
    n = max(2, int(80*p))
    pts = [(x + R*math.cos(a0 + 2*math.pi*p*i/n), y + 0.78*R*math.sin(a0 + 2*math.pi*p*i/n)) for i in range(n + 1)]
    trail(c, pts, CYAN, 22)
    ex, ey = pts[-1]
    earth(c, ex, ey, 52, t, spin=t)
    label(c, '1 LAP = 1 YEAR', 540, 1590, 64, '#ffffff', 0, 1.0)
    # odometer panel
    c.save(); c.rectangle(30, PANEL_Y0, 1020, 420); c.set_source_rgba(0.05, 0.04, 0.14, 0.92); c.fill_preserve()
    c.set_source_rgb(*hexc(CYAN)[:3]); c.set_line_width(8); c.stroke(); c.restore()
    label(c, 'MILES THIS YEAR', 540, 175, 56, CYAN, 0, 1.0)
    v = 584e6*p
    label(c, fmt(v) if p < 1 else '584,000,000', 540, 300, 104, GOLD_, 0, 1.0 + (0.07*math.exp(-(u - L)*8) if p >= 1 else 0))
    label(c, '= 940 MILLION KM', 540, 420, 52, '#ffffff', 0, 1.0, FONT, 9)
    yr = '2026' if p < 0.97 else '2027!'
    label(c, yr, 540, 600, 70, PINK if p >= 0.97 else '#ffffff', -0.04, 1.0 + (0.1*math.exp(-(u - 0.97*L)*8) if p >= 0.97 else 0))

# ------------------------------------------------------------------ punch
PUNCH_BG = ('#3a6ad8', '#0d0830')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.5), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    galaxy(c, 600, 900, 520, t, rot=0.3, alpha=0.55, n=360)
    for kk in range(6):
        yy = 640 + kk*30
        c.move_to(860, yy); c.line_to(1080, yy + 10); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    earth(c, 800, 700, 115, t, spin=0.4)
    gauge(c, 300, 1050, 220, 1.34e6, t, maxed=True)
    label(c, '1.3 MILLION MPH', 300, 1330, 62, GOLD_, 0, 1.0)

def shots(K):
    for j in range(4): R_T[j] = K.at(1 + j, 0.12)
    P = dict(sub='WHILE SITTING STILL!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'MILLION MPH?!', **P)
    K.custom(1.25, sh_ride, sfx='swoop')
    for j in range(4):
        K.sfx += [(R_T[j], 'whistle_up', 0.16), (R_T[j] + ROLL, 'chime', 0.18 + 0.02*j)]
        for q in range(6): K.sfx += [(R_T[j] + q*ROLL/6, 'tick', 0.12)]
    K.custom(K.L(5), sh_back, sfx='swoop')
    K.sfx += [(K.L(5) + 0.3, 'pop2', 0.22)]
    K.custom(K.L(6), sh_plane, sfx='swoop')
    K.custom(K.L(7), sh_lap, sfx='swoop')
    K.sfx += [(K.E(7) + 0.1, 'chime4', 0.2)]
    t_end = K.L(8); K.punch(t_end, 'MILLION MPH?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 760, 1010, 'WOW!', '#ff4fa3', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 760, 1140, 'NO WAY!', '#3a8fd8', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a6ad8', '#0d0830', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    galaxy(c, 600, 1000, 520, 0.3, rot=0.3, alpha=0.5, n=360)
    earth(c, 820, 760, 120, 0.3, spin=0.4)
    for kk in range(6):
        yy = 700 + kk*30
        c.move_to(560, yy); c.line_to(690, yy - 6); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    couch_back(c, 640, 1700, 0.9)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=640, y=1770, s=0.9, o=0.85, legs=False, look=(-0.6, -0.5), blink=False))
    couch(c, 640, 1660, 0.9)
    gauge(c, 230, 1180, 180, 1.34e6, 0.3, maxed=True)
    big_text(c, '1 MILLION MPH', 540, 250, 150, hl=0, hl_col=GOLD_, max_w=1000)
    big_text(c, 'RIGHT NOW?!', 540, 430, 150, max_w=980)
    emoji_burst(c, 240, 1460, 150, 'ON A COUCH!', '#ff3d4f', -0.08)
