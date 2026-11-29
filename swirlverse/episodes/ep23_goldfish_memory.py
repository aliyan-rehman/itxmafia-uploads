"""EP23 - Do goldfish really have a 3-second memory? (Short, IS IT TRUE? format with a parallel-world test, built with shortkit)
Format: IS IT TRUE? (verdict MYTH!) + portal test ("3-second-fish world"). Topic family: animals / pets
(today's 5 PM Short was senses/body and the long was brain/psychology, so this is a different family).
Gate score: curiosity 5 (everyone has heard the "3-second memory" line), relatable 4 (pet fish, a common insult/joke),
visual 5 (goldfish pushing a lever, a 1-hour feeding window on a 24-hour day, laps of the bowl),
fact certainty 4 (peer-reviewed Plymouth lever study + fish-cognition expert), freshness 3 (popular myth; our angle is
the "fish can tell the time" lever study plus a parallel world where every lap really is a brand-new adventure) = 21/25.
Facts (checked):
- The 3-second memory claim has no scientific backing; goldfish memories last weeks, months and even years
  (Culum Brown, fish cognition researcher at Macquarie University, in Live Science). BBC Wildlife (Discover Wildlife):
  goldfish can keep memories for at least three months, can be trained and can tell the time.
- University of Plymouth (Gee, Stephenson & Wright, 1994, Journal of the Experimental Analysis of Behavior 62(1):1-13):
  goldfish learned to press a lever for food; the lever was then made to work for only 1 hour in every 24, and the fish
  learned to press it around the right time of day (temporal discrimination).
- Goldfish in experiments have learned colour cues (e.g. red vs blue paddle for food) and simple mazes (Live Science).
- Properly cared-for goldfish can live about 20 years (Live Science).
- Nobody knows for sure where the 3-second myth started (Mental Floss), so the video does not claim an origin.
Sources: Live Science "Do goldfish really have a 3-second memory?"; BBC Wildlife / Discover Wildlife; University of
Plymouth research portal (JEAB 1994, doi 10.1901/jeab.1994.62-1); Mental Floss.
No real people, no brands. Generic goldfish, bowl and lever."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="My goldfish forgets everything in three seconds, right?",
         cap="My goldfish forgets everything in 3 seconds, right?", gap=0.3),
    dict(who=N, text="That's a myth! Goldfish can remember things for months.", gap=0.3),
    dict(who=N, text="Scientists trained goldfish to push a lever to get food.", gap=0.3),
    dict(who=N, text="Then the lever only worked for one hour a day, and the fish learned the right time!",
         cap="Then the lever only worked 1 hour a day, and the fish learned the right time!", gap=0.3),
    dict(who=K_, text="Wait, fish can tell the time?", gap=0.3),
    dict(who=N, text="Yep! They can also learn colours and find their way through simple mazes.", gap=0.3),
    dict(who=N, text="So, a three second memory? Myth!", cap="So, a 3-second memory? MYTH!", gap=0.35),
    dict(who=N, text="But in this parallel world, goldfish really forget everything every three seconds.",
         cap="But in this parallel world, goldfish really forget everything every 3 seconds.", gap=0.3),
    dict(who=K_, text="Ha! Every lap of the bowl is a brand new adventure!", gap=0.35),
    dict(who=N, text="Real goldfish remember for months. With good care, some live twenty years!",
         cap="Real goldfish remember for months. With good care, some live 20 years!", gap=0.35),
    dict(who=N, text="Forgetful fish, or clever fish? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep23_goldfish_memory', our_set='room', par_set='room',
    title="Do Goldfish REALLY Have a 3-Second Memory? \U0001F300 #Swirlverse",
    description=("Do goldfish really have a 3-second memory? Myth! Goldfish can remember things for months. "
                 "Scientists at the University of Plymouth trained goldfish to push a lever for food, then made the "
                 "lever work for only 1 hour a day, and the fish learned the right time. Goldfish can also learn "
                 "colours and simple mazes. But in this parallel world, goldfish really forget everything every "
                 "3 seconds... \U0001F420\n"
                 "Forgetful fish or clever fish? Comment below \U0001F447\n\n"
                 "Real science: fish researchers say goldfish memories last weeks, months and even years, and "
                 "well-cared-for goldfish can live about 20 years. Nobody knows for sure where the 3-second myth "
                 "started. Sources: University of Plymouth (Journal of the Experimental Analysis of Behavior, 1994), "
                 "Live Science, BBC Wildlife.\n\n"
                 "#shorts #science #goldfish #animals #mythbusting #swirlverse"),
    tags=['goldfish memory', 'do goldfish have a 3 second memory', '3 second memory', 'goldfish', 'fish memory',
          'animal intelligence', 'pet fish', 'myth or fact', 'science myths', 'animal science', 'parallel world',
          'science shorts', 'swirlverse', 'animation'],
    topic='do goldfish have a 3-second memory / goldfish memory (months not seconds, Plymouth 1994 lever 1 hour in 24 = tell the time, colours + mazes, live ~20 years; forget-every-3-s world)',
    category='animals / pets',
    hook='kiko with fishbowl cold open -> MONTHS stat -> lever study -> 1-hour-a-day clock -> colours + maze -> MYTH verdict -> portal test (new-adventure laps)',
)
DROPS = []

ORANGE, ORANGE_SH = '#ff8a2a', '#e0661a'

def goldfish(T, x, y, s, t, face=1, happy=True, seed=0):
    """cute generic goldfish, facing right (face=1) or left (-1)"""
    w = math.sin(tq(t)*8 + seed)
    tail = [(x - face*70*s, y), (x - face*130*s, y - (55 + 8*w)*s), (x - face*118*s, y + (55 - 8*w)*s)]
    T.shape(tail, '#ffb15c', shadow=ORANGE_SH, shade_dir=(1, 0.4), shade_w=0.3, lw=max(3, 7*s))
    T.shape([(x - face*10*s, y - 48*s), (x - face*40*s, y - 85*s), (x + face*25*s, y - 50*s)], '#ffb15c', lw=max(3, 6*s))
    T.shape(ellipse_pts(x, y, 85*s, 55*s, 28), ORANGE, shadow=ORANGE_SH, shade_dir=(0.2, 1), shade_w=0.3, lw=max(3, 7*s))
    T.dot(x + face*42*s, y - 12*s, 15*s, '#ffffff'); T.dot(x + face*46*s, y - 12*s, 8*s, '#1d1a2e')
    if happy: T.stroke([(x + face*55*s, y + 18*s), (x + face*68*s, y + 24*s), (x + face*78*s, y + 15*s)], lw=max(2, 5*s))
    else: T.dot(x + face*70*s, y + 18*s, 7*s, '#1d1a2e')

def bowl(T, x, y, r, t, fish=True, fx=None):
    T.shape(ellipse_pts(x, y, r, r*0.95, 40), '#bfe8ff', lw=8, alpha=0.55)
    T.shape(ellipse_pts(x, y + r*0.05, r*0.88, r*0.78, 40), '#4fb6f0', lw=6, alpha=0.6)
    T.shape(ellipse_pts(x, y - r*0.93, r*0.5, r*0.1, 24), '#e8f7ff', lw=7)
    for k in range(3):
        by = y - ((tq(t)*120 + k*80) % (r*1.1))
        T.dot(x + r*0.35 + 10*math.sin(by*0.05), by, 8, '#ffffff')
    if fish:
        px = x + (fx if fx is not None else r*0.35*math.sin(tq(t)*1.5))
        goldfish(T, px, y + r*0.2, r/260, t, face=1 if math.cos(tq(t)*1.5) > 0 else -1)

def lever(T, x, y, press, glow=False):
    T.shape(rect(x - 60, y, 120, 50), '#7a8aa6', lw=7)
    a = -0.5 + 0.7*press
    tip = (x + math.sin(a)*170, y - math.cos(a)*170)
    T.stroke([(x, y), tip], lw=16, col='#3a3550')
    T.dot(tip[0], tip[1], 30, '#ff4fa3' if not glow else '#7dff9a')

def pellet(T, x, y): T.dot(x, y, 14, '#c9822f')

def sh_cold(K, T, t, u):
    """room: Kiko holds up a fishbowl, Nova smug; question pops"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    K.kiko(T, t, **pose('confused', 'point', x=330, look=(0.7, -0.2)))
    K.nova(T, t, **pose('smug', 'hips', x=900))
    bowl(T, 600, 1260, 150, t)
    label(T.c, '3-SECOND', 540, 330, 130, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'MEMORY: TRUE?', 540, 480, 115, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.6))

