# SPINE: we race faster and faster things up a speed ladder (car -> jet -> space station), until a speck the size of a
# grain of sand beats them all at 78,000 mph, so it slams into the air, burns up, and draws a shooting star in the sky.
"""EP48 - How FAST Is a Shooting Star? (Short, FORMATS.md §4d LADDER, space family)
Format: §4d LADDER (speed ladder, biggest last) with a timely hook: the Geminid meteor shower peaks the night of
Dec 13-14, 2026 (3 nights after upload). Mandatory K.punch frame 0 ('78,000 MPH!' / 'A GRAIN OF SAND?!' + a blazing
meteor over a night hill + shocked Kiko, all visible at 0.0 s) and a seamless loop (loop=True, last frame = frame 0).
Topic family: space / meteors. Yesterday's last Short was body / air pressure (ears pop), so this is a different family.
Experiment (one variable): LIVE-EVENT TIE-IN. A real date on screen and in the last line ('DEC 13-14: LOOK UP!') to give
viewers a reason to send it to a friend before the night (share trigger). First rung (car 60 MPH) revealed at ~4.6 s.
Gate score: curiosity 4 (everyone has seen one, nobody knows the speed), relatable 4 (this week's sky event, December),
visual 5 (things zooming + a fiery streak), fact certainty 4 (NASA x3, Space.com, Caltech, NPS), freshness 3 (meteor
explainers exist; our race ladder + this-week date) = 20/25.
Facts (checked, 2+ sources each):
- Geminid meteors hit the air at about 35 km/s = 22 miles per second, about 78,000-79,000 mph: NASA Science 'Geminids'
  fast facts ('22 miles (35 kilometers) per second'); NASA Watch the Skies blog ('Geminids travel 78,000 mph (35 km/s)');
  Space.com 2026 ('up to 79,000 miles per hour (126,000 kmph)').
- Most shooting-star meteoroids are between a grain of sand and a pea and burn up in the atmosphere: NASA Science
  'Meteors & Meteorites Facts'; NPS 'Shooting Stars' ('from a grain of sand to a boulder').
- They burn up high: most Geminids at 45-55 miles up (NASA Watch the Skies blog).
- The ISS orbits at about 17,000+ mph: Caltech IPAC Cool Cosmos (~17,150 mph); NASA (17,500 mph). We say 17,000.
- Airliner cruise ~550 mph; highway car 60 mph (everyday reference values).
- Geminid peak night Dec 13-14, 2026; active Dec 4-17; 40-50 per hour under dark skies, up to ~120-150 in perfect
  conditions; parent body asteroid 3200 Phaethon; a thin crescent Moon sets early: NASA Science 'Geminids' (2026 dates),
  Space.com 2026, Farmers' Almanac 2026.
Sources: NASA Science (Geminids; Meteors & Meteorites Facts), NASA Watch the Skies blog, Space.com, Caltech IPAC Cool
Cosmos, National Park Service, Farmers' Almanac.
No real people, no brands. Generic car / jet / station drawings (no logos, flags or names)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How fast is a shooting star? Let's race!", cap="How FAST is a SHOOTING STAR? Let's RACE!", gap=0.1),
    dict(who=N, text="A car on the highway? Sixty miles an hour.", cap="A CAR on the highway? 60 MPH.", gap=0.08),
    dict(who=N, text="A jet plane? About five hundred fifty!", cap="A JET plane? About 550 MPH!", gap=0.08),
    dict(who=N, text="The space station? Seventeen thousand!", cap="The SPACE STATION? 17,000 MPH!", gap=0.08),
    dict(who=K_, text="Nothing beats that!", cap="NOTHING beats that!", gap=0.08),
    dict(who=N, text="A shooting star does. Seventy-eight thousand miles an hour! And it's only as big as a grain of sand.",
         cap="A SHOOTING STAR does. 78,000 MPH! And it's only as big as a GRAIN OF SAND.", gap=0.1),
    dict(who=N, text="It slams into the air so hard, it burns up in a flash of light.",
         cap="It SLAMS into the air so hard, it BURNS UP in a flash of light!", gap=0.1),
    dict(who=K_, text="See the Geminids on December thirteenth and fourteenth! Will you look up? Comment below!",
         cap="See the GEMINIDS on DECEMBER 13-14! Will you LOOK UP? Comment below!", gap=1.3),
]
META = dict(
    id='ep48_shooting_star_speed', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How FAST Is a Shooting Star? \U0001F300 #Swirlverse",
    description=("How fast is a shooting star? Let's race! \U0001F320\n"
                 "• A car on the highway: 60 mph (about 100 km/h)\n"
                 "• A jet plane: about 550 mph (about 900 km/h)\n"
                 "• The International Space Station: about 17,000 mph (about 28,000 km/h)\n"
                 "• A Geminid shooting star: about 78,000 mph (35 km/s, about 126,000 km/h)!\n"
                 "Most shooting stars are only the size of a grain of sand or a pea. They hit the air so fast that they "
                 "burn up in a flash of light, most Geminids about 45-55 miles (70-90 km) up.\n"
                 "\U0001F4C5 The Geminid meteor shower peaks the night of December 13-14, 2026. Under dark skies you may "
                 "see 40-50 an hour (more in perfect conditions), and a thin Moon sets early. The Geminids come from an "
                 "asteroid called 3200 Phaethon.\n"
                 "Will you look up? Comment below \U0001F447 Send this to someone to watch with!\n\n"
                 "Sources: NASA Science (Geminids; Meteors & Meteorites facts), NASA Watch the Skies, Space.com, "
                 "Caltech IPAC Cool Cosmos, National Park Service, Farmers' Almanac.\n\n"
                 "#shorts #science #space #geminids #meteorshower #swirlverse"),
    tags=['how fast is a shooting star', 'shooting star speed', 'geminid meteor shower 2026', 'geminids', 'meteor shower',
          'how fast do meteors travel', 'what is a shooting star', 'space facts', 'speed comparison', 'science facts',
          'science shorts', 'december sky', 'swirlverse', 'animation'],
    topic="how fast is a shooting star / meteor speed ladder + Geminids 2026 (car 60 mph, jet ~550, ISS ~17,000 (Caltech 17,150 / NASA 17,500), Geminid meteor 35 km/s = ~78,000 mph - NASA Science + NASA blog + Space.com; meteoroids grain of sand to pea - NASA, NPS; burn up 45-55 mi up - NASA blog; Geminids peak night Dec 13-14 2026, 40-50/h dark skies, parent asteroid 3200 Phaethon)",
    category='space / meteors',
    hook="K.punch 78,000 MPH! / A GRAIN OF SAND?! + blazing meteor over a night hill + shocked Kiko at frame 0 -> SPEED LADDER wide with 4 hidden rungs -> one rung per line: car 60 zooms by, jet 550, space station 17,000, Kiko 'nothing beats that!', shooting star 78,000 fills the whole bar -> grain of sand on a fingertip -> grain hits the air and burns into a streak (BURNS UP ~50 MILES UP) -> Kiko on a hill under Geminid streaks DEC 13-14 -> punch frame rebuilt with I'LL LOOK UP! / TOO COLD! chips (loop=True)",
)
DROPS = []

INK = '#1d1420'
BG = ('#2b2f8f', '#070720')
GOLD = '#ffd43b'
FIRE, FIRE2 = '#ffb13b', '#ff5a1f'
RUNGS = [  # name, mph, colour
    ('CAR', 60, '#7dff9a'),
    ('JET', 550, '#7fd0ff'),
    ('SPACE STATION', 17000, '#c58cff'),
    ('SHOOTING STAR', 78000, '#ffb13b'),
]
ROW_Y = [1570, 1400, 1230, 1060]
BX0, BX1 = 300, 1000
REVEAL = [None]*4

# ------------------------------------------------------------------ backgrounds
def night(T, t, seed=1, n=60):
    c = T.c
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc('#070720')[:3]); g.add_color_stop_rgb(0.7, *hexc('#24206a')[:3]); g.add_color_stop_rgb(1, *hexc('#3b2f8f')[:3])
    c.set_source(g); c.paint()
    for i in range(n):
        x = (i*137.5 + seed*31) % 1080; y = (i*251.3 + seed*17) % 1500
        tw = 0.6 + 0.4*math.sin(t*3 + i)
        T.dot(x, y, (1.5 + (i % 3))*tw, '#ffffff')

def hill(T, col='#1b1640', y=1500):
    T.shape([(-300, 2400), (-300, y + 60), (200, y - 40), (600, y + 20), (1000, y - 60), (1400, y + 40), (1400, 2400)], col, lw=7)

# ------------------------------------------------------------------ props (original generic drawings)
def meteor(T, t, x, y, s=1.0, ang=-2.5, tail=600, k=1.0):
    """glowing meteor head at (x, y) with a fiery tail pointing back along angle ang (radians, direction it came FROM)"""
    if k <= 0.01: return
    dx, dy = math.cos(ang), math.sin(ang)
    L = tail*s*k
    for w, col, a in ((70, '#ff5a1f', 0.25), (44, '#ffb13b', 0.55), (20, '#fff3b0', 0.95)):
        pts = []
        for i in range(9):
            f = i/8
            pts.append((x + dx*L*f, y + dy*L*f))
        T.stroke(pts, lw=w*s*(1.0), col=col, alpha=a)
    T.glow(x, y, 60*s, '#ffd27a', rings=((1.8, 0.12), (1.35, 0.22)))
    T.shape(ellipse_pts(x, y, 30*s, 30*s), '#fff6d0', shadow=FIRE, lw=5)

def car(T, t, x, y, s=1.0):
    T.shape([(x - 150*s, y + 30*s), (x - 140*s, y - 30*s), (x - 70*s, y - 40*s), (x - 30*s, y - 95*s), (x + 70*s, y - 95*s),
             (x + 115*s, y - 40*s), (x + 150*s, y - 30*s), (x + 155*s, y + 30*s)], '#ff4f6a', shadow='#c7324d', lw=7*s)
    T.shape([(x - 15*s, y - 82*s), (x + 60*s, y - 82*s), (x + 92*s, y - 42*s), (x - 15*s, y - 42*s)], '#bfefff', lw=5*s)
    for wx in (-85, 90):
        a = t*20
        T.shape(ellipse_pts(x + wx*s, y + 35*s, 36*s, 36*s), INK, lw=4*s)
        T.shape(ellipse_pts(x + wx*s, y + 35*s, 15*s, 15*s), '#c9ccd6', lw=3*s)

def jet(T, t, x, y, s=1.0):
    T.shape([(x - 190*s, y - 10*s), (x + 150*s, y - 22*s), (x + 200*s, y), (x + 150*s, y + 22*s), (x - 190*s, y + 14*s)], '#f3f5fb', shadow='#b9c4d8', lw=7*s)
    T.shape([(x - 20*s, y), (x - 90*s, y + 120*s), (x - 40*s, y + 120*s), (x + 50*s, y)], '#dfe5f2', shadow='#aab6cc', lw=6*s)
    T.shape([(x - 150*s, y - 8*s), (x - 200*s, y - 90*s), (x - 160*s, y - 90*s), (x - 110*s, y - 10*s)], '#3a8fd8', lw=6*s)
    for i in range(5):
        T.dot(x + (-60 + 38*i)*s, y - 6*s, 6*s, '#3a8fd8')

def station(T, t, x, y, s=1.0):
    T.stroke([(x - 210*s, y), (x + 210*s, y)], lw=16*s, col='#c9ccd6')
    for sx in (-1, 1):
        for j in (0, 1):
            px = x + sx*(120 + j*90)*s
            T.shape(rect(px - 35*s, y - 120*s, 70*s, 240*s), '#2b4fb8', shadow='#1b3380', lw=5*s)
            for k in range(1, 4):
                T.stroke([(px - 35*s, y - 120*s + 60*k*s), (px + 35*s, y - 120*s + 60*k*s)], lw=3*s, col='#7fa8ff')
    T.shape(rect(x - 60*s, y - 28*s, 120*s, 56*s), '#f3f5fb', shadow='#b9c4d8', lw=6*s)
    T.shape(ellipse_pts(x, y, 26*s, 26*s), '#ffd43b', lw=4*s)

def star_icon(T, t, x, y, s=1.0):
    meteor(T, t, x - 30*s, y + 30*s, 0.55*s, ang=-0.62, tail=240)

ICONS = [car, jet, station, star_icon]

def speed_lines(T, t, y, n=7, col='#ffffff', a=0.5, spd=1.0, x0=-100, x1=1180):
    for i in range(n):
        yy = y + (i - n/2)*26
        ph = (t*2.5*spd + i*0.37) % 1.0
        xa = x1 - (x1 - x0)*ph
        T.stroke([(xa, yy), (xa + 160, yy)], lw=6, col=col, alpha=a)

# ------------------------------------------------------------------ the ladder
def rung_fill(i, t):
    r = REVEAL[i]
    if r is None or t < r: return 0.0
    return ease((t - r)/0.9)

def ladder(T, t, focus=None, show_title=True):
    c = T.c
    for x in (245, 1040):
        T.stroke([(x, 1660), (x, 960)], lw=24, col='#5a4c8a')
        T.stroke([(x, 1660), (x, 960)], lw=12, col='#8a7bd6')
    top = RUNGS[-1][1]
    for i, (name, mph, col) in enumerate(RUNGS):
        y = ROW_Y[i]
        f = rung_fill(i, t)
        hl = focus == i
        T.shape(rect(BX0, y - 62, BX1 - BX0, 124), '#241a4a' if not hl else '#33266a', lw=8)
        if f > 0.01:
            w = max((BX1 - BX0)*mph/top*f, 16)
            T.shape(rect(BX0, y - 62, w, 124), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=7)
        X, Y = T.xf((BX0 + 360, y + 28))
        if f <= 0.0:
            label(c, '? MPH', X, Y, 64*T.z, GOLD, 0.0, 1.0, FONT, 9*T.z)
        else:
            v = mph*f
            txt = '{:,} MPH'.format(int(round(v/10.0)*10) if mph > 100 else int(round(v)))
            if f >= 0.999: txt = '{:,} MPH'.format(mph)
            label(c, txt, X, Y, 64*T.z, '#ffffff', -0.02, 1.0, FONT, 9*T.z)
        nX, nY = T.xf((BX0 + 360, y - 30))
        label(c, name, nX, nY, max(54*T.z, 50), GOLD if hl else '#ffffff', 0, 1.0, FONT, 8*T.z)
        ICONS[i](T, t, 140, y, 0.42 if not hl else 0.5)
    if show_title:
        label(c, 'THE SPEED LADDER', 540, 330, 110, '#ffffff', -0.03, 1.0)
        label(c, 'WHO IS FASTEST?', 540, 470, 70, GOLD, 0.02, 1.0, FONT, 9)

# ------------------------------------------------------------------ shots
def punch_hero(T, t, x, y, k):
    """frame-0 hero: a blazing meteor streaking down over a dark hill (fully drawn at 0.0 s)"""
    hill(T, '#1b1640', 1560)
    meteor(T, t, 330, 1010, 1.35*k, ang=-0.62, tail=900)

PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.6, -0.4))

def sh_wide(K, T, t, u):
    night(T, t, 2)
    T.cx, T.cy, T.z = 540, 980, 0.98 + 0.02*u
    ladder(T, t)

def make_rung(i):
    """top: the rung's racer zooms across (show it happening); bottom: the ladder fills"""
    def fn(K, T, t, u):
        night(T, t, 3 + i)
        name, mph, col = RUNGS[i]
        # racer lane
        spd = [0.35, 0.6, 1.0, 2.4][i]
        speed_lines(T, t, 640, 7, col, 0.45, spd)
        span = 1500
        ph = ((u*spd*0.55) % 1.0)
        rx = 1250 - span*ph if i < 3 else 540 + 60*math.sin(u*0.6)
        if i == 0: car(T, t, rx, 690, 1.25)
        elif i == 1: jet(T, t, rx, 640, 1.15)
        elif i == 2: station(T, t, rx, 640, 1.05)
        else: meteor(T, t, 640 + 30*math.sin(u*0.8), 690, 1.3, ang=-0.2, tail=1100)
        old = (T.cx, T.cy, T.z)
        T.cx, T.cy, T.z = 540, 930, 0.92
        ladder(T, t, focus=i, show_title=False)
        T.cx, T.cy, T.z = old
        r = REVEAL[i]
        if r is not None and t >= r:
            label(T.c, '{:,} MPH'.format(mph), 540, 330, 150 if mph < 10000 else 140, col, -0.04, back((t - r)/0.3, 1.7))
        else:
            label(T.c, '? MPH', 540, 330, 140, GOLD, -0.04, 1.0)
        label(T.c, name, 540, 470, 80, '#ffffff', 0.02, 1.0)
    return fn

