# SPINE: Kiko breathes warm, wet breath into cold air, so its invisible water vapour cools and clumps into millions of
# tiny droplets: he is making a real mini cloud, and on a damp day it shows even at 45°F, while on a dry day it vanishes.
"""EP61 - Why can you SEE your breath in winter? (Short, WHY format)
Format: WHY (everyday winter mystery). Mandatory K.punch frame-0 hook ('YOU MAKE CLOUDS?!' + 'EVEN AT 45°F?!' + a big
breath cloud full of droplets coming out of a shocked Kiko, all visible at 0.0 s) and a seamless loop. No portal.
Topic family: WEATHER / ATMOSPHERE (condensation, dew point). Today's earlier Shorts were space / light (light-age ladder)
and plants (Christmas trees), so this is a different family. December, our US-led audience is seeing its breath every
morning; 'why can you see your breath when it's cold' is a classic search question (People-also-ask, Wonderopolis,
NSTA Q&A, many TV-weather explainers).
Experiment (one variable): MICRO ZOOM + SAME-TEMPERATURE SPLIT. A magnifier zooms into the puff and shows invisible
vapour dots clumping into droplets as they cool; later one split screen at the SAME 45°F shows a damp day (big puff) vs
a dry day (nothing). Compare % viewed and likes/views with the other WHY Shorts (salt ice, static shock, sun sneeze).
Gate score: curiosity 4 (everyone has seen it; few know it's a cloud or that humidity decides it), relatable 5,
visual 5 (a puff that is literally a mini cloud; droplets forming in a magnifier), fact certainty 4 (consistent across
NSTA, Library of Congress, Spectrum News meteorologist, KSL, Mental Floss, Farmers' Almanac; the 45°F number is an
example, not a hard line, and is told that way), freshness 3 (text explainers are common; the micro zoom + same-
temperature split is rarer in Shorts) = 21/25.
Facts (checked, 2+ sources each):
- Exhaled air is warm (about body temperature, ~37°C / 98.6°F) and full of water vapour (Spectrum News meteorologist
  2023: 'around 98.6 degrees'; Farmers' Almanac: 'warm and loaded with moisture'; Illinois Physics Van; Science Notes).
- Water vapour itself is invisible; when the cold air cools the breath, the vapour condenses into tiny liquid droplets
  (and in hard cold some ice) and those droplets are what you see (NSTA Science and Children 2020: 'water vapor is
  invisible'; Library of Congress 2021: 'condense into tiny droplets of water that appear like a small, misty cloud';
  Farmers' Almanac; Science Notes).
- It is the same process that makes clouds and fog (NSTA: 'A cloud is essentially a whole lot of fog way up high';
  Farmers' Almanac; Mental Floss).
- No single temperature: it depends on humidity / dew point. You can see it at 45°F and at 10°F (KSL: 'You can see your
  breath at 45 degrees and you can see it at 10 degrees, it's all about dewpoint'; Farmers' Almanac citing the Library
  of Congress: commonly below about 45°F, 'Humidity matters too'). On a very dry day the moisture can evaporate so
  fast you don't see it (Spectrum News; Mental Floss: 'even if it's cold outside, you may not be able to see your breath
  at all').
Sources: NSTA Science and Children (2020), Library of Congress blog (2021), Spectrum News weather (2023), KSL,
Farmers' Almanac, Mental Floss, Science Notes.
Safety/brands: no brands, no real people, no movie references; family-friendly."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why can I see my breath when it's cold?", cap="Why can I SEE my breath when it's COLD?!", gap=1.45),
    dict(who=N, text="Your breath comes out warm, about thirty-seven Celsius, and full of invisible water vapour.",
         cap="Your breath comes out WARM, about 37°C (98.6°F)... full of INVISIBLE water vapour!", gap=0.1),
    dict(who=N, text="Cold air chills it fast, so the vapour clumps into millions of tiny water droplets.",
         cap="Cold air chills it FAST... so the vapour clumps into millions of TINY water droplets!", gap=0.1),
    dict(who=N, text="That puff is a real mini cloud! Clouds and fog are made the same way.",
         cap="That puff is a real MINI CLOUD! Clouds and fog are made the SAME way!", gap=0.1),
    dict(who=K_, text="So it only happens when it's freezing?", cap="So it only happens when it's FREEZING?", gap=0.08),
    dict(who=N, text="Nope! On a damp day you can see it at forty-five Fahrenheit. On a very dry day, maybe not at all!",
         cap="NOPE! On a DAMP day you can see it at 45°F (7°C). On a very DRY day... maybe NOT at all!", gap=0.1),
    dict(who=K_, text="Cloud maker or dragon? Comment below!", cap="CLOUD MAKER or DRAGON? Comment below!", gap=1.3),
]
META = dict(
    id='ep61_see_breath', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Why Can You SEE Your Breath in Winter? \U0001F300 #Swirlverse",
    description=("Why can you see your breath when it's cold? Your breath comes out warm, about 37°C (98.6°F), and full of "
                 "invisible water vapour. Cold air chills it fast, so the vapour condenses into millions of tiny water "
                 "droplets. That puff is a real mini cloud: clouds and fog form the same way. ☁️\n"
                 "It's not only about freezing: humidity (the dew point) decides it. On a damp day you can see your "
                 "breath at 45°F (7°C); on a very dry day you may not see it at all.\n"
                 "Cloud maker or dragon? Comment below \U0001F447\n\n"
                 "Sources: NSTA Science and Children, Library of Congress, Spectrum News weather, KSL, Farmers' Almanac, "
                 "Mental Floss.\n\n"
                 "#shorts #science #winter #weather #funfacts #swirlverse"),
    tags=['why can you see your breath', 'see your breath', 'breath in cold air', 'condensation', 'dew point',
          'winter science', 'why do you see your breath when its cold', 'clouds', 'weather science', 'science facts',
          'science shorts', 'why', 'winter', 'swirlverse', 'animation'],
    topic="why can you see your breath in winter / condensation (breath ~37 C / 98.6 F and full of water vapour - Spectrum News, Farmers' Almanac, Illinois Physics Van; vapour is invisible, cold air condenses it into tiny droplets you see - NSTA 2020, Library of Congress 2021, Science Notes; same process as clouds and fog - NSTA, Farmers' Almanac, Mental Floss; no single temperature, humidity/dew point decides: visible at 45 F on damp days, maybe not at all on dry days - KSL, Farmers' Almanac/LOC, Spectrum News, Mental Floss)",
    category='weather / atmosphere (condensation)',
    hook="K.punch YOU MAKE CLOUDS?! + EVEN AT 45°F?! + big droplet-filled breath cloud from a shocked Kiko at frame 0 -> snowy park: Kiko asks, real breath puffs on every line -> Kiko close-up: dotted invisible vapour stream + 37°C (98.6°F) warm thermometer -> MICRO ZOOM magnifier: fast vapour dots cool (bar red->blue) and clump into droplets -> Kiko's puff rises and grows into a fluffy cloud next to sky clouds and fog -> Kiko close-up ONLY WHEN FREEZING? -> SAME 45°F split: DAMP day big puff vs DRY day nothing -> punch frame rebuilt with TEAM CLOUD / TEAM DRAGON chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []

CLOUD, CLOUD_S = '#ffffff', '#d6e6f5'
DROP_C = '#7fd0ff'
VAP_C = '#ffb36b'
COLD_C = '#4fb6ff'

# ------------------------------------------------------------------ sound: soft breath whoosh
def breath_sfx(d=0.8):
    t = np.arange(int(d*S.SR))/S.SR
    n = S.filt(S.noise(d, 41), 'bandpass', [400, 3000])
    env = np.minimum(1, t/0.12)*np.exp(-np.maximum(0, t - 0.15)*4.0)
    return S.norm(n*env, 0.6)

# ------------------------------------------------------------------ props
def puff(T, t, x, y, r, a=1.0, seed=0, drops=True):
    """a soft breath / cloud puff: overlapping round blobs; tiny droplets sparkle inside"""
    if r < 4 or a <= 0.02: return
    rng = np.random.default_rng(seed)
    blobs = [(0, 0, 1.0)] + [(rng.uniform(-0.8, 0.8), rng.uniform(-0.45, 0.35), rng.uniform(0.55, 0.8)) for _ in range(5)]
    for (dx, dy, s) in blobs:
        T.shape(ellipse_pts(x + dx*r, y + dy*r, r*s, r*s*0.85, 28), CLOUD, shadow=CLOUD_S, shade_dir=(0.6, 1), shade_w=0.3,
                lw=5, alpha=a)
    if drops:
        for i in range(int(10 + r/8)):
            ang = rng.uniform(0, 6.283); rr = rng.uniform(0, 0.9)*r
            T.dot(x + rr*math.cos(ang) + 4*math.sin(t*3 + i), y + 0.7*rr*math.sin(ang), max(3, r*0.035), DROP_C)

def breath_stream(T, t, mx, my, dirx, k=1.0, length=420, rise=160, seed=0, a=1.0):
    """a chain of growing puffs from the mouth (mx, my) drifting in dirx and rising"""
    n = 5
    for i in range(n):
        f = (i + 1)/n
        if f > k: break
        px = mx + dirx*length*f; py = my - rise*f*f - 10*math.sin(t*2 + i)
        puff(T, t, px, py, 20 + 70*f, a*(1.0 - 0.25*f), seed + i)

def winter_park(T, t, damp=0.0, night=0.0):
    sky = mixc(mixc('#8fd0ff', '#b9c6d3', damp), '#1b2350', night)
    T.flat(rect(-2000, -2000, 6000, 6000), sky)
    T.shape(ellipse_pts(200, 1500, 700, 260), '#e9f4fb', lw=7)              # snowy hills
    T.shape(ellipse_pts(900, 1520, 650, 230), '#f2f9ff', lw=7)
    for (tx, h) in ((90, 420), (1000, 380)):                               # bare trees
        T.stroke([(tx, 1420), (tx, 1420 - h)], lw=22, col='#6b4a3a')
        T.stroke([(tx, 1420 - h*0.6), (tx - 90, 1420 - h*0.9)], lw=12, col='#6b4a3a')
        T.stroke([(tx, 1420 - h*0.7), (tx + 80, 1420 - h*1.0)], lw=12, col='#6b4a3a')
    T.shape(rect(-2000, 1450, 6000, 1500), '#f7fcff', shadow='#d5e9f5', lw=8)    # snowy ground
    for i in range(24):
        sx = (i*173 + t*25*(1 + i % 3)) % 1300 - 100
        sy = (i*311 + t*110*(1 + i % 2)) % 1500 + 100
        T.dot(sx, sy, 6 + (i % 3)*3, '#ffffff')
    if damp > 0:
        for i in range(4):
            T.shape(ellipse_pts(100 + i*300 + 20*math.sin(t*0.5 + i), 1380, 260, 60, 24), '#ffffff', lw=0, line=False,
                    alpha=0.35*damp)

def mouth_of(x, y, s, face):
    """Kiko's mouth in world coords (head HY=-520, mouth at HY+100)"""
    return x + 5*s*face + 60*s*face, y - 420*s

