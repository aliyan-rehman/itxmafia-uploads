"""EP36 - Are no two snowflakes REALLY alike? (Short, IS IT TRUE? format, IT DEPENDS verdict)
Format: IS IT TRUE? with a K.punch frame-0 hook (mandatory since 2026-12-04) and a loop ending ('team twins' -> TWIN
SNOWFLAKES?! first frame). No portal (keeps it short). Experiment: LENGTH (~33 s, the shortest Short so far; earlier ones
were 40-49 s) under the new 25-38 s rule.
Topic family: snow / winter weather physics (new). Yesterday's Shorts were winter body heat, planet weights and mosquitoes,
so this is a different family. Seasonal December hook for the US prime-time slot (snow season).
Gate score: curiosity 5 ('but no two are alike!' is something every kid is told; a real matching pair was found),
relatable 5 (everyone has seen snow or paper snowflakes in December), visual 5 (two matching flakes, a flake branching as it
falls, twins growing side by side), fact certainty 4 (NCAR/UCAR + Mental Floss for 1988; KQED Deep Look + McGill OSS for
Libbrecht's twins and why flakes differ; Mental Floss + McGill for Bentley), freshness 2-3 (the classic 'no two alike' is
widely covered; our angle is the 1988 match + lab twins + IT DEPENDS) = 21/25.
Facts (checked, 2+ sources each):
- 1988: NCAR scientist Nancy Knight reported two (nearly) identical snow crystals, hollow columns, collected in a Wisconsin
  field campaign / snowstorm (UCAR News 2011 on her 1988 BAMS paper 'No Two Alike?'; Mental Floss 2008).
- A snowflake's shape depends on the temperature and humidity it meets; each takes its own path through the cloud, so
  complex flakes practically never match (KQED Deep Look 2017 with Ken Libbrecht, Caltech; McGill OSS 2022).
- Wilson Bentley photographed over 5,000 snow crystals, starting in 1885 (Mental Floss: 5,381, first photo Jan 15 1885;
  McGill OSS: over 5000, 1885-1931).
- Caltech physicist Ken Libbrecht grows 'identical twin' snowflakes side by side under the same conditions; up close they
  are still not exactly the same (KQED Deep Look; McGill OSS; Mental Floss on molecular-level differences).
Sources: UCAR/NCAR News, Mental Floss, KQED Deep Look (PBS), McGill Office for Science and Society.
No real people shown (scientists are mentioned, not drawn), no brands."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait. Two snowflakes were exactly the same?",
         cap="Wait... two snowflakes were EXACTLY the same?!", gap=0.2),
    dict(who=N, text="Yep! In 1988, a scientist found a matching pair in Wisconsin.", gap=0.2),
    dict(who=K_, text="But no two snowflakes are alike!", cap="But NO two snowflakes are alike!", gap=0.2),
    dict(who=N, text="Usually! Each flake falls its own way, and every change in cold and wetness reshapes its arms.", gap=0.2),
    dict(who=N, text="One man photographed over five thousand of them.",
         cap="One man photographed over 5,000 of them.", gap=0.2),
    dict(who=N, text="But today, a scientist grows twin snowflakes side by side, in the same air.", gap=0.2),
    dict(who=N, text="Zoom in really close, and even twins differ a tiny bit. So, it depends!",
         cap="Zoom in REALLY close, and even twins differ a tiny bit. So... IT DEPENDS!", gap=0.3),
    dict(who=K_, text="Team unique, or team twins? Comment below. A new parallel world, every day.",
         cap="Team UNIQUE or team TWINS? Comment below. A new parallel world, every day.", gap=1.4),
]
SNOW_OUR = palette(OUR, sky=bands('#6f93c9', '#e3ecf8'), ground='#f4f8ff', ground2='#dde8f6', sun=False)
SNOW_PAR = palette(PAR, ground='#f6efff', ground2='#e6dcff')
META = dict(
    id='ep36_twin_snowflakes', our_set='park', par_set='park', our_palette=SNOW_OUR, par_palette=SNOW_PAR,
    title="Are No Two Snowflakes REALLY Alike? \U0001F300 #Swirlverse",
    description=("Is it true that no two snowflakes are alike? IT DEPENDS! In 1988, a scientist found two matching snow "
                 "crystals in a Wisconsin snowstorm. Every flake takes its own path through the cloud, and each change in "
                 "cold and wetness reshapes its arms, so fancy flakes almost never match. One man photographed over 5,000 "
                 "of them. Today a scientist even grows 'twin' snowflakes side by side in the same air... but zoom in "
                 "close enough and even twins differ a tiny bit. ❄️\n"
                 "Team UNIQUE or team TWINS? Comment below \U0001F447\n\n"
                 "Real science: Nancy Knight (NCAR), 'No Two Alike?', 1988, two matching hollow-column crystals; Ken "
                 "Libbrecht (Caltech) grows 'identical twin' snowflakes; Wilson Bentley photographed 5,000+ snow crystals "
                 "from 1885. Sources: UCAR/NCAR News, KQED Deep Look, McGill Office for Science and Society, Mental Floss.\n\n"
                 "#shorts #science #snowflake #snow #winter #funfacts #swirlverse"),
    tags=['no two snowflakes are alike', 'are snowflakes unique', 'identical snowflakes', 'snowflake facts',
          'how snowflakes form', 'snow science', 'winter science', 'myth or fact', 'science facts', 'christmas science',
          'science shorts', 'swirlverse', 'animation'],
    topic='are no two snowflakes alike / identical snowflakes (1988 Nancy Knight NCAR matching hollow-column pair from a Wisconsin storm; each flake takes its own path, temperature + humidity shape the arms; Bentley 5,000+ photos from 1885; Libbrecht Caltech grows twin snowflakes side by side; not identical at the tiniest scale; IT DEPENDS)',
    category='snow / winter weather physics',
    hook='K.punch TWIN SNOWFLAKES?! with two matching flakes at frame 0 -> snowy park question -> 1988 matching pair board -> Kiko shock -> flake branching as it falls through cold/wet zones -> 5,000+ photos stat -> lab twins growing side by side -> IT DEPENDS verdict with zoom magnifier -> Team UNIQUE vs TWINS poll (loops to frame 0)',
)
DROPS = []

ICE = '#e8f6ff'
ICE2 = '#9fd6f5'

# ------------------------------------------------------------------ props
def flake(T, x, y, r, seed=0, grow=1.0, rot=0.0, col=ICE, lw=None):
    """6-fold toon snowflake (dendrite). seed changes the side branches, grow 0..1 draws it outward."""
    lw = lw or max(6, r*0.09)
    rng = [((seed*37 + k*11) % 17)/17 for k in range(8)]
    branches = [(0.32 + 0.12*rng[0], 0.28 + 0.2*rng[1]), (0.55 + 0.1*rng[2], 0.22 + 0.2*rng[3]), (0.78, 0.12 + 0.12*rng[4])]
    tip_plate = rng[5] > 0.5
    g = clamp(grow)
    for pas, (w, c) in enumerate(((lw + 10, None), (lw, col))):
        for i in range(6):
            a = rot + i*math.pi/3
            ex, ey = x + r*g*math.cos(a), y + r*g*math.sin(a)
            T.stroke([(x, y), (ex, ey)], lw=w, col=c, seed=i)
            for (f, L) in branches:
                if f > g: continue
                bx, by = x + r*f*math.cos(a), y + r*f*math.sin(a)
                bl = r*L*clamp((g - f)/0.25)
                for s in (-1, 1):
                    b = a + s*math.pi/3
                    T.stroke([(bx, by), (bx + bl*math.cos(b), by + bl*math.sin(b))], lw=w*0.8, col=c, seed=i*7 + s)
            if tip_plate and g > 0.95:
                T.stroke([(ex - 0.08*r*math.cos(a + 1.2), ey - 0.08*r*math.sin(a + 1.2)), (ex + 0.08*r*math.cos(a + 1.2), ey + 0.08*r*math.sin(a + 1.2))], lw=w, col=c, seed=i + 40)
    hexp = [(x + r*0.16*math.cos(rot + k*math.pi/3), y + r*0.16*math.sin(rot + k*math.pi/3)) for k in range(6)]
    T.shape(hexp, ICE2, lw=max(4, lw*0.7))

def column(T, x, y, s=1.0, col=ICE):
    """hollow-column snow crystal (side view hexagonal prism with hollow cone ends)"""
    w, h = 90*s, 230*s
    T.shape([(x - w, y - h/2), (x + w, y - h/2), (x + w, y + h/2), (x - w, y + h/2)], col, shadow=ICE2, shade_dir=(1, 0.2), shade_w=0.3, lw=max(4, 8*s))
    T.stroke([(x - w*0.33, y - h/2), (x - w*0.33, y + h/2)], lw=max(3, 6*s), col=ICE2)
    T.stroke([(x + w*0.33, y - h/2), (x + w*0.33, y + h/2)], lw=max(3, 6*s), col=ICE2)
    for sgn in (-1, 1):
        T.stroke([(x - w*0.6, y + sgn*h/2), (x, y + sgn*h*0.22), (x + w*0.6, y + sgn*h/2)], lw=max(3, 6*s), col='#6fb6e6')

def snowfall(T, t, n=40, col='#ffffff', seed=1):
    for i in range(n):
        sx = ((i*137 + seed*53) % 1180) - 50
        sy = ((i*271 + seed*17) % 2000 + tq(t)*(60 + (i % 5)*25)) % 2000 - 40
        T.dot(sx + 20*math.sin(tq(t)*1.5 + i), sy, 5 + (i % 4)*2, col)

def twin_hero(T, t, x, y, k):
    """punch hero: two matching flakes side by side with an = sign"""
    T.glow(x, y, 380, '#bfe8ff', rings=((1.3, 0.18), (1.0, 0.22)))
    sp = 0.02*math.sin(tq(t)*2)
    flake(T, x - 255*k, y + 40, 190*k, seed=3, rot=sp)
    flake(T, x + 255*k, y + 40, 190*k, seed=3, rot=sp)
    label(T.c, '=', x, y + 70, 160, '#ffd43b', 0, 1)

# ------------------------------------------------------------------ shots
def sh_question(K, T, t, u):
    """snowy park, snow falling, Kiko holds out a mitten, a flake lands; question on screen"""
    T.cx, T.cy, T.z = 540, 1000, 1.08 - 0.05*ease(u/2.5)
    K.world(T, t, False)
    snowfall(T, t)
    K.nova(T, t, **pose('excited', 'finger_up'))
    K.kiko(T, t, **pose('shock', 'point', look=(0.4, -0.6)))
    flake(T, 450, 760 + 60*ease(u/1.5), 110, seed=5, rot=u*0.3)
    label(T.c, 'EXACTLY', 540, 300, 140, '#ffffff', -0.04, 1.0)
    label(T.c, 'THE SAME?!', 540, 450, 130, '#ffd43b', 0.03, 1.0)

def sh_pair(K, T, t, u, z=1.0):
    """board: two hollow-column crystals, MATCH! stamp, 1988 / WISCONSIN chips"""
    T.cx, T.cy, T.z = 540, 960 + (z - 1.0)*500, z + 0.02*u
    board(T, t, '#14325a', '#1f4675')
    snowfall(T, t, 25, '#cfe9ff', 4)
    sl = ease(u/0.5)
    column(T, 330 - 300*(1 - sl), 1080, 1.3)
    column(T, 750 + 300*(1 - sl), 1080, 1.3)
    label(T.c, '1988', 540, 330, 200, '#ffd43b', -0.04, back(u/0.3, 1.6))
    label(T.c, 'WISCONSIN SNOWSTORM', 540, 500, 70, '#ffffff', 0.02, back((u - 0.3)/0.3, 1.5))
    if u > 1.2:
        label(T.c, 'MATCH!', 540, 1480, 160, '#2fd27a', -0.06, back((u - 1.2)/0.25, 1.8))
    if u > 0.8:
        label(T.c, '=', 540, 1100, 140, '#ffd43b', 0, back((u - 0.8)/0.25, 1.6))

def sh_grow(K, T, t, u):
    """a flake falls down a zigzag path through COLD / WET cloud zones, its arms branching as it goes"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2b3f6e', '#38508a')
    zones = [(420, '-15°C', '#7fd0ff'), (820, 'WET!', '#7dff9a'), (1260, '-5°C', '#ffd43b')]
    for i, (zy, txt, col) in enumerate(zones):
        T.flat(rect(-200, zy - 170, 1500, 340), col, alpha=0.12)
        label(T.c, txt, 200 if i % 2 == 0 else 880, zy, 80, col, 0, back((u - 0.2 - i*0.5)/0.3, 1.5))
    p = ease(u/5.0)
    fy = 280 + 1250*p
    fx = 540 + 160*math.sin(p*math.pi*3)
    T.stroke([(540 + 160*math.sin(q*math.pi*3), 280 + 1250*q) for q in [p*i/30 for i in range(31)]], lw=6, col='#ffffff', seed=9)
    flake(T, fx, fy, 70 + 150*p, seed=int(p*4) + 2, grow=0.25 + 0.75*p, rot=p*0.6)
    label(T.c, 'OWN PATH', 540, 230, 90, '#ffffff', -0.02, back((u - 0.4)/0.3, 1.4))

