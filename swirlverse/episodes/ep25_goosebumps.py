"""EP25 - Why do we get GOOSEBUMPS? (Short, WHY format with a late parallel-world twist, built with shortkit)
Format: WHY (everyday body mystery) + portal test ("furry-humans world").
Topic family: senses / body (proven family; today's 07:30 Short was space/planets, so a different family).
Last 2 Shorts were IS IT TRUE? (goldfish, Venus), so this one is WHY.
Retention rule (audience.json): the shocking answer ("your body thinks you still have FUR") lands by second ~3.
Gate score: curiosity 4 (everyone gets them, few know the fur link or the hair-stem-cell twist), relatable 5
(cold mornings, scary moments, a moving poem/graduation), visual 5 (hair popping up on a skin cross-section,
a cat puffing up, a fluffball Kiko), fact certainty 5 (NIH, Harvard, Live Science, WSU), freshness 3 (common
question; our angle = Harvard 2020 stem-cell twist + furry-humans parallel world) = 22/25.
Facts (checked, 2+ sources):
- Goosebumps happen when tiny muscles in the hair follicles (arrector pili) pull the hairs upright; sympathetic
  nerves tell them to contract (NIH Research Matters 2020; Harvard HSCRB 2020; Live Science).
- In animals with thick fur, the raised fur helps keep them warm by trapping air close to the body; it does not
  do that for people (NIH; WSU Ask Dr. Universe). A threatened furry animal looks larger with raised fur; a cat
  puffs up near a dog (Live Science; WSU).
- In humans it is a leftover (vestigial) reflex from our hairier ancestors (Live Science; WSU).
- Strong emotions, not only cold, can trigger them (Live Science).
- Shwartz et al. 2020 (Cell, Hsu lab, Harvard): the goosebump nerve + muscle also regulate the stem cells that
  regrow hair; mice kept in the cold started producing new hairs from their stem cells in less than two weeks
  (NIH Research Matters; Harvard HSCRB). Said as "in mice" in the video.
Sources: NIH Research Matters (2020), Harvard Stem Cell & Regenerative Biology (2020), Live Science (2022),
Washington State University Ask Dr. Universe (2021). No real people, no brands. Health: general fact only."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why do I get goosebumps when I'm cold?", gap=0.25),
    dict(who=N, text="Because your body still thinks you have FUR!", gap=0.3),
    dict(who=N, text="Tiny muscles pull each hair straight up. That makes the bump!", gap=0.3),
    dict(who=N, text="On a furry cat, the standing fur traps warm air, like a puffy coat.", gap=0.3),
    dict(who=N, text="And a scared cat puffs up to look bigger!", gap=0.3),
    dict(who=K_, text="So mine are just useless leftovers?", gap=0.3),
    dict(who=N, text="Not quite! In twenty twenty, Harvard scientists found the goosebump nerve and muscle also wake up hair stem cells.",
         cap="Not quite! In 2020, Harvard scientists found the goosebump nerve and muscle also wake up hair stem cells.", gap=0.3),
    dict(who=N, text="Mice kept in the cold grew new hair in under two weeks!",
         cap="Mice kept in the cold grew new hair in under 2 weeks!", gap=0.35),
    dict(who=N, text="But in this parallel world, humans kept their fur.", gap=0.3),
    dict(who=K_, text="Now every chilly breeze turns me into a giant fluffball!", gap=0.35),
    dict(who=N, text="Fluffy goosebumps, or smooth skin? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep25_goosebumps', our_set='room', par_set='room',
    title="Why Do We Get GOOSEBUMPS? \U0001F300 #Swirlverse",
    description=("Why do we get goosebumps? Because your body still acts like you have FUR! Tiny muscles in your "
                 "skin pull each hair straight up, and that makes the bump. On a furry animal, standing fur traps "
                 "warm air like a puffy coat, and a scared cat puffs up to look bigger. In people it's a leftover "
                 "from our hairier ancestors... but not useless! In 2020, Harvard scientists found the same nerve and "
                 "muscle help wake up the stem cells that grow hair. Mice kept in the cold grew new hair in under 2 weeks. "
                 "And in this parallel world, humans kept their fur... \U0001F976\n"
                 "Fluffy goosebumps or smooth skin? Comment below \U0001F447\n\n"
                 "Real science: arrector pili muscles + sympathetic nerves; Shwartz et al. 2020 (Cell, Hsu lab, Harvard). "
                 "Sources: NIH Research Matters, Harvard Stem Cell & Regenerative Biology, Live Science, WSU Ask Dr. Universe.\n\n"
                 "#shorts #science #goosebumps #bodyfacts #whyscience #swirlverse"),
    tags=['goosebumps', 'why do we get goosebumps', 'goose bumps', 'why do i get goosebumps when cold',
          'arrector pili', 'body facts', 'human body', 'evolution', 'science facts', 'why science',
          'parallel world', 'science shorts', 'swirlverse', 'animation'],
    topic='why we get goosebumps / goose bumps (arrector pili muscles pull hairs up via sympathetic nerves, fur traps warm air + scared cat looks bigger, vestigial in humans, Harvard 2020 Cell: same nerve+muscle activate hair stem cells, cold mice grew new hair in <2 weeks; furry-humans world)',
    category='senses / body',
    hook='kiko shivering with bumpy arm cold open -> FUR answer by 3 s -> skin cross-section hair pops up -> cat fur coat -> scared cat puffs -> useless? -> Harvard stem cells -> 2 WEEKS stat -> portal furry-humans world -> fluffball Kiko',
)
DROPS = []

SKINC, SKINS = '#ffd7b0', '#e8b088'
ORANGE, ORANGE_SH, CREAM, STRIPE = '#ffa24a', '#e57d22', '#fff1dc', '#c8601a'
LINE_HEX = '#2b2b3a'

def fluff(T, x, y, rx, ry, col, sh, n=34, spike=0.18, t=0.0, lw=8):
    """spiky fur ball (ellipse with zig-zag edge)"""
    pts = []
    for i in range(2*n):
        a = i*math.pi/n
        k = 1.0 + (spike if i % 2 == 0 else -spike*0.2) + 0.03*math.sin(tq(t)*6 + i)
        pts.append((x + math.cos(a)*rx*k, y + math.sin(a)*ry*k))
    T.shape(pts, col, shadow=sh, shade_dir=(1, 0.4), shade_w=0.25, lw=lw)

def cat(T, x, y, s=1.0, puff=0.0, t=0.0, face='calm'):
    """side-view toon cat facing left, standing. puff 0..1 raises the fur (spiky outline grows, tail bristles)"""
    # tail
    w = math.sin(tq(t)*5)*0.2
    tail = [(x + 120*s + i*20*s, y - 20*s - i*i*3.2*s + w*i*8*s) for i in range(8)]
    T.stroke(tail, lw=(26 + 40*puff)*s + 2, col=LINE_HEX)
    T.stroke(tail, lw=(16 + 36*puff)*s + 1, col=ORANGE)
    if puff > 0.05:
        for i in range(2, 8):
            px, py = tail[i]
            for e in (-1, 1):
                T.stroke([(px, py), (px + e*16*s*puff, py - 22*s*puff*e)], lw=6*s + 1, col=ORANGE_SH)
    # legs
    for lx in (-80, -40, 50, 90):
        T.shape(rect(x + lx*s - 13*s, y + 20*s, 26*s, 95*s), ORANGE, lw=6)
        T.shape(ellipse_pts(x + lx*s, y + 115*s, 18*s, 12*s, 16), ORANGE, lw=5)
    # body (fur ring grows with puff)
    rx, ry = 150*s*(1 + 0.25*puff), 72*s*(1 + 0.55*puff)
    if puff > 0.02:
        fluff(T, x, y - 10*s*puff, rx, ry, ORANGE, ORANGE_SH, n=30, spike=0.08 + 0.18*puff, t=t, lw=max(4, 8*s))
    else:
        T.shape(ellipse_pts(x, y, rx, ry, 34), ORANGE, shadow=ORANGE_SH, shade_dir=(0, -1), shade_w=0.25, lw=8)
    T.shape(ellipse_pts(x - 10*s, y + 30*s, 90*s, 24*s, 20), CREAM, lw=0, line=False)
    for j in range(3):
        sx = x + (-40 + j*45)*s
        T.stroke([(sx, y - ry*0.85), (sx + 8*s, y - ry*0.45)], lw=7*s + 1, col=STRIPE)
    # head
    hx, hy = x - 160*s, y - 70*s - 20*s*puff
    for e in (-1, 1):
        ex = hx + e*30*s
        T.shape([(ex - 20*s, hy - 35*s), (ex + 20*s, hy - 35*s), (ex - (5 if puff > 0.5 else 0)*s*e, hy - 95*s)], ORANGE, lw=6)
    if puff > 0.02:
        fluff(T, hx, hy, 70*s*(1 + 0.2*puff), 62*s*(1 + 0.2*puff), ORANGE, ORANGE_SH, n=20, spike=0.06 + 0.12*puff, t=t, lw=max(4, 8*s))
    else:
        T.shape(ellipse_pts(hx, hy, 66*s, 58*s, 30), ORANGE, shadow=ORANGE_SH, shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    T.shape(ellipse_pts(hx - 22*s, hy + 20*s, 34*s, 22*s, 20), CREAM, lw=0, line=False)
    if face == 'shock':
        for e in (-1, 1): T.shape(ellipse_pts(hx + e*22*s, hy - 8*s, 15*s, 18*s, 16), '#ffffff', lw=5)
        for e in (-1, 1): T.shape(ellipse_pts(hx + e*22*s, hy - 8*s, 6*s, 7*s, 10), LINE_HEX, lw=0, line=False)
    else:
        for e in (-1, 1): T.stroke([(hx + e*22*s - 10*s, hy - 10*s), (hx + e*22*s, hy - 16*s), (hx + e*22*s + 10*s, hy - 10*s)], lw=6, col=LINE_HEX)
    T.shape(ellipse_pts(hx - 30*s, hy + 14*s, 9*s, 7*s, 10), '#ff7aa8', lw=4)
    for e in (-1, 1):
        T.stroke([(hx - 40*s, hy + 20*s), (hx - 105*s, hy + (20 + e*14)*s)], lw=4, col=LINE_HEX)

def bumpy_arm(T, x, y, s, bumps=1.0, t=0.0):
    """big forearm across the frame (hand to the right) with goosebump dots + tiny standing hairs"""
    pts = [(x - 420*s, y - 90*s), (x + 300*s, y - 70*s), (x + 330*s, y + 70*s), (x - 420*s, y + 100*s)]
    T.shape(pts, SKINC, shadow=SKINS, shade_dir=(0, 1), shade_w=0.3, lw=max(4, 8*s))
    T.shape(ellipse_pts(x + 390*s, y, 95*s, 85*s, 26), SKINC, shadow=SKINS, shade_dir=(0, 1), shade_w=0.3, lw=max(4, 8*s))
    if bumps > 0.02:
        for i in range(11):
            for j in range(3):
                bx = x - 370*s + i*62*s + (j % 2)*30*s; by = y - 45*s + j*45*s
                r = (7 + 3*math.sin(i*1.7 + j))*s*bumps
                T.shape(ellipse_pts(bx, by, r, r, 10), '#ffc59a', lw=max(2, 3*s))
                T.stroke([(bx, by - r), (bx + 3*s, by - r - 24*s*bumps)], lw=max(2, 3*s), col='#7a4a2a')

def snow(T, t, n=16, y0=200, y1=1700):
    for i in range(n):
        sx = (i*97 + 50 + math.sin(tq(t)*1.5 + i)*30) % 1080
        sy = y0 + (tq(t)*180 + i*173) % (y1 - y0)
        T.shape(star(sx, sy, 16, 6, 6, i*0.3), '#ffffff', lw=3, alpha=0.9)

# ---------------------------------------------------------------- shots
def sh_cold(K, T, t, u):
    """room, snow outside: shivering Kiko + a giant bumpy arm, question pops"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    snow(T, t, 12, 700, 1650)
    K.nova(T, t, **pose('smug', 'hips', x=900))
    K.kiko(T, t, **pose('worried', 'hands_head', x=200, jit=jitter(t, 8)))
    k = back((u - 0.15)/0.3, 1.4)
    if k > 0.02:
        T.stroke([(330, 1150), (440, 1110)], lw=10, col='#2b2b3a')
        T.shape(ellipse_pts(560, 1080, 250*k, 210*k, 40), '#ffffff', shadow='#d8ecff', shade_dir=(0, 1), shade_w=0.2, lw=10)
        bumpy_arm(T, 530, 1080, 0.42*k, bumps=ease((u - 0.4)/0.5), t=t)
    label(T.c, 'WHY GOOSE', 540, 300, 120, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'BUMPS?!', 540, 450, 160, '#7fd0ff', 0.03, back((u - 0.2)/0.3, 1.6))