def thermo(T, x, y, h, level, col):
    T.shape(rect(x - 30, y - h, 60, h), '#ffffff', lw=7)
    T.shape(ellipse_pts(x, y + 26, 54, 54), col, lw=7)
    T.flat(rect(x - 15, y - h*level, 30, h*level + 18), col)
    for i in range(6):
        T.stroke([(x + 30, y - h*i/6 - 10), (x + 52, y - h*i/6 - 10)], lw=5)

PUNCH_BG = ('#8fe3ff', '#1b3a7a')
PUNCH_KIKO = pose('shock', 'hands_head', face=-1, o=0.9, look=(-0.6, -0.4))

def breath_hero(T, t, x, y, k):
    """punch hero: a huge droplet-filled breath cloud billowing out of Kiko's mouth (Kiko is drawn at 760,1900 s=1)"""
    mx, my = mouth_of(760, 1900, 1.0, -1)
    for i, (px, py, r) in enumerate(((mx - 90, my - 10, 50), (mx - 200, my - 70, 85), (mx - 330, my - 190, 125))):
        puff(T, t, px, py, r*k, 0.95, 10 + i)
    puff(T, t, 450, 900, 240*k, 1.0, 3)
    for i in range(14):                                   # sparkling droplets around the big cloud
        a = i*0.45 + t*0.6
        T.dot(450 + 290*math.cos(a), 900 + 185*math.sin(a), 9, DROP_C)
    label(T.c, 'MINI CLOUD!', 450, 920, 66, COLD_C, 0.04, 1.0, FONT, 10)

