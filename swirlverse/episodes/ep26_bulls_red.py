"""EP26 - Do bulls really hate the colour red? (Short, IS IT TRUE? format with a parallel-world test, built with shortkit)
Format: IS IT TRUE? (verdict MYTH!) + portal test ("red-mad bull world"). Topic family: animal senses / colour vision
(today's 07:30 Short was space and the 17:00 Short was the human body, so this is a different family).
Gate score: curiosity 5 (everyone has heard "red makes bulls angry"), relatable 4 (cartoons, sayings like "seeing red"),
visual 5 (bull, waving capes, 3-cone vs 2-cone eye, capes of different colours), fact certainty 4 (vision science +
repeated public tests), freshness 3 (common myth; our angle is the cone count plus a parallel world where bulls really
do go wild for every red thing) = 21/25.
Facts (checked):
- Humans have three types of colour cones; cattle (bulls included) have only two, so they are dichromats and cannot tell
  red from green the way we can (West Texas A&M University, Dr. Christopher Baird, "Science Questions with Surprising
  Answers"; Live Science "Why do bulls charge when they see red?").
- In tests, bulls charged whichever cape or cloth was moving, whatever its colour (blue, white, red), and did not charge a
  still red one; it is the movement that triggers the charge (Live Science; Ripley's / Wonderopolis summaries of the
  same tests; WTAMU).
- The video avoids bullfighting scenes: the test is shown as moving vs still capes on a field.
Sources: Live Science; West Texas A&M University (wtamu.edu, Baird 2012); Wonderopolis (National Center for Families
Learning); Ripley's.
No real people, no brands. Generic cartoon bull, capes and field."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Bulls get angry when they see red, right?", cap="Bulls get ANGRY when they see RED, right?", gap=0.3),
    dict(who=N, text="Plot twist! Bulls can't even see red the way we do.", gap=0.3),
    dict(who=N, text="Our eyes have three kinds of colour cones. Cattle have only two.",
         cap="Our eyes have 3 kinds of colour cones. Cattle have only 2.", gap=0.3),
    dict(who=N, text="So a red cape doesn't pop out for a bull at all.", gap=0.3),
    dict(who=K_, text="Then why does it charge the cape?", gap=0.3),
    dict(who=N, text="It's the movement! In tests, bulls charged whichever cape was moving: blue, white or red.", gap=0.3),
    dict(who=N, text="So, bulls hate red? Myth!", cap="So, bulls hate red? MYTH!", gap=0.35),
    dict(who=N, text="But in this parallel world, bulls really do go wild for anything red.", gap=0.3),
    dict(who=K_, text="Red apples, red balloons, red socks... run!", cap="Red apples, red balloons, red socks... RUN!", gap=0.35),
    dict(who=N, text="Real bulls don't care about red. It's the waving that gets them!", gap=0.35),
    dict(who=N, text="Angry at red, or angry at waving? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep26_bulls_red', our_set='park', par_set='park',
    title="Do Bulls REALLY Hate the Color Red? \U0001F300 #Swirlverse",
    description=("Do bulls really hate the colour red? Myth! Our eyes have 3 kinds of colour cones, but cattle have only 2, "
                 "so bulls can't see red the way we do. In tests, bulls charged whichever cape was moving, blue, white "
                 "or red. It's the movement, not the colour! But in this parallel world, bulls really do go wild for "
                 "anything red... \U0001F402\n"
                 "Angry at red or angry at waving? Comment below \U0001F447\n\n"
                 "Real science: cattle are dichromats (2 cone types) and can't tell red from green like we do. "
                 "Sources: Live Science, West Texas A&M University (Science Questions with Surprising Answers), Wonderopolis.\n\n"
                 "#shorts #science #bulls #animals #mythbusting #swirlverse"),
    tags=['do bulls hate red', 'do bulls hate the color red', 'are bulls colorblind', 'bulls and red', 'bull',
          'animal vision', 'color blind animals', 'myth or fact', 'science myths', 'animal science', 'parallel world',
          'science shorts', 'swirlverse', 'animation'],
    topic='do bulls hate the colour red / bull colour vision (cattle have 2 cone types vs our 3, red-green colourblind; bulls charge whichever cape moves, any colour; red-mad bull world)',
    category='animals / senses',
    hook='kiko waves red cape at bull cold open -> NOPE stat by s3 -> 3 vs 2 cones -> you-see vs bull-sees cape -> moving-cape test -> MYTH verdict -> portal test (bull chases every red thing)',
)
DROPS = []

BROWN, BROWN_SH = '#8a5a3c', '#6a4028'
RED = '#ff2d3b'

def bull(T, x, y, s, t, face=1, run=0.0, mad=False, seed=0):
    """cute generic cartoon bull, facing right (face=1) or left (-1); run 0..1 = gallop"""
    g = math.sin(tq(t)*14 + seed)*run
    for i, lx in enumerate((-90, -40, 50, 100)):
        sw = g*25*(1 if i % 2 else -1)
        T.shape(rect(x + face*lx*s - 16*s + sw*s, y + 30*s, 32*s, 110*s), BROWN_SH, lw=max(3, 6*s))
        T.shape(rect(x + face*lx*s - 20*s + sw*s, y + 132*s, 40*s, 24*s), '#2a2030', lw=max(3, 5*s))
    T.stroke([(x - face*150*s, y - 20*s), (x - face*190*s, y + 40*s + 10*g*s)], lw=max(3, 7*s), col=BROWN_SH)
    T.shape(ellipse_pts(x, y, 160*s, 85*s, 32), BROWN, shadow=BROWN_SH, shade_dir=(0.2, 1), shade_w=0.3, lw=max(3, 7*s))
    hx, hy = x + face*165*s, y - 55*s + 6*g*s
    for d in (-1, 1):
        T.shape([(hx + d*35*s, hy - 45*s), (hx + d*85*s, hy - 95*s), (hx + d*95*s, hy - 140*s), (hx + d*60*s, hy - 85*s), (hx + d*20*s, hy - 30*s)],
                '#fff2d0', lw=max(3, 6*s))
    T.shape(ellipse_pts(hx, hy, 72*s, 80*s, 28), BROWN, shadow=BROWN_SH, shade_dir=(1, 0.4), shade_w=0.25, lw=max(3, 7*s))
    T.shape(ellipse_pts(hx, hy + 50*s, 55*s, 36*s, 24), '#f4b7a6', lw=max(3, 6*s))
    T.dot(hx - 18*s, hy + 50*s, 7*s, '#1d1a2e'); T.dot(hx + 18*s, hy + 50*s, 7*s, '#1d1a2e')
    for d in (-1, 1):
        T.dot(hx + d*28*s, hy - 15*s, 14*s, '#ffffff'); T.dot(hx + d*28*s + face*4*s, hy - 13*s, 7*s, '#1d1a2e')
        if mad: T.stroke([(hx + d*45*s, hy - 38*s), (hx + d*12*s, hy - 28*s)], lw=max(2, 6*s))
    if mad or run > 0.3:
        for k in range(2):
            px = hx + face*(70 + 30*k)*s + face*((tq(t)*200) % 60)*s
            T.shape(ellipse_pts(px, hy + 55*s - k*20*s, 18*s, 12*s, 12), '#ffffff', lw=max(2, 4*s), alpha=0.8)

def cape(T, x, y, s, t, col=RED, wave=1.0):
    """cloth on a stick; wave 0 = still"""
    w = math.sin(tq(t)*9)*wave
    T.stroke([(x - 10*s, y - 120*s), (x + 140*s, y - 120*s)], lw=max(3, 10*s), col='#6a4028')
    pts = [(x, y - 120*s), (x + 130*s, y - 120*s), (x + (140 + 40*w)*s, y + 80*s), (x + (70 + 30*w)*s, y + 110*s), (x + (-10 + 20*w)*s, y + 90*s)]
    T.shape(pts, col, shadow=mixc(col, '#000000', 0.25), shade_dir=(1, 0.3), shade_w=0.3, lw=max(3, 7*s))

def sh_cold(K, T, t, u):
    """park: Kiko waves a red cape, bull stares; question on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    bull(T, 740, 1420, 1.0, t, face=-1, mad=True)
    K.kiko(T, t, **pose('excited', 'point', x=250, look=(0.8, 0.1)))
    cape(T, 330, 1300, 1.1, t)
    label(T.c, 'BULLS HATE', 540, 330, 130, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'RED: TRUE?', 540, 480, 130, RED, 0.03, back((u - 0.2)/0.3, 1.6))