def sh_fur(K, T, t, u):
    """the answer fast: Kiko's arm -> a furry arm ghost, 'YOU STILL HAVE FUR?!'"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#1f2a4a', '#2c3a63')
    k = ease((u - 0.3)/0.6)
    fluff(T, 540, 1080, 420*(0.6 + 0.4*k), 160*(0.6 + 0.4*k), '#b07a4a', '#8a5a34', n=40, spike=0.22, t=t)
    bumpy_arm(T, 520, 1080, 0.85, bumps=1.0, t=t)
    label(T.c, 'YOUR BODY', 540, 330, 110, '#ffffff', -0.03, back(u/0.3, 1.4))
    label(T.c, 'THINKS', 540, 460, 110, '#ffffff', 0.02, back((u - 0.15)/0.3, 1.4))
    label(T.c, 'YOU HAVE FUR!', 540, 1450, 120, '#ffd43b', 0.03, back((u - 0.5)/0.3, 1.6))

def sh_muscle(K, T, t, u):
    """skin cross-section: a nerve sparks, a tiny muscle tugs a slanted hair upright, the skin pops into a bump"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    pull = ease((u - 1.0)/0.9)
    bump = 70*pull
    top = [(80 + i*23, 860 - bump*math.exp(-((80 + i*23 - 540)/120.0)**2)) for i in range(41)]
    T.shape(top + [(1000, 1520), (80, 1520)], SKINC, shadow=SKINS, shade_dir=(0, 1), shade_w=0.25, lw=8)
    # follicle
    fx, fy = 540, 1250
    T.shape(ellipse_pts(fx, fy, 50, 80, 20), '#e8a27a', lw=6)
    # hair: angle from slanted (0.9 rad) to upright
    a = 0.9*(1 - pull)
    tip = (fx + math.sin(a)*640, fy - math.cos(a)*640)
    T.stroke([(fx, fy), tip], lw=14, col='#5a3a22')
    # muscle: from follicle side to under the skin, shortens with pull
    m0 = (fx + 40, fy - 40); m1 = (fx + 260 - 60*pull, 980 - bump*0.3)
    T.stroke([m0, m1], lw=40 + 16*pull, col='#ff5a6e')
    T.stroke([m0, m1], lw=24 + 10*pull, col='#ff8fa0')
    # nerve to the muscle, spark travels
    npts = [(1000 - i*35, 1440 - i*22 + math.sin(i*0.8)*12) for i in range(13)]
    T.stroke(npts, lw=14, col='#ffd43b')
    sp = clamp(u/1.0)
    i = min(12, int(sp*12)); T.glow(npts[i][0], npts[i][1], 40, '#fff6b0')
    label(T.c, 'TINY MUSCLE', 540, 330, 110, '#ff8fa0', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'PULLS HAIR UP', 540, 470, 100, '#ffffff', 0.02, back((u - 0.5)/0.3, 1.5))
    label(T.c, 'NERVE', 860, 1590, 64, '#ffd43b', 0, back((u - 0.3)/0.3, 1.4))
    if u > 1.7: kin(T.c, t, '= BUMP!', K.S(2) + 1.7, 540, 680, 110, '#7dff9a', 0.03)

