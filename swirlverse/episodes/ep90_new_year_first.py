# SPINE: Earth spins, so ONE midnight line sweeps west across the planet, setting off New Year fireworks place by place:
# Kiritimati first, then Sydney +3 h, London +14 h, New York +19 h, American Samoa last at +25 h - New Year lasts more than a day.
"""EP90 - Who Gets New Year FIRST? (Short, FORMATS.md §4d LADDER, time-zone ladder + Samoa twist)
Mandatory K.punch frame 0 ('WHO'S FIRST?!' / 'NEW YEAR TAKES 25 HOURS!' + night Earth with a gold midnight line and
fireworks) and a seamless loop (loop=True).
Topic family: EARTH ROTATION / TIME ZONES (first time-zone topic). Different family from yesterday's last Short
(ep89 paper folding: math / exponential growth). Seasonal: published 5 days before New Year's Eve.
Experiment (one variable): ONE SWEEPING MIDNIGHT LINE. The midnight line stays at screen centre while the world strip
scrolls under it; a live '+N HOURS' counter and a hidden 5-row ladder fill as each stop's fireworks go off.
Gate score: curiosity 5, relatable 5, visual 4, fact certainty 5, freshness 3 = 22/25.
People wonder: 'which country celebrates New Year first / last' is a yearly top search; NatGeo, Gulf News, AOL and
others run the question every December. Fresh angle: the moving midnight line + live hour counter + Samoa's skipped day.
Facts (checked 2026-12-26):
- First land to reach the New Year: Kiritimati (Christmas Island) and the Line Islands of Kiribati, UTC+14
  (National Geographic; Gulf News 2024; Amusing Planet).
- Last inhabited places: Niue and American Samoa (National Geographic), UTC-11; uninhabited Baker and Howland
  Islands (UTC-12) end the day an hour later (National Geographic, Gulf News). Not named in the script.
- So the gap first -> last inhabited is 14 - (-11) = 25 hours (arithmetic; Amusing Planet: some places '26 hours behind'
  counting Baker/Howland). Sydney on 31 Dec is UTC+11 (summer time) -> +3 h; London UTC+0 -> +14 h;
  New York UTC-5 -> +19 h (arithmetic from standard offsets).
- Earth turns 360 degrees in 24 hours = 15 degrees per hour, about one time zone per hour (arithmetic).
- Kiribati moved the date line around itself in 1995 (NatGeo, Amusing Planet, EarthSky/Library of Congress).
- Samoa skipped Friday 30 December 2011, going from Thursday 29 straight to Saturday 31 (EarthSky; Al Jazeera 2011;
  Amusing Planet: UTC-11 -> UTC+13). Reason: trade with Australia and New Zealand (EarthSky)."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Who gets the New Year first?", cap="Who gets NEW YEAR FIRST?!", gap=0.35),
    dict(who=N, text="Earth spins, so midnight sweeps around the world, one time zone every hour.",
         cap="Earth SPINS: MIDNIGHT sweeps the world, 1 time zone an HOUR!", gap=0.3),
    dict(who=N, text="First stop: Kiritimati island, in Kiribati!", cap="FIRST: KIRITIMATI island, KIRIBATI!", gap=0.2),
    dict(who=N, text="Three hours later, Sydney. Then London, fourteen hours in.",
         cap="+3 HOURS: SYDNEY. +14 HOURS: LONDON!", gap=0.15),
    dict(who=N, text="New York waits nineteen hours!", cap="NEW YORK waits 19 HOURS!", gap=0.15),
    dict(who=N, text="And last: American Samoa, twenty five hours after the first!",
         cap="LAST: AMERICAN SAMOA, 25 HOURS later!", gap=0.35),
    dict(who=K_, text="Wait, New Year lasts more than a whole day?", cap="New Year lasts MORE than a DAY?!", gap=0.3),
    dict(who=N, text="Yep! And in twenty eleven, Samoa jumped the date line and skipped a whole day!",
         cap="YEP! In 2011, SAMOA skipped a WHOLE DAY!", gap=0.4),
    dict(who=K_, text="Would you party first, or party last?", cap="Party FIRST or party LAST?!", gap=2.2),
]
META = dict(
    id='ep90_new_year_first', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Who Gets New Year FIRST? \U0001F300 #Swirlverse",
    description=("Who celebrates New Year FIRST, and who is LAST? \U0001F386 Earth spins 15° an hour, so midnight sweeps west around the world, one time zone at a time:\n"
                 "• FIRST: Kiritimati (Christmas Island) in Kiribati, at UTC+14\n"
                 "• Sydney: 3 hours later\n"
                 "• London: 14 hours later\n"
                 "• New York: 19 hours later\n"
                 "• LAST places where people live: American Samoa and Niue, 25 hours after Kiritimati!\n"
                 "So New Year takes more than a whole day to get around the planet. And in 2011, Samoa moved to the other side of the date line and skipped Friday, December 30 completely!\n"
                 "Would you party first or last? \U0001F447 Send this to a friend in another time zone.\n\n"
                 "Sources: National Geographic, EarthSky, Al Jazeera, Gulf News.\n\n"
                 "#shorts #science #newyear #timezones #funfacts #swirlverse"),
    tags=['who celebrates new year first', 'first country to celebrate new year', 'last country to celebrate new year',
          'new year 2027', 'time zones explained', 'kiribati new year', 'international date line', 'samoa skipped a day',
          'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="who gets new year first / time-zone ladder (Kiritimati, Kiribati UTC+14 first - NatGeo, Gulf News, Amusing Planet; last inhabited Niue + American Samoa UTC-11 - NatGeo; first->last 25 h arithmetic (26 h incl. uninhabited Baker/Howland UTC-12 - NatGeo, Gulf News); Sydney +3, London +14, New York +19 h arithmetic; Earth 15 deg/h arithmetic; Samoa skipped Fri 30 Dec 2011 - EarthSky, Al Jazeera)",
    category='earth rotation / time zones',
    hook="K.punch \"WHO'S FIRST?!\" / 'NEW YEAR TAKES 25 HOURS!' + night Earth with a gold midnight line and fireworks -> spinning night Earth, land slides through the MIDNIGHT line and bursts into fireworks (15° = 1 HOUR) -> ONE world strip scrolling under a fixed MIDNIGHT line with a live +N HOURS counter and a hidden 5-row ladder: Kiritimati FIRST -> Sydney +3 -> London +14 -> New York +19 -> American Samoa LAST +25 -> 24-slot DAY ring overflows to 25 -> Samoa 2011 calendar: DEC 30 flies away, SKIPPED! -> punch frame with FIRST / LAST chips (loop=True)",
)
GOLD_, RED, GREEN, CYAN, PINK = '#ffd43b', '#ff3d4f', '#2f9e44', '#4fd8ff', '#ff4fa3'
FWC = ['#ff4fa3', '#ffd43b', '#4fd8ff', '#ff6b3d', '#a7ff4f', '#c77dff']
PX = 150                                   # px per hour on the world strip
STOPS = [(0, 'KIRITIMATI', 'island'), (3, 'SYDNEY', 'city'), (14, 'LONDON', 'city'), (19, 'NEW YORK', 'city'), (25, 'AM. SAMOA', 'island')]
LANDS = [(-0.2, 0.2, 'i'), (0.9, 1.3, 'i'), (2.0, 5.2, 'L'), (5.6, 13.0, 'L'), (13.3, 16.2, 'L'), (17.6, 22.6, 'L'), (23.8, 24.2, 'i'), (24.8, 25.2, 'i')]
KEYS = []                                  # (t, hours) keyframes for the sweep, filled in shots()
T_CROSS = [99.0]*5

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def stars(c, a, t=0.0):
    if a <= 0.01: return
    for i in range(60):
        x = (i*397.3) % 1080; y = (i*211.7) % 1150
        r = 2 + (i % 3)
        tw = 0.65 + 0.35*math.sin(t*2 + i)
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.75*a*tw); c.fill()

def fw(T, x, y, a, col, R=170, n=26):
    """simple firework burst; a = seconds since burst (a < 0: rising shell)"""
    if a < -0.6 or a > 1.8: return
    if a < 0:
        yy = y + 380*(-a/0.6)
        T.dot(x, yy, 7, '#ffe7b0'); T.glow(x, yy, 12, '#fff0c0', ((2.0, 0.25),)); return
    al = clamp(1 - (a - 1.0)/0.8)
    sp = 1 - math.exp(-3.5*a)
    if a < 0.15: T.glow(x, y, 90*(1 - a/0.15) + 25, '#ffffff', ((1.6, 0.25*al), (1.0, 0.5*al)))
    for k in range(n):
        ang = k*2*math.pi/n
        for tr in (0.0, 0.14):
            aa = max(0.0, a - tr); s2 = 1 - math.exp(-3.5*aa)
            px = x + math.cos(ang)*R*s2; py = y + math.sin(ang)*R*s2 + 45*aa*aa
            fa = al*(1 - tr*3)
            if tr == 0.0:
                T.glow(px, py, 11, col, ((2.2, 0.2*fa), (1.3, 0.5*fa))); T.dot(px, py, 5.5, mixc(col, '#ffffff', 0.7))
            else:
                T.glow(px, py, 6, col, ((1.0, 0.45*fa),))

def fw_frozen(T, x, y, col, R, a=0.55):
    fw(T, x, y, a, col, R)

def hours_at(t):
    h = KEYS[0][1]
    for j in range(1, len(KEYS)):
        (t0, h0), (t1, h1) = KEYS[j - 1], KEYS[j]
        if t >= t0: h = h0 + (h1 - h0)*ease((t - t0)/max(t1 - t0, 1e-3))
    return h

# ---------------------------------------------------------------- spinning night Earth
CONT = [(-100, 42, 28, 22), (-62, -12, 16, 26), (18, 6, 22, 38), (15, 50, 14, 10), (92, 45, 44, 22), (134, -25, 18, 11), (-157, 2, 3, 3), (172, -40, 5, 8)]
def earth(T, cx, cy, r, rot, t, line=True, fws=True):
    c = T.c
    T.shape(ellipse_pts(cx, cy, r, r, 60), '#173a7a', lw=9)
    c.save(); c.arc(cx, cy, r - 4, 0, 2*math.pi); c.clip()
    for (lon, lat, w, h) in CONT:
        pts = []; vis = False
        for k in range(28):
            a = k*2*math.pi/28
            lo = math.radians(lon + w*math.cos(a) + rot); la = math.radians(lat + h*math.sin(a))
            x = math.cos(la)*math.sin(lo); y = -math.sin(la); z = math.cos(la)*math.cos(lo)
            if z < 0:
                d = math.hypot(x, y) or 1; x, y = x/d, y/d
            else: vis = True
            pts.append((cx + r*x, cy + r*y))
        if vis:
            T.shape(pts, '#2d7a52', shadow='#1f5c3c', shade_dir=(1, 0.3), lw=6)
            lo = math.radians(lon + rot); la = math.radians(lat)
            z = math.cos(la)*math.cos(lo)
            if z > 0.2:
                x = cx + r*math.cos(la)*math.sin(lo); y = cy - r*math.sin(la)
                for q in range(5):
                    T.dot(x + (q*37 % 50) - 25, y + (q*23 % 30) - 15, 4, '#ffe08a')
                if fws and abs(x - cx) < r*0.55 and x > cx - 30:
                    a = ((x - cx + 30)/(r*0.55 + 30))*1.6
                    fw(T, x, y - 40, a - 0.1, FWC[int(lon) % 6], R=r*0.32, n=20)
    c.restore()
    g = cairo.RadialGradient(cx - r*0.3, cy - r*0.4, r*0.1, cx, cy, r*1.05)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.10); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.25)
    c.arc(cx, cy, r - 4, 0, 2*math.pi); c.set_source(g); c.fill()
    if line:
        c.save(); c.arc(cx, cy, r + 60, 0, 2*math.pi); c.clip()
        T.glow(cx, cy, 30, GOLD_, ((2.0, 0.12), (1.2, 0.25)), sy=r/30*1.1)
        c.rectangle(cx - 7, cy - r - 50, 14, 2*r + 100); c.set_source_rgb(*hexc(GOLD_)[:3]); c.fill(); c.restore()

def sh_globe(K, T, t, u):
    c = T.c
    grad(c, '#070720', '#2a1856'); stars(c, 1.0, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    rot = -40 + 24*u
    earth(T, 470, 1020, 390, rot, t)
    label(c, 'MIDNIGHT', 470, 560, 70, GOLD_, 0, 1.0)
    t1 = K.at(1, 0.55)
    if t > t1:
        k = back((t - t1)/0.25, 1.8)
        c.save(); c.translate(540, 360); c.scale(k, k)
        c.rectangle(-330, -70, 660, 140); c.set_source_rgba(0.06, 0.08, 0.2, 0.85); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); c.restore()
        label(c, '15° = 1 HOUR', 540, 360, 84, '#ffffff', 0, k)
    K.kiko(T, t, **pose('excited' if t > K.S(1) else 'confused', 'point' if t > K.S(1) else 'finger_up', x=900, y=1660, s=0.55, look=(-0.8, -0.4)))

# ---------------------------------------------------------------- world strip
def sx(hp, hl): return 540 + (hl - hp)*PX

def palm(T, x, base, s=1.0):
    T.stroke([(x, base), (x + 8*s, base - 60*s), (x + 4*s, base - 110*s)], lw=10*s, col='#8a5a2b')
    for a in (-2.6, -2.0, -1.1, -0.5):
        T.stroke([(x + 4*s, base - 110*s), (x + 4*s + 55*s*math.cos(a), base - 110*s + 40*s*math.sin(a) + 20*s)], lw=9*s, col='#2f9e44')

def skyline(T, x, base, seed):
    for k in range(5):
        w = 46 + (seed*7 + k*13) % 30; h = 70 + (seed*31 + k*47) % 110
        xx = x - 130 + k*54
        T.shape(rect(xx, base - h, w, h), '#3b3f6e', lw=4)
        for j in range(int(h/28)):
            if (j + k + seed) % 2 == 0: T.flat(rect(xx + 12, base - h + 12 + j*28, 12, 12), '#ffd98a', 0.85)

def strip(K, T, t, hl, show_board=True):
    c = T.c
    grad(c, '#070720', '#2a1856', 1200); stars(c, 1.0, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    SEA0 = 1180
    T.flat([(0, SEA0), (1080, SEA0), (1080, 1560), (0, 1560)], '#123a7a')
    for k in range(6):
        yy = SEA0 + 40 + k*60
        T.stroke([(xx, yy + 6*math.sin(xx/60 + t*2 + k)) for xx in range(-20, 1110, 60)], lw=4, col='#2356a8', alpha=0.6)
    # date line (dashed) just before the first stop
    xd = sx(-1.0, hl)
    if -60 < xd < 1140:
        c.save(); c.set_dash([24, 16]); c.set_line_width(6); c.set_source_rgba(1, 1, 1, 0.7); c.move_to(xd, 640); c.line_to(xd, 1540); c.stroke(); c.restore()
        label(c, 'DATE LINE', xd - 20, 1500, 48, '#ffffff', -1.5708, 1.0)
    for (a, b, kind) in LANDS:
        x0, x1 = sx(b, hl), sx(a, hl)
        if x1 < -100 or x0 > 1180: continue
        if kind == 'i':
            m = (x0 + x1)/2
            T.shape(ellipse_pts(m, SEA0 + 30, 75, 26, 24), '#f2d38a', lw=6)
        else:
            pts = [(x0, SEA0 + 70)]
            n = 9
            for k in range(n + 1):
                xx = x0 + (x1 - x0)*k/n; pts.append((xx, SEA0 - 10 - 18*math.sin(k*1.7 + a)))
            pts += [(x1, SEA0 + 70), (x1 - 30, SEA0 + 160), (x0 + 30, SEA0 + 170)]
            T.shape(pts, '#2d7a52', shadow='#1f5c3c', shade_dir=(0, 1), lw=7)
    for j, (hp, name, kind) in enumerate(STOPS):
        x = sx(hp, hl)
        if x < -250 or x > 1330: continue
        if kind == 'island': palm(T, x + 70, SEA0 + 25, 1.5)
        else: skyline(T, x, SEA0 - 5, j)
        passed = t >= T_CROSS[j]
        if passed:
            for q in range(3):
                ts = T_CROSS[j] + q*0.5
                if t < ts - 0.6: continue
                a = (t - ts) % 1.5 - 0.3
                fw(T, x + (q - 1)*120, 760 + 60*(q % 2), a, FWC[(j*3 + q) % 6], R=140)
    # the midnight line, fixed at the centre
    T.glow(540, 1000, 26, GOLD_, ((2.2, 0.10), (1.3, 0.22)), sy=22)
    c.rectangle(533, 600, 14, 960); c.set_source_rgb(*hexc(GOLD_)[:3]); c.fill()
    label(c, 'MIDNIGHT', 540, 590, 62, GOLD_, 0, 1.0)
    for j, (hp, name, kind) in enumerate(STOPS):
        x = sx(hp, hl)
        if -250 < x < 1330: label(c, name, x, SEA0 + 115, 58 if len(name) < 9 else 52, GOLD_ if t >= T_CROSS[j] else '#ffffff', 0, 1.0)
    # live counter + hidden ladder
    hh = int(math.floor(max(hl, 0) + 1e-6))
    c.save(); c.rectangle(25, 130, 470, 230); c.set_source_rgba(0.06, 0.08, 0.2, 0.85); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); c.restore()
    label(c, 'FIRST!' if hl < 0.5 else '+{} HOURS'.format(hh), 260, 210, 84, GOLD_ if hl < 24.9 else RED, 0, 1.0)
    last = None
    for j in range(5):
        if t >= T_CROSS[j]: last = STOPS[j][1]
    label(c, ('NEW YEAR: ' + last) if last and len(last) < 9 else (last or 'COUNTDOWN...'), 260, 305, 48, '#ffffff', 0, 1.0)
    if show_board:
        x0, y0, w = 515, 120, 545
        c.save(); c.rectangle(x0, y0, w, 74 + 58*5); c.set_source_rgba(0.06, 0.08, 0.2, 0.85); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); c.restore()
        label(c, 'NEW YEAR AT...', x0 + w/2, y0 + 40, 50, CYAN, 0, 1.0)
        for j, (hp, name, kind) in enumerate(STOPS):
            yy = y0 + 106 + 58*j
            on = t >= T_CROSS[j]
            label(c, name, x0 + 175, yy, 48, '#ffffff', 0, 1.0)
            v = ('1ST' if j == 0 else ('+{} H'.format(hp))) if on else '?'
            k = back((t - T_CROSS[j])/0.25, 1.8) if on else 1.0
            label(c, v, x0 + 450, yy, 52, (RED if j == 4 else GOLD_) if on else '#ffffff', 0, k)

def sh_strip(K, T, t, u):
    hl = hours_at(t)
    strip(K, T, t, hl)
    K.kiko(T, t, **pose('shock' if hl > 18 else 'excited', 'hands_head' if hl > 24 else 'arms_up', x=960, y=1650, s=0.5, look=(-0.8, -0.5)))

# ---------------------------------------------------------------- 25-hour ring
def sh_ring(K, T, t, u):
    c = T.c
    grad(c, '#1b1446', '#3a1f6e'); stars(c, 0.6, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    cx, cy, R, r0 = 520, 900, 300, 190
    t0, t1 = K.at(6, 0.0), K.at(6, 0.5)
    n = int(clamp((t - t0)/(t1 - t0))*24 + 1e-6)
    for k in range(24):
        a0 = -math.pi/2 + k*2*math.pi/24 + 0.02; a1 = a0 + 2*math.pi/24 - 0.04
        c.new_path(); c.arc(cx, cy, R, a0, a1); c.arc_negative(cx, cy, r0, a1, a0); c.close_path()
        c.set_source_rgb(*hexc(GOLD_ if k < n else '#3d3770')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    label(c, '{} H'.format(n), cx, cy - 10, 110, '#ffffff', 0, 1.0)
    label(c, '1 DAY', cx, cy + 80, 56, CYAN, 0, 1.0)
    if t > t1 + 0.1:
        k = back((t - t1 - 0.1)/0.3, 1.8)
        a0 = -math.pi/2 - 0.04; a1 = a0 + 2*math.pi/24
        c.save(); c.translate(cx, cy); c.scale(k, k)
        c.new_path(); c.arc(0, 0, R + 150, a0, a1); c.arc_negative(0, 0, R + 30, a1, a0); c.close_path()
        c.set_source_rgb(*hexc(RED)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke(); c.restore()
        label(c, '+1 MORE = 25 H!', 540, 360, 86, RED, -0.04, k)
    label(c, 'NEW YEAR = ?', 540, 225, 80, '#ffffff', 0, 1.0)
    K.kiko(T, t, **pose('shock' if t > t1 else 'confused', 'hands_head' if t > t1 else 'shrug', x=870, y=1660, s=0.6, look=(-0.8, -0.5)))

# ---------------------------------------------------------------- Samoa calendar
def page(T, x, y, day, wd, col, rot=0.0, a=1.0, cross=0.0):
    c = T.c
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    T.shape(rect(x - 140, y - 170, 280, 340), '#ffffff', alpha=a, lw=7)
    T.shape(rect(x - 140, y - 170, 280, 80), col, alpha=a, lw=7)
    label(c, 'DEC', x, y - 130, 52, '#ffffff', 0, a)
    label(c, str(day), x, y + 5, 130, '#2b2b44', 0, a, lw=0.1)
    label(c, wd, x, y + 115, 50, '#4b4b6a', 0, a, lw=0.1)
    if cross > 0:
        L = 150*cross
        T.stroke([(x - L, y - L), (x + L, y + L)], lw=22, col=RED, alpha=a); T.stroke([(x + L, y - L), (x - L, y + L)], lw=22, col=RED, alpha=a)
    c.restore()

def sh_cal(K, T, t, u):
    c = T.c
    grad(c, '#ff9ec7', '#ffd6a8')
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'SAMOA, 2011', 540, 240, 100, '#ffffff', -0.03, 1.0)
    tx = K.at(7, 0.55); tf = tx + 0.45
    page(T, 190, 800, 29, 'THU', '#4f7dff')
    if t < tf + 1.2:
        f = clamp((t - tf)/0.6)
        page(T, 540 + 300*f, 800 - 700*f*f, 30, 'FRI', '#ff3d4f', rot=0.9*f, a=1 - f, cross=clamp((t - tx)/0.25))
    xr = 890 - 350*ease((t - tf - 0.1)/0.5) + 0*u
    page(T, xr, 800, 31, 'SAT', '#2f9e44')
    if t > tf + 0.3:
        k = back((t - tf - 0.3)/0.25, 1.8)
        c.save(); c.translate(540, 1110); c.rotate(-0.08); c.scale(k, k)
        c.rectangle(-330, -85, 660, 170); c.set_source_rgba(1, 0.24, 0.3, 0.95); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); c.restore()
        label(c, 'SKIPPED!', 540, 1110, 110, '#ffffff', -0.08, k)
    K.kiko(T, t, **pose('shock' if t > tx else 'worried', 'hands_head' if t > tx else 'shrug', x=860, y=1680, s=0.55, look=(-0.8, -0.6)))

# ---------------------------------------------------------------- punch
PUNCH_BG = ('#3b2a9a', '#070720')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    stars(c, 0.8, 0)
    earth(T, 330, 1150, 270, 150, 0, line=True, fws=False)
    fw_frozen(T, 220, 720, PINK, 150)
    fw_frozen(T, 470, 640, GOLD_, 120, 0.7)
    fw_frozen(T, 150, 930, CYAN, 100, 0.8)
    label(c, 'MIDNIGHT', 330, 1460, 56, GOLD_, 0, 1.0)

def shots(K):
    KEYS[:] = [(K.L(2), -2.2), (K.at(2, 0.45), 0.0), (K.at(3, 0.02), 0.0), (K.at(3, 0.15), 3.0), (K.at(3, 0.38), 3.0), (K.at(3, 0.6), 14.0),
               (K.at(4, 0.0), 14.0), (K.at(4, 0.35), 19.0), (K.at(5, 0.05), 19.0), (K.at(5, 0.45), 25.0)]
    for j, (hp, _, _) in enumerate(STOPS):
        tt = K.L(2)
        while hours_at(tt) < hp - 0.02 and tt < K.TOTAL: tt += 0.01
        T_CROSS[j] = tt
    P = dict(sub='NEW YEAR TAKES 25 HOURS!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, "WHO'S FIRST?!", **P)
    K.custom(K.S(0) + 1.1, sh_globe, sfx='swoop')
    K.custom(K.L(2), sh_strip, sfx='swoop')
    K.custom(K.L(6), sh_ring, sfx='swoop')
    K.custom(K.at(7, 0.2), sh_cal, sfx='swoop')
    K.sfx += [(T_CROSS[j] + 0.02, 'pop2', 0.22) for j in range(5)]
    K.sfx += [(T_CROSS[j] + 0.25, 'chime4', 0.18 + 0.02*j) for j in range(5)]
    t0, t1 = K.at(6, 0.0), K.at(6, 0.5)
    K.sfx += [(t0 + (t1 - t0)*k/24, 'pop', 0.08) for k in range(0, 24, 3)]
    K.sfx += [(t1 + 0.1, 'chime', 0.22)]
    tx = K.at(7, 0.55)
    K.sfx += [(tx, 'pop', 0.22), (tx + 0.45, 'swoop', 0.16), (tx + 0.75, 'pop2', 0.26)]
    t_end = K.L(8); K.punch(t_end, "WHO'S FIRST?!", **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 790, 780, 'FIRST!', '#ff3d4f', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 790, 920, 'LAST!', '#4f7dff', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1100, '#3b2a9a', '#070720', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    stars(c, 0.7, 0)
    earth(T, 360, 1350, 330, 150, 0, line=True, fws=False)
    fw_frozen(T, 250, 860, PINK, 170)
    fw_frozen(T, 560, 760, GOLD_, 130, 0.7)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=830, y=1900, s=0.8, o=0.85, look=(-0.85, -0.6), blink=False))
    big_text(c, 'NEW YEAR', 540, 230, 170, max_w=980)
    big_text(c, '25 HOURS?!', 540, 420, 170, hl=0, hl_col=GOLD_, max_w=960)
    emoji_burst(c, 800, 1000, 120, 'FIRST?', '#ff3d4f', 0.08)
