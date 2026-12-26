# SPINE: freezing air flows into a giant nose and the nose warms + wets it, so the cold makes it turn the mucus tap UP
# (drip #1); then warm wet breath flows back out, hits the frozen nose tip and turns into water drops like breath on a
# cold window (drip #2), so Kiko's nose literally "rains" until he walks back into the warm and the drip stops.
"""EP91 - Why Does Your Nose RUN When It's Cold? (Short, FORMATS.md WHY, human body / winter)
Mandatory K.punch frame 0 ('NOSE RAIN?!' / 'WHY IT DRIPS IN THE COLD' + giant red nose with a drip and a tiny rain
cloud + shocked Kiko) and a seamless loop (loop=True).
Topic family: HUMAN BODY / NOSE (first nose / breathing topic). Different family from yesterday's Shorts (ep88 fastest
animal: animals / speed; ep89 folds to the Moon: math / doubling) and today's earlier ep90 (time zones). Not a LADDER
(the last 3 Shorts were ladders: format mix rule). Timely: late December cold snap in the US (biggest audience).
Experiment (one variable): INSIDE-THE-BODY CROSS-SECTION. A giant cut-away nose where the viewer watches the air
particles change colour (cold blue -> warm orange + wet) and the drip being made two ways, instead of a ladder board.
Gate score: curiosity 4, relatable 5, visual 4, fact certainty 4, freshness 4 = 21/25.
People wonder: answered by NPR (Johns Hopkins Sinus Center), Ohio State Wexner Medical Center, Mental Floss, Farmers'
Almanac (Oct 2026 update), CBS Minnesota 'Good Question', ABC15 (search 2026-12-26): it returns every winter.
Fresh angle: the drip has TWO sources shown inside one cut-away nose (extra mucus + condensation at the tip).
Facts (checked 2026-12-26):
- The nose's job is to 'warm, filter and clean the air preparing it for the lungs' (OSU Wexner); 'one of the main
  functions of the nose is to warm and humidify the air that we breathe' (NPR, Dr Andrew Lane, Johns Hopkins);
  'warm and moisten the air you breathe before it reaches your lungs' (Farmers' Almanac).
- Cold, dry air -> extra fluid: 'cold-induced rhinitis or skier nose', cold air stimulates nerves in the nose, a reflex
  makes vessels swell and mucus secretion rise (OSU Wexner); 'reflexes ... allow the nose to increase its fluid
  production' (NPR); 'ups its fluid production' (Mental Floss).
- Condensation: warm breath 'comes to the very tip of your nose where the nose is cold and that fluid is going to
  recondense onto the surface of the nose and that will also run out' (NPR); warm moist air meeting cold forms
  'larger, heavy droplets' (Mental Floss). Window comparison = same physics as visible breath (NPR).
- Normal: 'a normal reaction' (NPR); 'usually nothing to worry about', 'symptoms often ease soon after the person
  leaves the cold environment' (Farmers' Almanac). Script says 'usually eases' (hedged). No medical advice given.
- Left out: OSU's 78-86 (F) / ~100% humidity numbers (one source only), prescription sprays (medical advice)."""
import math
import random
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does my nose run every time it's cold?", cap="Why does your NOSE RUN in the COLD?!", gap=0.2),
    dict(who=N, text="Your nose is a heater. It warms and wets every breath before it reaches your lungs.",
         cap="Your nose WARMS + WETS every breath!", gap=0.12),
    dict(who=N, text="Freezing, dry air makes it turn the tap up. Extra mucus!",
         cap="FREEZING air turns the tap UP: EXTRA MUCUS!", gap=0.12),
    dict(who=N, text="Then you breathe out warm, wet air, and it hits your freezing nose tip.",
         cap="Warm WET breath hits your FREEZING nose tip...", gap=0.12),
    dict(who=N, text="The water turns into drops, like breath on a cold window!",
         cap="...and turns into DROPS, like a cold WINDOW!", gap=0.12),
    dict(who=K_, text="So my nose is basically raining?", cap="So my nose is RAINING?!", gap=0.12),
    dict(who=N, text="Kind of! It's normal, and it usually eases once you're back in the warm.",
         cap="It's NORMAL! It eases when you're WARM again.", gap=0.15),
    dict(who=K_, text="Tissue, or sleeve?", cap="TISSUE or SLEEVE?!", gap=1.9),
]
META = dict(
    id='ep91_runny_nose', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does Your Nose RUN When It's Cold? \U0001F300 #Swirlverse",
    description=("Why does your nose run when it's cold? \U0001F927\u2744\ufe0f\n"
                 "\u2022 Your nose warms and moistens every breath before it reaches your lungs.\n"
                 "\u2022 Cold, dry air sets off a reflex that makes your nose produce extra fluid and mucus "
                 "(doctors call it cold-induced rhinitis, or 'skier's nose').\n"
                 "\u2022 Then your warm, wet breath hits your cold nose tip and the water condenses into drops, "
                 "just like breath fogging a cold window.\n"
                 "\u2022 It's a normal reaction and usually eases once you're back in the warm. "
                 "(If a runny nose lasts for weeks or comes with fever, talk to a doctor.)\n"
                 "Tissue or sleeve? \U0001F447 Send this to someone whose nose always runs in winter!\n\n"
                 "Sources: NPR (Johns Hopkins Sinus Center), Ohio State University Wexner Medical Center, "
                 "Mental Floss, Farmers' Almanac.\n\n"
                 "#shorts #science #winter #funfacts #humanbody #swirlverse"),
    tags=['why does your nose run when its cold', 'runny nose cold weather', 'why does my nose run', 'skiers nose',
          'cold induced rhinitis', 'runny nose', 'winter science', 'human body facts', 'body science',
          'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="why does your nose run when it's cold / cold-weather runny nose (nose warms + humidifies air - OSU Wexner, NPR/Johns Hopkins, Farmers' Almanac; cold dry air triggers a nerve reflex for extra mucus, cold-induced rhinitis / skier's nose - OSU Wexner, NPR, Mental Floss; warm breath recondenses on the cold nose tip - NPR, Mental Floss; normal, usually eases when warm - NPR, Farmers' Almanac)",
    category='human body / nose + winter',
    hook="K.punch 'NOSE RAIN?!' + giant red nose with drip and tiny rain cloud -> giant cut-away nose: blue cold air particles flow in and turn orange + wet on the way to the lungs (thermometer) -> mucus TAP on the nose wall turns up, slime layer thickens, drip #1 -> breath flows out, hits the frosty tip, drops grow + merge (inset: window fogging), drip #2 -> Kiko with a rain cloud over his nose -> Kiko walks from snow into a warm room, drip shrinks and stops -> punch frame with TISSUE / SLEEVE chips (loop=True)",
)
GOLD_, RED, CYAN, BLUE, ORANGE = '#ffd43b', '#ff3d4f', '#4fd8ff', '#3a7bff', '#ff8a1f'
NOSE, NOSE_S = '#ffb3a1', '#f08f7d'
MUCUS = '#bff5e0'

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def snowfall(c, t, a=0.8, n=60):
    for i in range(n):
        x = (i*397.3 + 40*math.sin(t*0.8 + i)) % 1080; y = (i*211.7 + t*90*(1 + (i % 3)*0.4)) % 1920
        c.arc(x, y, 3 + (i % 3)*2, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.55*a); c.fill()

def glow(c, x, y, r, col, a=0.8):
    g = cairo.RadialGradient(x, y, r*0.2, x, y, r*2.2)
    g.add_color_stop_rgba(0, *hexc(col)[:3], a); g.add_color_stop_rgba(1, *hexc(col)[:3], 0)
    c.set_source(g); c.arc(x, y, r*2.2, 0, 2*math.pi); c.fill()

def drop(T, x, y, r, col='#bfe9ff', lw=6, alpha=1.0):
    """teardrop, tip up"""
    pts = [(x, y - r*1.9)] + [(x + r*math.cos(a), y + r*math.sin(a)) for a in [(-0.15 + k*0.13)*math.pi for k in range(10)]]
    pts = [(x, y - r*1.9)] + ellipse_pts(x, y, r, r, 24, -0.15*math.pi, 1.15*math.pi)
    T.shape(pts, col, lw=lw, alpha=alpha)
    T.c.arc(x - r*0.35, y - r*0.2, max(2, r*0.22), 0, 2*math.pi); T.c.set_source_rgba(1, 1, 1, 0.85*alpha); T.c.fill()

def cloud(T, x, y, s, t, rain=1.0):
    for (dx, dy, r) in ((-60, 0, 46), (0, -26, 58), (62, 0, 44), (0, 18, 50)):
        T.shape(ellipse_pts(x + dx*s, y + dy*s, r*s, r*s*0.9, 24), '#e8eef8', shadow='#b9c6dc', shade_dir=(0, 1), shade_w=0.3, lw=6, line=False)
    T.shape(ellipse_pts(x, y - 4*s, 118*s, 56*s, 32), '#e8eef8', lw=6)
    for i in range(5):
        k = (t*2.2 + i*0.37) % 1
        if rain > 0.01:
            drop(T, x + (-70 + i*35)*s, y + (70 + 110*k)*s, 9*s, alpha=rain*(1 - k*0.6), lw=4)

def thermo(T, x, y, h, k, top='WARM', bot='COLD'):
    """vertical thermometer, k 0..1 fill (blue -> red)"""
    c = T.c
    T.shape([(x - 30, y - h), (x + 30, y - h), (x + 30, y), (x - 30, y)], '#ffffff', lw=7)
    T.shape(ellipse_pts(x, y + 30, 52, 52, 30), mixc(BLUE, RED, k), lw=7)
    fh = (h - 20)*clamp(k*0.92 + 0.05)
    c.rectangle(x - 16, y - fh, 32, fh + 10); c.set_source_rgb(*hexc(mixc(BLUE, RED, k))[:3]); c.fill()
    label(c, top, x, y - h - 50, 52, ORANGE, 0, 1.0)
    label(c, bot, x, y + 120, 52, CYAN, 0, 1.0)

# giant cut-away nose (side view, facing left). world coords.
NOSE_OUT = [(760, -40), (700, 260), (600, 400), (560, 520), (470, 760), (330, 1010), (210, 1180), (190, 1250),
            (240, 1300), (330, 1300), (400, 1290), (460, 1330), (430, 1420), (380, 1470), (440, 1520), (400, 1600),
            (460, 1720), (560, 1820), (1080, 1900), (1080, -40)]
# air path: nostril -> up the passage -> back -> down the throat (s in 0..1)
PATH = [(300, 1290), (340, 1180), (440, 1050), (580, 930), (740, 860), (880, 880), (960, 980), (980, 1200), (990, 1500)]
def path_pt(s):
    segs = [(PATH[i], PATH[i + 1]) for i in range(len(PATH) - 1)]
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs]; tot = sum(L); d = clamp(s)*tot
    for (a, b), l in zip(segs, L):
        if d <= l: f = d/l; return (a[0] + (b[0] - a[0])*f, a[1] + (b[1] - a[1])*f)
        d -= l
    return PATH[-1]

def passage(T, mucus=0.0):
    c = T.c
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, col in ((170, '#1b1422'), (156, '#c2405a'), (150 - 70*mucus, '#5a1830')):
        c.new_path(); c.move_to(*T.xf(PATH[0]))
        for p in PATH[1:]: c.line_to(*T.xf(p))
        c.set_source_rgb(*hexc(col)[:3]); c.set_line_width(lw*T.z); c.stroke()
    if mucus > 0.01:     # glossy mucus layer lining the passage
        c.new_path(); c.move_to(*T.xf(PATH[0]))
        for p in PATH[1:]: c.line_to(*T.xf(p))
        c.set_source_rgba(*hexc(MUCUS)[:3], 0.55*mucus); c.set_line_width((150 - 70*mucus)*T.z + 34*mucus); c.set_dash([30, 22]); c.stroke(); c.set_dash([])
    c.restore()

def nose_section(T, t, mucus=0.0, tipfrost=0.0):
    T.shape(NOSE_OUT, NOSE, shadow=NOSE_S, shade_dir=(1, 0.2), shade_w=0.3, lw=9)
    # face cues so it reads as a giant nose in profile: eye, brow, lips
    T.shape(ellipse_pts(820, 620, 70, 52, 28), '#ffffff', lw=7)
    T.shape(ellipse_pts(790, 625, 30, 34, 20), '#1b1422', line=False)
    T.stroke([(720, 520), (800, 490), (900, 510)], lw=12)
    T.stroke([(400, 1470), (520, 1480)], lw=8)
    T.shape(ellipse_pts(470, 1450, 50, 22, 20), '#e0707a', lw=6)
    T.shape(ellipse_pts(470, 1505, 50, 24, 20), '#e0707a', lw=6)
    passage(T, mucus)
    # nostril opening
    T.shape(ellipse_pts(300, 1300, 70, 26, 24), '#5a1830', lw=7)
    if tipfrost > 0.01:  # frosty cold nose tip
        T.shape(ellipse_pts(250, 1190, 95, 80, 28), '#dff4ff', lw=6, alpha=0.45*tipfrost)
        for i in range(6):
            a = i*math.pi/3 + 0.3
            T.stroke([(250 + 30*math.cos(a), 1190 + 30*math.sin(a)), (250 + 70*math.cos(a), 1190 + 70*math.sin(a))], lw=5, col='#ffffff', alpha=tipfrost)
    label(T.c, 'TO LUNGS', 880, 1480, 54, '#ffffff', 0, 1.0)

def particles(T, t, n=16, speed=0.28, out=False, k=1.0, s_max=1.0):
    """air blobs flowing along PATH: blue + snowflake when cold, orange + droplet when warm"""
    for i in range(n):
        s = ((t*speed + i/n) % 1.0)*s_max
        if out: s = s_max - s
        x, y = path_pt(s)
        w = clamp((s - 0.12)/0.5)      # warmth by position in the nose
        col = mixc('#7fd8ff', '#ff9a3c', w)
        T.shape(ellipse_pts(x, y + 8*math.sin(t*5 + i), 24, 24, 18), col, lw=5, alpha=k)
        if w > 0.6: drop(T, x + 26, y - 16, 8, lw=3, alpha=k*clamp((w - 0.6)/0.3))

def kiko_nose(T, x, y, s, drip=1.0, t=0.0, red=1.0):
    """red cold nose on Kiko (head centre ~ y-520*s) + a growing drip"""
    nx, ny = x - 4*s, y - 452*s
    T.shape(ellipse_pts(nx, ny, 30*s, 24*s, 24), mixc('#ffb3a1', '#ff5a5a', red), lw=max(4, 7*s))
    if drip > 0.01:
        L = drip*(0.75 + 0.25*math.sin(t*3))
        drop(T, nx + 10*s, ny + (30 + 40*L)*s, (9 + 9*L)*s, col=MUCUS, lw=max(3, 6*s))

def window(T, x, y, w, h, fog, drops, t):
    c = T.c
    T.shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], '#203a6a', lw=8)
    c.rectangle(x + 8, y + 8, w - 16, h - 16); c.set_source_rgba(1, 1, 1, 0.55*fog); c.fill()
    T.stroke([(x + w/2, y), (x + w/2, y + h)], lw=7); T.stroke([(x, y + h/2), (x + w, y + h/2)], lw=7)
    rnd = random.Random(7)
    for i in range(int(14*drops)):
        dx, dy = rnd.uniform(30, w - 30), rnd.uniform(30, h - 60)
        drop(T, x + dx, y + dy + 30*clamp(drops - i/14)*((i % 3)/2), 9 + (i % 3)*3, lw=3)