def sh_warm(K, T, t, u):
    """winter: puffed cat, blue cold arrows bounce off, orange warm layer glows"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#1f2a4a', '#2c3a63')
    snow(T, t, 14, 200, 1700)
    p = ease((u - 0.3)/0.6)
    T.glow(560, 1110, 300*p + 1, '#ffb070', rings=((1.3, 0.12), (1.1, 0.18)), sy=0.6)
    cat(T, 560, 1100, 1.5, puff=p, t=t)
    for i, (ax, ay) in enumerate(((120, 820), (980, 860), (130, 1350), (960, 1380))):
        f = ((u*0.8 + i*0.25) % 1.0)
        d = 1 if ax < 540 else -1
        x0 = ax + d*f*160
        T.stroke([(x0, ay), (x0 + d*70, ay)], lw=14, col='#7fd0ff')
        T.stroke([(x0 + d*70, ay), (x0 + d*45, ay - 22)], lw=14, col='#7fd0ff')
        T.stroke([(x0 + d*70, ay), (x0 + d*45, ay + 22)], lw=14, col='#7fd0ff')
    label(T.c, 'TRAPS WARM AIR', 540, 340, 110, '#ffb070', -0.03, back(u/0.3, 1.4))
    label(T.c, '= PUFFY COAT!', 540, 1580, 100, '#ffffff', 0.02, back((u - 0.9)/0.3, 1.4))

def sh_scared(K, T, t, u):
    """normal cat -> BOO -> puffed, bigger cat; size bar"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    p = back((u - 0.7)/0.3, 1.8) if u > 0.7 else 0.0
    cat(T, 580, 1100, 1.25 + 0.35*clamp(p), puff=clamp(p), t=t, face='shock' if u > 0.7 else 'calm')
    if u > 0.6: flash(T.c, t, K.S(4) + 0.7, 0.12, 0.35)
    label(T.c, 'SCARED?', 540, 340, 130, '#ffffff', -0.03, back(u/0.3, 1.4))
    label(T.c, 'LOOK BIGGER!', 540, 1560, 120, '#ffd43b', 0.03, back((u - 0.9)/0.3, 1.6))

