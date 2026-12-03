"""EP34 - How much would you WEIGH on every planet? (Short, WHAT IF-style portal trip, built with shortkit)
Format: portal trip (WHAT IF family) with a twist reveal. Last 3 Shorts: WHAT IF (planets), WHY (voice), IS IT TRUE? (head heat).
Topic family: space / planets + gravity (today's 07:30 Short was winter body heat / clothing).
Audience: FORMATS.md section 4c GAP "planets in our solar system" (content gap for Shorts) - search-style title.
Twist: giant Saturn is ~95x Earth's mass, yet at its cloud tops you'd weigh about the SAME as on Earth (and there is no ground).
Gate score: curiosity 5 (Saturn twist), relatable 4 (everyone knows their weight / bathroom scale), visual 5 (scale readout on
each planet, squash on Jupiter, float on the Moon), fact certainty 5 (NASA fact sheet), freshness 3 (weight-on-planets is common;
our angle is the Saturn surprise + no-ground gag) = 22/25.
Facts (checked):
- NASA NSSDC Planetary Fact Sheet (updated Nov 2026), gravity in m/s2 at the equator incl. rotation, gas giants at the 1-bar level:
  Mercury 3.7, Venus 8.9, Earth 9.8, Moon 1.6, Mars 3.7, Jupiter 23.1, Saturn 9.0, Uranus 8.7, Neptune 11.0.
  So 100 lb (45 kg) on Earth = Mercury/Mars ~38 lb, Moon ~16 lb, Jupiter ~236 lb, Saturn ~92 lb, Uranus ~89 lb, Neptune ~112 lb.
- Caltech IPAC Cool Cosmos "How strong is the gravity on Saturn?": "only a little more than" Earth's, about 107% at the poles,
  closer to 91 lb at the equator; the "surface" is the 1-bar pressure level, Saturn has no solid ground.
  -> told honestly as "about the SAME" (91-107 lb depending where), on-screen value 92 (NASA equator figure).
- Saturn is about 95 times Earth's mass (NASA Saturn facts; Britannica; NSSDC 568.3 vs 5.97 x10^24 kg).
- Why: surface gravity depends on mass AND distance from the centre; Saturn is ~9.5 Earths wide, so its cloud tops are far out.
Sources: NASA NSSDC Planetary Fact Sheet + notes, NASA Science Saturn facts, Caltech IPAC Cool Cosmos, Britannica.
No real people, no brands. Generic cartoon planets."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What would I weigh on every planet?", cap="What would I WEIGH on every planet?", gap=0.25),
    dict(who=N, text="Here's the shock: giant Saturn is ninety-five times heavier than Earth, but you'd weigh about the same!",
         cap="Giant SATURN is 95x heavier than Earth... but you'd weigh about the SAME!", gap=0.3),
    dict(who=N, text="In our world, Kiko's scale says one hundred pounds. That's forty-five kilos.",
         cap="In our world, Kiko's scale says 100 POUNDS. That's 45 kilos.", gap=0.25),
    dict(who=N, text="Let's jump through the portal and weigh her everywhere!", cap="Let's jump through the portal and weigh her EVERYWHERE!", gap=0.3),
    dict(who=K_, text="Mars: just thirty-eight pounds! Super jumps!", cap="MARS: just 38 pounds! Super jumps!", gap=0.25),
    dict(who=N, text="The Moon: only sixteen. But Jupiter: two hundred thirty-six. More than double!",
         cap="The MOON: only 16. But JUPITER: 236. More than DOUBLE!", gap=0.3),
    dict(who=K_, text="So giant Saturn will squash me flat!", cap="So giant SATURN will squash me FLAT!", gap=0.25),
    dict(who=N, text="Nope! Saturn is so wide, its cloud tops are far from its center, so the pull there is close to Earth's.",
         cap="NOPE! Saturn is so wide, its cloud tops are far from its center... so the pull is close to Earth's.", gap=0.25),
    dict(who=N, text="But there's no ground to stand on. Just clouds!", cap="But there's NO ground to stand on. Just clouds!", gap=0.3),
    dict(who=N, text="Super-jump Mars, or heavy Jupiter? Comment below. A new parallel world, every day.", gap=1.6),
]
SPACEP = palette(PAR, sky=bands('#05031a', '#2a1f5c'), moons=False, sun=False)
META = dict(
    id='ep34_planet_weight', our_set='room', par_set='space', par_palette=SPACEP,
    title="How Much Would You WEIGH on Every Planet? \U0001F300 #Swirlverse",
    description=("How much would you weigh on every planet? If you weigh 100 lb (45 kg) on Earth: Mercury and Mars about 38 lb, "
                 "the Moon about 16 lb, Jupiter about 236 lb... and giant Saturn, 95 times heavier than Earth, only about the "
                 "SAME as Earth! \U0001FA90 Saturn is so wide that its cloud tops are far from its center, so the pull there is "
                 "close to Earth's. But there's no solid ground, just clouds.\nSuper-jump Mars or heavy Jupiter? Comment below \U0001F447\n\n"
                 "Real science: gravity at each planet's surface (gas giants at their cloud tops, the 1-bar level), from the NASA "
                 "Planetary Fact Sheet. Saturn: about 91-107 lb per 100 lb depending on where you are. Sources: NASA NSSDC "
                 "Planetary Fact Sheet, NASA Science, Caltech IPAC Cool Cosmos, Britannica.\n\n"
                 "#shorts #science #space #planets #solarsystem #swirlverse"),
    tags=['how much would you weigh on other planets', 'weight on other planets', 'planets in our solar system', 'gravity on planets',
          'saturn gravity', 'jupiter gravity', 'mars gravity', 'solar system', 'space facts', 'science shorts', 'what if',
          'parallel world', 'swirlverse', 'animation'],
    topic='how much would you weigh on every planet / planet surface gravity (100 lb on Earth: Mercury + Mars ~38, Moon ~16, Jupiter ~236, Saturn ~92 = about the same despite 95x Earth mass because its cloud tops are far from the center, Uranus ~89, Neptune ~112; gas giants have no ground)',
    category='space / planets',
    hook='Kiko on a scale under a ring of planets, question at 0 s -> Saturn 95x vs scale ~SAME by s3 -> our-world 100 lb -> portal -> Mars 38 bounce -> Moon 16 float / Jupiter 236 squash -> Saturn brace -> size/distance board + all-planets chart -> falls through clouds -> poll',
)
DROPS = []

# ------------------------------------------------------------------ props
PLANETS = {  # name: (colour, shadow, lb per 100 lb on Earth)
    'MERCURY': ('#b8a99a', '#8a7a6c', 38), 'VENUS': ('#f2c879', '#c99a4a', 91), 'EARTH': ('#3d7bfd', '#2a56c0', 100),
    'MOON': ('#e9e4d4', '#bdb5a0', 16), 'MARS': ('#e0623a', '#a8432a', 38), 'JUPITER': ('#e0a878', '#b07850', 236),
    'SATURN': ('#f0d58c', '#c4a860', 92), 'URANUS': ('#8fe3e8', '#5fb3ba', 89), 'NEPTUNE': ('#4f7cff', '#3555c0', 112),
}

def stars(T, seed=5, n=110):
    T.flat(rect(-1500, -1500, 4100, 5000), '#120a2e')
    rng = np.random.default_rng(seed)
    for i in range(n): T.dot(rng.uniform(-200, 1280), rng.uniform(-200, 2120), rng.uniform(1.5, 4), '#ffffff')

def planet(T, x, y, r, name, rings=False, bands_=False):
    col, sh, _ = PLANETS[name]
    if rings:
        T.shape(ellipse_pts(x, y, r*2.1, r*0.45, 48), '#e8cf8a', shadow='#b89a58', lw=max(3, r*0.03), alpha=0.9)
    T.shape(ellipse_pts(x, y, r, r, 56), col, shadow=sh, shade_dir=(1, 0.4), shade_w=0.3, lw=max(3, r*0.035))
    if bands_:
        for k in (-0.5, -0.15, 0.25, 0.55):
            w = r*math.sqrt(max(0, 1 - k*k))*0.92
            T.stroke([(x - w, y + k*r), (x + w, y + k*r)], lw=max(3, r*0.07), col=sh, alpha=0.6)
    if rings:  # front half of the ring over the ball
        pts = [(x + math.cos(a)*r*2.1, y + math.sin(a)*r*0.45) for a in np.linspace(0.05, math.pi - 0.05, 30)]
        T.stroke(pts, lw=max(6, r*0.12), col='#e8cf8a')

def scale(T, x, y, val, unit='LB', w=300, col='#f4f4f8'):
    """bathroom scale (top surface at y) with a big digital readout"""
    T.shape(rect(x - w/2, y, w, 70), col, shadow='#c8c8d4', shade_dir=(0, 1), shade_w=0.35, lw=7)
    T.shape(rect(x - 95, y + 14, 190, 44), '#1b2a3a', lw=4)
    label(T.c, f'{val} {unit}' if isinstance(val, int) else f'{val}', x, y + 52, 40, '#7dff9a', 0, 1, FONT, 5)

def readout(T, txt, x, y, size, col, u, d=0.0):
    label(T.c, txt, x, y, size, col, -0.03, back((u - d)/0.3, 1.6))

def ground(T, col, sh, y=1600):
    T.shape([(-600, y), (1700, y - 30), (1700, 2600), (-600, 2600)], col, shadow=sh, shade_dir=(0, 1), shade_w=0.4, lw=8)

# ------------------------------------------------------------------ shots
def sh_cold(K, T, t, u):
    """Kiko on a scale, planets orbiting above her head, question on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 980, 1.12 - 0.1*ease(u/2.2)
    stars(T, 3)
    ground(T, '#3a2e63', '#2a1f4a', 1650)
    order = ['MERCURY', 'VENUS', 'MARS', 'JUPITER', 'SATURN', 'URANUS', 'NEPTUNE']
    for i, nm in enumerate(order):
        a = i*2*math.pi/len(order) + 0.6*t
        planet(T, 540 + math.cos(a)*360, 920 + math.sin(a)*120, 34 + 10*(nm in ('JUPITER', 'SATURN')), nm, rings=nm == 'SATURN')
    v = int(40 + 196*(0.5 + 0.5*math.sin(t*6))) if u < 1.6 else '???'
    scale(T, 380, 1610, v if isinstance(v, int) else '???')
    K.kiko(T, t, **pose('confused', 'shrug', x=380, y=1610, look=(0.4, -0.7)))
    K.nova(T, t, **pose('excited', 'finger_up', x=850, y=1650))
    readout(T, 'YOUR WEIGHT ON', 540, 300, 105, '#ffffff', u, 0.05)
    readout(T, 'EVERY PLANET?', 540, 450, 130, '#ffd43b', u, 0.2)