def sh_kiko(K, T, t, u):
    """Kiko smug on the hill, pointing at the space station sliding over"""
    night(T, t, 9)
    T.cx, T.cy, T.z = 540, 1050, 1.15 + 0.03*u
    station(T, t, 1050 - 260*u, 760, 0.7)
    hill(T, '#2a2160', 1500)
    K.kiko(T, t, **pose('smug', 'point', x=380, y=1720, look=(0.6, -0.5)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'NOTHING BEATS IT?', 540, 300, 100, GOLD, -0.04, back((u - 0.05)/0.3, 1.6))

def sh_star(K, T, t, u):
    """the shooting star rung: ladder at full size, the star bar fills the whole track"""
    make_rung(3)(K, T, t, u)
    r = REVEAL[3]
    if r is not None and t > r + 0.9:
        label(T.c, '4X THE SPACE STATION!', 540, 900, 64, '#ffffff', 0.02, back((t - r - 0.9)/0.3, 1.5), FONT, 9)

def sh_grain(K, T, t, u):
    """a single grain of sand on a fingertip, glowing ring: THAT's a shooting star"""
    night(T, t, 11)
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.05*u
    T.shape([(240, 2300), (260, 1250), (330, 1080), (540, 1020), (750, 1080), (820, 1250), (840, 2300)], '#ffc9a8', shadow='#e8a07c', shade_dir=(1, 0.3), shade_w=0.3, lw=9)
    T.shape(ellipse_pts(540, 1130, 150, 70), '#ffe0cc', lw=5, alpha=0.8)
    pulse = 1 + 0.08*math.sin(t*6)
    T.glow(540, 990, 40*pulse, '#ffd27a', rings=((2.2, 0.12), (1.5, 0.22)))
    T.shape([(520, 985), (536, 968), (558, 975), (562, 995), (545, 1006), (524, 1000)], '#e8c27a', shadow='#b8904a', lw=5)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'A GRAIN OF SAND!', 540, 330, 110, GOLD, -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, '(UP TO A PEA)', 540, 470, 64, '#ffffff', 0.02, back((u - 0.5)/0.3, 1.5), FONT, 9)

