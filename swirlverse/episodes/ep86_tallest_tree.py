# SPINE: ONE tree keeps growing on a snowy hill while the camera pulls back (living Christmas tree 147 ft -> cut
# Christmas tree 212 ft -> Hyperion 380 ft), so Kiko shrinks to a dot beside it, until the water climbing the trunk
# stalls at about 400+ ft and the tree can't grow any taller.
"""EP86 - How TALL Can a Christmas Tree Get? (Short, FORMATS.md §4d LADDER, height ladder + limit twist)
Mandatory K.punch frame 0 ('TALLEST TREE?!' / '380 FEET TALL!' + giant redwood with a tiny house and tiny Kiko)
and a seamless loop (loop=True).
Topic family: PLANTS / TREE HEIGHT (first tree-height topic). Different family from yesterday's last Short
(ep85 snow white: winter optics / colour of snow). Christmas Eve hook (publish 24 Dec 2026, US evening).
Experiment (one variable): ZOOM-OUT LADDER. One continuous camera pull-back: the same tree grows rung by rung and
the scale ruler rescales while Kiko shrinks to a labelled dot, instead of separate rung shots.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 5, freshness 3 = 22/25.
People wonder: 'tallest tree in the world' / 'tallest christmas tree ever' are classic searches; Guinness ran a
news story on the tallest Christmas tree on 2 Dec 2026; NPR / Smithsonian covered Hyperion being off limits (2022).
Fresh angle: a Christmas-tree ladder that keeps going to the tallest tree and then to the physical height limit.
Facts (checked 2026-12-24):
- Tallest living ('bedded') Christmas tree: a 44.7 m (147 ft) giant redwood at Cragside, Northumberland, UK,
  planted in the 1860s (Guinness World Records news, 2 Dec 2026).
- Tallest cut Christmas tree: a 64.6 m (212 ft) Douglas fir, Northgate Shopping Center, Seattle, lit
  24 Nov 1950 (Guinness World Records record page + news; HistoryLink.org essay 21359: 212 ft, ~286 years old).
- Tallest tree on Earth: Hyperion, a coast redwood in Redwood National Park, California, 380 ft (~116 m), found in
  2006 (NPR 2022, Smithsonian Magazine 2022; Live Science gives 379 ft / 116 m).
- Height limit: Koch et al. 2004 Nature (Northern Arizona University): water 'cannot be dragged any higher than
  122-130 metres' because of gravity and friction in the water pipes; 130 m = 'the height of a 35-storey
  skyscraper' (Nature news 2004); 'somewhere between 400 and 426 feet (122 and 130 m)' (Live Science).
  Said as 'scientists think ... around four hundred feet' (a prediction, not a measurement)."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait, how tall can a Christmas tree get?", cap="How TALL can a CHRISTMAS TREE get?!", gap=0.2),
    dict(who=N, text="The tallest living one is a redwood in England. A hundred and forty seven feet!",
         cap="Tallest LIVING Christmas tree: a redwood in England, 147 FT (45 M)!", gap=0.12),
    dict(who=N, text="In 1950, Seattle put up a cut fir two hundred and twelve feet tall!",
         cap="1950, Seattle: a CUT fir, 212 FT (65 M) tall!", gap=0.12),
    dict(who=N, text="But the tallest tree on Earth, Hyperion, is three hundred and eighty feet!",
         cap="Tallest tree on Earth, HYPERION: 380 FT (116 M)!", gap=0.12),
    dict(who=K_, text="So trees can grow forever?", cap="So trees can grow FOREVER?!", gap=0.12),
    dict(who=N, text="Nope! Scientists think around four hundred feet, water can't be pulled up to the top leaves.",
         cap="NOPE! Around 400+ FT (122-130 M), water can't reach the TOP leaves!", gap=0.15),
    dict(who=K_, text="Would you decorate it, or climb it?", cap="DECORATE IT or CLIMB IT?!", gap=1.9),
]
META = dict(
    id='ep86_tallest_tree', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How TALL Can a Christmas Tree Get? \U0001F300 #Swirlverse",
    description=("How tall can a Christmas tree get? \U0001F384 Let's grow one tree, rung by rung:\n"
                 "• Tallest LIVING Christmas tree: a giant redwood at Cragside, England, 147 ft (44.7 m)\n"
                 "• Tallest CUT Christmas tree: a Douglas fir in Seattle, 1950, 212 ft (64.6 m)\n"
                 "• Tallest tree on Earth: Hyperion, a coast redwood in California, about 380 ft (116 m)\n"
                 "• The limit: scientists calculate that above about 400-426 ft (122-130 m), a tree can't pull water up to its top leaves (gravity + friction).\n"
                 "Would you decorate it or climb it? \U0001F447 Send this to whoever picked the biggest tree this year.\n\n"
                 "Sources: Guinness World Records, HistoryLink.org, NPR, Smithsonian Magazine, Live Science, Nature (Koch et al. 2004).\n\n"
                 "#shorts #science #christmas #trees #funfacts #swirlverse"),
    tags=['how tall can a christmas tree get', 'tallest christmas tree', 'tallest tree in the world', 'hyperion tree',
          'redwood', 'how tall can trees grow', 'christmas science', 'tree facts', 'science shorts', 'fun facts',
          'swirlverse', 'animation'],
    topic="how tall can a christmas tree get / tree height ladder + height limit (tallest living Christmas tree 147 ft / 44.7 m giant redwood, Cragside UK - Guinness 2026; tallest cut Christmas tree 212 ft / 64.6 m Douglas fir, Seattle 1950 - Guinness, HistoryLink; Hyperion coast redwood 380 ft ~116 m, 2006 - NPR, Smithsonian, Live Science; limit 122-130 m / 400-426 ft, water can't be pulled higher - Koch 2004 Nature, Nature news, Live Science)",
    category='plants / tree height',
    hook="K.punch 'TALLEST TREE?!' / '380 FEET TALL!' + giant redwood, tiny house, tiny Kiko -> snowy hill with Kiko beside a home tree + hidden 4-row height board -> ONE continuous zoom-out: tree grows 147 FT -> 212 FT -> 380 FT, ruler rescales, Kiko shrinks to a dot, house for scale -> Kiko close-up looking up the trunk (FOREVER?!) -> water drops climbing the trunk stall at the 400+ FT limit band, top leaves go dry, 35-storey skyscraper for scale -> punch frame with DECORATE / CLIMB chips (loop=True)",
)
GOLD_, RED, GREEN, CYAN, BROWN = '#ffd43b', '#ff3d4f', '#2f9e44', '#4fd8ff', '#8a5a2b'
FT = 3.28084
G = 1480                      # ground line on screen
TX = 360                      # tree x
# rung: board name, height in m, tag text, tree kind
RUNGS = [('LIVING XMAS', 44.7, '147 FT', 'xmas'),
         ('CUT XMAS', 64.6, '212 FT', 'xmas'),
         ('TALLEST TREE', 115.8, '380 FT', 'red'),
         ('LIMIT', 128.0, '400+ FT', 'red')]
HOME_H = 2.1
T_R = [0.0]*4               # rung start times (set in shots)

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def snowfall(c, t, a=0.8, n=60):
    for i in range(n):
        x = (i*397.3 + 30*math.sin(t*1.3 + i)) % 1080; y = (i*211.7 + t*90*(1 + i % 3)) % 1500
        c.arc(x, y, 3 + (i % 3)*2, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.7*a); c.fill()

def hill(T, c):
    T.shape([(-40, G - 10), (300, G - 30), (700, G - 20), (1120, G - 40), (1120, 1940), (-40, 1940)], '#f4f8ff',
            shadow='#cdd8ea', shade_dir=(0, 1), shade_w=0.4, lw=8)

def tree(T, x, base, hpx, kind='xmas', deco=True, dry=0.0, t=0.0):
    """conifer of screen height hpx standing at (x, base). kind 'xmas' = wide fir, 'red' = tall narrow redwood.
    dry 0..1 = fraction (from the top) of the crown drawn dry/brown"""
    if hpx < 2: return
    lw = clamp(hpx/60, 2, 8)
    ratio = 0.62 if kind == 'xmas' else 0.16
    tw = max(4, hpx*(0.08 if kind == 'xmas' else 0.05))
    th = hpx*(0.12 if kind == 'xmas' else 0.32)
    T.shape([(x - tw/2, base), (x - tw/2*0.8, base - th - 4), (x + tw/2*0.8, base - th - 4), (x + tw/2, base)], BROWN,
            shadow='#6b4220', shade_dir=(1, 0), shade_w=0.4, lw=lw)
    tiers = 4 if kind == 'xmas' else 6
    crown = hpx - th
    for k in range(tiers):
        f0 = k/tiers
        yb = base - th - crown*f0*0.92 + (0 if k == 0 else crown*0.06)
        yt = base - th - crown*min(1, (k + 1.35)/tiers)
        wb = hpx*ratio*(1 - f0*0.78)/2 + 3
        top_frac = 1 - (k + 0.5)/tiers
        col, sh = ('#2f9e44', '#1f6e30') if kind == 'xmas' else ('#2b8a3e', '#1b5e2a')
        if dry > 0 and top_frac < dry: col, sh = '#b08a3a', '#7a5a22'
        T.shape([(x - wb, yb), (x, yt), (x + wb, yb)], col, shadow=sh, shade_dir=(1, 0.3), shade_w=0.35, lw=lw)
    if deco and kind == 'xmas':
        for k in range(10):
            fy = 0.18 + 0.07*k; yy = base - th - crown*fy
            wb = hpx*ratio*(1 - fy*0.85)/2*0.75
            xx = x + wb*math.sin(k*2.3)
            r = max(1.5, hpx*0.016)
            T.shape(ellipse_pts(xx, yy, r, r, 14), (RED, GOLD_, CYAN)[k % 3], lw=max(1, lw*0.6))
        top = base - hpx
        T.shape(star(x, top, max(4, hpx*0.05), max(2, hpx*0.022), 5, rot=-math.pi/2), GOLD_, lw=max(1.5, lw*0.7))

def house(T, x, base, ppm):
    w, h = 10*ppm, 6*ppm; rh = 3.5*ppm
    if w < 3: return
    lw = clamp(w/30, 1.5, 6)
    T.shape(rect(x - w/2, base - h, w, h), '#e8a65a', shadow='#c07a38', shade_dir=(1, 0), lw=lw)
    T.shape([(x - w*0.6, base - h), (x, base - h - rh), (x + w*0.6, base - h)], '#c92a3a', lw=lw)
    T.shape(rect(x - w*0.1, base - h*0.55, w*0.2, h*0.55), '#5a3a20', lw=lw*0.7)

def skyscraper(T, x, base, ppm, k=1.0):
    h = 130*ppm*k; w = 30*ppm
    if h < 5: return
    T.shape(rect(x - w/2, base - h, w, h), '#7d8aa8', shadow='#5a6684', shade_dir=(1, 0), shade_w=0.3, lw=6)
    floors = 35
    for f in range(1, floors):
        yy = base - h*f/floors
        if yy < base - h + 2: break
        T.c.rectangle(x - w/2 + 6, yy - 2, w - 12, 3); T.c.set_source_rgba(0.95, 0.9, 0.55, 0.55); T.c.fill()

def ruler(c, ppm, a=1.0):
    """left ruler in feet with 'nice' steps"""
    span_ft = (G - 380)/ppm*FT
    step = 1
    for s in (1, 2, 5, 10, 20, 25, 50, 100, 200):
        if span_ft/s <= 6: step = s; break
    c.save(); c.set_source_rgba(1, 1, 1, 0.85*a); c.set_line_width(6)
    c.move_to(70, G); c.line_to(70, 380); c.stroke()
    n = 1
    while True:
        y = G - n*step/FT*ppm
        if y < 400: break
        c.move_to(70, y); c.line_to(110, y); c.set_source_rgba(1, 1, 1, 0.85*a); c.stroke()
        label(c, '{} FT'.format(n*step), 175, y - 30, 48, '#ffffff', 0, a)
        n += 1
    c.restore()

def board(c, reveal, a=1.0, hl=-1):
    if a <= 0.01: return
    x0, y0, w = 570, 130, 490
    h = 92 + 78*4
    c.save(); c.rectangle(x0, y0, w, h); c.set_source_rgba(0.06, 0.08, 0.2, 0.86*a); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(7); c.stroke(); c.restore()
    label(c, 'HOW TALL?', x0 + w/2, y0 + 50, 56, CYAN, 0, a)
    for j, (nm, m, tg, kd) in enumerate(RUNGS):
        yy = y0 + 125 + 78*j
        col = GOLD_ if j == hl else '#ffffff'
        label(c, nm, x0 + 150, yy, 46, col, 0, a)
        label(c, tg if j <= reveal else '?', x0 + 385, yy, 52 if j <= reveal else 58, (RED if j == 3 else GOLD_) if j <= reveal else '#ffffff', 0, a)

# camera state: interpolate tree height + zoom between rung targets
def state(t):
    """returns (tree_h_m, ppm, kind, rung_index_revealed)"""
    keys = [(-1.0, HOME_H, 'xmas')] + [(T_R[j], RUNGS[j][1], RUNGS[j][3]) for j in range(3)]
    h = HOME_H; vh = HOME_H; kind = 'xmas'; rv = -1
    for j in range(1, len(keys)):
        t0 = keys[j][0]
        if t >= t0:
            u = ease((t - t0)/0.8)                 # the tree grows first...
            uc = ease((t - t0 - (0.35 if j > 1 else -0.12))/(1.0 if j > 1 else 0.8))   # ...then the camera pulls back
            h = math.exp(math.log(keys[j - 1][1])*(1 - u) + math.log(keys[j][1])*u)
            vh = math.exp(math.log(keys[j - 1][1])*(1 - uc) + math.log(keys[j][1])*uc)
            kind = keys[j][2] if u > 0.5 else keys[j - 1][2]
            if u > 0.9: rv = j - 1
    view = max(vh*1.05, 3.4)
    ppm = (G - 520)/view
    return h, ppm, kind, rv

def scene(K, T, t, h, ppm, kind, rv, hl=-1, dry=0.0, water=False, limit_a=0.0, sky_k=0.0, kiko_pose=None, build=0.0):
    c = T.c
    grad(c, mixc('#2b4fa8', '#0e1a4a', sky_k), mixc('#a9d4ff', '#4a6fb0', sky_k))
    snowfall(c, t, 0.6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    hill(T, c)
    # reference objects
    ha = clamp((60 - ppm)/30)
    if ha > 0: house(T, 930, G - 22, ppm)
    if build > 0: skyscraper(T, 900, G - 30, ppm, build)
    tree(T, TX, G - 18, h*ppm, kind, deco=(kind == 'xmas'), dry=dry, t=t)
    # Kiko (1.2 m kid) beside the tree
    kpx = 1.2*ppm
    kx = TX + max(h*ppm*(0.33 if kind == 'xmas' else 0.1), 30) + max(kpx*0.5, 10)
    if kpx > 40:
        K.kiko(T, t, **dict(kiko_pose or pose('excited', 'arms_up', look=(-0.4, -0.6)), x=kx, y=G - 14, s=kpx/680))
    else:
        T.shape(ellipse_pts(kx, G - 26, 10, 15, 12), '#ff8a1f', lw=3)
        T.shape(ellipse_pts(kx, G - 46, 8, 8, 12), '#f2d2b0', lw=3)
        c.save(); c.set_source_rgb(1, 1, 1); c.set_line_width(6)
        c.move_to(kx + 60, G - 150); c.line_to(kx + 12, G - 40); c.stroke()
        c.move_to(kx + 12, G - 40); c.line_to(kx + 14, G - 75); c.move_to(kx + 12, G - 40); c.line_to(kx + 40, G - 60); c.stroke(); c.restore()
        label(c, 'KIKO', kx + 95, G - 185, 50, '#ff8a1f', 0, 1.0)
    if water:
        lim_y = G - 18 - 124*ppm
        top_y = G - 18 - h*ppm
        for i in range(7):
            p = ((t*0.55 + i/7) % 1)
            y = (G - 30) + (lim_y - (G - 30))*p
            a = 1.0 if p < 0.85 else (1 - p)/0.15
            T.glow(TX, y, 22, '#9fd4ff')
            T.shape(ellipse_pts(TX, y, 17, 23, 14), '#4fa8ff', lw=4, alpha=a)
    if limit_a > 0:
        y1 = G - 18 - 130*ppm; y2 = G - 18 - 122*ppm
        c.save(); c.rectangle(0, y1, 1080, y2 - y1); c.set_source_rgba(1, 0.24, 0.3, 0.28*limit_a); c.fill()
        c.set_dash([26, 16]); c.set_line_width(7); c.set_source_rgba(1, 0.3, 0.35, limit_a)
        c.move_to(0, y1); c.line_to(1080, y1); c.stroke(); c.restore()
        label(c, 'WATER STOPS HERE', 540, y1 - 50, 62, '#ffffff', 0, back(limit_a*1.2, 1.6) if limit_a < 1 else 1.0)
    ruler(c, ppm)
    board(c, rv, 1.0, hl)
    if h > 10 and limit_a < 0.05:
        top = G - 18 - h*ppm
        txt = '{} FT'.format(int(round(h*FT))) if rv < 0 or abs(h - RUNGS[max(rv, 0)][1]) > 1 else RUNGS[rv][2]
        label(c, txt, TX + 150, max(top - 10, 540), 64, GOLD_, 0, 1.0)

def sh_ladder(K, T, t, u):
    h, ppm, kind, rv = state(t)
    hl = rv
    P = pose('happy', 'wave', look=(-0.5, -0.6)) if t < T_R[0] else pose('shock', 'hands_head', look=(-0.5, -0.7), o=0.6)
    scene(K, T, t, h, ppm, kind, rv, hl=hl, kiko_pose=P, sky_k=0.0)

def sh_trunk(K, T, t, u):
    """Kiko close-up at the foot of the giant trunk, looking up"""
    c = T.c
    grad(c, '#2b4fa8', '#a9d4ff')
    snowfall(c, t, 0.5)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    T.shape([(120, 1940), (190, -40), (560, -40), (640, 1940)], BROWN, shadow='#6b4220', shade_dir=(1, 0), shade_w=0.35, lw=9)
    for k in range(7):
        x = 200 + 60*k
        T.stroke([(x, 1900), (x + 18, 900), (x + 8, -20)], lw=5, col='#5a3418')
    T.shape([(-40, 1560), (400, 1530), (1120, 1560), (1120, 1940), (-40, 1940)], '#f4f8ff', shadow='#cdd8ea', shade_dir=(0, 1), lw=8)
    K.kiko(T, t, **pose('confused', 'shrug', x=820, y=1600, s=0.95, look=(-0.7, -0.9)))
    label(c, 'FOREVER?!', 760, 330, 130, GOLD_, -0.04, back((u - 0.1)/0.3, 1.7))

def sh_limit(K, T, t, u):
    t0 = T_R[3]
    g = ease((t - t0)/2.0)
    h = 115.8 + (128 - 115.8)*g
    ppm = (G - 520)/175.0
    lim = clamp((t - (t0 + 1.2))/0.4)
    dry = 0.18*clamp((t - (t0 + 1.8))/0.8)
    rv = 2 if t < K.at(5, 0.55) else 3
    scene(K, T, t, h, ppm, 'red', rv, hl=rv, dry=dry, water=True, limit_a=lim, sky_k=0.0,
          build=ease((t - (t0 + 0.3))/0.8))
    label(T.c, '35', 900, G - 140, 70, '#ffffff', 0, back((u - 1.0)/0.3, 1.7))
    label(T.c, 'FLOORS', 900, G - 80, 50, '#ffffff', 0, back((u - 1.0)/0.3, 1.7))
    if 0.3 < (t - t0) < 1.6:
        label(T.c, '{} FT'.format(int(round(h*FT))), TX + 150, G - 18 - h*ppm - 10, 64, GOLD_, 0, 1.0)

PUNCH_BG = ('#2f6fd8', '#0b1840')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    snowfall(c, 0.3, 0.7, 40)
    T.shape([(-40, 1500), (500, 1470), (1120, 1500), (1120, 1940), (-40, 1940)], '#f4f8ff', shadow='#cdd8ea', shade_dir=(0, 1), lw=8)
    ppm = 880/116
    tree(T, 330, 1480, 116*ppm, 'red', deco=False)
    T.shape(star(330, 1480 - 116*ppm, 34, 15, 5, rot=-math.pi/2), GOLD_, lw=5)
    house(T, 520, 1478, ppm)
    T.shape(ellipse_pts(430, 1470, 5, 9, 12), '#ff8a1f', lw=2)
    c.save(); c.set_source_rgb(1, 1, 1); c.set_line_width(6)
    c.move_to(470, 1360); c.line_to(436, 1450); c.stroke(); c.restore()
    label(c, 'KIKO', 470, 1320, 48, '#ff8a1f', 0, 1.0)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub='380 FEET TALL!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_R[0] = K.at(1, 0.55); T_R[1] = K.at(2, 0.62); T_R[2] = K.at(3, 0.62); T_R[3] = K.L(5)
    K.punch(0.0, 'TALLEST TREE?!', **P)
    K.custom(K.S(0) + 1.1, sh_ladder, sfx='swoop')
    K.custom(K.L(4), sh_trunk, sfx='swoop')
    K.custom(K.L(5), sh_limit, sfx='swoop')
    K.sfx += [(T_R[j] + 0.9, 'chime4' if j else 'chime', 0.2 + 0.02*j) for j in range(3)]
    K.sfx += [(T_R[j], 'swoop', 0.12) for j in range(3)]
    K.sfx += [(T_R[3] + 1.25, 'pop', 0.22), (K.at(5, 0.55) + 0.1, 'chime4', 0.24)]
    t_end = K.L(6); K.punch(t_end, 'TALLEST TREE?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 760, 860, 'DECORATE!', '#ff3d4f', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 760, 1000, 'CLIMB!', '#2f9e44', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#2f6fd8', '#0b1840', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    snowfall(c, 0.3, 0.6, 40)
    T.shape([(-40, 1640), (500, 1610), (1120, 1640), (1120, 1940), (-40, 1940)], '#f4f8ff', shadow='#cdd8ea', shade_dir=(0, 1), lw=8)
    ppm = 1000/116
    tree(T, 300, 1625, 116*ppm, 'red', deco=False)
    T.shape(star(300, 1625 - 116*ppm, 40, 17, 5, rot=-math.pi/2), GOLD_, lw=5)
    house(T, 470, 1622, ppm)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=800, y=1900, s=0.8, o=0.85, look=(-0.85, -0.6), blink=False))
    big_text(c, 'THIS TREE', 540, 240, 170, max_w=960)
    big_text(c, 'IS 380 FT?!', 540, 430, 170, hl=0, hl_col=GOLD_, max_w=960)
    emoji_burst(c, 760, 980, 130, 'TALLEST!', '#ff3d4f', 0.08)
