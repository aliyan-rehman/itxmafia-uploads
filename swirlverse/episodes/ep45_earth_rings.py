# SPINE: an asteroid swings too close to Earth and gravity rips it apart, so its pieces spread into a ring that arches
# across our sky, and 21 old craters lined up on the ancient equator hint that this really happened 466 million years ago.
"""EP45 - What If Earth Had RINGS? (Short, WHAT IF format with an 'it may have REALLY happened' twist)
Format: WHAT IF (no portal: the ring forms on screen), FORMATS.md §4d seed 'What if Earth had rings'.
Mandatory K.punch frame-0 hook ('EARTH RINGS?!' / 'IT MAY BE REAL!' + ringed Earth + shocked Kiko, all visible at 0.0 s)
and a seamless loop (last frame = frame 0).
Topic family: space / Earth's past (deep time). Yesterday's last Short was animals / winter biology (penguin feet), so this
is a different family.
Experiment (one variable): the frame-0 SUB-TEASE promises a twist ('IT MAY BE REAL!') that is only paid off near the end
(~s20), to test whether a promised twist holds viewers through the middle (retention 31-71%).
Gate score: curiosity 5 (rings in OUR sky?), relatable 3, visual 5 (giant ring arch over the park, asteroid ripped into a
ring), fact certainty 4 (Monash/EPSL 2024 peer-reviewed, stated as 'scientists think'; ring look from Live Science/Space.com),
freshness 3 (many 'Earth with rings' videos; our angle = it may have REALLY happened + crater clue + loop) = 20/25.
Facts (checked, 2+ sources each):
- Possible ring ~466 million years ago (Ordovician), from an asteroid that passed within Earth's Roche limit and broke apart
  from tidal forces: Monash University news 2024 (Tomkins et al., Earth and Planetary Science Letters, 2024);
  Smithsonian Magazine 2024; EarthSky / Eos. Stated as a HYPOTHESIS ('scientists think', 'may have'); Lund's Schmitz says data
  not yet sufficient (Smithsonian), so the script says 'scientists think' and 'maybe'.
- 21 impact craters from that time all lie within 30 degrees of the equator of the time, though only ~30% of suitable land
  was there: Monash 2024; Smithsonian 2024.
- Ring shadow might have cooled Earth (Hirnantian icehouse): Monash 2024 ('speculate'), Smithsonian. A ring's shadow could
  make winters colder: Live Science / Space.com 'What if Earth had rings?' (Caleb Scharf; hedged). Script says 'could'.
- Seen from mid-latitudes a ring would be a giant arch across the sky that never rises or sets, visible day and night;
  from the equator a thin line: Live Science / Space.com (Ron Miller illustrations, Scharf).
Sources: Monash University (2024), Smithsonian Magazine (2024), Live Science / Space.com 'What if Earth had rings?'.
No real people, no brands. Generic cartoon Earth (our own drawing)."""
import math
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What if Earth had rings, like Saturn?", cap="What if EARTH had RINGS... like Saturn?", gap=0.1),
    dict(who=N, text="Look up! A giant glowing arch across the sky, day and night.",
         cap="LOOK UP! A giant glowing ARCH across the sky... DAY and NIGHT!", gap=0.12),
    dict(who=N, text="It starts when an asteroid comes too close, and Earth's gravity rips it apart!",
         cap="It starts when an ASTEROID comes too close... and Earth's gravity RIPS it apart!", gap=0.1),
    dict(who=N, text="The pieces spread into a ring. And its shadow could make winters colder.",
         cap="The pieces SPREAD into a RING. And its SHADOW could make winters COLDER!", gap=0.12),
    dict(who=K_, text="Too bad it's just a what if.", cap="Too bad it's just a WHAT IF...", gap=0.1),
    dict(who=N, text="Maybe not! Twenty one old craters line up on the old equator. Scientists think Earth had a ring, 466 million years ago!",
         cap="Maybe NOT! 21 old CRATERS line up on the old EQUATOR. Scientists think Earth HAD a ring... 466 MILLION years ago!", gap=0.12),
    dict(who=K_, text="Rings or no rings? Comment below, and send this to a space fan!",
         cap="RINGS or NO RINGS? Comment below... and send this to a SPACE FAN!", gap=1.3),
]
META = dict(
    id='ep45_earth_rings', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="What If Earth Had RINGS? \U0001F300 #Swirlverse",
    description=("What if Earth had rings like Saturn? \U0001FA90 From most of the world you'd see a giant glowing arch "
                 "across the sky, day and night.\n"
                 "A ring could start when an asteroid comes too close and Earth's gravity tears it apart. The pieces "
                 "spread into a ring, and its shadow could even make winters colder.\n"
                 "The twist: it may have really happened! 21 impact craters from about 466 million years ago all sit "
                 "close to the equator of that time, so scientists at Monash University think Earth may have had a ring "
                 "back then (Earth and Planetary Science Letters, 2024). It's still a hypothesis, and other scientists "
                 "say more evidence is needed.\n"
                 "Team RINGS or team NO RINGS? Comment below \U0001F447\n\n"
                 "Sources: Monash University (2024), Smithsonian Magazine, Live Science / Space.com.\n\n"
                 "#shorts #science #space #whatif #earth #swirlverse"),
    tags=['what if earth had rings', 'earth rings', 'did earth have rings', 'earth ring 466 million years ago',
          'earth with rings like saturn', 'saturn rings', 'space facts', 'what if', 'space shorts', 'planet facts',
          'science facts', 'science shorts', 'roche limit', 'swirlverse', 'animation'],
    topic="what if earth had rings / earth ring hypothesis (arch across the sky day and night from mid-latitudes - Live Science/Space.com; asteroid inside the Roche limit torn apart into a ring; ring shadow could cool winters; Monash/EPSL 2024 Tomkins et al.: 21 craters ~466 million years ago all within 30 deg of the ancient equator suggest a ring; hypothesis, not certain)",
    category='space / Earth history (deep time)',
    hook="K.punch EARTH RINGS?! / IT MAY BE REAL! + ringed Earth + shocked Kiko at frame 0 -> park: Kiko + Nova look up at a giant ring ARCH across the sky (~1.3 s) -> space: an asteroid swings in, TOO CLOSE!, cracks and is RIPPED APART, the pieces smear into a ring around Earth -> ring shadow band on the globe: COLDER WINTERS? -> Kiko: just a what if -> ancient Earth: 21 crater dots pop in a band on the old equator, 21 CRATERS, then the ring fades in: 466 MILLION YEARS AGO (SCIENTISTS THINK) -> punch frame rebuilt with RINGS! / NO RINGS! chips (loop=True)",
)
DROPS = []

