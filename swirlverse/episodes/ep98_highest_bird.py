# SPINE: Kiko's balloon climbs one altitude ruler past each bird's real record height (goose 23,900 ft in the
# Himalayan valleys -> whooper swans 27,000 ft -> just under Everest's 29,032 ft peak -> a Rüppell's vulture at
# 37,000 ft, where jets cruise), so the highest bird turns out to fly as high as a jet plane, thanks to special blood.
"""EP98 - Which Bird Flies the HIGHEST? (Short, FORMATS.md §4d LADDER, animals / birds + altitude)
Mandatory K.punch frame 0 ('37,000 FEET?!' / 'A BIRD UP HERE?!' + vulture + jet) and loop=True.
Topic family: ANIMALS / BIRDS + ALTITUDE (first bird-flight topic). Different family from yesterday's Shorts
ep95 (physics / heat) and ep96 (human body / eyes), and from ep97 in ready/ (space / motion).
Experiment (one variable): RISING CAMERA. One continuous vertical climb up an altitude ruler (the world scrolls down,
the camera never cuts during the ladder) instead of cut-per-rung; compare 40-90% retention with ep97 (zoom-out per rung).
Gate score: curiosity 4, relatable 3, visual 5, fact certainty 4, freshness 3 = 19/25.
People wonder: 'how high can birds fly' / 'highest flying bird' are People-Also-Ask staples (Live Science, Guinness,
IFLScience, Sierra Club, My Modern Met pages); US viewers think in feet and in plane cruising heights.
Facts (checked 2026-12-29):
- Bar-headed goose: tracked to 7,290 m / 23,917 ft (Hawkes et al. 2013 Proc R Soc B via USGS; Live Science 23,917 ft);
  they mostly follow the Himalayan valleys, not the summits (USGS). Shown as 'about 24,000 FT' / 7,290 M.
- Whooper swans: about 8,230 m / 27,000 ft, 9 Dec 1967 over the Outer Hebrides, confirmed by air-traffic radar
  (Guinness World Records 'Highest flying birds'; Wikipedia 'List of birds by flight heights').
- Mount Everest: 8,849 m / 29,032 ft (standard figure).
- Record: Rüppell's vulture, 11,300 m / 37,000 ft, 29 Nov 1973 over Abidjan, Ivory Coast; it hit an airliner, one engine
  shut down, 'but the plane landed safely' (Guinness); 37,000 ft / 11,278 m, reported 1974 in The Wilson Bulletin
  (Live Science); Sierra Club 2022 (37,000 ft, emergency landing). Jets cruise around 30,000-40,000 ft: 'jet height'.
- Special blood: a hemoglobin adaptation lets it work in low pressure and little oxygen (Sierra Club 2022; Wikipedia
  'Rüppell's vulture', alpha-D hemoglobin with high oxygen affinity)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How high can a bird fly? Higher than me?", cap="How HIGH can a bird fly?", gap=0.2),
    dict(who=N, text="A bar headed goose crosses the Himalayas at about twenty four thousand feet!", cap="Bar-headed GOOSE: about 24,000 FEET!", gap=0.2),
    dict(who=N, text="Whooper swans were spotted on radar at twenty seven thousand!", cap="Whooper SWANS on radar: 27,000 FEET!", gap=0.2),
    dict(who=K_, text="That's almost as high as Mount Everest!", cap="Almost as high as EVEREST!", gap=0.2),
    dict(who=N, text="But the record is a vulture, at thirty seven thousand feet!", cap="RECORD: a VULTURE at 37,000 FEET!", gap=0.2),
    dict(who=N, text="That's jet plane height! In 1973 one even met a plane, and the plane landed safely.",
         cap="That's JET height! In 1973 one met a PLANE, and it landed SAFELY.", gap=0.25),
    dict(who=N, text="Its special blood grabs oxygen from super thin air.", cap="Its SPECIAL BLOOD grabs oxygen from THIN air!", gap=0.25),
    dict(who=K_, text="Team goose, or team vulture?", cap="Team GOOSE or Team VULTURE?", gap=2.4),
]
META = dict(
    id='ep98_highest_bird', loop=True, follow=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Which Bird Flies the HIGHEST? \U0001F300 #Swirlverse",
    description=("How high can a bird fly? \U0001F985 The altitude ladder:\n"
                 "• Bar-headed goose: about 24,000 ft (7,290 m), tracked crossing the Himalayas (mostly through the valleys)\n"
                 "• Whooper swans: about 27,000 ft (8,230 m), seen on air-traffic radar in 1967\n"
                 "• Mount Everest for scale: 29,032 ft (8,849 m)\n"
                 "• RECORD: a Rüppell's vulture at about 37,000 ft (11,300 m), jet-plane height! In 1973 one met an airliner over Ivory Coast, and the plane landed safely.\n"
                 "How? Special hemoglobin in its blood grabs oxygen from super thin air.\n"
                 "Team goose or team vulture? \U0001F447 Send this to someone who's scared of flying \U0001F604\n\n"
                 "Sources: Guinness World Records, Live Science, USGS (Hawkes et al. 2013, Proc. R. Soc. B), National Geographic, Sierra Club. (Feet/metre conversions rounded.)\n\n"
                 "#shorts #science #animals #birds #funfacts #swirlverse"),
    tags=['highest flying bird', 'how high can birds fly', 'ruppells vulture', 'bar headed goose', 'bird facts',
          'animal facts', 'animal records', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="which bird flies the highest / altitude ladder (bar-headed goose 7,290 m 23,917 ft via valleys - USGS Hawkes 2013, Live Science; whooper swans 8,230 m 27,000 ft 1967 radar - Guinness, Wikipedia list; Everest 29,032 ft; Rüppell's vulture 11,300 m 37,000 ft 1973 Abidjan airliner, landed safely - Guinness, Live Science (Wilson Bulletin 1974), Sierra Club; hemoglobin adaptation - Sierra Club, Wikipedia)",
    category='animals / birds + altitude',
    hook="K.punch '37,000 FEET?!' / 'A BIRD UP HERE?!' + soaring vulture + jet -> ONE continuous climb: Kiko's balloon rises up an altitude ruler with an altimeter panel + hidden 3-row ladder (GOOSE ? / SWAN ? / VULTURE ?): goose flapping through a Himalayan valley 23,900 -> swans 27,000 -> Everest peak 29,032 slides past -> dark-blue sky, a jet cruises in, the vulture soars beside it at 37,000, 'LANDED SAFELY' -> close-up: thin air, red blood cells grabbing O2 dots -> punch frame with GOOSE! / VULTURE! chips (loop=True)",
)
GOLD_, RED, CYAN, PINK, GREEN = '#ffd43b', '#ff3d4f', '#4fd8ff', '#ff4fa3', '#7dff9a'
# rung: (name, altitude ft, readout, metres line)
RUNGS = [('GOOSE', 23900, '23,900', '7,290 M'), ('SWAN', 27000, '27,000', '8,230 M'), ('VULTURE', 37000, '37,000', '11,300 M')]
SHORT_V = ['24K FT', '27K FT', '37K FT']
EVEREST = 29032
R_T = [0.0]*3
EV_T = [0.0]
ROLL = 1.0
PANEL_Y0, PANEL_Y1 = 110, 560
S = 0.05                  # px per foot
BY = 1300                 # screen y of the camera altitude (balloon basket)

def grad(c, a, b, y0=0, y1=1920):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def glow(c, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r); rgb = hexc(col)[:3]
    g.add_color_stop_rgba(0, *rgb, 0.85*a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def fmt(v): return '{:,}'.format(int(round(v)))

def ell(c, x, y, rx, ry, col, lw=7, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
    c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(lw); c.stroke()

def poly(c, pts, col, lw=7):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

# ------------------------------------------------------------------ props
BIRD = {
    'goose':   dict(body='#e9e5dc', wing='#b9b3a6', head='#ffffff', neck='#5b5b66', beak='#ff9f2a', neck_len=55, bars=True),
    'swan':    dict(body='#ffffff', wing='#e6eef8', head='#ffffff', neck='#ffffff', beak='#ffd21f', neck_len=85, bars=False),
    'vulture': dict(body='#7a5636', wing='#4e3622', head='#f0cfa8', neck='#f0cfa8', beak='#e8d27a', neck_len=30, bars=False, ruff=True),
}

def bird(c, x, y, s, kind, t, flap=True, face=1, soar=False):
    B = BIRD[kind]
    c.save(); c.translate(x, y); c.scale(s*face, s)
    ph = math.sin(t*(9 if flap else 2)) if not soar else 0.15*math.sin(t*2)
    # far wing
    tip = (-40, -20 - 130*ph)
    poly(c, [(28, -10), (-34, -10), (tip[0] - 10, tip[1] - 6)], '#'+''.join('%02x' % int(v*255*0.8) for v in hexc(B['wing'])[:3]), 6)
    # tail
    poly(c, [(-60, -6), (-105, -22 if kind != 'vulture' else -10), (-100, 14), (-58, 12)], B['wing'], 6)
    # body
    ell(c, 0, 0, 68, 30, B['body'], 7)
    # neck + head
    nl = B['neck_len']
    hx, hy = 60 + nl*0.55, -18 - nl*0.85
    c.new_path(); c.move_to(48, -8); c.curve_to(62, -20, hx - 14, hy + 20, hx, hy)
    c.set_source_rgb(*LINE); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve()
    c.set_source_rgb(*hexc(B['neck'])[:3]); c.set_line_width(14); c.stroke()
    if B.get('ruff'): ell(c, 52, -10, 24, 17, '#fff6e8', 6)
    ell(c, hx, hy, 19, 16, B['head'], 6)
    if B.get('bars'):
        for k in (-6, 4):
            c.move_to(hx - 12, hy + k - 8); c.line_to(hx + 2, hy + k - 8); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    poly(c, [(hx + 14, hy - 6), (hx + 44 if kind != 'vulture' else hx + 32, hy + 2), (hx + 14, hy + 8)], B['beak'], 5)
    if kind == 'vulture':
        c.arc(hx + 30, hy + 4, 5, 0, math.pi); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    c.arc(hx + 4, hy - 4, 4.5, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    # near wing
    tip = (-50, -16 - 150*ph) if not soar else (-160, -26 - 30*ph)
    if soar:
        poly(c, [(30, -14), (-40, -14), (-175, -40 - 20*ph), (-150, -18), (-160, -6), (-30, 4)], B['wing'], 6)
    else:
        poly(c, [(32, -12), (-30, -12), tip], B['wing'], 6)
    c.restore()

def jet(c, x, y, s, t):
    """plain, logo-free airliner, side view facing right"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-60, -10), (-160, 30), (-120, 30), (20, 0)], '#aab4c8', 7)                      # far wing
    poly(c, [(-300, -40), (-340, -160), (-290, -160), (-230, -40)], '#3a8fd8', 7)             # tail fin
    c.new_path(); c.move_to(-330, -40); c.line_to(250, -40); c.curve_to(330, -40, 340, 20, 250, 30); c.line_to(-300, 30); c.curve_to(-350, 30, -350, -40, -330, -40); c.close_path()
    c.set_source_rgb(0.97, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    c.rectangle(-300, 6, 540, 12); c.set_source_rgb(*hexc('#3a8fd8')[:3]); c.fill()
    for k in range(13):
        c.arc(-240 + k*36, -14, 7, 0, 2*math.pi); c.set_source_rgb(*hexc('#2a4f80')[:3]); c.fill()
    poly(c, [(260, -26), (300, -26), (316, -8), (262, -8)], '#2a4f80', 5)                       # cockpit
    poly(c, [(-40, 10), (-210, 110), (-160, 110), (60, 14)], '#cfd6e4', 7)                      # near wing
    ell(c, -90, 52, 44, 18, '#cfd6e4', 6)                                                        # engine
    c.restore()

def balloon(c, K, T, t, x, y, s=1.0, emo='excited'):
    """hot-air balloon: envelope above, Kiko in the basket (basket bottom at y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1):
        c.move_to(60*k, -120); c.line_to(105*k, -300); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()
    c.new_path(); c.move_to(-110, -300); c.curve_to(-260, -420, -230, -700, 0, -710); c.curve_to(230, -700, 260, -420, 110, -300); c.close_path()
    c.set_source_rgb(*hexc('#ff4fa3')[:3]); c.fill_preserve(); c.save(); c.clip()
    for k in range(-2, 3):
        c.rectangle(k*90 - 22, -720, 44, 430); c.set_source_rgb(*hexc('#ffd43b')[:3]); c.fill()
    c.restore(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    c.restore()
    K.kiko(T, t, **pose(emo, 'arms_up' if emo == 'excited' else 'hands_head', x=x, y=y - 40*s, s=0.55*s, legs=False, look=(-0.4, -0.3)))
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-80, -130), (80, -130), (66, 0), (-66, 0)], '#b5793e', 8)
    for k in (-40, 0, 40):
        c.move_to(k, -128); c.line_to(k*0.85, -2); c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()
    c.restore()

def sky_col(a):
    """sky gets darker with altitude (ft)"""
    f = clamp(a/40000)
    lo = mixc('#8fd0ff', '#1d2f7a', f); hi = mixc('#5fb0ff', '#0d1240', f)
    return hi, lo

def mountains(c, camA):
    def Y(a): return BY - (a - camA)*S
    # Himalaya range with Everest peak at x=820
    pts = [(-200, Y(-4000)), (-200, Y(15000)), (60, Y(21000)), (230, Y(19000)), (420, Y(26000)), (600, Y(22500)), (900, Y(EVEREST)),
           (1000, Y(25500)), (1300, Y(18000)), (1300, Y(-4000))]
    poly(c, pts, '#7a86b8', 9)
    # snow caps
    for (px, pa, w) in ((900, EVEREST, 130), (420, 26000, 90), (60, 21000, 70)):
        poly(c, [(px - w, Y(pa - w/S*0.75)), (px, Y(pa)), (px + w, Y(pa - w/S*0.75*1.1)), (px + w*0.4, Y(pa - w/S*0.45)), (px - w*0.2, Y(pa - w/S*0.6))], '#ffffff', 6)

def ruler(c, camA):
    c.save(); c.rectangle(0, PANEL_Y1 + 30, W, 1920); c.clip()
    for a in range(0, 45001, 5000):
        y = BY - (a - camA)*S
        if -40 < y < 1700:
            c.rectangle(0, y - 4, 60, 8); c.set_source_rgb(1, 1, 1); c.fill()
            label(c, f'{a//1000}K FT', 115, y, 48, '#ffffff', 0, 1.0)
    for a in range(0, 45001, 1000):
        y = BY - (a - camA)*S
        if -40 < y < 1700:
            c.rectangle(0, y - 2, 28, 4); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    c.restore()

def clouds(c, camA, t):
    rng = np.random.default_rng(3)
    for i in range(16):
        a = rng.uniform(1500, 40000); x = (rng.uniform(-200, 1300) - t*rng.uniform(15, 40)) % 1500 - 200
        y = BY - (a - camA)*S
        if -100 < y < 1800:
            for (dx, dy, r) in ((0, 0, 50), (55, 10, 38), (-55, 12, 36)):
                c.arc(x + dx, y + dy, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.55 if a < 20000 else 0.3); c.fill()

# ------------------------------------------------------------------ the climb (camera altitude over time)
def cam_alt(K, t):
    keys = [(0.0, 0), (K.E(0), 3000)]
    keys += [(R_T[0], 6000), (R_T[0] + ROLL, RUNGS[0][1])]
    keys += [(R_T[1], RUNGS[0][1]), (R_T[1] + ROLL, RUNGS[1][1])]
    keys += [(EV_T[0], RUNGS[1][1]), (EV_T[0] + ROLL, EVEREST)]
    keys += [(R_T[2], EVEREST), (R_T[2] + ROLL*1.2, RUNGS[2][1])]
    for (t0, a0), (t1, a1) in zip(keys, keys[1:]):
        if t < t1:
            if t < t0: return a0
            return a0 + (a1 - a0)*ease((t - t0)/max(1e-3, t1 - t0))
    return keys[-1][1]

def cur(t):
    r = -1
    for j in range(3):
        if t >= R_T[j] > 0: r = j
    return r

def panel(c, t, a, j):
    c.save(); c.rectangle(30, PANEL_Y0, 1020, PANEL_Y1 - PANEL_Y0); c.set_source_rgba(0.05, 0.04, 0.14, 0.9); c.fill_preserve()
    c.set_source_rgb(*hexc(CYAN)[:3]); c.set_line_width(8); c.stroke(); c.restore()
    label(c, 'ALTITUDE', 270, 190, 54, CYAN, 0, 1.0)
    landed = j >= 0 and t >= R_T[j] + ROLL
    txt = (RUNGS[j][2] if landed and abs(a - RUNGS[j][1]) < 50 else fmt(round(a/100)*100)) + ' FT'
    pop = 1.0 + (0.08*math.exp(-(t - R_T[j] - ROLL)*8) if landed else 0)
    label(c, txt, 270, 320, min(96, 480/(0.6*len(txt))), GOLD_, 0, pop)
    met = RUNGS[j][3] if landed and abs(a - RUNGS[j][1]) < 50 else fmt(round(a*0.3048/10)*10) + ' M'
    label(c, met, 270, 440, 54, '#ffffff', 0, 1.0, FONT, 9)
    for k, (name, _, _, _) in enumerate(RUNGS):
        y = 200 + k*125
        on = j > k or (j == k and landed)
        if j == k:
            c.rectangle(540, y - 52, 490, 104); c.set_source_rgba(*hexc(CYAN)[:3], 0.25); c.fill()
        label(c, name, 680, y, 54, '#ffffff' if on else CYAN, 0, 1.0)
        label(c, SHORT_V[k] if on else '?', 915, y, 56, GOLD_ if on else '#8f86c0', 0,
              back((t - R_T[k] - ROLL)/0.25, 1.8) if on and j == k else 1.0)

def sh_climb(K, T, t, u):
    c = T.c
    a = cam_alt(K, t); j = cur(t)
    hi, lo = sky_col(a); grad(c, hi, lo)
    if a > 30000:                                           # stars appear in the dark-blue high sky
        rng = np.random.default_rng(8)
        for i in range(40):
            c.arc(rng.uniform(0, W), rng.uniform(560, 1700), rng.uniform(1.5, 3.5), 0, 2*math.pi)
            c.set_source_rgba(1, 1, 1, clamp((a - 30000)/6000)*0.6); c.fill()
    clouds(c, a, t)
    mountains(c, a)
    gy = BY - (0 - a)*S
    if gy < 1920:
        c.rectangle(-10, gy, W + 20, 1920); c.set_source_rgb(*hexc('#5cc46b')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    ey = BY - (EVEREST - a)*S
    if -50 < ey < 1700:
        label(c, 'EVEREST', 930, ey - 130, 48, '#ffffff', 0, 1.0)
        label(c, '29,032 FT', 930, ey - 70, 48, '#ffffff', 0, 1.0)
    # birds at their real heights
    for k, (kind, alt, bx) in enumerate((('goose', 23900, 330), ('swan', 27000, 330), ('vulture', 37000, 290))):
        y = BY - (alt - a)*S - 40
        if -150 < y < 1700 and (j >= k or k < 2 and t > R_T[k] - 0.6):
            drift = 18*math.sin(t*1.3 + k)
            bird(c, bx + drift, y, 1.25 if kind != 'vulture' else 1.4, kind, t + k, soar=(kind == 'vulture'))
            label(c, kind.upper(), bx + drift + 20, y + 85, 48, GOLD_, 0, 1.0)
            if kind == 'swan':
                bird(c, bx - 150 + drift, y + 70, 0.9, kind, t + 0.5)
    # the jet slides in at 37,000 ft
    if j == 2:
        jy = BY - (37000 - a)*S - 230
        jx = 1500 - 900*ease((t - R_T[2] - 0.2)/1.4) - 60*max(0, t - R_T[2] - 1.6)
        jet(c, jx, jy, 0.85, t)
    # balloon (Kiko) rides at the camera height, to the right
    bob = 10*math.sin(t*2)
    balloon(c, K, T, t, 640, BY + 230 + bob, 0.62, emo='shock' if j == 2 else 'excited')
    ruler(c, a)
    if t >= K.S(5) and j == 2:
        label(c, 'PLANE LANDED SAFELY \u2713', 540, 1500, 54, GREEN, 0, back((t - K.at(5, 0.6))/0.3, 1.6))
    panel(c, t, a, j)

def sh_blood(K, T, t, u):
    c = T.c; grad(c, '#1d2f7a', '#0d1240')
    bird(c, 330, 860, 3.0, 'vulture', t, soar=True)
    # thin air: few oxygen dots drifting to red cells
    rng = np.random.default_rng(12)
    cells = [(470 + 155*k, 1250 + 70*((k % 2) - 0.5)) for k in range(4)]
    for k, (cx, cy) in enumerate(cells):
        ell(c, cx, cy, 70, 46, '#e0303f', 7)
        ell(c, cx, cy, 34, 18, '#b01f2c', 0)
    for i in range(12):
        k = i % 4; cx, cy = cells[k]
        sx, sy = rng.uniform(80, 1000), rng.uniform(1000, 1500)
        p = ease(clamp((u - 0.3 - i*0.12)/0.7))
        ang = i*0.9
        tx, ty = cx + 44*math.cos(ang), cy + 30*math.sin(ang)
        x, y = sx + (tx - sx)*p, sy + (ty - sy)*p
        c.arc(x, y, 17, 0, 2*math.pi); c.set_source_rgb(*hexc(CYAN)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    label(c, 'O\u2082', 200, 1500, 60, CYAN, 0, 1.0)
    label(c, 'THIN AIR', 540, 230, 100, '#ffffff', -0.02, back((u - 0.05)/0.3, 1.5))
    label(c, 'SPECIAL BLOOD!', 540, 370, 96, RED, 0.02, back((u - 0.6)/0.3, 1.5))
    label(c, 'GRABS OXYGEN', 760, 1450, 52, GOLD_, 0, back((u - 1.2)/0.3, 1.5))

# ------------------------------------------------------------------ punch
PUNCH_BG = ('#2f5fd0', '#0d1240')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    jet(c, 640, 760, 0.95, t)
    bird(c, 380, 1080, 2.1, 'vulture', t, soar=True)
    c.save(); c.rectangle(40, 1330, 470, 110); c.set_source_rgba(0.05, 0.04, 0.14, 0.85); c.fill_preserve()
    c.set_source_rgb(*hexc(CYAN)[:3]); c.set_line_width(7); c.stroke(); c.restore()
    label(c, '11,300 M UP!', 275, 1385, 62, GOLD_, 0, 1.0)

def shots(K):
    for j in range(3): R_T[j] = K.at((1, 2, 4)[j], 0.15)
    EV_T[0] = K.at(3, 0.1)
    P = dict(sub='A BIRD UP HERE?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, '37,000 FEET?!', **P)
    K.custom(1.25, sh_climb, sfx='swoop')
    for j in range(3):
        K.sfx += [(R_T[j], 'whistle_up', 0.16), (R_T[j] + ROLL, 'chime', 0.18 + 0.02*j)]
        for q in range(6): K.sfx += [(R_T[j] + q*ROLL/6, 'tick', 0.12)]
    K.sfx += [(EV_T[0], 'whistle_up', 0.14), (K.at(5, 0.6), 'pop2', 0.2)]
    K.custom(K.L(6), sh_blood, sfx='swoop')
    t_end = K.L(7); K.punch(t_end, '37,000 FEET?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 790, 1000, 'GOOSE!', '#ff4fa3', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 790, 1130, 'VULTURE!', '#3a8fd8', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#2f5fd0', '#0d1240', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    jet(c, 620, 800, 0.95, 0.3)
    bird(c, 380, 1130, 2.3, 'vulture', 0.3, soar=True)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=800, y=1950, s=0.9, o=0.85, look=(-0.7, -0.6), blink=False))
    arrow(c, 120, 1500, 250, 1230, '#ff3d4f')
    big_text(c, '37,000 FT', 540, 250, 160, hl=0, hl_col=GOLD_, max_w=1000)
    big_text(c, 'A BIRD?!', 540, 440, 160, max_w=980)
    emoji_burst(c, 250, 1580, 140, 'JET HEIGHT!', '#ff3d4f', -0.08)
