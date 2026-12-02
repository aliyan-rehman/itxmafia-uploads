"""EP30 - Why do reindeer eyes turn blue in winter? (Short, WHY format with a parallel-world test, built with shortkit)
Format: WHY (everyday-ish mystery, seasonal December hook for the US audience) + portal test ("gold-eyes-all-year world").
Topic family: animal senses / seasonal (yesterday's Shorts were Earth/climate, joints and brain, so this is a different family).
Gate score: curiosity 5 (eyes that change colour is a strong stop-scroll), relatable 4 (December / holiday season, reindeer
everyone knows; no named characters), visual 5 (gold vs blue eye shine, dark Arctic, eye cross-section, UV snow view),
fact certainty 4 (peer-reviewed + university + major outlets), freshness 3 (covered by news in 2013; our angle is the
pressure mechanism, the UV bonus and a parallel world where the eyes never change) = 21/25.
Facts (checked):
- Arctic reindeer have a golden tapetum lucidum (the reflective layer behind the retina) in summer and a deep blue one in
  winter (Stokkan, Folkow, Dukes, Neveu, Hogg, Siefken, Dakin & Jeffery 2013, Proc. R. Soc. B, "Shifting mirrors";
  UiT The Arctic University of Norway + UCL; National Geographic; Live Science; Science News).
- In the long, dark Arctic winter the pupils stay dilated; this is thought to stop fluid draining from the eye, so pressure
  rises and squeezes the collagen fibres of the tapetum closer together, which makes it reflect blue instead of gold
  (Stokkan et al. 2013; UCL news 2022 (Jeffery)).
- The blue tapetum scatters more light through the retina: more sensitive in the blue twilight, at the cost of sharpness
  (Stokkan et al. 2013; Royal Society news 2013).
- Reindeer can see ultraviolet light; lichens (their winter food) and wolf fur absorb UV, so they look dark against UV-
  reflecting snow (Hogg et al. 2011, J. Exp. Biol.; UCL/City University; EarthSky).
- High-Arctic winters have weeks of polar night with only twilight (northern Norway).
Sources: Proc. R. Soc. B (Stokkan et al. 2013, PubMed 24174115), UCL news, National Geographic, Live Science, J. Exp. Biol.
(Hogg et al. 2011), Royal Society.
No real people, no brands, no named holiday characters. Generic cartoon reindeer, wolf, tree, snow.
"""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait... reindeer eyes change colour in winter?", cap="Reindeer eyes CHANGE COLOUR in winter?!", gap=0.25),
    dict(who=N, text="Yes! Golden in summer, deep blue in winter.", cap="Yes! GOLDEN in summer, deep BLUE in winter.", gap=0.3),
    dict(who=N, text="Arctic winters stay dark for weeks, so their pupils stay wide open.", gap=0.25),
    dict(who=N, text="Pressure builds inside the eye and squeezes a mirror layer at the back. It turns blue!",
         cap="Pressure builds inside the eye and squeezes a mirror layer at the back. It turns BLUE!", gap=0.3),
    dict(who=K_, text="Why would blue help?", gap=0.25),
    dict(who=N, text="The blue mirror bounces more light around, so they see more in the gloom. Just a bit blurrier.", gap=0.3),
    dict(who=N, text="Bonus: reindeer see ultraviolet, so food and wolves look dark on bright snow.",
         cap="Bonus: reindeer see ULTRAVIOLET, so food and wolves look dark on bright snow.", gap=0.3),
    dict(who=N, text="But in this parallel world, reindeer eyes stay golden all winter.", gap=0.3),
    dict(who=K_, text="Then they can barely see in the dark... watch out for that tree!",
         cap="Then they can barely see in the dark... watch out for that TREE!", gap=0.35),
    dict(who=N, text="Gold all year, or blue for winter? Comment below. A new parallel world, every day.", gap=1.6),
]
NIGHT = palette(OUR, sky=bands('#0d1438', '#3b5a9a'), ground='#e8f4ff', ground2='#cfe6f7', sun=False, moons=False)
GOLDNIGHT = palette(PAR, sky=bands('#120b30', '#4a3a7a'), ground='#e8f4ff', ground2='#cfe6f7', moons=True)
META = dict(
    id='ep30_reindeer_blue_eyes', our_set='park', par_set='park', our_palette=NIGHT, par_palette=GOLDNIGHT,
    title="Why Do Reindeer Eyes Turn BLUE in Winter? \U0001F300 #Swirlverse",
    description=("Why do reindeer eyes turn blue in winter? Arctic reindeer have golden eyes in summer and deep blue eyes in "
                 "winter! In the long dark winter their pupils stay wide open, pressure builds inside the eye and squeezes "
                 "the mirror layer at the back (the tapetum), so it reflects blue. That helps them see more in the gloom, "
                 "just a bit blurrier. Bonus: reindeer can see ultraviolet light! But in this parallel world, reindeer eyes "
                 "stay golden all winter... \U0001F98C\n"
                 "Gold all year or blue for winter? Comment below \U0001F447\n\n"
                 "Real science: Stokkan et al. 2013 (Proceedings of the Royal Society B, UiT + UCL), Hogg et al. 2011 "
                 "(Journal of Experimental Biology). Also: National Geographic, Live Science.\n\n"
                 "#shorts #science #reindeer #animals #winter #swirlverse"),
    tags=['reindeer eyes', 'why do reindeer eyes turn blue', 'reindeer eyes blue in winter', 'reindeer', 'reindeer facts',
          'animal eyes', 'tapetum lucidum', 'ultraviolet vision', 'arctic animals', 'winter animals', 'animal science',
          'parallel world', 'science shorts', 'swirlverse'],
    topic='why reindeer eyes turn blue in winter / reindeer tapetum (gold in summer, deep blue in winter; dilated pupils + eye pressure squeeze tapetum collagen, reflect blue, more sensitive but blurrier; reindeer see UV, lichen + wolves dark on snow; gold-all-winter world)',
    category='animals / senses',
    hook='glowing gold->blue reindeer eyes cold open -> SUMMER gold vs WINTER blue split by s3 -> weeks of dark -> eye cross-section squeeze -> wolf in the gloom -> UV snow view -> portal test (gold-eyed reindeer bumps a tree)',
)
DROPS = []