SEA, SEA_SH, LAND, LAND_SH = '#3d7bfd', '#2a56c0', '#47c2a0', '#2f9a80'
OLD_LAND, OLD_LAND_SH = '#c9a46a', '#9a7a48'
RING = ['#f3e3b8', '#d9c08a', '#efd9a6', '#b89a66']
ROCK, ROCK_SH = '#9b8f84', '#6d6259'
BLOBS = [(0.0, -0.35, 0.75, 0.55), (0.9, 0.15, 0.65, 0.75), (1.9, -0.2, 0.85, 0.6), (2.8, 0.35, 0.55, 0.45),
         (3.7, -0.4, 0.6, 0.4), (4.6, 0.15, 0.8, 0.7), (5.5, -0.05, 0.55, 0.55)]
OLD_BLOBS = [(0.3, 0.5, 0.8, 0.4), (1.3, -0.45, 0.6, 0.35), (2.2, 0.1, 0.5, 0.35), (4.0, -0.3, 0.4, 0.3)]

# ------------------------------------------------------------------ props
def space_bg(T, seed=5, n=110):
    T.flat(rect(-1500, -1500, 4100, 5000), '#120a2e')
    rng = np.random.default_rng(seed)
    for i in range(n): T.dot(rng.uniform(-200, 1280), rng.uniform(-200, 2120), rng.uniform(1.5, 4), '#ffffff')

def globe(T, x, y, r, rot, old=False, shadow_band=0.0):
    T.glow(x, y, r, '#9fd0ff', rings=((1.2, 0.10), (1.09, 0.15)))
    T.shape(ellipse_pts(x, y, r, r, 56), SEA, shadow=SEA_SH, shade_dir=(1, 0.4), shade_w=0.28, lw=max(4, r*0.03))
    for lon, lat, w, h in (OLD_BLOBS if old else BLOBS):
        a = lon + rot; ca, sa = math.cos(a), math.sin(a)
        if ca < 0.18: continue
        bx = x + r*0.82*sa*math.sqrt(max(0, 1 - lat*lat)); by = y + r*lat*0.9
        T.shape(ellipse_pts(bx, by, r*w*0.5*ca, r*h*0.5, 24), OLD_LAND if old else LAND, shadow=OLD_LAND_SH if old else LAND_SH,
                shade_dir=(1, 0.4), shade_w=0.3, lw=max(3, r*0.022))
    T.shape(ellipse_pts(x, y - r*0.90, r*0.36, r*0.10, 24), '#ffffff', lw=max(3, r*0.02))
    T.shape(ellipse_pts(x, y + r*0.91, r*0.32, r*0.08, 24), '#ffffff', lw=max(3, r*0.02))
    if shadow_band > 0:
        # ring shadow: a dark band across the winter (upper) half of the globe
        pts = [(x + r*0.99*math.cos(q), y + r*0.99*math.sin(q)) for q in np.linspace(math.pi*1.06, math.pi*1.94, 30)]
        pts += [(x + r*0.9*math.cos(q), y - r*0.30 + r*0.12*math.sin(q)) for q in np.linspace(0, math.pi, 30)]
        T.flat(pts, '#05030f', alpha=0.78*shadow_band)

