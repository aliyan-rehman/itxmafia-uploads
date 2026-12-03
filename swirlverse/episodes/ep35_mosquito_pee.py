"""EP35 - Do mosquitoes really pee on you while they bite? (Short, IS IT TRUE? format with a parallel-world twist)
Format: IS IT TRUE? with the first plain TRUE! verdict (earlier ones were MYTH! / IT DEPENDS / STILL TESTING) + portal twist.
Topic family: insects / bugs (new). Today's earlier Shorts were winter body heat (07:30) and planets (17:00), the long was
exoplanets, so this is a different family. Viewer suggestion from 2026-11-30 ('do mosquitoes poop?', FORMATS.md idea bank).
Gate score: curiosity 5 (gross-but-true surprise, everyone gets bitten), relatable 5 (mosquito bites everywhere: US summer,
PH/PK/IN all year), visual 4 (drinking mosquito with a drop on its tail, -2 C cooling, girls-vs-boys split, balloon
mosquito world), fact certainty 4 (peer-reviewed + Cell Press release + IntechOpen chapter + J Med Entomol), freshness 3
(a few 'mosquitoes pee on you' clips exist; our angle is the built-in air-conditioning drop + a can't-pee parallel world)
= 21/25.
Facts (checked, 2+ sources each):
- While still feeding on blood, mosquitoes excrete drops of fluid from their rear end ('prediuresis'); in mosquitoes the
  fluid is urine plus some fresh blood, which makes it look red (Lahondere & Lazzari, IntechOpen 2013 chapter; Cell Press /
  ScienceDaily 2011 on Current Biology 2012; Briegel 1990 J Med Entomol: An. stephensi extrudes red rectal fluid while
  ingesting blood).
- Long thought to concentrate the meal and cut weight for take-off (Lahondere & Lazzari 2013; Briegel 1990 'concentrating
  the blood protein').
- Blood is much warmer than the mosquito and is gulped fast (ScienceDaily: 'a large amount of hot blood in a short period
  of time'; chapter: blood can be 20 C or more warmer than the insect).
- Anopheles keep one drop on the tip of the abdomen; evaporation cools the abdomen by about 2 C (chapter: 'decreases of
  about 2 C during drop retention'; Scientific American 60-Second Science: 'a couple degrees cooler').
- Only females drink blood; males (and females too) drink flower nectar (ASU Ask A Biologist; chapter: males do not feed on
  blood).
Sources: Lahondere & Lazzari (Current Biology 2012 + IntechOpen 2013), ScienceDaily / Cell Press 2011, Scientific American,
Briegel 1990 (J Med Entomol), ASU Ask A Biologist.
No real people, no brands. Cartoon mosquitoes, generic arm, flower, balloon."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait. Do mosquitoes pee on you while they bite?",
         cap="Wait... do mosquitoes PEE on you while they BITE?!", gap=0.25),
    dict(who=N, text="True! Scientists watched them squeeze out drops while they're still drinking.",
         cap="TRUE! Scientists watched them squeeze out drops while they're still drinking.", gap=0.25),
    dict(who=K_, text="Ewww! Why?", cap="EWWW! WHY?!", gap=0.2),
    dict(who=N, text="Your blood is hot, and a mosquito gulps a lot of it, fast.", gap=0.25),
    dict(who=N, text="So it squeezes out pee, and even a little blood, and holds one drop on its tail.", gap=0.25),
    dict(who=N, text="As the drop dries, it cools the mosquito by about two degrees. Built in air conditioning!",
         cap="As the drop dries, it cools the mosquito by about 2 degrees C. Built-in air conditioning!", gap=0.3),
    dict(who=K_, text="And only the girls bite! Boy mosquitoes just drink flower nectar.", gap=0.3),
    dict(who=N, text="Mosquitoes pee while they bite? True!", cap="Mosquitoes pee while they bite? TRUE!", gap=0.35),
    dict(who=N, text="But in this parallel world, mosquitoes can't pee at all!", gap=0.25),
    dict(who=K_, text="They swell up like balloons, and get too heavy to fly away!", gap=0.35),
    dict(who=N, text="Gross or genius? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep35_mosquito_pee', our_set='park', par_set='park',
    title="Do Mosquitoes PEE on You While They Bite? \U0001F300 #Swirlverse",
    description=("Do mosquitoes really pee on you while they bite? TRUE! While a mosquito is still drinking, it squeezes "
                 "out drops of pee, and even a little blood, from its tail. Your blood is hot and it gulps a lot, fast, "
                 "so it keeps one drop on its tail: as the drop dries, it cools the mosquito by about 2°C. Built-in air "
                 "conditioning! And only female mosquitoes bite; males drink flower nectar. But in this parallel world, "
                 "mosquitoes can't pee at all... \U0001F388\n"
                 "Gross or genius? Comment below \U0001F447\n\n"
                 "Real science: 'prediuresis' = mosquitoes excreting fluid while blood-feeding; Anopheles mosquitoes keep "
                 "a drop on the abdomen that cools it by about 2°C (Lahondère & Lazzari, Current Biology 2012). "
                 "Sources: ScienceDaily / Cell Press, Scientific American, Briegel 1990 (J Med Entomol), ASU Ask A "
                 "Biologist.\n\n"
                 "#shorts #science #mosquito #insects #funfacts #swirlverse"),
    tags=['do mosquitoes pee', 'mosquito pee', 'mosquitoes pee on you', 'mosquito facts', 'why mosquitoes bite',
          'do mosquitoes poop', 'insect facts', 'bug science', 'myth or fact', 'science facts', 'parallel world',
          'science shorts', 'swirlverse', 'animation'],
    topic='do mosquitoes pee on you while they bite / mosquito prediuresis (excrete urine + some fresh blood while still feeding; hot blood gulped fast; Anopheles keep a drop on the abdomen = evaporative cooling ~2 C, Lahondere & Lazzari 2012; also concentrates the meal; only females bite, males drink nectar; can\'t-pee balloon-mosquito world)',
    category='insects / bugs',
    hook='mosquito drinking on an arm + question at 0 s -> TRUE! + drop appears on its tail by ~s3 -> EWWW -> hot blood gulp -> pee + blood drop held on tail -> -2 C air-conditioning stat -> girls bite vs boys drink nectar split -> TRUE verdict -> portal balloon mosquito world',
)
DROPS = []

SKIN = '#ffcfa6'
BLOOD = '#e0334a'
DROPC = '#ff8fa3'

def mosquito(T, t, x, y, s=1.0, face=1, fat=0.0, drop=0.0, red=0.0, wing=True, eyes='happy', col='#5b5f8a'):
    """cartoon mosquito standing on a surface; head on the left when face=1. fat 0..1 swells the abdomen,
    red 0..1 fills it with blood, drop 0..1 grows a drop on the tail tip."""
    def P(dx, dy): return (x + face*dx*s, y + dy*s)
    lw = max(3, 6*s)
    # legs (6 thin bent legs down to y)
    for i, lx in enumerate((-60, 0, 60)):
        kx = lx - face*0
        T.stroke([P(lx, -120), P(lx - 50 + i*20, -60), P(lx - 70 + i*35, 0)], lw=lw, col='#2b2a40')
        T.stroke([P(lx + 10, -120), P(lx + 60 - i*10, -70), P(lx + 90 - i*10, 0)], lw=lw, col='#2b2a40')
    # abdomen (behind thorax), tail end at +x side
    ar = 1 + 0.9*fat
    ax, ay = 200 + 40*fat, -150 - 10*fat
    abd = mixc(col, BLOOD, red)
    pts = [P(ax + 150*math.cos(a), ay + 55*ar*math.sin(a)) for a in [2*math.pi*i/40 for i in range(40)]]
    T.shape(pts, abd, shadow=mixc(abd, '#000000', 0.25), shade_dir=(0.2, 1), shade_w=0.3, lw=lw)
    for k in (-80, -30, 20, 70):
        T.stroke([P(ax + k, ay - 50*ar*0.9), P(ax + k + 6, ay + 50*ar*0.9)], lw=max(2, 4*s), col=mixc(abd, '#000000', 0.35), alpha=0.6)
    tail = P(ax + 150, ay + 10)
    if drop > 0.02:
        r = 34*s*drop
        T.shape(ellipse_pts(tail[0] - face*r*0.2, tail[1] + r*0.9, r, r*1.15, 28), DROPC, shadow='#e0607a', shade_dir=(1, 0.5), shade_w=0.3, lw=max(2, 5*s))
        T.dot(tail[0] - face*r*0.45, tail[1] + r*0.5, max(2, r*0.25), '#ffffff')
    # thorax
    T.shape(ellipse_pts(*P(0, -150), 85*s, 70*s, 36), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0.3, 1), shade_w=0.3, lw=lw)
    # wings (fluttering)
    if wing:
        fl = math.sin(tq(t)*40)*0.5 + 0.5
        for k, ang in enumerate((0.55, 0.95)):
            a = ang + 0.15*fl
            cx, cy = P(70 + 120*math.cos(a), -200 - 120*math.sin(a))
            T.shape(ellipse_pts(cx, cy, 130*s, 45*s, 30, 0, 2*math.pi), '#dff4ff', lw=max(2, 4*s), alpha=0.75)
    # head
    hx, hy = P(-110, -170)
    T.shape(ellipse_pts(hx, hy, 60*s, 55*s, 30), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0.3, 1), shade_w=0.3, lw=lw)
    # proboscis down to skin
    T.stroke([P(-160, -150), P(-215, -70), P(-235, 10)], lw=max(3, 8*s), col='#2b2a40')
    # antennae
    T.stroke([P(-130, -215), P(-170, -300), P(-150, -330)], lw=max(2, 5*s), col='#2b2a40')
    T.stroke([P(-100, -220), P(-110, -310), P(-80, -340)], lw=max(2, 5*s), col='#2b2a40')
    # big cute eyes
    for ex in (-130, -88):
        ep = P(ex, -185)
        T.shape(ellipse_pts(ep[0], ep[1], 22*s, 26*s, 20), '#ffffff', lw=max(2, 4*s))
        if eyes == 'shock':
            T.dot(ep[0], ep[1], 7*s, '#1d1a2e')
        else:
            T.dot(ep[0] - face*5*s, ep[1] + 4*s, 11*s, '#1d1a2e')
            T.dot(ep[0] - face*1*s, ep[1] - 3*s, 4*s, '#ffffff')

def arm(T, y=1250, col=SKIN):
    """a big arm/skin surface across the frame, top edge at y"""
    T.shape([(-200, y + 30), (300, y - 10), (800, y + 10), (1300, y - 20), (1300, 2600), (-200, 2600)], col,
            shadow='#e9a97f', shade_dir=(0, 1), shade_w=0.35, lw=9)
    for hx in (120, 420, 690, 950):
        T.stroke([(hx, y + 60), (hx + 18, y + 40)], lw=4, col='#d8956a', alpha=0.7)

def heat_waves(T, t, x, y, r, col='#ff6b3d'):
    for k in range(3):
        rr = r + ((tq(t)*120 + k*60) % 180)
        T.stroke([(x + rr*math.cos(a), y + rr*math.sin(a)) for a in [math.pi*(1.15 + 0.7*i/20) for i in range(21)]],
                 lw=10, col=col, alpha=max(0, 1 - (rr - r)/180))

def flower(T, x, y, s=1.0):
    T.stroke([(x, y), (x + 10*s, y + 380*s)], lw=max(4, 12*s), col='#3aa857')
    for i in range(6):
        a = i*math.pi/3
        T.shape(ellipse_pts(x + 70*s*math.cos(a), y + 70*s*math.sin(a), 55*s, 55*s, 24), '#ff8fd0', lw=max(3, 6*s))
    T.shape(ellipse_pts(x, y, 48*s, 48*s, 24), '#ffd43b', lw=max(3, 6*s))

def sh_bite(K, T, t, u):
    """close-up: mosquito drinking on an arm in the park, question on screen at 0 s, belly fills red"""
    T.cx, T.cy, T.z = 540, 1050, 1.06 - 0.05*ease(u/2.5)
    K.world(T, t, False)
    arm(T, 1330)
    k = ease(u/2.4)
    mosquito(T, t, 400, 1335, 1.45, 1, fat=0.4*k, red=0.6*k, eyes='happy')
    kin(T.c, t, 'SLURP!', t - u + 0.5, 830, 1100, 90, '#ff4fa3', 0.08)
    label(T.c, 'MOSQUITOES PEE', 540, 300, 110, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'ON YOU?!', 540, 450, 150, '#ffd43b', 0.03, back((u - 0.25)/0.3, 1.6))

def sh_true(K, T, t, u):
    """zoom on the mosquito: a drop appears on its tail while it keeps drinking, TRUE! + arrow"""
    T.cx, T.cy, T.z = 540, 1100, 1.0 + 0.03*ease(u/3)
    K.world(T, t, False)
    arm(T, 1400)
    d = ease((u - 0.5)/1.2)
    mosquito(T, t, 380, 1405, 1.6, 1, fat=0.55, red=0.75, drop=d, eyes='happy')
    label(T.c, 'TRUE!', 540, 330, 190, '#2fd27a', -0.06, back(u/0.25, 1.8))
    if d > 0.3:
        label(T.c, 'PEE DROP!', 760, 620, 100, '#ff4fa3', 0.05, back((u - 0.9)/0.3, 1.6))
        arrow(T.c, 780, 700, 920, 1130, '#ff4fa3', 20)
    label(T.c, 'WHILE STILL DRINKING', 540, 1560, 64, '#ffffff', 0, back((u - 1.6)/0.3, 1.4), FONT, 10)

def sh_gulp(K, T, t, u):
    """board: mosquito belly balloons with HOT blood, heat waves, GULP x3"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t)
    k = ease(u/2.6)
    arm(T, 1450)
    mosquito(T, t, 400, 1455, 1.5, 1, fat=0.2 + 0.8*k, red=0.3 + 0.7*k, eyes='shock' if k > 0.6 else 'happy')
    heat_waves(T, t, 700, 1150, 150)
    label(T.c, 'HOT BLOOD', 540, 330, 140, '#ff6b3d', -0.04, back(u/0.3, 1.6))
    for i in range(3):
        kin(T.c, t, 'GULP!', t - u + 0.4 + i*0.6, 300 + i*240, 560 + (i % 2)*90, 80, '#ffd43b', (-0.1, 0.06, -0.03)[i])