def sh_saturn(K, T, t, u):
    """hero reveal by about s3: huge Saturn vs tiny Earth (95x) -> scale says about the SAME"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    stars(T, 7)
    planet(T, 600, 900, 270, 'SATURN', rings=True)
    planet(T, 170, 1250, 60, 'EARTH')
    label(T.c, 'EARTH', 170, 1360, 44, '#ffffff', 0, back((u - 0.3)/0.3, 1.5), FONT, 6)
    readout(T, '95x HEAVIER', 560, 300, 120, '#ffffff', u, 0.05)
    readout(T, 'THAN EARTH!', 560, 430, 100, '#f0d58c', u, 0.3)
    k = clamp((u - 1.9)/0.3)
    if k > 0:
        scale(T, 600, 1540, 92 if u > 2.3 else int(100 - 8*k))
        readout(T, 'YOU: ABOUT', 600, 1250, 70, '#ffffff', u, 1.9)
        readout(T, 'THE SAME!', 600, 1380, 120, '#7dff9a', u, 2.2)

def sh_mars(K, T, t, u):
    """Mars: red ground, scale 38 lb, Kiko super-bounces"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    T.flat(rect(-1500, -1500, 4100, 5000), '#d9a07a')
    for i, col in enumerate(('#e8b48a', '#e0a47c', '#d39470')):
        T.flat(rect(-1500, 300 + i*250, 4100, 260), col)
    ground(T, '#c0532e', '#8f3a20', 1620)
    for (rx, ry, rr) in ((150, 1700, 40), (930, 1740, 55), (700, 1690, 25)):
        T.shape(ellipse_pts(rx, ry, rr, rr*0.6, 16), '#8f3a20', lw=5)
    scale(T, 380, 1620, 38)
    hop = abs(math.sin((u - 0.15)*3.2)) * 420 if u > 0.15 else 0
    K.kiko(T, t, **pose('excited', 'arms_up', x=380, y=1620 - hop))
    K.nova(T, t, **pose('happy', 'present', x=860, y=1620))
    readout(T, 'MARS', 540, 300, 150, '#e0623a', u, 0.05)
    readout(T, '38 LB (17 KG)', 540, 450, 90, '#ffffff', u, 0.3)

