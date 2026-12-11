# SPINE: the evening dark comes earliest on Dec 7 (4:28 PM), then sunsets creep LATER while the days keep shrinking to
# Dec 21, because in December each sun-day is ~30 s longer than 24 h, so the whole daylight window slides later on the
# clock, which also pushes the darkest mornings into January.
"""EP53 - Why Do Sunsets Get LATER Before the Shortest Day? (Short, WHY format, 15th WHY)
Format: WHY (everyday sky mystery). Mandatory K.punch frame-0 hook ('LATER SUNSETS?!' / 'BEFORE THE SHORTEST DAY!' + city
skyline with a setting sun and a 4:28 -> 4:32 clock, all visible at 0.0 s) and a seamless loop. No portal.
Topic family: sky / calendar astronomy (Earth's orbit + clock time). Today's earlier Shorts were ocean animals (deepest
divers) and electricity / winter physics (static shock), and today's long was animal sleep, so this is a different family.
Timely: viewers are living it right now (earliest NYC sunset was Dec 7-8; solstice Dec 21). US prime-time audience (US 48%).
Experiment (one variable): LIVE-DATA HERO. One animated 'daylight window' bar on a 6 AM-6 PM clock strip, driven by a real
NOAA sunrise/sunset formula for New York while a calendar flips Dec 1 -> Dec 21 -> Jan 4: the viewer watches the bar shrink
and slide right. Compare % viewed and likes/views with Static shock (split A/B) / Popcorn (stopwatch) / Ears pop.
Gate score: curiosity 5 ('I never knew that!'), relatable 5 (everyone sees the 4:30 PM dark), visual 4 (sliding daylight
bar, sun-noon drift, orbit), fact certainty 5 (USNO + EarthSky + Scientific American + timeanddate + sunrise-sunset.org),
freshness 3 (local-news explainer topic, few Shorts; our sliding-window animation) = 22/25.
Facts (checked, 2+ sources each):
- Earliest sunset is NOT on the solstice: around 40 N it is about Dec 7-8 - USNO ('around December 8'; effect 'about two
  weeks from the solstice'), EarthSky 2026 ('the earliest sunsets of the year occur around December 7-8'), timeanddate.
- New York 2026: earliest sunset 4:28 PM on Dec 7-8 (sunrise-sunset.org NYC Dec 2026: 4:28:26 pm; timeanddate 2024: Dec 7,
  4:28 pm); Dec 21 2026 sunset 4:31:49 pm -> '4:32'; Dec 21 day length 9 h 15 min (shortest day) - sunrise-sunset.org.
- Why: in December the solar day is ~30 s longer than 24 h - EarthSky ('half a minute longer than 24 hours'), Scientific
  American ('about 30 seconds or so'), USNO ('delayed from one day to the next by up to a half minute'). Cause: Earth's tilt
  + elliptical orbit (closest to the Sun / fastest in early January) - USNO, timeanddate, EarthSky, SciAm.
- Solar noon in NYC: Dec 7 11:47:34 -> '11:48', Dec 21 11:54:12 -> '11:54' (sunrise-sunset.org).
- Latest sunrise in early January (~7:20 AM in NYC): timeanddate (Jan 3-4 2025, 7:20 am), USNO / SciAm (about Jan 5),
  EarthSky ('the latest sunrises come in early January'). Our NOAA-formula check for 2027: 7:20 AM Jan 3-5.
- (Northern mid-latitudes; New York used as the example and named on screen.)
Sources: US Naval Observatory, EarthSky, Scientific American, timeanddate.com, sunrise-sunset.org.
No real people, no brands: generic skyline, our own drawings."""
import math, datetime
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Sunsets are getting later already? The shortest day isn't till the twenty-first!",
         cap="Sunsets getting LATER already?! The SHORTEST day isn't till DEC 21!", gap=0.1),
    dict(who=N, text="Yep! In New York, the earliest sunset was December seventh: four twenty-eight.",
         cap="YEP! In New York, the EARLIEST sunset was DEC 7, at 4:28 PM.", gap=0.1),
    dict(who=N, text="By the twenty-first: four thirty-two. Later! Yet it's the shortest day.",
         cap="By DEC 21: 4:32. LATER! Yet it's the SHORTEST day.", gap=0.1),
    dict(who=K_, text="How?!", cap="HOW?!", gap=0.1),
    dict(who=N, text="In December, one sun-day lasts about thirty seconds over twenty-four hours, so the sun's noon slides later on our clocks.",
         cap="In December, one SUN-DAY lasts ~30 SECONDS over 24 hours, so the sun's NOON slides LATER on our clocks.", gap=0.1),
    dict(who=N, text="That's Earth's tilt, plus its faster orbit near the sun. So daylight slides later, and the darkest mornings come in January!",
         cap="That's Earth's TILT, plus its FASTER orbit near the sun. So daylight SLIDES later, and the DARKEST mornings come in JANUARY!", gap=0.12),
    dict(who=K_, text="So what's worse: dark mornings, or dark evenings?",
         cap="So what's WORSE: dark MORNINGS, or dark EVENINGS? Comment below!", gap=1.3),
]
META = dict(
    id='ep53_later_sunsets', loop=True, our_set='street', par_set='street', our_palette=OUR, par_palette=PAR,
    title="Why Do Sunsets Get LATER Before the Shortest Day? \U0001F300 #Swirlverse",
    description=("Why do sunsets start getting later BEFORE the shortest day of the year? \U0001F305 In New York, the "
                 "earliest sunset of 2026 was on December 7 at 4:28 PM. By the winter solstice on December 21 (the "
                 "shortest day, about 9 hours 15 minutes of daylight), sunset is already at 4:32 PM.\n"
                 "The reason: in December, one solar day (noon to noon) lasts about 30 seconds longer than 24 hours, "
                 "because of Earth's tilt and because Earth moves faster in its orbit as it nears the Sun in early "
                 "January. So the sun's noon slides later on our clocks, the whole daylight window slides later, and the "
                 "latest sunrises (about 7:20 AM in New York) come in early January.\n"
                 "Dark mornings or dark evenings: which is worse? Comment below \U0001F447\n\n"
                 "Sources: US Naval Observatory; EarthSky; Scientific American; timeanddate.com; sunrise-sunset.org.\n\n"
                 "#shorts #science #wintersolstice #sunset #swirlverse"),
    tags=['why do sunsets get later before the shortest day', 'earliest sunset', 'winter solstice', 'shortest day of the year',
          'sunset times', 'latest sunrise', 'equation of time', 'solar noon', 'december sunset', 'astronomy facts',
          'science facts', 'science shorts', 'why facts', 'swirlverse', 'animation'],
    topic="why do sunsets get later before the shortest day / earliest sunset not on the solstice (NYC earliest sunset Dec 7-8 2026 4:28 PM, Dec 21 sunset 4:31:49 PM, day 9 h 15 min - sunrise-sunset.org, timeanddate; earliest sunset ~Dec 7-8 at 40 N - USNO, EarthSky; December solar day ~30 s longer than 24 h - EarthSky, SciAm, USNO; tilt + elliptical orbit, perihelion early January - USNO, timeanddate, SciAm; solar noon 11:48 -> 11:54; latest sunrise ~7:20 AM early January - timeanddate, USNO, SciAm)",
    category='sky / calendar astronomy',
    hook="K.punch LATER SUNSETS?! / BEFORE THE SHORTEST DAY! + skyline, setting sun and a 4:28 -> 4:32 clock at frame 0 -> dusk street: Kiko points at the low sun, DEC 21? -> DAYLIGHT WINDOW hero: a 6 AM-6 PM strip, NOAA-driven daylight bar shrinks and slides right while the calendar flips Dec 1 -> Dec 7 (EARLIEST 4:28 PM pin) -> Dec 21 (4:32 PM LATER! + SHORTEST 9 H 15 M) -> Kiko HOW?! -> spinning Earth: 1 SUN-DAY = 24 H + 30 SEC, noon sun slides 11:48 -> 11:54 -> orbit: tilted Earth speeds up near the Sun (FASTEST: JANUARY) -> window slides on to Jan 4: sunrise 7:20 AM DARKEST MORNINGS -> punch frame rebuilt with MORNINGS / EVENINGS chips (loop=True)",
)
DROPS = []