def ring_arc(T, x, y, a, tilt, part, k=1.0, flat=0.22, seed=0):
    """part 'back' = far half (drawn before the globe), 'front' = near half (after). k 0..1 = how much ring has formed"""
    th = np.linspace(math.pi, 2*math.pi, 60) if part == 'back' else np.linspace(0, math.pi, 60)
    cf, sf = math.cos(tilt), math.sin(tilt)
    for j, (da, col, lw) in enumerate(((1.00, RING[3], 34), (0.93, RING[0], 30), (0.84, RING[1], 26), (0.76, RING[2], 18))):
        A, B = a*da, a*da*flat
        pts = [(x + A*math.cos(q)*cf - B*math.sin(q)*sf, y + A*math.cos(q)*sf + B*math.sin(q)*cf) for q in th]
        T.stroke(pts, lw=lw*max(0.3, a/420), col=col, alpha=k*(0.95 if part == 'front' else 0.75))

def ringed_earth(T, t, x, y, r, k=1.0, tilt=-0.32, rot=None, old=False, shadow_band=0.0):
    rot = t*0.25 if rot is None else rot
    if k > 0: ring_arc(T, x, y, r*1.9, tilt, 'back', k)
    globe(T, x, y, r, rot, old, shadow_band)
    if k > 0: ring_arc(T, x, y, r*1.9, tilt, 'front', k)

def asteroid(T, x, y, r, crack=0.0):
    T.shape([(x + r*math.cos(a)*(1 + 0.18*math.sin(a*3 + 1)), y + r*math.sin(a)*(0.8 + 0.12*math.cos(a*5)))
             for a in np.linspace(0, 2*math.pi, 26)[:-1]], ROCK, shadow=ROCK_SH, shade_dir=(1, 0.4), shade_w=0.35, lw=6)
    for dx, dy, cr in ((-0.3, -0.2, 0.2), (0.3, 0.15, 0.15)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, cr*r, cr*r*0.8, 14), ROCK_SH, lw=3)
    if crack > 0:
        T.stroke([(x - r*0.9*crack, y - r*0.2), (x - r*0.2, y + r*0.1), (x + r*0.3, y - r*0.15), (x + r*0.9*crack, y + r*0.2)],
                 lw=9, col='#ffe066')

def ring_sky(T, t, k=1.0, night=0.0):
    """ground view from mid-latitudes: twilight sky with a giant ring arch from horizon to horizon"""
    top = mixc('#3a2a8c', '#0e0a2a', night); bot = mixc('#ff9fb8', '#3a2a6c', night)
    for i, col in enumerate(bands(top, bot)):
        T.flat(rect(-1500, -1500 + i*480, 4200, 500), col)
    rng = np.random.default_rng(9)
    for i in range(60): T.dot(rng.uniform(-200, 1300), rng.uniform(-300, 900), rng.uniform(1.5, 3.5), '#ffffff')
    T.glow(540, 1200, 820, '#ffe6b0', rings=((1.0, 0.05*k), (0.8, 0.07*k)))
    for da, col, lw in ((0, RING[3], 70), (-55, RING[0], 60), (-105, RING[1], 46), (-140, RING[2], 30)):
        R = 860 + da
        pts = [(540 + R*math.cos(q)*1.15, 1220 - R*math.sin(q)) for q in np.linspace(0.02, math.pi - 0.02, 70)]
        T.stroke(pts, lw=lw, col=col, alpha=0.95*k)
    # hills + ground
    T.shape([(-1500, 1180)] + [(x, 1150 - 50*math.sin(x/170)) for x in range(-1500, 2600, 40)] + [(2580, 1500), (-1500, 1500)], '#3c7a63', lw=6)
    T.shape([(-1500, 1330), (2580, 1310), (2580, 3600), (-1500, 3600)], '#4fae6a', lw=7)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#3a2a8c', '#0b0624')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.5, -0.4))