FUR, FUR_SH, CREAM = '#9a7454', '#74533a', '#efe3cc'
GOLD, BLUE = '#ffc23a', '#3fb8ff'

def antler(T, x, y, s, d):
    """branching antler from (x, y); d = -1 left, 1 right"""
    lw = max(3, 13*s); col = '#d9c29a'
    pts = [(x, y), (x + d*30*s, y - 70*s), (x + d*80*s, y - 130*s), (x + d*95*s, y - 200*s)]
    T.stroke(pts, lw=lw, col=col)
    for (ax, ay, bx, by) in ((15, -40, -20, -95), (55, -100, 15, -160), (85, -150, 140, -190), (60, -110, 130, -120)):
        T.stroke([(x + d*ax*s, y + ay*s), (x + d*bx*s, y + by*s)], lw=lw*0.85, col=col)

def reindeer(T, x, y, s, t, face=1, eye=BLUE, glow=1.0, walk=0.0, seed=0, body=True):
    """cute generic cartoon reindeer, facing right (face=1) or left (-1); eye = eye-shine colour"""
    g = math.sin(tq(t)*10 + seed)*walk
    if body:
        for i, lx in enumerate((-90, -45, 45, 95)):
            sw = g*22*(1 if i % 2 else -1)
            T.shape(rect(x + face*lx*s - 13*s + sw*s, y + 30*s, 26*s, 120*s), FUR_SH, lw=max(3, 6*s))
            T.shape(rect(x + face*lx*s - 16*s + sw*s, y + 140*s, 32*s, 20*s), '#2a2030', lw=max(3, 5*s))
        T.shape(ellipse_pts(x - face*150*s, y - 25*s, 22*s, 18*s, 14), CREAM, lw=max(3, 5*s))
        T.shape(ellipse_pts(x, y, 155*s, 78*s, 32), FUR, shadow=FUR_SH, shade_dir=(0.2, 1), shade_w=0.3, lw=max(3, 7*s))
        T.shape([(x + face*90*s, y - 40*s), (x + face*150*s, y - 120*s), (x + face*185*s, y - 95*s), (x + face*140*s, y + 10*s)],
                CREAM, lw=max(3, 6*s))
    hx, hy = x + face*170*s, y - 150*s + 5*g*s
    for d in (-1, 1): antler(T, hx + d*25*s, hy - 50*s, s, d)
    for d in (-1, 1):
        T.shape(ellipse_pts(hx + d*68*s, hy - 30*s, 30*s, 14*s, 14), FUR_SH, lw=max(3, 5*s))
    T.shape(ellipse_pts(hx, hy, 66*s, 72*s, 28), FUR, shadow=FUR_SH, shade_dir=(1, 0.4), shade_w=0.25, lw=max(3, 7*s))
    T.shape(ellipse_pts(hx, hy + 55*s, 44*s, 30*s, 22), '#5e4230', lw=max(3, 6*s))
    T.dot(hx - 14*s, hy + 55*s, 6*s, '#1d1a2e'); T.dot(hx + 14*s, hy + 55*s, 6*s, '#1d1a2e')
    for d in (-1, 1):
        ex, ey = hx + d*28*s, hy - 12*s
        if glow > 0: T.glow(ex, ey, 34*s*glow, eye)
        T.dot(ex, ey, 17*s, eye); T.dot(ex + face*3*s, ey, 7*s, '#1d1a2e'); T.dot(ex - 5*s, ey - 6*s, 4*s, '#ffffff')