def sh_moon_jup(K, T, t, u, split=1.6):
    """first the Moon (16 lb, floaty), then Jupiter (236 lb, Kiko squashed, scale creaks)"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*(u % split)
    if u < split:
        stars(T, 13)
        planet(T, 820, 330, 110, 'EARTH')
        ground(T, '#c9c4b4', '#9c9686', 1620)
        for (cx, cy, r) in ((180, 1720, 60), (760, 1780, 90)):
            T.shape(ellipse_pts(cx, cy, r, r*0.35, 20), '#9c9686', lw=5)
        scale(T, 380, 1620, 16)
        K.kiko(T, t, **pose('happy', 'wave', x=380, y=1620 - 160 - 40*math.sin(t*2)))
        readout(T, 'MOON', 380, 300, 150, '#e9e4d4', u, 0.05)
        readout(T, '16 LB', 380, 450, 110, '#7dff9a', u, 0.3)
    else:
        v = u - split
        T.flat(rect(-1500, -1500, 4100, 5000), '#c98a5a')
        for i in range(9):
            T.flat(rect(-1500, -200 + i*200 + 20*math.sin(t + i), 4100, 110), ('#e0a878', '#b07850', '#f0c8a0')[i % 3], alpha=0.8)
        T.flat(rect(-1500, 1630, 4100, 2000), '#7a4a30', alpha=0.85)
        scale(T, 540, 1630, 236, w=340)
        sq = 0.82 + 0.03*math.sin(t*20)
        K.kiko(T, t, **pose('shock', 'arms_up', x=540, y=1630, s=0.92*sq, jit=jitter(t, 4)))
        readout(T, 'JUPITER', 540, 300, 150, '#ffd43b', v, 0.0)
        readout(T, '236 LB!', 540, 460, 140, '#ff4fa3', v, 0.25)
        readout(T, 'MORE THAN DOUBLE', 540, 590, 64, '#ffffff', v, 0.6)

def sh_brace(K, T, t, u):
    """Kiko braces above Saturn's cloud tops, eyes shut"""
    T.cx, T.cy, T.z = 540, 980, 1.05 + 0.04*u
    stars(T, 17)
    planet(T, 540, 2100, 900, 'SATURN', bands_=True)
    K.kiko(T, t, **pose('worried', 'hands_head', x=540, y=1350, jit=jitter(t, 5)))
    readout(T, 'SQUASHED', 540, 300, 140, '#ff4fa3', u, 0.05)
    readout(T, 'FLAT?!', 540, 450, 150, '#ffd43b', u, 0.3)

