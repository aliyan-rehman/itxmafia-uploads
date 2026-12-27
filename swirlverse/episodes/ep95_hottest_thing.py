# SPINE: Kiko's giant thermometer climbs rung by rung (lava 1,150 -> Sun's surface 5,500 -> Sun's core 15 million degrees)
# while the readout grows longer and longer, until two lead atoms collide in a machine on Earth and the number stretches to
# 5 TRILLION and the thermometer bursts, so the hottest thing ever measured turns out to be made by people, not by a star.
"""EP95 - What's the HOTTEST Thing Humans Ever Made? (Short, FORMATS.md §4d LADDER, temperature ladder + man-made twist)
Mandatory K.punch frame 0 ('HOTTEST EVER?!' / '5 TRILLION DEGREES!' + collider fireball + bursting thermometer + small Sun)
and a seamless loop (loop=True).
Topic family: PHYSICS / HEAT + PARTICLE PHYSICS (first temperature-ladder / collider topic). Different family from
yesterday's last Short (ep93 most legs, animals / bugs) and from ep94 (buoyancy) and ep92 (geology).
Experiment (one variable): ZERO-STRETCH READOUT. One digital readout whose number types itself out digit by digit, so
each rung is visibly LONGER (4 digits -> 4 -> 8 -> 13); the last one fills the screen width and the thermometer bursts.
Gate score: curiosity 5, relatable 3, visual 4, fact certainty 5, freshness 3 = 20/25.
People wonder: 'hottest thing in the universe' / 'hottest temperature ever' are evergreen searches (People Also Ask,
Reddit threads); 'lightning hotter than the sun' was one of our fastest Shorts (11-26). Fresh angle: the hottest
temperature ever measured was made on Earth, by people, for a split second. Never claimed as 'hottest in the universe'.
Facts (checked 2026-12-28):
- Kilauea lava erupts at about 1,170 C / 2,140 F (USGS FAQ 'How hot is a Hawaiian volcano?'); Pu'u O'o lava about
  1,150 C / 2,100 F (USGS Volcano Watch 2017). Shown as '1,150 C (2,100 F)', spoken as 'over a thousand degrees'.
- Sun's surface (photosphere) about 5,500 C / 10,000 F; core about 15 million C / 27 million F (NASA Sun facts;
  also Space.com, UCAR).
- Highest man-made temperature: over 5 trillion K (perhaps 5.5 trillion), ALICE experiment, CERN Large Hadron
  Collider near Geneva, announced 13 Aug 2012, by smashing lead ions at ~99% of light speed -> quark-gluon plasma
  (Guinness World Records; Physics Today 2012; NPR 2012 'more than five trillion degrees', 'for a tiny fraction of a
  second', 'more than 100,000 times hotter than at the center of the sun'). At trillions of degrees K and C are the
  same to 3 digits; 5 trillion C = about 9 trillion F (our arithmetic).
- 5 trillion / 15 million = about 333,000 -> 'over three hundred thousand times hotter than the Sun's core' (our
  arithmetic; NPR's physicist: 'more than 100,000 times')."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What's the hottest thing people ever made?", cap="The HOTTEST thing people ever MADE?!", gap=0.35),
    dict(who=N, text="Lava? Over a thousand degrees Celsius.", cap="LAVA: about 1,150°C (2,100°F)", gap=0.25),
    dict(who=N, text="The Sun's surface? Five and a half thousand.", cap="The SUN'S SURFACE: 5,500°C (10,000°F)", gap=0.25),
    dict(who=N, text="Its core? Fifteen million degrees!", cap="Its CORE: 15 MILLION °C!", gap=0.3),
    dict(who=N, text="But in 2012, a giant machine near Geneva smashed lead atoms together. Over five trillion degrees!",
         cap="2012, near GENEVA: a giant machine smashed LEAD atoms. Over 5 TRILLION degrees!", gap=0.2),
    dict(who=K_, text="Hotter than the Sun?!", cap="HOTTER than the SUN?!", gap=0.2),
    dict(who=N, text="Over three hundred thousand times hotter than its core. For a split second!",
         cap="Over 300,000 TIMES hotter than its CORE, for a SPLIT SECOND!", gap=0.4),
    dict(who=K_, text="Would you rather visit the lava, or the machine?", cap="Visit the LAVA or the MACHINE?!", gap=2.2),
]
META = dict(
    id='ep95_hottest_thing', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="What's the HOTTEST Thing Humans Ever Made? \U0001F300 #Swirlverse",
    description=("How hot can things get? \U0001F525 The heat ladder:\n"
                 "• Lava (Hawaii): about 1,150°C / 2,100°F\n"
                 "• The Sun's surface: about 5,500°C / 10,000°F\n"
                 "• The Sun's core: about 15 million °C / 27 million °F\n"
                 "• In 2012 the Large Hadron Collider near Geneva smashed lead atoms together and made a tiny 'quark-gluon plasma' at over 5 TRILLION degrees (about 9 trillion °F), the highest temperature people have ever made. That's over 300,000 times hotter than the Sun's core, for a tiny split second!\n"
                 "Would you rather visit the lava or the machine? \U0001F447 Send this to someone who says it's hot today \U0001F604\n\n"
                 "Sources: USGS, NASA, Guinness World Records, Physics Today, NPR. (Trillion-degree °F figure and the 300,000x comparison are our arithmetic.)\n\n"
                 "#shorts #science #physics #space #funfacts #swirlverse"),
    tags=['hottest thing ever made', 'hottest temperature ever', 'large hadron collider', 'quark gluon plasma',
          'how hot is the sun', 'sun core temperature', 'lava temperature', 'hotter than the sun', 'physics facts',
          'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="what's the hottest thing humans ever made / temperature ladder (Kilauea lava ~1,150-1,170 C / 2,100-2,140 F - USGS FAQ, USGS Volcano Watch 2017; Sun surface 5,500 C / 10,000 F, core 15 million C / 27 million F - NASA; LHC ALICE lead-ion collisions 2012 over 5 trillion K, quark-gluon plasma, highest man-made temperature - Guinness, Physics Today, NPR 'tiny fraction of a second'; 300,000x core + 9 trillion F = our arithmetic)",
    category='physics / heat + particle physics',
    hook="K.punch 'HOTTEST EVER?!' / '5 TRILLION DEGREES!' + collider fireball + cracked thermometer + small Sun -> lab stage + giant thermometer + ONE digital readout that types itself out: lava 1,150 -> Sun's surface 5,500 -> Sun cut-away core 15,000,000 -> collider ring, two lead atoms collide, readout stretches to 5,000,000,000,000 and the thermometer BURSTS -> Sun core vs fireball 300,000x + SPLIT SECOND stamp -> punch frame with LAVA / MACHINE chips (loop=True)",
)
GOLD_, RED, CYAN, ORANGE = '#ffd43b', '#ff3d4f', '#4fd8ff', '#ff8a1c'
ROWS = [('LAVA', '1,150°C', '(2,100°F)'), ("SUN'S SURFACE", '5,500°C', '(10,000°F)'),
        ("SUN'S CORE", '15,000,000°C', '(27 MILLION °F)'), ('2012: MADE ON EARTH!', '5,000,000,000,000°C', '5 TRILLION!')]
FILL = [0.22, 0.42, 0.68, 1.0]
R_T = [0.0]*4            # reveal time of each rung
BURST_T = [0.0]          # thermometer bursts
HIT_T = [0.0]            # the two atoms collide

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def glow(c, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rgb = hexc(col)[:3]
    g.add_color_stop_rgba(0, *rgb, 0.85*a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def stars(c, a, t=0.0):
    for i in range(60):
        x = (i*397.3) % 1080; y = (i*211.7) % 1900
        tw = 0.6 + 0.4*math.sin(t*3 + i)
        c.arc(x, y, 2 + (i % 3), 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.6*a*tw); c.fill()

def heat_col(j):
    return ['#ff7a1c', '#ffd43b', '#fff6c8', '#e8f6ff'][j]

# ------------------------------------------------------------------ props
def volcano(T, c, x, y, s, t):
    T.shape([(x - 260*s, y), (x - 70*s, y - 250*s), (x + 70*s, y - 250*s), (x + 260*s, y)], '#5a3a3a', shadow='#3c2626', shade_dir=(1, 0), lw=8)
    X, Y = T.xf((x, y - 260*s)); glow(c, X, Y, 230*s*T.z, '#ff7a1c', 0.9)
    T.shape([(x - 70*s, y - 250*s), (x - 40*s, y - 300*s - 20*s*math.sin(t*5)), (x + 10*s, y - 270*s), (x + 45*s, y - 320*s - 15*math.sin(t*6 + 1)*s), (x + 70*s, y - 250*s)],
            '#ff8a1c', shadow='#e0461c', lw=7)
    # lava streams
    T.shape([(x - 60*s, y - 250*s), (x - 20*s, y - 250*s), (x - 70*s, y - 120*s), (x - 120*s, y - 20*s), (x - 160*s, y - 20*s), (x - 100*s, y - 130*s)], '#ff8a1c', shadow='#e0461c', lw=6)
    T.shape([(x + 30*s, y - 250*s), (x + 60*s, y - 250*s), (x + 90*s, y - 140*s), (x + 150*s, y - 10*s), (x + 110*s, y - 10*s), (x + 55*s, y - 130*s)], '#ff8a1c', shadow='#e0461c', lw=6)

def sun_disc(T, c, x, y, r, t, cut=False):
    X, Y = T.xf((x, y)); R = r*T.z
    glow(c, X, Y, R*1.9, '#ffb02e', 0.8)
    T.shape(ellipse_pts(x, y, r, r, 44), '#ffd43b', shadow='#ff9f1c', shade_dir=(1, 0.3), lw=8)
    for k in range(9):                       # granules
        a = k*0.7 + 0.3; d = (0.25 + 0.5*((k*0.37) % 1))*r
        T.shape(ellipse_pts(x + d*math.cos(a), y + d*math.sin(a), 22*r/230, 16*r/230, 10), '#ffe98a', lw=3, amp=0.8)
    if cut:                                  # cut-away wedge showing the white-hot core
        c.save(); c.move_to(X, Y); c.arc(X, Y, R*0.98, -math.pi/2, 0.15); c.close_path()
        c.set_source_rgb(*hexc('#ff7a1c')[:3]); c.fill(); c.restore()
        c.save(); c.move_to(X, Y); c.arc(X, Y, R*0.62, -math.pi/2, 0.15); c.close_path()
        c.set_source_rgb(*hexc('#ffd43b')[:3]); c.fill(); c.restore()
        pul = 1 + 0.08*math.sin(t*9)
        glow(c, X, Y, R*0.55*pul, '#ffffff', 1.0)
        c.arc(X, Y, R*0.2*pul, 0, 2*math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        c.save(); c.move_to(X, Y - R*0.98); c.line_to(X, Y); c.line_to(X + R*0.98*math.cos(0.15), Y + R*0.98*math.sin(0.15))
        c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke(); c.restore()

def ion(c, x, y, r, a=1.0):
    glow(c, x, y, r*2.2, '#7fd0ff', 0.7*a)
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(0.62, 0.66, 0.78, a); c.fill_preserve()
    c.set_source_rgba(*LINE, a); c.set_line_width(6); c.stroke()
    c.arc(x - r*0.3, y - r*0.3, r*0.3, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.6*a); c.fill()

def fireball(c, x, y, r, t):
    pul = 1 + 0.07*math.sin(t*14)
    glow(c, x, y, r*3.0*pul, '#ff4fa3', 0.6)
    glow(c, x, y, r*2.0*pul, '#7fd0ff', 0.9)
    glow(c, x, y, r*1.3*pul, '#ffffff', 1.0)
    c.arc(x, y, r*0.6*pul, 0, 2*math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    for k in range(10):
        a = k*math.pi/5 + t*2
        c.move_to(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a)); c.line_to(x + r*2.2*math.cos(a + 0.1), y + r*2.2*math.sin(a + 0.1))
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(6); c.stroke()

def ring_tunnel(c, x, y, rx, ry, a=1.0):
    c.save(); c.translate(x, y); c.scale(1, ry/rx)
    c.arc(0, 0, rx, 0, 2*math.pi); c.set_source_rgba(*LINE, a); c.set_line_width(64); c.stroke()
    c.arc(0, 0, rx, 0, 2*math.pi); c.set_source_rgba(0.35, 0.45, 0.75, a); c.set_line_width(46); c.stroke()
    c.arc(0, 0, rx, 0, 2*math.pi); c.set_source_rgba(0.55, 0.85, 1.0, a); c.set_line_width(10); c.stroke()
    c.restore()

# ------------------------------------------------------------------ thermometer + readout (shared by every shot)
TX, TTOP, TBOT = 135, 640, 1440

def thermometer(c, t, lvl, burst_t=None):
    bx, by = TX, TBOT + 40
    bursted = burst_t is not None and t >= burst_t
    # glass tube
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if not bursted:
        c.move_to(TX, TTOP); c.line_to(TX, TBOT); c.set_source_rgb(*LINE); c.set_line_width(104); c.stroke()
        c.move_to(TX, TTOP); c.line_to(TX, TBOT); c.set_source_rgb(0.88, 0.94, 1.0); c.set_line_width(80); c.stroke()
    else:
        top = TTOP + 160
        c.move_to(TX, top); c.line_to(TX, TBOT); c.set_source_rgb(*LINE); c.set_line_width(104); c.stroke()
        c.move_to(TX, top); c.line_to(TX, TBOT); c.set_source_rgb(0.88, 0.94, 1.0); c.set_line_width(80); c.stroke()
        # jagged broken top
        c.move_to(TX - 40, top); c.line_to(TX - 20, top - 40); c.line_to(TX, top - 10); c.line_to(TX + 18, top - 50); c.line_to(TX + 40, top)
        c.set_source_rgb(0.88, 0.94, 1.0); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
    # ticks
    for k in range(9):
        yy = TBOT - 80 - k*80
        if bursted and yy < TTOP + 170: continue
        c.move_to(TX + 18, yy); c.line_to(TX + 40, yy); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()
    # liquid
    top_y = TBOT - (TBOT - TTOP - 30)*clamp(lvl)
    if bursted: top_y = max(top_y, TTOP + 175)
    c.move_to(TX, TBOT); c.line_to(TX, top_y); c.set_source_rgb(*hexc(RED)[:3]); c.set_line_width(42); c.stroke()
    c.restore()
    # bulb
    c.arc(bx, by, 88, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    c.arc(bx, by, 72, 0, 2*math.pi); c.set_source_rgb(*hexc(RED)[:3]); c.fill()
    c.arc(bx - 24, by - 24, 18, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    if bursted:
        u = t - burst_t
        for k in range(9):                   # glass shards + red spray
            ang = -math.pi/2 + (k - 4)*0.32
            d = 60 + 520*min(u, 1.0)
            sx = TX + d*math.cos(ang); sy = TTOP + 120 + d*math.sin(ang) + 400*max(0, u - 0.4)**2
            a = clamp(1.6 - u)
            if a <= 0: continue
            c.save(); c.translate(sx, sy); c.rotate(u*7 + k)
            if k % 2: c.rectangle(-20, -6, 40, 12); c.set_source_rgba(0.88, 0.94, 1.0, a)
            else: c.arc(0, 0, 13, 0, 2*math.pi); c.set_source_rgba(*hexc(RED)[:3], a)
            c.fill(); c.restore()
        if u < 1.6:
            k = back(u/0.22, 2.0)*clamp((1.6 - u)/0.25)
            label(c, 'POP!', TX + 90, TTOP + 40, 110, GOLD_, -0.12, k)

def readout(c, t, j, typed=1.0):
    """top panel: HOW HOT? + one digital number that types itself out (longer number = hotter)"""
    c.save(); c.rectangle(30, 120, 1020, 330); c.set_source_rgba(0.05, 0.04, 0.14, 0.88); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke(); c.restore()
    label(c, 'HOW HOT?', 540, 175, 58, CYAN, 0, 1.0)
    if j < 0:
        label(c, '? ? ?', 540, 300, 130, '#ffffff', 0, 1.0 + 0.04*math.sin(t*6)); return
    name, val, sub = ROWS[j]
    n = max(1, int(round(len(val)*clamp(typed))))
    s = val[:n]
    fs = min(130, 960/(0.62*len(val)))
    label(c, s, 540, 300, fs, heat_col(j) if j < 3 else '#ffffff', 0, 1.0)
    if typed >= 1.0:
        label(c, sub, 540, 400, 58 if j < 3 else 72, '#ffffff' if j < 3 else GOLD_, 0, back((t - R_T[j] - type_dur(j) - 0.05)/0.25, 1.8))

def type_dur(j): return [0.35, 0.35, 0.6, 1.0][j]

def rung_typed(t, j): return clamp((t - R_T[j])/type_dur(j))

def level(t):
    lv = 0.06
    for j in range(4):
        if t >= R_T[j] > 0:
            prev = FILL[j - 1] if j else 0.06
            lv = prev + (FILL[j] - prev)*ease((t - R_T[j])/0.8)
    return lv

def cur_rung(t):
    r = -1
    for j in range(4):
        if t >= R_T[j] > 0: r = j
    return r

# ------------------------------------------------------------------ shots
SX, SY = 600, 1130     # stage centre

def lab_bg(T, t, hot=0.0):
    c = T.c
    grad(c, mixc('#1d1450', '#5a1a1a', hot*0.6), mixc('#3a1f6a', '#8a2a1a', hot*0.6))
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.shape([(-40, 1460), (1120, 1460), (1120, 1940), (-40, 1940)], '#2a2050', lw=8)

def sh_lab(K, T, t, u):
    c = T.c
    j = cur_rung(t)
    lab_bg(T, t, max(0, j)/3.0)
    z = 1.0 + (0.05*((j % 2) + 1)*ease((t - R_T[j])/1.0) if j >= 0 else 0.0)
    T.cx, T.cy, T.z = 540, 1130, z
    k = back((t - R_T[j] + 0.3)/0.35, 1.6) if j >= 0 else 0
    if j == -1:
        label(c, '?', SX, SY - 40, 260, '#ffffff', 0.05, 1.0 + 0.05*math.sin(t*5))
    elif j == 0:
        volcano(T, c, SX, SY + 250, 1.2*k, t)
    else:
        X, Y = T.xf((SX, SY))
        if k > 0.05: sun_disc(T, c, SX, SY, 260*k, t, cut=(j == 2))
    T.cx, T.cy, T.z = 540, 960, 1.0
    if j >= 0:
        label(c, ROWS[j][0], SX, 560, 72, GOLD_ if j < 2 else '#ffffff', -0.03, k)
    emo = 'excited' if j >= 1 else ('confused' if j < 0 else 'happy')
    K.kiko(T, t, **pose(emo, 'point' if j >= 0 else 'shrug', x=900, y=1720, s=0.72, look=(-0.8, -0.3)))
    thermometer(c, t, level(t))
    readout(c, t, j, rung_typed(t, j) if j >= 0 else 0)

def sh_collider(K, T, t, u, zoom=1.0):
    c = T.c
    grad(c, '#06081e', '#16204a')
    stars(c, 0.5, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    cx, cy, rx, ry = 600, 1080, 360, 230
    label(c, 'GIANT RING MACHINE', cx, 560 if zoom == 1.0 else 540, 70, CYAN, -0.03, 1.0 if zoom != 1.0 else back((u + 0.15)/0.3, 1.5))
    c.save()
    if zoom != 1.0:
        c.translate(cx, cy + ry*0.6); c.scale(zoom, zoom); c.translate(-cx, -(cy + ry*0.6))
    ring_tunnel(c, cx, cy, rx, ry)
    if t < HIT_T[0]:
        # two lead atoms race around the ring in opposite directions and meet at the front
        v = clamp((t - K.L(4))/(HIT_T[0] - K.L(4)))
        for sgn in (1, -1):                       # start at the back of the ring, meet once at the front at HIT_T
            a = math.pi/2 + sgn*math.pi*(1 - v**1.6)
            ix, iy = cx + rx*math.cos(a), cy + ry*math.sin(a)
            for tr in range(6):               # streak behind
                aa = a + sgn*0.06*(tr + 1)
                c.arc(cx + rx*math.cos(aa), cy + ry*math.sin(aa), 26 - 3*tr, 0, 2*math.pi); c.set_source_rgba(0.5, 0.8, 1.0, 0.35 - 0.05*tr); c.fill()
            ion(c, ix, iy, 30)
        label(c, 'LEAD ATOMS', cx, cy, 64, '#ffffff', 0, 1.0 if zoom != 1.0 else back((u - 0.2)/0.3, 1.5))
    else:
        hx, hy = cx, cy + ry
        uu = t - HIT_T[0]
        fireball(c, hx, hy, 60 + 25*ease(uu/0.4), t)
        flash(c, t, HIT_T[0], 0.18, 0.8)
    c.restore()
    K.kiko(T, t, **pose('shock' if t >= HIT_T[0] else 'excited', 'hands_head' if t >= HIT_T[0] else 'point', x=905, y=1740, s=0.66, look=(-0.7, -0.4)))
    thermometer(c, t, level(t), BURST_T[0])
    readout(c, t, cur_rung(t), rung_typed(t, cur_rung(t)) if cur_rung(t) >= 0 else 0)

def sh_react(K, T, t, u):
    """Kiko close-up, lit by the fireball glow"""
    c = T.c
    grad(c, '#2a0f4a', '#0a0620')
    glow(c, 260, 820, 520, '#7fd0ff', 0.7)
    fireball(c, 260, 820, 90, t)
    T.cx, T.cy, T.z = 640, 1250, 1.75 + 0.05*u
    K.kiko(T, t, **pose('shock', 'hands_head', x=760, y=1700, s=0.8, look=(-0.9, -0.4)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    readout(c, t, 3, 1.0)

def sh_compare(K, T, t, u):
    """Sun core vs the fireball: 300,000x + SPLIT SECOND"""
    c = T.c
    grad(c, '#1a0f3a', '#05061a')
    stars(c, 0.6, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    k1 = back((u + 0.15)/0.35, 1.6); k2 = back((u - 0.45)/0.35, 1.6)
    if k1 > 0.05: sun_disc(T, c, 280, 900, 190*k1, t, cut=True)
    label(c, "SUN'S CORE", 280, 1170, 60, GOLD_, 0, k1)
    label(c, '15 MILLION°', 280, 1250, 54, '#ffffff', 0, k1)
    if k2 > 0.05: fireball(c, 800, 900, 70*k2, t)
    label(c, 'LEAD SMASH', 800, 1170, 60, CYAN, 0, k2)
    label(c, '5 TRILLION°', 800, 1250, 54, '#ffffff', 0, k2)
    k3 = back((u - 1.0)/0.3, 1.8)
    c.save(); c.translate(540, 420); c.rotate(-0.05)
    if k3 > 0.01:
        c.scale(k3, k3)
        c.rectangle(-430, -95, 860, 190); c.set_source_rgba(1, 0.24, 0.3, 0.95); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    c.restore()
    label(c, '300,000x HOTTER!', 540, 420, 92, '#ffffff', -0.05, k3)
    kt = back((t - K.at(6, 0.72))/0.3, 1.8)
    label(c, 'FOR A SPLIT SECOND!', 540, 1360, 74, GOLD_, 0.04, kt)
    K.kiko(T, t, **pose('excited', 'arms_up', x=540, y=1700, s=0.42, look=(0, -0.6)))

PUNCH_BG = ('#4a1f8a', '#05081c')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    stars(c, 0.6, t)
    # small Sun for scale (top right)
    T2 = Toon(c, t, cam=(540, 960, 1.0)); sun_disc(T2, c, 880, 700, 70, t)
    label(c, 'SUN', 880, 810, 44, '#ffffff', 0, 1.0)
    ring_tunnel(c, 470, 960, 300, 150, 0.9)
    fireball(c, 470, 1110, 85, t)
    # cracked thermometer on the left
    thermometer(c, 99.0, 1.0, burst_t=99.0 - 2.0)

def shots(K):
    R_T[0] = K.at(1, 0.2); R_T[1] = K.at(2, 0.25); R_T[2] = K.at(3, 0.3); HIT_T[0] = K.at(4, 0.62); R_T[3] = HIT_T[0] + 0.05
    BURST_T[0] = R_T[3] + type_dur(3) + 0.1
    P = dict(sub='5 TRILLION DEGREES!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'HOTTEST EVER?!', **P)
    K.custom(K.S(0) + 1.1, sh_lab, sfx='swoop')
    K.custom(K.L(4), sh_collider, sfx='swoop')
    K.custom(K.at(4, 0.42), lambda K_, T, t, u: sh_collider(K_, T, t, u, zoom=1.3), sfx=None)
    K.custom(K.at(4, 0.8), sh_collider, sfx=None)
    K.custom(K.L(5), sh_react, sfx='swoop')
    K.custom(K.L(6), sh_compare, sfx='swoop')
    for j in range(4):
        n = len(ROWS[j][1].replace(',', '').replace('°C', ''))
        for i in range(n):                      # one tick per digit (the zero-stretch)
            K.sfx += [(R_T[j] + type_dur(j)*i/n, 'blip', 0.08)]
        K.sfx += [(R_T[j] + type_dur(j) + 0.05, 'chime4' if j == 3 else 'chime', 0.18 + 0.02*j)]
    K.sfx += [(HIT_T[0], 'fwump', 0.32), (BURST_T[0], 'pop2', 0.3), (BURST_T[0] + 0.05, 'whistle_up', 0.18)]
    K.sfx += [(K.S(6) + 1.0, 'pop2', 0.24)]
    t_end = K.L(7); K.punch(t_end, 'HOTTEST EVER?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 420, 1330, 'LAVA!', '#ff4fa3', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 420, 1480, 'MACHINE!', '#3a8fd8', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#4a1f8a', '#05081c', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    stars(c, 0.6)
    sun_disc(T, c, 880, 880, 85, 0.3)
    label(c, 'SUN', 880, 1010, 52, '#ffffff', 0, 1.0)
    ring_tunnel(c, 430, 1150, 290, 150, 0.9)
    fireball(c, 430, 1300, 95, 0.3)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=830, y=1920, s=0.75, o=0.85, look=(-0.85, -0.6), blink=False))
    big_text(c, 'HOTTER THAN', 540, 240, 160, max_w=980)
    big_text(c, 'THE SUN!', 540, 430, 190, hl=1, hl_col=GOLD_, max_w=960)
    emoji_burst(c, 280, 740, 170, '300,000x', '#ff3d4f', -0.08)