def wolf(T, x, y, s, t, face=-1, col='#59607a'):
    """simple grey wolf silhouette-ish cartoon"""
    sh = mixc(col, '#000000', 0.25)
    for lx in (-70, -35, 40, 75): T.shape(rect(x + face*lx*s - 10*s, y + 20*s, 20*s, 85*s), sh, lw=max(3, 5*s))
    T.stroke([(x - face*110*s, y - 10*s), (x - face*175*s, y + 25*s)], lw=max(4, 18*s), col=col)
    T.shape(ellipse_pts(x, y, 115*s, 52*s, 28), col, shadow=sh, lw=max(3, 6*s))
    hx, hy = x + face*120*s, y - 50*s
    T.shape([(hx - 40*s, hy - 20*s), (hx - 30*s, hy - 75*s), (hx - 5*s, hy - 35*s), (hx + 15*s, hy - 75*s), (hx + 35*s, hy - 25*s),
             (hx + face*85*s, hy + 15*s), (hx + face*40*s, hy + 40*s), (hx - 40*s, hy + 30*s)], col, shadow=sh, lw=max(3, 6*s))
    T.dot(hx + face*10*s, hy - 5*s, 6*s, '#ffe066')

def snow(T, t, n=40, seed=5):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, sp = rng.uniform(-100, 1180), rng.uniform(0, 1920), rng.uniform(40, 110)
        T.dot((x0 + 20*math.sin(t + i)) % 1180 - 50, (y0 + tq(t)*sp) % 1920, rng.uniform(3, 7), '#ffffff')

def sh_cold(K, T, t, u):
    """dark snowy village: big reindeer head, eyes flip gold -> blue; question on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 1050, 1.15 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    k = ease((u - 0.6)/0.5)
    eye = mixc(GOLD, BLUE, k)
    reindeer(T, 800, 1500, 1.25, t, face=-1, eye=eye, glow=1.4)
    K.kiko(T, t, **pose('shock', 'hands_head', x=215, look=(0.8, -0.1)))
    snow(T, t)
    label(T.c, 'REINDEER EYES', 540, 330, 115, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'TURN BLUE?!', 540, 480, 140, BLUE, 0.03, back((u - 0.2)/0.3, 1.6))

def sh_split(K, T, t, u):
    """split: SUMMER (green, sun, gold eyes) vs WINTER (snow, night, blue eyes)"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 1700), '#8fd3ff'); T.flat(rect(-500, 1200, 1040, 2000), '#5cc46b')
    T.flat(rect(540, -500, 1100, 1700), '#121a44'); T.flat(rect(540, 1200, 1100, 2000), '#e8f4ff')
    T.shape(ellipse_pts(150, 300, 70, 70), '#ffe066', lw=6)
    for i in range(14): T.dot(600 + (i*137) % 440, 150 + (i*271) % 700, 4, '#ffffff')
    sl = ease(u/0.35)
    reindeer(T, 49 - 400*(1 - sl), 1195, 1.3, t, face=1, eye=GOLD, glow=1.3, body=False)
    reindeer(T, 1031 + 400*(1 - sl), 1195, 1.3, t, face=-1, eye=BLUE, glow=1.3, body=False)
    T.stroke([(540, 0), (540, 1920)], lw=10, col='#1d1a2e')
    label(T.c, 'SUMMER', 270, 560, 100, GOLD, -0.04, back((u - 0.15)/0.3, 1.5))
    label(T.c, 'WINTER', 810, 560, 100, BLUE, 0.04, back((u - 0.3)/0.3, 1.5))
    label(T.c, 'GOLD', 270, 1500, 130, '#ffffff', -0.03, back((u - 0.7)/0.3, 1.6))
    label(T.c, 'BLUE', 810, 1500, 130, '#ffffff', 0.03, back((u - 1.0)/0.3, 1.6))

