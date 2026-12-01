"""EP27 - What if Earth spun BACKWARDS? (Short, WHAT IF format, built with shortkit)
Format: WHAT IF (portal) - first WHAT IF Short in a while (after 7 IS IT TRUE? / 4 WHY / 1 VS / 1 MIND HACK).
Topic family: Earth / climate (yesterday's Shorts: space/planets (Venus), senses/body (goosebumps), animals (bulls)).
Audience: FORMATS.md section 4c "what if earth spins backwards" (high priority, viewer search words); SHORT-C US prime-time slot,
US 48% of views so miles first, km second.
Gate score: curiosity 5 ("the Sahara turns GREEN?!"), relatable 4 (everyone knows sunrise, winters, deserts), visual 5 (desert
dunes turning green, globe arrow flipping, snowy Europe vs new deserts), fact certainty 4 (one peer-reviewed climate-model
study, reported by the institute + 2 major outlets; it is a model, so we say "tested on a supercomputer"), freshness 3
(common what-if; our angle is the real model result with the winners AND losers) = 21/25.
Facts (checked):
- Max Planck Institute for Meteorology ran a full Earth-system model (MPI-ESM) with Earth's spin reversed (Mikolajewicz et al.
  2018, "The climate of a retrograde rotating Earth", Earth System Dynamics 9, 1191-1215). Simulated ~7,000 years (Eos).
- Reversing the spin reverses the Sun's daily path (Sun rises in the west), the Coriolis effect, wind patterns and ocean gyres
  (MPI press release, Live Science, Eos).
- North Africa and the Middle East become cooler and wetter; the Sahara and Arabian Desert turn green (MPI, Eos: "the Sahara
  was gone", Live Science).
- Global desert area shrinks from ~16 to ~12 million sq mi (42 -> 31 million km2) (Live Science); Eos: 11 million km2 less
  desert. Said as "about 4 million square miles".
- New deserts: southern Brazil and Argentina (biggest deserts), southeastern US dries out (MPI, Live Science).
- Atlantic overturning moves to the Pacific; North Atlantic cools; significantly colder winters in (north)western Europe
  (MPI, Live Science, Eos).
- Today Earth spins eastward at ~1,040 mph (1,670 km/h) at the equator (Live Science; NASA gives the same figure).
Sources: Max Planck Institute for Meteorology (press release 2018-10-19), Live Science (2018), AGU Eos (2018-04-10),
Earth System Dynamics paper (doi:10.5194/esd-9-1191-2018).
No real people, no brands. Generic globe (simple blobs, no real map), dunes, house, cactus, clouds."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What if Earth spun backwards?", cap="What if Earth spun BACKWARDS?", gap=0.25),
    dict(who=N, text="Scientists really tested it on a supercomputer, and the Sahara Desert turned green!",
         cap="Scientists tested it on a supercomputer... and the SAHARA turned GREEN!", gap=0.3),
    dict(who=N, text="In our world, Earth spins east, about one thousand forty miles an hour at the equator.",
         cap="In our world, Earth spins EAST: about 1,040 mph (1,670 km/h) at the equator.", gap=0.3),
    dict(who=N, text="But in this parallel world, Earth spins the other way.", gap=0.3),
    dict(who=K_, text="Whoa! The Sun rises in the west!", cap="Whoa! The Sun rises in the WEST!", gap=0.3),
    dict(who=N, text="Winds and ocean currents flip too, so the rain moves to North Africa and the Middle East.", gap=0.3),
    dict(who=N, text="Deserts shrink by about four million square miles!",
         cap="Deserts shrink by about 4 million square miles!", gap=0.3),
    dict(who=K_, text="But Europe gets freezing winters, and new deserts grow in the southern U S and Brazil.",
         cap="But Europe gets FREEZING winters, and new deserts grow in the southern US and Brazil.", gap=0.35),
    dict(who=N, text="Backwards Earth, or our Earth? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep27_earth_backwards', our_set='park', par_set='park',
    title="What If Earth Spun BACKWARDS? \U0001F300 #Swirlverse",
    description=("What if Earth spun backwards? Scientists actually tested it on a supercomputer: the Sun rises in the west, "
                 "winds and ocean currents flip, and the Sahara Desert turns GREEN! Deserts shrink by about 4 million "
                 "square miles... but Europe gets freezing winters, and new deserts grow in the southern US and Brazil. "
                 "\U0001F30D\nBackwards Earth or our Earth? Comment below \U0001F447\n\n"
                 "Real science: today Earth spins east at about 1,040 mph (1,670 km/h) at the equator. A 2018 Max Planck "
                 "Institute climate-model study (Earth System Dynamics) reversed Earth's spin: global desert area fell from "
                 "about 42 to 31 million km² and the Atlantic ocean 'conveyor' moved to the Pacific. "
                 "Sources: Max Planck Institute for Meteorology, Live Science, AGU Eos.\n\n"
                 "#shorts #science #whatif #earth #climate #swirlverse"),
    tags=['what if earth spun backwards', 'what if earth spins backwards', 'earth spinning backwards',
          'earth rotation reversed', 'what if', 'sahara green', 'earth science', 'climate science', 'planet earth',
          'science shorts', 'parallel world', 'swirlverse', 'animation'],
    topic='what if earth spun backwards / retrograde earth climate model (MPI 2018: sun rises in the west, winds + currents flip, Sahara and Arabia green, deserts -4 million sq mi, Atlantic overturning moves to Pacific, cold Europe, new deserts SE US + southern Brazil/Argentina)',
    category='earth / climate',
    hook='backwards-spinning globe cold open -> SAHARA turns GREEN by s4 -> our world 1,040 mph east -> portal -> sun rises west -> rain moves -> -4 MILLION sq mi stat -> snowy Europe vs new deserts -> poll',
)
DROPS = []

SEA, SEA_SH, LAND, LAND_SH = '#3d7bfd', '#2a56c0', '#47c2a0', '#2f9a80'
SAND, SAND_SH = '#f2c46b', '#d49a3c'
BLOBS = [(0.0, -0.35, 0.42, 0.30), (0.9, 0.1, 0.38, 0.45), (1.9, -0.15, 0.50, 0.35), (2.8, 0.35, 0.30, 0.25),
         (3.7, -0.4, 0.35, 0.22), (4.6, 0.15, 0.45, 0.40), (5.5, -0.05, 0.30, 0.30)]

def stars(T, n=90, seed=5):
    rng = np.random.default_rng(seed)
    for i in range(n): T.dot(rng.uniform(-100, 1180), rng.uniform(-100, 2020), rng.uniform(1.5, 4), '#ffffff')

def globe(T, x, y, r, rot, arrow_dir=0, arrow_k=1.0, arrow_col='#ffd43b'):
    """cartoon Earth: generic land blobs slide with rotation rot (radians); arrow_dir +1 = east (right), -1 = west (left)"""
    T.glow(x, y, r, '#9fd0ff', rings=((1.22, 0.10), (1.1, 0.15)))
    T.shape(ellipse_pts(x, y, r, r, 56), SEA, shadow=SEA_SH, shade_dir=(1, 0.4), shade_w=0.28, lw=max(4, r*0.03))
    for lon, lat, w, h in BLOBS:
        a = lon + rot
        ca, sa = math.cos(a), math.sin(a)
        if ca < 0.18: continue
        bx = x + r*0.82*sa*math.sqrt(max(0, 1 - lat*lat)); by = y + r*lat*0.9
        T.shape(ellipse_pts(bx, by, r*w*0.5*ca, r*h*0.5, 24), LAND, shadow=LAND_SH, shade_dir=(1, 0.4), shade_w=0.3, lw=max(3, r*0.022))
    for k in (-1, 1):
        T.shape(ellipse_pts(x, y + k*r*0.93, r*0.32, r*0.08, 20), '#ffffff', lw=max(3, r*0.02))
    if arrow_dir and arrow_k > 0.05:
        pts = [(x + r*1.15*math.cos(math.pi*(0.85 - 0.7*q)), y + r*0.18 + r*0.3*math.sin(math.pi*(0.15 + 0.7*q))) for q in [i/12 for i in range(13)]]
        if arrow_dir < 0: pts = pts[::-1]
        T.stroke(pts, lw=max(8, r*0.07), col=arrow_col, alpha=min(1, arrow_k))
        ex, ey = pts[-1]; d = arrow_dir
        T.shape([(ex - d*10, ey - 45), (ex + d*55, ey + 5), (ex - d*10, ey + 50)], arrow_col, lw=6, alpha=min(1, arrow_k))

def sun(T, x, y, r):
    T.glow(x, y, r, '#fff6b0')
    T.shape(ellipse_pts(x, y, r, r, 40), '#ffe066', shadow='#ffc93c', shade_dir=(1, 0.5), shade_w=0.2, lw=7)

def dunes(T, g, t):
    """desert dunes that turn green as g goes 0 -> 1, grass tufts + round trees pop in"""
    for i, col in enumerate(('#ffe8b0', '#ffdca0', '#ffd090', '#ffc880', '#ffbf72', '#ffb866')):
        T.flat(rect(-1500, -300 + i*300, 4100, 302), mixc(col, '#bfe8ff', g))
    sun(T, 820, 330, 90)
    lay = [(1100, 0.0), (1350, 0.6), (1650, 1.2)]
    for j, (base, ph) in enumerate(lay):
        c1 = mixc(SAND, '#7fd36a', g); c2 = mixc(SAND_SH, '#4fa84e', g)
        if j == 1: c1, c2 = mixc('#f6cf80', '#6cc35c', g), mixc('#dca552', '#3f9a44', g)
        pts = [(-300 + 60*k, base - 120*math.sin(k*0.35 + ph) - 60) for k in range(0, 30)] + [(1500, 2300), (-300, 2300)]
        T.shape(pts, c1, shadow=c2, shade_dir=(1, 0.3), shade_w=0.35, lw=8)
    for i, (x, y, s) in enumerate(((170, 1250, 1.0), (900, 1220, 1.2), (520, 1520, 1.4), (300, 1820, 1.1), (820, 1760, 1.3))):
        k = back((g - 0.15 - i*0.12)/0.3, 1.6)
        if k <= 0.02: continue
        T.shape(rect(x - 14*s*k, y - 70*s*k, 28*s*k, 80*s*k), '#8a5a3c', lw=6)
        T.shape(ellipse_pts(x, y - 120*s*k, 85*s*k, 75*s*k, 24), '#3fae55', shadow='#2a8a40', shade_dir=(1, 0.4), shade_w=0.3, lw=7)
    for i in range(14):
        k = clamp((g - 0.3)/0.4)
        if k <= 0.02: continue
        x = 60 + i*75; y = 1400 + 220*math.sin(i*1.7) + 150
        T.stroke([(x - 18, y), (x, y - 50*k), (x + 18, y)], lw=7, col='#2a8a40')

def sh_cold(K, T, t, u):
    """space: big globe turning the WRONG way, the arrow flips from east to west, Kiko shocked"""
    T.cx, T.cy, T.z = 540, 980, 1.12 - 0.08*ease(u/2.2)
    T.flat(rect(-1500, -1500, 4100, 5000), '#140b30'); stars(T)
    flip = u > 0.7
    rot = (0.25*u if u < 0.7 else 0.175 - 0.6*(u - 0.7))
    globe(T, 560, 1030, 320, rot, arrow_dir=-1 if flip else 1, arrow_col='#ff4fa3' if flip else '#ffd43b')
    if flip and u < 1.0: label(T.c, 'FLIP!', 860, 760, 110, '#ff4fa3', 0.1, back((u - 0.7)/0.15, 1.8))
    K.kiko(T, t, **pose('shock', 'hands_head', x=250, y=1750, look=(0.8, -0.3), jit=jitter(t, 3)))
    K.nova(T, t, **pose('smug', 'hips', x=880, y=1750))
    label(T.c, 'EARTH SPINS', 540, 320, 125, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'BACKWARDS?!', 540, 470, 135, '#ff4fa3', 0.03, back((u - 0.2)/0.3, 1.6))

def sh_sahara(K, T, t, u):
    """the hero image: Sahara dunes turn green in a computer-model world (green by about second 4)"""
    T.cx, T.cy, T.z = 540, 960, 1.02 + 0.02*u
    g = ease((u - 0.9)/1.6)
    dunes(T, g, t)
    # little monitor in the corner = it is a supercomputer test
    k = back((u - 0.1)/0.3, 1.5)
    if k > 0.02:
        T.shape(rect(760, 600, 260*k, 170*k), '#2a1f4a', lw=7); T.shape(rect(778, 618, 224*k, 134*k), '#4fd8ff', lw=4)
        T.shape(rect(870, 770, 40*k, 40*k), '#2a1f4a', lw=5)
        if k > 0.9: globe(T, 890, 685, 52, -0.8*u)
    label(T.c, 'SAHARA', 540, 330, 140, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'TURNS GREEN!' if g > 0.4 else 'DESERT...', 540, 490, 130, '#7fff8a' if g > 0.4 else '#ffd43b', 0.03,
          back((u - (1.4 if g > 0.4 else 0.2))/0.3, 1.6))
    label(T.c, 'SUPERCOMPUTER TEST', 890, 860, 34, '#ffffff', 0, k, FONT, 6)

def sh_east(K, T, t, u):
    """our world: globe spinning the normal way with a big EAST arrow and the speed"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    T.flat(rect(-1500, -1500, 4100, 5000), '#140b30'); stars(T, 70, 9)
    globe(T, 540, 1150, 330, 0.35*u, arrow_dir=1, arrow_k=back((u - 0.4)/0.3, 1.4))
    label(T.c, 'SPINS EAST', 540, 330, 125, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, '1,040 MPH', 540, 480, 130, '#ffd43b', 0.03, back((u - 0.8)/0.3, 1.5))
    label(T.c, '(1,670 KM/H AT THE EQUATOR)', 540, 590, 46, '#c9b8ff', 0, back((u - 1.2)/0.3, 1.4), FONT, 8)