GOLD = '#ffd43b'
SUNC, SUNS = '#ffcf3a', '#ff9a1f'
NIGHT, NIGHT2 = '#0b1446', '#16235e'
DAYC = '#ffe066'
SKYLINE = '#2a1f4a'
DUSK = palette(OUR, sky=bands('#3b2a7a', '#ff9a4f'), sun=False)

# ------------------------------------------------------------------ real sun data (NOAA general solar position, New York)
def sun_times(d, lat=40.7128, lon=-74.0060, tz=-5):
    doy = d.timetuple().tm_yday
    g = 2*math.pi/365*(doy - 1)
    eqt = 229.18*(0.000075 + 0.001868*math.cos(g) - 0.032077*math.sin(g) - 0.014615*math.cos(2*g) - 0.040849*math.sin(2*g))
    dec = (0.006918 - 0.399912*math.cos(g) + 0.070257*math.sin(g) - 0.006758*math.cos(2*g) + 0.000907*math.sin(2*g)
           - 0.002697*math.cos(3*g) + 0.00148*math.sin(3*g))
    la = math.radians(lat)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833))/(math.cos(la)*math.cos(dec)) - math.tan(la)*math.tan(dec)))
    noon = 720 - 4*lon - eqt
    return (noon - 4*ha)/60 + tz, noon/60 + tz, (noon + 4*ha)/60 + tz