def dark_icon(T, t, u):
    T.shape(ellipse_pts(540, 1450, 120, 120, 32), '#fff2c8', shadow='#e7c98f', shade_dir=(1, 0.5), shade_w=0.25, lw=7)
    T.shape(ellipse_pts(600, 1420, 110, 115, 32), '#2a1f4a', lw=6)
    for i in range(10): T.dot(160 + (i*97) % 760, 1300 + (i*53) % 400, 5, '#ffffff')

def sh_eye(K, T, t, u):
    """board: eye cross-section. Pupil opens wide, pressure arrows push, mirror layer lines squeeze and turn gold -> blue"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    board(T, t, '#1f2a4a', '#2c3a63')
    cx, cy, R = 540, 1050, 330
    T.shape(ellipse_pts(cx, cy, R, R, 48), '#ffffff', lw=9)
    pk = ease(u/0.8)
    T.shape(ellipse_pts(cx - R + 20, cy, 40, 70 + 70*pk, 20), '#1d1a2e', lw=6)
    T.shape(ellipse_pts(cx - R + 60, cy, 45, 110, 20), '#bfe9ff', lw=5, alpha=0.8)
    sq = ease((u - 1.6)/1.2)
    col = mixc(GOLD, BLUE, sq)
    gap = 34 - 16*sq
    for i in range(5):
        a0 = -0.9 + i*0.0; r = R - 25 - i*gap*0.5
        pts = [(cx + r*math.cos(a), cy + r*math.sin(a)) for a in np.linspace(-0.9, 0.9, 16)]
        T.stroke(pts, lw=10, col=col)
    if sq > 0: T.glow(cx + R - 60, cy, 90*sq, col)
    if u > 1.0:
        for ang in (-2.2, 2.2, 3.14):
            ax, ay = cx + (R + 120)*math.cos(ang), cy + (R + 120)*math.sin(ang)
            bx, by = cx + (R + 30)*math.cos(ang), cy + (R + 30)*math.sin(ang)
            T.stroke([(ax, ay), (bx, by)], lw=14, col='#ff4fa3')
    label(T.c, 'WIDE PUPIL', 540, 380, 100, '#ffffff', -0.02, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'PRESSURE UP!', 540, 530, 90, '#ff4fa3', 0.02, back((u - 1.0)/0.3, 1.5))
    label(T.c, 'MIRROR TURNS BLUE', 540, 1560, 90, BLUE, -0.02, back((u - 2.2)/0.3, 1.5))

def sh_wolf(K, T, t, u):
    """dark night: blue-eyed reindeer spots a far wolf; 'SEES MORE IN THE DARK'"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.03*ease(u/2)
    K.world(T, t, False)
    T.flat(rect(-1500, -1500, 4100, 5000), '#000018', alpha=0.35)
    reindeer(T, 260, 1520, 1.1, t, face=1, eye=BLUE, glow=1.6)
    wk = ease((u - 0.5)/0.6)
    wolf(T, 860, 1280, 0.85, t, face=-1, col=mixc('#1a1f3a', '#7a84a8', wk))
    if wk > 0.2: label(T.c, '!', 820, 1050, 140, '#ff2d55', 0.1, back((u - 0.8)/0.3, 1.6))
    label(T.c, 'SEES MORE', 540, 330, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'IN THE DARK!', 540, 480, 120, BLUE, 0.03, back((u - 0.3)/0.3, 1.5))
    kin(T.c, t, '(a bit blurrier)', K.S(5) + 2.6, 540, 640, 60, '#ffffff', 0)

