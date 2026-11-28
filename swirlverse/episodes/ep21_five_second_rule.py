"""EP21 - Is the 5-second rule TRUE? (Short, IS IT TRUE? format with a parallel-world test, built with shortkit)
Format: IS IT TRUE? (verdict MYTH!) + portal test ("patient germs world"). Topic family: microbes / food safety
(today's 5 PM Short was everyday physics, so this is a different family).
Gate score: curiosity 5 (everyone has dropped food), relatable 5, visual 4 (germs jumping onto a cookie, food line-up),
fact certainty 5 (peer-reviewed Rutgers study + earlier Clemson work), freshness 3 (popular question; our angle is the
food/floor ranking plus a parallel world where germs really wait 5 seconds with tiny stopwatches) = 22/25.
Facts (checked):
- Rutgers University study (Miranda & Schaffner, 2016, Applied and Environmental Microbiology): bacteria can transfer
  from a surface to food in less than 1 second ("the five-second rule is a significant oversimplification").
  Tested 4 surfaces (stainless steel, ceramic tile, wood, carpet), 4 foods (watermelon, bread, buttered bread,
  gummy candy) and contact times of <1, 5, 30 and 300 s.
- Moisture matters most: watermelon picked up the most bacteria, gummy candy the least.
- Carpet transferred far fewer bacteria than tile or stainless steel.
- Longer contact generally means more transfer (so 5 s is not "safe", and longer is still worse).
- Earlier Clemson University work (Dawson et al., 2007) also found bacteria transfer within 5 seconds.
Sources: Rutgers Today news release (2016); ScienceDaily / EurekAlert (same release); Smithsonian Magazine;
Scientific American "Fact or Fiction?: The 5-Second Rule for Dropped Food"; Clemson University.
Health: general food-safety fact only, no medical advice. No real people, no brands. Generic cookie and foods."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Oops, I dropped my cookie! Five second rule, right?",
         cap="Oops, I dropped my cookie! 5-second rule, right?", gap=0.3),
    dict(who=N, text="Scientists tested it. Germs can jump onto food in less than one second!",
         cap="Scientists tested it. Germs can jump onto food in less than 1 second!", gap=0.3),
    dict(who=N, text="Wet foods, like watermelon, picked up the most germs.", gap=0.3),
    dict(who=N, text="Dry gummy candy picked up the least.", gap=0.3),
    dict(who=K_, text="Wait, does the floor matter too?", gap=0.3),
    dict(who=N, text="Yes! Carpet passed fewer germs than tile or steel. And longer is always worse.", gap=0.3),
    dict(who=N, text="So, five safe seconds? Myth!", cap="So, 5 safe seconds? MYTH!", gap=0.35),
    dict(who=N, text="But in this parallel world, germs really wait five seconds before they jump.",
         cap="But in this parallel world, germs really wait 5 seconds before they jump.", gap=0.3),
    dict(who=K_, text="Ha! They're lining up with tiny stopwatches!", gap=0.35),
    dict(who=N, text="Real germs can't count. When in doubt, throw it out.", gap=0.35),
    dict(who=N, text="Patient germs, or speedy germs? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep21_five_second_rule', our_set='room', par_set='room',
    title="Is the 5-SECOND Rule TRUE? \U0001F300 #Swirlverse",
    description=("Is the 5-second rule true? Myth! In a Rutgers University study, germs jumped from the floor onto food "
                 "in less than 1 second. Wet foods like watermelon picked up the most, dry gummy candy the least, "
                 "carpet passed fewer germs than tile or steel, and longer contact always meant more germs. "
                 "But in this parallel world, germs really wait 5 seconds... ⏱️\n"
                 "Patient germs or speedy germs? Comment below \U0001F447\n\n"
                 "Real science: Rutgers researchers tested 4 foods on 4 surfaces for under 1, 5, 30 and 300 seconds. "
                 "Moisture mattered most. Earlier work at Clemson University also found germs move within seconds. "
                 "Sources: Rutgers University (Applied and Environmental Microbiology, 2016), Smithsonian Magazine, "
                 "Scientific American.\n\n"
                 "#shorts #science #fivesecondrule #germs #mythbusting #swirlverse"),
    tags=['5 second rule', 'five second rule', 'is the 5 second rule true', 'dropped food', 'germs', 'bacteria',
          'food science', 'myth or fact', 'science myths', 'parallel world', 'science shorts', 'swirlverse', 'animation'],
    topic='is the 5-second rule true / food dropped on the floor (germs transfer in <1 s, watermelon most, gummy least, carpet < tile/steel, longer = more; patient-germs world)',
    category='microbes / food safety',
    hook='kiko drops cookie cold open -> germs jump <1 s -> food ranking -> floor ranking -> MYTH verdict -> portal test',
)
DROPS = []

GERM_COLS = ('#7ee06a', '#5fd3c4', '#b78cff', '#9be36a')

def germ(T, x, y, r, t, col='#7ee06a', seed=0, happy=True):
    """cute round microbe with little spikes and a face"""
    wob = math.sin(tq(t)*6 + seed)*0.08
    for i in range(8):
        a = i*math.pi/4 + seed
        T.stroke([(x + math.cos(a)*r*0.9, y + math.sin(a)*r*0.9), (x + math.cos(a)*r*1.35, y + math.sin(a)*r*1.35)], lw=max(3, r*0.14))
    T.shape(ellipse_pts(x, y, r*(1 + wob), r*(1 - wob), 22), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0.4), shade_w=0.3, lw=max(3, r*0.12))
    for ex in (-0.32, 0.32): T.dot(x + ex*r, y - 0.12*r, max(2, r*0.14), '#1d1a2e')
    if happy: T.stroke([(x - 0.3*r, y + 0.25*r), (x, y + 0.42*r), (x + 0.3*r, y + 0.25*r)], lw=max(2, r*0.09))

def cookie(T, x, y, r, bite=False):
    T.shape(ellipse_pts(x, y, r, r*0.92, 30), '#d99a52', shadow='#b5773a', shade_dir=(1, 0.4), shade_w=0.3, lw=7)
    for (dx, dy) in ((-0.4, -0.3), (0.3, -0.4), (0.1, 0.2), (-0.3, 0.4), (0.45, 0.25)):
        T.dot(x + dx*r, y + dy*r, r*0.11, '#5a3418')

def watermelon(T, x, y, s):
    pts = [(x - 150*s, y), (x + 150*s, y)] + [(x + 150*s*math.cos(a), y - 150*s*math.sin(a)*0.0 + 0) for a in ()]
    arc = [(x + 150*s*math.cos(a), y + 150*s*math.sin(a)) for a in [i*math.pi/16 for i in range(17)]]
    T.shape(arc, '#3fae4f', lw=7)
    inner = [(x + 128*s*math.cos(a), y + 128*s*math.sin(a)*0.98) for a in [i*math.pi/16 for i in range(17)]]
    T.shape(inner, '#ff5a6e', lw=5)
    for (dx, dy) in ((-60, 40), (0, 70), (60, 40), (-25, 100), (30, 100)): T.dot(x + dx*s, y + dy*s, 9*s, '#2a1a14')
    for k in range(3):
        T.dot(x - 70*s + k*60*s, y + 135*s + 20*s, 10*s, '#7fd0ff')   # juice drips

def gummy(T, x, y, s, col='#ffb02e'):
    """generic gummy candy blob (no brand shape)"""
    T.shape(rect(x - 80*s, y - 140*s, 160*s, 140*s), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.25, lw=7)
    T.shape(ellipse_pts(x, y - 140*s, 80*s, 40*s, 20), col, lw=7)
    T.dot(x - 30*s, y - 90*s, 14*s, '#ffffff')

def stopwatch(T, x, y, r, a):
    T.shape(rect(x - r*0.18, y - r*1.35, r*0.36, r*0.3), '#ffffff', lw=max(3, r*0.1))
    T.shape(ellipse_pts(x, y, r, r, 26), '#ffffff', lw=max(3, r*0.12))
    T.stroke([(x, y), (x + math.sin(a)*r*0.75, y - math.cos(a)*r*0.75)], lw=max(3, r*0.12), col='#ff2d55')

# ---------------------------------------------------------------- shots
def sh_cold(K, T, t, u):
    """kitchen: Kiko drops a cookie, it falls to the floor"""
    T.cx, T.cy, T.z = 540, 1000, 1.14 - 0.1*ease(u/2.5)
    K.world(T, t, False)
    K.kiko(T, t, **pose('shock' if u > 0.6 else 'happy', 'arms_up' if u > 0.6 else 'point', x=330, look=(0.6, 0.6)))
    K.nova(T, t, **pose('smug', 'hips', x=900))
    fy = 1150 + 420*ease(u/0.6)
    cookie(T, 560, fy, 70)
    label(T.c, 'THE 5-SECOND', 540, 330, 120, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'RULE: TRUE?', 540, 480, 120, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.6))

def sh_jump(K, T, t, u):
    """close on the cookie on the floor: germs leap on, stopwatch shows 0.9 s"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    T.flat(rect(-500, -500, 2100, 1900), '#fff0d6')
    for i in range(-2, 14):
        T.shape(rect(i*180 - 40, 1150, 176, 176), '#e8d9c4' if i % 2 else '#f4e9d8', lw=5)
        T.shape(rect(i*180 - 130, 1330, 176, 176), '#f4e9d8' if i % 2 else '#e8d9c4', lw=5)
        T.shape(rect(i*180 - 40, 1510, 176, 176), '#e8d9c4' if i % 2 else '#f4e9d8', lw=5)
    T.flat(rect(-500, 1690, 2100, 600), '#e8d9c4')
    cookie(T, 540, 1240, 200)
    for i in range(7):
        k = ease((u - 0.25 - i*0.08)/0.45)
        sx, sy = 120 + i*140, 1620
        ex, ey = 400 + (i % 4)*90, 1150 + (i // 4)*120
        x = sx + (ex - sx)*k; y = sy + (ey - sy)*k - math.sin(k*math.pi)*300
        germ(T, x, y, 42, t, GERM_COLS[i % 4], i)
    stopwatch(T, 860, 760, 110, min(u, 0.9)*2*math.pi/1.0*0.9)
    v = min(0.9, 0.9*ease((u - 0.2)/0.9))
    label(T.c, f'{v:.1f} SEC', 860, 960, 80, '#ff2d55', 0.03, back((u - 0.2)/0.3, 1.5))
    label(T.c, 'GERMS JUMP IN', 540, 330, 110, '#ffffff', -0.03, back((u - 0.05)/0.3, 1.5))
    label(T.c, 'UNDER 1 SECOND!', 540, 480, 110, '#ffd43b', 0.02, back((u - 0.3)/0.3, 1.5))

def food_rank(T, t, u, show_gummy):
    """watermelon covered in germs vs gummy with one germ"""
    board(T, t, '#1f2a4a', '#2c3a63')
    watermelon(T, 300, 1050, 1.25)
    n = int(9*ease((u - 0.3)/0.9)) if not show_gummy else 9
    for i in range(n):
        germ(T, 140 + (i % 5)*80, 1020 + (i // 5)*90 - 40, 34, t, GERM_COLS[i % 4], i)
    label(T.c, 'WET', 300, 1400, 90, '#7fd0ff', -0.03, 1)
    label(T.c, 'MOST GERMS', 300, 1510, 66, '#ff4fa3', 0.02, 1)
    if show_gummy:
        k = ease(u/0.35)
        gummy(T, 790 + 300*(1 - k), 1240, 1.4)
        germ(T, 820 + 300*(1 - k), 980, 34, t, GERM_COLS[1], 3)
        label(T.c, 'DRY', 790, 1400, 90, '#ffd43b', 0.03, back((u - 0.3)/0.3, 1.5))
        label(T.c, 'LEAST', 790, 1510, 66, '#7ee06a', -0.02, back((u - 0.4)/0.3, 1.5))

def sh_melon(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    food_rank(T, t, u, False)
    label(T.c, 'FOOD MATTERS', 540, 330, 110, '#ffffff', -0.02, back(u/0.3, 1.4))

def sh_gummy(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    food_rank(T, t, u, True)
    label(T.c, 'FOOD MATTERS', 540, 330, 110, '#ffffff', -0.02, 1)

def sh_floor(K, T, t, u):
    """3 floor swatches with germ bars: carpet low, tile + steel high; + a 'LONGER = MORE' line"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    items = (('CARPET', '#c46ad8', 0.25), ('TILE', '#f4e9d8', 0.9), ('STEEL', '#c7d3df', 0.95))
    for i, (name, col, v) in enumerate(items):
        x = 230 + i*310; k = ease((u - 0.2 - i*0.25)/0.6)
        T.shape(rect(x - 120, 1350, 240, 110), col, lw=7)
        if name == 'CARPET':
            for j in range(10): T.stroke([(x - 105 + j*23, 1460), (x - 100 + j*23, 1365)], lw=4, col='#9a48b0')
        h = 700*v*k
        T.shape(rect(x - 70, 1330 - h, 140, max(h, 2)), '#7ee06a', shadow='#56b84a', shade_dir=(1, 0), shade_w=0.2, lw=7)
        if k > 0.8: germ(T, x, 1330 - h - 60, 40, t, GERM_COLS[i], i)
        label(T.c, name, x, 1540, 64, '#ffffff', 0, back((u - 0.2 - i*0.25)/0.3, 1.4))
    label(T.c, 'FLOOR MATTERS', 540, 330, 104, '#ffffff', -0.02, back(u/0.3, 1.4))
    if u > 2.2: kin(T.c, t, 'LONGER = MORE GERMS', K.at(5, 0) + 2.2, 540, 500, 76, '#ffd43b', 0.03)

def sh_wait(K, T, t, u):
    """parallel kitchen: germs queue next to a dropped cookie holding tiny stopwatches; Kiko laughs"""
    T.cx, T.cy, T.z = 540, 1000, 1.05 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.kiko(T, t, **pose('excited', 'point', x=260, look=(0.8, 0.5)))
    K.nova(T, t, **pose('smug', 'present', x=930))
    cookie(T, 740, 1560, 80)
    for i in range(4):
        gx = 380 + i*85
        germ(T, gx, 1660 - (i % 2)*25, 36, t, GERM_COLS[i % 4], i)
        stopwatch(T, gx, 1575 - (i % 2)*25, 24, tq(t)*3 + i)
    left = max(0, 5 - int(u*1.6))
    label(T.c, 'GERMS WAIT', 540, 330, 120, '#ffd43b', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, f'{left}...', 540, 500, 130, '#ffffff', 0.04, back((u - 0.2)/0.3, 1.5))

def sh_throw(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t)
    cookie(T, 540, 900 + 500*ease((u - 0.5)/0.6), 120)
    T.shape(rect(400, 1250, 280, 330), '#7a8aa6', shadow='#5d6b84', shade_dir=(1, 0), shade_w=0.2, lw=8)
    T.shape(rect(380, 1220, 320, 50), '#9aa9c4', lw=8)
    label(T.c, 'WHEN IN DOUBT,', 540, 330, 100, '#ffffff', -0.03, back(u/0.3, 1.4))
    label(T.c, 'THROW IT OUT!', 540, 470, 110, '#ffd43b', 0.02, back((u - 0.25)/0.3, 1.4))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_jump, sfx='swoop')
    K.custom(K.L(2), sh_melon, sfx='blip')
    K.custom(K.L(3), sh_gummy, sfx='boing')
    K.kcu(K.L(4), par=False, emo='confused', gest='shrug')
    K.custom(K.L(5), sh_floor, sfx='swoop')
    K.verdict(K.L(6), 'MYTH!', sub='germs jump in under 1 second')
    K.hook(K.L(7), portal_line=7, portal_f=0.45)
    K.arrive(tag_text='WORLD #21 · PATIENT GERMS')
    K.custom(K.S(8) + 0.8, sh_wait, sfx='boing')
    K.custom(K.L(9), sh_throw, sfx='blip')
    K.end(K.L(10), poll=('PATIENT GERMS', 'SPEEDY GERMS'))

def thumbnail(c, K):
    """huge '5-SECOND RULE?', shocked Kiko, cookie with germs leaping on, '0.9 SEC!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#ffe9a8', '#1f6a4c', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    cookie(T, 760, 1500, 190)
    for i, (gx, gy) in enumerate(((620, 1290), (760, 1240), (900, 1320), (700, 1420), (860, 1460))):
        germ(T, gx, gy, 52, 0.0, GERM_COLS[i % 4], i)
    P = pose('shock', 'hands_head'); P.update(x=260, y=2300, s=1.75, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, '5-SECOND RULE?', 540, 250, 140, max_w=1000)
    big_text(c, 'MYTH!', 540, 470, 230, hl=0, hl_col='#ff4fa3', max_w=1010)
    emoji_burst(c, 800, 790, 130, 'UNDER 1 SEC!', '#ff2d55', 0.15)
    arrow(c, 820, 940, 760, 1200, '#ffd43b', 26)