def bull_icon(T, t, u):
    bull(T, 540, 1520, 1.1, t, face=1)
    T.shape(rect(820, 1280, 90, 90), RED, lw=7)
    T.stroke([(800, 1260), (930, 1390)], lw=14, col='#ffffff'); T.stroke([(930, 1260), (800, 1390)], lw=14, col='#ffffff')

def eye(T, x, y, r, cones, u):
    T.shape(ellipse_pts(x, y, r, r*0.7, 36), '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y, r*0.45, r*0.45, 28), '#6fb3ff', lw=6)
    T.dot(x, y, r*0.2, '#1d1a2e')
    n = len(cones)
    for i, col in enumerate(cones):
        k = back((u - 0.4 - i*0.25)/0.3, 1.6)
        if k > 0: T.shape(ellipse_pts(x + (i - (n - 1)/2)*120, y + r + 120, 48*k, 48*k, 20), col, lw=7)

def sh_cones(K, T, t, u):
    """board: YOUR eye = 3 cone dots (red, green, blue); BULL eye = 2 (blue, yellow-green)"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    board(T, t, '#1f2a4a', '#2c3a63')
    eye(T, 540, 640, 150, ('#ff2d3b', '#3fd06f', '#3a7bff'), u)
    label(T.c, 'YOU: 3 CONES', 540, 470, 90, '#ffffff', -0.02, back((u - 0.1)/0.3, 1.5))
    k = u - 1.6
    if k > 0:
        eye(T, 540, 1330, 150, ('#3a7bff', '#c9d64a'), k)
        label(T.c, 'BULL: 2 CONES', 540, 1160, 90, '#ffd43b', 0.02, back(k/0.3, 1.5))

def sh_view(K, T, t, u):
    """split: what you see (bright red cape) vs a rough idea of the bull's view (dull, no red pop)"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#7fc46a'); T.flat(rect(540, -500, 1100, 3000), '#9a9a72')
    sl = ease(u/0.35)
    cape(T, 160 - 300*(1 - sl), 1050, 1.6, t, RED)
    cape(T, 700 + 300*(1 - sl), 1050, 1.6, t, '#8f875e')
    T.stroke([(540, 0), (540, 1920)], lw=10, col='#1d1a2e')
    label(T.c, 'YOU SEE', 270, 560, 90, '#ffffff', -0.04, back((u - 0.2)/0.3, 1.5))
    label(T.c, 'BULL SEES', 810, 560, 90, '#ffd43b', 0.04, back((u - 0.35)/0.3, 1.5))
    label(T.c, '(rough idea)', 810, 680, 50, '#ffffff', 0, back((u - 0.5)/0.3, 1.4), FONT, 10)
    label(T.c, 'NO RED POP!', 540, 1550, 120, '#ffffff', -0.03, back((u - 1.0)/0.3, 1.6))