def camera_icon(T, t, u):
    x, y = 540, 1450
    T.shape(rect(x - 200, y - 110, 400, 240), '#6b5b95', shadow='#4a3e6b', lw=8)
    T.shape(rect(x - 70, y - 160, 140, 60), '#6b5b95', lw=7)
    T.shape(ellipse_pts(x, y + 10, 85, 85), '#bfe8ff', lw=8)
    flake(T, x, y + 10, 60, seed=7, lw=5)
    if (u % 1.2) < 0.1: T.glow(x + 140, y - 70, 60, '#ffffff', rings=((1.0, 0.8),))

def sh_lab(K, T, t, u):
    """lab cold plate: two flakes grow side by side at the same pace, SAME AIR label, TWINS! stamp"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#1b2c4f', '#26406e')
    T.shape(rect(80, 1350, 920, 110), '#9fb3c8', shadow='#6f8297', shade_dir=(0, 1), shade_w=0.4, lw=8)
    label(T.c, 'COLD PLATE', 540, 1405, 60, '#ffffff', 0, 1)
    for k in range(5):
        yy = 1250 - ((tq(t)*80 + k*90) % 420)
        T.stroke([(160 + k*180, yy), (200 + k*180, yy - 40)], lw=6, col='#bff0ff', alpha=0.5)
    g = ease((u - 0.2)/2.2)
    for xx in (300, 780):
        flake(T, xx, 1020, 200, seed=11, grow=0.15 + 0.85*g)
    label(T.c, 'SAME AIR', 540, 330, 130, '#7fd0ff', -0.03, back(u/0.3, 1.6))
    label(T.c, '= TWINS!', 540, 500, 120, '#ffd43b', 0.03, back((u - 1.6)/0.3, 1.6))

def sh_zoom(K, T, t, u):
    """the twins under a giant magnifier: tiny differences circled, then IT DEPENDS stamp"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#1b2c4f', '#26406e')
    flake(T, 300, 1150, 190, seed=11)
    flake(T, 780, 1150, 190, seed=11, rot=0.035)
    m = ease(u/0.6)
    if m > 0.05:
        T.shape(ellipse_pts(780, 1000, 150*m, 150*m, 40), '#ffffff', lw=12, alpha=0.18)
        T.stroke([(780 + 110*m, 1110*1 + 0*m), (780 + 230*m, 1260)], lw=26, col='#8a5a3c')
        T.stroke([(780 + 150*m*math.cos(a), 1000 + 150*m*math.sin(a)) for a in [2*math.pi*i/40 for i in range(41)]], lw=16, col='#ffd43b')
    if u > 0.7:
        label(T.c, 'TINY DIFFERENCES!', 540, 1560, 80, '#ff8fa3', 0.02, back((u - 0.7)/0.3, 1.4))
    if u > 1.6:
        kk = back((u - 1.6)/0.25, 1.8)
        T.c.save(); T.c.translate(540, 520); T.c.rotate(-0.1)
        label(T.c, 'IT DEPENDS!', 0, 0, 150, '#ffd43b', 0, kk); T.c.restore()
    label(T.c, 'ZOOM IN...', 540, 280, 110, '#ffffff', -0.03, back(u/0.3, 1.5))

