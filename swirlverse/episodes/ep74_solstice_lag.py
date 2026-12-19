# SPINE: on Dec 21 the Sun pays in the least heat, but Earth keeps spending the heat its land and oceans saved all summer,
# so the thermometer keeps falling for about a month and the coldest days land around mid-January (and July beats June the same way).
"""EP74 - Why Isn't the SHORTEST Day the Coldest? (Short, FORMATS.md WHY, seasons / climate)
Mandatory K.punch frame 0 ('DARKEST DAY...' / 'NOT THE COLDEST?!' + Dec 21 calendar + thermometer still dropping) and a seamless loop.
Topic family: SEASONS / CLIMATE (first seasonal-lag topic). Today's other Shorts: animal lifespan (SHORT-A) and knots (SHORT-C);
today's long: tickling (psychology). Timely: the winter solstice is Mon 21 Dec 2026, 3:50 p.m. EST (= 20:50 UTC).
Experiment (one variable): LIVE CHART - the hero 'show it happening' shot is a chart drawn in real time (Sun's heat curve vs
temperature curve, with a moving date cursor), so the one-month lag appears as the two lines' bottoms pulling apart.
Gate score: curiosity 4, relatable 5, visual 4, fact certainty 5, freshness 4 = 22/25.
Facts (checked 2026-12-19):
- 2026 winter solstice: Monday Dec 21 at 3:50 p.m. EST (FOX 5 NY, 2026-12-01; RMG / EarthSky / Space.com list Dec 21).
- The coldest time is typically about one month after the winter solstice, about mid-January in the Northern Hemisphere
  (Live Science, Nick Bassill); 'usually another month' = seasonal lag (AIP Inside Science 2014). NOAA climate.gov: most of the
  eastern US reaches its seasonal minimum in January (the West often in December), so we say 'in lots of places'.
- Why: 'Earth's land and oceans absorb some of the sun's energy and release it slowly over time' (NOAA's Anthony Arguez via AIP);
  objects hold their warmth longer than the air; water takes about 4x the energy of rock to warm 1 degree (Live Science).
- Summer mirror: the hottest days in the Northern Hemisphere are typically in July or August, after the June solstice
  (AIP/NOAA; Live Science: Mojave end of July, Florida Gulf Coast August).
Piggy bank = our own analogy for stored heat (no copied angle). Chart curves are an illustrative cosine with a ~4-week lag,
labelled only with months, no fake temperatures."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="December twenty first is the shortest day. So why is January colder?",
         cap="Dec 21 is the SHORTEST day... so why is JANUARY colder?!", gap=0.25),
    dict(who=N, text="All summer, Earth's land and oceans save up the Sun's heat, like a giant piggy bank.",
         cap="All summer, Earth's land and oceans SAVE UP the Sun's heat, like a giant PIGGY BANK.", gap=0.15),
    dict(who=N, text="In winter, the Sun pays in less, but Earth keeps spending what it saved.",
         cap="In winter, the Sun pays in LESS, but Earth keeps SPENDING what it saved.", gap=0.2),
    dict(who=K_, text="But after December twenty first, the days get longer!", cap="But after Dec 21, the days get LONGER!", gap=0.12),
    dict(who=N, text="Yes, but Earth still loses more heat than it gets. So it keeps cooling for about a month!",
         cap="Yes, but Earth still LOSES more heat than it gets. So it keeps cooling for about a MONTH!", gap=0.15),
    dict(who=N, text="In lots of places, the coldest days hit around mid January.",
         cap="In lots of places, the COLDEST days hit around MID-JANUARY.", gap=0.2),
    dict(who=K_, text="Wait, so that's why July is hotter than June?", cap="Wait... so that's why JULY is hotter than JUNE?!", gap=0.12),
    dict(who=N, text="Exactly! Same lag, in summer.", cap="Exactly! Same LAG, in summer.", gap=0.25),
    dict(who=N, text="So when does winter really start? Shortest day, or coldest days?",
         cap="So when does winter REALLY start? SHORTEST day or COLDEST days?", gap=1.0),
]
META = dict(
    id='ep74_solstice_lag', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Why Isn't the SHORTEST Day the Coldest? \U0001F300 #Swirlverse",
    description=("The shortest day of the year is Dec 21 (2026: Monday, 3:50 p.m. EST)... so why is January colder? \U0001F976\n"
                 "• All summer, Earth's land and oceans soak up the Sun's heat and release it slowly\n"
                 "• After the solstice the days get longer, but Earth still loses more heat than it gets\n"
                 "• So it keeps cooling: the coldest time is usually about a month later, around mid-January in many places\n"
                 "• Same in summer: the longest day is in June, but the hottest days usually come in July or August\n"
                 "Scientists call this the 'seasonal lag'.\n"
                 "When does winter REALLY start: the shortest day or the coldest days? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: NOAA (via AIP Inside Science, 'Solstice Shmolstice'); Live Science, 'Why isn't the darkest time of the year also the coldest?'; "
                 "NOAA Climate.gov coldest-day map; FOX 5 NY (2026 solstice time).\n\n"
                 "#shorts #science #wintersolstice #winter #weather #swirlverse"),
    tags=['why is the shortest day not the coldest', 'winter solstice', 'shortest day of the year', 'seasonal lag', 'why is january colder',
          'winter solstice 2026', 'coldest day of the year', 'why is july hotter than june', 'winter science', 'weather science',
          'science facts', 'fun facts', 'science shorts', 'swirlverse'],
    topic="why the shortest day isn't the coldest / seasonal lag (solstice Dec 21 2026 3:50 pm EST - FOX 5 NY; coldest ~1 month later, ~mid-January - Live Science, AIP Inside Science/NOAA; most of the eastern US coldest in January - NOAA climate.gov; land and oceans release stored heat slowly - NOAA Arguez via AIP, Live Science; hottest July/August after June solstice - AIP, Live Science)",
    category='seasons / climate',
    hook="K.punch 'DARKEST DAY...' / 'NOT THE COLDEST?!' + DEC 21 calendar + thermometer still falling at frame 0 -> snowy dusk street, calendar flips to DEC 21, Kiko shivers -> Earth piggy bank: summer Sun drops heat coins in, winter Sun drops few while coins pour out -> LIVE CHART (Sun's heat vs temperature, date cursor Oct->Feb; sun bottoms Dec 21, temp keeps sinking ~1 month to mid-Jan COLDEST) -> June vs July split (Kiko sweats) -> punch frame rebuilt with DEC 21 / JANUARY chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, SUN = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ffb02e'

def grad(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def snowfall(c, t, n=40, seed=3, a=0.9):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, vv, rr = rng.uniform(-40, 1120), rng.uniform(90, 200), rng.uniform(5, 11)
        c.arc(x0 + 30*math.sin(t*1.3 + i), (rng.uniform(0, 1920) + vv*t) % 1960 - 20, rr, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z

# ------------------------------------------------------------------ props
def calendar(T, x, y, mon, day, s=1.0, top='#ff3d4f', flip=0.0):
    """wall calendar page; flip 0..1 = old page lifting away (drawn by caller)"""
    c = T.c
    T.shape(rect(x - 170*s, y - 190*s, 340*s, 380*s), '#ffffff', shadow='#d9dee8', shade_dir=(1, 0.3), shade_w=0.12, lw=9)
    T.shape(rect(x - 170*s, y - 190*s, 340*s, 110*s), top, shadow=mixc(top, '#000000', 0.25), shade_dir=(0, 1), lw=9)
    for dx in (-90, 90): T.dot(x + dx*s, y - 195*s, 14*s, '#2b2735')
    label(c, mon, x, y - 135*s, 74*s, '#ffffff', 0, 1.0)
    label(c, day, x, y + 50*s, 190*s, '#2b2735', 0, 1.0, lw=0.1)

def thermo(T, x, y, h, level, s=1.0, col=None):
    """vertical thermometer; level 0..1 (0 = very cold, blue; 1 = hot, red)"""
    col = col or mixc('#3a8fd8', '#ff3d4f', level)
    T.shape(rect(x - 38*s, y - h, 76*s, h), '#ffffff', shadow='#d5e0ee', shade_dir=(1, 0), shade_w=0.2, lw=9)
    T.shape(ellipse_pts(x, y + 30*s, 70*s, 70*s, 40), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0.4), lw=9)
    fh = (h - 30*s)*clamp(level, 0.03, 1.0)
    T.shape(rect(x - 22*s, y - fh, 44*s, fh + 10*s), col, lw=0, line=False)
    for k in range(6): T.stroke([(x + 38*s, y - 40*s - k*(h - 60*s)/5), (x + 64*s, y - 40*s - k*(h - 60*s)/5)], lw=6)

def sun(T, x, y, r, t, col='#ffd43b'):
    T.glow(x, y, r, '#fff6b0')
    for i in range(12):
        a = i*math.pi/6 + t*0.6
        T.stroke([(x + r*1.18*math.cos(a), y + r*1.18*math.sin(a)), (x + r*1.45*math.cos(a), y + r*1.45*math.sin(a))], lw=10, col=SUN)
    T.shape(ellipse_pts(x, y, r, r, 40), col, shadow='#ffb02e', shade_dir=(1, 0.5), shade_w=0.2, lw=9)

def coin(T, x, y, r=34, a=1.0):
    T.shape(ellipse_pts(x, y, r, r*0.92, 24), '#ffcf3a', shadow='#e09a12', shade_dir=(1, 0.3), shade_w=0.25, lw=6, alpha=a)
    label(T.c, 'HEAT', x, y + 2, r*0.55, '#ff7a1a', 0, 1.0, lw=4) if r > 40 else T.stroke([(x - r*0.3, y - r*0.1), (x, y + r*0.25), (x + r*0.3, y - r*0.1)], lw=5, col='#ff7a1a', alpha=a)

def piggy(T, x, y, s, fill, t):
    """Earth piggy bank: blue-green globe body, snout, ears, legs, coin slot; fill 0..1 = saved heat (glowing level window)"""
    c = T.c
    for dx in (-150, -60, 60, 150): T.shape(rect(x + dx*s - 34*s, y + 170*s, 68*s, 110*s), '#ff8fb1', shadow='#e0668c', lw=8)
    for dx in (-110, 110): T.shape([(x + dx*s - 50*s, y - 190*s), (x + dx*s, y - 300*s), (x + dx*s + 50*s, y - 190*s)], '#ff8fb1', shadow='#e0668c', lw=8)
    T.shape(ellipse_pts(x, y, 300*s, 250*s, 56), '#3a9be8', shadow='#2a73b8', shade_dir=(1, 0.4), shade_w=0.25, lw=10)
    for (cx, cy, rx, ry) in ((-130, -60, 90, 70), (60, 40, 120, 80), (150, -120, 60, 40), (-60, 140, 70, 40)):
        T.shape(ellipse_pts(x + cx*s, y + cy*s, rx*s, ry*s, 24), '#5cc46b', shadow='#47a857', lw=7)
    T.shape(ellipse_pts(x - 300*s, y + 20*s, 70*s, 60*s, 24), '#ff8fb1', shadow='#e0668c', lw=8)
    for dy in (-15, 25): T.dot(x - 315*s, y + (dy + 20)*s - 20*s, 10*s, '#2b2735')
    T.dot(x - 170*s, y - 80*s, 18*s, '#2b2735')
    T.shape(rect(x - 60*s, y - 262*s, 120*s, 24*s), '#2b2735', lw=0, line=False)
    # saved-heat meter on the belly
    T.shape(rect(x + 170*s, y - 120*s, 70*s, 260*s), '#ffffff', lw=7)
    fh = 250*s*clamp(fill)
    if fh > 2: T.shape(rect(x + 175*s, y + 135*s - fh, 60*s, fh), mixc('#3a8fd8', '#ff7a1a', fill), lw=0, line=False)

# ------------------------------------------------------------------ shots
def street(T, t):
    c = T.c; grad(c, '#1f2a63', '#6b78c0')
    for i, (sx, sy) in enumerate(((120, 130), (330, 80), (560, 170), (720, 90), (1010, 330), (240, 300))):
        T.shape(star(sx, sy, 14, 5, 4, 0.3), '#ffffff', lw=0, line=False, alpha=0.6 + 0.4*math.sin(t*3 + i))
    for (x, w, h, col) in ((-40, 300, 700, '#5b4a7a'), (300, 260, 820, '#6a5a8f'), (600, 280, 640, '#55477a'), (900, 260, 760, '#6a5a8f')):
        T.shape(rect(x, 1300 - h, w, h), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.1, lw=9)
        T.shape(rect(x - 10, 1300 - h - 30, w + 20, 40), '#ffffff', lw=7)
        for k in range(2):
            T.shape(rect(x + 50 + k*(w - 150), 1300 - h + 120, 60, 80), '#ffe38a', lw=6)
    T.shape(rect(-100, 1300, 1300, 700), '#ffffff', shadow='#d5e6f7', shade_dir=(0, -1), shade_w=0.05, lw=9)

def sh_street(K, T, t, u):
    v = t - K.S(0); home(T, 1.0 + 0.02*u); street(T, t); c = T.c
    fl = ease((v - 0.4)/0.5)
    calendar(T, 540, 640, 'DEC', '21', 1.25)
    if fl < 1: calendar(T, 540, 640 - 500*fl, 'DEC', '20', 1.25*(1 - 0.3*fl))
    if v > 0.9: label(c, 'SHORTEST DAY', 540, 300, 110, GOLD_, -0.03, back((v - 0.9)/0.25, 1.7))
    thermo(T, 900, 1450, 420, 0.25, 0.9)
    K.kiko(T, t, **pose('worried', 'hands_head', x=330 + 6*math.sin(t*40), y=1720, s=0.7, look=(0.5, -0.6)))
    snowfall(c, t, 34, 7)
    if t > K.at(0, 0.55): label(c, 'JANUARY COLDER?!', 540, 1100, 96, ICE, 0.03, back((t - K.at(0, 0.55))/0.25, 1.7))

def sh_bank(K, T, t, u):
    home(T); c = T.c; v2 = t - K.S(2); winter = v2 >= -0.1
    if winter: grad(c, '#2a3a7a', '#9fb3e0')
    else: grad(c, '#59c8ff', '#fff0b0')
    if winter: snowfall(c, t, 26, 4, 0.7)
    sr = 100 if not winter else 100 - 40*ease(v2/0.6)
    sx, sy = (540, 260) if not winter else (880, 300 + 80*ease(v2/0.6))
    sun(T, sx, sy, sr, t, '#ffd43b' if not winter else '#ffe9a0')
    v1 = t - K.S(1)
    fill = ease(v1/3.0) if not winter else 1.0 - 0.75*ease(v2/3.4)
    piggy(T, 540, 1050, 1.15, fill, t)
    if not winter:                                         # lots of coins falling into the slot
        for i in range(6):
            q = (t*0.9 + i/6) % 1
            if v1 + 0.3 > q: coin(T, 540 + 160*math.sin(i*2.1)*(1 - q), 380 + 340*q, 46)
        label(c, 'SUMMER', 540, 120, 110, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
        if v1 > 1.0: label(c, "EARTH'S HEAT BANK", 540, 1480, 84, GOLD_, 0.02, back((v1 - 1.0)/0.25, 1.6))
    else:
        q = (t*0.5) % 1                                    # one small coin in...
        coin(T, 760 - 220*q, 380 + 340*q, 32)
        for i in range(7):                                 # ...many coins flying out
            q = (t*1.1 + i/7) % 1; a = -2.6 + i*0.35
            coin(T, 540 + 520*q*math.cos(a + 0.4), 1000 + 600*q*math.sin(-0.4 - i*0.3) + 900*q*q, 40, 1 - 0.6*q)
        label(c, 'WINTER', 540, 120, 110, '#ffffff', -0.03, back((v2 + 0.02)/0.22, 1.6))
        label(c, 'PAYS IN LESS', 300, 560, 64, GOLD_, -0.04, back((v2 - 0.6)/0.25, 1.6))
        if v2 > 1.8: label(c, 'STILL SPENDING!', 540, 1480, 92, ICE, 0.02, back((v2 - 1.8)/0.25, 1.7))

# chart: Oct 1 .. Feb 28 (day-of-year from Jun 21: 102 .. 252); sun heat ~ cos(day), temperature lags ~27 days
X0, X1, Y0, Y1 = 120, 980, 600, 1380
D0, D1, LAG = 102, 252, 27
def dx(d): return X0 + (X1 - X0)*(d - D0)/(D1 - D0)
def ysun(d): return 700 + 450*((-0.1 - math.cos(2*math.pi*d/365))/0.9)
def ytemp(d): return 720 + 430*((0.35 - math.cos(2*math.pi*(d - LAG)/365))/1.35)
MONTHS = [('OCT', 102 + 15), ('NOV', 133 + 15), ('DEC', 163 + 15), ('JAN', 194 + 15), ('FEB', 225 + 14)]
SOL, COLD = 183, 183 + LAG

T_CH = [0.0, 1.0]
KC = [0.0]
def sh_chart(K, T, t, u):
    home(T); c = T.c
    zq = ease((t - K.S(5) + 0.2)/0.8) - ease((t - K.E(5) + 0.1)/0.5)
    z = 1.0 + 0.3*zq; px, py = dx(COLD - 10), 1380
    board(T, t); c.save(); c.translate(px, py); c.scale(z, z); c.translate(-px, -py)
    t0, t1 = T_CH; cur = D0 + (D1 - D0)*clamp((t - t0)/(t1 - t0))
    T.stroke([(X0, Y0 - 20), (X0, Y1)], lw=8, col='#c9b8ff'); T.stroke([(X0, Y1), (X1 + 20, Y1)], lw=8, col='#c9b8ff')
    for (m, d) in MONTHS:
        label(c, m, dx(d), Y1 + 70, 56, '#c9b8ff', 0, 1.0)
        T.stroke([(dx(d - 15), Y1 - 10), (dx(d - 15), Y1 + 10)], lw=5, col='#c9b8ff')
    ds = np.arange(D0, cur + 0.5, 1.5)
    if len(ds) > 1:
        T.stroke([(dx(d), ysun(d)) for d in ds], lw=16, col=SUN)
        T.stroke([(dx(d), ytemp(d)) for d in ds], lw=16, col=ICE)
        sun(T, dx(ds[-1]), ysun(ds[-1]), 30, t)
        thermo(T, dx(ds[-1]), ytemp(ds[-1]) + 10, 90, clamp(1.1 - (ds[-1] - D0)/(COLD - D0)*0.95), 0.5)
    if cur >= SOL:                                          # shortest-day marker
        k = back((t - (t0 + (t1 - t0)*(SOL - D0)/(D1 - D0)))/0.25, 1.6)
        T.stroke([(dx(SOL), Y0 - 10), (dx(SOL), Y1)], lw=6, col=GOLD_, alpha=0.8)
        label(c, 'DEC 21', dx(SOL), 560, 84, GOLD_, -0.03, k)
        label(c, 'SHORTEST DAY', dx(SOL), 640, 52, '#ffffff', 0, k)
    if cur >= COLD:                                         # coldest marker
        k = back((t - (t0 + (t1 - t0)*(COLD - D0)/(D1 - D0)))/0.25, 1.8)
        T.stroke([(dx(COLD), ytemp(COLD) + 20), (dx(COLD), 1500)], lw=6, col=ICE, alpha=0.8)
        KC[0] = k
        yb = Y1 - 40
        T.stroke([(dx(SOL), yb), (dx(COLD), yb)], lw=10, col='#ff4fa3')
        label(c, '~1 MONTH', (dx(SOL) + dx(COLD))/2, yb - 60, 60, '#ff4fa3', 0, k)
    if t > K.S(5) - 0.1:
        pass
    c.restore()
    label(c, "SUN'S HEAT", 300, 430, 66, SUN, -0.02, back((u + 0.02)/0.22, 1.6)*(1 - zq))
    label(c, 'TEMPERATURE', 790, 430, 66, ICE, 0.02, back((u - 0.15)/0.22, 1.6)*(1 - zq))
    if cur >= COLD: label(c, 'COLDEST!', min(px + (dx(COLD) - px)*z, 820), 1585, 92, ICE, 0.04, KC[0])
    if t > K.S(5) - 0.1:
        label(c, 'MID-JANUARY', 540, 210, 110, '#ffffff', -0.02, back((t - K.S(5) + 0.1)/0.25, 1.6))

def sh_longer(K, T, t, u):
    home(T, 1.0 + 0.03*u); street(T, t); c = T.c
    k = ease(u/1.6)
    sun(T, 850, 760 - 200*k, 80, t)
    T.stroke([(980, 760), (980, 520)], lw=22, col=GOLD_); T.shape([(945, 540), (1015, 540), (980, 470)], GOLD_, lw=7)
    calendar(T, 260, 560, 'DEC', '22', 0.85)
    K.kiko(T, t, **pose('excited', 'arms_up', x=540, y=1760, s=0.85, look=(0.4, -0.6)))
    label(c, 'DAYS GET', 540, 160, 120, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    label(c, 'LONGER!', 540, 300, 150, GOLD_, 0.03, back((u - 0.12)/0.22, 1.8))
    snowfall(c, t, 24, 9)

def sh_summer(K, T, t, u):
    home(T); c = T.c; v = t - K.S(6)
    for side, (x0, col_a, col_b) in enumerate(((0, '#7fd0ff', '#fff3c4'), (540, '#ffb36b', '#ffe08a'))):
        c.save(); c.rectangle(x0, 0, 540, H); c.clip()
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(col_a)[:3]); g.add_color_stop_rgb(1, *hexc(col_b)[:3]); c.set_source(g); c.paint()
        c.restore()
    T.stroke([(540, 0), (540, 1920)], lw=12)
    sun(T, 270, 300, 90, t); sun(T, 810, 300, 90, t, '#ffc23a')
    calendar(T, 270, 720, 'JUN', '21', 0.85, top='#3a8fd8')
    calendar(T, 810, 720, 'JUL', '', 0.85, top='#ff7a1a'); sun(T, 810, 770, 55, t, '#ffc23a')
    label(c, 'LONGEST DAY', 270, 1000, 60, '#ffffff', 0, back((u + 0.02)/0.22, 1.5))
    hk = ease((v - 0.5)/1.5)
    thermo(T, 120, 1450, 330, 0.55, 0.7); thermo(T, 960, 1450, 330, 0.55 + 0.45*hk, 0.7)
    if hk > 0.4: label(c, 'HOTTER!', 810, 1000, 100, RED, 0.04, back((v - 1.1)/0.25, 1.8))
    K.kiko(T, t, **pose('shock' if hk > 0.4 else 'confused', 'hands_head' if hk > 0.4 else 'shrug', x=690, y=1720, s=0.62, look=(-0.4, -0.5)))
    for i in range(3):                                      # sweat drops
        if hk > 0.4:
            q = (t*1.4 + i/3) % 1; T.shape(ellipse_pts(600 + 60*i, 1180 + 160*q, 10, 15, 12), '#7fd8ff', lw=4, alpha=1 - q)
    if t > K.S(7) - 0.1:
        label(c, 'SAME LAG!', 540, 160, 130, GOLD_, -0.03, back((t - K.S(7) + 0.1)/0.22, 1.8))

PUNCH_BG = ('#7fd8ff', '#1a2a6e')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    calendar(T, 300, 960, 'DEC', '21', 1.3)
    thermo(T, 620, 1080, 360, 0.08, 0.9)
    T.stroke([(760, 760), (760, 980)], lw=26, col='#3a8fd8'); T.shape([(720, 965), (800, 965), (760, 1035)], '#3a8fd8', lw=7)

def shots(K):
    P = dict(sub='NOT THE COLDEST?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'DARKEST DAY...', **P)
    K.custom(K.S(0) + 1.0, sh_street, sfx='swoop')
    K.custom(K.L(1), sh_bank, sfx='swoop')
    T_CH[:] = [K.S(4) + 0.1, K.at(5, 0.55)]
    K.custom(K.L(3), sh_longer, sfx='swoop')
    K.custom(K.L(4), sh_chart, sfx='swoop')
    K.custom(K.L(6), sh_summer, sfx='boing')
    K.sfx += [(K.S(0) + 1.5, 'swoop', 0.18), (K.S(0) + 1.95, 'pop2', 0.28), (K.S(1) + 1.0, 'chime', 0.2), (K.S(2) + 1.8, 'pop2', 0.26),
              (K.S(5) - 0.1, 'pop2', 0.28), (K.S(6) + 1.1, 'pop2', 0.28), (K.S(7) - 0.1, 'chime4', 0.24)]
    K.sfx += [(K.S(1) + 0.3 + 0.45*j, 'bloop', 0.12) for j in range(6)]
    t0, t1 = T_CH
    K.sfx += [(t0 + (t1 - t0)*(SOL - D0)/(D1 - D0), 'pop2', 0.28), (t0 + (t1 - t0)*(COLD - D0)/(D1 - D0), 'chime4', 0.24)]
    t_end = K.L(8); K.punch(t_end, 'DARKEST DAY...', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1290)
        poll_chip(T.c, 290, 610, 'DEC 21', '#ffb02e', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 790, 610, 'JANUARY', '#3a8fd8', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#7fd8ff', '#1a2a6e', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    calendar(T, 300, 1000, 'DEC', '21', 1.3)
    thermo(T, 650, 1250, 520, 0.12, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=880, y=1980, s=0.8))
    big_text(c, 'SHORTEST DAY', 540, 250, 150, max_w=1000)
    big_text(c, 'NOT COLDEST?!', 540, 440, 160, hl=0, hl_col=ICE, max_w=1010)
    arrow(c, 820, 700, 700, 900)
