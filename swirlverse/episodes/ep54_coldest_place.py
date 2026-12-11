# SPINE: Kiko rides a cold ladder down a sinking thermometer (freezer -> Antarctica -> Moon crater -> empty space -> a
# nebula) and freezes harder at every rung, until the coldest spot turns out to be a lab back on Earth, so humans beat space.
"""EP54 - Where Is the COLDEST Place in the Universe? (Short, FORMATS.md §4d LADDER, temperature / cold physics family)
Format: §4d LADDER (6 hidden rungs at 0 s, coldest last) with a plot-twist last rung back on Earth. Mandatory K.punch frame 0
('-273°C?!' / 'COLDER THAN SPACE!' + a frozen thermometer in front of the bow-tie nebula + shocked Kiko, all visible at
0.0 s) and a seamless loop (loop=True, the last frame rebuilds frame 0 with SPACE! / LAB! poll chips).
Topic family: temperature / cold physics (winter, December). Yesterday's last Short was sky / calendar astronomy
(later sunsets), so this is a different family.
Experiment (one variable): ZOOM GAUGE. The last three rungs are only 3 degrees apart (-270, -272, -273.15), which is
invisible on a normal thermometer (lesson from ep53). A magnifier on the thermometer bulb zooms the bottom 5 degrees so
the viewer SEES the nebula and the lab squeeze past space. Compare % viewed (last 40%) and likes/views with the other
ladders (Sleep, Shooting star, Deepest divers). First rung (FREEZER -18) revealed at ~3 s.
Gate score: curiosity 5 ('coldest place in the universe' + a twist answer), relatable 3 (freezer, Antarctica),
visual 5 (one thermometer sinking, Kiko freezing), fact certainty 5 (WMO, Guinness, NASA x2, ESA, Live Science,
phys.org), freshness 3 (coldest-place lists exist; our ladder with the lab twist and the zoom gauge) = 21/25.
Facts (checked, 2+ sources each):
- Home freezer -18°C (0°F): US FDA / USDA food-safety standard ('0 °F (-18 °C)').
- Lowest air temperature measured on Earth -89.2°C (-128.6°F), Vostok station, Antarctica, 21 July 1983: WMO archive
  (Temp_020), Guinness World Records.
- Permanently shadowed Moon craters 'as low as -414 °F' (about -248°C): NASA SVS 'Staring Into Darkness' (LRO);
  Space.com 2009 (LRO Diviner, David Paige: below -397 °F, 'coldest place in the solar system' at the time).
- Background glow of space (cosmic microwave background) -270°C (2.7 K, about -455°F): ESA 'Coldest place in the
  Universe'; NASA JPL Boomerang article (the nebula absorbs that background).
- Boomerang Nebula about 1 K = -272°C (-458°F), 5,000 light-years away, colder than the background glow because its gas
  expands very fast: NASA JPL (1997), ESA (2003), EarthSky / NRAO ALMA 2013.
- Lab record 38 picokelvin = 38 trillionths of a degree above absolute zero (-273.15°C), rubidium atoms dropped in the
  Bremen drop tower, Germany, 2021, held about 2 s: Live Science, Space.com, phys.org (Oct 2021).
Sources: WMO, Guinness World Records, NASA (SVS, JPL), ESA, Space.com, Live Science, phys.org, FDA/USDA.
No real people, no brands. Generic original drawings (freezer, ice plateau + hut, crater, nebula, drop tower)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Where is the coldest place in the universe?", cap="Where is the COLDEST place in the universe?", gap=0.06),
    dict(who=N, text="Your freezer? Minus eighteen.", cap="Your FREEZER? -18°C (0°F).", gap=0.08),
    dict(who=N, text="Antarctica? Minus eighty-nine!", cap="ANTARCTICA? -89°C (-128°F)!", gap=0.08),
    dict(who=N, text="A dark crater on the Moon? Minus two forty-eight!", cap="A dark MOON CRATER? -248°C (-414°F)!", gap=0.08),
    dict(who=N, text="Empty space? Minus two seventy.", cap="EMPTY SPACE? -270°C (-455°F).", gap=0.08),
    dict(who=N, text="The Boomerang Nebula? Minus two seventy-two!", cap="The BOOMERANG NEBULA? -272°C (-458°F)!", gap=0.08),
    dict(who=K_, text="So space wins!", cap="So SPACE wins!", gap=0.08),
    dict(who=N, text="Nope! A lab on Earth. Just thirty-eight trillionths of a degree above absolute zero!",
         cap="NOPE! A LAB on EARTH: 38 TRILLIONTHS of a degree above ABSOLUTE ZERO!", gap=0.1),
    dict(who=K_, text="Space or lab, which is cooler? Comment below!",
         cap="SPACE or LAB: which is COOLER? Comment below!", gap=1.3),
]
META = dict(
    id='ep54_coldest_place', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Where Is the COLDEST Place in the Universe? \U0001F300 #Swirlverse",
    description=("Where is the coldest place in the universe? Let's go down the cold ladder! \U0001F976\n"
                 "• Your freezer: -18°C (0°F)\n"
                 "• Antarctica: -89.2°C (-128.6°F), the coldest air ever measured on Earth (Vostok, 1983)\n"
                 "• Dark craters on the Moon: as low as about -248°C (-414°F)\n"
                 "• Empty space (the Big Bang's leftover glow): about -270°C (-455°F)\n"
                 "• The Boomerang Nebula: about -272°C (-458°F), colder than space itself, 5,000 light-years away\n"
                 "• The winner is back on Earth: in 2021 scientists in Germany cooled atoms to 38 trillionths of a degree "
                 "above absolute zero (-273.15°C) by dropping them down a tall tower.\n"
                 "Space or lab, which is cooler? Comment below \U0001F447\n\n"
                 "Sources: WMO, Guinness World Records, NASA, ESA, Live Science, Space.com, phys.org, FDA.\n\n"
                 "#shorts #science #space #coldest #sciencefacts #swirlverse"),
    tags=['coldest place in the universe', 'coldest place', 'absolute zero', 'boomerang nebula', 'coldest temperature',
          'antarctica', 'coldest place on earth', 'space facts', 'temperature comparison', 'science shorts',
          'science facts', 'winter science', 'swirlverse', 'animation', 'what if'],
    topic="where is the coldest place in the universe / cold ladder (freezer -18 C / 0 F - FDA; Vostok Antarctica -89.2 C / -128.6 F 1983 - WMO, Guinness; permanently shadowed Moon craters ~-248 C / -414 F - NASA SVS, LRO Diviner via Space.com; cosmic background -270 C / 2.7 K - ESA; Boomerang Nebula ~1 K / -272 C / -458 F, 5,000 ly - NASA JPL, ESA; lab record 38 picokelvin above absolute zero -273.15 C, Bremen drop tower 2021 - Live Science, phys.org)",
    category='temperature / cold physics',
    hook="K.punch '-273°C?!' / 'COLDER THAN SPACE!' + frozen thermometer in front of the bow-tie nebula + shocked Kiko at frame 0 -> COLD LADDER wide with 6 hidden rungs -> one scene per rung, the thermometer sinks and Kiko's ice block grows: freezer -18, Antarctica -89, Moon crater -248, space -270 (zoom gauge opens), Boomerang nebula -272 -> Kiko 'space wins!' -> NOPE: drop-tower lab -273.15, 38 trillionths above absolute zero -> full ladder 'LAB WINS!' -> Kiko: space or lab? -> punch frame rebuilt with SPACE! / LAB! chips (loop=True)",
)
DROPS = []

INK = '#1d1420'
GOLD = '#ffd43b'
ICE = '#bfefff'
RUNGS = [  # name, °C value, label, °F label, bar colour
    ('YOUR FREEZER', -18.0, '-18°C', '0°F', '#9fe6ff'),
    ('ANTARCTICA', -89.2, '-89°C', '-128°F', '#7fd0ff'),
    ('MOON CRATER', -248.0, '-248°C', '-414°F', '#a9b4c8'),
    ('EMPTY SPACE', -270.45, '-270°C', '-455°F', '#8f7bff'),
    ('BOOMERANG NEBULA', -272.15, '-272°C', '-458°F', '#c58cff'),
    ('LAB ON EARTH', -273.15, '-273.15°C', 'JUST ABOVE ABSOLUTE ZERO!', '#4fffc8'),
]
NR = len(RUNGS)
ROW_Y = [650, 815, 980, 1145, 1310, 1475]
BX0, BX1 = 290, 1010
REVEAL = [None]*NR
AZ = -273.15

def bgcol(i):
    return [('#3a8fd8', '#0d2a52'), ('#cfe9ff', '#5b8fc4'), ('#2b2f3a', '#07080d'), ('#0a0b1e', '#000003'),
            ('#1b0f3a', '#02010a'), ('#0e3b4a', '#03121a')][i]

# ------------------------------------------------------------------ helpers
def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()

def stars(T, t, n=60, seed=1, a=1.0):
    for i in range(n):
        x = (i*137.5 + seed*41) % 1080; y = (i*263.1 + seed*29) % 1920
        tw = 0.6 + 0.4*math.sin(t*3 + i)
        T.dot(x, y, 2 + (i % 3), mixc('#000000', '#ffffff', a*tw))

def snow(T, t, n=40, seed=2, speed=120, wind=60):
    for i in range(n):
        x = (i*137.5 + seed*41 + t*wind) % 1120 - 20
        y = (i*263.1 + seed*29 + t*speed*(0.6 + (i % 3)*0.3)) % 1960 - 20
        T.dot(x, y, 4 + i % 4, '#ffffff')

def ice_crystal(T, x, y, r, col='#ffffff', lw=6, rot=0.0):
    for k in range(3):
        a = rot + k*math.pi/3
        T.stroke([(x - r*math.cos(a), y - r*math.sin(a)), (x + r*math.cos(a), y + r*math.sin(a))], lw=lw, col=col)
        for sd in (-1, 1):
            bx, by = x + sd*0.55*r*math.cos(a), y + sd*0.55*r*math.sin(a)
            for e in (-1, 1):
                T.stroke([(bx, by), (bx + sd*0.25*r*math.cos(a + e*0.8), by + sd*0.25*r*math.sin(a + e*0.8))], lw=lw*0.7, col=col)

# ------------------------------------------------------------------ the 6 places (original generic drawings)
def freezer(T, t, x, y, s=1.0):
    T.shape(rect(x - 230*s, y - 300*s, 460*s, 600*s), '#f4f8fb', shadow='#cfd8e2', lw=8*s)
    T.shape(rect(x - 195*s, y - 265*s, 390*s, 530*s), '#9fe0ff', shadow='#5fb6e8', lw=6*s)
    for j in range(3):   # shelves of ice cubes
        yy = y - 170*s + j*170*s
        T.stroke([(x - 190*s, yy + 60*s), (x + 190*s, yy + 60*s)], lw=7*s, col='#ffffff')
        for q in range(3):
            T.shape(rect(x - 150*s + q*110*s, yy - 10*s, 70*s, 66*s), '#e8fbff', shadow='#a9dcf2', lw=5*s)
    T.shape([(x + 230*s, y - 300*s), (x + 390*s, y - 250*s), (x + 390*s, y + 250*s), (x + 230*s, y + 300*s)],
            '#e6edf3', shadow='#c0ccd8', lw=8*s)   # open door
    for k in range(4):
        ice_crystal(T, x - 120*s + k*80*s, y - 285*s, 22*s, '#ffffff', 4*s, t*0.3 + k)

def antarctica(T, t, x, y, s=1.0):
    T.shape([(x - 700, y + 40*s), (x - 200, y - 60*s), (x + 300, y - 30*s), (x + 700, y + 30*s), (x + 700, y + 900),
             (x - 700, y + 900)], '#f2f8ff', shadow='#c7dbf0', shade_dir=(0, 1), lw=8)
    hx, hy = x + 160*s, y - 50*s   # small generic research hut on legs
    for lx in (-110, 110):
        T.stroke([(hx + lx*s, hy), (hx + lx*s, hy + 70*s)], lw=14*s, col='#5a6274')
    T.shape(rect(hx - 150*s, hy - 150*s, 300*s, 150*s), '#ff6a3d', shadow='#d24a22', lw=7*s)
    T.shape(rect(hx - 40*s, hy - 120*s, 80*s, 70*s), '#9fe0ff', lw=5*s)
    T.stroke([(hx + 120*s, hy - 150*s), (hx + 120*s, hy - 300*s)], lw=8*s, col='#5a6274')
    T.shape(rect(hx + 120*s, hy - 300*s, 90*s, 55*s), '#4fd8ff', lw=5*s)
    for i in range(14):   # blowing wind streaks
        yy = y - 520 + (i*97) % 700; xx = (i*211 + t*900) % 1500 - 300
        T.stroke([(xx, yy), (xx + 160, yy + 10)], lw=6, col='#ffffff', alpha=0.7)

def crater(T, t, x, y, s=1.0):
    T.shape([(x - 700, y - 40*s), (x + 700, y - 40*s), (x + 700, y + 900), (x - 700, y + 900)], '#8e939e', shadow='#6b707b',
            shade_dir=(0, 1), lw=8)
    T.shape(ellipse_pts(x, y + 20*s, 430*s, 150*s), '#b9bec8', shadow='#7d828c', lw=8*s)   # rim
    T.shape(ellipse_pts(x, y + 40*s, 360*s, 115*s), '#05060a', lw=6*s)                     # forever shadow
    T.shape(ellipse_pts(x + 40*s, y + 5*s, 330*s, 70*s, 40, math.pi, 2*math.pi), '#d8dce4', lw=0, line=False, alpha=0.9)
    for (cx, cy, r) in ((-520, 220, 50), (480, 300, 70), (-260, 420, 40), (300, 520, 30)):
        T.shape(ellipse_pts(x + cx, y + cy, r*1.6, r*0.6), '#7b808b', lw=5)
    for k in range(5):
        ice_crystal(T, x - 200*s + k*100*s, y + 45*s + 30*math.sin(k)*s, 18*s, ICE, 4*s, k)

def space(T, t, x, y, s=1.0):
    for i in range(26):   # faint leftover glow of the Big Bang, scattered
        xx = (math.sin(i*12.9898)*43758.5453 % 1)*1080; yy = (math.sin(i*78.233)*12345.678 % 1)*1920
        T.glow(xx, yy, 40, '#6a3f9a', rings=((2.0, 0.06), (1.4, 0.08)))
    stars(T, t, 80, 5)

def nebula(T, t, x, y, s=1.0, k=1.0):
    for sd in (-1, 1):   # two lobes of a bow-tie / hourglass cloud
        for j in range(5):
            rr = (300 - j*45)*s
            T.shape(ellipse_pts(x + sd*(260 - j*30)*s, y + sd*0.18*(260 - j*30)*s, rr, rr*0.55, 40),
                    mixc('#3d2a8f', '#bfe6ff', j/4.0), lw=0, line=False, alpha=0.35*k)
    T.glow(x, y, 26*s, '#ffffff', rings=((3.0, 0.25), (2.0, 0.45), (1.4, 0.8)))
    T.dot(x, y, 18*s, '#ffffff')

def lab(T, t, x, y, s=1.0, drop=0.5):
    """a tall generic drop tower; a capsule falls inside with a tiny glowing atom cloud"""
    T.shape(rect(x - 110*s, y - 620*s, 220*s, 1100*s), '#dfe6ee', shadow='#b3bfcc', lw=8*s)
    T.shape([(x - 140*s, y - 620*s), (x, y - 720*s), (x + 140*s, y - 620*s)], '#ff5a3d', lw=7*s)
    T.shape(rect(x - 60*s, y - 560*s, 120*s, 980*s), '#0b1530', lw=6*s)
    cy = y - 500*s + 860*s*drop
    T.shape(rect(x - 48*s, cy - 70*s, 96*s, 140*s), '#c9d2e0', shadow='#98a4b6', lw=5*s)
    T.glow(x, cy, 16*s, '#4fffc8', rings=((3.0, 0.3), (2.0, 0.5), (1.4, 0.9)))
    for i in range(7):
        a = i*0.9 + t*2
        T.dot(x + 14*s*math.cos(a), cy + 10*s*math.sin(a*1.3), 4*s, '#eafff8')
    T.shape(rect(x - 260*s, y + 480*s, 520*s, 60*s), '#8a96a8', lw=6*s)

def ground_bg(T, t, i):
    c = T.c
    top, bot = bgcol(i)
    grad(c, top, bot)
    if i == 0:
        for k in range(8):
            ice_crystal(T, 80 + k*140, 1820 - 40*(k % 2), 26, '#ffffff', 4, k + t*0.2)
    if i == 1: snow(T, t, 50, 3, 90, 260)
    if i in (2, 3, 4): stars(T, t, 70, 3 + i)

PLACES = [freezer, antarctica, crater, space, nebula, lab]

def icon(T, t, i, x, y, s):
    """tiny row icons for the ladder"""
    if i == 0:
        T.shape(rect(x - 40*s*5, y - 55*s*5, 80*s*5, 110*s*5), '#f4f8fb', lw=5); T.shape(rect(x - 30*s*5, y - 45*s*5, 60*s*5, 90*s*5), '#9fe0ff', lw=4)
    elif i == 1:
        T.shape([(x - 60, y + 40), (x - 10, y - 45), (x + 20, y - 10), (x + 35, y - 30), (x + 65, y + 40)], '#f2f8ff', shadow='#c7dbf0', lw=5)
    elif i == 2:
        T.shape(ellipse_pts(x, y, 62, 62), '#b9bec8', lw=5); T.shape(ellipse_pts(x - 10, y + 5, 30, 18), '#05060a', lw=4)
    elif i == 3:
        T.shape(ellipse_pts(x, y, 62, 62), '#0a0b1e', lw=5)
        for k in range(6): T.dot(x - 35 + (k*29) % 70, y - 35 + (k*41) % 70, 4, '#ffffff')
    elif i == 4:
        for sd in (-1, 1): T.shape(ellipse_pts(x + sd*30, y + sd*6, 34, 20), '#9fb6ff', lw=4, alpha=0.9)
        T.dot(x, y, 9, '#ffffff')
    else:
        T.shape(rect(x - 18, y - 60, 36, 120), '#dfe6ee', lw=5); T.glow(x, y + 10, 8, '#4fffc8', rings=((2.0, 0.4), (1.4, 0.8)))

# ------------------------------------------------------------------ thermometer + zoom gauge
TX, TY0, TY1 = 985, 620, 1520
def ty(v):
    return TY0 + (TY1 - TY0)*clamp(v/AZ)

def thermo(T, t, v, zoom=0.0):
    """tall thermometer: 0°C at the top, absolute zero at the bulb. zoom>0 opens a magnifier on the last 5 degrees."""
    T.shape(rect(TX - 34, TY0 - 40, 68, TY1 - TY0 + 60), '#f4f8fb', lw=7)
    yv = ty(v)
    T.shape(rect(TX - 16, yv, 32, TY1 - yv + 10), '#4fd8ff', lw=0, line=False)
    T.shape(ellipse_pts(TX, TY1 + 60, 62, 62), '#4fd8ff', shadow='#2a9fd0', lw=7)
    for dv in (0, -100, -200):
        yy = ty(dv); T.stroke([(TX - 34, yy), (TX - 62, yy)], lw=6, col='#ffffff')
    yz = ty(AZ); T.stroke([(TX - 34, yz), (TX - 70, yz)], lw=8, col='#ff4f6a')
    T.shape([(TX - 70, yv), (TX - 115, yv - 28), (TX - 115, yv + 28)], GOLD, lw=6)
    if zoom > 0.01:
        mx, my, R = 680, 1470, 180*ease(zoom)
        T.shape(ellipse_pts(mx, my, R + 14, R + 14), '#ffffff', lw=8)
        T.shape(ellipse_pts(mx, my, R, R), '#0b1530', lw=4)
        T.stroke([(mx + (R + 14)*0.7, my - (R + 14)*0.7), (TX - 40, TY1 - 30)], lw=6, col='#ffffff', alpha=0.8*zoom)
        if zoom > 0.6:
            a = clamp((zoom - 0.6)/0.4)
            # zoomed scale: -268 (top) to -273.15 (bottom)
            def zy(val): return my - R*0.8 + 1.6*R*clamp((val + 269.5)/(AZ + 269.5))
            bx = mx - 70
            T.shape(rect(bx - 26, my - R*0.85, 52, 1.7*R), '#f4f8fb', lw=5, alpha=a)
            zv = max(v, AZ)
            T.shape(rect(bx - 15, zy(zv), 30, my + R*0.85 - zy(zv)), '#1fb8ff', lw=0, line=False, alpha=a)
            for val, lab_, col in ((-270.45, 'SPACE', '#b9a8ff'), (-272.15, 'NEBULA', '#e0b8ff'), (AZ, 'ZERO', '#ff6f86')):
                yy = zy(val)
                T.stroke([(bx - 28, yy), (bx + 34, yy)], lw=6, col=col, alpha=a)
                X, Y = T.xf((mx + 50, yy + 18))
                label(T.c, lab_, X, Y, 48*T.z, col, 0, a, FONT, 7*T.z)

# ------------------------------------------------------------------ Kiko frozen in a growing ice block
def iced_kiko(K, T, t, lvl, x=250, y=1760, s=0.62, emo='shock', gest='hands_head'):
    sh = (6 + 10*lvl)*math.sin(t*38)
    K.kiko(T, t, **pose(emo, gest, x=x + sh, y=y, s=s, look=(0.5, -0.3)))
    if lvl > 0.05:
        w, h = 300*s/0.62, 520*s/0.62
        T.shape(rect(x - w/2, y - h, w, h), ICE, lw=7, alpha=0.18 + 0.4*lvl)
        for k in range(int(2 + 6*lvl)):
            ice_crystal(T, x - w/2 + 30 + (k*71) % (w - 60), y - h + 40 + (k*131) % (h - 80), 18, '#ffffff', 4, k)
        for k in range(5):   # icicles on the top edge
            ix = x - w/2 + 25 + k*(w - 50)/4
            T.shape([(ix - 14, y - h), (ix + 14, y - h), (ix, y - h + 40 + 50*lvl)], '#e8fbff', lw=4)

# ------------------------------------------------------------------ the ladder
def rung_fill(i, t):
    r = REVEAL[i]
    if r is None or t < r: return 0.0
    return ease((t - r)/0.9)

def ladder(T, t, focus=None, show_title=True):
    c = T.c
    for i, (name, v, lab_, fl, col) in enumerate(RUNGS):
        y = ROW_Y[i]
        f = rung_fill(i, t)
        hl = focus == i
        T.shape(rect(BX0, y - 62, BX1 - BX0, 124), '#0b1530' if not hl else '#1a3a5a', lw=8)
        if f > 0.01:
            w = max((BX1 - BX0)*(v/AZ)*f, 18)
            T.shape(rect(BX0, y - 62, w, 124), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=7)
        X, Y = T.xf((BX0 + 360, y + 36))
        txt = lab_ if f > 0 else '?°C'
        label(c, txt, X, Y, 60*T.z, '#ffffff' if f > 0 else GOLD, -0.02, 1.0, FONT, 9*T.z)
        nX, nY = T.xf((BX0 + 360, y - 22))
        label(c, name, nX, nY, max(48*T.z, 48), GOLD if hl else '#ffffff', 0, 1.0, FONT, 8*T.z)
        icon(T, t, i, 150, y, 0.2)
    if show_title:
        label(c, 'THE COLD LADDER', 540, 300, 104, '#ffffff', -0.03, 1.0)
        label(c, 'WHERE IS IT COLDEST?', 540, 440, 70, GOLD, 0.02, 1.0, FONT, 9)

def ladder_bg(T, t):
    grad(T.c, '#1f4f8f', '#03061a')
    stars(T, t, 40, 9, 0.6)

# ------------------------------------------------------------------ shots
def punch_hero(T, t, x, y, k):
    """frame-0 hero: the bow-tie nebula behind a giant thermometer frozen at the bottom, frost all round"""
    nebula(T, t, 600, 900, 1.05*k)
    T.shape(rect(130, 600, 110, 900), '#f4f8fb', lw=9)
    T.shape(rect(160, 1430, 50, 70), '#4fd8ff', lw=0, line=False)
    T.shape(ellipse_pts(185, 1540, 95, 95), '#4fd8ff', shadow='#2a9fd0', lw=9)
    T.stroke([(100, 1425), (60, 1425)], lw=9, col='#ff4f6a')
    for kk in range(6):
        ice_crystal(T, 100 + (kk % 2)*170, 660 + kk*140, 30, '#ffffff', 6, kk + t*0.3)

PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.6, -0.2))

def sh_wide(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    ladder(T, t)

def make_rung(i):
    """the place itself, the thermometer sinking to its temperature and Kiko's ice block growing"""
    def fn(K, T, t, u):
        name, v, lab_, fl, col = RUNGS[i]
        prev = RUNGS[i - 1][1] if i else 0.0
        r = REVEAL[i] if REVEAL[i] is not None else t + 1
        t0 = t - u
        dk = ease((t - t0)/max(0.3, (r + 0.3) - t0))
        val = prev + (v - prev)*dk
        ground_bg(T, t, i)
        T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
        if i == 0: freezer(T, t, 470, 1060, 1.0)
        elif i == 1: antarctica(T, t, 470, 1150, 1.1)
        elif i == 2: crater(T, t, 470, 1150, 1.0)
        elif i == 3: space(T, t, 540, 960)
        elif i == 4: nebula(T, t, 470, 1020, 1.0)
        else: lab(T, t, 470, 1240, 0.75, drop=clamp(u/2.6))
        T.cx, T.cy, T.z = 540, 960, 1.0
        lvl = [0.15, 0.35, 0.6, 0.75, 0.9, 1.0][i]
        iced_kiko(K, T, t, lvl*(0.6 + 0.4*dk), x=230, y=1820, s=0.5)
        zoom = 0.0
        if i >= 3:
            zoom = 1.0 if i > 3 else clamp((t - r + 0.2)/0.6)
        thermo(T, t, val, zoom)
        if t >= r:
            kk = back((t - r)/0.3, 1.7)
            label(T.c, lab_, 540, 300, 150 if len(lab_) < 8 else 120, col, -0.04, kk)
            label(T.c, '(' + fl + ')', 540, 425, 64 if len(fl) < 10 else 54, '#ffffff', 0.02, back((t - r - 0.25)/0.3, 1.6), FONT, 9)
        else:
            label(T.c, '?°C', 540, 300, 150, GOLD, -0.04, 1.0)
        label(T.c, name, 540, 550, 72, '#ffffff', 0.02, 1.0, FONT, 9)
    return fn