# ------------------------------------------------------------------ shots
def sh_warm(K, T, t, u):
    """lines 0-1: giant cut-away nose; cold blue air flows in and turns warm + wet on the way to the lungs"""
    c = T.c
    grad(c, '#0d1f5a', '#3a78c8')
    snowfall(c, t, 0.5)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*min(u, 4)/4
    nose_section(T, t)
    flow = ease((t - K.S(1) + 0.4)/0.6)
    particles(T, t, k=max(0.25, flow))
    thermo(T, 120, 1120, 300, ease((t - K.at(1, 0.3))/1.2) if t >= K.S(1) else 0.08)
    if t < K.S(1):
        label(c, 'COLD AIR IN...', 540, 260, 100, CYAN, -0.03, back((u - 0.05)/0.25, 1.7))
    else:
        label(c, 'WARM + WET!', 540, 260, 110, ORANGE, -0.03, back((t - K.at(1, 0.35))/0.25, 1.7) if t >= K.at(1, 0.35) else 0)
        label(c, 'YOUR NOSE = HEATER', 540, 400, 80, '#ffffff', 0.02, back((t - K.S(1) - 0.1)/0.25, 1.7))

def tap(T, x, y, k, t):
    """faucet on the nose wall: handle turns with k, mucus stream thickens"""
    c = T.c
    T.shape([(x - 60, y - 30), (x + 40, y - 30), (x + 40, y + 30), (x - 60, y + 30)], '#c9d3e0', shadow='#9aa6b8', shade_dir=(0, 1), lw=7)
    T.shape([(x - 60, y + 10), (x - 110, y + 10), (x - 110, y + 70), (x - 80, y + 70), (x - 80, y + 30), (x - 60, y + 30)], '#c9d3e0', lw=7)
    a = -0.2 + 1.6*k
    hx, hy = x - 10, y - 30
    T.stroke([(hx, hy), (hx + 80*math.cos(-math.pi/2 + a), hy + 80*math.sin(-math.pi/2 + a))], lw=18, col=RED)
    T.shape(ellipse_pts(hx, hy, 16, 16, 14), RED, lw=6)
    if k > 0.05:
        w = 8 + 30*k
        T.shape([(x - 95 - w/2, y + 70), (x - 95 + w/2, y + 70), (x - 95 + w/2 + 6*math.sin(t*9), y + 190), (x - 95 - w/2, y + 190)], MUCUS, lw=5)