D0 = datetime.date(2026, 12, 1)
def day_at(n):
    """fractional day index n (0 = Dec 1) -> interpolated (rise, noon, set) in local hours"""
    a = int(math.floor(n)); f = n - a
    A = sun_times(D0 + datetime.timedelta(days=a)); B = sun_times(D0 + datetime.timedelta(days=a + 1))
    return tuple(A[i] + (B[i] - A[i])*f for i in range(3))
def date_txt(n):
    d = D0 + datetime.timedelta(days=int(round(n)))
    return ('DEC ' if d.month == 12 else 'JAN ') + str(d.day)

# sunset marker calibrated to the published NYC 2026 times (Dec 7 4:28:26 PM, Dec 21 4:31:49 PM; sunrise-sunset.org)
_S7, _S21 = sun_times(D0 + datetime.timedelta(days=6))[2], sun_times(D0 + datetime.timedelta(days=20))[2]
def sunset_cal(n):
    raw = day_at(n)[2]
    a7, a21 = (16 + 28.43/60) - _S7, (16 + 31.82/60) - _S21
    return raw + a7 + (a21 - a7)*(n - 6)/14.0

def gauge(T, x0, x1, y, h0, h1, h, title, col, txt=None, k=1.0):
    """zoomed clock gauge (h0..h1 hours) with a marker at hour h: makes a few minutes of drift visible"""
    c = T.c
    T.shape(rect(x0, y - 38, x1 - x0, 76), '#1a2a6c', lw=7)
    for m in range(int(h0*60), int(h1*60) + 1, 5):
        x = x0 + (m/60 - h0)/(h1 - h0)*(x1 - x0)
        T.stroke([(x, y + 40), (x, y + (62 if m % 10 == 0 else 52))], lw=5, col='#9aa6e0')
    x = x0 + (h - h0)/(h1 - h0)*(x1 - x0)
    T.shape([(x - 22, y - 70), (x + 22, y - 70), (x, y - 36)], col, lw=6)
    T.stroke([(x, y - 36), (x, y + 36)], lw=12, col=col)
    label(c, title, (x0 + x1)/2, y - 110, 54, col, 0.0, 1.0)
    if txt: clock_pill(c, (x0 + x1)/2, y + 130, txt, col, k, 72)

