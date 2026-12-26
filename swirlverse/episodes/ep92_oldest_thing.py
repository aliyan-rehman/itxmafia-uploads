# SPINE: Kiko puts ever-older things on the pedestal and each one's AGE BAR grows on the board (rock 4.0 -> crystal 4.4
# -> Earth 4.5 billion years), until a speck of meteorite stardust's bar smashes through the edge of the chart (7 billion),
# so the oldest thing on Earth turns out to be older than Earth AND the Sun: it was made by stars that died first.
"""EP92 - What's the OLDEST Thing on Earth? (Short, FORMATS.md §4d LADDER, deep-time age ladder + off-the-chart twist)
Mandatory K.punch frame 0 ('OLDEST THING?!' / 'OLDER THAN THE SUN!' + glowing stardust grain in a magnifier + small Sun)
and a seamless loop (loop=True).
Topic family: GEOLOGY / DEEP TIME + STARS (first rock / meteorite / age-of-matter topic). Different family from today's
earlier Shorts (ep90 time zones / Earth rotation, ep91 human body / nose) and from yesterday's (ep88 animals, ep89 math).
Experiment (one variable): OFF-THE-CHART BREAK. Ladder bars grow inside a fixed board scaled to 5 billion years; the last
bar smashes through the board frame and the screen edge instead of fitting in.
Gate score: curiosity 5, relatable 3, visual 4, fact certainty 4, freshness 4 = 20/25.
People wonder: 'oldest thing on earth' / 'oldest rock in the world' are evergreen searches; the 2020 Murchison stardust
study made world news (NBC, CBC, Space.com, Live Science, Smithsonian). Fresh angle: one age ladder that ends off the chart.
Facts (checked 2026-12-26):
- Oldest definitively dated rock: Acasta Gneiss, Northwest Territories, Canada, about 4 billion years (Live Science
  'dated to 4 billion years ago'; AMNH 3.96 billion). Nuvvuagittuq ages are debated, so not used.
- Oldest piece of Earth: a zircon crystal from the Jack Hills, Western Australia, 4.374 billion years +/- 6 million
  (NPR 2014; Smithsonian 2014: 'just 0.0157 inches long', discovered 2001). Rounded to 4.4 billion.
- Earth formed about 4.54 billion years ago (Live Science; Smithsonian) -> 'about four and a half billion'.
- The Sun formed about 4.6 billion years ago (Live Science; Smithsonian).
- Murchison meteorite fell 28 Sept 1969 near Murchison, Victoria, Australia (Live Science, Smithsonian, NASA Astrobiology).
  Its presolar silicon-carbide grains (2-30 micrometres) were dated by cosmic-ray exposure; the oldest is about 7 billion
  years old, ~3 billion years older than the Sun (Heck et al. 2020 PNAS via Smithsonian, Live Science, NBC, Space.com).
  'About 7' is used because the method has a large uncertainty (Smithsonian).
- The grains came from dying stars, before the Sun formed (NASA Astrobiology 'come from dying stars'; Live Science
  'belched into the universe by dying stars')."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What's the oldest thing on Earth?", cap="What's the OLDEST thing on EARTH?!", gap=0.35),
    dict(who=N, text="The oldest rock? About four billion years, in Canada.", cap="Oldest ROCK: about 4 BILLION years (Canada)", gap=0.25),
    dict(who=N, text="This tiny crystal from Australia? Four point four billion!", cap="Tiny CRYSTAL (Australia): 4.4 BILLION years!", gap=0.25),
    dict(who=N, text="Earth itself is about four and a half billion.", cap="EARTH itself: about 4.5 BILLION years", gap=0.3),
    dict(who=N, text="But a meteorite that fell in 1969 holds stardust. About seven billion years old!",
         cap="But a METEORITE (fell 1969) holds STARDUST: about 7 BILLION years!", gap=0.2),
    dict(who=K_, text="Older than the Earth?!", cap="OLDER than EARTH?!", gap=0.2),
    dict(who=N, text="Older than the Sun! Dying stars made it before the Sun was born.",
         cap="Older than the SUN! Dying STARS made it before the Sun was born", gap=0.4),
    dict(who=K_, text="Would you hold the crystal, or the stardust?", cap="Hold the CRYSTAL or the STARDUST?!", gap=2.2),
]
META = dict(
    id='ep92_oldest_thing', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="What's the OLDEST Thing on Earth? \U0001F300 #Swirlverse",
    description=("What's the oldest thing you could ever hold? \U0001FAA8 The age ladder:\n"
                 "• Oldest rock: the Acasta Gneiss in Canada, about 4 billion years old\n"
                 "• Oldest piece of Earth: a tiny zircon crystal from Australia's Jack Hills, about 4.4 billion years\n"
                 "• Earth itself: about 4.5 billion years\n"
                 "• Stardust inside the Murchison meteorite (fell in Australia in 1969): about 7 billion years, older than Earth AND the Sun (4.6 billion)! It was made by stars that died before our Sun was born.\n"
                 "Would you hold the crystal or the stardust? \U0001F447 Send this to the oldest person you know \U0001F604\n\n"
                 "Sources: Live Science, Smithsonian Magazine, NPR, American Museum of Natural History, NASA Astrobiology (Heck et al. 2020, PNAS).\n\n"
                 "#shorts #science #space #geology #funfacts #swirlverse"),
    tags=['oldest thing on earth', 'oldest rock in the world', 'murchison meteorite', 'stardust', 'older than the sun',
          'zircon crystal', 'age of the earth', 'space facts', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="what's the oldest thing on earth / deep-time age ladder (oldest rock Acasta Gneiss ~4.0 bn - Live Science, AMNH 3.96; Jack Hills zircon 4.374 bn, 0.0157 in - NPR, Smithsonian; Earth ~4.54 bn, Sun ~4.6 bn - Live Science, Smithsonian; Murchison meteorite fell 1969 Australia, presolar SiC stardust ~7 bn, ~3 bn older than the Sun, from dying stars - Heck 2020 PNAS via Smithsonian, Live Science, NBC, Space.com, NASA Astrobiology)",
    category='geology / deep time + stars',
    hook="K.punch 'OLDEST THING?!' / 'OLDER THAN THE SUN!' + glowing stardust grain in a magnifier + small Sun -> museum pedestal + hidden 4-row HOW OLD? board scaled to 5 BILLION: gneiss rock (4.0) -> tiny zircon under a magnifier (4.4) -> Earth with a birthday candle (4.5) -> meteorite crashes onto the pedestal, magnifier finds glowing stardust, its bar SMASHES through the board edge (7 BILLION, OFF THE CHART!) -> red giant puffs out stardust long before the Sun lights up (SUN 4.6 line) -> punch frame with CRYSTAL / STARDUST chips (loop=True)",
)
GOLD_, RED, CYAN, PINK = '#ffd43b', '#ff3d4f', '#4fd8ff', '#ff6fb5'
ROWS = [('ROCK', 4.0, '4.0 B'), ('CRYSTAL', 4.4, '4.4 B'), ('EARTH', 4.5, '4.5 B'), ('STARDUST', 7.0, '7 B!')]
R_T = [0.0]*4            # reveal time of each rung
BRK = [0.0]              # off-the-chart break time
M_T = [0.0]              # meteorite lands
BX0, BY0, BW = 50, 110, 980
BAR0, BAR_MAX = 300, 560     # bar origin x, px for 5 billion

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def stars(c, a, t=0.0):
    if a <= 0.01: return
    for i in range(70):
        x = (i*397.3) % 1080; y = (i*211.7) % 1900
        r = 2 + (i % 3)
        tw = 0.6 + 0.4*math.sin(t*3 + i)
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.7*a*tw); c.fill()

def sparkle(c, x, y, r, col='#ffffff', a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    pts = []
    for k in range(8):
        ang = -math.pi/2 + k*math.pi/4
        rr = r if k % 2 == 0 else r*0.25
        pts.append((rr*math.cos(ang), rr*math.sin(ang)))
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
    c.set_source_rgba(*hexc(col)[:3], a); c.fill(); c.restore()

def glow(c, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rgb = hexc(col)[:3]
    g.add_color_stop_rgba(0, *rgb, 0.8*a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

# ------------------------------------------------------------------ props
def pedestal(T, x, base):
    T.shape(rect(x - 170, base - 40, 340, 40), '#c9b8e8', shadow='#9f8bc9', shade_dir=(1, 0), lw=7)
    T.shape(rect(x - 130, base, 260, 300), '#e9def9', shadow='#b9a6dc', shade_dir=(1, 0), lw=7)
    T.shape(rect(x - 170, base + 300, 340, 40), '#c9b8e8', shadow='#9f8bc9', shade_dir=(1, 0), lw=7)

def gneiss(T, x, y, s=1.0):
    pts = [(x - 150*s, y), (x - 160*s, y - 70*s), (x - 100*s, y - 140*s), (x - 10*s, y - 165*s), (x + 90*s, y - 140*s),
           (x + 160*s, y - 80*s), (x + 150*s, y)]
    T.shape(pts, '#8e8ea6', shadow='#6b6b84', shade_dir=(1, 0.3), lw=8)
    for k, col in enumerate(['#e9e9f2', '#4a4a60', '#e9e9f2', '#4a4a60']):
        yy = y - (30 + 30*k)*s
        T.stroke([(x - 140*s, yy + 10*s), (x - 70*s, yy - 12*s), (x, yy + 8*s), (x + 70*s, yy - 14*s), (x + 140*s, yy + 6*s)], lw=9*s, col=col)

def zircon(T, x, y, s=1.0, col='#ff8fb8'):
    """hexagonal-prism crystal with pointed ends (vertical)"""
    w, h, tip = 60*s, 150*s, 60*s
    T.shape([(x, y - h/2 - tip), (x + w, y - h/2), (x + w, y + h/2), (x, y + h/2 + tip), (x - w, y + h/2), (x - w, y - h/2)], col,
            shadow='#d6457c', shade_dir=(1, 0), shade_w=0.45, lw=max(3, 8*s))
    T.stroke([(x, y - h/2 - tip), (x, y + h/2 + tip)], lw=max(2, 5*s), col='#ffd6e6')

def earth_ball(T, c, x, y, r, t):
    T.shape(ellipse_pts(x, y, r, r, 40), '#3b8fe0', lw=8)
    for (ox, oy, rx, ry) in [(-0.35, -0.25, 0.32, 0.22), (0.3, 0.15, 0.35, 0.28), (-0.15, 0.45, 0.2, 0.14)]:
        T.shape(ellipse_pts(x + ox*r, y + oy*r, rx*r, ry*r, 20), '#43b85c', lw=5)

def candle(T, c, x, y, t, s=1.0):
    T.shape(rect(x - 18*s, y - 120*s, 36*s, 120*s), '#ff6fb5', lw=6)
    for k in range(3):
        T.stroke([(x - 18*s, y - (30 + 35*k)*s), (x + 18*s, y - (45 + 35*k)*s)], lw=6, col='#ffffff')
    fl = 1 + 0.12*math.sin(t*20)
    X, Y = T.xf((x, y - 150*s))
    glow(c, X, Y, 70*s*T.z, '#ffd43b', 0.7)
    T.shape([(x, y - 190*s*fl), (x + 18*s, y - 145*s), (x, y - 122*s), (x - 18*s, y - 145*s)], '#ffd43b', lw=5)

def meteorite(T, c, x, y, s=1.0, t=0.0, sparks=True):
    pts = [(x - 140*s, y), (x - 155*s, y - 60*s), (x - 90*s, y - 125*s), (x + 20*s, y - 140*s), (x + 120*s, y - 105*s),
           (x + 160*s, y - 40*s), (x + 135*s, y)]
    T.shape(pts, '#3a3346', shadow='#221d2b', shade_dir=(1, 0.3), lw=8)
    for (ox, oy, r) in [(-70, -60, 16), (40, -90, 12), (80, -35, 14), (-20, -25, 10)]:
        T.shape(ellipse_pts(x + ox*s, y + oy*s, r*s, r*0.8*s, 12), '#5a516a', lw=4)
    if sparks:
        for k, (ox, oy) in enumerate([(-100, -95), (-10, -70), (60, -120), (110, -60), (-45, -30)]):
            X, Y = T.xf((x + ox*s, y + oy*s))
            sparkle(c, X, Y, (16 + 6*math.sin(t*6 + k))*s*T.z, '#fff4b0', 1.0, 0.2*k)

def stardust_grain(T, c, x, y, s=1.0, t=0.0):
    X, Y = T.xf((x, y))
    glow(c, X, Y, 170*s*T.z, '#ffd43b', 0.9)
    T.shape([(x - 60*s, y - 10*s), (x - 30*s, y - 55*s), (x + 35*s, y - 50*s), (x + 65*s, y + 5*s), (x + 30*s, y + 50*s), (x - 40*s, y + 45*s)],
            '#fff0a0', shadow='#ffb02e', shade_dir=(1, 0.4), lw=max(3, 7*s))
    for k in range(5):
        a = t*1.5 + k*1.256
        sparkle(c, X + 110*s*T.z*math.cos(a), Y + 110*s*T.z*math.sin(a), 22*s*T.z, '#ffffff', 0.9, a)

def lens(T, c, x, y, r, inner, hx=None, hy=None):
    """magnifier: draws inner(c) clipped inside the lens (screen coords)"""
    hx = x + r*0.8 if hx is None else hx; hy = y + r*0.8 if hy is None else hy
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(hx, hy); c.line_to(hx + r*0.75, hy + r*0.75); c.set_source_rgb(*LINE); c.set_line_width(56); c.stroke()
    c.move_to(hx, hy); c.line_to(hx + r*0.75, hy + r*0.75); c.set_source_rgb(*hexc('#8a5a2b')[:3]); c.set_line_width(38); c.stroke()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(0.85, 0.95, 1.0); c.fill()
    c.save(); c.arc(x, y, r - 4, 0, 2*math.pi); c.clip(); inner(c); c.restore()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*LINE); c.set_line_width(26); c.stroke()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(*hexc('#c0c6d6')[:3]); c.set_line_width(12); c.stroke()
    c.arc(x - r*0.35, y - r*0.35, r*0.25, 3.4, 4.6); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(10); c.stroke()
    c.restore()

def sun(T, c, x, y, r, t, a=1.0):
    glow(c, x, y, r*2.2, '#ffd43b', 0.8*a)
    T.shape(ellipse_pts(x, y, r, r, 36), '#ffd43b', shadow='#ff9f1c', shade_dir=(1, 0.3), lw=8, alpha=a, screen=True)

# ------------------------------------------------------------------ the board
def board(c, t, sun_a=0.0):
    rows_h = 96
    h = 90 + rows_h*4 + 10
    c.save(); c.rectangle(BX0, BY0, BW, h); c.set_source_rgba(0.06, 0.05, 0.18, 0.88); c.fill(); c.restore()
    label(c, 'HOW OLD?  (BILLION YEARS)', BX0 + BW/2, BY0 + 50, 56, CYAN, 0, 1.0)
    brk = t >= BRK[0] > 0
    for j, (name, age, val) in enumerate(ROWS):
        yy = BY0 + 140 + rows_h*j
        on = t >= R_T[j] > 0
        u = ease((t - R_T[j])/0.7) if on else 0.0
        label(c, name if on else '?', BX0 + 130, yy, 54 if len(name) < 8 else 48, GOLD_ if on else '#ffffff', 0, 1.0)
        # empty track
        c.save(); c.rectangle(BAR0, yy - 26, BAR_MAX, 52); c.set_source_rgba(1, 1, 1, 0.12); c.fill(); c.restore()
        if on:
            if j < 3:
                L = BAR_MAX*age/5.0*u
            else:
                full = 1180 - BAR0           # past the screen edge
                L = min(BAR_MAX*age/5.0, full)*u
            col = (RED if j == 3 else '#ff9f1c' if j == 2 else '#c3a6ff' if j == 1 else '#b9bccc')
            c.save(); c.rectangle(BAR0, yy - 26, L, 52); c.set_source_rgba(*hexc(col)); c.fill_preserve()
            c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke(); c.restore()
            if j < 3:
                label(c, val, BAR0 + L + 82, yy, 50, '#ffffff', 0, back((t - R_T[j] - 0.5)/0.25, 1.8))
            else:
                label(c, val, 720, yy, 62, GOLD_, -0.04, back((t - R_T[j] - 0.6)/0.25, 1.8))
    # frame (broken on the right when the stardust bar smashes through)
    c.save(); c.set_source_rgb(1, 1, 1); c.set_line_width(7)
    if not brk:
        c.rectangle(BX0, BY0, BW, h); c.stroke()
    else:
        yb = BY0 + 140 + rows_h*3
        c.move_to(BX0 + BW, yb - 45); c.line_to(BX0 + BW, BY0); c.line_to(BX0, BY0); c.line_to(BX0, BY0 + h)
        c.line_to(BX0 + BW, BY0 + h); c.line_to(BX0 + BW, yb + 45); c.stroke()
        # flying frame shards
        u = t - BRK[0]
        for k in range(5):
            ang = -0.9 + 0.45*k
            d = 160*min(u, 1.2)
            sx = BX0 + BW + d*math.cos(ang) + 30; sy = yb + d*math.sin(ang)
            c.save(); c.translate(sx, sy); c.rotate(u*6 + k); c.rectangle(-18, -4, 36, 8); c.set_source_rgba(1, 1, 1, clamp(1.4 - u)); c.fill(); c.restore()
    c.restore()
    # 5-billion scale end
    if sun_a > 0.01:
        xs = BAR0 + BAR_MAX*4.6/5.0
        c.save(); c.set_dash([16, 10]); c.set_line_width(7); c.set_source_rgba(1, 0.83, 0.23, sun_a)
        c.move_to(xs, BY0 + 85); c.line_to(xs, BY0 + h + 50); c.stroke(); c.restore()
        label(c, 'SUN 4.6', xs, BY0 + h + 80, 52, GOLD_, 0, sun_a)
    if brk and t < BRK[0] + 2.3:
        k = back((t - BRK[0])/0.25, 1.8)*clamp((BRK[0] + 2.3 - t)/0.2)
        c.save(); c.translate(540, 680); c.rotate(-0.07); c.scale(k, k)
        c.rectangle(-360, -70, 720, 140); c.set_source_rgba(1, 0.24, 0.3, 0.95); c.fill_preserve()
        c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke(); c.restore()
        label(c, 'OFF THE CHART!', 540, 680, 76, '#ffffff', -0.07, k)

# ------------------------------------------------------------------ main museum shot
PX, PB = 400, 1290        # pedestal x, top

def museum_bg(T, t):
    c = T.c
    grad(c, '#1b1450', '#3a1f6a')
    stars(c, 0.5, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.shape([(-40, 1500), (1120, 1500), (1120, 1940), (-40, 1940)], '#2a2050', lw=8)
    c.save(); c.set_source_rgba(1, 1, 1, 0.06)
    c.move_to(PX - 260, 620); c.line_to(PX + 260, 620); c.line_to(PX + 420, 1540); c.line_to(PX - 420, 1540); c.close_path(); c.fill(); c.restore()

def stage(K, T, t):
    """pedestal + current object; camera may push in per rung"""
    c = T.c
    rung = -1
    for j in range(4):
        if t >= (M_T[0] if j == 3 else R_T[j]) - 0.35: rung = j
    pedestal(T, PX, PB)
    if rung == -1:
        label(c, '?', PX, PB - 150, 200, '#ffffff', 0.05, 1.0 + 0.05*math.sin(t*5))
    elif rung == 0:
        k = back((t - R_T[0] + 0.35)/0.35, 1.6)
        gneiss(T, PX, PB, 1.5*k)
        label(c, 'CANADA', PX, PB - 330, 64, CYAN, -0.04, k)
    elif rung == 1:
        zircon(T, PX, PB - 12, 0.12)
        k = back((t - R_T[1] + 0.35)/0.35, 1.6)
        X, Y = T.xf((PX, PB - 260))
        def inner(cc):
            cc.set_source_rgb(0.86, 0.94, 1.0); cc.paint()
            T2 = Toon(cc, t, cam=(540, 960, 1.0)); zircon(T2, X, Y, 1.0)
        lens(T, c, X, Y, 190*k*T.z, inner)
        label(c, 'TINY!', X + 260*T.z, Y - 160*T.z, 70, GOLD_, 0.06, k)
        label(c, 'AUSTRALIA', X, Y + 260*T.z, 54, CYAN, -0.03, k)
    elif rung == 2:
        k = back((t - R_T[2] + 0.35)/0.35, 1.6)
        earth_ball(T, c, PX, PB - 175*k, 175*k, t)
        candle(T, c, PX, PB - 350*k, t, 1.0*k)
    else:
        u = t - (M_T[0] - 0.35)
        if u < 0.6:              # crash in from the top right
            v = ease(u/0.6)
            mx, my = PX + 700*(1 - v), PB - 900*(1 - v)
            for i in range(6):
                X, Y = T.xf((mx + 70*i, my - 90*i))
                glow(c, X, Y, (110 - 14*i)*T.z, '#ff9f1c', 0.8)
            meteorite(T, c, mx, my, 1.2, t, False)
        else:
            meteorite(T, c, PX, PB, 1.5, t, True)
            label(c, 'FELL IN 1969', PX, PB - 300, 64, CYAN, -0.03, back((u - 0.6)/0.25, 1.8))
            if u > 0.6 and u < 0.75:
                flash(c, t, M_T[0] - 0.35 + 0.6, 0.15, 0.5)

def sh_museum(K, T, t, u):
    c = T.c
    museum_bg(T, t)
    # gentle per-rung push-in so each rung is a new framing
    z = 1.0
    for j in range(4):
        if t >= R_T[j] - 0.35: z = 1.0 + 0.04*((j % 2) + 1)*ease((t - R_T[j] + 0.35)/1.2)
    T.cx, T.cy, T.z = 540 - 60*(z - 1)*10, 1100, z
    stage(K, T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    emo = 'shock' if t >= BRK[0] > 0 else ('excited' if t >= R_T[0] else 'confused')
    gest = 'hands_head' if t >= BRK[0] > 0 else ('point' if t >= R_T[0] else 'shrug')
    K.kiko(T, t, **pose(emo, gest, x=880, y=1700, s=0.85, look=(-0.8, -0.2)))
    board(c, t)

def sh_dust(K, T, t, u):
    """zoom into the meteorite: magnifier finds a glowing stardust grain"""
    c = T.c
    museum_bg(T, t)
    T.cx, T.cy, T.z = PX, PB - 60, 1.9
    pedestal(T, PX, PB)
    meteorite(T, c, PX, PB, 1.0, t, True)
    T.cx, T.cy, T.z = 540, 960, 1.0
    k = back(u/0.35, 1.6)
    X, Y = 470, 1170
    def inner(cc):
        cc.set_source_rgb(0.10, 0.08, 0.20); cc.paint()
        stars(cc, 0.6, t)
        T2 = Toon(cc, t, cam=(540, 960, 1.0)); stardust_grain(T2, cc, X, Y, 1.3, t)
    lens(T, c, X, Y, 260*k, inner)
    label(c, 'STARDUST!', X, Y - 330, 92, GOLD_, -0.04, back((u - 0.2)/0.25, 1.8))
    board(c, t)

def red_giant(T, c, x, y, r, t, a=1.0):
    glow(c, x, y, r*1.8, '#ff5a3c', 0.7*a)
    T.shape(ellipse_pts(x, y, r*(1 + 0.03*math.sin(t*4)), r*(1 + 0.03*math.sin(t*4)), 40), '#ff6a3d', shadow='#d6402a', shade_dir=(1, 0.3), lw=8, alpha=a, screen=True)

def sh_stars(K, T, t, u):
    """long before the Sun: a dying star puffs out dust; the grains drift; much later the Sun lights up"""
    c = T.c
    grad(c, '#05061a', '#1a0f3a')
    stars(c, 0.9, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    t_sun = K.at(6, 0.0)
    gx, gy = 250, 1050
    ga = clamp(1.0 - (t - t_sun - 1.6)/0.6)
    red_giant(T, c, gx, gy, 150, t, ga)
    if ga > 0.05: label(c, 'DYING STAR', gx, gy + 230, 56, '#ff9f7a', 0, ga)
    # dust puffs drifting right
    for i in range(26):
        ph = (u*0.45 + i/26.0) % 1.0
        ang = -0.5 + (i*0.37 % 1.0)*1.0
        d = 170 + 620*ph
        x = gx + d*math.cos(ang); y = gy + d*math.sin(ang)*0.8
        sparkle(c, x, y, 14 + 8*(i % 3), '#fff0a0', clamp(1.2 - ph)*0.95, i)
    sa = ease((t - t_sun - 1.2)/0.8)
    sx, sy = 790, 1080
    if sa > 0.01:
        sun(T, c, sx, sy, 120*sa, t, sa)
        label(c, 'THE SUN', sx, sy + 200, 60, GOLD_, 0, sa)
        label(c, '(LATER!)', sx, sy + 265, 44, '#ffffff', 0, sa)
    board(c, t, sun_a=sa)

PUNCH_BG = ('#3a1f8a', '#05081c')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    stars(c, 0.8, t)
    sun(T, c, 860, 640, 80, t, 1.0)
    label(c, 'SUN', 860, 760, 46, '#ffffff', 0, 1.0)
    X, Y = 380, 950
    def inner(cc):
        cc.set_source_rgb(0.10, 0.08, 0.20); cc.paint()
        stars(cc, 0.6, t)
        T2 = Toon(cc, t, cam=(540, 960, 1.0)); stardust_grain(T2, cc, X, Y, 1.25, t)
    lens(T, c, X, Y, 250, inner)

def shots(K):
    R_T[0] = K.at(1, 0.45); R_T[1] = K.at(2, 0.25); R_T[2] = K.at(3, 0.35); R_T[3] = K.at(4, 0.6); M_T[0] = K.at(4, 0.08)
    BRK[0] = R_T[3] + 0.5
    P = dict(sub='OLDER THAN THE SUN!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'OLDEST THING?!', **P)
    K.custom(K.S(0) + 1.1, sh_museum, sfx='swoop')
    K.custom(K.at(4, 0.42), sh_dust, sfx='swoop')
    K.custom(K.L(5), sh_museum, sfx=None)
    K.custom(K.L(6), sh_stars, sfx='swoop')
    for j in range(4):
        K.sfx += [((M_T[0] if j == 3 else R_T[j]) - 0.3, 'pop', 0.2), (R_T[j] + 0.55, 'chime4' if j == 3 else 'chime', 0.18 + 0.02*j)]
    K.sfx += [(M_T[0] - 0.35 + 0.6, 'fwump', 0.3), (BRK[0], 'pop2', 0.3), (BRK[0] + 0.05, 'whistle_up', 0.2)]
    K.sfx += [(K.at(6, 0.0) + 1.2, 'chime', 0.2)]
    t_end = K.L(7); K.punch(t_end, 'OLDEST THING?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1300, 'CRYSTAL!', '#ff4fa3', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1450, 'STARDUST!', '#3a8fd8', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a1f8a', '#05081c', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    stars(c, 0.7)
    sun(T, c, 880, 820, 95, 0.3, 1.0)
    label(c, 'SUN', 880, 960, 52, '#ffffff', 0, 1.0)
    X, Y = 390, 1130
    def inner(cc):
        cc.set_source_rgb(0.10, 0.08, 0.20); cc.paint()
        stars(cc, 0.6)
        T2 = Toon(cc, 0.3, cam=(540, 960, 1.0)); stardust_grain(T2, cc, X, Y, 1.3, 0.3)
    lens(T, c, X, Y, 270, inner)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=820, y=1920, s=0.78, o=0.85, look=(-0.85, -0.6), blink=False))
    big_text(c, 'OLDER THAN', 540, 240, 160, max_w=980)
    big_text(c, 'THE SUN?!', 540, 430, 180, hl=1, hl_col=GOLD_, max_w=960)
    emoji_burst(c, 230, 700, 110, '7 BILLION!', '#ff3d4f', -0.08)