def sh_west(K, T, t, u):
    """parallel park: the Sun comes up on the WEST side, compass W / E, Kiko points"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    K.world(T, t, True)
    k = ease((u - 0.1)/1.6)
    T.flat(rect(-1500, -1500, 4100, 1520), '#ffb46b', alpha=0.35*(1 - k))
    sun(T, 200, 900 - 280*k, 95)
    label(T.c, 'W', 110, 1130, 110, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    label(T.c, 'E', 960, 1130, 110, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    K.kiko(T, t, **pose('excited', 'point', x=520, face=1, look=(-0.8, -0.6)))
    K.nova(T, t, **pose('smug', 'hips', x=860))
    label(T.c, 'SUN RISES', 540, 300, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'IN THE WEST!', 540, 450, 120, '#ffd43b', 0.03, back((u - 0.25)/0.3, 1.5))

def cloud(T, x, y, s, col='#e8eefc'):
    for dx, dy, r in ((-70, 10, 60), (0, -20, 80), (75, 5, 62), (20, 35, 60)):
        T.shape(ellipse_pts(x + dx*s, y + dy*s, r*s, r*s*0.85, 20), col, shadow='#b8c4e0', shade_dir=(0.2, 1), shade_w=0.3, lw=6)

def sh_rain(K, T, t, u):
    """winds flip (arrows swing round), rain clouds drift over the dunes and turn them green"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    g = ease((u - 1.0)/2.5)
    dunes(T, 0.25 + 0.75*g, t)
    for i, (x, y) in enumerate(((260, 640), (640, 700), (900, 600))):
        cx = x - 300 + 300*ease((u - 0.2 - 0.15*i)/1.2)
        cloud(T, cx, y, 1.0, '#dfe6f7')
        if u > 0.9:
            for j in range(6):
                yy = y + 90 + ((tq(t)*600 + j*70 + i*33) % 420)
                T.stroke([(cx - 70 + j*28, yy), (cx - 80 + j*28, yy + 34)], lw=6, col='#4fa3ff')
    for i in range(3):
        a = math.pi*ease((u - 0.1 - i*0.1)/0.6)
        x0, y0 = 180 + i*360, 1000
        T.stroke([(x0 - 80*math.cos(a), y0), (x0 + 80*math.cos(a), y0)], lw=12, col='#ffffff')
        d = 1 if math.cos(a) < 0 else -1
        T.shape([(x0 - d*80, y0 - 30), (x0 - d*125, y0), (x0 - d*80, y0 + 30)], '#ffffff', lw=5)
    label(T.c, 'WINDS FLIP!', 540, 300, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'RAIN MOVES IN', 540, 450, 110, '#7fd0ff', 0.03, back((u - 0.6)/0.3, 1.5))