def sh_why(K, T, t, u):
    """board: small Earth with a person close to the centre vs huge Saturn with a person far from it; then all-planet chart"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t)
    if u < 3.0:
        planet(T, 230, 1100, 110, 'EARTH')
        planet(T, 720, 1100, 330, 'SATURN', bands_=True)
        k1, k2 = ease((u - 0.4)/0.6), ease((u - 1.0)/0.8)
        if k1 > 0:
            T.stroke([(230, 1100), (230, 1100 - 110*k1)], lw=10, col='#ffffff')
            T.dot(230, 990, 16, '#7dff9a')
        if k2 > 0:
            T.stroke([(720, 1100), (720, 1100 - 330*k2)], lw=10, col='#ffffff')
            T.dot(720, 770, 16, '#7dff9a')
            label(T.c, 'FAR FROM', 720, 640, 70, '#ffffff', 0, back((u - 1.4)/0.3, 1.5))
            label(T.c, 'THE CENTER!', 720, 720, 70, '#ffd43b', 0, back((u - 1.6)/0.3, 1.5))
        readout(T, 'MASS + DISTANCE', 540, 330, 100, '#ffffff', u, 0.05)
        label(T.c, 'PULL', 540, 1430, 90, '#7dff9a', 0, back((u - 2.1)/0.3, 1.5))
        label(T.c, 'ABOUT THE SAME', 540, 1530, 70, '#ffffff', 0, back((u - 2.3)/0.3, 1.5))
    else:
        v = u - 3.0
        rows = ['MOON', 'MERCURY', 'MARS', 'URANUS', 'VENUS', 'SATURN', 'EARTH', 'NEPTUNE', 'JUPITER']
        label(T.c, 'IF YOU WEIGH 100 LB:', 540, 260, 70, '#ffffff', 0, back(v/0.3, 1.4))
        for i, nm in enumerate(rows):
            col, sh, lb = PLANETS[nm]
            k = ease((v - 0.1 - i*0.12)/0.5); y = 400 + i*140
            planet(T, 110, y, 40, nm, rings=False)
            T.shape(rect(180, y - 32, max(2, 3.2*lb*k), 64), col, shadow=sh, shade_dir=(0, 1), shade_w=0.3, lw=5)
            if k > 0.2:
                label(T.c, f'{nm} {lb}', 200 + max(2, 3.2*lb*k) + 150 if lb < 200 else 820, y + 16, 44,
                      '#7dff9a' if nm == 'SATURN' else '#ffffff', 0, 1, FONT, 6)

def sh_clouds(K, T, t, u):
    """no ground on Saturn: scale and Kiko sink into swirling clouds"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    T.flat(rect(-1500, -1500, 4100, 5000), '#e8c878')
    sink = 320*ease((u - 0.3)/1.6)
    scale(T, 540, 1450 + sink, 92)
    K.kiko(T, t, **pose('shock', 'arms_up', x=540, y=1450 + sink, jit=jitter(t, 3)))
    for i in range(10):
        x = (i*170 + 60*t) % 1400 - 160
        T.shape(ellipse_pts(x, 1560 + 50*math.sin(i), 190, 75, 24), '#f6e3a8', shadow='#d9bd78', lw=6, alpha=0.95)
    T.flat(rect(-1500, 1640, 4100, 1500), '#e8cf8a')
    readout(T, 'NO GROUND!', 540, 300, 140, '#ffffff', u, 0.05)
    readout(T, 'JUST CLOUDS', 540, 450, 110, '#ff4fa3', u, 0.3)

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_saturn, sfx='swoop')
    K.hook(K.L(2), portal_line=3, portal_f=0.6, kiko=dict(x=300))
    K.arrive(tag_text='WORLD #34 · PLANET SCALES', hold=0.5)
    K.custom(K.S(4) + 0.55, sh_mars, sfx='boing')
    split = K.at(5, 0.36) - K.L(5)
    K.custom(K.L(5), lambda K_, T, t, u: sh_moon_jup(K_, T, t, u, split), sfx='swoop')
    K.sfx.append((K.at(5, 0.36), 'pop2', 0.24))
    K.custom(K.L(6), sh_brace, sfx='boing')
    K.custom(K.L(7), sh_why, sfx='swoop')
    K.custom(K.L(8), sh_clouds, sfx='swoop')
    K.end(K.L(9), poll=('SUPER-JUMP MARS', 'HEAVY JUPITER'))

def thumbnail(c, K):
    """'SAME AS EARTH?!' + shocked Kiko on a scale, giant Saturn behind, '95x HEAVIER' sticker (all in the video)"""
    burst(c, W, H, 600, 1150, '#f0d58c', '#2a1040', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    planet(T, 640, 1100, 300, 'SATURN', rings=True)
    planet(T, 900, 1400, 60, 'EARTH')
    P = pose('shock', 'arms_up'); P.update(x=360, y=1640, s=1.1, face=1, look=(0.8, -0.4), jit=0)
    scale(T, 360, 1640, 92, w=380)
    K.kiko(T, 1.0, **P)
    big_text(c, 'YOUR WEIGHT', 540, 250, 130, max_w=1000)
    big_text(c, 'ON SATURN?!', 540, 440, 150, hl=1, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 830, 720, 170, ' ', '#ff4fa3', 0.12)
    label(c, '95x', 830, 700, 80, '#ffffff', 0.12, 1.0)
    label(c, 'HEAVIER!', 825, 775, 56, '#ffe066', 0.12, 1.0)
    arrow(c, 900, 1500, 600, 1690, '#7dff9a', 28)
    label(c, 'ABOUT THE SAME!', 540, 1820, 80, '#7dff9a', -0.03, 1.0)