# ------------------------------------------------------------------ shots
def sh_park(K, T, t, u):
    """snowy park two-shot; Kiko asks and a real puff of breath comes out with his words"""
    T.cx, T.cy, T.z = 540, 1000, 1.05 + 0.02*u
    winter_park(T, t)
    K.nova(T, t, **pose('happy', 'rest', look=(-0.6, 0)))
    K.kiko(T, t, **pose('confused', 'point', look=(0.5, -0.3)))
    mx, my = mouth_of(K.KIKO_X, FEET, 0.92, 1)
    for j, p0 in enumerate((0.15, 1.1, 2.0)):
        k = clamp((u - p0)/0.9)
        if 0 < k:
            breath_stream(T, t, mx, my, 1, k=k, length=300, rise=150, seed=20 + j*5, a=1 - ease((u - p0 - 0.9)/0.6))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SEE YOUR BREATH?!', 540, 330, 104, '#ffffff', -0.04, back((u - 0.1)/0.25, 1.6))

def sh_warm(K, T, t, u):
    """Kiko close-up breathing out: a dotted, see-through stream of invisible vapour + a warm 37°C thermometer"""
    T.cx, T.cy, T.z = K.KIKO_X + 230, 1180, 1.65 + 0.04*u
    winter_park(T, t)
    K.kiko(T, t, **pose('neutral', 'rest', o=0.5, look=(0.8, 0)))
    mx, my = mouth_of(K.KIKO_X, FEET, 0.92, 1)
    rng = np.random.default_rng(4)
    for i in range(36):                                   # invisible vapour: faint fast dots
        ph = (u*1.4 + rng.random()) % 1.0
        vx = mx - 40 + 260*ph; vy = my + rng.uniform(-40, 40)*(0.4 + ph) - 40*ph
        T.dot(vx, vy, 5, VAP_C)
    T.cx, T.cy, T.z = 540, 960, 1.0
    T2 = T; T2.cx, T2.cy, T2.z = 540, 960, 1.0
    thermo(T2, 900, 1350, 520, 0.85, '#ff5a5a')
    label(T.c, 'WARM!', 880, 640, 100, '#ff5a5a', 0.04, back((u - 0.1)/0.25, 1.6))
    label(T.c, '37°C', 700, 330, 150, '#ffffff', -0.03, back((u - 0.4)/0.25, 1.6))
    label(T.c, '(98.6°F)', 700, 470, 70, '#ffd43b', 0, back((u - 0.6)/0.25, 1.5), FONT, 10)
    label(T.c, 'INVISIBLE VAPOUR', 500, 1500, 72, VAP_C, 0, back((u - 1.6)/0.3, 1.5))