def sh_drop(K, T, t, u):
    """board: big side-view mosquito, arrows: pee + a little blood out of the tail -> one drop held on the tail"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t)
    d = ease((u - 0.6)/1.4)
    mosquito(T, t, 390, 1400, 1.55, 1, fat=0.8, red=0.9, drop=d, eyes='happy')
    label(T.c, 'PEE', 540, 320, 140, '#ffd43b', -0.04, back(u/0.3, 1.6))
    label(T.c, '+ A LITTLE BLOOD', 540, 460, 80, '#ff4fa3', 0.03, back((u - 0.4)/0.3, 1.5))
    if d > 0.3:
        label(T.c, 'HOLDS 1 DROP', 640, 1580, 90, '#ffffff', -0.03, back((u - 1.4)/0.3, 1.5))
        arrow(T.c, 800, 1500, 920, 1290, '#ffd43b', 18)

def drop_icon(T, t, u):
    x, y = 540, 1450
    T.shape([(x, y - 220)] + [(x + 130*math.cos(a), y + 130*math.sin(a)) for a in [math.pi*(-0.15 + 1.3*i/24) for i in range(25)]],
            '#7fd0ff', shadow='#3d8fd8', shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    for k in range(3):
        yy = y - 300 - ((tq(t)*90 + k*50) % 150)
        T.stroke([(x - 160 + k*20, yy), (x - 230 + k*20, yy - 30)], lw=8, col='#bff0ff', alpha=0.8)
        T.stroke([(x + 160 - k*20, yy), (x + 230 - k*20, yy - 30)], lw=8, col='#bff0ff', alpha=0.8)

def draw_girl(T, t, x, y):
    T.shape([(x - 250, y + 190), (x + 200, y + 175), (x + 200, y + 380), (x - 250, y + 380)], SKIN, shadow='#e9a97f', shade_dir=(0, 1), shade_w=0.35, lw=8)
    mosquito(T, t, x - 50, y + 185, 0.6, 1, fat=0.5, red=0.8, drop=0.6)
    label(T.c, 'BLOOD', x, y + 640, 80, '#ff4fa3', 0, 1)

def draw_boy(T, t, x, y):
    flower(T, x + 30, y + 120, 0.95)
    mosquito(T, t, x - 10, y + 70, 0.65, -1, fat=0.0, red=0.0, col='#6b8a5b')
    label(T.c, 'NECTAR', x, y + 640, 80, '#7dff9a', 0, 1)

def sh_balloon(K, T, t, u):
    """parallel park: a can't-pee mosquito puffed up like a balloon, wings buzzing, it can't lift off; Kiko laughs"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.nova(T, t, **pose('shock', 'hands_head', x=950))
    K.kiko(T, t, **pose('happy', 'point', x=170, look=(0.6, -0.4)))
    k = ease(u/1.5)
    bob = 18*math.sin(tq(t)*9)
    mosquito(T, t, 500, 1560 + 0.3*bob, 0.75, 1, fat=1.0 + 1.2*k, red=0.9, eyes='shock')
    label(T.c, 'TOO HEAVY!', 540, 360, 130, '#ffd43b', -0.04, back((u - 0.5)/0.3, 1.6))
    kin(T.c, t, 'BZZZ...', t - u + 1.0, 560, 560, 90, '#ffffff', 0.05)