def months_icon(T, t, u):
    for i in range(3):
        k = ease((u - 0.3 - i*0.25)/0.4); x = 260 + i*280
        T.shape(rect(x - 100, 1300 - 40*(1 - k), 200, 200), '#ffffff', lw=7, alpha=k)
        T.shape(rect(x - 100, 1300 - 40*(1 - k), 200, 55), '#ff4fa3', lw=7, alpha=k)
    goldfish(T, 540, 1650, 1.1, t)

def sh_lever(K, T, t, u):
    """tank: goldfish nudges a lever, food pellets drop"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    T.flat(rect(-500, -500, 2100, 3000), '#1a3a6a')
    T.shape(rect(90, 700, 900, 1000), '#3d8fd8', lw=10, alpha=0.8)
    for i in range(6): T.stroke([(150 + i*150, 1700), (170 + i*150, 1600 - 40*math.sin(tq(t)*2 + i))], lw=10, col='#3fae4f')
    press = max(0, math.sin(max(0, u - 0.6)*4)) if u > 0.6 else 0
    lever(T, 800, 1500, press)
    fx = 300 + 330*ease((u - 0.1)/0.6)
    goldfish(T, fx, 1380 - 30*press, 1.3, t)
    for i in range(5):
        k = (u - 0.9 - i*0.25)
        if k > 0: pellet(T, 620 + (i % 3)*50, 760 + min(k, 1.2)*400)
    label(T.c, 'PUSH THE LEVER', 540, 330, 104, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, '= FOOD!', 540, 480, 120, '#ffd43b', 0.03, back((u - 0.4)/0.3, 1.5))

def sh_clock(K, T, t, u):
    """24-hour day bar: only 1 hour glows; fish waits at the lever when the hand reaches it"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#1f2a4a', '#2c3a63')
    cx, cy, R = 540, 1000, 300
    T.shape(ellipse_pts(cx, cy, R, R, 48), '#ffffff', lw=10)
    a0, a1 = -math.pi/2 + 2*math.pi*9/24, -math.pi/2 + 2*math.pi*10/24
    wedge = [(cx, cy)] + [(cx + R*0.95*math.cos(a0 + (a1 - a0)*k/8), cy + R*0.95*math.sin(a0 + (a1 - a0)*k/8)) for k in range(9)]
    T.shape(wedge, '#7dff9a', lw=6)
    for h in range(24):
        a = -math.pi/2 + 2*math.pi*h/24
        T.stroke([(cx + R*0.85*math.cos(a), cy + R*0.85*math.sin(a)), (cx + R*0.95*math.cos(a), cy + R*0.95*math.sin(a))], lw=6)
    ha = -math.pi/2 + 2*math.pi*(6 + 3.6*ease(u/2.2))/24
    T.stroke([(cx, cy), (cx + R*0.75*math.cos(ha), cy + R*0.75*math.sin(ha))], lw=16, col='#ff2d55')
    T.dot(cx, cy, 20, '#1d1a2e')
    inwin = u > 2.0
    lever(T, 820, 1600, 1.0 if inwin and math.sin(u*8) > 0 else 0.0, glow=inwin)
    goldfish(T, 560 + 60*ease((u - 1.4)/0.6), 1560, 1.0, t)
    label(T.c, 'ONLY 1 HOUR', 540, 330, 120, '#7dff9a', -0.03, back(u/0.3, 1.5))
    label(T.c, 'A DAY!', 540, 480, 120, '#ffffff', 0.03, back((u - 0.3)/0.3, 1.5))
    if inwin: kin(T.c, t, 'RIGHT ON TIME!', K.S(3) + 2.0, 540, 1420, 80, '#ffd43b', -0.03)