def desert_icon(T, t, u):
    k = ease((u - 0.3)/1.2)
    for i in range(5):
        x = 180 + i*180
        col = mixc(SAND, '#47c2a0', clamp(k*5 - i))
        T.shape(ellipse_pts(x, 1500, 80, 45, 20), col, shadow=mixc(SAND_SH, LAND_SH, clamp(k*5 - i)), shade_dir=(0.2, 1), shade_w=0.3, lw=6)

def snowhouse(T, t, x, y):
    T.shape(rect(x - 120, y - 120, 240, 170), '#ffb3a0', shadow='#e08a7a', lw=7)
    T.shape([(x - 150, y - 110), (x, y - 240), (x + 150, y - 110)], '#ffffff', shadow='#cfdcf2', lw=7)
    T.shape(rect(x - 30, y - 50, 60, 100), '#8a5a3c', lw=6)
    T.shape(ellipse_pts(x, y + 80, 260, 50, 24), '#ffffff', shadow='#cfdcf2', shade_dir=(0.2, 1), lw=6)

def cactus(T, x, y, s=1.0):
    T.shape(rect(x - 28*s, y - 220*s, 56*s, 230*s), '#3fae55', shadow='#2a8a40', lw=6)
    T.shape(rect(x - 95*s, y - 150*s, 70*s, 30*s), '#3fae55', lw=5); T.shape(rect(x - 95*s, y - 210*s, 30*s, 85*s), '#3fae55', lw=5)
    T.shape(rect(x + 25*s, y - 120*s, 70*s, 30*s), '#3fae55', lw=5); T.shape(rect(x + 65*s, y - 180*s, 30*s, 85*s), '#3fae55', lw=5)