def shots(K):
    K.custom(0.0, sh_bite, sfx='pop')
    K.custom(K.L(1), sh_true, sfx='swoop')
    K.kcu(K.L(2), par=False, emo='shock', gest='hands_head')
    K.custom(K.L(3), sh_gulp, sfx='pop')
    K.custom(K.L(4), sh_drop, sfx='swoop')
    K.stat(K.L(5), '-2°C', label_txt='THE DROP COOLS IT', sub='built-in air conditioning!', col='#7fd0ff', icon=drop_icon)
    K.versus(K.L(6), 'GIRLS', 'BOYS', lcol='#ff4fa3', rcol='#7dff9a', title='VS', draw_left=draw_girl, draw_right=draw_boy)
    K.verdict(K.L(7), 'TRUE!', col='#2fd27a', sub='they pee while they drink')
    K.hook(K.L(8), portal_line=8, portal_f=0.45)
    K.arrive(tag_text='WORLD #35 · NO-PEE BUGS')
    K.custom(K.S(9) + 0.1, sh_balloon, sfx='boing')
    K.end(K.L(10), poll=('GROSS', 'GENIUS'))

def thumbnail(c, K):
    """'THEY PEE ON YOU?!' + big drinking mosquito with a drop on its tail (in the video) + 'TRUE!' sticker + arrow"""
    burst(c, W, H, 540, 1250, '#ffe3ea', '#ff4fa3', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    arm(T, 1560)
    mosquito(T, 0.3, 360, 1565, 1.7, 1, fat=0.7, red=0.85, drop=1.0, eyes='happy')
    big_text(c, 'MOSQUITOES', 540, 250, 150, max_w=1010)
    big_text(c, 'PEE ON YOU?!', 540, 440, 170, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 820, 760, 150, 'TRUE!', '#2fd27a', 0.1)
    arrow(c, 820, 920, 940, 1280, '#ff2d55', 30)