# ------------------------------------------------------------------ props
def sun_disc(T, x, y, r=70, glow=True):
    if glow: T.glow(x, y, r, '#fff1a8')
    T.shape(ellipse_pts(x, y, r, r), SUNC, shadow=SUNS, shade_dir=(1, 0.5), shade_w=0.3, lw=7)

def skyline(T, base=1250, col=SKYLINE, lit=True):
    blocks = ((-80, 230, 520), (150, 170, 380), (320, 210, 660), (530, 150, 450), (680, 240, 560), (920, 220, 400))
    for (x, w, h) in blocks:
        T.shape(rect(x, base - h, w, h), col, lw=7)
        if lit:
            for wy in range(base - h + 50, base - 60, 90):
                for wx in range(x + 30, x + w - 40, 70):
                    if (wx*7 + wy*3) % 5 < 3: T.flat(rect(wx, wy, 34, 44), '#ffd97a', alpha=0.9)
    T.shape(rect(-1500, base, 4100, 1400), '#1b1430', lw=7)

def clock_pill(c, x, y, txt, col='#ffffff', k=1.0, size=110, bg=(0.04, 0.05, 0.16, 0.88)):
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.select_font_face('Luckiest Guy'); c.set_font_size(size); e = c.text_extents(txt)
    w = e.x_advance + 80; h = size*1.25
    c.new_path(); c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(*bg); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke(); c.restore()
    label(c, txt, x, y, size*k, col, 0.0, 1.0)

def up_arrow(c, x, y, s=1.0, col='#3ddc84'):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -70); c.line_to(55, 0); c.line_to(22, 0); c.line_to(22, 70); c.line_to(-22, 70); c.line_to(-22, 0); c.line_to(-55, 0); c.close_path()
    c.set_source_rgba(*hexc(col)); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke(); c.restore()

# ------------------------------------------------------------------ the daylight-window strip (hero visual)
X0, X1, H0, H1 = 90, 990, 6.0, 18.0          # strip spans 6 AM .. 6 PM
def hx(h): return X0 + (h - H0)/(H1 - H0)*(X1 - X0)

def strip(T, t, n, y=980, show_noon=True):
    """daylight window for fractional day n since Dec 1: night | DAY | night, sun at solar noon"""
    c = T.c
    rise, noon, sset = day_at(n)
    T.shape(rect(X0, y - 90, X1 - X0, 180), '#1a2a6c', lw=8)
    T.shape(rect(hx(rise), y - 90, hx(sset) - hx(rise), 180), DAYC, shadow='#ffc93c', shade_dir=(0, 1), shade_w=0.25, lw=8)
    for h, txt in ((6, '6 AM'), (12, 'NOON'), (18, '6 PM')):
        x = hx(h); T.stroke([(x, y + 100), (x, y + 140)], lw=8, col='#ffffff')
        label(c, txt, min(max(x, 150), 930), y + 195, 52, '#ffffff', 0.0, 1.0)
    for h in (8, 10, 14, 16):
        x = hx(h); T.stroke([(x, y + 100), (x, y + 125)], lw=6, col='#9aa6e0')
    if show_noon:
        sun_disc(T, hx(noon), y - 170, 58)
        T.stroke([(hx(noon), y - 105), (hx(noon), y - 92)], lw=8, col='#ffffff')
    # moon icons on the night sides
    for mx in (X0 + 45, X1 - 45):
        T.shape(ellipse_pts(mx, y, 30, 30), '#e9ecff', lw=5)
        T.shape(ellipse_pts(mx + 14, y - 8, 26, 26), '#1a2a6c', lw=0, line=False)
    return rise, noon, sset