def sh_micro(K, T, t, u):
    """MICRO ZOOM: a magnifier over the breath. Fast warm vapour dots slow down as the bar goes cold and clump into
    droplets that grow and turn visible."""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    board(T, t, '#14284a', '#1f3a63')
    k = ease((u - 0.3)/2.4)                               # cooling progress
    cx, cy, R = 540, 1020, 380
    T.shape(ellipse_pts(cx, cy, R + 30, R + 30, 64), '#c9a46a', lw=10)
    T.shape(ellipse_pts(cx, cy, R, R, 64), mixc('#3a2340', '#1c3c66', k), lw=8)
    T.stroke([(cx + 0.72*(R + 30), cy + 0.72*(R + 30)), (cx + R + 230, cy + R + 200)], lw=46, col='#6b4a3a')
    rng = np.random.default_rng(8)
    centers = [(cx + 200*math.cos(a), cy + 200*math.sin(a)) for a in np.linspace(0, 6.283, 6, endpoint=False)] + [(cx, cy)]
    for i in range(70):
        ox, oy = rng.uniform(-R*0.8, R*0.8), rng.uniform(-R*0.8, R*0.8)
        if ox*ox + oy*oy > (R*0.85)**2: continue
        sp = 1 - 0.85*k
        jx = 40*math.sin(t*9*sp + i*1.7)*sp; jy = 40*math.cos(t*8*sp + i*2.3)*sp
        ccx, ccy = centers[i % 7]
        px = (cx + ox)*(1 - k) + (ccx + 30*math.cos(i))*k + jx
        py = (cy + oy)*(1 - k) + (ccy + 30*math.sin(i))*k + jy
        T.dot(px, py, 7, mixc(VAP_C, DROP_C, k))
    if k > 0.6:
        g = ease((k - 0.6)/0.4)
        for (ccx, ccy) in centers:
            T.shape(ellipse_pts(ccx, ccy, 62*g, 62*g, 28), DROP_C, shadow='#3a8fd8', lw=6, alpha=0.9)
            T.dot(ccx - 20*g, ccy - 22*g, 10*g, '#ffffff')
    # cooling bar
    T.shape(rect(120, 520, 840, 50), '#ffffff', lw=6)
    T.flat(rect(126, 526, 828*(1 - 0.85*k), 38), mixc('#ff5a5a', COLD_C, k))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'COLD AIR', 540, 300, 110, COLD_C, -0.03, back((u - 0.1)/0.25, 1.5))
    label(T.c, 'CLUMP!', 540, 440, 90, '#ffffff', 0.04, back((u - 1.6)/0.25, 1.6))
    label(T.c, 'TINY DROPLETS!', 540, 1550, 90, DROP_C, 0, back((u - 2.3)/0.3, 1.5))

