# SPINE: a white zoo bear turns green, so Kiko tries to wash it off and can't (the green is INSIDE the hairs),
# so we look inside one hair and find the fur was never white at all (clear hair, black skin), so the cure turns him "white" again.
"""EP69 - Why Is This Polar Bear GREEN? (Short, FORMATS.md WHY, true-story mystery)
Mandatory K.punch frame 0 ('GREEN BEAR?!' / 'TRUE STORY!' + green bear) and a seamless loop (loop=True).
Topic family: ANIMAL COLOUR / OPTICS + ALGAE. Yesterday: snowman size, space jump, cloud weight; today SHORT-A: big numbers.
Experiment (one variable): TRUE-STORY MYSTERY with the hero changing colour on screen (white -> green -> black skin -> white).
Gate score: curiosity 5, relatable 3, visual 5, fact certainty 5, freshness 3 = 21/25.
Facts (checked 2026-12-17):
- Summer 1978: the fur on the back and sides of three adult polar bears at the San Diego Zoo turned green; the colour came from
  algae INSIDE the hairs, in the hollow medullae; the bears 'remained otherwise healthy' (Lewin & Robinson 1979, Nature 278:445,
  'The greening of polar bears in zoos'). Also Singapore 2004 (The Star/AP) and Japan 2008 (NBC News, NPR).
- The outer guard hairs are hollow and clear, the thin undercoat is solid and colourless (Nature; San Diego Zoo Wildlife Alliance 2015;
  Wonderopolis). They look white because they scatter light, much like ice and snow (Wonderopolis, A-Z Animals, polar bear groups).
- Skin under the fur is black (Gizmodo 2012, BGR 2025, Ocean Conservancy).
- The San Diego bears were cured with a salt solution that killed the algae (Polar Bears International via AP/The Star 2004;
  polarbearsalive.org). Singapore used hydrogen peroxide. The old 'fur is fibre optics' claim is debunked: not used."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why is this polar bear green?", cap="Why is this polar bear GREEN?!", gap=0.3),
    dict(who=N, text="In 1978, three white bears at the San Diego Zoo turned green!",
         cap="In 1978, three WHITE bears at the San Diego Zoo turned GREEN!", gap=0.2),
    dict(who=K_, text="It won't wash off!", cap="It won't WASH OFF!", gap=0.2),
    dict(who=N, text="Because it's inside the hair! Each outer hair is hollow, like a straw. And tiny algae moved in!",
         cap="Because it's INSIDE the hair! Each outer hair is HOLLOW, like a straw. And tiny ALGAE moved in!", gap=0.25),
    dict(who=N, text="Even weirder? That hair was never white. It's clear! It just scatters light, like snow.",
         cap="Even weirder? That hair was NEVER white. It's CLEAR! It just scatters light, like SNOW.", gap=0.2),
    dict(who=K_, text="Then what's under the fur?", cap="Then what's UNDER the fur?", gap=0.12),
    dict(who=N, text="Black skin!", cap="BLACK skin!", gap=0.4),
    dict(who=N, text="The bears were fine. Salty water killed the algae, and they looked white again!",
         cap="The bears were FINE. Salty water killed the algae, and they looked WHITE again!", gap=0.2),
    dict(who=N, text="So, white bear, or green bear?", cap="So... WHITE bear or GREEN bear?", gap=1.0),
]
META = dict(
    id='ep69_green_bear', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Why Is This Polar Bear GREEN? \U0001F300 #Swirlverse",
    description=("Why did these polar bears turn green? \U0001F43B‍❄️\U0001F49A True story: in the summer of 1978, the fur of three polar bears at the "
                 "San Diego Zoo turned green!\n"
                 "• It wasn't paint or dirt. Tiny algae were living INSIDE their hollow outer hairs\n"
                 "• A polar bear's hair isn't really white. It's clear, and it looks white because it scatters light, a lot like snow\n"
                 "• Under all that fur, the skin is black\n"
                 "• The bears stayed healthy, and a salt solution killed the algae\n"
                 "It happened again at zoos in Singapore (2004) and Japan (2008).\n"
                 "White bear or green bear? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: Lewin & Robinson 1979, Nature ('The greening of polar bears in zoos'), San Diego Zoo Wildlife Alliance, "
                 "The Star / AP 2004, NBC News, Wonderopolis, Ocean Conservancy.\n\n"
                 "#shorts #science #polarbear #animals #winter #swirlverse"),
    tags=['why is the polar bear green', 'green polar bear', 'what color is a polar bear', 'polar bear', 'polar bear skin', 'polar bear fur',
          'polar bear facts', 'san diego zoo polar bear', 'algae', 'animal facts', 'winter animals', 'fun facts', 'science shorts', 'swirlverse'],
    topic="why polar bears turn green / polar bear colour (San Diego Zoo 1978: algae inside hollow guard hairs - Lewin & Robinson 1979 Nature, SDZWA; clear hair scatters light; black skin; salt solution cure - PBI via AP/The Star)",
    category='animals / colour optics + algae',
    hook="K.punch 'GREEN BEAR?!' / 'TRUE STORY!' + green bear at frame 0 -> 3 white bears turn green by a pool -> Kiko scrubs, sponge stays clean -> dive into one hair: hollow tube, algae move in -> clear hair scatters light, snow -> fur scan reveals black skin + heart shorts -> salty shower: green drains to white -> punch frame rebuilt with WHITE / GREEN chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE = '#ffd43b', '#ff3d4f', '#7fd8ff'
FUR, FUR_S, GRN, GRN_S = '#fffdf5', '#d3dcec', '#6fd04a', '#46a52f'

# ------------------------------------------------------------------ the bear (original toon design, sitting, feet at y)
def bear(T, t, x, y, s, g=0.0, skin=False, o=0.0, look=(0, 0), brow=0.3, sm=0.5, blink=False, shorts=False, rot=0.0, arms='rest', er=34):
    cr, sr = math.cos(rot), math.sin(rot); br = 1 + 0.012*math.sin(t*2.4 + x)
    def Q(pts): return [(x + s*(a*cr - b*br*sr), y + s*(a*sr + b*br*cr)) for a, b in pts]
    if skin: C, CS, B = '#3f3a4c', '#2b2735', '#4c465c'
    else: C, CS, B = mixc(FUR, GRN, g), mixc(FUR_S, GRN_S, g), mixc('#ffffff', GRN, g*0.35)
    L = dict(lw=9)
    for sg in (-1, 1):
        T.shape(Q(ellipse_pts(sg*158, -905, 64, 64, 26)), C, shadow=CS, **L); T.shape(Q(ellipse_pts(sg*156, -897, 32, 32, 18)), '#e8a9b8' if not skin else '#6a5f7c', lw=6)
    body = []
    for i in range(72):                                            # shaggy silhouette
        a = 2*math.pi*i/72; k = 1.0 if skin else (1.035 if i % 2 else 0.985); body.append((300*k*math.cos(a), -335 + 335*k*math.sin(a)))
    T.shape(Q(body), C, shadow=CS, shade_dir=(1, 0.3), shade_w=0.16, **L)
    if not skin: T.shape(Q(ellipse_pts(0, -290, 185, 215, 36)), B, line=False, amp=0)
    if shorts:
        T.shape(Q([(-285, -260), (285, -260), (300, -120), (235, 0), (60, -10), (0, -70), (-60, -10), (-235, 0), (-300, -120)]), '#ff6fa5', shadow='#d94c83', lw=9)
        for hx, hy in ((-180, -180), (0, -170), (180, -180), (-110, -80), (120, -80)):
            T.shape(Q([(hx, hy + 30), (hx - 32, hy - 4), (hx - 18, hy - 26), (hx, hy - 10), (hx + 18, hy - 26), (hx + 32, hy - 4)]), '#ffffff', lw=0, line=False)
    for sg in (-1, 1):
        T.shape(Q(ellipse_pts(sg*205, -52, 128, 78, 32)), C, shadow=CS, shade_dir=(0, 1), **L)
        T.shape(Q(ellipse_pts(sg*210, -40, 56, 34, 20)), '#b9a7b4' if not skin else '#6a5f7c', lw=6)
    ends = dict(rest=((-265, -250), (265, -250)), up=((-330, -800), (330, -800)), cover=((-70, -330), (70, -330)), shrug=((-390, -430), (390, -430)))[arms]
    for sg, e in zip((-1, 1), ends):
        a0 = (sg*215, -510); T.shape(Q(noodle_pts(a0, e, (40 if arms != 'cover' else -95)*sg*-1, 135, 118)), C, shadow=CS, shade_dir=(0, 1), shade_w=0.2, **L)
    hd = []
    for i in range(60):
        a = 2*math.pi*i/60; k = 1.0 if skin else (1.03 if i % 2 else 0.99); hd.append((222*k*math.cos(a), -760 + 188*k*math.sin(a)))
    T.shape(Q(hd), C, shadow=CS, shade_dir=(1, 0.3), shade_w=0.16, **L)
    T.shape(Q(ellipse_pts(0, -690, 112, 84, 32)), B, lw=7)
    T.shape(Q([(-42, -748), (42, -748), (30, -712), (0, -698), (-30, -712)]), '#1b1422', lw=6)
    if o < 0.07: T.stroke(Q([(-46, -672 - 12*sm), (0, -672 + 12*sm), (46, -672 - 12*sm)]), lw=8)
    else: T.shape(Q(ellipse_pts(0, -655 + 14*o, 34, 12 + 34*o, 22)), '#5a1630', lw=7)
    for sg in (-1, 1):
        ex, ey = sg*88, -800
        if blink: T.stroke(Q([(ex - er, ey), (ex + er, ey)]), lw=8)
        else:
            T.shape(Q(ellipse_pts(ex, ey, er, er*1.12, 24)), '#ffffff', lw=7)
            X, Y = Q([(ex + look[0]*er*0.45, ey + look[1]*er*0.45)])[0]; T.dot(X, Y, er*0.5*s, '#1b1422')
        T.stroke(Q([(sg*128, -862 + brow*-10), (sg*56, -866 - 8*abs(brow) + (14*brow if brow < 0 else 0))]), lw=11)

# ------------------------------------------------------------------ sets + props
def zoo(T, t, g=0.0):
    T.flat(rect(-400, -400, 1900, 1500), '#8fdcff'); T.flat(rect(-400, 500, 1900, 600), '#c4efff')
    for px, ph in ((70, 560), (1000, 500)):                        # palms
        T.stroke([(px, 1200), (px + 14, 1200 - ph*0.5), (px, 1200 - ph)], lw=44); T.stroke([(px, 1200), (px + 14, 1200 - ph*0.5), (px, 1200 - ph)], lw=28, col='#a8734a')
        for a in (-2.9, -2.3, -1.2, -0.5, 0.1):
            T.shape(noodle_pts((px, 1200 - ph), (px + 190*math.cos(a), 1200 - ph + 120*math.sin(a) + 50), 26*math.sin(t*1.5 + a), 46, 14), '#43b561', lw=7)
    T.shape([(-100, 1330), (-100, 1060), (120, 960), (330, 1040), (560, 930), (800, 1030), (980, 950), (1200, 1050), (1200, 1330)], '#b9a68f', shadow='#95826c', shade_dir=(0, 1), lw=9)
    T.shape(rect(-300, 1290, 1700, 1200), '#e6dcc8', shadow='#c9bda4', shade_dir=(0, 1), shade_w=0.1, lw=9)
    wc = mixc('#4fb6ee', '#5fbf52', g)                             # pool
    T.shape(ellipse_pts(540, 1790, 640, 190, 50), wc, lw=9)
    for i in range(4):
        yy = 1700 + i*38; xx = 250 + 190*i + 26*math.sin(t*2 + i); T.stroke([(xx - 70, yy), (xx, yy - 9), (xx + 70, yy)], lw=8, col=mixc(wc, '#ffffff', 0.5))

def alga(T, t, x, y, r, k=1.0):
    if k <= 0.02: return
    r *= k; yy = y + 7*math.sin(t*6 + x*0.03)
    T.shape(ellipse_pts(x, yy, r, r*0.92, 22), '#62c93f', shadow='#3f9a28', shade_w=0.2, lw=7)
    for sg in (-1, 1): T.shape(ellipse_pts(x + sg*r*0.34, yy - r*0.15, r*0.24, r*0.28, 12), '#ffffff', lw=4); T.dot(x + sg*r*0.36, yy - r*0.12, r*0.12, '#1b1422')
    T.stroke([(x - r*0.28, yy + r*0.36), (x, yy + r*0.52), (x + r*0.28, yy + r*0.36)], lw=5)

def tube(T, x0, x1, y, r, g=0.0, clear=False):
    """one hollow guard hair, cut open: clear wall, hollow core"""
    T.shape(rect(x0, y - r, x1 - x0, 2*r), '#dff3ff', lw=10, alpha=0.30 if clear else 0.75)
    T.shape(rect(x0, y - r*0.60, x1 - x0, 1.2*r), mixc('#20306e', '#2c6a35', g), lw=7, alpha=0.18 if clear else 0.92)
    T.shape(ellipse_pts(x1, y, r*0.34, r, 34), '#eef9ff', lw=10); T.shape(ellipse_pts(x1, y, r*0.2, r*0.60, 28), mixc('#16224f', '#215229', g), lw=7)
    T.stroke([(x0, y - r*0.82), (x1 - 40, y - r*0.82)], lw=9, col='#ffffff')

def grad(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

# ------------------------------------------------------------------ shots
def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z

T_G = [0.0]
def sh_zoo(K, T, t, u):
    home(T, 1.0 + 0.012*u); c = T.c
    t0 = K.at(1, 0.36); g = lambda d: ease((t - t0 - d*2.2)/max(0.8, (T_G[0] - t0)*0.75))
    zoo(T, t, g(0.0))
    turned = t > T_G[0] + 0.15
    for i, (x, y, s, d) in enumerate(((205, 1500, 0.58, 0.0), (880, 1500, 0.58, 0.35), (540, 1620, 0.74, 0.18))):
        G = g(d)
        bear(T, t, x, y, s, G, look=(0.0 if i == 2 else (0.9 if i == 0 else -0.9), 0.7 if G > 0.2 else 0), brow=-1 if turned else 0.4, o=0.8 if turned else 0, er=40 if turned else 34, blink=blinkf(t, 2.3, i*0.6))
    label(c, 'SAN DIEGO ZOO', 540, 290, 116, '#ffffff', -0.02, back((u + 0.1)/0.22, 1.5))
    label(c, '1978', 540, 450, 190, GOLD_, 0.02, back((u + 0.02)/0.22, 1.7))

T_W = [0.0]
def sh_scrub(K, T, t, u):
    home(T); zoo(T, t, 1.0); c = T.c
    sx = 60*math.sin(t*16)
    bear(T, t, 660, 1650, 1.02, 1.0, look=(-0.8, 0.5), brow=0.0, sm=-0.4, blink=blinkf(t, 2.0))
    P = pose('shock', 'rest', x=215, y=1700, s=0.95, look=(0.8, -0.2), jit=jitter(t, 8), armF=((190 + sx*0.5, -110), -30), armB=((150 + sx*0.5, -60), 20))
    K.kiko(T, t, **P)
    hx, hy = 400 + sx, 1190
    T.shape(rect(hx - 78, hy - 48, 156, 96), '#ffd43b', shadow='#e0a81a', shade_dir=(0, 1), lw=9)
    for dx, dy in ((-40, -12), (10, 14), (44, -18)): T.dot(hx + dx, hy + dy, 10, '#e0a81a')
    for i in range(9):
        q = (t*1.3 + i/9) % 1; r = (18 + 12*(i % 3))*(1 - q*0.4)
        T.shape(ellipse_pts(400 + 130*math.cos(i*2.1) + sx*0.4, 1190 + 90*math.sin(i*1.7) - 190*q, r, r, 16), '#ffffff', lw=5, alpha=0.95)
    label(c, 'STILL GREEN!', 540, 330, 150, '#8cf25c', -0.03, back((u - 0.1)/0.22, 1.8))

T_IN, T_HOL, T_ALG = [0.0], [0.0], [0.0]
def sh_hair(K, T, t, u):
    home(T); c = T.c; zin = ease(u/0.55)
    if u < 0.5:                                                    # dive into the fur
        T.z = 1.0 + 5.5*zin**2; T.cx, T.cy = 540 + 60*zin, 960 + 240*zin
        zoo(T, t, 1.0); bear(T, t, 600, 1650, 1.02, 1.0, look=(0, 0.6), brow=-1, er=40); home(T)
        label(c, 'ZOOM IN!', 540, 330, 160, '#ffffff', -0.03, back((u + 0.05)/0.2, 1.6)); return
    grad(c, '#1f7f6d', '#0f3d52')
    v = t - T_ALG[0]
    for i, yy in enumerate((700, 1640, 1830)): T.shape(noodle_pts((-80, yy + 60), (1160, yy - 40 + 14*math.sin(t + i)), 40, 46, 46), '#a9e6a0', lw=8, alpha=0.5)
    y, r = 1130, 235; tube(T, -60, 800, y, r, clamp(v/0.9))
    if v > -0.1:
        rng = np.random.default_rng(4)
        for i in range(11):                                        # they swim in through the open end
            q = ease((v - i*0.085)/0.7); tx, ty = 690 - i*66, y + (-58 if i % 2 else 58) + rng.uniform(-12, 12)
            if q <= 0: continue
            alga(T, t, 1240 + (tx - 1240)*q, y - 260*(1 - q)*math.sin(q*3) + (ty - y)*q, 58)
    k = back((u - 0.5)/0.22, 1.5)
    if t < T_HOL[0]: label(c, 'ONE HAIR', 540, 330, 170, '#ffffff', -0.03, k)
    elif v < 0: label(c, 'HOLLOW!', 540, 330, 210, GOLD_, -0.03, back((t - T_HOL[0] + 0.03)/0.22, 1.8))
    else: label(c, 'ALGAE!', 540, 330, 230, '#8cf25c', -0.03, back((v + 0.03)/0.22, 1.8)); label(c, 'LIVING INSIDE', 540, 510, 96, '#ffffff', 0.01, back((v - 0.3)/0.22, 1.6))
    K.kiko(T, t, **pose('shock', 'hands_head', x=880, y=1780, s=0.6, look=(-0.7, -0.6)))

T_CLR, T_SC, T_SNOW = [0.0], [0.0], [0.0]
def sh_clear(K, T, t, u):
    home(T); c = T.c; grad(c, '#3a2f8f', '#16123f')
    v = t - T_SC[0]; y, r = 1080, 200
    if t >= T_SNOW[0]:                                             # many clear hairs + light = white
        w = t - T_SNOW[0]; grad(c, '#4f8fe0', '#d8efff')
        T.shape([(-100, 1330), (200, 1260), (560, 1310), (900, 1250), (1200, 1320), (1200, 2300), (-100, 2300)], '#ffffff', shadow='#d5e6f7', shade_dir=(0, -1), shade_w=0.03, lw=9)
        bear(T, t, 600, 1660, 0.98, 0, look=(-0.2, 0), brow=0.6, sm=1, blink=blinkf(t, 2.2))
        K.nova(T, t, **pose('excited', 'present', x=175, y=1700, s=0.72, face=1, look=(0.6, -0.2)))
        rng = np.random.default_rng(8)
        for i in range(46):
            x0, vv, rr = rng.uniform(-40, 1120), rng.uniform(160, 340), rng.uniform(6, 13)
            c.arc(x0 + 40*math.sin(t*1.5 + i), (rng.uniform(0, 1920) + vv*t) % 1960 - 20, rr, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
        label(c, 'JUST LIKE SNOW!', 540, 330, 124, '#ffffff', -0.03, back((w + 0.04)/0.22, 1.7)); return
    if v > 0:                                                      # rays hit the tube and scatter
        q = clamp(v/0.3)
        for i in range(3):
            x0 = 300 + i*200; T.stroke([(x0 - 130, 560), (x0 - 130 + 130*q, 560 + (y - 560)*q)], lw=20, col='#fff6b0')
        if q >= 1:
            for i in range(26):
                a = 2*math.pi*i/26 + 0.1; L = (170 + 250*clamp((v - 0.3)/0.35))*(1 + 0.06*math.sin(t*9 + i*2)); ox = 540 + 300*math.cos(a)
                T.stroke([(ox, y + 150*math.sin(a)), (ox + L*math.cos(a), y + 150*math.sin(a) + L*math.sin(a)*0.8)], lw=14, col='#ffffff')
            T.glow(540, y, 420, '#ffffff', sy=0.6)
    if t >= T_CLR[0] - 0.12 and v < 0.75: bear(T, t, 400, 1390, 0.62*back((t - T_CLR[0] + 0.12)/0.25, 1.4) + 0.01, 0, look=(0.3, -0.2), brow=0.6, sm=1)
    tube(T, -60, 900, y, r, clear=t >= T_CLR[0] - 0.12)
    if v > 0.35: T.shape(rect(-60, y - r, 960, 2*r), '#ffffff', line=False, alpha=0.75*clamp((v - 0.35)/0.4), amp=0)
    if t < T_CLR[0]: label(c, 'NEVER WHITE!', 540, 330, 148, '#ffffff', -0.03, back((u + 0.0)/0.25, 1.6))
    elif v < 0: label(c, "IT'S CLEAR!", 540, 330, 180, ICE, -0.03, back((t - T_CLR[0] + 0.03)/0.22, 1.8))
    else: label(c, 'LIGHT BOUNCES', 540, 290, 124, GOLD_, -0.02, back((v + 0.03)/0.22, 1.7)); label(c, '= LOOKS WHITE', 540, 440, 112, '#ffffff', 0.01, back((v - 0.35)/0.22, 1.7))
    K.nova(T, t, **pose('excited', 'finger_up', x=860, y=1780, s=0.62, look=(-0.6, -0.6)))

T_BK = [0.0]
def sh_skin(K, T, t, u):
    home(T); c = T.c; burst(c, W, H, 540, 1100, '#59c8ff', '#23308f', spin=t*0.1)
    v = t - T_BK[0]; by, s = 1660, 1.08; q = ease((v + 0.45)/0.45); yl = 560 + (by + 60 - 560)*q
    c.save(); c.rectangle(0, yl, W, H); c.clip(); bear(T, t, 590, by, s, 0, look=(-0.7, 0.4), brow=-0.5, sm=0); c.restore()
    if q > 0:
        c.save(); c.rectangle(0, 0, W, yl); c.clip()
        bear(T, t, 590, by, s, 0, skin=True, shorts=True, look=(-0.4, 0.1) if v < 0.3 else (0.5, -0.7), brow=-1, sm=-0.8, arms='cover', er=42, blink=blinkf(t, 1.7)); c.restore()
        if q < 1: T.stroke([(-20, yl), (1100, yl)], lw=26, col='#7dffef')
    K.kiko(T, t, **pose('shock' if v > 0 else 'confused', 'hands_head' if v > 0 else 'finger_up', x=165, y=1720, s=0.78, look=(0.8, -0.3)))
    if v < 0: label(c, 'UNDER THE FUR?', 540, 330, 130, '#ffffff', -0.03, back((u + 0.05)/0.22, 1.6))
    else: label(c, 'BLACK SKIN!', 540, 330, 164, GOLD_, -0.03, back((v + 0.03)/0.22, 1.9))

T_SALT, T_WH = [0.0], [0.0]
def sh_cure(K, T, t, u):
    home(T); c = T.c; q = ease((t - T_SALT[0])/max(0.3, T_WH[0] - T_SALT[0] + 0.1)); zoo(T, t, 1 - q)
    done = t > T_WH[0]
    by, s = 1660, 1.05; yl = 560 + 1160*q
    for part in (0, 1):                                            # white from the top down
        c.save(); c.rectangle(0, 0 if part else yl, W, yl if part else H); c.clip()
        bear(T, t, 560, by, s, 0.0 if part else 1.0, look=(0, -0.9) if not done else (0, 0), brow=0.5, sm=1, arms='up' if done else 'rest', blink=blinkf(t, 2.1)); c.restore()
    if t > T_SALT[0] - 0.15 and not done:
        for i in range(34):
            a = (t*2.6 + i*0.137) % 1; x = 290 + (i*83) % 540
            T.stroke([(x, 640 + 1050*a), (x - 4, 700 + 1050*a)], lw=13, col='#bfeaff')
        for i in range(12):
            a = (t*1.2 + i*0.377) % 1; T.shape(ellipse_pts(290 + (i*197) % 540, yl + 40 + 300*a, 15, 22, 14), '#62c93f', lw=5)
    if not done:
        T.shape([(300, 590), (780, 590), (820, 660), (260, 660)], '#c8d2e4', shadow='#95a2bb', shade_dir=(0, 1), lw=9)
    if t < T_SALT[0] - 0.15: label(c, 'THEY WERE FINE!', 540, 330, 124, '#ffffff', -0.03, back((u + 0.05)/0.22, 1.6))
    elif not done: label(c, 'SALTY WATER', 540, 330, 150, ICE, -0.03, back((t - T_SALT[0] + 0.15)/0.22, 1.7))
    else:
        label(c, '"WHITE" AGAIN!', 540, 330, 138, GOLD_, -0.03, back((t - T_WH[0])/0.22, 1.8))
        for i in range(6):
            a = i*1.05 + t*0.8; x, y = 560 + 420*math.cos(a), 1150 + 430*math.sin(a); T.shape(star(x, y, 40, 12, 4, 0.4), '#ffffff', lw=6)

PUNCH_BG = ('#ff8fc7', '#4a1470')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k): bear(T, 0.0, 365, 1640, 1.08, 1.0, look=(0.75, 0.1), brow=-0.6, sm=-0.7, arms='shrug' if False else 'rest', er=42)

def shots(K):
    P = dict(sub='TRUE STORY!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_G[0] = K.at(1, 0.86); T_HOL[0] = K.at(3, 0.44); T_ALG[0] = K.at(3, 0.76)
    T_CLR[0], T_SC[0], T_SNOW[0] = K.at(4, 0.44), K.at(4, 0.60), K.at(4, 0.86)
    T_BK[0] = K.S(6) + 0.05; T_SALT[0], T_WH[0] = K.at(7, 0.27), K.at(7, 0.80)
    K.punch(0.0, 'GREEN BEAR?!', **P)
    K.custom(K.L(1), sh_zoo, sfx='swoop')
    K.custom(K.L(2), sh_scrub, sfx='squeak')
    K.custom(K.L(3), sh_hair, sfx='whistle_up')
    K.custom(K.L(4), sh_clear, sfx='swoop')
    K.custom(K.L(5), sh_skin, sfx='swoop')
    K.custom(K.L(7), sh_cure, sfx='swoop')
    K.sfx += [(T_G[0] - 0.5, 'bloop', 0.3), (T_G[0] - 0.2, 'bloop', 0.3), (T_G[0], 'bloop', 0.3), (T_HOL[0], 'pop2', 0.3), (T_CLR[0], 'chime', 0.22),
              (T_SC[0] + 0.3, 'chime4', 0.2), (T_SNOW[0], 'pop2', 0.28), (T_BK[0], 'boing', 0.35), (T_WH[0], 'chime4', 0.24)]
    K.sfx += [(T_ALG[0] + 0.1*j, 'bubble', 0.24) for j in range(8)] + [(K.S(2) + 0.25*j, 'squeak', 0.2) for j in range(4)]
    t_end = K.L(8); K.punch(t_end, 'GREEN BEAR?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1140)
        poll_chip(T.c, 270, 590, 'WHITE BEAR', '#3a8fd8', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 800, 590, 'GREEN BEAR', '#2f9a3c', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]
    EXTRA_SFX[:] = [(T_SALT[0] - 0.1, S.pour(max(0.6, T_WH[0] - T_SALT[0])), 0.25), (T_BK[0], S.impact(1.2), 0.2)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff8fc7', '#4a1470', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    bear(T, 0.3, 400, 1740, 1.22, 1.0, look=(0.6, 0.1), brow=-1, sm=-0.7, er=46)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=860, y=1900, s=0.86))
    big_text(c, 'WHO PAINTED', 540, 250, 150, max_w=1000)
    big_text(c, 'THIS BEAR?!', 540, 440, 190, hl=1, hl_col='#8cf25c', max_w=1010)
    emoji_burst(c, 870, 720, 185, 'NOBODY!', '#ff3d4f', 0.12)