def sh_kiko(K, T, t, u):
    """Kiko, frozen nearly solid, smug: space wins"""
    ground_bg(T, t, 4)
    T.cx, T.cy, T.z = 540, 960, 1.0
    nebula(T, t, 330, 760, 0.55)
    thermo(T, t, -272.15, 0.0)
    iced_kiko(K, T, t, 0.9, x=380, y=1800, s=0.9, emo='smug', gest='point')
    label(T.c, 'SPACE WINS!', 540, 300, 130, GOLD, -0.04, back((u - 0.05)/0.3, 1.6))

def sh_lab(K, T, t, u):
    make_rung(5)(K, T, t, u)
    r = REVEAL[5]
    if r is not None and t > r + 0.9:
        label(T.c, 'NOPE! ON EARTH!', 540, 655, 84, '#ff4f6a', 0.03, back((t - r - 0.9)/0.3, 1.6))

def sh_full(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ladder(T, t, focus=5, show_title=False)
    label(T.c, 'LAB WINS!', 540, 300, 130, '#4fffc8', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'COLDER THAN SPACE!', 540, 440, 70, '#ffffff', 0.02, back((u - 0.35)/0.3, 1.6), FONT, 9)

def sh_choice(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    nebula(T, t, 280, 900, 0.5)
    lab(T, t, 800, 1000, 0.45, drop=0.5 + 0.3*math.sin(t*1.5))
    label(T.c, 'SPACE', 280, 560, 80, '#c58cff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OR', 540, 700, 70, '#ffffff', 0, back((u - 0.25)/0.3, 1.6))
    label(T.c, 'LAB?', 800, 560, 80, '#4fffc8', 0.04, back((u - 0.45)/0.3, 1.6))
    K.kiko(T, t, **pose('excited', 'shrug', x=540, y=1780, s=0.8, look=(0, -0.3)))

def shots(K):
    for i in range(5):
        REVEAL[i] = K.at(i + 1, 0.62)
    REVEAL[5] = K.at(7, 0.25)
    K.punch(0.0, '-273°C?!', sub='COLDER THAN SPACE!', hero=punch_hero, bg=('#2a6fb8', '#03061a'), kiko_pose=PUNCH_KIKO)
    K.custom(1.2, sh_wide, sfx='swoop')
    K.custom(K.at(1, 0.15), make_rung(0), sfx='whistle_down')
    for i in range(1, 5):
        K.custom(K.L(i + 1), make_rung(i), sfx='whistle_down')
    K.custom(K.L(6), sh_kiko, sfx='boing')
    K.custom(K.L(7), sh_lab, sfx='whistle_down')
    K.custom(K.at(7, 0.78), sh_full, sfx='swoop')
    K.custom(K.L(8), sh_choice, sfx='swoop')
    for r in REVEAL:
        K.sfx += [(r, 'pop2', 0.24), (r + 0.85, 'chime', 0.16)]
    # LOOP ending: rebuild the punch frame; it runs back to its exact frame-0 state at the end; poll chips bottom-left
    t_end = K.at(8, 0.6)
    K.punch(t_end, '-273°C?!', sub='COLDER THAN SPACE!', hero=punch_hero, bg=('#2a6fb8', '#03061a'), kiko_pose=PUNCH_KIKO)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 250, 1500, 'SPACE!', '#8f5bff', k1)
        poll_chip(T.c, 250, 1640, 'LAB!', '#18b88a', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'COLDEST PLACE?' + '-273°C!' + frozen thermometer + nebula (as in the video) + shocked Kiko + 'ON EARTH?!' sticker"""
    burst(c, W, H, 540, 1150, '#2a6fb8', '#03061a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    punch_hero(T, 0.3, 540, 860, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1930, s=1.0))
    big_text(c, 'COLDEST PLACE?', 540, 240, 130, max_w=1010)
    big_text(c, '-273°C!', 540, 420, 170, hl=0, hl_col='#4fd8ff', max_w=1010)
    emoji_burst(c, 560, 720, 200, 'ON EARTH?!', '#ff5a1f', 0.12)