def sh_cloud(K, T, t, u):
    """Kiko breathes one big puff; it rises and grows into a fluffy cloud that joins the sky clouds; fog on the hills"""
    T.cx, T.cy, T.z = 540, 1000 - 60*ease(u/2.5), 1.05
    winter_park(T, t, damp=0.6)
    K.kiko(T, t, **pose('excited', 'arms_up', o=0.7 if u < 0.8 else 0.1, look=(0.6, -0.8)))
    K.nova(T, t, **pose('proud', 'point', look=(-0.6, -0.5)))
    for i, (sx, sy, r) in enumerate(((180, 360, 120), (860, 300, 150))):
        puff(T, t, sx + 15*math.sin(t*0.4 + i), sy, r, 1.0, 40 + i, drops=False)
    mx, my = mouth_of(K.KIKO_X, FEET, 0.92, 1)
    f = ease(u/2.4)
    px = mx + 60 + 280*f; py = my - 40 - 700*f
    puff(T, t, px, py, 50 + 120*f, 1.0, 7)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'MINI CLOUD!', 540, 640, 120, '#ffffff', -0.04, back((u - 0.5)/0.25, 1.6))
    label(T.c, '= CLOUDS + FOG', 540, 780, 84, '#ffd43b', 0.03, back((u - 1.5)/0.3, 1.5))

def sh_freezing(K, T, t, u):
    """Kiko close-up: 'ONLY WHEN FREEZING?' with a little shiver and a small puff"""
    T.cx, T.cy, T.z = K.KIKO_X + 30, 1090, 2.0 + 0.05*u
    winter_park(T, t)
    K.kiko(T, t, **pose('confused', 'finger_up', look=(0.3, -0.5), jit=jitter(t, 3)))
    mx, my = mouth_of(K.KIKO_X, FEET, 0.92, 1)
    puff(T, t, mx + 70 + 40*u, my - 20 - 30*u, 26 + 10*u, 0.9, 61)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ONLY BELOW', 650, 330, 110, '#ffffff', 0.04, back((u - 0.1)/0.25, 1.6))
    label(T.c, 'FREEZING?', 650, 470, 120, COLD_C, -0.03, back((u - 0.3)/0.25, 1.6))

def half(K, T, t, u, x0, damp):
    """one side of the split: same 45°F, a damp misty day (big puff) or a dry crisp day (breath vanishes)"""
    c = T.c; c.save(); c.rectangle(x0, 0, 540, 1920); c.clip()
    kw = 300; z = 1.2; sx = x0 + 150
    T.cx, T.cy, T.z = kw - (sx - 540)/z, 1060, z
    winter_park(T, t, damp=1.0 if damp else 0.0)
    K.kiko(T, t, **pose('happy' if damp else 'confused', 'rest', x=kw, y=FEET, s=0.92, face=1, o=0.6, look=(0.7, -0.2)))
    mx, my = mouth_of(kw, FEET, 0.92, 1)
    ph = (u % 1.6)/1.6
    if damp:
        breath_stream(T, t, mx, my, 1, k=min(1.0, 0.6 + ph), length=170, rise=230, seed=70)
        puff(T, t, mx + 150 + 20*math.sin(t), my - 330 - 40*ph, 95 + 15*ph, 1.0, 72)
    else:
        puff(T, t, mx + 40 + 60*ph, my - 20, 22, 0.6*(1 - ph)*(ph < 0.35), 71, drops=False)
    c.restore()

