# SPINE: ONE sheet of wrapping paper keeps doubling with every fold, so its stack shoots past Kiko, past Everest,
# into space and past the Moon at fold 42 - until Kiko tries it for real and his wad jams at fold 7 (record: 12).
"""EP89 - How Many FOLDS to Reach the Moon? (Short, FORMATS.md §4d LADDER, doubling ladder + reality twist)
Mandatory K.punch frame 0 ('42 FOLDS = MOON?!' / 'JUST PAPER!' + wrapping-paper tower from Earth to the Moon)
and a seamless loop (loop=True).
Topic family: MATH / EXPONENTIAL GROWTH (first doubling topic). Different family from today's earlier Short
(ep88 fastest animal: animals / speed) and from the LONG (fireworks: chemistry). Boxing-Day hook: everyone has
leftover wrapping paper on 25-26 Dec.
Experiment (one variable): LIVE FOLD COUNTER driving a log zoom-out. A single readout (FOLD n + height) counts up
continuously while the camera pulls back 1 cm -> 440,000 km, instead of discrete rung reveals.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 5, freshness 3 = 22/25.
People wonder: 'how many times can you fold a paper' / 'fold paper 42 times moon' are classic searches; Guinness
ran a myth-bust news story in Oct 2025. Fresh angle: wrapping paper + the ladder + 'try it' reality check.
Facts (checked 2026-12-25):
- A sheet of paper is about 0.1 mm thick (Scientific American; Big Think / Ethan Siegel 2014: 500-sheet ream ~5 cm).
- Each fold doubles the thickness: 0.1 mm x 2^n (Scientific American, Big Think).
- 7 folds: 0.1 mm x 128 = 12.8 mm (~1.3 cm, ~1/2 in) (arithmetic).
- 27 folds: x 134,217,728 = 13.4 km (8.3 mi), taller than Everest (8,849 m) (arithmetic; Big Think's 20-fold
  Everest figure is an arithmetic slip, 20 folds = ~105 m per Scientific American, so not used).
- 30 folds: ~107 km (67 mi), past the 100 km edge of space (Scientific American: 'over 107 km').
- 42 folds: ~440,000 km, past the Moon (~384,000 km) (Scientific American, Big Think: '42 foldings').
- Reality: the record is 12 folds (Guinness World Records record + Oct 2025 news; Scientific American: 2001,
  12 folds, 1,200 m of paper); each new fold needs about 4x the length (Guinness 2025). An unofficial 13 (NPR 2011)
  is not used. No record-holder named."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Can folding paper really reach the Moon?", cap="Can FOLDING PAPER reach the MOON?!", gap=0.4),
    dict(who=N, text="Every fold doubles it. Seven folds? About one centimeter.",
         cap="Every fold DOUBLES it! 7 folds: about 1 CM (1/2 IN)", gap=0.35),
    dict(who=N, text="Twenty seven folds, taller than Mount Everest!", cap="27 folds: 13 KM (8 MI), taller than EVEREST!", gap=0.1),
    dict(who=N, text="Thirty folds, it's in space!", cap="30 folds: 107 KM (67 MI), into SPACE!", gap=0.1),
    dict(who=N, text="And forty two folds? Past the Moon!", cap="42 folds: 440,000 KM, PAST the MOON!", gap=0.45),
    dict(who=K_, text="Easy! Let me try!", cap="EASY! Let me TRY!", gap=0.3),
    dict(who=N, text="Good luck! The real world record is only twelve folds.", cap="Good luck! The real RECORD: just 12 FOLDS!", gap=0.45),
    dict(who=K_, text="Would you fold to the Moon, or fly there?", cap="FOLD IT or FLY IT?!", gap=2.2),
]
META = dict(
    id='ep89_fold_to_moon', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How Many FOLDS to Reach the Moon? \U0001F300 #Swirlverse",
    description=("How many times would you fold paper to reach the Moon? \U0001F319 Every fold DOUBLES the thickness (a sheet is about 0.1 mm):\n"
                 "• 7 folds: about 1.3 cm (1/2 in)\n"
                 "• 27 folds: about 13 km (8 mi), taller than Mount Everest\n"
                 "• 30 folds: about 107 km (67 mi), past the edge of space\n"
                 "• 42 folds: about 440,000 km, past the Moon (384,000 km away)\n"
                 "But in real life, each new fold needs about 4x more paper, so the world record is just 12 folds!\n"
                 "Would you fold to the Moon or fly there? \U0001F447 Send this to whoever is folding the wrapping paper.\n\n"
                 "Sources: Scientific American, Big Think (Ethan Siegel), Guinness World Records.\n\n"
                 "#shorts #science #math #moon #funfacts #swirlverse"),
    tags=['fold paper to the moon', 'how many times can you fold paper', 'fold paper 42 times', 'paper folding',
          'exponential growth', 'math facts', 'moon distance', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="how many folds to reach the moon / paper-folding doubling ladder (paper ~0.1 mm, each fold doubles - Scientific American, Big Think; 7 folds ~1.3 cm, 27 folds 13.4 km > Everest, 30 folds ~107 km space - Sci Am + arithmetic; 42 folds ~440,000 km past the Moon - Sci Am, Big Think; real record 12 folds, each fold needs ~4x the length - Guinness 2025, Sci Am)",
    category='math / exponential growth',
    hook="K.punch '42 FOLDS = MOON?!' / 'JUST PAPER!' + wrapping-paper tower from a small Earth to the Moon -> table close-up: sheet folds 0->7 with a live FOLD counter + thickness (1.3 CM) -> ONE log zoom-out with a live FOLD counter: 27 (Everest) -> 30 (space line) -> 42 (past the Moon), sky turns to space, Kiko shrinks to a dot, hidden 4-row board fills -> Kiko jams a fat wad at fold 7, RECORD: 12 FOLDS stamp -> punch frame with FOLD / FLY chips (loop=True)",
)
GOLD_, RED, GREEN, CYAN = '#ffd43b', '#ff3d4f', '#2f9e44', '#4fd8ff'
PAPER, PAPER2 = '#e03131', '#ffd43b'
G = 1440                      # ground line
TX = 330                      # tower x
TH0 = 0.0001                  # paper thickness, m
R_E, MOON_D, MOON_R = 6371e3, 384400e3, 1737e3
RUNGS = [('7', 0.0128, '1.3 CM'), ('27', 13421.8, 'EVEREST'), ('30', 107374.0, 'SPACE'), ('42', 4.398e8, 'MOON')]
T_R = [0.0]*4

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def stars(c, a):
    if a <= 0.01: return
    for i in range(70):
        x = (i*397.3) % 1080; y = (i*211.7) % 1400
        r = 2 + (i % 3)
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.8*a); c.fill()

def fmt_h(h):
    if h < 0.01: return '{:.1f} MM'.format(h*1000)
    if h < 1: return '{:.1f} CM'.format(h*100)
    if h < 1000: return '{} M'.format(int(round(h)))
    km = h/1000
    if km < 100: return '{:.0f} KM'.format(km) if km >= 10 else '{:.1f} KM'.format(km)
    return '{:,} KM'.format(int(round(km, -3 if km > 10000 else 0)))

def tower(T, x, base, hpx, w=26):
    """striped wrapping-paper stack"""
    c = T.c
    if hpx < 1: return
    top = base - hpx
    c.save(); c.rectangle(x - w/2, top, w, hpx); c.set_source_rgb(*hexc(PAPER)[:3]); c.fill()
    n = int(min(hpx/24, 400))
    for k in range(n):
        y = base - (k + 0.5)*hpx/max(n, 1)
        c.rectangle(x - w/2, y - 3, w, 6); c.set_source_rgb(*hexc(PAPER2)[:3]); c.fill()
    c.rectangle(x - w/2, top, w, hpx); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke(); c.restore()

def everest(T, x, base, ppm):
    h = 8849*ppm
    if h < 4 or h > 6000: return
    w = h*2.2
    T.shape([(x - w/2, base), (x - w*0.08, base - h*0.96), (x, base - h), (x + w*0.12, base - h*0.9), (x + w/2, base)], '#8f8fa8',
            shadow='#6a6a84', shade_dir=(1, 0), shade_w=0.4, lw=clamp(h/40, 2, 8))
    T.shape([(x - w*0.16, base - h*0.7), (x - w*0.08, base - h*0.96), (x, base - h), (x + w*0.12, base - h*0.9), (x + w*0.2, base - h*0.68),
             (x + w*0.05, base - h*0.76), (x - w*0.05, base - h*0.66)], '#ffffff', lw=clamp(h/50, 1.5, 6))

def house(T, x, base, ppm):
    w, h = 10*ppm, 6*ppm
    if w < 3 or w > 3000: return
    lw = clamp(w/30, 1.5, 6)
    T.shape(rect(x - w/2, base - h, w, h), '#e8a65a', shadow='#c07a38', shade_dir=(1, 0), lw=lw)
    T.shape([(x - w*0.6, base - h), (x, base - h - 3.5*ppm), (x + w*0.6, base - h)], '#c92a3a', lw=lw)

def view_of(t):
    """returns (h_m, view_m) at time t in the zoom shot"""
    keys = [(-1.0, RUNGS[0][1])] + [(T_R[j], RUNGS[j][1]) for j in range(1, 4)]
    h = RUNGS[0][1]; vh = 3.0
    for j in range(1, len(keys)):
        t0 = keys[j][0]
        if t >= t0:
            u = ease((t - t0)/1.1)
            uc = ease((t - t0 - 0.25)/1.1)
            h = math.exp(math.log(keys[j - 1][1])*(1 - u) + math.log(keys[j][1])*u)
            v0 = 3.0 if j == 1 else keys[j - 1][1]*1.25
            vh = math.exp(math.log(v0)*(1 - uc) + math.log(keys[j][1]*1.25)*uc)
    return h, vh

def board(c, reveal, hl=-1, a=1.0):
    x0, y0, w = 600, 120, 450
    h = 92 + 74*4
    c.save(); c.rectangle(x0, y0, w, h); c.set_source_rgba(0.06, 0.08, 0.2, 0.86*a); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(7); c.stroke(); c.restore()
    label(c, 'FOLDS = ?', x0 + w/2, y0 + 50, 56, CYAN, 0, a)
    for j, (n, m, tg) in enumerate(RUNGS):
        yy = y0 + 125 + 74*j
        label(c, n, x0 + 80, yy, 50, GOLD_ if j == hl else '#ffffff', 0, a)
        label(c, tg if j <= reveal else '?', x0 + 290, yy, 48, (RED if j == 3 else GOLD_) if j <= reveal else '#ffffff', 0, a)

def counter(c, fold, h, x=40, y=200):
    """the live FOLD n + height readout"""
    c.save(); c.rectangle(x - 10, y - 70, 440, 200); c.set_source_rgba(0.06, 0.08, 0.2, 0.8); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); c.restore()
    label(c, 'FOLD {}'.format(fold), x + 210, y - 5, 76, GOLD_, 0, 1.0)
    label(c, fmt_h(h), x + 210, y + 80, 62, '#ffffff', 0, 1.0)

def kiko_dot(T, c, x, base):
    T.shape(ellipse_pts(x, base - 12, 9, 13, 12), '#ff8a1f', lw=3)
    T.shape(ellipse_pts(x, base - 30, 7, 7, 12), '#f2d2b0', lw=3)

def world(K, T, t, h, view, rv, hl, kpose=None):
    c = T.c
    sk = clamp((math.log10(view) - 3.3)/1.6)
    grad(c, mixc('#3b6fd8', '#05081c', sk), mixc('#b8dcff', '#141a44', sk))
    stars(c, sk)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ppm = (G - 420)/view
    # Earth: big circle whose top is the ground line
    re = max(R_E*ppm, 45)
    if re < 5000:
        c.save(); c.arc(TX, G + re, re, 0, 2*math.pi); c.set_source_rgb(*hexc('#2f9e44')[:3]); c.fill_preserve()
        c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke(); c.restore()
        if re < 400:
            c.save(); c.arc(TX, G + re, re*0.6, 3.6, 5.2); c.set_source_rgba(0.2, 0.5, 0.95, 0.9); c.set_line_width(re*0.35); c.stroke(); c.restore()
    else:
        T.shape([(-40, G), (1120, G), (1120, 1940), (-40, 1940)], '#8fd18a', shadow='#5fae5a', shade_dir=(0, 1), lw=8)
    # reference objects
    if ppm > 0.004: house(T, 880, G, ppm)
    everest(T, 760, G, ppm)
    if view > 30000:
        ys = G - 100000*ppm
        sa = clamp((view - 30000)/40000)*clamp((3e6 - view)/2e6)
        if sa > 0.01 and ys > 300:
            c.save(); c.set_dash([26, 16]); c.set_line_width(7); c.set_source_rgba(0.3, 0.9, 1.0, sa)
            c.move_to(0, ys); c.line_to(1080, ys); c.stroke(); c.restore()
            label(c, 'SPACE 100 KM', 800, ys + 50, 52, CYAN, 0, sa)
    if view > 4e7:
        mr = max(MOON_R*ppm, 45); my = G - MOON_D*ppm
        ma = clamp((view - 4e7)/8e7)
        T.shape(ellipse_pts(TX + 90, my, mr, mr, 30), '#e9ecef', shadow='#adb5bd', shade_dir=(1, 0.3), lw=6, alpha=ma)
        label(c, 'MOON', TX + 250, my, 58, '#ffffff', 0, ma)
        if re < 100: label(c, 'EARTH', TX + 150, G + 40, 50, '#ffffff', 0, ma)
    tower(T, TX, G, h*ppm)
    # Kiko 1.2 m
    kpx = 1.2*ppm
    if kpx > 60:
        K.kiko(T, t, **dict(kpose or pose('excited', 'arms_up', look=(-0.5, -0.5)), x=TX + 60 + kpx*0.35, y=G + 6, s=kpx/680))
    elif kpx > 0.3:
        kiko_dot(T, c, TX + 40, G)
        c.save(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.move_to(TX + 140, G - 130); c.line_to(TX + 52, G - 40); c.stroke(); c.restore()
        label(c, 'KIKO', TX + 170, G - 165, 48, '#ff8a1f', 0, 1.0)
    fold = int(round(math.log2(h/TH0)))
    counter(c, fold, h)
    board(c, rv, hl)

def sh_zoom(K, T, t, u):
    h, view = view_of(t)
    rv = 0
    for j in range(1, 4):
        if t > T_R[j] + 1.0: rv = j
    world(K, T, t, h, view, rv, rv, pose('shock', 'hands_head', look=(-0.5, -0.7), o=0.6) if t > T_R[1] else None)

def table(T):
    T.shape([(-40, 1300), (1120, 1300), (1120, 1380), (-40, 1380)], '#b07a45', shadow='#8a5a2b', shade_dir=(0, 1), lw=8)
    T.shape([(-40, 1380), (1120, 1380), (1120, 1940), (-40, 1940)], '#6b4a8a', lw=8)

def folded(T, x, base, n, wob=0.0):
    """side view of the sheet after n folds: width shrinks, height doubles (3 px per layer)"""
    c = T.c
    w = 760*0.72**n; layers = 2**n; hp = 3.0*layers
    if n == 0: hp = 8
    T.shape(rect(x - w/2 + wob, base - hp, w, hp), PAPER, lw=6)
    step = max(1, layers//16)
    for k in range(0, layers, step):
        y = base - (k + 0.5)*hp/layers
        c.rectangle(x - w/2 + 4 + wob, y - 1.5, w - 8, 3); c.set_source_rgba(*hexc(PAPER2)[:3], 0.9); c.fill()
    return hp

def sh_table(K, T, t, u):
    c = T.c
    grad(c, '#ff9ec7', '#ffd6a8')
    for i in range(8):
        c.rectangle(0, 120 + 160*i, 1080, 50); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
    T.cx, T.cy, T.z = 540, 960, 1.0
    table(T)
    t1 = K.at(1, 0.2); t2 = K.at(1, 0.75)
    n = 0 if t < t1 else min(7, 1 + int((t - t1)/((t2 - t1)/7)))
    hp = folded(T, 360, 1300, n)
    K.kiko(T, t, **pose('excited' if n < 7 else 'shock', 'point' if n else 'rest', x=860, y=1310, s=0.9, look=(-0.7, 0.2)))
    if n:
        fp = (t - t1) % ((t2 - t1)/7) if n < 7 else 1
        label(c, 'x2!', 360, 1300 - hp - 70, 80, GOLD_, -0.05, back(fp/0.15, 1.8) if n < 7 else 0.0)
    counter(c, n, TH0*2**n if n else TH0, x=150, y=420)
    if n == 7:
        label(c, '= 1.3 CM!', 400, 780, 110, '#ffffff', 0.03, back((t - t2)/0.25, 1.8))

def wad(T, x, base, sq, shake):
    """fat 7-fold wad: thick rounded block with curved fold edges"""
    w, h = 300 - 40*sq, 190 + 30*sq
    T.shape(rect(x - w/2 + shake, base - h, w, h), PAPER, shadow='#a61e2a', shade_dir=(1, 0), lw=8)
    for k in range(1, 7):
        y = base - h*k/7
        T.stroke([(x - w/2 + 10 + shake, y), (x + shake, y + 6*math.sin(k)), (x + w/2 - 10 + shake, y)], lw=5, col=PAPER2)
    T.shape(ellipse_pts(x + w/2 + shake, base - h/2, 26, h/2, 20, -math.pi/2, math.pi/2), '#c92a3a', lw=6)

def sh_try(K, T, t, u):
    c = T.c
    grad(c, '#ff9ec7', '#ffd6a8')
    T.cx, T.cy, T.z = 540, 960, 1.05
    table(T)
    push = 0.5 + 0.5*math.sin(t*14)
    shake = 8*math.sin(t*37) if t < K.S(6) + 0.3 else 0
    wad(T, 330, 1300, push if t < K.S(6) + 0.3 else 0, shake)
    tried = t > K.S(6)
    K.kiko(T, t, **pose('worried' if not tried else 'shock', 'shrug' if not tried else 'hands_head', x=760, y=1320, s=0.95, look=(-0.7, 0.3)))
    label(c, 'FOLD 8?!', 330, 980, 100, '#ffffff', -0.04, 1.0 if not tried else 0.0)
    if tried:
        k = back((t - K.S(6))/0.25, 1.8)
        c.save(); c.translate(540, 430); c.rotate(-0.08); c.scale(k, k)
        c.rectangle(-380, -110, 760, 220); c.set_source_rgba(1, 0.24, 0.3, 0.95); c.fill_preserve()
        c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); c.restore()
        label(c, 'RECORD: 12 FOLDS', 540, 430, 84, '#ffffff', -0.08, k)
        label(c, 'NOT 42!', 330, 1000, 90, GOLD_, 0.04, back((t - K.S(6) - 0.5)/0.25, 1.8))

PUNCH_BG = ('#2f4fb8', '#05081c')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    stars(c, 0.8)
    ex, ey, er = 300, 1560, 150
    T.shape(ellipse_pts(TX, ey, er, er, 40), '#2f9e44', lw=8)
    c.save(); c.arc(TX, ey, er*0.6, 3.6, 5.2); c.set_source_rgba(0.2, 0.5, 0.95, 0.9); c.set_line_width(er*0.35); c.stroke(); c.restore()
    T.shape(ellipse_pts(TX + 70, 770, 80, 80, 30), '#e9ecef', shadow='#adb5bd', shade_dir=(1, 0.3), lw=7)
    tower(T, TX, ey - er + 4, 560, w=30)
    label(c, 'MOON', TX + 230, 760, 56, '#ffffff', 0, 1.0)
    label(c, 'EARTH', TX, ey + 10, 50, '#ffffff', 0, 1.0)

def shots(K):
    T_R[1] = K.at(2, 0.1); T_R[2] = K.at(3, 0.05); T_R[3] = K.at(4, 0.3)
    P = dict(sub='JUST PAPER!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, '42 FOLDS = MOON?!', **P)
    K.custom(K.S(0) + 1.1, sh_table, sfx='swoop')
    K.custom(K.L(2), sh_zoom, sfx='swoop')
    K.custom(K.L(5), sh_try, sfx='swoop')
    t1 = K.at(1, 0.2); t2 = K.at(1, 0.75)
    K.sfx += [(t1 + (t2 - t1)*k/7, 'pop', 0.16) for k in range(7)]
    K.sfx += [(t2 + 0.05, 'chime', 0.2)]
    K.sfx += [(T_R[j] + 1.0, 'chime4', 0.2 + 0.02*j) for j in range(1, 4)]
    K.sfx += [(T_R[j], 'swoop', 0.12) for j in range(1, 4)]
    K.sfx += [(K.S(6) + 0.02, 'pop2', 0.26)]
    t_end = K.L(7); K.punch(t_end, '42 FOLDS = MOON?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 790, 860, 'FOLD!', '#ff3d4f', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 790, 1000, 'FLY!', '#4f7dff', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#2f4fb8', '#05081c', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    stars(c, 0.7)
    ey, er = 1700, 170
    T.shape(ellipse_pts(TX, ey, er, er, 40), '#2f9e44', lw=8)
    c.save(); c.arc(TX, ey, er*0.6, 3.6, 5.2); c.set_source_rgba(0.2, 0.5, 0.95, 0.9); c.set_line_width(er*0.35); c.stroke(); c.restore()
    T.shape(ellipse_pts(TX + 80, 720, 95, 95, 30), '#e9ecef', shadow='#adb5bd', shade_dir=(1, 0.3), lw=7)
    tower(T, TX, ey - er + 4, ey - er + 4 - 720, w=36)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=800, y=1900, s=0.8, o=0.85, look=(-0.85, -0.6), blink=False))
    big_text(c, 'FOLD PAPER', 540, 230, 160, max_w=980)
    big_text(c, '42 TIMES?!', 540, 420, 170, hl=0, hl_col=GOLD_, max_w=960)
    emoji_burst(c, 770, 1020, 120, 'MOON!', '#ff3d4f', 0.08)