def shots(K):
    K.punch(0.0, 'TWIN SNOWFLAKES?!', sub='THEY EXIST!', hero=twin_hero, bg=('#4fb3ff', '#0b1f4a'))
    K.custom(1.25, sh_question, sfx='swoop')
    K.custom(K.L(1), sh_pair, sfx='pop')
    K.custom(K.at(1, 0.55), lambda K, T, t, u: sh_pair(K, T, t, u + 1.3, z=1.18), sfx='swoop')
    K.kcu(K.L(2), par=False, emo='shock', gest='hands_head')
    K.ncu(K.L(3), par=False, emo='excited', gest='finger_up')
    K.custom(K.at(3, 0.18), sh_grow, sfx='swoop')
    K.stat(K.L(4), '5,000+', label_txt='SNOWFLAKE PHOTOS', sub='one man, starting in 1885', col='#7fd0ff', icon=camera_icon, bg=('#14325a', '#1f4675'))
    K.custom(K.L(5), sh_lab, sfx='pop')
    K.custom(K.L(6), sh_zoom, sfx='swoop')
    K.end(K.L(7), poll=('TEAM UNIQUE', 'TEAM TWINS'), par=False)

def thumbnail(c, K):
    """'TWIN SNOWFLAKES?!' + two matching flakes (in the video) + 'REAL!' sticker (lab twins) + shocked Kiko"""
    burst(c, W, H, 540, 1100, '#e3f4ff', '#2f7fe0', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    flake(T, 290, 1050, 230, seed=3)
    flake(T, 790, 1050, 230, seed=3)
    label(c, '=', 540, 1080, 170, '#ffd43b', 0, 1)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=540, y=1950, s=1.0, look=(0, -0.4)))
    big_text(c, 'TWIN', 540, 250, 190, max_w=1010)
    big_text(c, 'SNOWFLAKES?!', 540, 450, 150, hl=0, hl_col='#7fd0ff', max_w=1010)
    emoji_burst(c, 860, 700, 130, 'REAL!', '#ffd43b', 0.12)
