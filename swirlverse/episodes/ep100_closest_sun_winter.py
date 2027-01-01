# SPINE: Kiko freezes in the snow while ONE distance readout shows Earth sliding to its CLOSEST point to the Sun
# (94.5 -> 91.4 million miles), so distance can't be the reason it's cold; the TILT swings the north away, so the
# same sunlight lands at a slant and spreads thin (and Australia gets summer at the very same moment).
"""EP100 - Why Is Earth CLOSEST to the Sun in Winter? (Short, WHY / IS IT TRUE?, Earth orbit + seasons)
Mandatory K.punch frame 0 ('CLOSEST TO SUN?!' / "AND IT'S FREEZING!" + glowing Sun + snow-capped Earth) and loop=True.
Topic family: EARTH ORBIT / SEASONS (first perihelion topic). Different family from yesterday's two Shorts
(ep98 birds + altitude, ep99 digestion / stomach).
Timely: perihelion 2027 is Jan 2 (US evening) / Jan 3 UTC, published Jan 1 US evening.
Experiment (one variable): PARADOX READOUT. A live distance counter keeps shrinking toward 'CLOSEST ALL YEAR' while
the character gets colder and colder (snowman), then ONE beam demo shows the real cause (slant spreads the light).
Gate score: curiosity 5, relatable 4, visual 4, fact certainty 5, freshness 3 = 21/25.
People wonder: 'why is earth closest to the sun in winter' / 'perihelion' get yearly news coverage (EarthSky 31 Dec 2026,
National Geographic, Space.com, Fox Weather, Weather Underground, IFLScience) and People-Also-Ask questions.
Fresh angle: the counter says 'closer' while Kiko turns into a snowman; beam-slant demo; Australia summer split.
Facts (checked 2027-01-01, fetched pages):
- 2027 perihelion: 8 p.m. CST Jan 2 = Jan 3 UTC (EarthSky), 9:38 pm EST Jan 2 (timeanddate).
  Distance 91,406,556 mi / 147,104,592 km (EarthSky; timeanddate same miles). NASA Space Place: 91,400,000 mi.
- Aphelion 5 July 2027: 94,510,857 mi (timeanddate) = about 152.1 million km (arithmetic); NASA 94,500,000 mi.
- Difference about 3.1 million miles (5 million km) (EarthSky); NASA 'over 3 million miles'.
- About 7% more sunlight at perihelion than aphelion (National Geographic); (94.51/91.41)^2 = 1.069 (arithmetic).
- Seasons come from the tilt of Earth's axis (NASA Space Place, EarthSky); 23.5 degrees (National Geographic;
  Scientific American 'about 23 degrees'). Slanted light spreads over more ground and days are shorter (NASA Space Place).
- Southern Hemisphere (Australia) has summer in January (NASA Space Place: opposite seasons by hemisphere).
- Extra (description only): Earth moves fastest at perihelion, almost 19 mi/s / 30.3 km/s, so northern winter is the
  shortest season, almost 5 days shorter than summer (EarthSky)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="It's freezing! The Sun must be super far away.", cap="It's FREEZING! The Sun must be super FAR!", gap=0.2),
    dict(who=N, text="Nope! Right now, Earth is at its closest to the Sun all year.", cap="NOPE! Right now Earth is the CLOSEST to the Sun all year!", gap=0.15),
    dict(who=N, text="About ninety one million miles. Three million miles closer than in July!", cap="About 91 MILLION MILES: 3 MILLION closer than in JULY!", gap=0.2),
    dict(who=K_, text="Then why am I a snowman?", cap="Then why am I a SNOWMAN?!", gap=0.2),
    dict(who=N, text="Because Earth is tilted. In January, the north leans away from the Sun.", cap="Earth is TILTED: in January the NORTH leans AWAY!", gap=0.15),
    dict(who=N, text="So sunlight hits at a slant and spreads out thin. And the days are short.", cap="Sunlight hits at a SLANT and spreads out THIN + SHORT days!", gap=0.2),
    dict(who=N, text="Meanwhile in Australia, it's summer!", cap="Meanwhile in AUSTRALIA it's SUMMER!", gap=0.25),
    dict(who=K_, text="Closest to the Sun, and I'm freezing? Mind blown, or knew it?", cap="CLOSEST to the Sun and FREEZING?! MIND BLOWN or KNEW IT?", gap=2.4),
]
META = dict(
    id='ep100_closest_sun_winter', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Is Earth CLOSEST to the Sun in Winter? \U0001F300 #Swirlverse",
    description=("Why is Earth closest to the Sun in the middle of winter? \u2744\ufe0f\u2600\ufe0f\n"
                 "• This year Earth reaches its closest point to the Sun (perihelion) on January 2 (US evening) / January 3 UTC: about 91.4 million miles (147.1 million km) away.\n"
                 "• In early July it's farthest: about 94.5 million miles (152.1 million km). That's about 3 million miles (5 million km) closer in January!\n"
                 "• So why is it cold? Seasons come from Earth's 23.5° tilt, not distance. In January the Northern Hemisphere leans away from the Sun, so sunlight hits at a slant, spreads over more ground, and the days are short.\n"
                 "• Meanwhile the Southern Hemisphere (like Australia) leans toward the Sun: it's summer there!\n"
                 "• Bonus: Earth moves fastest at perihelion (almost 19 miles / 30 km per second), so northern winter is the shortest season, almost 5 days shorter than summer.\n"
                 "Mind blown, or knew it? \U0001F447 Send this to someone who says winter happens because we're far from the Sun!\n\n"
                 "Sources: NASA Space Place, EarthSky, National Geographic, timeanddate.com, Scientific American. (km conversions are rounded arithmetic.)\n\n"
                 "#shorts #science #space #earth #winter #swirlverse"),
    tags=['why is earth closest to the sun in winter', 'perihelion', 'perihelion 2027', 'earth closest to the sun', 'why is it cold in winter',
          'what causes the seasons', 'earth tilt', 'axial tilt', 'seasons explained', 'winter science', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="why is earth closest to the sun in winter / perihelion + seasons (2027 perihelion Jan 2 US / Jan 3 UTC, 91,406,556 mi 147,104,592 km - EarthSky, timeanddate; aphelion Jul 5 94,510,857 mi - timeanddate, NASA 94.5M; ~3.1 million mi / 5 million km difference - EarthSky, NASA; ~7% more sunlight - National Geographic + arithmetic; seasons from the 23.5 deg tilt - NASA Space Place, EarthSky, National Geographic, Scientific American; slanted light spreads + short days - NASA Space Place; southern summer; fastest 30.3 km/s, northern winter ~5 days shorter than summer - EarthSky)",
    category='earth / seasons',
    hook="K.punch 'CLOSEST TO SUN?!' / \"AND IT'S FREEZING!\" + glowing Sun + snow-capped Earth + shivering Kiko -> Kiko shivering in falling snow, tiny far-away Sun ('SO FAR?') -> orbit (stretched to show it) with ONE live SUN DISTANCE readout 94.5 -> 91.4 MILLION MILES as Earth slides from JULY to JANUARY, CLOSEST ALL YEAR! + 3 MILLION MILES CLOSER! stamps -> Kiko buried up to the chin as a SNOWMAN?! -> big Earth tilting 0 -> 23.5 deg beside the Sun, north pole leaning into the night side (NORTH LEANS AWAY) -> flashlight beam swinging from straight to slant, the lit patch stretches and dims, SUNLIGHT PER SPOT meter 100% -> 50%, + SHORT DAYS -> split screen: snowy north (Kiko shivering, WINTER) / sunny Australia beach (Nova, SUMMER) -> punch frame with MIND BLOWN! / KNEW IT! chips (loop=True)",
)
GOLD_, RED, CYAN, PINK, GREEN, ICE = '#ffd43b', '#ff3d4f', '#4fd8ff', '#ff4fa3', '#7dff9a', '#cfefff'
PANEL_Y0, PANEL_Y1 = 110, 560

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def glow(c, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rgb = hexc(col)[:3]
    g.add_color_stop_rgba(0, *rgb, 0.85*a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def stars_bg(c, t, seed=5, n=110):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = rng.uniform(0, W); y = rng.uniform(0, H); r = rng.uniform(1.5, 4.5)
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, rng.uniform(0.4, 0.95)*(0.75 + 0.25*math.sin(t*3 + i))); c.fill()

def snowfall(c, t, n=46, seed=5, x0=-60, x1=1140, y0=-90, y1=2010, big=1.0):
    for i in range(n):
        r = ((i*7919 + seed*131) % 997)/997.0
        q = ((i*104729 + seed*17) % 991)/991.0
        x = x0 + (x1 - x0)*r + 30*math.sin(t*1.3 + i)
        y = y0 + (q*(y1 - y0) + t*(70 + 50*r)) % (y1 - y0)
        c.arc(x, y, (6 + 7*r)*big, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.92); c.fill()

# ------------------------------------------------------------------ props
def earth(c, x, y, r, t, spin=0.0, cap=0.0):
    c.save(); c.arc(x, y, r, 0, 2*math.pi); c.clip()
    c.set_source_rgb(*hexc('#2f7fe0')[:3]); c.paint()
    for k, (lat, w, h) in enumerate(((-0.35, 0.55, 0.32), (0.25, 0.4, 0.45), (-0.05, 0.3, 0.25), (0.5, 0.5, 0.2))):
        for wrap in (-1, 0, 1):
            cx = x + r*(((k*0.8 + spin) % 2.4) - 1.2 + wrap*2.4); cy = y + r*lat
            c.save(); c.translate(cx, cy); c.scale(r*w, r*h); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
            c.set_source_rgb(*hexc('#47c26b')[:3]); c.fill()
    if cap > 0:                                            # northern snow cap
        c.save(); c.translate(x, y - r); c.scale(r*1.1, r*cap); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
        c.set_source_rgb(*hexc('#f4fbff')[:3]); c.fill()
    g = cairo.RadialGradient(x - r*0.4, y - r*0.4, r*0.1, x, y, r*1.05)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.25); g.add_color_stop_rgba(0.6, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.55)
    c.set_source(g); c.paint()
    c.restore()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*LINE); c.set_line_width(max(4, r*0.045)); c.stroke()

def sun(c, x, y, r, t):
    glow(c, x, y, r*2.4, '#ffb347', 0.8)
    for k in range(12):
        a = k*math.pi/6 + t*0.5
        c.move_to(x + r*1.12*math.cos(a), y + r*1.12*math.sin(a)); c.line_to(x + r*1.38*math.cos(a), y + r*1.38*math.sin(a))
        c.set_source_rgb(*hexc('#ffb020')[:3]); c.set_line_width(max(4, r*0.09)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*hexc('#ffd43b')[:3]); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(max(4, r*0.06)); c.stroke()
    c.arc(x - r*0.3, y - r*0.3, r*0.35, 0, 2*math.pi); c.set_source_rgba(1, 1, 0.85, 0.6); c.fill()

def snow_ground(c, y0=1480, col='#f4f9ff'):
    c.new_path(); c.move_to(-20, y0)
    for x in range(-20, 1120, 40): c.line_to(x, y0 + 16*math.sin(x/90))
    c.line_to(1100, 1940); c.line_to(-20, 1940); c.close_path()
    c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    c.rectangle(-20, y0 + 120, 1140, 900); c.set_source_rgba(*hexc('#cfe2f5')[:3], 0.6); c.fill()

def pine(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-18, -60, 36, 60); c.set_source_rgb(*hexc('#6a3b2a')[:3]); c.fill()
    for k in range(3):
        yy = -60 - k*95; w = 130 - k*30
        c.new_path(); c.move_to(-w, yy); c.line_to(0, yy - 150); c.line_to(w, yy); c.close_path()
        c.set_source_rgb(*hexc('#2f8f5a')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
        c.new_path(); c.move_to(-w*0.45, yy - 80); c.line_to(0, yy - 150); c.line_to(w*0.45, yy - 80); c.close_path()
        c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()

def scarf(c, x, y, s=1.0, t=0.0):
    """red scarf drawn over Kiko's neck (x,y = neck point)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-95, -20); c.curve_to(-40, 25, 40, 25, 95, -20); c.line_to(95, 25); c.curve_to(40, 70, -40, 70, -95, 25); c.close_path()
    c.set_source_rgb(*hexc('#ff3d4f')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    sw = 10*math.sin(t*5)
    c.new_path(); c.move_to(40, 40); c.line_to(95 + sw, 190); c.line_to(40 + sw, 200); c.line_to(5, 50); c.close_path()
    c.set_source_rgb(*hexc('#e02a3c')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    c.restore()

def shiver_kiko(K, T, t, x, y, s, emo='worried', gest='hands_head', look=(0.3, -0.4), bury=0.0):
    jx = 7*math.sin(t*55)
    K.kiko(T, t, **pose(emo, gest, x=x + jx, y=y, s=s, look=look, blink=False))
    scarf(T.c, x + jx - 10*s, y - 400*s, s*1.05, t)
    if bury > 0:                                           # snow pile rising up the body
        c = T.c; top = y - 380*s*bury
        c.new_path(); c.move_to(x - 260*s, y + 40)
        c.curve_to(x - 230*s, top + 60*s, x - 120*s, top, x, top)
        c.curve_to(x + 120*s, top, x + 230*s, top + 60*s, x + 260*s, y + 40); c.close_path()
        c.set_source_rgb(*hexc('#f7fcff')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
        for k in range(3):                                 # coal buttons
            by = top + 90*s + k*85*s
            if by < y - 20: c.arc(x + jx*0.2, by, 16*s, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    # snow on the head
    c = T.c; hy = y - 648*s
    c.save(); c.translate(x + jx, hy); c.scale(105*s, 30*s); c.arc(0, 0, 1, math.pi, 2*math.pi); c.restore()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()

def dist_panel(c, t, p, stamp_k=0.0, closer_k=0.0):
    c.save(); c.rectangle(30, PANEL_Y0, 1020, PANEL_Y1 - PANEL_Y0); c.set_source_rgba(0.05, 0.04, 0.14, 0.92); c.fill_preserve()
    c.set_source_rgb(*hexc(CYAN)[:3]); c.set_line_width(8); c.stroke(); c.restore()
    label(c, 'DISTANCE TO THE SUN', 540, 170, 54, CYAN, 0, 1.0)
    mi = 94.5 - (94.5 - 91.4)*p; km = 152.1 - (152.1 - 147.1)*p
    label(c, '%.1f MILLION MI' % mi, 540, 285, 92, GOLD_ if p >= 1 else '#ffffff', 0, 1.0 + (0.06*stamp_k if p >= 1 else 0))
    label(c, '= %.1f MILLION KM' % km, 540, 385, 52, '#ffffff', 0, 1.0, FONT, 9)
    if stamp_k > 0: label(c, 'CLOSEST ALL YEAR!', 540, 490, 66, GREEN, -0.03, back(stamp_k, 1.8))

def orbit_pos(a, cx=600, cy=1150, A=400, B=300, ex=150):
    return (cx + A*math.cos(a), cy + B*math.sin(a))

SUN_O = (450, 1150)          # sun off-centre (left focus, eccentricity exaggerated)

# ------------------------------------------------------------------ scenes
def snow_bg(K, T, t, sunr=40):
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#9fb8d8', '#e3ecf7')
    glow(c, 860, 720, 130, '#fff2c0', 0.6)
    c.arc(860, 720, sunr, 0, 2*math.pi); c.set_source_rgb(*hexc('#ffe27a')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    pine(c, 130, 1500, 1.0); pine(c, 980, 1480, 0.8)
    snow_ground(c)

def sh_cold(K, T, t, u):
    snow_bg(K, T, t)
    c = T.c
    shiver_kiko(K, T, t, 470, 1780, 0.95, emo='worried', gest='hands_head', look=(0.6, -0.6))
    snowfall(c, t)
    label(c, 'BRRR!', 230, 1000, 96, CYAN, -0.1, back((u - 0.2)/0.25, 1.8))
    label(c, 'SO FAR?', 860, 580, 70, '#ffffff', 0.05, back((u - 1.0)/0.25, 1.8))

R_ORB = [0.0, 0.0]           # orbit slide start / end
def sh_orbit(K, T, t, u):
    c = T.c; grad(c, '#0c0a2e', '#1b1050'); stars_bg(c, t)
    cx, cy, A, B = 550, 1170, 380, 320
    c.save(); c.translate(cx, cy); c.scale(A, B); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(5); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    sx, sy = cx - 130, cy
    t2 = K.S(2)
    zz = 1.0 + 0.08*ease(clamp((t - t2)/0.8))            # push in for the comparison beat
    c.save(); c.translate(cx, cy); c.scale(zz, zz); c.translate(-cx, -cy)
    sun(c, sx, sy, 95, t)
    label(c, 'JULY', cx + A - 40, cy - 100, 54, '#ffffff', 0, 1.0)
    label(c, 'JANUARY', cx - A + 30, cy - 120, 54, '#ffffff', 0, 1.0)
    p = ease(clamp((t - R_ORB[0])/(R_ORB[1] - R_ORB[0])))
    a = p*math.pi                                          # 0 (July, right) -> pi (January, left)
    n = max(2, int(40*p))
    pts = [(cx + A*math.cos(a*i/n), cy + B*math.sin(a*i/n)) for i in range(n + 1)]
    for i in range(1, len(pts)):
        k = i/len(pts)
        c.move_to(*pts[i - 1]); c.line_to(*pts[i]); c.set_source_rgba(*hexc(CYAN)[:3], 0.8*k); c.set_line_width(22*k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ex, ey = pts[-1]
    earth(c, ex, ey, 62, t, spin=t*0.5, cap=0.35*p)
    # distance line sun -> earth
    c.move_to(sx, sy); c.line_to(ex, ey); c.set_source_rgba(*hexc(GOLD_)[:3], 0.9); c.set_line_width(6); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
    ck2 = clamp((t - t2)/0.35)
    if ck2 > 0:                                            # ghost July Earth + both distances
        jx, jy = cx + A, cy
        c.move_to(sx, sy); c.line_to(jx, jy); c.set_source_rgba(1, 1, 1, 0.6*ck2); c.set_line_width(5); c.set_dash([10, 10]); c.stroke(); c.set_dash([])
        c.save(); c.arc(jx, jy, 62, 0, 2*math.pi); c.set_source_rgba(*hexc('#2f7fe0')[:3], 0.45*ck2); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 0.7*ck2); c.set_line_width(5); c.stroke(); c.restore()
        label(c, '94.5', (sx + jx)/2 + 40, cy + 55, 58, '#ffffff', 0, back(ck2, 1.6))
        label(c, '91.4', (sx + ex)/2 - 10, cy + 60, 58, GOLD_, 0, back(clamp((t - t2 - 0.3)/0.35), 1.6))
    c.restore()
    label(c, '(ORBIT STRETCHED TO SHOW IT)', 540, 1650, 48, '#cfc8ff', 0, 1.0, FONT, 8)
    stamp_k = clamp((t - R_ORB[1])/0.3)
    dist_panel(c, t, p, stamp_k)
    ck = clamp((t - K.at(2, 0.55))/0.3)
    if ck > 0: label(c, '3 MILLION MILES CLOSER!', 540, 1560, 66, PINK, -0.03, back(ck, 1.8))

def sh_snowman(K, T, t, u):
    snow_bg(K, T, t)
    c = T.c
    z = 1.0 + 0.06*u
    c.save(); c.translate(540, 1300); c.scale(z, z); c.translate(-540, -1300)
    shiver_kiko(K, T, t, 540, 1800, 0.95, emo='shock', gest='rest', look=(0.0, -0.5), bury=min(1.0, 0.35 + u*0.9))
    c.restore()
    snowfall(c, t, n=70, big=1.15)
    label(c, 'SNOWMAN?!', 540, 520, 120, '#ffffff', -0.04, back((u - 0.15)/0.25, 1.8))

TILT = 23.5
def sh_tilt(K, T, t, u):
    c = T.c; grad(c, '#0c0a2e', '#1b1050'); stars_bg(c, t, 7)
    sun(c, -40, 1120, 230, t)
    for k in range(7):                                     # sunlight arrows
        yy = 800 + k*100
        c.move_to(230, yy); c.line_to(360, yy); c.set_source_rgba(*hexc(GOLD_)[:3], 0.7); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ex, ey, r = 700, 1130, 290
    L = K.E(4) - K.S(4)
    tl = TILT*ease(clamp((u - 0.2)/(0.45*L)))
    a = math.radians(tl)
    c.save(); c.translate(ex, ey); c.rotate(a); c.translate(-ex, -ey)
    earth(c, ex, ey, r, t, spin=t*0.3, cap=0.3)
    c.restore()
    # night side (away from the Sun, on the right)
    c.save(); c.arc(ex, ey, r - 3, 0, 2*math.pi); c.clip()
    c.rectangle(ex, ey - r, r, 2*r); c.set_source_rgba(0.02, 0.02, 0.12, 0.62); c.fill(); c.restore()
    # axis
    dx, dy = math.sin(a), -math.cos(a)
    c.move_to(ex - dx*(r + 90), ey - dy*(r + 90)); c.line_to(ex + dx*(r + 110), ey + dy*(r + 110))
    c.set_source_rgb(1, 1, 1); c.set_line_width(9); c.stroke()
    label(c, 'N', ex + dx*(r + 160), ey + dy*(r + 160), 70, '#ffffff', 0, 1.0)
    # vertical reference + angle
    if tl > 1:
        c.move_to(ex, ey - r - 40); c.line_to(ex, ey - r - 220); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(5); c.set_dash([12, 10]); c.stroke(); c.set_dash([])
        label(c, '%.1f°' % tl, ex - 110, ey - r - 150, 64, GOLD_, 0, 1.0, FONT, 10)
    label(c, 'TILTED!', 540, 330, 120, '#ffffff', -0.03, back((u - 0.2)/0.25, 1.8))
    label(c, 'NORTH LEANS AWAY', 540, 480, 76, CYAN, 0.02, back((u - 0.55*L)/0.25, 1.8))
    label(c, 'YOU', ex - 120, ey - r*0.55, 54, PINK, 0, back((u - 0.7*L)/0.25, 1.6))

def sh_beam(K, T, t, u):
    c = T.c; grad(c, '#1b2a55', '#3b4f8a')
    L = K.E(5) - K.S(5)
    th = math.radians(62)*ease(clamp((u - 0.2)/(0.5*L)))   # beam angle from straight down
    gx, gy = 620, 1380                                     # patch centre on the ground
    c.rectangle(0, gy, W, H - gy); c.set_source_rgb(*hexc('#e8f1ff')[:3]); c.fill()
    c.move_to(0, gy); c.line_to(W, gy); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    D = 520; hw = 110                                      # lamp distance, beam half width
    lx, ly = gx - D*math.sin(th), gy - D*math.cos(th)
    half = hw/math.cos(th)                                  # patch half length on the ground
    bright = math.cos(th)
    c.new_path(); c.move_to(lx - hw*math.cos(th), ly + hw*math.sin(th)); c.line_to(lx + hw*math.cos(th), ly - hw*math.sin(th))
    c.line_to(gx + half, gy); c.line_to(gx - half, gy); c.close_path()
    c.set_source_rgba(1, 0.9, 0.35, 0.45*bright + 0.1); c.fill()
    c.save(); c.translate(gx, gy + 6); c.scale(half, 34); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
    c.set_source_rgba(1, 0.82, 0.2, 0.95*bright); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    # the 'sun lamp'
    c.save(); c.translate(lx, ly); c.rotate(-th)
    c.rectangle(-hw - 14, -120, 2*hw + 28, 120); c.set_source_rgb(*hexc('#ffb020')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    c.restore()
    sun(c, lx - 150*math.sin(th), ly - 150*math.cos(th) - 40, 60, t)
    # meter
    label(c, 'SUNLIGHT PER SPOT', 540, 190, 62, '#ffffff', 0, 1.0)
    c.rectangle(140, 260, 800, 80); c.set_source_rgba(0, 0, 0, 0.5); c.fill()
    c.rectangle(140, 260, 800*bright, 80); c.set_source_rgb(*hexc(GOLD_ if bright > 0.7 else CYAN)[:3]); c.fill()
    c.rectangle(140, 260, 800, 80); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    label(c, '%d%%' % int(round(100*bright)), 540, 302, 64, '#ffffff', 0, 1.0)
    label(c, 'STRAIGHT = SUMMER' if th < math.radians(25) else 'SLANT = WINTER', 540, 450, 76,
          GOLD_ if th < math.radians(25) else CYAN, -0.02, 1.0)
    label(c, 'SPREADS THIN!', 500, 1500, 80, PINK, 0.02, back((u - 0.6*L)/0.25, 1.8))
    label(c, '+ SHORT DAYS!', 500, 1625, 76, '#ffffff', -0.02, back((u - 0.82*L)/0.25, 1.8))
    K.kiko(T, t, **pose('confused', 'rest', x=950, y=1640, s=0.4, look=(-0.7, -0.6)))

def sh_split(K, T, t, u):
    c = T.c
    sp = 960
    # top: snowy north
    c.save(); c.rectangle(0, 0, W, sp); c.clip()
    c.translate(0, -560)
    snow_bg(K, T, t, sunr=28)
    shiver_kiko(K, T, t, 330, 1500, 0.72, emo='worried', gest='hands_head', look=(0.5, -0.5))
    c.translate(0, 560)
    snowfall(c, t, n=30, y1=sp + 40)
    label(c, 'NORTH: WINTER', 680, 160, 76, CYAN, -0.03, 1.0)
    c.restore()
    # bottom: sunny Australia beach
    c.save(); c.rectangle(0, sp, W, H - sp); c.clip()
    grad(c, '#5fc4ff', '#bfeaff')
    sun(c, 900, sp + 170, 85, t)
    c.rectangle(0, sp + 480, W, 200); c.set_source_rgb(*hexc('#2f8fd8')[:3]); c.fill()
    for k in range(5):
        wy = sp + 500 + k*36
        c.move_to(0, wy)
        for x in range(0, 1100, 40): c.line_to(x, wy + 8*math.sin(x/50 + t*3 + k))
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); c.stroke()
    c.rectangle(0, sp + 660, W, 400); c.set_source_rgb(*hexc('#f6d48a')[:3]); c.fill()
    c.move_to(0, sp + 660); c.line_to(W, sp + 660); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.nova(T, t, **pose('happy', 'wave', x=700, y=sp + 930, s=0.62, look=(-0.4, -0.2)))
    label(c, 'AUSTRALIA: SUMMER!', 450, sp + 185, 72, GOLD_, 0.03, back((u - 0.25)/0.25, 1.8))
    c.restore()
    c.move_to(0, sp); c.line_to(W, sp); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke()
    label(c, 'SAME DAY!', 540, sp, 84, '#ffffff', -0.02, back((u - 0.9)/0.25, 1.8))

# ------------------------------------------------------------------ punch
PUNCH_BG = ('#3a8fd8', '#0d1a40')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.5), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    sun(c, 230, 860, 170, t)
    c.move_to(400, 860); c.line_to(560, 830); c.set_source_rgba(*hexc(GOLD_)[:3], 0.9); c.set_line_width(8); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
    earth(c, 640, 820, 120, t, spin=0.4, cap=0.45)
    snowfall(c, t, n=36, y0=560, y1=1900)
    label(c, 'JANUARY 2-3', 640, 1010, 58, '#ffffff', 0, 1.0)

def shots(K):
    R_ORB[0] = K.at(1, 0.05); R_ORB[1] = K.at(1, 0.8)
    P = dict(sub="AND IT'S FREEZING!", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'CLOSEST TO SUN?!', **P)
    K.custom(1.25, sh_cold, sfx='swoop')
    K.custom(K.L(1), sh_orbit, sfx='swoop')
    K.sfx += [(R_ORB[0], 'whistle_down', 0.16), (R_ORB[1], 'chime', 0.2), (K.at(2, 0.55), 'pop2', 0.22)]
    for q in range(8): K.sfx += [(R_ORB[0] + q*(R_ORB[1] - R_ORB[0])/8, 'tick', 0.1)]
    K.custom(K.L(3), sh_snowman, sfx='fwump')
    K.sfx += [(K.L(3) + 0.3, 'boing', 0.18)]
    K.custom(K.L(4), sh_tilt, sfx='swoop')
    K.sfx += [(K.at(4, 0.55), 'pop', 0.2)]
    K.custom(K.L(5), sh_beam, sfx='swoop')
    K.sfx += [(K.at(5, 0.6), 'pop', 0.2), (K.at(5, 0.82), 'pop2', 0.2)]
    K.custom(K.L(6), sh_split, sfx='swoop')
    K.sfx += [(K.L(6) + 0.9, 'chime4', 0.2)]
    t_end = K.L(7); K.punch(t_end, 'CLOSEST TO SUN?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1160, 'MIND BLOWN!', '#ff4fa3', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1300, 'KNEW IT!', '#3a8fd8', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a8fd8', '#0d1a40', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    sun(c, 250, 880, 190, 0.3)
    earth(c, 700, 860, 130, 0.3, spin=0.4, cap=0.45)
    c.move_to(440, 880); c.line_to(570, 865); c.set_source_rgba(*hexc(GOLD_)[:3], 0.9); c.set_line_width(9); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
    shiver_kiko(K, T, 0.3, 640, 1880, 0.9, emo='shock', gest='hands_head', look=(-0.6, -0.5))
    snowfall(c, 0.3, n=40, y0=560, y1=1900, big=1.2)
    big_text(c, 'CLOSEST TO SUN', 540, 250, 140, hl=0, hl_col=GOLD_, max_w=1000)
    big_text(c, 'IN WINTER?!', 540, 430, 150, max_w=980)
    emoji_burst(c, 230, 1380, 150, 'TRUE!', '#ff3d4f', -0.08)