def sh_skills(K, T, t, u):
    """red vs blue paddle (fish picks red = food) + a simple maze"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    for i, col in enumerate(('#ff4757', '#3a8fd8')):
        x = 290 + i*500
        T.stroke([(x, 640), (x, 860)], lw=12, col='#ffffff')
        T.shape(ellipse_pts(x, 900, 90, 70, 24), col, lw=7)
    k = ease((u - 0.3)/0.7)
    goldfish(T, 540 - 220*k, 1100, 0.9, t, face=-1)
    if u > 1.0: kin(T.c, t, 'COLOURS', K.S(5) + 1.0, 290, 1250, 70, '#ff4757', -0.04)
    # maze
    mx, my = 300, 1380
    walls = [((0, 0), (480, 0)), ((0, 0), (0, 360)), ((480, 0), (480, 280)), ((0, 360), (480, 360)),
             ((120, 0), (120, 240)), ((240, 120), (240, 360)), ((360, 0), (360, 240))]
    for a, b in walls: T.stroke([(mx + a[0], my + a[1]), (mx + b[0], my + b[1])], lw=12, col='#c9b8ff')
    path = [(60, 300), (60, 60), (180, 60), (180, 300), (300, 300), (300, 60), (420, 60), (420, 320)]
    v = clamp((u - 1.2)/1.8)*(len(path) - 1); i0 = min(int(v), len(path) - 2); f = v - i0
    px = path[i0][0] + (path[i0 + 1][0] - path[i0][0])*f; py = path[i0][1] + (path[i0 + 1][1] - path[i0][1])*f
    goldfish(T, mx + px, my + py, 0.38, t)
    if u > 1.6: kin(T.c, t, 'MAZES', K.S(5) + 1.6, 790, 1250, 70, '#7dff9a', 0.04)
    label(T.c, 'FISH CAN LEARN', 540, 330, 104, '#ffffff', -0.03, back(u/0.3, 1.5))

def sh_laps(K, T, t, u):
    """parallel room: a big bowl; every lap the fish says NEW!; Kiko laughs"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.kiko(T, t, **pose('excited', 'point', x=230, look=(0.8, 0.3)))
    K.nova(T, t, **pose('smug', 'present', x=950))
    bx, by, r = 600, 1300, 210
    T.shape(ellipse_pts(bx, by, r, r*0.95, 40), '#bfe8ff', lw=8, alpha=0.55)
    T.shape(ellipse_pts(bx, by + 30, r*0.88, r*0.75, 40), '#4fb6f0', lw=5, alpha=0.6)
    T.shape(ellipse_pts(bx, by - r*0.93, r*0.5, r*0.1, 24), '#e8f7ff', lw=7)
    ph = u*2.2
    fx = bx + r*0.55*math.sin(ph); face = 1 if math.cos(ph) > 0 else -1
    goldfish(T, fx, by + 40, 0.75, t, face=face)
    lap = int((ph + math.pi/2)/math.pi)
    if lap % 2 == 1 or u < 0.3: pass
    if u > 0.4:
        tt = (ph + math.pi/2) % math.pi
        if tt < 1.0: label(T.c, 'NEW!', fx + face*60, by - 120, 80, '#ffd43b', 0.08*face, back(tt/0.25, 1.6))
    label(T.c, 'EVERY LAP =', 540, 330, 110, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'NEW ADVENTURE!', 540, 480, 110, '#ffd43b', 0.03, back((u - 0.3)/0.3, 1.5))

