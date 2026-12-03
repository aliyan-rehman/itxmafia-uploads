"""EP33 - Do you really lose most of your body heat through your head? (Short, IS IT TRUE? format with a parallel-world twist)
Format: IS IT TRUE? (verdict MYTH!) + portal twist ("all your heat escapes through your head" world).
Topic family: winter / body heat & clothing (yesterday's Shorts were animal eyes, space and sound, so this is new).
Seasonal hook: December, cold weather in the US (our biggest audience, 07:30 PKT = US evening prime time).
Gate score: curiosity 5 (every parent says "put a hat on, you lose most heat through your head"), relatable 5 (winter,
everyone owns a hat), visual 4 (bare-head steam, body map 7%, 1950s bundled-up test, 45% vs 10% bars, steaming-kettle
world), fact certainty 4 (BMJ 2008 + surface-area studies, explained by several outlets), freshness 3 (known myth; our
angle is the 1950s 'only bare part' reveal + a parallel world where heat really does leave only through the head) = 21/25.
Facts (checked, 2+ sources each):
- The U.S. Army field manual used to claim about 40-45% of body heat is lost through the head (Live Science;
  Cleveland Clinic / Science Focus describe the same army origin).
- The myth probably came from 1950s military experiments: subjects were bundled up in the cold but their heads were
  left exposed, so most measured heat loss was from the head (Live Science; The Conversation / BMJ 2008 summary).
- The head is only about 7% of the body's surface area (Live Science citing a 2006 study; The Conversation).
- A 2008 BMJ report: a person loses at most about 7-10% of body heat through the head; heat loss is roughly
  proportional to the skin that is showing (Live Science; Cleveland Clinic).
- Covering the head is no more effective than covering other body regions (The Conversation) -> poll 'hat or gloves'.
Sources: Live Science, The Conversation, Cleveland Clinic, BMJ 2008 (Vreeman & Carroll, 'Medical myths').
No real people, no brands. Generic cartoon figures, snow, bars, kettle steam."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Do you really lose half your body heat through your head?",
         cap="Do you really lose HALF your body heat through your HEAD?", gap=0.3),
    dict(who=N, text="Nope! Your head is only about seven percent of your skin.",
         cap="NOPE! Your head is only about 7% of your skin.", gap=0.3),
    dict(who=N, text="But an old army manual said forty to forty five percent!",
         cap="But an old army manual said 40-45%!", gap=0.3),
    dict(who=K_, text="Where did that come from?", gap=0.25),
    dict(who=N, text="In the nineteen fifties, people were tested in the cold, bundled up, but with bare heads.",
         cap="In the 1950s, people were tested in the cold: bundled up, but with BARE heads.", gap=0.3),
    dict(who=K_, text="So of course the heat escaped from the only uncovered part!", gap=0.3),
    dict(who=N, text="The real number? Just seven to ten percent. Heat leaves from any skin that's showing.",
         cap="The real number? Just 7-10%. Heat leaves from ANY skin that's showing.", gap=0.3),
    dict(who=N, text="Most of your heat goes out through your head? Myth!",
         cap="MOST of your heat goes out through your head? MYTH!", gap=0.35),
    dict(who=N, text="But in this parallel world, all your heat really does escape through your head!", gap=0.3),
    dict(who=K_, text="Forget your hat, and you turn into a steaming kettle!", gap=0.35),
    dict(who=N, text="Hat or gloves first? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep33_head_heat', our_set='street', par_set='street',
    title="Do You REALLY Lose Most Heat Through Your HEAD? \U0001F300 #Swirlverse",
    description=("Do you really lose half your body heat through your head? Nope! Your head is only about 7% of your "
                 "skin, and you lose roughly 7-10% of your heat through it. An old army field manual said 40-45%, "
                 "probably because of 1950s cold tests where people were bundled up but their heads were bare, so of "
                 "course the heat escaped there! Heat leaves from any skin that's showing. Myth! But in this parallel "
                 "world, ALL your heat escapes through your head... ☕\n"
                 "Hat or gloves first? Comment below \U0001F447\n\n"
                 "Real science: the head is ~7% of body surface area; at most ~7-10% of body heat is lost through it "
                 "(BMJ 2008 'Medical myths'). Sources: Live Science, The Conversation, Cleveland Clinic.\n\n"
                 "#shorts #science #winter #bodyheat #mythbusting #swirlverse"),
    tags=['lose heat through your head', 'do you lose most heat through your head', 'body heat myth', 'wear a hat',
          'winter science', 'cold weather facts', 'myth or fact', 'science myths', 'human body', 'body facts',
          'parallel world', 'science shorts', 'swirlverse', 'animation'],
    topic='do you lose most body heat through your head / head heat loss myth (head ~7% of skin, ~7-10% of heat - BMJ 2008; old army manual said 40-45%, from 1950s cold tests with bundled bodies and bare heads; heat leaves from any exposed skin; all-heat-through-the-head kettle world)',
    category='body / winter',
    hook='steaming bare-head Kiko in the snow + question at 0 s -> NOPE + body map 7% by ~s3 -> 40-45% army manual stat -> 1950s bundled test with bare head -> 45% vs 10% bars -> MYTH verdict -> portal steaming-kettle world',
)
DROPS = []

SNOW = '#ffffff'
HEAT = '#ff6b3d'

def snowfall(T, t, n=40, seed=7):
    for i in range(n):
        x = (i*137.5 + seed*41) % 1180 - 50
        y = ((i*263 + tq(t)*(90 + (i % 5)*25)) % 2100) - 100
        T.dot(x + 12*math.sin(tq(t)*1.5 + i), y, 6 + (i % 3)*3, SNOW)

def steam(T, t, x, y, h=260, n=3, col='#ffffff', w=16, alpha=0.85):
    """wavy rising heat/steam squiggles above (x, y)"""
    for k in range(n):
        dx = (k - (n - 1)/2)*70
        ph = (tq(t)*1.3 + k*0.33) % 1.0
        pts = []
        for j in range(14):
            f = j/13
            pts.append((x + dx + 22*math.sin(f*6 + tq(t)*6 + k), y - f*h - ph*40))
        T.stroke(pts, lw=w, col=col, alpha=alpha*(1 - 0.4*ph))

def heat_waves(T, t, x, y, r, col=HEAT):
    for k in range(3):
        rr = r + ((tq(t)*120 + k*60) % 180)
        T.stroke([(x + rr*math.cos(a), y + rr*math.sin(a)) for a in [math.pi*(1.15 + 0.7*i/20) for i in range(21)]],
                 lw=10, col=col, alpha=max(0, 1 - (rr - r)/180))

def figure(T, x, y, s, body='#7fd0ff', head='#ffd7b0', puffy=False):
    """generic person: feet at y; returns head centre"""
    hy = y - 640*s
    for lx in (-50, 50):
        T.shape(rect(x + lx*s - 32*s, y - 260*s, 64*s, 260*s), mixc(body, '#000000', 0.25), lw=max(3, 7*s))
    if puffy:
        for i in range(4):
            T.shape(ellipse_pts(x, y - 300*s - i*90*s, 190*s, 70*s, 30), body, shadow=mixc(body, '#000000', 0.18), shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, 7*s))
        for sx in (-1, 1):
            T.shape(ellipse_pts(x + sx*215*s, y - 420*s, 60*s, 150*s, 24), body, lw=max(3, 7*s))
            T.shape(ellipse_pts(x + sx*215*s, y - 260*s, 50*s, 40*s, 18), mixc(body, '#000000', 0.3), lw=max(3, 6*s))
    else:
        T.shape([(x - 120*s, y - 240*s), (x - 100*s, y - 540*s), (x + 100*s, y - 540*s), (x + 120*s, y - 240*s)], body,
                shadow=mixc(body, '#000000', 0.18), shade_dir=(1, 0), shade_w=0.25, lw=max(3, 7*s))
    T.shape(ellipse_pts(x, hy, 110*s, 110*s, 36), head, shadow='#e8b088', shade_dir=(1, 0.3), shade_w=0.22, lw=max(3, 7*s))
    for ex in (-38, 38): T.dot(x + ex*s, hy - 10*s, 11*s, '#1d1a2e')
    T.stroke([(x - 30*s, hy + 45*s), (x, hy + 30*s), (x + 30*s, hy + 45*s)], lw=max(2, 6*s), col='#1d1a2e')
    return hy

def sh_cold(K, T, t, u):
    """snowy street: bare-head Kiko steaming, shivering Nova, question on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    T.flat(rect(-1500, 1250, 4100, 2400), '#eef6ff')
    K.nova(T, t, **pose('worried', 'hips', x=860))
    K.kiko(T, t, **pose('shock', 'hands_head', x=300, look=(0.4, -0.6)))
    steam(T, t, 300, 960, 300, 3, '#ffffff', 18)
    snowfall(T, t)
    label(T.c, 'HALF YOUR HEAT', 540, 300, 104, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OUT YOUR HEAD?', 540, 450, 120, '#ffd43b', 0.03, back((u - 0.25)/0.3, 1.6))

def sh_map(K, T, t, u):
    """board: generic body, the head glows; pie fills to 7%; NOPE! stamp"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t)
    hy = figure(T, 330, 1650, 1.25, '#7fd0ff', '#ffd7b0')
    k = ease((u - 0.3)/0.5)
    if k > 0:
        T.stroke([(330 + 155*math.cos(a/30*2*math.pi), hy + 155*math.sin(a/30*2*math.pi)) for a in range(31)], lw=12, col='#ffd43b', alpha=k)
    # pie
    px, py, R = 800, 1050, 190
    T.shape(ellipse_pts(px, py, R, R, 48), '#3a2e63', lw=8)
    f = 0.07*ease((u - 0.6)/0.9)
    if f > 0.001:
        a0 = -math.pi/2
        T.shape([(px, py)] + [(px + R*math.cos(a0 + 2*math.pi*f*i/12), py + R*math.sin(a0 + 2*math.pi*f*i/12)) for i in range(13)], '#ffd43b', lw=6)
    label(T.c, f'{round(100*f)}%', px, py + R + 110, 130, '#ffd43b', 0, back((u - 0.6)/0.3, 1.5))
    label(T.c, 'of your skin', px, py + R + 220, 56, '#c9b8ff', 0, back((u - 0.8)/0.3, 1.4), FONT, 10)
    label(T.c, 'NOPE!', 540, 330, 170, '#ff2d55', -0.06, back(u/0.25, 1.8))
    label(T.c, 'YOUR HEAD =', 800, 700, 80, '#ffffff', 0.02, back((u - 0.4)/0.3, 1.5))

def manual_icon(T, t, u):
    T.shape(rect(380, 1300, 320, 400), '#6b7a3a', lw=8)
    T.shape(rect(410, 1330, 260, 340), '#8a9a4c', lw=5)
    label(T.c, 'FIELD', 540, 1440, 58, '#ffffff', 0, 1, lw=9)
    label(T.c, 'MANUAL', 540, 1530, 58, '#ffffff', 0, 1, lw=9)

def sh_test(K, T, t, u):
    """1950s cold test: puffy-suited figure with a bare head, heat only leaves the head; thermometer"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*ease(u/3)
    T.flat(rect(-2000, -2000, 6000, 6000), '#bfe3ff')
    T.shape(rect(-1500, 1500, 4100, 900), '#ffffff', lw=8)
    hy = figure(T, 540, 1640, 1.3, '#4f7bd8', '#ffd7b0', puffy=True)
    snowfall(T, t, 50, 3)
    if u > 0.8:
        heat_waves(T, t, 540, hy, 170)
        steam(T, t, 540, hy - 150, 260, 3, HEAT, 14)
    # thermometer
    T.shape(rect(900, 700, 60, 420), '#ffffff', lw=7); T.shape(ellipse_pts(930, 1150, 55, 55, 24), '#3d7bfd', lw=7)
    T.shape(rect(915, 1000, 30, 140), '#3d7bfd', line=False, amp=0)
    label(T.c, '1950s TEST', 540, 300, 120, '#1d3a8a', -0.03, back(u/0.3, 1.5))
    label(T.c, 'BUNDLED UP...', 540, 430, 80, '#1d3a8a', 0.02, back((u - 0.4)/0.3, 1.5))
    label(T.c, 'BARE HEAD!', 280, 590, 90, '#ff2d55', -0.06, back((u - 1.4)/0.3, 1.6))
    if u > 1.6: arrow(T.c, 330, 650, 440, 770, '#ff2d55', 18)

def sh_bars(K, T, t, u):
    """bars: MYTH 45% vs REAL 7-10% (whole numbers while growing)"""
    T.cx, T.cy, T.z = 540, 960, 1.0; board(T, t)
    for i, (name, v, txt, col) in enumerate((('THE MYTH', 45, '45%', '#ff4fa3'), ('REAL', 10, '7-10%', '#7dff9a'))):
        k = ease((u - 0.3 - i*0.6)/0.8); x = 300 + i*480; h = 760*v/45*k
        T.shape(rect(x - 130, 1350 - h, 260, max(h, 2)), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.15, lw=8)
        label(T.c, name, x, 1440, 62, '#ffffff', 0, 1, FONT, 10)
        if k > 0.05: label(T.c, txt if k > 0.95 else f'{round(v*k)}%', x, 1350 - h - 70, 90, col, 0, 1)
    label(T.c, 'HEAT LOST', 540, 300, 120, '#ffffff', -0.02, back(u/0.3, 1.4))
    label(T.c, 'THROUGH THE HEAD', 540, 420, 70, '#c9b8ff', 0, back((u - 0.2)/0.3, 1.4))
    label(T.c, 'ANY BARE SKIN!', 540, 1620, 100, '#ffd43b', -0.03, back((u - 2.2)/0.3, 1.5))

def sh_kettle(K, T, t, u):
    """parallel snowy street: Kiko's head blasts steam like a kettle, WHEEE!, Nova laughs holding a hat"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    T.flat(rect(-1500, 1250, 4100, 2400), '#eef6ff')
    K.nova(T, t, **pose('happy', 'present', x=860))
    K.kiko(T, t, **pose('shock', 'arms_up', x=280, look=(0.3, -0.6)))
    steam(T, t, 280, 930, 520, 4, '#ffffff', 24, 0.95)
    heat_waves(T, t, 280, 1080, 170)
    snowfall(T, t, 30, 5)
    kin(T.c, t, 'WHEEEE!', t - u + 0.2, 560, 330, 150, '#ff4fa3', -0.05)
    label(T.c, 'HUMAN KETTLE', 540, 520, 96, '#ffd43b', 0.03, back((u - 0.9)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_map, sfx='swoop')
    K.stat(K.L(2), '40-45%', label_txt='OLD ARMY MANUAL SAID', sub='of your heat, out of your head', col='#ff4fa3', icon=manual_icon)
    K.kcu(K.L(3), par=False, emo='confused', gest='shrug')
    K.custom(K.L(4), sh_test, sfx='swoop')
    K.kcu(K.L(5), par=False, emo='excited', gest='finger_up')
    K.custom(K.L(6), sh_bars, sfx='pop')
    K.verdict(K.L(7), 'MYTH!', sub='heat leaves from ANY bare skin')
    K.hook(K.L(8), portal_line=8, portal_f=0.45)
    K.arrive(tag_text='WORLD #33 · HEAD HEAT')
    K.custom(K.S(9) + 0.1, sh_kettle, sfx='boing')
    K.end(K.L(10), poll=('HAT', 'GLOVES'))

def thumbnail(c, K):
    """'HEAT ESCAPES HERE?!' + arrow to steaming bare head, 'ONLY 10%!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#dff1ff', '#3d7bfd', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    snowfall(T, 0.3, 30, 9)
    P = pose('shock', 'hands_head'); P.update(x=560, y=2350, s=1.75, face=1, look=(0.2, -0.6), jit=0)
    K.kiko(T, 1.0, **P)
    steam(T, 0.3, 560, 1160, 380, 4, '#ffffff', 30, 0.95)
    big_text(c, 'HEAT ESCAPES', 540, 250, 150, max_w=1010)
    big_text(c, 'HERE?!', 540, 440, 200, hl=0, hl_col='#ffd43b', max_w=1000)
    emoji_burst(c, 860, 1500, 150, 'ONLY 10%!', '#ff2d55', 0.1)
    arrow(c, 200, 560, 380, 900, '#ff2d55', 30)
