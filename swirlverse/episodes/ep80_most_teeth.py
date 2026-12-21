# SPINE: one live TOOTH COUNTER climbs as each mouth opens (you 32 -> opossum 50 -> great white up to 300),
# then a tiny snail looks toothless, so we zoom into its tongue and the counter blows past 1,000: thousands of teeth.
"""EP80 - Which Animal Has the MOST Teeth? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('MOST TEETH?!' / 'THOUSANDS!' + a snail's tongue under a magnifier full of tiny teeth)
and a seamless loop (loop=True).
Topic family: ANIMAL TEETH / MOUTHS (first teeth topic). Yesterday's last Short: stars twinkle (space / optics).
Experiment (one variable): MICROSCOPE ZOOM PAYOFF. The last rung looks like it has NO teeth until the camera dives
into its tongue, where the counter blows past 1,000. Compare 50-90% retention with the eye ladder (growing object).
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 4, freshness 4 = 22/25.
Facts (checked 2026-12-22):
- Adult human: 32 teeth (Live Science 'a measly 32'; NPR/Bailey 'only thirty-two adult teeth').
- Virginia opossum: '50 teeth total' (Illinois Natural History Survey, mammals.inhs.illinois.edu); marsupials like
  opossums 'have around 50' (Live Science).
- Great white shark: '300 serrated teeth' (Smithsonian Magazine); sharks have 'between 50 and 300 teeth arranged in up
  to 10 rows' (Natural History Museum London). Said as 'up to 300 at once, in rows'.
- Snails: 'between 1,000 and 12,000' teeth on a tongue 'covered in rows and rows of tiny little teeth', a radula that is
  'like a file', worn teeth replaced (BBC Science Focus); 'a flexible band of thousands of microscopic teeth, called a
  radula' (Natural History Museum of LA County; 'microscopic'); one snail had 2,640, ribbon 'completely replaced over the course of
  four to six weeks' (NPR 2013).
Not used: shark lifetime totals (10,000 Live Science vs 20,000 Smithsonian), giant armadillo (74 vs up to 100),
umbrella slug 750,000 (one source), 'most of ANY animal' (some fish also have thousands), 12,000 (one source)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal has the most teeth?", cap="Which animal has the MOST teeth?!", gap=0.25),
    dict(who=N, text="You have thirty two. An opossum? Fifty!", cap="YOU have 32. An OPOSSUM? 50!", gap=0.12),
    dict(who=N, text="A great white shark? Up to three hundred at once, in rows!",
         cap="A GREAT WHITE SHARK? Up to 300 at once, in ROWS!", gap=0.12),
    dict(who=K_, text="Three hundred?!", cap="THREE HUNDRED?!", gap=0.12),
    dict(who=N, text="But this little snail beats them all.", cap="But this little SNAIL beats them ALL.", gap=0.12),
    dict(who=K_, text="Wait. A snail has teeth?", cap="Wait. A SNAIL has TEETH?!", gap=0.12),
    dict(who=N, text="Its tongue is a ribbon covered in thousands of teeth, too tiny to see!",
         cap="Its TONGUE is a ribbon covered in THOUSANDS of teeth, too TINY to see!", gap=0.12),
    dict(who=N, text="It scrapes food like a file, and keeps growing new ones!",
         cap="It scrapes food like a FILE, and keeps growing NEW ones!", gap=0.15),
    dict(who=K_, text="Shark teeth, or snail teeth?", cap="SHARK teeth, or SNAIL teeth?!", gap=1.9),
]
META = dict(
    id='ep80_most_teeth', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Animal Has the MOST Teeth? \U0001F300 #Swirlverse",
    description=("Which animal has the most teeth? \U0001F9B7 Let's count them:\n"
                 "• You: 32 adult teeth\n"
                 "• Opossum: 50 teeth\n"
                 "• Great white shark: up to about 300 at once, lined up in rows\n"
                 "• Snail: THOUSANDS of tiny teeth on its tongue! It's a ribbon called a radula, and different snails have "
                 "about 1,000 to 12,000 teeth\n"
                 "The snail scrapes its food like a file, and as the front teeth wear down, new ones keep growing.\n"
                 "Shark teeth or snail teeth? \U0001F447 Send this to someone who loves snails!\n\n"
                 "Sources: BBC Science Focus, Natural History Museum of Los Angeles County, NPR, Natural History Museum "
                 "London, Smithsonian Magazine, Illinois Natural History Survey, Live Science.\n\n"
                 "#shorts #science #animals #funfacts #snail #swirlverse"),
    tags=['which animal has the most teeth', 'most teeth', 'snail teeth', 'do snails have teeth', 'radula',
          'shark teeth', 'great white shark teeth', 'opossum teeth', 'animal teeth', 'animal facts', 'fun facts',
          'science shorts', 'swirlverse', 'animation'],
    topic="which animal has the most teeth / teeth ladder (you 32 - Live Science, NPR; opossum 50 - Illinois Natural History Survey, Live Science; great white ~300 at once in rows - Smithsonian, NHM London; snail thousands on a radula, 1,000-12,000, file, replaced - BBC Science Focus, NHM LA, NPR)",
    category='animals / teeth',
    hook="K.punch 'MOST TEETH?!' / 'THOUSANDS!' + snail tongue under a magnifier at frame 0 -> hidden 4-mouth lineup -> live TOOTH COUNTER: you 32 -> opossum 50 -> shark rows 300 -> snail looks toothless (counter ???) -> microscope dive into its tongue, counter blows past 1,000 -> file scraping a leaf, new teeth roll forward -> punch frame with SHARK! / SNAIL! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, PINK, LEAF = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7ab8', '#5cc85a'
T_RUNG = [0.0, 0.0, 0.0]
T_ZOOM = [0.0]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def tooth(T, x, y, w, h, up=True, col='#ffffff', lw=4, sharp=False):
    """one tooth hanging down (up=False) or standing up (up=True) from (x, y)"""
    d = -1 if up else 1
    if sharp:
        pts = [(x - w/2, y), (x, y + d*h), (x + w/2, y)]
    else:
        pts = [(x - w/2, y), (x - w/2, y + d*h*0.7), (x - w*0.3, y + d*h), (x + w*0.3, y + d*h), (x + w/2, y + d*h*0.7), (x + w/2, y)]
    T.shape(pts, col, shadow='#d9dde8', shade_dir=(0.6, 0.6), shade_w=0.25, lw=lw)

def human_mouth(T, x, y, s, t):
    T.shape(ellipse_pts(x, y, 330*s, 200*s, 48), '#e86a6a', shadow='#c84a55', shade_dir=(0, 1), lw=10)       # lips
    T.shape(ellipse_pts(x, y, 280*s, 150*s, 48), '#5a1428', lw=8)                                            # inside
    T.shape(ellipse_pts(x, y + 80*s, 150*s, 50*s, 30), '#ff7a8a', lw=6)                                      # tongue
    for row, yy, up in ((0, y - 120*s, False), (1, y + 120*s, True)):
        for i in range(16):
            a = -0.92 + i*(1.84/15)
            tx = x + 250*s*math.sin(a); ty = yy + (1 if up else -1)*-35*s*(1 - math.cos(a))
            tooth(T, tx, ty, 30*s, 62*s*(0.75 + 0.25*math.cos(a)), up=up, lw=3)

def opossum(T, x, y, s, t):
    b = 5*math.sin(t*3)
    for ex in (-1, 1):
        T.shape(ellipse_pts(x + ex*190*s, y - 200*s + b, 70*s, 80*s, 30), '#2b2735', lw=8)
        T.shape(ellipse_pts(x + ex*190*s, y - 195*s + b, 42*s, 50*s, 30), '#ff9eb8', lw=5)
    T.shape(ellipse_pts(x, y - 60*s + b, 250*s, 210*s, 44), '#e9e6ef', shadow='#c7c2d4', shade_dir=(0.5, 0.7), lw=9)
    for ex in (-1, 1): T.dot(x + ex*105*s, y - 120*s + b, 26*s, '#120c18'); T.dot(x + ex*98*s, y - 128*s + b, 8*s, '#ffffff')
    # open snout mouth, seen from the front: 25 up + 25 down sharp teeth
    T.shape(ellipse_pts(x, y + 120*s + b, 230*s, 120*s, 44), '#ff9eb8', shadow='#e07a98', lw=8)
    T.shape(ellipse_pts(x, y + 125*s + b, 195*s, 90*s, 44), '#5a1428', lw=7)
    T.dot(x, y + 20*s + b, 28*s, '#ff6f9a')
    for up, yy in ((False, y + 48*s + b), (True, y + 202*s + b)):
        for i in range(25):
            a = -1.05 + i*(2.1/24)
            tx = x + 180*s*math.sin(a); ty = yy + (1 if up else -1)*-28*s*(1 - math.cos(a))
            tooth(T, tx, ty, 15*s, 40*s, up=up, lw=3, sharp=True)

def shark_jaw(T, x, y, s, t, rows=3):
    T.shape(ellipse_pts(x, y - 40*s, 470*s, 380*s, 50), '#7d8ea6', shadow='#5c6d86', shade_dir=(0, 1), lw=10)
    T.shape(ellipse_pts(x, y + 60*s, 360*s, 230*s, 50), '#5a1428', lw=9)
    for ex in (-1, 1): T.dot(x + ex*330*s, y - 250*s, 26*s, '#120c18')
    for r in range(rows):
        k = 1.0 - r*0.17
        n = 22
        for i in range(n):
            a = i*2*math.pi/n + r*0.14
            px = x + 340*s*k*math.cos(a); py = y + 60*s + 215*s*k*math.sin(a)
            # tooth points toward the mouth centre
            dx, dy = x - px, y + 60*s - py; L = math.hypot(dx, dy) or 1; dx, dy = dx/L, dy/L
            w, h = 34*s*k, 62*s*k
            nx, ny = -dy, dx
            pts = [(px + nx*w/2, py + ny*w/2), (px + dx*h, py + dy*h), (px - nx*w/2, py - ny*w/2)]
            T.shape(pts, '#ffffff' if r == 0 else mixc('#ffffff', '#c9d3e6', 0.4*r), lw=3)

def shell(T, x, y, r, t):
    T.shape(ellipse_pts(x, y, r, r*0.95, 44), '#e08a3a', shadow='#b5622a', shade_dir=(0.5, 0.7), shade_w=0.35, lw=max(5, r/16))
    pts = []
    for k in range(70):
        a = k*0.25; rr = r*0.9*(1 - k/75)
        pts.append((x + rr*math.cos(a + 1.5), y + rr*0.95*math.sin(a + 1.5)))
    T.stroke(pts, lw=max(4, r/18), col='#8a4a1a')

def snail(T, x, y, s, t, tongue=0.0):
    """side-view garden snail facing left, body along the ground at y"""
    w = 3*math.sin(t*2)
    body = [(x - 330*s, y), (x - 330*s, y - 70*s), (x - 250*s, y - 150*s), (x - 180*s, y - 110*s), (x + 260*s, y - 60*s), (x + 320*s, y)]
    T.shape(body, '#c9b48a', shadow='#a8936a', shade_dir=(0, 1), lw=8)
    for ex, dx in ((0, -250), (1, -200)):
        st = [(x + dx*s, y - 140*s), (x + (dx - 30)*s, y - 260*s + w), (x + (dx - 40)*s, y - 300*s + w)]
        T.stroke(st, lw=16*s + 8); T.stroke(st, lw=16*s, col='#c9b48a'); T.dot(x + (dx - 40)*s, y - 305*s + w, 18*s, '#2b2735')
    shell(T, x + 60*s, y - 230*s, 200*s, t)
    if tongue > 0:
        T.shape(ellipse_pts(x - 330*s, y - 30*s, 26*s*tongue, 18*s*tongue, 20), '#ff8aa8', lw=4)

def leaf(T, x, y, s, bite=0.0):
    pts = []
    for k in range(41):
        q = k/40; a = q*2*math.pi
        lx = 320*s*math.cos(a); ly = 150*s*math.sin(a)*(0.55 + 0.45*math.cos(a/2)**2)
        pts.append((x + lx, y + ly))
    pts[0] = (x + 380*s, y); pts[-1] = (x + 380*s, y)
    T.shape(pts, LEAF, shadow='#3a9a3c', shade_dir=(0.4, 0.8), lw=8)
    T.stroke([(x - 320*s, y), (x + 370*s, y)], lw=5, col='#2f7d31')
    for k in range(4):
        xx = x - 200*s + k*130*s
        T.stroke([(xx, y), (xx + 70*s, y - 80*s)], lw=3, col='#2f7d31'); T.stroke([(xx, y), (xx + 70*s, y + 80*s)], lw=3, col='#2f7d31')

def radula(T, x, y, w, h, t, scroll=0.0, n_cols=11, n_rows=12, tooth_s=1.0):
    """the tongue ribbon full of tiny hooked teeth, scrolling forward"""
    T.shape(rect(x - w/2, y - h/2, w, h), '#ff9eb8', shadow='#e07a98', shade_dir=(1, 0), shade_w=0.2, lw=6)
    dy = h/n_rows; dx = w/(n_cols + 0.5)
    off = (scroll*dy) % dy
    for r in range(-1, n_rows + 1):
        yy = y - h/2 + r*dy + off
        if yy < y - h/2 + 6 or yy > y + h/2 - 6: continue
        for i in range(n_cols):
            xx = x - w/2 + dx*(i + 0.75)
            tw, th = dx*0.55*tooth_s, dy*0.62*tooth_s
            T.shape([(xx - tw/2, yy), (xx, yy - th), (xx + tw*0.25, yy - th*0.75), (xx + tw/2, yy)], '#fff6e0', lw=3)

def magnifier(T, x, y, r, inner=None):
    c = T.c
    X, Y = T.xf((x, y)); R = r*T.z
    c.save(); c.arc(X, Y, R, 0, 2*math.pi); c.clip()
    if inner: inner()
    c.restore()
    T.stroke(ellipse_pts(x, y, r, r, 60), lw=26, col='#2b2735')
    T.stroke([(x + r*0.72, y + r*0.72), (x + r*1.35, y + r*1.35)], lw=60, col='#2b2735')
    T.stroke([(x + r*0.78, y + r*0.78), (x + r*1.3, y + r*1.3)], lw=34, col='#8a5a3a')

def counter(c, t, val, k=1.0, col=GOLD_):
    """the live tooth counter pill at the top"""
    if k <= 0.01: return
    c.save(); c.translate(540, 300); c.scale(k, k)
    w, h = 760, 230
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(0.08, 0.05, 0.14, 0.92); c.fill_preserve()
    c.set_line_width(10); c.set_source_rgb(*hexc(col)[:3]); c.stroke()
    c.restore()
    label(c, 'TEETH', 540, 205, 64*k, '#ffffff', 0, 1.0)
    label(c, val, 540, 330, 150*k if len(val) < 7 else 1000*k/len(val), col, 0, 1.0)

def roll(t, t0, a, b, d=0.6):
    u = ease((t - t0)/d)
    return int(round(a + (b - a)*u))

# ------------------------------------------------------------------ shots
def sh_lineup(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.04 - 0.04*ease(u/2)
    grad(T.c, '#2a1f4a', '#4a2f7a')
    c = T.c
    names = ['YOU', '?', '?', '?']
    for i in range(4):
        x, y = 290 + (i % 2)*500, 760 + (i//2)*430
        k = back((u + 0.15 - 0.04*i)/0.22, 1.6)
        if k <= 0.01: continue
        X, Y = T.xf((x, y)); c.save(); c.translate(X, Y); c.scale(k, k)
        c.arc(0, 0, 175, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.12); c.fill_preserve()
        c.set_dash([16, 10]); c.set_line_width(7); c.set_source_rgb(1, 1, 1); c.stroke(); c.set_dash([]); c.restore()
        # a little mouth icon in each ring
        T.shape(ellipse_pts(x, y + 30, 90*k, 46*k, 30), '#5a1428', lw=6)
        for j in range(5): tooth(T, x - 64*k + j*32*k, y + 30 - 34*k, 22*k, 26*k, up=False, lw=3)
        label(c, names[i], X, Y - 70, 110 if i else 80, GOLD_ if i == 0 else '#ffffff', 0, k)
    K.kiko(T, t, **pose('confused', 'shrug', x=540, y=1640, s=0.42, look=(0, -0.6)))
    label(c, 'MOST TEETH?', 540, 300, 140, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def sh_count(K, T, t, u):
    i = max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])
    c = T.c
    bgs = [('#ffe9c9', '#ffc58a'), ('#cfe3ff', '#7fa6e0'), ('#3fa0e0', '#0d3f7a')]
    grad(c, *bgs[i])
    k = 0.55 + 0.45*back((max(t, T_RUNG[0]) - T_RUNG[i])/0.35, 1.5)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.04*ease((t - T_RUNG[i])/2.5)
    if i == 0:
        human_mouth(T, 540, 1000, 1.25*k + 0.001, t)
        K.kiko(T, t, **pose('happy', 'point', x=880, y=1640, s=0.42, look=(-0.9, -0.4)))
    elif i == 1:
        opossum(T, 540, 1080, 1.55*k + 0.001, t)
    else:
        shark_jaw(T, 540, 1060, 1.0*k + 0.001, t)
        if t > T_RUNG[2] + 1.0:
            label(c, 'ROWS!', 540, 1530, 110, GOLD_, 0.04, back((t - T_RUNG[2] - 1.0)/0.25, 1.7))
    T.cx, T.cy, T.z = 540, 960, 1.0
    if i == 0: val = str(roll(t, T_RUNG[0], 0, 32))
    elif i == 1: val = str(roll(t, T_RUNG[1], 32, 50))
    else: val = 'UP TO ' + str(roll(t, T_RUNG[2], 50, 300, 0.9))
    counter(c, t, val, 1.0, GOLD_ if i < 2 else '#ffffff')
    name = ['YOU', 'OPOSSUM', 'GREAT WHITE'][i]
    label(c, name, 540, 540, 96, '#ffffff' if i < 2 else ICE, -0.02, back((t - T_RUNG[i] - 0.1)/0.25, 1.7))

def sh_wow(K, T, t, u):
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.06*u
    grad(T.c, '#0d3f7a', '#06122e')
    shark_jaw(T, 540, 760, 0.8, t)
    K.kiko(T, t, **pose('shock', 'hands_head', x=540, y=1660, s=0.55, look=(0, -0.8), jit=jitter(t, 5)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, '300?!', 540, 300, 190, GOLD_, -0.05, back((u + 0.05)/0.25, 1.6))

def sh_snail(K, T, t, u):
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.05*u
    grad(T.c, '#bfe8a8', '#4f9a4a')
    leaf(T, 330, 1240, 1.3)
    snail(T, 620, 1210, 0.95, t)
    K.kiko(T, t, **pose('confused', 'shrug', x=880, y=1700, s=0.42, look=(-0.8, -0.3)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    counter(T.c, t, '???', 1.0, RED)
    label(T.c, 'NO TEETH?', 540, 560, 100, '#ffffff', 0.03, back((u - 0.4)/0.25, 1.7))

def sh_zoom(K, T, t, u):
    """dive into the tongue: magnifier on the snail's mouth, then the ribbon fills the frame"""
    c = T.c
    grad(c, '#bfe8a8', '#4f9a4a')
    z = 1.0 + 2.2*ease(u/1.2)
    T.cx, T.cy, T.z = 540 - 230*ease(u/1.2), 1000 + 60*ease(u/1.2), z
    leaf(T, 330, 1240, 1.3, bite=0.0)
    snail(T, 620, 1210, 0.95, t, tongue=1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    m = ease((u - 0.5)/0.6)
    if m > 0:
        r = 120 + 300*m
        def inner():
            c.set_source_rgb(0.12, 0.05, 0.1); c.paint()
            radula(T, 540, 1000, 2*r*0.9, 2*r*0.9, t, scroll=t*1.4, n_cols=int(6 + 6*m), n_rows=int(6 + 6*m))
        magnifier(T, 540, 1000, r, inner)
    # counter blows past 1,000
    tz = T_ZOOM[0]
    if t < tz:
        val = '???'
    elif t < tz + 1.1:
        val = '{:,}'.format(roll(t, tz, 300, 9999, 1.1))
    else:
        val = '1,000s!'
    counter(c, t, val, 1.0 + (0.08*math.sin((t - tz)*30)*math.exp(-(t - tz - 1.1)*4) if t > tz + 1.1 else 0), RED if t < tz + 1.1 else GOLD_)
    if t > tz + 1.15:
        label(c, 'THOUSANDS!', 540, 1560, 130, '#ffffff', -0.03, back((t - tz - 1.15)/0.25, 1.7))

def sh_file(K, T, t, u):
    """the ribbon works like a file: rows scrape the leaf, worn front teeth fall off, new rows roll forward"""
    c = T.c
    grad(c, '#2a1f4a', '#140c2a')
    T.cx, T.cy, T.z = 540, 960, 1.0
    leaf(T, 540, 560, 1.4, bite=0.0)
    # scraped crumbs flying off the leaf edge
    rng = np.random.default_rng(3)
    for j in range(16):
        ph = (t*1.6 + j/16) % 1.0
        x0 = 420 + rng.uniform(-150, 250); y0 = 700 + ph*240
        T.dot(x0 + 30*math.sin(j + t), y0, 9 + 4*(1 - ph), LEAF)
    radula(T, 540, 1150, 620, 560, t, scroll=-t*2.2, n_cols=9, n_rows=8, tooth_s=1.15)
    # NEW arrow on the back end, worn teeth at the front edge
    a = back((u - 0.4)/0.3, 1.6)
    if a > 0.01:
        label(c, 'NEW TEETH', 540, 1530, 92, GOLD_, 0.02, a)
        T.stroke([(540, 1500), (540, 1440)], lw=14, col=GOLD_)
        T.shape([(510, 1450), (540, 1405), (570, 1450)], GOLD_, lw=5)
    label(c, 'LIKE A FILE!', 540, 300, 140, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

PUNCH_BG = ('#5cc85a', '#0b2a12')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    snail(T, 360, 1240, 0.62, 0.0, tongue=1.0)
    def inner():
        c.set_source_rgb(0.12, 0.05, 0.1); c.paint()
        radula(T, 560, 900, 400, 400, 0.0, scroll=0.0, n_cols=8, n_rows=8)
    magnifier(T, 560, 900, 220, inner)

def shots(K):
    P = dict(sub='THOUSANDS!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_RUNG[0] = K.at(1, 0.05); T_RUNG[1] = K.at(1, 0.55); T_RUNG[2] = K.S(2) + 0.25
    T_ZOOM[0] = K.at(6, 0.4)
    K.punch(0.0, 'MOST TEETH?!', **P)
    K.custom(K.S(0) + 0.8, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_count, sfx='swoop')
    K.custom(K.L(3), sh_wow, sfx='whistle_down')
    K.custom(K.L(4), sh_snail, sfx='swoop')
    K.custom(K.L(6), sh_zoom, sfx='swoop')
    K.custom(K.L(7), sh_file, sfx='swoop')
    K.sfx += [(T_RUNG[0], 'chime', 0.22), (T_RUNG[1], 'chime4', 0.24), (T_RUNG[2], 'chime4', 0.26),
              (K.S(3) + 0.1, 'pop2', 0.26), (K.at(4, 0.6), 'bubble', 0.22), (T_ZOOM[0] + 1.1, 'chime4', 0.3), (K.at(7, 0.3), 'pop', 0.2), (K.S(5) + 0.1, 'pop2', 0.22)]
    K.sfx += [(K.S(0) + 0.8 + 0.08*j, 'pop', 0.16) for j in range(4)]
    EXTRA_SFX[:] = [(T_ZOOM[0] + 1.05, S.impact(1.4), 0.2)]
    t_end = K.L(8); K.punch(t_end, 'MOST TEETH?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 250, 1450, 'SHARK!', '#3a7bd5', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 250, 1590, 'SNAIL!', '#e08a3a', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#5cc85a', '#0b2a12', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    snail(T, 330, 1330, 0.7, 0.3, tongue=1.0)
    def inner():
        c.set_source_rgb(0.12, 0.05, 0.1); c.paint()
        radula(T, 600, 960, 460, 460, 0.0, n_cols=8, n_rows=8)
    magnifier(T, 600, 960, 250, inner)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=2080, s=0.85))
    big_text(c, '1,000s OF', 540, 240, 190, max_w=1000)
    big_text(c, 'TEETH?!', 540, 440, 200, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 250, 760, 190, 'ON A SNAIL!', '#ff3d4f', -0.08)