def sh_losers(K, T, t, u):
    """split: freezing Europe (snow) vs new deserts (southern US + Brazil); Kiko shivers in the snow half"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#9ec6f0'); T.flat(rect(540, -500, 1100, 3000), '#ffcf7a')
    T.shape([(540, 1250), (700, 1180), (900, 1230), (1100, 1190), (1100, 2300), (540, 2300)], SAND, shadow=SAND_SH, lw=7)
    T.flat(rect(-500, 1250, 1040, 1200), '#f4f8ff')
    sl = ease(u/0.35)
    snowhouse(T, t, 270 - 300*(1 - sl), 1200)
    cactus(T, 820 + 300*(1 - sl), 1300, 1.1)
    for j in range(18):
        x = (j*61) % 520 + 10; y = ((tq(t)*160 + j*113) % 1500) + 200
        T.dot(x, y, 9, '#ffffff')
    K.kiko(T, t, **pose('worried', 'hands_head', x=330, y=1830, s=0.7, jit=jitter(t, 6)))
    label(T.c, 'EUROPE:', 270, 360, 90, '#ffffff', -0.04, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'FREEZING!', 270, 480, 90, '#4fd8ff', 0.03, back((u - 0.25)/0.3, 1.5))
    label(T.c, 'NEW', 810, 360, 90, '#ffffff', 0.04, back((u - 1.6)/0.3, 1.5))
    label(T.c, 'DESERTS!', 810, 480, 90, '#ff8a2a', -0.03, back((u - 1.75)/0.3, 1.5))
    label(T.c, 'SOUTHERN US + BRAZIL', 810, 590, 38, '#1d1a2e', 0, back((u - 2.2)/0.3, 1.4), FONT, 6)

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_sahara, sfx='swoop')
    K.custom(K.L(2), sh_east, sfx='swoop')
    K.hook(K.L(3), portal_line=3, portal_f=0.55)
    K.arrive(tag_text='WORLD #27 · BACKWARDS EARTH', hold=1.2)
    K.custom(K.S(4) + 0.9, sh_west, sfx='boing')
    K.custom(K.L(5), sh_rain, sfx='swoop')
    K.stat(K.L(6), '-4 MILLION', label_txt='SQ MILES OF DESERT', sub='about 11 million square km gone', col='#7fff8a', icon=desert_icon)
    K.custom(K.L(7), sh_losers, sfx='swoop')
    K.end(K.L(8), poll=('BACKWARDS EARTH', 'OUR EARTH'))

def thumbnail(c, K):
    """'EARTH SPINS BACKWARDS?!' + shocked Kiko, big globe with a reverse arrow, 'SAHARA GOES GREEN!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#bfe8ff', '#1a2a5a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    globe(T, 700, 1230, 300, 0.3, arrow_dir=-1, arrow_col='#ff4fa3')
    P = pose('shock', 'hands_head'); P.update(x=250, y=2300, s=1.7, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'EARTH SPINS', 540, 250, 140, max_w=1000)
    big_text(c, 'BACKWARDS?!', 540, 450, 150, hl=0, hl_col='#ff4fa3', max_w=1010)
    emoji_burst(c, 800, 700, 175, ' ', '#2fae4f', 0.15)
    label(c, 'SAHARA', 800, 690, 66, '#ffffff', 0.15, 1.0)
    label(c, 'GREEN!', 795, 765, 76, '#ffe066', 0.15, 1.0)
    arrow(c, 880, 880, 800, 1010, '#ffd43b', 26)
    arrow(c, 1040, 1640, 600, 1660, '#ff4fa3', 34)
