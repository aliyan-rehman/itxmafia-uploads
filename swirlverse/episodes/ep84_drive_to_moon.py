# SPINE: Kiko drives ONE space highway at a steady 60 mph, and each time a sign is reached the trip clock rolls to a
# bigger number (space 1 hour -> Moon 166 days -> Sun 177 years -> nearest star 47 million years), so Kiko's beard
# grows longer every rung until "are we there yet?" becomes hopeless, while light does the Moon trip in about a second.
"""EP84 - How Long to DRIVE to the Moon? (Short, FORMATS.md §4d LADDER, travel-time ladder)
Mandatory K.punch frame 0 ('DRIVE TO THE MOON?!' / '47 MILLION YEARS?!' + space highway + Moon + bearded Kiko car)
and a seamless loop (loop=True).
Topic family: SPACE DISTANCE / TRAVEL TIME (first drive-time topic). Different family from yesterday's two Shorts
(ep82 spiciest pepper: food / spice chemistry; ep83 loudest animal: animals / sound). US angle: holiday road-trip
week, '60 mph' and 'are we there yet?' (metric shown too).
Experiment (one variable): TIME ON THE CHARACTER. A rolling TRIP CLOCK plus Kiko's beard that grows rung by rung
(none -> none -> long -> drapes over the car), so the scale of time is shown on the character, not only as a number.
Gate score: curiosity 5, relatable 5, visual 4, fact certainty 5, freshness 3 = 22/25.
People wonder: 'how long would it take to drive to the moon' is answered by Space.com, BBC Science Focus,
Sky at Night, Sciencing, Grunge (search results 2026-12-23), a classic 'people also ask' question.
Fresh angle: one highway ladder that keeps going past the Moon to the Sun and the nearest star, with the beard gag.
Facts (checked 2026-12-23):
- Space ~62 mi / 100 km up (Karman line); at 60 mph 'it would only take about an hour to get into space'
  (BBC Science Focus).
- Moon average distance 238,855 mi (384,400 km) (Caltech IPAC Cool Cosmos; Space.com). At a constant 60 mph
  (96 km/h) 'it would take about 166 days' (Space.com); 'just under six months' (BBC Science Focus).
- Sun ~93 million mi (150 million km), 1 AU (Caltech IPAC Cool Cosmos 'How far away is the Sun?', NCAR HAO,
  EarthSky). 93,000,000 / 60 = 1.55 million hours = ~177 years (our arithmetic, nonstop).
- Proxima Centauri, nearest star: 4.25 light-years, 40,208,000,000,000 km (NASA Imagine the Universe; 4.24 ly in
  PBS NOVA, EarthSky). 4.02e13 km / 96.56 km/h = 4.16e11 h = ~47 million years (our arithmetic, nonstop).
- Light reaches the Moon in about 1.3 s (AMNH, PBS, ESA; used in ep 'How OLD Is the Light'). Said 'about a second'.
- Rockets: Apollo took about 3 days (Space.com) - not used in the script.
All drive times assume nonstop driving at a steady 60 mph, said on screen ('NONSTOP')."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait, could we just drive to the Moon?", cap="Wait... could we just DRIVE to the MOON?!", gap=0.2),
    dict(who=N, text="At sixty miles an hour, you reach space in about one hour.",
         cap="At 60 MPH, you reach SPACE in about 1 HOUR!", gap=0.12),
    dict(who=N, text="The Moon? Driving nonstop, about a hundred and sixty six days.",
         cap="The MOON? Driving nonstop... about 166 DAYS!", gap=0.12),
    dict(who=N, text="The Sun? About a hundred and seventy seven years!",
         cap="The SUN? About 177 YEARS!", gap=0.12),
    dict(who=N, text="And the nearest star? Over forty seven million years.",
         cap="The NEAREST STAR? Over 47 MILLION YEARS!", gap=0.12),
    dict(who=K_, text="Are we there yet?", cap="Are we there YET?!", gap=0.12),
    dict(who=N, text="Light makes the Moon trip in about one second.",
         cap="LIGHT makes the Moon trip in about 1 SECOND!", gap=0.15),
    dict(who=K_, text="Would you take the Moon road trip, or stay home?", cap="MOON ROAD TRIP or STAY HOME?!", gap=1.9),
]
META = dict(
    id='ep84_drive_to_moon', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How Long to DRIVE to the Moon? \U0001F300 #Swirlverse",
    description=("How long would it take to drive to the Moon? \U0001F697 Let's take a road trip at a steady 60 mph (about 97 km/h), nonstop:\n"
                 "• Space (about 62 miles / 100 km up): about 1 hour\n"
                 "• The Moon (238,855 miles / 384,400 km on average): about 166 days\n"
                 "• The Sun (about 93 million miles / 150 million km): about 177 years\n"
                 "• The nearest star, Proxima Centauri (4.25 light-years): over 47 million years!\n"
                 "Plot twist: light makes the Moon trip in about 1.3 seconds.\n"
                 "Moon road trip or stay home? \U0001F447 Send this to whoever keeps asking 'are we there yet?'\n\n"
                 "Sources: Space.com, BBC Science Focus, Caltech IPAC Cool Cosmos, NASA Imagine the Universe, EarthSky, NCAR HAO. "
                 "Sun and star times are our own arithmetic (distance / 60 mph).\n\n"
                 "#shorts #science #space #moon #funfacts #swirlverse"),
    tags=['how long to drive to the moon', 'drive to the moon', 'how far is the moon', 'how far is the sun',
          'nearest star', 'proxima centauri', 'space facts', 'road trip to space', 'are we there yet',
          'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="how long to drive to the moon / 60 mph nonstop travel-time ladder (space ~62 mi / 100 km in about 1 h - BBC Science Focus; Moon 238,855 mi / 384,400 km, about 166 days - Space.com, Caltech Cool Cosmos, Science Focus 'just under six months'; Sun ~93 million mi, ~177 years - Caltech Cool Cosmos, NCAR HAO, EarthSky + arithmetic; Proxima Centauri 4.25 ly / 40.2 trillion km, ~47 million years - NASA Imagine the Universe, EarthSky, PBS + arithmetic; light to the Moon ~1.3 s - AMNH, PBS, ESA)",
    category='space / distance + travel time',
    hook="K.punch 'DRIVE TO THE MOON?!' / '47 MILLION YEARS?!' + space highway, Moon, bearded Kiko car at frame 0 -> green highway sign with 4 hidden '?' trip times -> ONE SPACE HIGHWAY: space 1 HOUR -> Moon 166 DAYS -> Sun 177 YEARS (beard) -> nearest star 47 MILLION YEARS (beard drapes over car), rolling TRIP CLOCK -> 'are we there yet?' -> light beam Earth->Moon ~1 s vs car 166 days -> punch frame with MOON TRIP / STAY HOME chips (loop=True)",
)
GOLD_, RED, ORANGE, GREEN, CYAN = '#ffd43b', '#ff3d4f', '#ff8a1f', '#3fb950', '#4fd8ff'
T_RUNG = [0.0, 0.0, 0.0, 0.0]
T_REV = [0.0, 0.0, 0.0, 0.0]
# sign name, target value, unit, distance line, beard length
RUNGS = [('SPACE', 1, 'HOUR', '62 MI (100 KM) UP', 0.0),
         ('THE MOON', 166, 'DAYS', '238,855 MI (384,400 KM)', 0.0),
         ('THE SUN', 177, 'YEARS', '93 MILLION MI (150M KM)', 0.55),
         ('NEAREST STAR', 47, 'MILLION YEARS', '4.25 LIGHT-YEARS', 1.0)]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def starfield(c, t, a=1.0, n=90):
    for i in range(n):
        x = (i*397.3) % 1080; y = (i*211.7) % 1500
        tw = 0.55 + 0.45*math.sin(t*3 + i)
        c.arc(x, y, 2 + (i % 3)*1.5, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.75*a*tw); c.fill()

def glow(c, x, y, r, col, a=0.8):
    g = cairo.RadialGradient(x, y, r*0.3, x, y, r*2.4)
    g.add_color_stop_rgba(0, *hexc(col)[:3], a); g.add_color_stop_rgba(1, *hexc(col)[:3], 0)
    c.set_source(g); c.arc(x, y, r*2.4, 0, 2*math.pi); c.fill()

def moon(T, x, y, r):
    T.shape(ellipse_pts(x, y, r, r, 48), '#d7dbe3', shadow='#9aa0ad', shade_dir=(1, 0.4), shade_w=0.3, lw=8)
    for (dx, dy, cr) in ((-0.35, -0.3, 0.22), (0.3, 0.1, 0.16), (-0.1, 0.42, 0.13), (0.42, -0.42, 0.1)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, cr*r, cr*r*0.9, 20), '#b3b8c4', lw=4)

def sun(T, x, y, r, t):
    glow(T.c, x, y, r, '#ffb02e', 0.75)
    T.shape(star(x, y, r*1.18, r*1.02, 16, rot=t*0.3), '#ffd43b', line=False)
    T.shape(ellipse_pts(x, y, r, r, 48), '#ffb82e', shadow='#ff8a1f', shade_dir=(1, 0.4), shade_w=0.3, lw=8)

def redstar(T, x, y, r, t):
    glow(T.c, x, y, r*(1 + 0.08*math.sin(t*4)), '#ff5a3a', 0.9)
    T.shape(ellipse_pts(x, y, r, r, 40), '#ff7a52', shadow='#d9452a', shade_dir=(1, 0.4), shade_w=0.3, lw=7)

def earth(T, x, y, r):
    T.shape(ellipse_pts(x, y, r, r, 56), '#3a8be8', shadow='#2a62b8', shade_dir=(1, 0.4), shade_w=0.3, lw=8)
    for (dx, dy, rx, ry) in ((-0.3, -0.25, 0.35, 0.22), (0.35, 0.2, 0.28, 0.3), (-0.1, 0.5, 0.25, 0.14)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, rx*r, ry*r, 24), '#3fb950', lw=5)

def road(c, t, y0, y1, w0=360, w1=16, col='#3b3b4a', speed=0.9):
    """perspective space highway from the bottom (y0, half width w0) up to the vanishing point (y1, w1)"""
    c.save()
    c.move_to(540 - w0, y0); c.line_to(540 - w1, y1); c.line_to(540 + w1, y1); c.line_to(540 + w0, y0); c.close_path()
    c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve()
    c.set_source_rgb(*hexc('#2b2735')[:3]); c.set_line_width(10); c.stroke()
    for side in (-1, 1):
        c.move_to(540 + side*(w0 - 26), y0); c.line_to(540 + side*w1*0.6, y1); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke()
    for k in range(9):
        p = ((k/9) + t*speed*0.25) % 1          # 0 = far, 1 = near
        q = p*p
        ya = y1 + (y0 - y1)*q; yb = y1 + (y0 - y1)*min(1, (p + 0.045)**2)
        wa = 4 + 18*q
        c.move_to(540 - wa/2, ya); c.line_to(540 + wa/2, ya); c.line_to(540 + wa/2 + 4*q, yb); c.line_to(540 - wa/2 - 4*q, yb); c.close_path()
        c.set_source_rgb(*hexc(GOLD_)[:3]); c.fill()
    c.restore()

def car_kiko(K, T, t, x, y, s, beard=0.0, P=None, bounce=True):
    """Kiko in a little red convertible seen from behind, face turned to us; (x, y) = road contact centre"""
    by = y - (6*s*abs(math.sin(t*9)) if bounce else 0)
    for side in (-1, 1):
        T.shape(ellipse_pts(x + side*190*s, by - 40*s, 58*s, 48*s, 24), '#2b2735', lw=6)
    ks = 0.6*s; fx, fy = x, by - 100*s
    P = P or pose('happy', 'wave', look=(0, -0.2))
    K.kiko(T, t, **dict(P, x=fx, y=fy, s=ks, legs=False))
    body = [(x - 255*s, by - 60*s), (x - 255*s, by - 225*s), (x - 205*s, by - 300*s), (x + 205*s, by - 300*s),
            (x + 255*s, by - 225*s), (x + 255*s, by - 60*s)]
    T.shape(body, '#ff3d4f', shadow='#c92a3a', shade_dir=(1, 0.3), shade_w=0.3, lw=8)
    T.shape([(x - 250*s, by - 95*s), (x + 250*s, by - 95*s), (x + 250*s, by - 60*s), (x - 250*s, by - 60*s)], '#2b2735', lw=5)
    for side in (-1, 1):
        T.shape([(x + side*150*s, by - 230*s), (x + side*225*s, by - 230*s), (x + side*225*s, by - 180*s), (x + side*150*s, by - 180*s)],
                '#ffd43b', lw=5)
    T.shape([(x - 75*s, by - 210*s), (x + 75*s, by - 210*s), (x + 75*s, by - 150*s), (x - 75*s, by - 150*s)], '#ffffff', lw=5)
    if beard > 0.01:   # beard grows from Kiko's chin and drapes over the car
        hy = fy - 520*ks
        L = 60*ks + beard*560*s
        sw = 10*s*math.sin(t*3)
        wd = 60*s*beard
        pts = [(fx - 110*ks, hy + 50*ks), (fx - 150*ks - wd, hy + 120*ks + L*0.35), (fx - 120*ks - wd*0.8 + sw, hy + 110*ks + L*0.75),
               (fx - 60*ks + sw, hy + 100*ks + L), (fx + sw*0.6, hy + 80*ks + L*1.06), (fx + 60*ks + sw, hy + 100*ks + L),
               (fx + 120*ks + wd*0.8 + sw, hy + 110*ks + L*0.75), (fx + 150*ks + wd, hy + 120*ks + L*0.35), (fx + 110*ks, hy + 50*ks)]
        T.shape(pts, '#eef2f7', shadow='#c9d1dc', shade_w=0.3, lw=7)
        T.shape([(fx - 90*ks, hy + 78*ks), (fx, hy + 62*ks), (fx + 90*ks, hy + 78*ks), (fx + 60*ks, hy + 102*ks), (fx, hy + 88*ks),
                 (fx - 60*ks, hy + 102*ks)], '#ffffff', lw=5)

def hwy_sign(c, x, y, w, rows, k=1.0, reveal=-1):
    """green highway-style sign: rows = [(name, value)], value hidden as '?' until revealed"""
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    h = 110 + 104*len(rows)
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgb(*hexc('#1f7a45')[:3]); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    c.rectangle(-w/2 + 16, -h/2 + 16, w - 32, h - 32); c.set_line_width(4); c.stroke()
    c.restore()
    label(c, 'TRIP TIME @ 60 MPH', x, y - h*k/2 + 70*k, 54*k, '#ffffff', 0, 1.0)
    for j, (nm, val) in enumerate(rows):
        yy = y - h*k/2 + (150 + 104*j)*k
        label(c, nm, x - w*k*0.22, yy, 58*k, '#ffffff', 0, 1.0)
        label(c, val if j <= reveal else '?', x + w*k*0.3, yy, 64*k, GOLD_ if j <= reveal else '#ffffff', 0, 1.0)

def rung_at(t): return max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])

def fmt_val(i, v):
    n = int(round(v))
    return '{} {}'.format(max(n, 0 if i else 0), RUNGS[i][2] if not (i == 0 and n != 1) else 'HOURS')

# ------------------------------------------------------------------ shots
def sh_sign(K, T, t, u):
    c = T.c
    grad(c, '#1a2a6a', '#5aa0e6')
    starfield(c, t, 0.6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    moon(T, 820, 300, 90)
    road(c, t, 1700, 760)
    hwy_sign(c, 540, 600, 860, [('SPACE', ''), ('MOON', ''), ('SUN', ''), ('STAR', '')], back((u + 0.25)/0.3, 1.5))
    car_kiko(K, T, t, 540, 1560, 0.9, P=pose('excited', 'arms_up', look=(0, -0.5)))

def sh_ladder(K, T, t, u):
    i = rung_at(t)
    c = T.c
    bgs = [('#0a1240', '#5aa0e6'), ('#05030f', '#1a1440'), ('#1a0a05', '#3a1a20'), ('#030208', '#120a24')]
    grad(c, *bgs[i])
    starfield(c, t, 0.5 if i == 0 else 1.0)
    tt = t - T_RUNG[i]; tr = t - T_REV[i]
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*min(tt, 3)/3
    vp = 760
    # destination at the end of the road (pops in at the rung start)
    k = 0.6 + 0.4*back((tt + 0.02)/0.3, 1.5)
    if i == 0:
        T.cx, T.cy, T.z = 540, 960, 1.0
        c.save(); c.set_dash([30, 20]); c.set_line_width(10); c.set_source_rgb(*hexc(CYAN)[:3])
        c.move_to(40, vp + 40); c.line_to(1040, vp + 40); c.stroke(); c.restore()
        label(c, 'SPACE STARTS HERE', 540, vp - 10, 62, CYAN, 0, k)
        earth(T, 540, 2900, 1250)     # we are still on the ground
    elif i == 1:
        moon(T, 540, vp - 60, 150*k)
    elif i == 2:
        sun(T, 540, vp - 70, 210*k, t)
    else:
        redstar(T, 540, vp - 40, 70*k, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    if i:
        earth(T, 140, 1380, 70/(i**0.8))   # home shrinking behind us
    road(c, t, 1700, vp + (40 if i == 0 else 0))
    beard = RUNGS[i][4]*clamp(ease((tr + 0.1)/1.2)) if i >= 2 else 0.0
    if i == 3: beard = 0.55 + 0.45*clamp(ease((tr + 0.1)/1.2))
    if i == 3 and t > K.S(5) - 0.1:
        P = pose('worried', 'shrug', look=(0, -0.3))
    elif i >= 2:
        P = pose('shock', 'hands_head', look=(0, -0.4), o=0.6)
    else:
        P = pose('happy', 'wave', look=(0, -0.3))
    car_kiko(K, T, t, 540, 1560, 0.9, beard=beard, P=P)
    # trip clock (top)
    c.save(); c.rectangle(170, 300, 740, 190); c.set_source_rgba(0.05, 0.04, 0.12, 0.85); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke(); c.restore()
    label(c, 'TRIP CLOCK  (NONSTOP)', 540, 350, 48, CYAN, 0, 1.0)
    v = RUNGS[i][1]*clamp(ease(tr/0.8))
    txt = fmt_val(i, v) if tr > 0 else fmt_val(i, 0)
    label(c, txt, 540, 450, 96 if len(txt) < 12 else 1150/len(txt), GOLD_ if i < 3 else RED, 0, 1.0)
    label(c, RUNGS[i][0], 540, 180, 120 if len(RUNGS[i][0]) < 10 else 1150/len(RUNGS[i][0]), '#ffffff', -0.02,
          0.6 + 0.4*back((tt - 0.05)/0.25, 1.7))
    label(c, RUNGS[i][3], 540, 560, 54, '#ffffff', 0, back((tr - 0.6)/0.25, 1.7))
    if i == 3:
        label(c, 'ARE WE THERE YET?!', 540, 960, 84, '#ffffff', 0.04, back((t - K.S(5))/0.25, 1.7))

def sh_light(K, T, t, u):
    c = T.c
    grad(c, '#05030f', '#1a1440')
    starfield(c, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ex, ey, mx, my = 230, 1180, 860, 560
    earth(T, ex, ey, 150); moon(T, mx, my, 90)
    # beam: Earth -> Moon in about a second, repeating
    ph = (u % 1.4)/1.0
    if ph <= 1.0:
        hx = ex + (mx - ex)*ph; hy = ey + (my - ey)*ph
        tx = ex + (mx - ex)*max(0, ph - 0.35); ty = ey + (my - ey)*max(0, ph - 0.35)
        c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(tx, ty); c.line_to(hx, hy); c.set_source_rgba(1, 0.95, 0.5, 0.35); c.set_line_width(46); c.stroke()
        c.move_to(tx, ty); c.line_to(hx, hy); c.set_source_rgb(1, 0.97, 0.7); c.set_line_width(16); c.stroke(); c.restore()
    else:
        glow(c, mx, my, 90, '#fff3a0', 0.6*(1 - (ph - 1)/0.4))
    label(c, 'LIGHT: ~1 SECOND', 540, 300, 96, GOLD_, -0.02, 1.0)
    label(c, 'CAR: 166 DAYS', 400, 1430, 84, RED, 0.02, back((u - 0.9)/0.25, 1.7))
    # tiny car creeping off Earth
    T.cx, T.cy, T.z = 540, 960, 1.0
    car_kiko(K, T, t, ex + 40 + 6*u, ey - 95, 0.24, P=pose('happy', 'wave', look=(0.5, -0.4)))
    K.kiko(T, t, **pose('shock', 'hands_head', x=860, y=1660, s=0.44, look=(-0.6, -0.6), o=0.6))

PUNCH_BG = ('#2a3aa8', '#05030f')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    starfield(c, 0.3, 0.9, 50)
    moon(T, 290, 740, 150)
    road(c, 0.3, 1500, 820, w0=300, w1=12)
    car_kiko(KREF[0], T, 0.3, 470, 1380, 0.55, beard=0.8, P=pose('worried', 'shrug', look=(0, -0.3)), bounce=False)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub='47 MILLION YEARS?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    for j in range(4): T_RUNG[j] = K.L(j + 1); T_REV[j] = K.at(j + 1, 0.5)
    T_REV[0] = K.at(1, 0.72); T_REV[1] = K.at(2, 0.6)
    K.punch(0.0, 'DRIVE TO THE MOON?!', **P)
    K.custom(K.S(0) + 1.1, sh_sign, sfx='swoop')
    K.custom(K.L(1), sh_ladder, sfx='swoop')
    K.custom(K.L(6), sh_light, sfx='swoop')
    K.sfx += [(T_REV[j] + 0.8, 'chime4' if j else 'chime', 0.2 + 0.02*j) for j in range(4)]
    K.sfx += [(K.L(j + 1), 'swoop', 0.14) for j in range(1, 4)]
    t_end = K.L(7); K.punch(t_end, 'DRIVE TO THE MOON?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1470, 'MOON TRIP!', '#ff8a1f', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1605, 'STAY HOME!', '#3fb950', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#2a3aa8', '#05030f', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    starfield(c, 0.3, 0.8, 50)
    moon(T, 760, 900, 190)
    road(c, 0.3, 1900, 1020, w0=420, w1=14)
    car_kiko(K, T, 0.3, 470, 1640, 0.95, beard=0.8, P=pose('shock', 'hands_head', o=0.8, look=(0, -0.3)), bounce=False)
    big_text(c, 'DRIVE TO', 540, 240, 200, max_w=1000)
    big_text(c, 'THE MOON?!', 540, 450, 200, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 800, 680, 150, '166 DAYS!', '#ff3d4f', 0.08)