def sh_burn(K, T, t, u):
    """side view: the grain dives into the air layer, heats, glows into a long streak and burns away (show it happening)"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    c.set_source_rgb(*hexc('#05051a')[:3]); c.paint()
    for i in range(40):
        T.dot((i*137.5) % 1080, (i*97.3) % 1000, 2 + i % 2, '#ffffff')
    # air layer (glowing band) + Earth
    T.shape(ellipse_pts(540, 3300, 2400, 2250), '#4fa8ff', lw=0, line=False, alpha=0.22)
    T.shape(ellipse_pts(540, 3300, 2250, 2000), '#7fd0ff', lw=0, line=False, alpha=0.18)
    T.shape(ellipse_pts(540, 3300, 2050, 1580), '#3d7bfd', shadow='#2a56c0', shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    T.shape([(260, 1760), (480, 1735), (560, 1800), (330, 1840)], '#47c2a0', lw=6)
    air_top = 1060
    p = clamp(u/2.6)
    x = 1000 - 560*p; y = 260 + 1100*p
    hot = clamp((y - air_top)/140)
    left = 1.0 - clamp((u - 2.3)/0.6)          # burns away
    if hot <= 0.02:
        T.shape(ellipse_pts(x, y, 13, 13), '#e8c27a', lw=4)
        T.stroke([(x, y), (x + 45, y - 90)], lw=4, col='#ffffff', alpha=0.4)
    elif left > 0.02:
        meteor(T, t, x, y, (0.45 + 0.75*hot)*(0.4 + 0.6*left), ang=-1.1, tail=(150 + 650*hot)*(0.5 + 0.5*left))
    if u > 2.3:
        # fading glow trail where it burned up
        k = 1.0 - clamp((u - 2.3)/1.4)
        T.stroke([(440 + 140*f, 1360 - 280*f) for f in (0, 0.5, 1)], lw=26, col='#ffb13b', alpha=0.5*k)
        for j in range(8):
            T.dot(440 + 20*j + 8*math.sin(t*9 + j), 1360 - 40*j + 6*math.cos(t*7 + j), 5, '#fff3b0')
    if 2.25 < u < 2.6:
        flash(c, t, t - u + 2.3, 0.12, 0.35)
    label(c, 'SPACE', 200, 560, 70, '#ffffff', 0, 1.0, FONT, 9)
    label(c, 'AIR', 140, 1180, 70, '#bfefff', 0, 1.0, FONT, 9)
    label(c, 'SLAM!', 760, 1180, 120, FIRE, 0.06, back((u - 1.85)/0.25, 1.7))
    label(c, 'BURNS UP', 540, 300, 120, GOLD, -0.03, back((u - 2.3)/0.3, 1.6))
    label(c, '~50 MILES UP!', 540, 440, 84, '#ffffff', 0.02, back((u - 2.6)/0.3, 1.6), FONT, 10)

def sh_sky(K, T, t, u):
    """Kiko on the hill, Geminid streaks fly across the sky, the date pops"""
    night(T, t, 13, 80)
    T.cx, T.cy, T.z = 540, 1020, 1.08 - 0.03*u
    for j in range(6):
        ph = ((u*0.9 + j*0.29) % 1.2)
        if ph < 0.6:
            k = ph/0.6
            sx = 1000 - j*110; sy = 620 + (j*170) % 500
            meteor(T, t, sx - 420*k, sy + 300*k, 0.35, ang=-0.62, tail=260*min(1, k*2))
    hill(T, '#1b1640', 1520)
    K.kiko(T, t, **pose('excited', 'point', x=360, y=1760, look=(0.6, -0.7)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'GEMINIDS', 540, 300, 130, '#ffffff', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'DEC 13-14: LOOK UP!', 540, 450, 84, GOLD, 0.02, back((u - 0.4)/0.3, 1.6), FONT, 10)

def shots(K):
    REVEAL[0] = K.at(1, 0.75); REVEAL[1] = K.at(2, 0.7); REVEAL[2] = K.at(3, 0.65); REVEAL[3] = K.at(5, 0.42)
    K.punch(0.0, '78,000 MPH!', sub='A GRAIN OF SAND?!', hero=punch_hero, bg=BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_wide, sfx='swoop')
    K.custom(K.L(1), make_rung(0), sfx='swoop')
    K.custom(K.L(2), make_rung(1), sfx='swoop')
    K.custom(K.L(3), make_rung(2), sfx='swoop')
    K.custom(K.L(4), sh_kiko, sfx='boing')
    K.custom(K.L(5), sh_star, sfx='swoop')
    t_grain = K.at(5, 0.66)
    K.custom(t_grain, sh_grain, sfx='pop2')
    K.custom(K.L(6), sh_burn, sfx='whistle_up')
    K.sfx += [(K.L(6) + 1.0, 'pop', 0.3)]
    K.custom(K.L(7), sh_sky, sfx='swoop')
    for i, r in enumerate(REVEAL):
        K.sfx += [(r, 'pop2', 0.24), (r + 0.85, 'chime', 0.18)]
    # LOOP ending: rebuild the punch frame; it runs back to its exact frame-0 state at the end; poll chips bottom-left
    t_end = K.at(7, 0.62)
    K.punch(t_end, '78,000 MPH!', sub='A GRAIN OF SAND?!', hero=punch_hero, bg=BG, kiko_pose=PUNCH_KIKO)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 270, 1500, "I'LL LOOK UP!", '#ff8a1f', k1)
        poll_chip(T.c, 270, 1640, 'TOO COLD!', '#3a8fd8', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'SHOOTING STAR / 78,000 MPH?!' + blazing meteor (as in the video) + shocked Kiko + 'GRAIN OF SAND!' sticker"""
    burst(c, W, H, 540, 1150, '#3b2f8f', '#070720', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    for i in range(40):
        T.dot((i*137.5) % 1080, 600 + (i*97.3) % 1000, 2 + i % 3, '#ffffff')
    hill(T, '#1b1640', 1600)
    meteor(T, 0.3, 330, 1050, 1.6, ang=-0.62, tail=900)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=790, y=1930, s=1.0, face=-1))
    big_text(c, 'SHOOTING STAR', 540, 240, 140, max_w=1010)
    big_text(c, '78,000 MPH?!', 540, 420, 170, hl=0, hl_col='#ffb13b', max_w=1010)
    emoji_burst(c, 790, 720, 150, 'SAND GRAIN!', '#ff5a1f', 0.12)