def earth_hero(T, t, x, y, k):
    space_bg(T, 3, 50)
    ringed_earth(T, t, 420, 1060, 230*k, 1.0, rot=0.6 + t*0.25)

def sh_sky(K, T, t, u):
    """park at dusk: Kiko and Nova look up at a ring arch over the whole sky"""
    T.cx, T.cy, T.z = 540, 1000 - 40*ease(u/2.5), 1.04 - 0.04*ease(u/2.5)
    ring_sky(T, t, 1.0, 0.35*ease(u/3.0))
    K.kiko(T, t, **pose('shock', 'arms_up', x=300, y=1760, s=0.72, face=1, look=(0.2, -1.0)))
    K.nova(T, t, **pose('excited', 'point', x=790, y=1760, s=0.72, face=-1, look=(-0.2, -1.0)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'LOOK UP!', 540, 640, 130, '#ffffff', -0.04, back(u/0.25, 1.6))
    label(T.c, 'DAY AND NIGHT', 540, 800, 84, '#ffd43b', 0.03, back((u - 1.4)/0.3, 1.6))

def sh_rip(K, T, t, u):
    """space: an asteroid swings in close, cracks, is ripped into pieces that smear into a ring around Earth"""
    d = K.E(3) - K.L(2)
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.04*u/d
    space_bg(T, 5)
    ex, ey, er = 540, 1080, 250
    f_in = ease(u/1.6)                         # asteroid flies in
    f_rip = clamp((u - 2.0)/1.6)               # rip apart
    f_ring = clamp((u - 3.4)/2.4)              # pieces spread round
    ring_k = ease((u - 4.2)/1.5)
    if ring_k > 0: ring_arc(T, ex, ey, er*1.9, -0.32, 'back', ring_k)
    globe(T, ex, ey, er, 0.4 + t*0.25)
    if ring_k > 0: ring_arc(T, ex, ey, er*1.9, -0.32, 'front', ring_k)
    ax = 1150 - 520*f_in; ay = 520 + 260*f_in
    if f_rip <= 0:
        asteroid(T, ax, ay, 90, crack=ease((u - 1.4)/0.6))
    else:
        cf, sf = math.cos(-0.32), math.sin(-0.32)
        n = 30
        for i in range(n):
            q0 = -0.9 + (i - n/2)*0.012*(1 + 6*f_rip)
            q = q0 + f_ring*(i/n)*2*math.pi*1.3 + f_ring*t*0.4
            A, B = er*1.9*(0.8 + 0.2*((i*37) % 10)/10), er*1.9*0.22
            px = ex + A*math.cos(q)*cf - B*math.sin(q)*sf; py = ey + A*math.cos(q)*sf + B*math.sin(q)*cf
            sx, sy = ax + (i - n/2)*6, ay + ((i*13) % 7 - 3)*8
            m = ease(min(1, f_rip*1.2))
            T.dot(sx + (px - sx)*m, sy + (py - sy)*m, 9 + 5*math.sin(i*1.7)*(1 - ring_k*0.6), ROCK)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'TOO CLOSE!', 540, 260, 130, '#ff8a3c', -0.04, back((u - 0.3)/0.3, 1.6) if u < 2.0 else 0)
    label(T.c, 'RIPPED APART!', 540, 260, 120, '#ff4f3a', 0.03, back((u - 2.0)/0.25, 1.7) if 2.0 <= u < 4.0 else 0)
    label(T.c, 'NEW RING!', 540, 260, 140, '#ffd43b', -0.03, back((u - 4.0)/0.3, 1.7) if u >= 4.0 else 0)
    if u > 0.6: label(T.c, "EARTH'S GRAVITY", 540, 1540, 74, '#ffffff', 0, back((u - 0.6)/0.3, 1.5))

def sh_shadow(K, T, t, u):
    """ringed Earth lit from the left; the ring throws a dark band on the winter half: COLDER WINTERS?"""
    T.cx, T.cy, T.z = 560, 1020, 1.08 + 0.05*u
    space_bg(T, 7)
    T.glow(90, 560, 90, '#ffe8a0', rings=((1.8, 0.14), (1.4, 0.22)))
    T.shape(ellipse_pts(90, 560, 90, 90, 32), '#ffd43b', lw=6)
    ringed_earth(T, t, 560, 1060, 270, 1.0, shadow_band=ease((u - 0.3)/0.6))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'RING SHADOW', 540, 270, 120, '#9fd0ff', -0.03, back((u - 0.1)/0.3, 1.6))
    label(T.c, 'COLDER WINTERS?', 540, 1540, 96, '#ffffff', 0.03, back((u - 0.7)/0.3, 1.6))