def calendar(c, x, y, txt, k=1.0):
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.new_path(); c.rectangle(-190, -110, 380, 220); c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    c.new_path(); c.rectangle(-190, -110, 380, 60); c.set_source_rgba(*hexc('#ff4f5a')); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke(); c.restore()
    label(c, txt, x, y + 30*k, 96*k, '#2a1f4a', 0.0, 1.0, lw=0)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#ff8a3d', '#2b0f3a')

def punch_hero(T, t, x, y, k):
    """punch hero: city skyline with a half-set sun and the clock 4:28 -> 4:32 (up arrow)"""
    sun_disc(T, 600, 720, 105*k)
    skyline(T, 1250)
    c = T.c
    clock_pill(c, 230, 980, '4:28', '#ffffff', 1.0, 92)
    clock_pill(c, 600, 980, '4:32', GOLD, 1.0, 92)
    label(c, '>', 415, 980, 86, '#ffffff', 0.0, 1.0)
    up_arrow(c, 820, 980, 0.9)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.4, -0.3), blink=False)

def sh_dusk(K, T, t, u):
    """dusk street: the sun sits low over the skyline, Kiko points at it, a sunset clock + calendar"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.04*u
    SETS['street'](T, DUSK, t)
    sun_disc(T, 760, 1120 + 10*u, 110)
    K.kiko(T, t, **pose('confused', 'point', x=330, y=1650, s=0.9, face=1, look=(0.6, -0.4)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SUNSETS LATER?!', 540, 270, 110, GOLD, -0.04, back((u - 0.1)/0.3, 1.6))
    calendar(T.c, 790, 560, 'DEC 21?', back((u - 1.8)/0.3, 1.6))

def sh_window(K, T, t, u, d1, d2):
    """HERO: the daylight window shrinks and slides right while the calendar flips Dec 1 -> 7 -> 21"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, NIGHT, NIGHT2)
    c = T.c
    if u < d1:  n = 6.0*ease(u/(0.8*d1))                      # Dec 1 -> Dec 7 during line 1
    else:       n = 6.0 + 14.0*ease((u - d1)/(0.75*d2))       # Dec 7 -> Dec 21 during line 2
    rise, noon, sset = strip(T, t, n)
    label(c, 'NEW YORK', 540, 250, 64, '#9fd4ff', 0.0, 1.0)
    calendar(c, 540, 450, date_txt(n), 1.0)
    sset = sunset_cal(n)
    gauge(T, 70, 500, 1370, 6 + 55/60, 7 + 25/60, rise, 'SUNRISE', '#9fd4ff')
    txt = None; k = 1.0
    if n >= 5.95:
        txt = '4:28 PM' if n < 6.5 else ('4:32 PM' if n >= 19.9 else None)
        k = back((u - 0.8*d1)/0.3, 1.6) if n < 6.5 else back((u - d1 - 0.75*d2)/0.3, 1.7)
    gauge(T, 580, 1010, 1370, 16 + 20/60, 16 + 40/60, sset, 'SUNSET', '#ff9a4f', txt, k)
    if 5.95 <= n < 6.5:
        label(c, 'EARLIEST SUNSET!', 540, 690, 84, '#ff9a4f', -0.03, k)
    if n >= 19.9:
        label(c, 'LATER!', 795, 1595, 66, '#3ddc84', 0.06, k)
        label(c, 'SHORTEST: 9 H 15 MIN', 540, 690, 70, GOLD, -0.02, k)

