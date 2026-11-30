"""EP24 - Is 1 day on Venus LONGER than 1 year? (Short, IS IT TRUE? format with a parallel-world test, built with shortkit)
Format: IS IT TRUE? (verdict IT DEPENDS) + portal test ("slow-spin Earth world"). Topic family: space / planets
(yesterday's Shorts were senses/body (wrinkly fingers) and animals (goldfish), so this is a different family).
Audience: FORMATS.md section 4c "planets in our solar system" (content gap) + "what happens on other planets"; US-first slot.
Gate score: curiosity 5 ("a day longer than a year?!"), relatable 3 (everyone knows days and years), visual 4 (slowly
spinning Venus vs a fast orbit counter, Sun rising in the west), fact certainty 5 (NASA + Britannica), freshness 3 (the
fact is known; our angle is the two-part verdict: one SPIN is longer than a year, but sunrise-to-sunrise is shorter,
plus a slow-spin Earth parallel world) = 20/25.
Facts (checked):
- Venus takes about 243 Earth days to rotate once on its axis (sidereal day) and about 225 Earth days to orbit the Sun
  (NASA Science "Venus facts", NASA Space Place, Britannica).
- Venus rotates backwards (retrograde) compared with most planets, so the Sun rises in the west and sets in the east
  (NASA Science, NASA Space Place).
- Because it spins backwards while it orbits, one solar day (sunrise to sunrise) on Venus lasts about 117 Earth days
  (Britannica "Venus", NASA Science "Venus in depth").
- Parallel world: if Earth had a ~117-day sunrise-to-sunrise day, daylight would last about half of that, ~58 days,
  i.e. about 2 months (simple arithmetic, said as "about two months").
Sources: NASA Science (science.nasa.gov/venus/facts), NASA Space Place (All About Venus), Encyclopaedia Britannica (Venus).
No real people, no brands. Generic planets, sun, calendar and lunchbox."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait, one day on Venus is longer than its whole year?",
         cap="Wait, 1 day on Venus is LONGER than its whole year?", gap=0.3),
    dict(who=N, text="True! Venus takes two hundred forty three Earth days to spin around once.",
         cap="True! Venus takes 243 Earth days to spin around once.", gap=0.3),
    dict(who=N, text="But it goes all the way around the Sun in just two hundred twenty five days.",
         cap="But it goes all the way around the Sun in just 225 days.", gap=0.3),
    dict(who=K_, text="So one spin takes longer than a whole year?", gap=0.3),
    dict(who=N, text="Yep! And Venus spins backwards, so the Sun rises in the west.", gap=0.3),
    dict(who=N, text="Here's the twist: from one sunrise to the next is only about a hundred seventeen days.",
         cap="Here's the twist: from one sunrise to the next is only about 117 days.", gap=0.3),
    dict(who=N, text="So one spin is longer than a year, but a sunny day is shorter. It depends!",
         cap="1 spin: longer than a year. 1 sunrise day: shorter. IT DEPENDS!", gap=0.35),
    dict(who=N, text="But in this parallel world, Earth spins as slowly as Venus.", gap=0.3),
    dict(who=K_, text="Whoa! Daytime lasts about two months. Lunch takes forever!",
         cap="Whoa! Daytime lasts about 2 months. Lunch takes forever!", gap=0.35),
    dict(who=N, text="Venus days, or Earth days? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep24_venus_day_year', our_set='park', par_set='park',
    title="Is 1 Day on Venus LONGER Than 1 Year? \U0001F300 #Swirlverse",
    description=("Is a day on Venus longer than a year? It depends! Venus takes about 243 Earth days to spin once, "
                 "but only about 225 days to go around the Sun, so one spin is longer than its year. Venus also spins "
                 "backwards, so the Sun rises in the west. But from one sunrise to the next is only about 117 Earth "
                 "days. In this parallel world, Earth spins as slowly as Venus... \U0001FA90\n"
                 "Venus days or Earth days? Comment below \U0001F447\n\n"
                 "Real science: planets in our solar system spin at very different speeds. Venus rotates once every "
                 "~243 Earth days, orbits the Sun every ~225 days, and its solar day (sunrise to sunrise) is ~117 "
                 "Earth days. Sources: NASA Science, NASA Space Place, Encyclopaedia Britannica.\n\n"
                 "#shorts #science #space #venus #planets #swirlverse"),
    tags=['day on venus', 'is a day on venus longer than a year', 'venus', 'planets in our solar system',
          'solar system', 'space facts', 'venus day vs year', 'sun rises in the west', 'myth or fact',
          'space science', 'parallel world', 'science shorts', 'swirlverse', 'animation'],
    topic='is a day on venus longer than a year / venus rotation (243-day spin vs 225-day year, retrograde: sun rises in the west, ~117-day sunrise-to-sunrise solar day; slow-spin Earth world with ~2-month daytime)',
    category='space / planets',
    hook='spinning venus + kiko question cold open -> 243 DAYS stat -> orbit counter 225 -> sun rises in the WEST -> 117 DAYS stat -> IT DEPENDS verdict -> portal test (2-month daytime lunch)',
)
DROPS = []

VEN, VEN_SH, VEN_B = '#f0c26a', '#c98a3a', '#e0a24c'

def venus(T, x, y, r, t, spin=None, arrow_k=1.0):
    """cartoon Venus: yellow cloud planet with bands; a red marker shows the spin (spin = turns done, 0..1)"""
    T.glow(x, y, r, '#ffe3a0', rings=((1.25, 0.10), (1.12, 0.14)))
    T.shape(ellipse_pts(x, y, r, r, 48), VEN, shadow=VEN_SH, shade_dir=(1, 0.4), shade_w=0.3, lw=max(4, r*0.05))
    for k, dy in enumerate((-0.45, -0.1, 0.3)):
        w = math.sqrt(max(0.0, 1 - dy*dy))*r*0.85
        T.stroke([(x - w, y + dy*r + 8*math.sin(k)), (x - w*0.2, y + dy*r - 10), (x + w*0.5, y + dy*r + 6), (x + w, y + dy*r - 4)],
                 lw=max(3, r*0.035), col=VEN_B)
    if spin is not None:
        a = -2*math.pi*spin  # backwards: marker moves right to left on the front side
        if math.cos(a) > -0.1:
            T.dot(x + r*0.8*math.sin(a), y - r*0.15, max(8, r*0.09), '#ff2d55')
        if arrow_k > 0.05:
            pts = [(x + r*1.18*math.cos(math.pi*(1.15 + 0.7*q)), y - r*0.15 + r*0.35*math.sin(math.pi*(1.15 + 0.7*q))) for q in [i/10 for i in range(11)]]
            T.stroke(pts[::-1], lw=max(5, r*0.05), col='#ffffff', alpha=arrow_k)
            ex, ey = pts[0]
            T.shape([(ex - 30, ey - 25), (ex + 25, ey + 5), (ex - 25, ey + 30)], '#ffffff', lw=5, alpha=arrow_k)

def sun(T, x, y, r):
    T.glow(x, y, r, '#fff6b0')
    T.shape(ellipse_pts(x, y, r, r, 40), '#ffe066', shadow='#ffc93c', shade_dir=(1, 0.5), shade_w=0.2, lw=7)

def stars(T, n=90, seed=5):
    rng = np.random.default_rng(seed)
    for i in range(n): T.dot(rng.uniform(-100, 1180), rng.uniform(-100, 2020), rng.uniform(1.5, 4), '#ffffff')

def sh_cold(K, T, t, u):
    """space: big slowly spinning Venus, Kiko shocked, Nova smug, '1 DAY > 1 YEAR?!' pops at once"""
    T.cx, T.cy, T.z = 540, 980, 1.12 - 0.08*ease(u/2.5)
    T.flat(rect(-1500, -1500, 4100, 5000), '#140b30'); stars(T)
    venus(T, 560, 1020, 300, t, spin=0.05*u)
    K.kiko(T, t, **pose('shock', 'hands_head', x=250, y=1750, look=(0.8, -0.3), jit=jitter(t, 3)))
    K.nova(T, t, **pose('smug', 'hips', x=880, y=1750))
    label(T.c, '1 DAY LONGER', 540, 320, 120, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'THAN 1 YEAR?!', 540, 470, 125, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.6))

def spin_icon(T, t, u):
    venus(T, 540, 1530, 240, t, spin=clamp((u - 0.2)/3.0)*0.4)

def sh_orbit(K, T, t, u):
    """Sun in the middle, Venus races around its orbit; day counter 0 -> 225; spin marker barely turns"""
    T.cx, T.cy, T.z = 540, 980, 1.0
    T.flat(rect(-1500, -1500, 4100, 5000), '#140b30'); stars(T, 70, 9)
    cx, cy, R = 540, 1150, 360
    T.stroke([(cx + R*math.cos(a/60*2*math.pi), cy + R*0.55*math.sin(a/60*2*math.pi)) for a in range(61)], lw=5, col='#6a5fa8')
    sun(T, cx, cy, 120)
    f = clamp((u - 0.3)/3.0)
    a = math.pi/2 - 2*math.pi*f
    venus(T, cx + R*math.cos(a), cy + R*0.55*math.sin(a), 95, t, spin=f*225/243, arrow_k=0)
    days = int(round(225*ease(f) if f < 1 else 225))
    label(T.c, f'{days} DAYS', 540, 330, 150, '#ffd43b', -0.03, back(u/0.3, 1.5))
    label(T.c, '= 1 VENUS YEAR', 540, 490, 100, '#ffffff', 0.03, back((u - 0.3)/0.3, 1.5))
    if f >= 1: kin(T.c, t, 'SPIN NOT DONE!', K.S(2) + 3.4, 540, 1700, 85, '#ff4fa3', -0.03)

def sh_sunrise(K, T, t, u):
    """Venus ground: orange rocky land; Sun rises on the WEST side (left); compass W / E"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    for i, col in enumerate(('#7a3a1a', '#a24f1f', '#c86a2a', '#e08a3a', '#f0a850', '#f6c26a')):
        T.flat(rect(-1500, -200 + i*230, 4100, 232), col)
    k = ease((u - 0.2)/2.2)
    sun(T, 250, 1300 - 420*k, 110)
    T.shape([(-200, 1250), (150, 1180), (400, 1240), (700, 1170), (1000, 1230), (1300, 1200), (1300, 2200), (-200, 2200)], '#8a4a2a', shadow='#6a3420', lw=8)
    for (x, y, s) in ((300, 1500, 1.0), (760, 1620, 1.3), (520, 1800, 0.8)):
        T.shape([(x - 70*s, y), (x - 30*s, y - 50*s), (x + 40*s, y - 40*s), (x + 80*s, y)], '#6a3420', lw=6)
    label(T.c, 'W', 160, 1420, 110, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    label(T.c, 'E', 920, 1420, 110, '#ffffff', 0, back((u - 0.5)/0.3, 1.5))
    arrow_k = back((u - 0.9)/0.3, 1.4)
    if arrow_k > 0.05: T.stroke([(380, 1050), (300, 1050 - 300*k + 160)], lw=12, col='#ffd43b', alpha=min(1, arrow_k))
    label(T.c, 'SUN RISES', 540, 330, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'IN THE WEST!', 540, 480, 120, '#ffd43b', 0.03, back((u - 0.3)/0.3, 1.5))

def sunrise_icon(T, t, u):
    k = ease((u - 0.2)/2.0)
    T.shape([(140, 1450), (940, 1450), (940, 1510), (140, 1510)], '#c86a2a', lw=6)
    sun(T, 220 + 640*k, 1390 - 200*math.sin(math.pi*k), 70)
    label(T.c, 'SUNRISE', 220, 1600, 60, '#ffffff', 0, back((u - 0.3)/0.3, 1.4))
    label(T.c, 'SUNRISE', 860, 1600, 60, '#ffffff', 0, back((u - 1.6)/0.3, 1.4))

def calendar(T, x, y, s, day):
    T.shape(rect(x - 120*s, y - 110*s, 240*s, 230*s), '#ffffff', lw=7)
    T.shape(rect(x - 120*s, y - 110*s, 240*s, 60*s), '#ff4757', lw=7)
    label(T.c, f'DAY {day}', x, y + 50*s, 62*s, '#1d1a2e', 0, 1.0)

def sh_longday(K, T, t, u):
    """parallel park: the Sun sits still, calendar flips DAY 1 -> DAY 60, Kiko still eating the same lunch"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.kiko(T, t, **pose('excited', 'point', x=280, look=(0.8, -0.4)))
    K.nova(T, t, **pose('smug', 'present', x=900))
    day = 1 + int(59*ease(clamp((u - 0.3)/2.6)))
    calendar(T, 540, 800, 1.35, day)
    T.shape(rect(330, 1450, 170, 110), '#47c2a0', lw=7); T.shape(rect(330, 1450, 170, 30), '#2f9a80', lw=6)
    label(T.c, 'DAYTIME =', 540, 330, 120, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, '2 MONTHS!', 540, 480, 130, '#ffd43b', 0.03, back((u - 0.3)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.stat(K.L(1), '243 DAYS', label_txt='ONE VENUS SPIN', sub='in Earth days', icon=spin_icon)
    K.custom(K.L(2), sh_orbit, sfx='swoop')
    K.kcu(K.L(3), par=False, emo='shock', gest='hands_head')
    K.custom(K.L(4), sh_sunrise, sfx='swoop')
    K.stat(K.L(5), '117 DAYS', label_txt='SUNRISE TO SUNRISE', sub='about, in Earth days', col='#ff8a2a', icon=sunrise_icon)
    K.verdict(K.L(6), 'IT DEPENDS!', col='#ffd43b', sub='spin: LONGER  ·  sunny day: SHORTER')
    K.hook(K.L(7), portal_line=7, portal_f=0.45)
    K.arrive(tag_text='WORLD #24 · SLOW-SPIN EARTH')
    K.custom(K.S(8) + 0.6, sh_longday, sfx='boing')
    K.end(K.L(9), poll=('VENUS DAYS', 'EARTH DAYS'))

def thumbnail(c, K):
    """'1 DAY > 1 YEAR?!' + shocked Kiko, big spinning Venus with backwards arrow, '243 DAYS!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#ffe9a8', '#2a1a5a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    venus(T, 700, 1250, 290, 0.0, spin=0.08)
    P = pose('shock', 'hands_head'); P.update(x=250, y=2300, s=1.7, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, '1 DAY LONGER', 540, 250, 135, max_w=1000)
    big_text(c, 'THAN 1 YEAR?!', 540, 450, 150, hl=0, hl_col='#ff4fa3', max_w=1010)
    emoji_burst(c, 820, 760, 120, '243 DAYS!', '#ff2d55', 0.15)
    arrow(c, 840, 900, 780, 1050, '#ffd43b', 26)