def sh_tap(K, T, t, u):
    """line 2: the cold turns the mucus TAP up: the lining thickens and drips out of the nostril"""
    c = T.c
    grad(c, '#0d1f5a', '#3a78c8')
    snowfall(c, t, 0.6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    k = ease((t - K.at(2, 0.25))/0.9)
    nose_section(T, t, mucus=k)
    particles(T, t, n=10, k=0.6)
    tap(T, 690, 760, k, t)
    # drip #1 hanging from the nostril, growing
    if k > 0.05:
        L = k*(0.8 + 0.2*math.sin(t*3))
        T.shape([(270, 1300), (330, 1300), (310, 1300 + 120*L), (290, 1300 + 120*L)], MUCUS, lw=6)
        drop(T, 300, 1340 + 130*L, 22 + 14*L, col=MUCUS)
    # mucus meter
    c.save(); c.rectangle(560, 1560, 440, 70); c.set_source_rgba(0.05, 0.04, 0.12, 0.85); c.fill(); c.restore()
    c.rectangle(575, 1575, 410*k, 40); c.set_source_rgb(*hexc('#3fd9a0')[:3]); c.fill()
    label(c, 'MUCUS', 780, 1680, 60, MUCUS, 0, 1.0)
    label(c, 'FREEZING AIR!', 540, 260, 100, CYAN, -0.03, back((u - 0.05)/0.25, 1.7))
    label(c, 'TAP UP: EXTRA MUCUS!', 540, 400, 78, MUCUS, 0.02, back((t - K.at(2, 0.45))/0.25, 1.7) if t >= K.at(2, 0.45) else 0)

def sh_tip(K, T, t, u):
    """lines 3-4: warm breath flows back out, hits the frosty tip, drops grow and merge; inset window fogs the same way"""
    c = T.c
    grad(c, '#0d1f5a', '#3a78c8')
    snowfall(c, t, 0.5)
    T.cx, T.cy, T.z = 470, 1080, 1.15
    t3, t4 = K.S(3), K.S(4)
    nose_section(T, t, mucus=0.5, tipfrost=ease((t - t3)/0.5))
    # breath flowing OUT (warm orange) along the passage, towards the nostril
    for i in range(12):
        s = 1.0 - ((t*0.3 + i/12) % 1.0)
        x, y = path_pt(s)
        T.shape(ellipse_pts(x, y + 6*math.sin(t*5 + i), 22, 22, 16), mixc('#ff9a3c', '#bfe9ff', clamp((0.25 - s)/0.25)), lw=5)
    # condensation drops forming on the tip and merging into a drip
    dk = ease((t - K.at(3, 0.6))/1.6)
    rnd = random.Random(3)
    for i in range(9):
        a = rnd.uniform(0.6, 2.4); rr = rnd.uniform(40, 95)
        if dk*9 > i: drop(T, 250 + rr*math.cos(a), 1190 + rr*math.sin(a)*0.8, 6 + 6*clamp(dk*9 - i), lw=3)
    if dk > 0.6:
        L = (dk - 0.6)/0.4
        drop(T, 215, 1300 + 90*L, 16 + 12*L)
    T.cx, T.cy, T.z = 540, 960, 1.0
    if t < t4:
        label(c, 'WARM BREATH OUT...', 540, 250, 92, ORANGE, -0.03, back((u - 0.05)/0.25, 1.7))
        label(c, 'FREEZING TIP!', 540, 390, 84, CYAN, 0.02, back((t - K.at(3, 0.55))/0.25, 1.7) if t >= K.at(3, 0.55) else 0)
    else:
        f = ease((t - t4)/0.4)
        window(T, 640, 1350, 360, 400, ease((t - t4 - 0.2)/0.8), ease((t - K.at(4, 0.4))/1.0), t)
        label(c, 'SAME AS A COLD WINDOW!', 540, 250, 76, '#ffffff', -0.03, back((t - t4 - 0.05)/0.25, 1.7))
        label(c, 'WATER -> DROPS!', 540, 390, 92, CYAN, 0.02, back((t - K.at(4, 0.3))/0.25, 1.7) if t >= K.at(4, 0.3) else 0)

def sh_rain(K, T, t, u):
    """line 5: Kiko, close, with a tiny rain cloud over his red nose"""
    c = T.c
    grad(c, '#1a3a8a', '#7ab4ea')
    snowfall(c, t, 0.8)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.04*min(u, 1.5)
    T.shape([(0, 1920), (0, 1500)] + [(x, 1500 + 30*math.sin(x/150.0)) for x in range(0, 1081, 40)] + [(1080, 1920)],
            '#f4f8ff', shadow='#d6e4f5', shade_dir=(0, 1), lw=8)
    K.kiko(T, t, **pose('shock', 'shrug', x=540, y=1880, s=1.0, look=(0, -0.3), o=0.7))
    kiko_nose(T, 540, 1880, 1.0, drip=1.0, t=t)
    cloud(T, 520, 1150, 0.9, t)
    label(c, 'NOSE RAIN?!', 540, 330, 130, '#ffffff', -0.03, back((u - 0.1)/0.25, 1.7))

def sh_warmup(K, T, t, u):
    """line 6: Kiko walks from the snow into a warm room; red nose fades and the drip stops"""
    c = T.c
    k = ease((t - K.at(6, 0.2))/(K.E(6) - K.at(6, 0.2)))
    grad(c, mixc('#1a3a8a', '#ffb066', k), mixc('#7ab4ea', '#ffe1b0', k))
    snowfall(c, t, 0.8*(1 - k))
    T.cx, T.cy, T.z = 540, 960, 1.0
    # floor: snow -> rug
    T.shape([(0, 1920), (0, 1560), (1080, 1560), (1080, 1920)], mixc('#f4f8ff', '#c98a4e', k), lw=8)
    # fireplace fades in
    if k > 0.05:
        T.shape([(700, 1560), (700, 1180), (1020, 1180), (1020, 1560)], '#8a4a2b', lw=8, alpha=k)
        T.shape([(760, 1560), (760, 1300), (960, 1300), (960, 1560)], '#2a1414', lw=7, alpha=k)
        for i in range(3):
            fx = 810 + i*50
            T.shape([(fx - 30, 1555), (fx, 1420 - 20*math.sin(t*8 + i)), (fx + 30, 1555)], ORANGE, lw=5, alpha=k)
    x = 300 + 120*k
    K.kiko(T, t, **pose('happy' if k > 0.6 else 'neutral', 'rest', x=x, y=1760, s=0.82, look=(0.5, 0)))
    kiko_nose(T, x, 1760, 0.82, drip=clamp(1 - k*1.3), t=t, red=1 - k)
    thermo(T, 960, 760, 300, 0.1 + 0.85*k, top='WARM', bot='COLD')
    label(c, "IT'S NORMAL!", 450, 300, 120, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.7))
    label(c, 'EASES WHEN WARM', 450, 450, 80, GOLD_, 0.02, back((t - K.at(6, 0.5))/0.25, 1.7) if t >= K.at(6, 0.5) else 0)