def sh_test(K, T, t, u):
    """field test: still red cape, still white, WAVING blue cape; bull runs to the moving one"""
    T.cx, T.cy, T.z = 540, 980, 1.0
    K.world(T, t, False)
    for x, col, wv in ((170, RED, 0.0), (470, '#ffffff', 0.0), (800, '#3a7bff', 1.0)):
        T.stroke([(x + 60, 1180), (x + 60, 1480)], lw=12, col='#6a4028')
        cape(T, x, 1300, 0.9, t, col, wave=wv)
    k = ease((u - 0.4)/1.6)
    bull(T, 300 + 380*k, 1640, 0.85, t, face=1, run=1.0 if 0.0 < k < 1.0 else 0.0)
    label(T.c, 'IT\'S THE', 540, 330, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'MOVEMENT!', 540, 480, 130, '#ffd43b', 0.03, back((u - 0.3)/0.3, 1.5))
    kin(T.c, t, 'STILL = BORING', K.S(5) + 1.2, 320, 1060, 60, '#ffffff', -0.03)
    kin(T.c, t, 'WAVING!', K.S(5) + 0.8, 860, 1060, 70, '#7dff9a', 0.04)

def sh_redworld(K, T, t, u):
    """parallel park: bull gallops after red apples / balloon / sock; Kiko runs"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    bx = 1100 - 700*ease(u/2.4)
    for i, (ox, oy) in enumerate(((-260, 1450), (-420, 1250), (-560, 1500))):
        px = bx + ox
        if i == 0: T.shape(ellipse_pts(px, oy, 45, 42, 20), RED, lw=6); T.stroke([(px, oy - 42), (px + 8, oy - 70)], lw=6, col='#6a4028')
        elif i == 1:
            T.shape(ellipse_pts(px, oy, 60, 72, 24), RED, lw=6); T.stroke([(px, oy + 72), (px + 10, oy + 220)], lw=4, col='#1d1a2e')
        else: T.shape([(px - 30, oy - 70), (px + 10, oy - 70), (px + 10, oy + 10), (px + 50, oy + 30), (px + 40, oy + 50), (px - 30, oy + 30)], RED, lw=6)
    K.kiko(T, t, **pose('shock', 'hands_head', x=bx - 750 if bx - 750 > 120 else 120, look=(0.8, 0)))
    bull(T, bx, 1620, 0.9, t, face=-1, run=1.0, mad=True)
    label(T.c, 'RED =', 540, 330, 120, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'CHARGE!', 540, 480, 130, RED, 0.03, back((u - 0.3)/0.3, 1.5))

def wave_icon(T, t, u):
    cape(T, 330, 1500, 1.3, t, '#3a7bff')
    bull(T, 760, 1580, 0.8, t, face=-1, mad=True)

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.stat(K.L(1), 'NOPE!', label_txt="BULLS CAN'T SEE RED", sub='not the way we do', col=RED, icon=bull_icon)
    K.custom(K.L(2), sh_cones, sfx='blip')
    K.custom(K.L(3), sh_view, sfx='swoop')
    K.kcu(K.L(4), par=False, emo='confused', gest='shrug')
    K.custom(K.L(5), sh_test, sfx='swoop')
    K.verdict(K.L(6), 'MYTH!', sub='bulls charge MOVEMENT, not red')
    K.hook(K.L(7), portal_line=7, portal_f=0.45)
    K.arrive(tag_text='WORLD #26 · RED-MAD BULLS')
    K.custom(K.S(8) + 0.4, sh_redworld, sfx='boing')
    K.stat(K.L(9), 'WAVING!', label_txt='NOT THE COLOUR', sub='real bulls: 2 colour cones', col='#4fd8ff', icon=wave_icon)
    K.end(K.L(10), poll=('ANGRY AT RED', 'ANGRY AT WAVING'))

def thumbnail(c, K):
    """'BULLS HATE RED?' + 'MYTH!', shocked Kiko with a red cape, big bull, 'IT'S THE MOVE!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#ffe9a8', '#8a1f2a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    bull(T, 760, 1330, 1.25, 0.0, face=-1, mad=True)
    cape(T, 300, 1380, 1.2, 0.3, RED)
    P = pose('shock', 'hands_head'); P.update(x=200, y=2250, s=1.45, face=1, look=(0.8, -0.3), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'BULLS HATE RED?', 540, 250, 140, max_w=1000)
    big_text(c, 'MYTH!', 540, 470, 230, hl=0, hl_col='#ff4fa3', max_w=1010)
    emoji_burst(c, 790, 760, 135, 'MOVEMENT!', '#ff2d55', 0.15)
    arrow(c, 700, 880, 420, 1150, '#ffd43b', 26)