def sh_uv(K, T, t, u):
    """UV view: glowing violet snow, dark lichen patches + dark wolf"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 2100, 3000), '#1a0f3a')
    T.shape([(-500, 1050)] + [(x, 1000 - 30*math.sin(x/150)) for x in range(-500, 1700, 40)] + [(1600, 3000), (-500, 3000)], '#e9e2ff', lw=7)
    T.glow(540, 1400, 600, '#c9b8ff')
    for (x, y, r) in ((200, 1300, 80), (470, 1520, 100), (820, 1350, 70), (330, 1750, 90), (760, 1700, 85)):
        T.shape(ellipse_pts(x, y, r, r*0.55, 18), '#2a2338', lw=5)
    wolf(T, 800, 1120, 0.55, t, face=-1, col='#2a2338')
    label(T.c, 'UV VISION!', 540, 330, 140, '#c99bff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'FOOD = DARK SPOTS', 540, 500, 80, '#ffffff', 0.02, back((u - 0.6)/0.3, 1.5))
    label(T.c, 'on bright snow', 540, 610, 55, '#ffffff', 0, back((u - 0.9)/0.3, 1.4), FONT, 10)

def sh_goldworld(K, T, t, u):
    """parallel world: gold-eyed reindeer walks into a tree in the dark; Kiko warns"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    T.flat(rect(-1500, -1500, 4100, 5000), '#000018', alpha=0.3)
    round_tree(T, 880, 1360, 110, '#2a6a55', '#1b4a3b')
    k = ease(u/2.0)
    hit = u > 2.0
    rx = 250 + 330*k - (25 if hit else 0)
    reindeer(T, rx, 1560, 0.8, t, face=1, eye=GOLD, glow=0.5, walk=0.0 if hit else 1.0)
    if hit:
        for i in range(3):
            a = tq(t)*4 + i*2.1
            T.dot(rx + 140 + 50*math.cos(a), 1330 + 20*math.sin(a), 12, '#ffe066')
        label(T.c, 'BONK!', 860, 1150, 110, '#ffe066', 0.1, back((u - 2.0)/0.3, 1.6))
    K.kiko(T, t, **pose('shock', 'point', x=150, y=1700, s=0.7, look=(0.8, -0.2)))
    label(T.c, 'GOLD EYES', 540, 330, 120, GOLD, -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'ALL WINTER', 540, 480, 120, '#ffffff', 0.03, back((u - 0.3)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_split, sfx='swoop')
    K.stat(K.L(2), 'WEEKS', label_txt='OF ARCTIC DARK', sub='only a dim blue twilight', col=BLUE, icon=dark_icon)
    K.custom(K.L(3), sh_eye, sfx='blip')
    K.kcu(K.L(4), par=False, emo='confused', gest='shrug')
    K.custom(K.L(5), sh_wolf, sfx='swoop')
    K.custom(K.L(6), sh_uv, sfx='blip')
    K.hook(K.L(7), portal_line=7, portal_f=0.45)
    K.arrive(tag_text='WORLD #30 · GOLD EYES ALL YEAR')
    K.custom(K.S(8) + 0.2, sh_goldworld, sfx='boing')
    K.end(K.L(9), poll=('GOLD ALL YEAR', 'BLUE FOR WINTER'))

def thumbnail(c, K):
    """'REINDEER EYES' + 'TURN BLUE?!', big reindeer with glowing blue eyes, shocked Kiko, 'GOLD -> BLUE!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#bfe9ff', '#0d1438', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    reindeer(T, 982, 1640, 2.6, 0.0, face=-1, eye=BLUE, glow=0.8, body=False)
    P = pose('shock', 'hands_head'); P.update(x=170, y=2350, s=1.2, face=1, look=(0.8, -0.3), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'REINDEER EYES', 540, 240, 125, max_w=1000)
    big_text(c, 'TURN BLUE?!', 540, 450, 190, hl=1, hl_col='#3fb8ff', max_w=1010)
    emoji_burst(c, 830, 1680, 150, 'GOLD TO BLUE!', '#ff2d55', 0.15)
    arrow(c, 800, 1560, 640, 1270, '#ffd43b', 26)
