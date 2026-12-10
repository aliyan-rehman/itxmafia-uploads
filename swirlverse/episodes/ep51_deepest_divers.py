# SPINE: we dive down a depth ladder (you 40 m -> penguin -> turtle -> elephant seal) while the water turns from blue to
# black, until a whale most people have never heard of sinks past them all to 2,992 m, so it wins on a single breath.
"""EP51 - Which Animal Dives the DEEPEST? (Short, FORMATS.md §4d LADDER, ocean / animals family)
Format: §4d LADDER (depth ladder, deepest last). Mandatory K.punch frame 0 ('2,992 M DOWN!' / 'ON ONE BREATH?!' + a whale
diving into the black with a depth gauge + shocked Kiko, all visible at 0.0 s) and a seamless loop (loop=True, the last
frame rebuilds frame 0 with PENGUIN! / WHALE! poll chips).
Topic family: ocean / deep sea. Yesterday's last Short was food / kitchen physics (popcorn), so this is a different family.
Experiment (one variable): DESCENT LADDER. The ladder runs DOWN instead of up: every rung shot sinks deeper, the water
colour darkens from bright blue to black, sunlight rays fade and a side depth gauge drops to the new record. Compare
% viewed and likes/views with the up-ladders (Sleep, Shooting star). First rung (YOU 40 M) revealed at ~3 s.
Gate score: curiosity 5 (a 'which one wins' with an unknown winner), relatable 3 (everyone knows penguins, turtles,
seals; few know beaked whales), visual 5 (animals diving into darkness), fact certainty 5 (Guinness x2, AAD, CSIRO,
National Geographic, Science News, NHM, PADI), freshness 3 (deep-diver lists exist; our descending ladder + 3 h 42 min
breath payoff) = 21/25.
Facts (checked, 2+ sources each; all are the deepest RECORDED dives):
- Recreational scuba limit 40 m (130 ft): PADI ('as deep as 40 meters (130 feet), which is the recreational diving
  limit'); also stated by SSI / NAUI / Scuba Diving magazine.
- Emperor penguin 564 m (1,850 ft), deepest measured for any bird (2006): Guinness World Records ('564 metres (1,850 feet)
  by an emperor penguin'); Australian Antarctic Division (565 m). We say 564.
- Leatherback turtle 1,280 m (4,199 ft), 16 Dec 2006 off Cape Verde, published 2008: Guinness World Records; Live Science
  (quotes the same 1,280 m record; a 2024 claim of 1,344 m is unpublished, so not used).
- Southern elephant seal 2,388 m (~7,800 ft): CSIRO 'deepest diving animals' (2023); BBC Discover Wildlife.
- Cuvier's beaked whale 2,992 m (9,816 ft), deepest dive of any mammal (Schorr et al. 2014): National Geographic,
  CSIRO, Science News ('nearly 3,000 meters'). 9,816 ft = 1.86 miles -> 'nearly 2 miles'.
- Longest dive: 222 minutes = 3 h 42 min (Quick et al. 2020, J. Exp. Biol.): Science News, Natural History Museum London.
Sources: Guinness World Records, Australian Antarctic Division, CSIRO, National Geographic, Science News, Natural History
Museum (London), BBC Discover Wildlife, Live Science, PADI.
No real people, no brands. Generic original animal and diver drawings."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal dives the deepest?", cap="Which animal dives the DEEPEST?", gap=0.06),
    dict(who=N, text="You, with scuba gear? Forty meters.", cap="YOU with scuba gear? 40 M (130 FT).", gap=0.08),
    dict(who=N, text="An emperor penguin? Five hundred sixty-four!", cap="An EMPEROR PENGUIN? 564 M (1,850 FT)!", gap=0.08),
    dict(who=N, text="A leatherback turtle? Twelve hundred eighty!", cap="A LEATHERBACK TURTLE? 1,280 M (4,200 FT)!", gap=0.08),
    dict(who=N, text="An elephant seal? Almost twenty-four hundred!", cap="An ELEPHANT SEAL? 2,388 M (7,800 FT)!", gap=0.08),
    dict(who=K_, text="Nothing goes deeper than that!", cap="NOTHING goes deeper than that!", gap=0.08),
    dict(who=N, text="This whale does. Almost three thousand meters. Nearly two miles down!",
         cap="This WHALE does. 2,992 M! Nearly 2 MILES down!", gap=0.1),
    dict(who=N, text="And one held its breath for three hours and forty-two minutes!",
         cap="And one held its breath for 3 HOURS 42 MINUTES!", gap=0.1),
    dict(who=K_, text="Penguin or whale, which would you be? Comment below!",
         cap="PENGUIN or WHALE, which would you be? Comment below!", gap=1.3),
]
META = dict(
    id='ep51_deepest_divers', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Which Animal Dives the DEEPEST? \U0001F300 #Swirlverse",
    description=("Which animal dives the deepest? Let's go down! \U0001F30A\n"
                 "• You with scuba gear: about 40 m (130 ft), the recreational limit\n"
                 "• Emperor penguin: 564 m (1,850 ft), the deepest dive measured for any bird\n"
                 "• Leatherback turtle: 1,280 m (4,200 ft)\n"
                 "• Southern elephant seal: 2,388 m (about 7,800 ft)\n"
                 "• Cuvier's beaked whale: 2,992 m (9,816 ft), nearly 2 miles down, the deepest dive of any mammal!\n"
                 "One Cuvier's beaked whale also stayed under for 222 minutes: 3 hours and 42 minutes on a single breath.\n"
                 "These are the deepest dives scientists have recorded with tags. The deeper you go, the darker it gets: "
                 "sunlight fades out a few hundred meters down.\n"
                 "Penguin or whale, which would you be? Comment below \U0001F447\n\n"
                 "Sources: Guinness World Records, Australian Antarctic Division, CSIRO, National Geographic, Science News, "
                 "Natural History Museum (London), BBC Discover Wildlife, Live Science, PADI.\n\n"
                 "#shorts #science #animals #ocean #animalfacts #swirlverse"),
    tags=['which animal dives the deepest', 'deepest diving animal', 'cuvier\'s beaked whale', 'deepest dive',
          'emperor penguin dive', 'leatherback turtle', 'elephant seal', 'deep sea animals', 'ocean facts', 'animal facts',
          'depth comparison', 'science shorts', 'science facts', 'swirlverse', 'animation'],
    topic="which animal dives the deepest / deep-dive depth ladder (you scuba 40 m / 130 ft - PADI; emperor penguin 564 m - Guinness, AAD; leatherback turtle 1,280 m - Guinness, Live Science; southern elephant seal 2,388 m - CSIRO, Discover Wildlife; Cuvier's beaked whale 2,992 m / 9,816 ft - NatGeo, CSIRO, Science News; 222 min = 3 h 42 min breath hold, Quick 2020 - Science News, NHM)",
    category='animals / ocean',
    hook="K.punch '2,992 M DOWN!' / 'ON ONE BREATH?!' + whale diving into black water with a depth gauge + shocked Kiko at frame 0 -> DESCENT LADDER wide with 5 hidden rungs over blue-to-black water -> one dive per line, the water darkens and the side gauge drops: you 40, penguin 564, turtle 1,280, elephant seal 2,388 -> Kiko 'nothing deeper?' -> beaked whale sinks past them all to 2,992 -> full ladder -> 3 h 42 min breath clock -> Kiko: penguin or whale? -> punch frame rebuilt with PENGUIN! / WHALE! chips (loop=True)",
)
DROPS = []

INK = '#1d1420'
GOLD = '#ffd43b'
TOP, BOT = '#3fb0ff', '#020414'
RUNGS = [  # name, metres, feet label, colour
    ('YOU (SCUBA)', 40, '130 FT', '#7dff9a'),
    ('EMPEROR PENGUIN', 564, '1,850 FT', '#7fd0ff'),
    ('LEATHERBACK TURTLE', 1280, '4,200 FT', '#4fe0c0'),
    ('ELEPHANT SEAL', 2388, '7,800 FT', '#c58cff'),
    ('BEAKED WHALE', 2992, '9,816 FT', '#ffb13b'),
]
ROW_Y = [700, 880, 1060, 1240, 1420]
BX0, BX1 = 290, 1010
REVEAL = [None]*5
MAXD = 3000.0

def wcol(d):
    return mixc(TOP, BOT, clamp((max(d, 0)/MAXD)**0.45))

# ------------------------------------------------------------------ helpers: rotated local drawing
def mapper(x, y, ang, s):
    ca, sa = math.cos(ang), math.sin(ang)
    return lambda px, py: (x + (px*ca - py*sa)*s, y + (px*sa + py*ca)*s)

def ell(m, cx, cy, rx, ry, n=36):
    return [m(cx + rx*math.cos(2*math.pi*i/n), cy + ry*math.sin(2*math.pi*i/n)) for i in range(n)]

def poly(m, pts):
    return [m(px, py) for px, py in pts]

# ------------------------------------------------------------------ the divers (original generic drawings, +x = head)
def diver(T, t, x, y, s=1.0, ang=0.0):
    m = mapper(x, y, ang, s); k = math.sin(t*7)
    for sd in (-1, 1):   # legs + fins
        T.stroke(poly(m, [(-120, 20*sd), (-230, (34 + 8*k*sd)*sd)]), lw=40*s, col='#2b2f3a')
        T.shape(poly(m, [(-220, (20 + 8*k*sd)*sd), (-330, (60 + 20*k*sd)*sd), (-340, (10 + 10*k*sd)*sd)]), '#ff4fa3', lw=6*s)
    T.shape(poly(m, [(-110, -88), (90, -88), (90, -52), (-110, -52)]), '#ffd43b', shadow='#d9a91f', lw=6*s)
    T.shape(ell(m, 0, 0, 150, 58), '#2b2f3a', shadow='#171a22', lw=7*s)
    T.stroke(poly(m, [(60, 30), (200, 60)]), lw=30*s, col='#2b2f3a')
    T.shape(ell(m, 195, 0, 58, 58), '#ffcf9e', shadow='#e8a87c', lw=6*s)
    T.shape(poly(m, [(205, -45), (262, -45), (262, 20), (205, 20)]), '#8fe3ff', lw=6*s)
    T.dot(*m(235, -12), 9*s, INK)

def penguin(T, t, x, y, s=1.0, ang=0.0):
    m = mapper(x, y, ang, s); fl = 0.5 + 0.5*math.sin(t*9)
    T.shape(poly(m, [(-180, 10), (-260, -20), (-250, 40)]), '#ff9a2e', lw=5*s)
    for sd in (-1, 1):
        T.shape(poly(m, [(60, 40*sd), (-110, (90 + 60*fl)*sd), (-60, 50*sd)]), '#1d2233', lw=6*s)
    T.shape(ell(m, 0, 0, 200, 88), '#1d2233', shadow='#0e111c', lw=7*s)
    T.shape(ell(m, 10, 32, 165, 48), '#ffffff', shadow='#dfe8f3', lw=5*s)
    T.shape(ell(m, 170, 28, 34, 22), '#ffd43b', lw=4*s)
    T.shape(ell(m, 210, -10, 72, 64), '#1d2233', shadow='#0e111c', lw=7*s)
    T.shape(poly(m, [(268, -18), (335, 0), (268, 12)]), '#ff9a2e', lw=5*s)
    T.shape(ell(m, 238, -28, 17, 17), '#ffffff', lw=4*s); T.dot(*m(244, -28), 8*s, INK)

def turtle(T, t, x, y, s=1.0, ang=0.0):
    m = mapper(x, y, ang, s); fl = math.sin(t*4)
    for sd in (-1, 1):
        T.shape(poly(m, [(110, 60*sd), (-40, (270 + 50*fl*sd)*sd), (10, (280 + 50*fl*sd)*sd), (150, 70*sd)]), '#3a404c', shadow='#262a33', lw=6*s)
        T.shape(poly(m, [(-170, 50*sd), (-260, 110*sd), (-210, 40*sd)]), '#3a404c', lw=5*s)
    T.shape(ell(m, 265, 0, 62, 52), '#3a404c', shadow='#262a33', lw=6*s)
    T.dot(*m(290, -20), 9*s, '#ffffff'); T.dot(*m(293, -20), 5*s, INK)
    T.shape(poly(m, [(220, 0), (150, -85), (-60, -95), (-230, -30), (-280, 0), (-230, 30), (-60, 95), (150, 85)]),
            '#2a2f3a', shadow='#171a22', lw=7*s)
    for ry in (-55, -27, 0, 27, 55):
        T.stroke(poly(m, [(190, ry*0.55), (40, ry), (-150, ry*0.8), (-250, ry*0.2)]), lw=5*s, col='#5a6274')
    for i in range(10):
        T.dot(*m(-180 + 37*i, (-40 if i % 2 else 40) + 10*math.sin(i)), 6*s, '#c9d2e0')

def seal(T, t, x, y, s=1.0, ang=0.0):
    m = mapper(x, y, ang, s); fl = math.sin(t*5)
    for sd in (-1, 1):
        T.shape(poly(m, [(-220, 10*sd), (-330, (60 + 25*fl*sd)*sd), (-300, 5*sd)]), '#6e5a4c', lw=6*s)
    T.shape(poly(m, [(60, 70), (0, 150), (-30, 80)]), '#6e5a4c', lw=6*s)
    T.shape(ell(m, -10, 0, 235, 92), '#8a7464', shadow='#6e5a4c', lw=7*s)
    T.shape(ell(m, 0, 30, 190, 45), '#a8927f', lw=0, line=False, alpha=0.6)
    T.shape(ell(m, 215, -6, 88, 72), '#8a7464', shadow='#6e5a4c', lw=7*s)
    T.shape(poly(m, [(270, -30), (325, -10), (330, 40), (300, 55), (280, 20)]), '#7a6556', lw=6*s)
    T.shape(ell(m, 235, -32, 20, 20), INK, lw=3*s); T.dot(*m(240, -38), 6*s, '#ffffff')

def whale(T, t, x, y, s=1.0, ang=0.0):
    m = mapper(x, y, ang, s); fl = math.sin(t*3.2)
    T.shape(poly(m, [(-330, 0), (-420, -95 + 25*fl), (-385, 0), (-420, 95 + 25*fl)]), '#6b5a4c', shadow='#4f4136', lw=7*s)
    T.shape(poly(m, [(320, 0), (280, -22), (210, -62), (80, -84), (-120, -72), (-270, -34), (-340, -8), (-340, 8),
                     (-270, 34), (-120, 72), (80, 84), (210, 58), (280, 24)]), '#7b6a5a', shadow='#5d4e42', lw=8*s)
    T.shape(ell(m, 225, 0, 95, 52), '#d9cdb8', lw=0, line=False, alpha=0.95)
    T.shape(poly(m, [(-140, -70), (-200, -128), (-225, -64)]), '#6b5a4c', lw=6*s)
    T.shape(poly(m, [(40, 70), (-30, 140), (-50, 76)]), '#6b5a4c', lw=6*s)
    for i in range(5):
        T.stroke(poly(m, [(-60 + 50*i, -40 + 12*i), (0 + 50*i, -20 + 12*i)]), lw=4*s, col='#e9e0d0', alpha=0.8)
    T.shape(ell(m, 195, -18, 13, 11), INK, lw=3*s)
    T.stroke(poly(m, [(320, 0), (255, 10)]), lw=5*s, col='#4f4136')

ANIMALS = [diver, penguin, turtle, seal, whale]
ICON_S = [0.2, 0.22, 0.2, 0.2, 0.18]

# ------------------------------------------------------------------ water world
def water(T, t, d, seed=1, rays=True):
    """full-frame water at depth d (m): colour, fading light rays, marine snow drifting UP (we are sinking)"""
    c = T.c
    top, bot = wcol(d - 150), wcol(d + 250)
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()
    lk = clamp(1 - d/700)
    if rays and lk > 0.02:
        for i in range(5):
            x0 = 120 + i*220 + 40*math.sin(t*0.7 + i)
            c.move_to(x0, -50); c.line_to(x0 + 120, -50); c.line_to(x0 + 320, 1950); c.line_to(x0 + 200, 1950); c.close_path()
            c.set_source_rgba(1, 1, 1, 0.07*lk); c.fill()
    for i in range(46):
        xx = (i*137.5 + seed*41) % 1080
        yy = (i*263.1 + seed*29 - t*160*(0.6 + (i % 3)*0.3)) % 2000 - 40
        T.dot(xx, yy, 3 + i % 3, '#ffffff' if d < 1500 else '#cfe8ff')
    if d > 900:   # glowing deep-sea specks
        gk = clamp((d - 900)/900)
        for i in range(12):
            xx = (i*211.7 + seed*13) % 1080; yy = (i*331.9 + seed*7) % 1700 + 100
            T.glow(xx, yy, 9, '#6ff7ff', rings=((2.0, 0.16*gk), (1.4, 0.3*gk)))

def ladder_bg(T, t):
    c = T.c
    g = cairo.LinearGradient(0, 560, 0, 1560)
    for k in range(6):
        g.add_color_stop_rgb(k/5, *hexc(wcol(MAXD*k/5))[:3])
    c.set_source(g); c.paint()
    for i in range(30):
        T.dot((i*137.5) % 1080, (i*263.1 - t*60) % 2000 - 40, 3, '#ffffff')

def gauge(T, t, d, k=1.0, x=995, y0=620, y1=1560, marks=True):
    """side depth gauge: 0 m at top, 3,000 m at bottom, arrow at depth d"""
    T.shape(rect(x - 16, y0, 32, y1 - y0), '#0b1530', lw=6)
    yd = y0 + (y1 - y0)*clamp(d/MAXD)
    T.shape(rect(x - 16, y0, 32, yd - y0), '#4fd8ff', lw=0, line=False, alpha=0.8)
    if marks:
        for km in range(4):
            yy = y0 + (y1 - y0)*km/3
            T.stroke([(x - 30, yy), (x + 30, yy)], lw=6, col='#ffffff')
    T.shape([(x - 34, yd), (x - 80, yd - 28), (x - 80, yd + 28)], GOLD, lw=6)

# ------------------------------------------------------------------ the ladder
def rung_fill(i, t):
    r = REVEAL[i]
    if r is None or t < r: return 0.0
    return ease((t - r)/0.9)

def ladder(T, t, focus=None, show_title=True):
    c = T.c
    T.stroke([(225, 600), (225, 1500)], lw=10, col='#ffffff', alpha=0.35)
    for i, (name, dm, ft, col) in enumerate(RUNGS):
        y = ROW_Y[i]
        f = rung_fill(i, t)
        hl = focus == i
        T.shape(rect(BX0, y - 64, BX1 - BX0, 128), '#0b1530' if not hl else '#1a2a5a', lw=8)
        if f > 0.01:
            w = max((BX1 - BX0)*dm/MAXD*f, 18)
            T.shape(rect(BX0, y - 64, w, 128), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=7)
        X, Y = T.xf((BX0 + 360, y + 34))
        if f <= 0.0:
            label(c, '? M', X, Y, 62*T.z, GOLD, 0.0, 1.0, FONT, 9*T.z)
        else:
            v = dm*f
            txt = '{:,} M'.format(dm if f >= 0.999 else int(round(v)))
            label(c, txt, X, Y, 62*T.z, '#ffffff', -0.02, 1.0, FONT, 9*T.z)
        nX, nY = T.xf((BX0 + 360, y - 26))
        label(c, name, nX, nY, max(50*T.z, 48), GOLD if hl else '#ffffff', 0, 1.0, FONT, 8*T.z)
        ANIMALS[i](T, t, 125, y, ICON_S[i]*(1.15 if hl else 1.0), 0.0)
    if show_title:
        label(c, 'THE DEEP DIVE LADDER', 540, 330, 96, '#ffffff', -0.03, 1.0)
        label(c, 'WHO GOES DEEPEST?', 540, 470, 70, GOLD, 0.02, 1.0, FONT, 9)

# ------------------------------------------------------------------ shots
def punch_hero(T, t, x, y, k):
    """frame-0 hero: a whale plunging head-down into black water, depth gauge pinned near the bottom"""
    for i in range(10):
        T.glow((i*211.7) % 1000 + 40, 900 + (i*137.1) % 700, 9, '#6ff7ff', rings=((2.0, 0.14), (1.4, 0.28)))
    whale(T, t, 400, 1060, 0.95*k, 1.25)
    gauge(T, t, 2992, x=1010, y0=640, y1=1560)

PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.6, -0.2))

def sh_wide(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    ladder(T, t)

def make_dive(i):
    """the animal plunges head-down; the water around it darkens to its record depth while the gauge drops"""
    def fn(K, T, t, u):
        name, dm, ft, col = RUNGS[i]
        prev = RUNGS[i - 1][1] if i else 0
        r = REVEAL[i] if REVEAL[i] is not None else t + 1
        t0 = t - u
        dk = ease((t - t0)/max(0.3, (r + 0.4) - t0))
        d = prev + (dm - prev)*dk
        water(T, t, d, 3 + i)
        T.cx, T.cy, T.z = 540, 960, 1.0
        s = [1.0, 1.05, 1.0, 1.0, 1.05][i]
        bob = 18*math.sin(t*2.2)
        ANIMALS[i](T, t, 500 + bob, 1080 + 30*u, s, 1.3)
        if i == 0:
            for j in range(6):   # bubbles from the diver
                ph = (t*0.9 + j*0.17) % 1.0
                T.shape(ellipse_pts(640 + 25*math.sin(j + t*3), 880 - 500*ph, 12 + 3*j % 9, 12 + 3*j % 9), '#e8fbff', lw=4, alpha=1 - ph)
        gauge(T, t, d)
        if t >= r:
            kk = back((t - r)/0.3, 1.7)
            label(T.c, '{:,} M'.format(dm), 540, 330, 150, col, -0.04, kk)
            label(T.c, '({})'.format(ft), 540, 455, 64, '#ffffff', 0.02, back((t - r - 0.25)/0.3, 1.6), FONT, 9)
        else:
            label(T.c, '? M', 540, 330, 150, GOLD, -0.04, 1.0)
        label(T.c, name, 540, 580, 70, '#ffffff', 0.02, 1.0, FONT, 9)
    return fn

def sh_kiko(K, T, t, u):
    """Kiko smug, pointing down at the elephant seal sinking below"""
    water(T, t, 2388, 9, rays=False)
    T.cx, T.cy, T.z = 540, 980, 1.0
    seal(T, t, 300, 1000 + 40*u, 0.55, 1.35)
    gauge(T, t, 2388)
    K.kiko(T, t, **pose('smug', 'point', x=700, y=1700, s=0.95, look=(-0.6, 0.4)))
    label(T.c, 'NOTHING DEEPER?', 540, 330, 104, GOLD, -0.04, back((u - 0.05)/0.3, 1.6))

def sh_whale(K, T, t, u):
    make_dive(4)(K, T, t, u)
    r = REVEAL[4]
    if r is not None and t > r + 0.8:
        label(T.c, 'NEARLY 2 MILES!', 540, 700, 84, GOLD, 0.03, back((t - r - 0.8)/0.3, 1.6))

def sh_full(K, T, t, u):
    """the whole descent ladder, whale rung full and glowing"""
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ladder(T, t, focus=4, show_title=False)
    label(T.c, 'DEEPEST DIVER!', 540, 330, 120, GOLD, -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, '75X DEEPER THAN YOU!', 540, 470, 66, '#ffffff', 0.02, back((u - 0.35)/0.3, 1.6), FONT, 9)

def clock(T, x, y, r, mins):
    T.shape(ellipse_pts(x, y, r, r), '#fff6dc', lw=9)
    for i in range(12):
        a = i*math.pi/6
        T.stroke([(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a)), (x + r*0.92*math.cos(a), y + r*0.92*math.sin(a))], lw=6, col=INK)
    am = -math.pi/2 + 2*math.pi*(mins % 60)/60.0
    T.shape(ellipse_pts(x, y, r*0.85, r*0.85, 40, -math.pi/2, am) + [(x, y)], '#4fd8ff', lw=0, line=False, alpha=0.6)
    T.stroke([(x, y), (x + r*0.75*math.cos(am), y + r*0.75*math.sin(am))], lw=10, col='#e0303a')
    ah = -math.pi/2 + 2*math.pi*(mins/60.0)/12.0
    T.stroke([(x, y), (x + r*0.5*math.cos(ah), y + r*0.5*math.sin(ah))], lw=14, col=INK)
    T.dot(x, y, 12, INK)

def sh_breath(K, T, t, u):
    """a breath clock spins while the whale hunts in the black: 0 -> 3 h 42 min"""
    water(T, t, 2900, 17, rays=False)
    T.cx, T.cy, T.z = 540, 960, 1.0
    whale(T, t, 540 + 120*math.cos(u*0.8), 1360 + 40*math.sin(u*1.3), 0.6, math.pi*0.0 + 0.15*math.sin(u))
    dur = max(0.5, (K.E(7) + 0.1) - (t - u))
    mins = 222*ease(u/dur*1.05)
    clock(T, 540, 860, 230, mins)
    h, mm = int(mins)//60, int(mins) % 60
    label(T.c, '{} H {:02d} MIN'.format(h, mm), 540, 330, 130, GOLD, -0.03, 1.0)
    label(T.c, 'ON ONE BREATH!', 540, 470, 76, '#ffffff', 0.02, back((u - 0.2)/0.3, 1.6), FONT, 9)

def sh_choice(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    penguin(T, t, 280, 820, 0.62, -0.15 + 0.1*math.sin(t*2))
    whale(T, t, 790, 860, 0.55, 0.12*math.sin(t*1.6) + math.pi)
    label(T.c, 'PENGUIN', 280, 600, 70, '#7fd0ff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OR', 540, 700, 70, '#ffffff', 0, back((u - 0.25)/0.3, 1.6))
    label(T.c, 'WHALE?', 800, 600, 70, '#ffb13b', 0.04, back((u - 0.45)/0.3, 1.6))
    K.kiko(T, t, **pose('excited', 'shrug', x=540, y=1720, s=0.85, look=(0, -0.3)))

def shots(K):
    REVEAL[0] = K.at(1, 0.66); REVEAL[1] = K.at(2, 0.55); REVEAL[2] = K.at(3, 0.58); REVEAL[3] = K.at(4, 0.55)
    REVEAL[4] = K.at(6, 0.38)
    K.punch(0.0, '2,992 M DOWN!', sub='ON ONE BREATH?!', hero=punch_hero, bg=('#1f6fb8', BOT), kiko_pose=PUNCH_KIKO)
    K.custom(1.2, sh_wide, sfx='swoop')
    K.custom(K.at(1, 0.3), make_dive(0), sfx='whistle_down')
    for i in range(1, 4):
        K.custom(K.L(i + 1), make_dive(i), sfx='whistle_down')
    K.custom(K.L(5), sh_kiko, sfx='boing')
    K.custom(K.L(6), sh_whale, sfx='whistle_down')
    K.custom(K.at(6, 0.86), sh_full, sfx='swoop')
    K.custom(K.L(7), sh_breath, sfx='bubble')
    K.custom(K.L(8), sh_choice, sfx='swoop')
    for r in REVEAL:
        K.sfx += [(r, 'pop2', 0.24), (r + 0.85, 'chime', 0.16)]
    K.sfx += [(K.L(7) + 0.6, 'tick', 0.15), (K.L(7) + 1.2, 'tick', 0.15), (K.L(7) + 1.8, 'tick', 0.15)]
    # LOOP ending: rebuild the punch frame; it runs back to its exact frame-0 state at the end; poll chips bottom-left
    t_end = K.at(8, 0.6)
    K.punch(t_end, '2,992 M DOWN!', sub='ON ONE BREATH?!', hero=punch_hero, bg=('#1f6fb8', BOT), kiko_pose=PUNCH_KIKO)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 260, 1500, 'PENGUIN!', '#3a8fd8', k1)
        poll_chip(T.c, 260, 1640, 'WHALE!', '#ff8a1f', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'DEEPEST DIVER?' + '2,992 M!' + the whale plunging into black water (as in the video) + shocked Kiko + '3 HOURS!' sticker"""
    burst(c, W, H, 540, 1150, '#1f6fb8', BOT, spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    for i in range(10):
        T.glow((i*211.7) % 1000 + 40, 900 + (i*137.1) % 700, 9, '#6ff7ff', rings=((2.0, 0.14), (1.4, 0.28)))
    whale(T, 0.3, 380, 1120, 1.05, 1.25)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1930, s=1.0, face=-1))
    big_text(c, 'DEEPEST DIVER?', 540, 240, 130, max_w=1010)
    big_text(c, '2,992 M DOWN!', 540, 420, 160, hl=0, hl_col='#4fd8ff', max_w=1010)
    emoji_burst(c, 800, 720, 140, '3 HOURS!', '#ff5a1f', 0.12)