def sh_how(K, T, t, u):
    T.cx, T.cy, T.z = 520, 1180, 1.6
    SETS['street'](T, DUSK, t)
    K.kiko(T, t, **pose('shock', 'shrug', x=540, y=1720, s=0.95, face=1, look=(-0.2, -0.4)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HOW?!', 540, 330, 170, GOLD, -0.05, back(u/0.25, 1.8))

def earth(T, x, y, r, t, tilt=0.0, spin=1.0):
    T.shape(ellipse_pts(x, y, r, r), '#3d7bfd', shadow='#2a56c0', shade_dir=(1, 0.3), shade_w=0.35, lw=7)
    for i in range(3):                                   # continents slide across = spinning
        a = (t*spin*0.6 + i*0.33) % 1.0
        cx = x - r + 2*r*a; w = r*0.32*math.sin(math.pi*a)
        if w > 4: T.shape(ellipse_pts(cx, y + (i - 1)*r*0.42, w, r*0.2), '#47c2a0', lw=4)
    if tilt:
        dx, dy = math.sin(tilt)*r*1.45, math.cos(tilt)*r*1.45
        T.stroke([(x - dx, y + dy), (x + dx, y - dy)], lw=8, col='#ffffff')

def sh_noon(K, T, t, u, d):
    """1 SUN-DAY = 24 H + 30 SEC: Earth spins, the noon sun slides from 11:48 to 11:54 past the clock's 12"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, NIGHT, NIGHT2)
    c = T.c
    earth(T, 540, 560, 190, t, spin=2.0)
    label(c, '1 SUN-DAY =', 540, 230, 90, '#ffffff', -0.02, 1.0)
    label(c, '24 H + 30 SEC', 540, 860, 100, GOLD, 0.02, back((u - 0.6)/0.3, 1.7))
    # mini clock strip 11:30 .. 12:30
    f = ease((u - 0.45*d)/(0.45*d))
    y = 1220
    T.shape(rect(90, y - 60, 900, 120), '#1a2a6c', lw=8)
    def mx(m): return 90 + (m - 11*60 - 30)/60*900          # minutes of the day -> x
    x12 = mx(12*60); T.stroke([(x12, y - 80), (x12, y + 80)], lw=10, col='#ffffff')
    label(c, '12:00', x12, y + 135, 56, '#ffffff', 0.0, 1.0)
    m = (11*60 + 47.6) + 6.6*f
    sun_disc(T, mx(m), y, 50, glow=True)
    if u > 0.45*d:
        label(c, 'SUN NOON', 540, 1010, 64, '#ff9a4f', 0.0, 1.0)
        mr = int(round(m)); hh = mr//60; mm = mr % 60
        clock_pill(c, 300, 1430, '%d:%02d' % (hh, mm), GOLD, 1.0, 76)
        calendar(c, 790, 1430, date_txt(6 + 14*f), 0.7)
        if f > 0.95: label(c, 'LATER!', 760, 1290, 70, '#3ddc84', 0.05, back((u - 0.9*d)/0.25, 1.6))

def sh_orbit(K, T, t, u, d):
    """tilted Earth speeds along an elliptical orbit, fastest near the Sun (early January)"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    SETS['space'](T, OUR, t)
    T.flat(rect(-500, 1500, 2100, 1000), '#120a2e')
    c = T.c
    cx, cy, a, b = 540, 900, 400, 300
    sx = cx - 120                                         # Sun at a focus (exaggerated for clarity)
    pts = [(cx + a*math.cos(q), cy + b*math.sin(q)) for q in np.linspace(0, 2*math.pi, 90)]
    T.stroke(pts + [pts[0]], lw=6, col='#9fa8ff', alpha=0.7)
    sun_disc(T, sx, cy, 95)
    # Earth position: angle grows faster near the Sun side (q ~ pi): Kepler-ish speed-up
    q = math.pi*0.35 + 2.2*u + 0.9*math.sin(2.2*u)
    qq = q % (2*math.pi)
    ex, ey = cx + a*math.cos(qq), cy + b*math.sin(qq)
    earth(T, ex, ey, 60, t, tilt=0.41, spin=3.0)
    near = math.cos(qq) < -0.6
    label(c, 'TILT', 540, 300, 100, '#ffffff', -0.03, back((u - 0.2)/0.3, 1.6))
    label(c, 'CLOSEST = FASTEST', 540, 1370, 80, GOLD, 0.02, back((u - 1.0)/0.3, 1.6))
    label(c, 'EARLY JANUARY', 540, 1480, 64, '#ffffff', 0.0, back((u - 1.3)/0.3, 1.6))
    if near: label(c, 'ZOOM!', ex, ey - 120, 70, '#3ddc84', 0.08, 1.0)

def sh_slide(K, T, t, u, d):
    """the daylight window keeps sliding to Jan 4: latest sunrise 7:20 AM, DARKEST MORNINGS"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, NIGHT, NIGHT2)
    c = T.c
    n = 20.0 + 14.0*ease(u/(0.7*d))
    rise, noon, sset = strip(T, t, n)
    label(c, 'NEW YORK', 540, 250, 64, '#9fd4ff', 0.0, 1.0)
    calendar(c, 540, 450, date_txt(n), 1.0)
    k = back((u - 0.7*d)/0.3, 1.7) if n >= 33.9 else 1.0
    gauge(T, 70, 500, 1370, 6 + 55/60, 7 + 25/60, rise, 'SUNRISE', '#9fd4ff', '7:20 AM' if n >= 33.9 else None, k)
    gauge(T, 580, 1010, 1370, 16 + 20/60, 16 + 50/60, sset, 'SUNSET', '#ff9a4f')
    if n >= 33.9:
        label(c, 'DARKEST MORNINGS!', 540, 690, 80, '#9fd4ff', -0.03, k)

def shots(K):
    K.punch(0.0, 'LATER SUNSETS?!', sub='BEFORE THE SHORTEST DAY!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t1 = 1.2
    K.custom(t1, sh_dusk, sfx='swoop')
    d1 = K.L(2) - K.L(1); d2 = K.L(3) - K.L(2)
    K.custom(K.L(1), lambda KK, T, t, u: sh_window(KK, T, t, u, d1, d2), sfx='swoop')
    K.sfx += [(K.L(1) + 0.8*d1 + 0.05, 'pop2', 0.22), (K.L(2) + 0.75*d2 + 0.05, 'chime', 0.22)]
    K.custom(K.L(3), sh_how, sfx='pop2')
    d4 = K.L(5) - K.L(4)
    K.custom(K.L(4), lambda KK, T, t, u: sh_noon(KK, T, t, u, d4), sfx='whistle_up')
    t5b = K.at(5, 0.5) - 0.1
    d5a = t5b - K.L(5); d5b = K.L(6) - t5b
    K.custom(K.L(5), lambda KK, T, t, u: sh_orbit(KK, T, t, u, d5a), sfx='swoop')
    K.custom(t5b, lambda KK, T, t, u: sh_slide(KK, T, t, u, d5b), sfx='swoop')
    K.sfx += [(t5b + 0.7*d5b + 0.05, 'pop2', 0.22)]
    # LOOP ending: rebuild the punch frame, poll chips clear of Kiko (left), eases back to the exact frame-0 state
    t_end = K.L(6)
    K.punch(t_end, 'LATER SUNSETS?!', sub='BEFORE THE SHORTEST DAY!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 270, 1150, 'MORNINGS', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 270, 1290, 'EVENINGS', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'EARLIEST SUNSET / NOT DEC 21?!' + skyline + setting sun + 4:28 PM sticker (all shown in the video)"""
    burst(c, W, H, 540, 1150, '#ffb066', '#5a1f6a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    sun_disc(T, 605, 800, 135)
    skyline(T, 1380)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=780, y=1950, s=1.0, face=1))
    big_text(c, 'EARLIEST SUNSET', 540, 240, 120, max_w=1010)
    big_text(c, 'NOT DEC 21?!', 540, 420, 160, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 300, 760, 140, '4:28 PM', '#ff4f5a', -0.1)