def sh_stem(K, T, t, u):
    """2020 Harvard: nerve -> muscle -> follicle, stem cells glow, new hair sprouts"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#1f3a2a', '#2c4a3a')
    T.shape([(80, 900), (1000, 900), (1000, 1520), (80, 1520)], SKINC, shadow=SKINS, shade_dir=(0, 1), shade_w=0.25, lw=8)
    for j, fx in enumerate((300, 540, 780)):
        fy = 1250
        T.shape(ellipse_pts(fx, fy, 44, 74, 20), '#e8a27a', lw=6)
        T.stroke([(fx + 34, fy - 40), (fx + 180, 960)], lw=30, col='#ff5a6e')
        g = ease((u - 0.8 - j*0.2)/0.5)
        for (dx, dy) in ((-18, 30), (16, 40), (0, 62)):
            T.dot(fx + dx, fy + dy, 12, '#7dff9a' if g > 0.5 else '#c0c0c0')
            if g > 0.5: T.glow(fx + dx, fy + dy, 22*g, '#b6ffc4')
        h = 420*ease((u - 1.6 - j*0.2)/1.2)
        if h > 4: T.stroke([(fx, fy), (fx - 10, fy - h)], lw=12, col='#5a3a22')
    npts = [(80 + i*46, 1440 + math.sin(i*0.8)*14) for i in range(21)]
    T.stroke(npts, lw=14, col='#ffd43b')
    T.glow(80 + (u*600) % 920, 1440, 36, '#fff6b0')
    label(T.c, '2020 HARVARD', 540, 330, 116, '#ffffff', -0.03, back(u/0.3, 1.4))
    label(T.c, 'HAIR STEM CELLS', 540, 470, 96, '#7dff9a', 0.02, back((u - 0.5)/0.3, 1.4))
    label(T.c, 'WAKE UP!', 540, 640, 110, '#ffd43b', -0.02, back((u - 1.4)/0.3, 1.6))

def mouse_icon(T, t, u):
    x, y = 540, 1480
    T.shape(ellipse_pts(x, y, 120, 70, 30), '#c9c9d6', shadow='#a3a3b5', shade_dir=(0, 1), shade_w=0.3, lw=7)
    for e in (-1, 1): T.shape(ellipse_pts(x - 90 + e*30, y - 60, 30, 30, 16), '#ffb3c8', lw=6)
    T.dot(x - 140, y - 10, 8, '#2b2b3a'); T.dot(x - 175, y + 5, 9, '#ff7aa8')
    T.stroke([(x + 120, y + 10), (x + 200, y - 30), (x + 240, y + 10)], lw=8, col='#ffb3c8')
    for i in range(10):
        k = ease((u - 0.6 - i*0.08)/0.4)
        hx = x - 80 + i*18
        if k > 0: T.stroke([(hx, y - 64), (hx + 4, y - 64 - 34*k)], lw=4, col='#8a8a9a')
    snow(T, t, 6, 1300, 1700)

def sh_fluff(K, T, t, u):
    """parallel room: furry Kiko puffs into a fluffball every gust; Nova laughs"""
    T.cx, T.cy, T.z = 540, 1000, 1.05 + 0.03*ease(u/2)
    K.world(T, t, True)
    gust = 0.5 + 0.5*math.sin(u*3.2)
    for i in range(5):
        gx = (u*700 + i*230) % 1300 - 100
        T.stroke([(gx, 800 + i*90), (gx + 140, 800 + i*90)], lw=10, col='#ffffff', alpha=0.6)
    fluff(T, 300, 1240, 190 + 50*gust, 400 + 40*gust, '#b07a4a', '#8a5a34', n=36, spike=0.08 + 0.08*gust, t=t)
    K.nova(T, t, **pose('happy', 'hips', x=900))
    K.kiko(T, t, **pose('shock', 'arms_up', x=300, look=(0.6, -0.6)))
    label(T.c, 'GOOSEBUMPS =', 540, 330, 110, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'FLUFFBALL!', 540, 490, 150, '#ffd43b', 0.04, back((u - 0.3)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_fur, sfx='swoop')
    K.custom(K.L(2), sh_muscle, sfx='blip')
    K.custom(K.L(3), sh_warm, sfx='swoop')
    K.custom(K.L(4), sh_scared, sfx='boing')
    K.kcu(K.L(5), par=False, emo='confused', gest='shrug')
    K.custom(K.L(6), sh_stem, sfx='swoop')
    K.stat(K.L(7), '2 WEEKS', 'NEW HAIR', sub='mice kept in the cold (Harvard, 2020)', icon=mouse_icon)
    K.hook(K.L(8), portal_line=8, portal_f=0.5)
    K.arrive(tag_text='WORLD #25 · FURRY HUMANS')
    K.custom(K.S(9) + 0.6, sh_fluff, sfx='boing')
    K.end(K.L(10), poll=('FLUFFY BUMPS', 'SMOOTH SKIN'))

def thumbnail(c, K):
    """'GOOSEBUMPS?!' + 'FUR?!' sticker, puffed cat + bumpy arm + shocked Kiko (all in the video)"""
    burst(c, W, H, 700, 1150, '#e8f6ff', '#3a8fd8', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    cat(T, 700, 1080, 1.2, puff=1.0, face='shock')
    bumpy_arm(T, 620, 1720, 0.8, bumps=1.3)
    P = pose('shock', 'hands_head'); P.update(x=230, y=2300, s=1.7, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'GOOSE', 540, 250, 200, max_w=1000)
    big_text(c, 'BUMPS?!', 540, 470, 210, hl=0, hl_col='#7fd0ff', max_w=1010)
    emoji_burst(c, 260, 740, 170, "FUR?!", '#ff2d55', -0.12)
    arrow(c, 960, 1330, 900, 1560, '#ffd43b', 30)