def sh_kiko(K, T, t, u):
    """Kiko close-up under the ring sky, a bit sad: just a what if"""
    T.cx, T.cy, T.z = 330, 1180, 1.25 + 0.04*u
    ring_sky(T, t, 1.0, 0.45)
    K.kiko(T, t, **pose('sad', 'shrug', x=300, y=1720, s=0.85, face=1, look=(0.4, -0.3)))
    T.cx, T.cy, T.z = 540, 960, 1.0

def sh_craters(K, T, t, u):
    """ancient Earth: 21 crater dots pop one by one along a band on the old equator, then the ring fades in: 466 MILLION"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.04*u
    space_bg(T, 11)
    ex, ey, er = 540, 1080, 300
    rk = ease((u - 3.6)/1.2)
    if rk > 0: ring_arc(T, ex, ey, er*1.9, -0.05, 'back', rk)
    globe(T, ex, ey, er, 0.2, old=True)
    T.stroke([(ex - er*0.98, ey), (ex + er*0.98, ey)], lw=8, col='#ffd43b', alpha=ease((u - 0.1)/0.4))
    pop_t = 0.4; n = 21
    for i in range(n):
        tt = pop_t + i*0.11
        if u < tt: continue
        a = -1.2 + 2.4*((i*0.618) % 1.0)
        cx = ex + er*0.85*math.sin(a); cy = ey + er*(0.30*math.sin(i*2.3))
        s = back((u - tt)/0.2, 1.8)
        T.shape(ellipse_pts(cx, cy, 24*s, 18*s, 14), '#3a2418', shadow='#1a0e08', lw=6)
        T.stroke(ellipse_pts(cx, cy, 30*s, 23*s, 14) + [ellipse_pts(cx, cy, 30*s, 23*s, 14)[0]], lw=6, col='#ff8a3c')
    if rk > 0: ring_arc(T, ex, ey, er*1.9, -0.05, 'front', rk)
    T.cx, T.cy, T.z = 540, 960, 1.0
    cnt = min(21, int(max(0, (u - pop_t)/0.11) + 1)) if u >= pop_t else 0
    if u < 3.6:
        label(T.c, '%d CRATERS' % cnt, 540, 260, 130, '#ffffff', -0.03, back((u - 0.4)/0.25, 1.6) if cnt else 0)
        label(T.c, 'ON THE OLD EQUATOR', 540, 1540, 74, '#ffd43b', 0.02, back((u - 1.2)/0.3, 1.6))
    else:
        label(T.c, '466 MILLION', 540, 250, 130, '#ffd43b', -0.03, back((u - 3.6)/0.3, 1.7))
        label(T.c, 'YEARS AGO', 540, 390, 100, '#ffffff', 0.03, back((u - 3.8)/0.3, 1.6))
        label(T.c, 'SCIENTISTS THINK', 540, 1540, 74, '#9fd0ff', 0.02, back((u - 4.3)/0.3, 1.6))

def shots(K):
    K.punch(0.0, 'EARTH RINGS?!', sub='IT MAY BE REAL!', hero=earth_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_sky, sfx='swoop')
    K.custom(K.L(2), sh_rip, sfx='whistle_down')
    K.sfx += [(K.L(2) + 2.0, 'pop2', 0.25), (K.L(2) + 4.0, 'chime', 0.2)]
    K.custom(K.L(3) + 2.0, sh_shadow, sfx='swoop')
    K.custom(K.L(4), sh_kiko, sfx='blip')
    K.custom(K.L(5), sh_craters, sfx='pop')
    K.sfx += [(K.L(5) + 3.6, 'chime', 0.22)]
    t_end = K.L(6)
    K.punch(t_end, 'EARTH RINGS?!', sub='IT MAY BE REAL!', hero=earth_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 300, 1400, 'RINGS!', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 300, 1540, 'NO RINGS!', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'EARTH RINGS?!' + big ringed Earth (shown in the video) + shocked Kiko + '466M YEARS AGO?' sticker"""
    burst(c, W, H, 540, 1150, '#3a2a8c', '#0b0624', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    ringed_earth(T, 0.3, 430, 1120, 260, 1.0, rot=0.6)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=1930, s=1.0, face=-1))
    big_text(c, 'EARTH', 540, 240, 190, max_w=1010)
    big_text(c, 'HAD RINGS?!', 540, 440, 170, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 270, 1640, 170, '466M YRS AGO?', '#ff7a1a', 0.12)