def sh_split(K, T, t, u):
    """SAME 45°F (7°C): left DAMP day, big cloud of breath; right DRY day, barely anything"""
    half(K, T, t, u, 0, True)
    half(K, T, t, u, 540, False)
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.c.set_source_rgb(0.1, 0.1, 0.15); T.c.rectangle(533, 0, 14, 1920); T.c.fill()
    label(T.c, '45°F', 540, 280, 150, '#ffffff', 0, 1.0 + 0.03*math.sin(u*5))
    label(T.c, '(7°C)', 540, 410, 70, '#ffd43b', 0, 1.0, FONT, 10)
    label(T.c, 'DAMP', 270, 560, 100, '#ffffff', -0.04, back((u - 0.3)/0.25, 1.6))
    label(T.c, 'DRY', 810, 560, 100, '#ff8a1f', 0.04, back((u - 1.6)/0.25, 1.6))
    label(T.c, 'SEE IT!', 270, 1520, 80, COLD_C, 0, back((u - 0.9)/0.3, 1.5))
    label(T.c, 'GONE?!', 810, 1520, 80, '#ff8a1f', 0, back((u - 2.4)/0.3, 1.5))

def sh_temp(K, T, t, u):
    """first half of line 5: thermometer only drops to 45°F, still well above freezing, and the breath shows"""
    T.cx, T.cy, T.z = 540, 1000, 1.05 + 0.02*u
    winter_park(T, t, damp=0.7)
    K.kiko(T, t, **pose('excited', 'point', look=(0.7, -0.4)))
    mx, my = mouth_of(K.KIKO_X, FEET, 0.92, 1)
    breath_stream(T, t, mx, my, 1, k=clamp(u/0.9), length=300, rise=160, seed=80)
    thermo(T, 860, 1150, 560, 0.62 - 0.12*ease(u/1.2), '#ff8a1f')
    T.stroke([(800, 1150 - 560*0.3), (920, 1150 - 560*0.3)], lw=6, col=COLD_C)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'NOPE!', 420, 330, 140, '#ff4fa3', -0.05, back((u - 0.05)/0.25, 1.7))
    label(T.c, 'NOT FREEZING!', 420, 500, 84, '#ffffff', 0.03, back((u - 0.5)/0.3, 1.5))
    label(T.c, 'FREEZING', 975, 945, 40, COLD_C, 0, 1.0, FONT, 8)

def shots(K):
    K.punch(0.0, 'YOU MAKE CLOUDS?!', sub='EVEN AT 45°F?!', hero=breath_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t_park = 1.3
    K.custom(t_park, sh_park, sfx='swoop')
    K.custom(K.L(1), sh_warm, sfx='pop')
    K.custom(K.L(2), sh_micro, sfx='swoop')
    K.custom(K.L(3), sh_cloud, sfx='swoop')
    K.custom(K.L(4), sh_freezing, sfx='pop')
    K.custom(K.L(5), sh_temp, sfx='swoop')
    t_split = K.at(5, 0.42)
    K.custom(t_split, sh_split, sfx='pop')
    # LOOP ending: rebuild the punch frame; ease back to its exact frame-0 state, poll chips bottom-left
    t_end = K.L(6)
    K.punch(t_end, 'YOU MAKE CLOUDS?!', sub='EVEN AT 45°F?!', hero=breath_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 270, 1380, 'TEAM CLOUD', '#3a8fd8', back((u - 0.6)/0.3, 1.6))
        poll_chip(T.c, 270, 1520, 'TEAM DRAGON', '#ff4f4f', back((u - 1.1)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.6, 'pop', 0.22), (t_end + 1.1, 'pop', 0.22)]
    b = breath_sfx()
    EXTRA_SFX[:] = [(t_park + 0.15, b, 0.3), (K.L(1) + 0.1, b, 0.25), (K.L(3) + 0.05, b, 0.3), (K.L(5) + 0.05, b, 0.25),
                    (t_split + 0.1, b, 0.2)]

def thumbnail(c, K):
    """'YOUR BREATH = A CLOUD?!' + big droplet cloud from a shocked Kiko (exactly what the video shows) + '45°F' sticker"""
    burst(c, W, H, 540, 1150, '#c8f3ff', '#1b3a7a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    mx, my = mouth_of(780, 1930, 1.05, -1)
    for i, (px, py, r) in enumerate(((mx - 100, my - 10, 55), (mx - 220, my - 80, 95))):
        puff(T, 0.3, px, py, r, 1.0, 10 + i)
    puff(T, 0.3, 360, 1000, 260, 1.0, 3)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=780, y=1930, s=1.05))
    big_text(c, 'YOUR BREATH', 540, 240, 140, hl=1, hl_col='#ffd43b', max_w=1010)
    big_text(c, '= A CLOUD?!', 540, 420, 140, max_w=1010)
    emoji_burst(c, 860, 700, 150, '45°F?!', '#ff4fa3', 0.12)
