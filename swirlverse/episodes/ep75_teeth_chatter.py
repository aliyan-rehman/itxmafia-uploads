# SPINE: Kiko's body cools down, so his brain's cold alarm makes his muscles tense and relax super fast (shivering),
# his jaw muscles shiver too so his teeth clack, and every twitch turns into heat until he's making up to ~5x his resting heat.
"""EP75 - Why Do Your Teeth CHATTER When You're Cold? (Short, FORMATS.md WHY, human body / winter)
Mandatory K.punch frame 0 ('CHATTER = HEAT?!' / 'UP TO 5X MORE!' + giant chattering teeth + heat meter) and a seamless loop.
Topic family: HUMAN BODY (first shivering topic). Yesterday's Shorts: animal lifespan + Christmas-light knots; today's SHORT-A:
seasons / climate. December + US winter evening (prime time for our biggest audience).
Experiment (one variable): ON-BODY HEAT METER - the hero 'show it happening' shot is Kiko shivering while an x-ray glow inside him
and a 1X..5X heat meter climb live, so the viewer watches the shiver turn into heat.
Gate score: curiosity 4, relatable 5, visual 5, fact certainty 4, freshness 3 = 21/25.
Facts (checked 2026-12-20):
- Shivering = skeletal muscles repeatedly tense and relax in speedy bursts; the contractions can make the jaw muscles twitch,
  so the teeth chatter (Live Science, 'Why do we shiver when we're cold?', Dr. Robert Glatter). Face and jaw (TMJ) muscles
  contract and relax at high speed, knocking the upper and lower teeth together (Healthline, medically reviewed; Colgate).
- Skin cold sensors signal the hypothalamus, an almond-size structure deep in the brain, which can set shivering in motion
  (Live Science).
- Much of the energy used by the contracting muscles is lost as heat; shivering relies on this to warm the body (Live Science).
- Peak shivering: 4.9 (SD 0.8) times resting metabolism, 15 people in 8 C water; an earlier report found 5x
  (Eyolfson et al. 2001, Eur J Appl Physiol 84:100-6, PubMed 11394237). Said as 'up to about five times'.
Poll is a preference (shiver vs jumping jacks), no claim about which warms faster."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why do my teeth chatter when I'm cold?", cap="Why do my TEETH chatter when I'm cold?!", gap=0.25),
    dict(who=N, text="When you get cold, a tiny part of your brain, the hypothalamus, hits the alarm.",
         cap="When you get cold, a tiny part of your brain, the HYPOTHALAMUS, hits the alarm.", gap=0.15),
    dict(who=N, text="It makes your muscles tense and relax, super fast. That's shivering!",
         cap="It makes your muscles TENSE and RELAX, super fast. That's SHIVERING!", gap=0.12),
    dict(who=N, text="Your jaw muscles shiver too, so your teeth bang together.",
         cap="Your JAW muscles shiver too, so your teeth BANG together.", gap=0.2),
    dict(who=K_, text="But why shake at all?", cap="But why SHAKE at all?", gap=0.12),
    dict(who=N, text="Every twitch burns energy, and lots of it turns into heat. Your muscles become a heater!",
         cap="Every twitch burns energy, and lots of it turns into HEAT. Your muscles become a HEATER!", gap=0.12),
    dict(who=N, text="Shivering hard can make up to about five times more heat than resting.",
         cap="Shivering hard can make up to about 5 TIMES more heat than resting!", gap=0.2),
    dict(who=K_, text="So my chattering teeth are keeping me warm?", cap="So my chattering teeth are keeping me WARM?!", gap=0.12),
    dict(who=N, text="Yep! So, to warm up: shivering, or jumping jacks?", cap="Yep! So, to warm up: SHIVERING or JUMPING JACKS?", gap=1.0),
]
META = dict(
    id='ep75_teeth_chatter', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Why Do Your Teeth CHATTER When You're Cold? \U0001F300 #Swirlverse",
    description=("Why do your teeth chatter when you're cold? \U0001F976\n"
                 "• When you cool down, your brain's hypothalamus sounds the alarm\n"
                 "• Your muscles tense and relax super fast: that's shivering\n"
                 "• Your jaw muscles shiver too, so your upper and lower teeth knock together\n"
                 "• Every twitch burns energy and much of it becomes heat, so shivering is your built-in heater\n"
                 "• Hard shivering can make up to about 5 times your resting heat (a 2001 lab study measured 4.9x)\n"
                 "To warm up: shivering or jumping jacks? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: Live Science, 'Why do we shiver when we're cold?'; Healthline, 'Teeth chattering'; "
                 "Eyolfson et al. 2001, 'Measurement and prediction of peak shivering intensity in humans', Eur J Appl Physiol.\n\n"
                 "#shorts #science #winter #humanbody #funfacts #swirlverse"),
    tags=['why do teeth chatter when cold', 'teeth chattering', 'why do we shiver', 'shivering', 'why do we shiver when cold',
          'human body facts', 'body science', 'winter science', 'cold weather', 'science facts', 'fun facts', 'science shorts', 'swirlverse'],
    topic="why do your teeth chatter when you're cold / shivering (muscles tense and relax in speedy bursts, jaw muscles twitch so teeth chatter - Live Science, Healthline, Colgate; hypothalamus triggers shivering - Live Science; much of the energy lost as heat - Live Science; peak shivering ~4.9-5x resting metabolism - Eyolfson et al. 2001 Eur J Appl Physiol)",
    category='human body',
    hook="K.punch 'CHATTER = HEAT?!' / 'UP TO 5X MORE!' + giant chattering teeth with heat waves + 5X meter -> snowy street, Kiko shivering + chattering-teeth bubble CLACK -> brain with hypothalamus alarm + falling body thermometer -> muscles squeezing TENSE/RELAX -> giant jaw with pulsing jaw muscles -> Kiko shrug -> ON-BODY HEAT METER: x-ray glow inside shivering Kiko, meter climbs 1X..5X -> Kiko warm and happy -> punch frame rebuilt with SHIVER / JUMPING JACKS chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, HOT = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7a1a'

def grad(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def snowfall(c, t, n=40, seed=3, a=0.9):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, vv, rr = rng.uniform(-40, 1120), rng.uniform(90, 200), rng.uniform(5, 11)
        c.arc(x0 + 30*math.sin(t*1.3 + i), (rng.uniform(0, 1920) + vv*t) % 1960 - 20, rr, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z

def chat(t, hz=7.0):
    """0..1 jaw opening, quantised so it reads as a hard clack"""
    v = 0.5 + 0.5*math.sin(2*math.pi*hz*t)
    return 1.0 if v > 0.55 else (0.0 if v < 0.25 else 0.45)

# ------------------------------------------------------------------ props
def teeth(T, x, y, s, gap, glow=0.0):
    """big cartoon mouth seen from the front: lips, gums, 5 upper + 5 lower teeth; gap 0..1 opens the lower jaw"""
    g = 30*s + 70*s*gap
    w = 280*s
    if glow > 0: T.glow(x, y, 330*s, '#ffb36b', rings=((1.25, 0.12*glow), (1.05, 0.18*glow)))
    T.shape(ellipse_pts(x, y + g*0.5, w + 40*s, 150*s + g*0.5, 48), '#ff6b8a', shadow='#d94a6b', shade_dir=(0, 1), shade_w=0.2, lw=10)
    T.shape(ellipse_pts(x, y + g*0.5, w, 110*s + g*0.5, 48), '#5a1530', lw=8)
    tw = 2*w*0.86/5
    for row, (yy, d) in enumerate(((y - 110*s, 1), (y + g + 110*s, -1))):
        for i in range(5):
            tx = x - w*0.86 + tw*i + 4*s
            curve = 18*s*abs(i - 2)
            top = yy + curve*d
            h = (95*s - curve*0.6)
            pts = rect(tx, top if d > 0 else top - h, tw - 8*s, h)
            T.shape(pts, '#ffffff', shadow='#d9e2ef', shade_dir=(1, 0.3), shade_w=0.18, lw=7)

def heatwaves(T, x, y, t, n=3, sp=120, a=1.0, col=HOT):
    for i in range(n):
        q = (t*0.9 + i/n) % 1
        xx = x + (i - (n - 1)/2)*sp
        T.stroke([(xx + 22*math.sin(k*0.9 + t*6), y - 260*q - k*24) for k in range(7)], lw=12, col=col, alpha=a*(1 - q))

def heatmeter(T, x, y, val, h=560, s=1.0, labels=True):
    """vertical 1X..5X heat meter; val 1..5"""
    c = T.c
    T.shape(rect(x - 55*s, y - h, 110*s, h), '#ffffff', shadow='#d5e0ee', shade_dir=(1, 0), shade_w=0.2, lw=9)
    fh = (h - 20*s)*clamp((val - 0.6)/4.4)
    col = mixc('#ffb02e', '#ff3d4f', clamp((val - 1)/4))
    if fh > 2: T.shape(rect(x - 40*s, y - 10*s - fh, 80*s, fh), col, lw=0, line=False)
    for k in range(1, 6):
        yy = y - 10*s - (h - 20*s)*(k - 0.6)/4.4
        T.stroke([(x + 55*s, yy), (x + 85*s, yy)], lw=6)
        if not labels: continue
        X, Y = T.xf((x + 140*s, yy))
        label(c, f'{k}X', X, Y + 4, 52*s*T.z, GOLD_ if val >= k - 0.05 else '#ffffff', 0, 1.0)

def bodytherm(T, x, y, h, level, s=1.0):
    col = mixc('#3a8fd8', '#ff3d4f', level)
    T.shape(rect(x - 38*s, y - h, 76*s, h), '#ffffff', shadow='#d5e0ee', shade_dir=(1, 0), shade_w=0.2, lw=9)
    T.shape(ellipse_pts(x, y + 30*s, 70*s, 70*s, 40), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0.4), lw=9)
    fh = (h - 30*s)*clamp(level, 0.03, 1.0)
    T.shape(rect(x - 22*s, y - fh, 44*s, fh + 10*s), col, lw=0, line=False)

def brain(T, x, y, s, alarm, t):
    T.shape(ellipse_pts(x, y, 330*s, 250*s, 56), '#ff9fc4', shadow='#e07aa3', shade_dir=(1, 0.4), shade_w=0.22, lw=10)
    for k in range(-2, 3):
        T.stroke([(x + k*110*s + 30*s*math.sin(j*1.3 + k), y - 190*s + j*55*s) for j in range(7)], lw=7, col='#c95f8a')
    T.stroke([(x - 300*s, y), (x + 300*s, y - 20*s)], lw=7, col='#c95f8a')
    T.shape(ellipse_pts(x + 60*s, y + 330*s, 70*s, 130*s, 24), '#ff9fc4', shadow='#e07aa3', lw=9)   # brain stem
    hx, hy = x + 20*s, y + 150*s
    on = alarm > 0 and int(t*6) % 2 == 0
    if alarm > 0: T.glow(hx, hy, 70*s, '#ff3d4f', rings=((2.2, 0.18*alarm), (1.6, 0.3*alarm)))
    T.shape(ellipse_pts(hx, hy, 52*s, 36*s, 24), '#ff3d4f' if on else '#ff7a8a', shadow='#c4203a', lw=7)
    return hx, hy

def muscle(T, x, y, sq, s=1.0, ang=0.0):
    """red muscle belly with striations + white tendons; sq 0 (relaxed, long) .. 1 (tensed, short and fat)"""
    L = (260 - 70*sq)*s; Wd = (80 + 55*sq)*s
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda px, py: (x + px*ca - py*sa, y + px*sa + py*ca)
    for d in (-1, 1):
        T.shape([R(d*L*0.95, -14*s), R(d*(L + 110*s), -10*s), R(d*(L + 110*s), 10*s), R(d*L*0.95, 14*s)], '#fff6e8', lw=7)
    T.shape([R(*p) for p in ellipse_pts(0, 0, L, Wd, 40)], '#ff4f5e', shadow='#c42f45', shade_dir=(0.3, 1), shade_w=0.25, lw=9)
    for k in range(-3, 4):
        T.stroke([R(k*L*0.22 - 20*s, -Wd*0.7), R(k*L*0.22 + 20*s, Wd*0.7)], lw=5, col='#c42f45', alpha=0.8)

def snowbg(T, t, seed=7):
    c = T.c; grad(c, '#2a3a7a', '#9fb3e0')
    for (x, w, h, col) in ((-40, 300, 600, '#5b4a7a'), (300, 260, 720, '#6a5a8f'), (600, 280, 560, '#55477a'), (900, 260, 680, '#6a5a8f')):
        T.shape(rect(x, 1300 - h, w, h), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.1, lw=9)
        T.shape(rect(x - 10, 1300 - h - 30, w + 20, 40), '#ffffff', lw=7)
        T.shape(rect(x + 60, 1300 - h + 110, 60, 80), '#ffe38a', lw=6)
    T.shape(rect(-100, 1300, 1300, 700), '#ffffff', shadow='#d5e6f7', shade_dir=(0, -1), shade_w=0.05, lw=9)

def shiver(t, a=10): return a*math.sin(t*2*math.pi*9)

# ------------------------------------------------------------------ shots
def sh_cold(K, T, t, u):
    home(T, 1.0 + 0.02*u); snowbg(T, t); c = T.c
    K.kiko(T, t, **pose('worried', 'rest', x=360 + shiver(t), y=1760, s=0.95, look=(0.5, -0.3), armF=((60, 120), -40), armB=((-60, 120), 40)))
    # thought bubble with chattering teeth
    k = back((u - 0.25)/0.3, 1.5)
    if k > 0:
        T.shape(ellipse_pts(770, 720, 270*k, 230*k, 40), '#ffffff', shadow='#d9e2ef', lw=9)
        for (bx, by, r) in ((560, 960, 30), (500, 1030, 18)): T.shape(ellipse_pts(bx, by, r*k, r*k, 16), '#ffffff', lw=7)
        teeth(T, 770, 700, 0.62*k, chat(t))
        if chat(t) < 0.3: label(c, 'CLACK!', 770 + (90 if int(t*7) % 2 else -90), 420, 80, ICE, 0.08 if int(t*7) % 2 else -0.08, 1.0)
    snowfall(c, t, 34, 7)
    label(c, 'BRRR...', 300, 260, 120, '#ffffff', -0.04, back((u + 0.02)/0.22, 1.6))

def sh_brain(K, T, t, u):
    home(T, 1.0 + 0.02*u); board(T, t); c = T.c
    lvl = 0.6 - 0.35*ease(u/1.2)
    bodytherm(T, 140, 1400, 480, lvl, 0.9)
    label(c, 'BODY', 140, 840, 64, ICE, 0, 1.0)
    al = ease((u - 1.0)/0.4)
    hx, hy = brain(T, 600, 820, 1.05, al, t)
    if al > 0:
        T.stroke([(hx, hy + 60), (hx + 60, 1330)], lw=8, col=GOLD_)
        label(c, 'HYPOTHALAMUS', 640, 1420, 92, GOLD_, -0.02, back((u - 1.1)/0.25, 1.6))
        if int(t*4) % 2 == 0: label(c, 'COLD ALERT!', 540, 250, 130, RED, 0.03, back((u - 1.6)/0.25, 1.6))
    else:
        label(c, 'COOLING...', 540, 250, 110, ICE, -0.02, back((u + 0.02)/0.22, 1.6))

def sh_muscle(K, T, t, u):
    home(T); board(T, t, '#3a1f2f', '#4a2e3f'); c = T.c
    sq = chat(t, 6.0)
    muscle(T, 540, 760, sq, 1.25)
    muscle(T, 540, 1220, 1 - sq, 1.05)
    label(c, 'TENSE!' if sq > 0.5 else 'RELAX!', 540, 1560, 130, RED if sq > 0.5 else ICE, 0.03 if sq > 0.5 else -0.03, 1.0)
    label(c, 'SUPER FAST', 540, 300, 120, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    v = t - K.S(2)
    if t > K.at(2, 0.7): label(c, 'SHIVERING!', 540, 990, 120, GOLD_, 0.02, back((t - K.at(2, 0.7))/0.25, 1.7))

def sh_jaw(K, T, t, u):
    home(T, 1.0 + 0.04*u); c = T.c; grad(c, '#7fd8ff', '#1a2a6e')
    g = chat(t)
    # jaw muscles (masseters) on both sides, bulging on each bite
    for d in (-1, 1):
        muscle(T, 540 + d*440, 960, 1 - g, 0.7, ang=math.pi/2 + d*0.25)
    teeth(T, 540, 900, 1.25, g)
    if g < 0.3:
        label(c, 'CLACK!', 540 + (230 if int(t*7) % 2 else -230), 1430, 110, GOLD_, 0.08 if int(t*7) % 2 else -0.08, 1.0)
    label(c, 'JAW MUSCLES', 540, 250, 120, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    label(c, 'SHIVER TOO!', 540, 1700, 110, GOLD_, 0.02, back((u - 0.5)/0.25, 1.6))

def sh_why(K, T, t, u):
    home(T, 1.25); snowbg(T, t); c = T.c
    K.kiko(T, t, **pose('confused', 'shrug', x=540 + shiver(t, 6), y=1700, s=1.0, look=(0.0, -0.4)))
    snowfall(c, t, 30, 11)
    label(c, 'WHY SHAKE?!', 540, 260, 140, GOLD_, -0.04, back((u + 0.02)/0.22, 1.7))

HEAT_T = [0.0, 1.0]
def sh_heater(K, T, t, u):
    c = T.c; grad(c, '#1a1640', '#3a2a6e')
    T.cx, T.cy, T.z = (540, 960, 1.0 + 0.02*u) if t < K.L(6) else (640, 1250, 1.3 + 0.02*(t - K.L(6)))
    t0, t1 = HEAT_T
    val = 1.0 + 4.0*ease((t - t0)/(t1 - t0))
    hk = (val - 1)/4
    x = 400 + shiver(t, 8 + 6*hk)
    T.glow(x, 1300, 380, '#ff7a1a', rings=((1.5, 0.10 + 0.25*hk), (1.15, 0.12 + 0.3*hk)))
    K.kiko(T, t, **pose('worried' if hk < 0.5 else 'excited', 'rest', x=x, y=1780, s=0.95, look=(0.6, -0.3), blink=False))
    # x-ray heat sparks on the muscles: arms, legs, jaw
    for i, (px, py) in enumerate(((-90, -280), (90, -280), (-40, -120), (40, -120), (0, -420))):
        q = (t*3 + i*0.37) % 1
        if q < 0.5:
            T.shape(star(x + px*0.95, 1780 + py*0.95, 34 + 40*hk, 14, 6, t), HOT, lw=5, alpha=0.5 + 0.5*hk)
    heatwaves(T, x, 1180, t, 3, 130, 0.4 + 0.6*hk)
    heatmeter(T, 860, 1650, val, 900, 1.0)
    if t < K.L(6): label(c, 'HEAT', 860, 640, 90, HOT, 0.02, 1.0)
    label(c, 'MUSCLE HEATER', 540, 250, 110, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    if val > 4.9: label(c, 'UP TO 5X!', 420, 440, 140, GOLD_, -0.04, back((t - t1)/0.25, 1.8))

def sh_warm(K, T, t, u):
    home(T, 1.15); c = T.c; grad(c, '#ffb36b', '#ffe08a')
    T.glow(540, 1300, 360, '#ff7a1a', rings=((1.5, 0.2), (1.15, 0.25)))
    K.kiko(T, t, **pose('happy', 'arms_up', x=540 + shiver(t, 4), y=1760, s=1.0, look=(0.0, -0.3)))
    heatwaves(T, 540, 1100, t, 3, 170, 0.9)
    label(c, 'TEETH = HEATER!', 540, 280, 110, RED, -0.03, back((u + 0.02)/0.22, 1.7))

PUNCH_BG = ('#ffb36b', '#5a1530')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    g = chat(t)
    teeth(T, 400, 960, 0.95, g, glow=1.0)
    for i in range(3):
        xx = 260 + i*140
        T.stroke([(xx + 26*math.sin(j*0.9 + t*6), 760 - j*34) for j in range(7)], lw=18, col=HOT)
    heatmeter(T, 960, 1300, 5.0, 560, 0.75, labels=False)
    label(T.c, '5X', 960, 680, 120, GOLD_, 0.05, 1.0)

def shots(K):
    P = dict(sub='UP TO 5X MORE!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'CHATTER = HEAT?!', **P)
    K.custom(K.S(0) + 1.0, sh_cold, sfx='swoop')
    K.custom(K.L(1), sh_brain, sfx='swoop')
    K.custom(K.L(2), sh_muscle, sfx='swoop')
    K.custom(K.L(3), sh_jaw, sfx='swoop')
    K.custom(K.L(4), sh_why, sfx='boing')
    HEAT_T[:] = [K.S(5) + 0.4, K.at(6, 0.75)]
    K.custom(K.L(5), sh_heater, sfx='swoop')
    K.custom(K.L(7), sh_warm, sfx='chime')
    # chatter clicks on screen with teeth
    for (a, b) in ((K.S(0) + 1.3, K.L(1)), (K.L(3) + 0.1, K.L(4))):
        tt = a
        while tt < b - 0.1:
            K.sfx.append((tt, 'click', 0.16)); tt += 1/7.0
    K.sfx += [(K.S(1) + 1.0, 'pop2', 0.28), (K.S(1) + 1.6, 'nope', 0.2), (K.at(2, 0.7), 'pop2', 0.26), (HEAT_T[1], 'chime4', 0.24)]
    K.sfx += [(K.S(5) + 0.4 + 0.5*j, 'bloop', 0.12) for j in range(6)]
    t_end = K.L(8); K.punch(t_end, 'CHATTER = HEAT?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1290)
        poll_chip(T.c, 210, 610, 'SHIVER', '#3a8fd8', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 590, 610, 'JUMPING JACKS', '#ff7a1a', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ffb36b', '#5a1530', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    teeth(T, 420, 1080, 1.0, 1.0, glow=1.0)
    for i in range(3):
        xx = 280 + i*140
        T.stroke([(xx + 26*math.sin(j*0.9 + 2), 860 - j*34) for j in range(7)], lw=18, col=HOT)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=860, y=1980, s=0.8))
    big_text(c, 'TEETH HEATER?!', 540, 250, 150, max_w=1000)
    big_text(c, 'UP TO 5X HEAT', 540, 440, 140, hl=0, hl_col=GOLD_, max_w=1000)
    arrow(c, 800, 620, 640, 820)