PUNCH_BG = ('#3a78c8', '#0a1240')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    snowfall(c, 0.3, 0.7, 40)
    # giant red cold nose with a fat drip, tiny rain cloud raining on it
    T.shape(ellipse_pts(380, 1010, 250, 210, 48), '#ff6b6b', shadow='#e04a4a', shade_dir=(1, 0.5), shade_w=0.3, lw=10)
    T.shape(ellipse_pts(300, 1120, 60, 34, 24), '#7a2030', lw=8)
    T.shape(ellipse_pts(470, 1120, 60, 34, 24), '#7a2030', lw=8)
    T.c.arc(300, 930, 46, 0, 2*math.pi); T.c.set_source_rgba(1, 1, 1, 0.6); T.c.fill()
    T.shape([(285, 1140), (325, 1140), (315, 1250), (295, 1250)], MUCUS, lw=6)
    drop(T, 305, 1300, 40, col=MUCUS, lw=7)
    cloud(T, 380, 760, 1.0, 0.3)

def punch_kiko_nose(T, t):
    kiko_nose(T, 760, 1900, 1.0, drip=1.0, t=0.3)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub="WHY IT DRIPS IN THE COLD", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, "NOSE RAIN?!", **P)
    t0, f0 = K.edl[-1]
    def punch0(T, t):
        f0(T, t); T.cx, T.cy, T.z = 540, 960, 1.0; punch_kiko_nose(T, t)
    K.edl[-1] = (t0, punch0)
    K.custom(K.S(0) + 1.1, sh_warm, sfx='swoop')
    K.custom(K.L(2), sh_tap, sfx='swoop')
    K.custom(K.L(3), sh_tip, sfx='swoop')
    K.custom(K.L(5), sh_rain, sfx='swoop')
    K.custom(K.L(6), sh_warmup, sfx='swoop')
    K.sfx += [(K.at(1, 0.35), 'chime', 0.2), (K.at(2, 0.45), 'pop', 0.22), (K.at(4, 0.3), 'chime4', 0.22),
              (K.S(5) + 0.2, 'pop', 0.2)]
    t_end = K.L(7); K.punch(t_end, "NOSE RAIN?!", **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        T.cx, T.cy, T.z = 540, 960, 1.0; punch_kiko_nose(T, t)
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1500, 'TISSUE!', '#3a7bff', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1635, 'SLEEVE!', '#ff3d4f', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a78c8', '#0a1240', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    snowfall(c, 0.3, 0.6, 40)
    punch_hero(T, 0.3, 540, 860, 1.0)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=790, y=1920, s=0.95, o=0.85, look=(-0.6, -0.4), blink=False))
    kiko_nose(T, 790, 1920, 0.95, drip=1.0, t=0.3)
    big_text(c, 'WHY NOSES', 540, 220, 180, max_w=1000)
    big_text(c, 'RUN?!', 540, 420, 230, hl=0, hl_col=GOLD_, max_w=1000)
    emoji_burst(c, 270, 1620, 230, 'DRIP!', '#3a7bff', -0.08)
