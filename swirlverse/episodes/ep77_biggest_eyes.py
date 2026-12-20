# SPINE: one eyeball sits on one fixed ruler and keeps INFLATING rung by rung (you 2.4 cm -> ostrich 5 -> blue whale 11 ->
# colossal squid 27 cm), so by the end it is a soccer ball, and we see WHY: in the black deep sea it spots a whale's glow.
"""EP77 - Which Animal Has the BIGGEST Eyes? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('BIGGEST EYE?!' / 'SOCCER-BALL SIZE!' + the squid eye next to a true-scale human eye)
and a seamless loop (loop=True).
Topic family: ANIMAL EYES / SIZE (first eye-size topic; reindeer eye COLOUR 12-02 was a different question).
Yesterday's last Short: Moon illusion (space / perception).
Experiment (one variable): ONE GROWING OBJECT ON A FIXED RULER. The same eyeball inflates on the same ruler at true
relative scale (30 px per cm) for every rung, so the ladder is watched as one continuous size change.
Compare the 20-60% retention with the Longest-life ladder (cake gauge) and Fastest-heart ladder.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 5, freshness 3 = 22/25.
Facts (checked 2026-12-21):
- Human adult eye ~24 mm: 'approximately 24.2 mm (transverse)' (J Ophthalmol 2014, PubMed 25431659);
  'anteroposterior diameter averaging 24 mm' (BioNumbers 109680 / Vaughan & Asbury). Shown as 2.4 cm / 1 in.
- Ostrich: eye 'can be up to 50 mm, which is larger than its brain' (Guinness, largest eyes for a land animal);
  '2 inches (5 cm) across' and eyes that 'dwarf their own brains' (IFLScience 2024); IFAW 'about 5 cm, largest of any
  land animal'.
- Blue whale: 'approximately 10.9 cm (4.3 in)', 'about the size of grapefruits', largest eyes on a living vertebrate
  (Guinness); IFAW 'about 11 centimeters'.
- Colossal squid: 'about 27 cm across - about the size of a soccer ball' (Te Papa); '10.6-inch-wide (27-centimeter-wide)'
  (National Geographic 2012, Nilsson et al. Current Biology); Guinness 27-28 cm.
- Why: a moving sperm whale 'disturbs tiny bioluminescent life-forms, creating a faintly glowing trail'; squid eyes
  'are able to detect even a faint glow the equivalent of a football field away' (National Geographic; NPR 2012).
Not used: horse eye (sources disagree, 34 mm vs 5 cm), exact glow distance in metres."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal has the biggest eyes?", cap="Which animal has the BIGGEST eyes?!", gap=0.25),
    dict(who=N, text="Your eye is about two point four centimeters wide. About one inch.",
         cap="YOUR eye is about 2.4 cm wide. About 1 INCH.", gap=0.12),
    dict(who=N, text="An ostrich? Five centimeters! Bigger than its brain!",
         cap="An OSTRICH? 5 cm! BIGGER than its BRAIN!", gap=0.12),
    dict(who=K_, text="Its eye is bigger than its brain?", cap="Its EYE is bigger than its BRAIN?!", gap=0.12),
    dict(who=N, text="A blue whale? Eleven centimeters. Like a grapefruit!",
         cap="A BLUE WHALE? 11 cm. Like a GRAPEFRUIT!", gap=0.12),
    dict(who=N, text="But the winner is the colossal squid. Twenty seven centimeters. As big as a soccer ball!",
         cap="But the WINNER is the COLOSSAL SQUID. 27 cm. As big as a SOCCER BALL!", gap=0.15),
    dict(who=N, text="In the dark deep sea, it can spot the faint glow a whale stirs up, from a football field away!",
         cap="In the dark deep sea, it can spot the faint GLOW a whale stirs up, from a FOOTBALL FIELD away!", gap=0.15),
    dict(who=K_, text="Ostrich eyes, or squid eyes?", cap="OSTRICH eyes, or SQUID eyes?!", gap=1.9),
]
META = dict(
    id='ep77_biggest_eyes', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Animal Has the BIGGEST Eyes? \U0001F300 #Swirlverse",
    description=("Which animal has the biggest eyes? \U0001F441\uFE0F Let's measure them on one ruler:\n"
                 "• Your eye: about 2.4 cm (1 inch) wide\n"
                 "• Ostrich: about 5 cm (2 in), the biggest eyes of any land animal, and bigger than its own brain!\n"
                 "• Blue whale: about 11 cm (4.3 in), like a grapefruit, the biggest of any animal with a backbone\n"
                 "• Colossal squid: about 27 cm (10.6 in), as big as a soccer ball, the biggest eyes ever measured\n"
                 "Why so big? Deep in the dark ocean, a swimming sperm whale makes tiny glowing sea creatures light up. "
                 "Scientists worked out that these giant eyes can spot that faint glow from about a football field away!\n"
                 "Ostrich eyes or squid eyes? \U0001F447 Send this to someone with big eyes!\n\n"
                 "Sources: Guinness World Records, Te Papa (Museum of New Zealand), National Geographic and NPR "
                 "(Nilsson et al. 2012, Current Biology), IFAW, IFLScience, Journal of Ophthalmology 2014.\n\n"
                 "#shorts #science #animals #funfacts #squid #swirlverse"),
    tags=['which animal has the biggest eyes', 'biggest eyes', 'colossal squid', 'colossal squid eye', 'ostrich eye',
          'blue whale eye', 'largest eye in the world', 'animal eyes', 'animal facts', 'fun facts', 'science shorts',
          'swirlverse', 'animation'],
    topic="which animal has the biggest eyes / eye-size ladder (you ~24 mm - J Ophthalmol 2014, BioNumbers; ostrich ~50 mm, bigger than its brain - Guinness, IFLScience, IFAW; blue whale ~10.9 cm grapefruit - Guinness, IFAW; colossal squid ~27 cm soccer ball - Te Papa, NatGeo/Nilsson 2012, Guinness; spots sperm-whale bioluminescence a football field away - NatGeo, NPR)",
    category='animals / eyes',
    hook="K.punch 'BIGGEST EYE?!' / 'SOCCER-BALL SIZE!' + squid eye beside a true-scale YOU eye at frame 0 -> hidden 4-rung lineup -> one eyeball INFLATES on one fixed ruler: you 2.4 -> ostrich 5 (x-ray: eye > brain) -> blue whale 11 -> colossal squid 27 -> deep sea: eye spots a whale's glowing trail -> punch frame with OSTRICH! / SQUID! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, PINK = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7ab8'
SC = 30.0                  # px per cm on the ruler (27 cm = 810 px)
RX0, RY = 100, 1500        # ruler left edge / top
SIZES = [(2.4, '#5aa0e0'), (5.0, '#3a2a1a'), (10.9, '#2a3550'), (27.0, '#f2b134')]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def eyeball(T, x, y, r, t, iris='#5aa0e0', look=(0.0, 0.0), pupil=0.48, veins=True):
    """cartoon eyeball of radius r (world px)"""
    lw = max(4, min(10, r/8))
    T.shape(ellipse_pts(x, y, r, r, 48), '#ffffff', shadow='#d6dbe8', shade_dir=(0.6, 0.7), shade_w=0.3, lw=lw)
    if veins and r > 60:
        for k in range(5):
            a = k*1.26 + 0.4; p0 = (x + 0.95*r*math.cos(a), y + 0.95*r*math.sin(a))
            p1 = (x + 0.75*r*math.cos(a + 0.12), y + 0.75*r*math.sin(a + 0.12)); p2 = (x + 0.62*r*math.cos(a - 0.05), y + 0.62*r*math.sin(a - 0.05))
            T.stroke([p0, p1, p2], lw=max(2, r/60), col='#ff8a9a')
    ix, iy = x + look[0]*r*0.35, y + look[1]*r*0.35
    T.shape(ellipse_pts(ix, iy, r*0.5, r*0.5, 40), iris, shadow=mixc(iris, '#000000', 0.3), shade_dir=(0.5, 0.6), shade_w=0.3, lw=lw)
    T.dot(ix, iy, r*0.5*pupil, '#120c18')
    T.dot(ix - r*0.16, iy - r*0.17, r*0.09, '#ffffff'); T.dot(ix + r*0.08, iy + r*0.12, r*0.04, '#ffffff')

def tentacles(T, x, y, r, t, n=6, col='#c8323f'):
    for i in range(n):
        a = math.pi*0.15 + i*math.pi*0.7/(n - 1)
        pts = []
        for k in range(9):
            q = k/8; rr = r*(0.85 + 0.75*q)
            aa = a + 0.25*math.sin(t*2.2 + i + q*3)*q
            pts.append((x + rr*math.cos(aa), y + rr*math.sin(aa)))
        T.stroke(pts, lw=r*0.16 + 10); T.stroke(pts, lw=r*0.16, col=col)
        for k in range(2, 8, 2): T.dot(*pts[k], r*0.03 + 2, '#ffd0d6')

def ruler(T, t, cm=28):
    T.shape(rect(RX0 - 30, RY, cm*SC + 60, 92), '#ffd86b', shadow='#e3b23c', shade_dir=(0, 1), shade_w=0.3, lw=8)
    c = T.c
    for i in range(cm + 1):
        x = RX0 + i*SC; h = 40 if i % 5 == 0 else 20
        T.stroke([(x, RY), (x, RY + h)], lw=4 if i % 5 == 0 else 3)
    for i in range(0, cm + 1, 5):
        label(c, str(i), *T.xf((RX0 + i*SC, RY + 66)), 48*T.z, '#2b2735', 0, 1.0, lw=0.1)
    label(c, 'CM', *T.xf((RX0 + cm*SC + 2, RY + 66)), 40*T.z, '#2b2735', 0, 1.0, lw=0.1)

def size_at(t, times):
    """eyeball diameter (cm) at time t, inflating between rungs"""
    d = SIZES[0][0]
    for i, t0 in enumerate(times):
        if t >= t0 and i > 0:
            d = SIZES[i - 1][0] + (SIZES[i][0] - SIZES[i - 1][0])*back((t - t0)/0.55, 1.4)
    return d

def tag(c, t, t0, txt, sub='', col=GOLD_):
    if t >= t0:
        label(c, txt, 540, 270, 170 if len(txt) < 10 else 1600/len(txt), col, -0.03, back((t - t0)/0.25, 1.8))
        if sub: label(c, sub, 540, 430, 72 if len(sub) < 18 else 1250/len(sub), '#ffffff', 0.02, back((t - t0 - 0.15)/0.25, 1.7))

# ------------------------------------------------------------------ animals (backdrops)
def ostrich_head(T, x, y, s, t, xray=0.0):
    bob = 6*math.sin(t*3)
    neck = [(x + 60*s, y + 700*s), (x + 40*s, y + 350*s), (x, y + 120*s + bob)]
    T.stroke(neck, lw=110*s + 16); T.stroke(neck, lw=110*s, col='#e8b9a6')
    T.shape(ellipse_pts(x, y + bob, 190*s, 150*s, 36), '#e8b9a6', shadow='#cf9a86', shade_dir=(0.5, 0.6), lw=9)
    T.shape([(x - 150*s, y + 10*s + bob), (x - 330*s, y + 40*s + bob), (x - 330*s, y + 70*s + bob), (x - 140*s, y + 80*s + bob)], '#f2a65a', lw=8)
    for k in range(7): T.stroke([(x - 120*s + k*40*s, y - 140*s + bob), (x - 110*s + k*40*s, y - 200*s + bob + 12*math.sin(k))], lw=5, col='#4a3a3a')
    if xray > 0:
        T.shape(ellipse_pts(x, y + bob, 190*s, 150*s, 36), '#1d3b6a', lw=9, alpha=0.85*xray)
        T.shape(ellipse_pts(x + 95*s, y - 10*s + bob, 52*s, 40*s, 24), '#ff9ec7', shadow='#e3709f', lw=6, alpha=xray)   # small brain
        for k in range(3): T.stroke([(x + 60*s + k*22*s, y - 40*s + bob), (x + 75*s + k*22*s, y + 20*s + bob)], lw=3, col='#c9507f', alpha=xray)
    eyeball(T, x - 40*s, y - 10*s + bob, 70*s, t, '#3a2a1a', look=(-0.5, 0.0), veins=False)

def blue_whale(T, x, y, s, t):
    b = 8*math.sin(t*1.4)
    body = ellipse_pts(x, y, 520*s, 130*s, 50)
    T.shape(body, '#5a7fb0', shadow='#3f5f8c', shade_dir=(0, 1), shade_w=0.35, lw=10)
    T.shape([(x + 480*s, y - 10*s + b), (x + 640*s, y - 120*s + b), (x + 600*s, y + b), (x + 640*s, y + 110*s + b)], '#4a6c9c', lw=9)
    for k in range(6): T.stroke([(x - 460*s + k*30*s, y + 60*s), (x - 300*s + k*30*s, y + 110*s)], lw=4, col='#9fc0e6')
    T.dot(x - 330*s, y - 10*s, 14*s, '#120c18')
    T.shape([(x - 80*s, y + 80*s), (x + 40*s, y + 200*s + b), (x + 40*s, y + 90*s)], '#3f5f8c', lw=8)

def sperm_whale(T, x, y, s, t, glow=1.0):
    if glow > 0:
        rng = np.random.default_rng(5)
        for i in range(70):
            dx, dy = rng.uniform(-60, 620), rng.uniform(-150, 150)
            tw = 0.5 + 0.5*math.sin(t*5 + i)
            T.c.arc(*T.xf((x + dx*s, y + dy*s)), (5 + 6*tw)*s*T.z, 0, 2*math.pi); T.c.set_source_rgba(0.45, 0.95, 1.0, 0.75*glow*tw); T.c.fill()
        T.glow(x + 260*s, y, 330*s, '#5fe8ff', rings=((1.3, 0.10*glow), (1.0, 0.12*glow)))
    T.shape([(x - 300*s, y - 90*s), (x - 60*s, y - 110*s), (x + 220*s, y - 60*s), (x + 320*s, y), (x + 220*s, y + 60*s), (x - 60*s, y + 100*s), (x - 300*s, y + 70*s)],
            '#3a4866', lw=7)
    T.shape([(x + 310*s, y), (x + 400*s, y - 70*s), (x + 380*s, y), (x + 400*s, y + 70*s)], '#3a4866', lw=7)

def squid(T, x, y, r, t):
    """colossal squid face-on: red mantle behind, arms below, the giant eye in front"""
    T.shape(ellipse_pts(x + 0.35*r, y - 0.55*r, 0.95*r, 1.25*r, 40), '#b8283a', shadow='#8e1a2a', shade_dir=(0.7, 0.3), shade_w=0.3, lw=9)
    tentacles(T, x, y, r, t)
    eyeball(T, x, y, r, t, '#f2b134', look=(0.2, -0.05), pupil=0.62)

# ------------------------------------------------------------------ shots
T_RUNG = [0.0, 0.0, 0.0, 0.0]

def sh_lineup(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.04 - 0.04*ease(u/2)
    grad(T.c, '#2a1f4a', '#4a2f7a')
    T.shape(rect(-100, 1220, 1300, 60), '#8a6a4a', shadow='#6a4a2a', shade_dir=(0, 1), lw=8)
    xs, ds = (130, 255, 440, 770), (2.4, 5.0, 10.9, 27.0)
    for i, (x, d) in enumerate(zip(xs, ds)):
        r = d*12/2; k = back((u + 0.1 - 0.07*i)/0.25, 1.6)
        if k <= 0.01: continue
        c = T.c; X, Y = T.xf((x, 1215 - r)); c.save(); c.translate(X, Y); c.scale(k, k)
        c.arc(0, 0, r*T.z, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.12); c.fill_preserve()
        c.set_dash([14, 10]); c.set_line_width(6); c.set_source_rgb(1, 1, 1); c.stroke(); c.set_dash([]); c.restore()
        label(c, 'YOU' if i == 0 else '?', X, Y + (0 if i else -r - 50), 60 if i == 0 else max(60, r*0.9), '#ffffff' if i else GOLD_, 0, k)
    K.kiko(T, t, **pose('confused', 'shrug', x=820, y=1900, s=0.62, look=(-0.6, -0.4)))
    label(T.c, 'BIGGEST EYES?', 540, 300, 140, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def sh_ruler(K, T, t, u):
    d = size_at(t, T_RUNG); r = d*SC/2
    i = max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])
    T.cx, T.cy, T.z = 540, 960, 1.0
    c = T.c
    bgs = [('#ffe9c9', '#ffd6a0'), ('#ffd98a', '#e7a95a'), ('#3fa0e0', '#0d4f8a'), ('#1a2a6a', '#050b24')]
    grad(c, *bgs[i])
    if i == 0:
        K.kiko(T, t, **pose('happy', 'point', x=860, y=1460, s=0.5, look=(-0.9, 0.3)))
    elif i == 1:
        ostrich_head(T, 800, 760, 0.95, t)
    elif i == 2:
        blue_whale(T, 640, 760, 0.75, t)
    if i == 3:
        squid(T, RX0 + r, RY - r - 6, r, t)
    else:
        eyeball(T, RX0 + r, RY - r - 6, r, t, SIZES[i][1], look=(0.5, -0.2) if i == 0 else (0.0, 0.0), veins=i > 0)
    ruler(T, t)
    tags = [('2.4 CM', 'YOU = 1 INCH'), ('5 CM!', 'OSTRICH = 2 IN'), ('11 CM!', 'BLUE WHALE = GRAPEFRUIT'), ('27 CM!', 'SQUID = SOCCER BALL')]
    tag(c, t, T_RUNG[i], *tags[i], col=GOLD_ if i < 3 else RED)
    # bracket arrow showing the diameter
    if t > T_RUNG[i] + 0.4:
        y = RY - 2*r - 40 if i < 3 else 600
        if i < 3:
            T.stroke([(RX0, y), (RX0 + 2*r, y)], lw=6, col='#ffffff'); T.stroke([(RX0, y - 18), (RX0, y + 18)], lw=6, col='#ffffff'); T.stroke([(RX0 + 2*r, y - 18), (RX0 + 2*r, y + 18)], lw=6, col='#ffffff')

def sh_xray(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.05*u
    grad(T.c, '#0d1b3a', '#1d3b6a')
    xr = ease((u - 0.2)/0.5)
    ostrich_head(T, 470, 900, 1.9, t, xray=xr)
    if xr > 0.5:
        label(T.c, 'EYE', 300, 1180, 90, GOLD_, -0.04, back((u - 0.6)/0.25, 1.7))
        label(T.c, 'BRAIN', 720, 650, 80, PINK, 0.04, back((u - 0.9)/0.25, 1.7))
    K.kiko(T, t, **pose('shock', 'hands_head', x=880, y=1900, s=0.55, look=(-0.8, -0.6), jit=jitter(t, 4)))
    label(T.c, 'EYE > BRAIN!', 540, 290, 150, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def sh_deep(K, T, t, u):
    T.cx, T.cy, T.z = 540 + 40*ease(u/4), 960, 1.0
    c = T.c; grad(c, '#06122e', '#000108')
    rng = np.random.default_rng(11)
    for i in range(30):
        x0 = rng.uniform(0, 1080); y0 = (rng.uniform(0, 1920) - t*30) % 1920
        c.arc(x0, y0, 3, 0, 2*math.pi); c.set_source_rgba(0.6, 0.9, 1, 0.25); c.fill()
    g = ease((u - 0.2)/0.9)
    sperm_whale(T, 640, 720, 0.85, t, glow=g)
    squid(T, 260, 1160, 190, t)
    if g > 0.3:
        c.set_dash([24, 18]); X0, Y0 = T.xf((360, 1060)); X1, Y1 = T.xf((420, 760))
        c.move_to(X0, Y0); c.line_to(X1, Y1); c.set_line_width(7); c.set_source_rgba(1, 0.85, 0.3, g); c.stroke(); c.set_dash([])
        label(c, 'FOOTBALL FIELD', 540, 1460, 92, GOLD_, -0.02, back((u - 1.4)/0.25, 1.7))
        label(c, 'AWAY!', 540, 1570, 92, '#ffffff', 0.02, back((u - 1.6)/0.25, 1.7))
    label(c, 'SPOTS THE GLOW!', 540, 290, 120, ICE, -0.03, back((u + 0.05)/0.25, 1.6))

PUNCH_BG = ('#3a7bd5', '#0b1030')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    squid(T, 380, 1050, 280, 0.0)
    eyeball(T, 880, 700, 25, 0.0, '#5aa0e0', veins=False)          # true scale: 2.4 / 27 of the squid eye
    label(T.c, 'YOU', *T.xf((880, 630)), 56, GOLD_, 0)

def shots(K):
    P = dict(sub='SOCCER-BALL SIZE!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_RUNG[0] = K.at(1, 0.15); T_RUNG[1] = K.at(2, 0.18); T_RUNG[2] = K.at(4, 0.18); T_RUNG[3] = K.at(5, 0.42)
    K.punch(0.0, 'BIGGEST EYE?!', **P)
    K.custom(K.S(0) + 0.8, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_ruler, sfx='swoop')
    K.custom(K.L(3), sh_xray, sfx='whistle_down')
    K.custom(K.L(4), sh_ruler, sfx='swoop')
    K.custom(K.L(6), sh_deep, sfx='swoop')
    K.sfx += [(T_RUNG[0], 'chime', 0.22), (T_RUNG[1], 'chime4', 0.24), (T_RUNG[2], 'chime4', 0.24), (T_RUNG[3], 'chime4', 0.28),
              (K.S(3) + 0.6, 'pop2', 0.26), (K.at(6, 0.35), 'bubble', 0.26), (K.at(6, 0.6), 'chime', 0.2)]
    K.sfx += [(K.S(0) + 0.8 + 0.07*j, 'pop', 0.16) for j in range(4)]
    EXTRA_SFX[:] = [(T_RUNG[3] - 0.1, S.impact(1.4), 0.2)]
    t_end = K.L(7); K.punch(t_end, 'BIGGEST EYE?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1585)
        poll_chip(T.c, 270, 610, 'OSTRICH!', '#e08a2a', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 270, 750, 'SQUID!', '#d4253a', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a7bd5', '#0b1030', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    squid(T, 400, 1150, 300, 0.3)
    eyeball(T, 900, 820, 27, 0.0, '#5aa0e0', veins=False)
    label(c, 'YOUR EYE', 880, 740, 52, GOLD_, 0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=860, y=2050, s=0.85))
    big_text(c, 'BIGGEST', 540, 240, 190, max_w=1000)
    big_text(c, 'EYE EVER?!', 540, 440, 190, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 280, 700, 200, 'SOCCER BALL!', '#ff3d4f', -0.08)