def years_icon(T, t, u):
    goldfish(T, 540, 1500, 1.5, t)
    T.shape(star(760, 1330, 60, 28, 5, 0.2), '#ffd43b', lw=6)

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.stat(K.L(1), 'MONTHS', label_txt='GOLDFISH MEMORY', sub='not 3 seconds', icon=months_icon)
    K.custom(K.L(2), sh_lever, sfx='swoop')
    K.custom(K.L(3), sh_clock, sfx='blip')
    K.kcu(K.L(4), par=False, emo='shock', gest='hands_head')
    K.custom(K.L(5), sh_skills, sfx='swoop')
    K.verdict(K.L(6), 'MYTH!', sub='goldfish remember for months')
    K.hook(K.L(7), portal_line=7, portal_f=0.45)
    K.arrive(tag_text='WORLD #23 · 3-SECOND FISH')
    K.custom(K.S(8) + 0.6, sh_laps, sfx='boing')
    K.stat(K.L(9), '20 YEARS', label_txt='WITH GOOD CARE', sub='real goldfish remember for months', col='#ff8a2a', icon=years_icon)
    K.end(K.L(10), poll=('FORGETFUL FISH', 'CLEVER FISH'))

def thumbnail(c, K):
    """'3-SECOND MEMORY?' + 'MYTH!', shocked Kiko, big goldfish at a lever, '1 HOUR A DAY!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#ffe9a8', '#1f4f8a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    T.shape(ellipse_pts(740, 1430, 260, 247, 40), '#bfe8ff', lw=9, alpha=0.7)
    T.shape(ellipse_pts(740, 1470, 232, 195, 40), '#4fb6f0', lw=6, alpha=0.7)
    goldfish(T, 720, 1460, 1.55, 0.0, face=-1)
    P = pose('shock', 'hands_head'); P.update(x=250, y=2300, s=1.7, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, '3-SECOND MEMORY?', 540, 250, 130, max_w=1000)
    big_text(c, 'MYTH!', 540, 470, 230, hl=0, hl_col='#ff4fa3', max_w=1010)
    emoji_burst(c, 800, 800, 130, 'MONTHS!', '#ff2d55', 0.15)
    arrow(c, 820, 950, 760, 1220, '#ffd43b', 26)
