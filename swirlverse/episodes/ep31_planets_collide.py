"""EP31 - What if two planets COLLIDED? (Short, WHAT IF format, built with shortkit)
Format: WHAT IF (portal). Last 3 Shorts were IS IT TRUE?, IS IT TRUE?, WHY, so a portal Short mixes the week.
Topic family: space / planets (today's 07:30 Short was animals / reindeer eyes).
Audience: FORMATS.md section 4c "what if binary planets collide" (high priority viewer search words); search title.
Twist: it already HAPPENED - the giant impact (Theia) made our Moon. Parallel world: Theia missed, so Earth has no Moon.
Gate score: curiosity 5 ("it already happened?!"), relatable 4 (everyone knows the Moon, tides, seasons), visual 5 (planet
smash, debris ring clumping into the Moon, moonless night, tiny tides, wobbling Earth), fact certainty 4 (leading theory,
told as "scientists think"; no-Moon effects kept qualitative), freshness 3 (planet-collision what-ifs are common; our angle is
"it already happened to us" + the no-Moon world) = 21/25.
Facts (checked):
- About 4.5 billion years ago a Mars-sized body (named Theia) hit the young Earth; debris from the impact formed the Moon.
  This giant-impact idea is the leading explanation (NASA Science "Moon formation", UChicago explainer, Space.com).
- NASA Ames 2022 supercomputer simulations (Kegerreis et al., Astrophysical Journal Letters) suggest the Moon may have formed
  within hours of the impact (NASA Ames news, Live Science "may have formed in just 5 hours").
- The Moon causes most of Earth's ocean tides; its tide-raising pull is about twice the Sun's (NOAA Ocean Service / NASA).
- The Moon moderates the wobble of Earth's axis, giving a more stable climate (NASA Science "Earth's Moon"); without it the
  tilt could vary much more (said as "could").
- Moonless nights are darker (no moonlight) - common sense, kept simple.
Sources: NASA Science (Moon formation; Earth's Moon), NASA Ames (2022 simulation), University of Chicago explainer,
Space.com, Live Science, NOAA.
No real people, no brands. Generic cartoon planets."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What if two planets crashed into each other?", cap="What if two PLANETS collided?", gap=0.25),
    dict(who=N, text="It already happened, and it made our Moon!", cap="It already HAPPENED... and it made our MOON!", gap=0.3),
    dict(who=N, text="In our world, four and a half billion years ago, a Mars-sized planet called Theia smashed into baby Earth.",
         cap="In our world, 4.5 BILLION years ago, a Mars-sized planet called THEIA smashed into baby Earth.", gap=0.3),
    dict(who=N, text="The splash of hot rock became the Moon, maybe in just a few hours!",
         cap="The splash of hot rock became the Moon... maybe in just a few HOURS!", gap=0.3),
    dict(who=N, text="But in this parallel world, Theia missed.", cap="But in this parallel world, Theia MISSED.", gap=0.3),
    dict(who=K_, text="No Moon? The nights are so dark!", cap="No Moon? The nights are SO dark!", gap=0.3),
    dict(who=N, text="Ocean tides get much smaller, because the Moon makes most of the pull.",
         cap="Ocean tides get much SMALLER, because the Moon makes most of the pull.", gap=0.3),
    dict(who=N, text="And without the Moon to steady it, Earth's tilt could wobble a lot more, so seasons could go wild.",
         cap="And without the Moon to steady it, Earth's tilt could WOBBLE a lot more... wild seasons!", gap=0.35),
    dict(who=N, text="Moon Earth, or no-Moon Earth? Comment below. A new parallel world, every day.", gap=1.6),
]
NIGHT = palette(PAR, sky=bands('#05031a', '#2a1f5c'), moons=False, sun=False)
META = dict(
    id='ep31_planets_collide', our_set='park', par_set='park', par_palette=NIGHT,
    title="What If Two Planets COLLIDED? \U0001F300 #Swirlverse",
    description=("What if two planets collided? It already happened! About 4.5 billion years ago a Mars-sized planet "
                 "called Theia smashed into baby Earth, and the splash of hot rock became our MOON, maybe in just a few "
                 "hours. \U0001F315 But in this parallel world, Theia missed: no Moon, darker nights, much smaller tides, "
                 "and a wobblier Earth.\nMoon Earth or no-Moon Earth? Comment below \U0001F447\n\n"
                 "Real science: the giant-impact idea is the leading explanation for the Moon's origin. NASA supercomputer "
                 "simulations (2022) suggest the Moon may have formed within hours. The Moon makes most of our ocean tides "
                 "and helps keep Earth's tilt steady. Sources: NASA Science, NASA Ames, University of Chicago, NOAA.\n\n"
                 "#shorts #science #whatif #space #moon #swirlverse"),
    tags=['what if two planets collided', 'what if planets collide', 'planet collision', 'theia', 'how the moon formed',
          'giant impact', 'what if there was no moon', 'what if', 'space facts', 'science shorts', 'moon',
          'parallel world', 'swirlverse', 'animation'],
    topic='what if two planets collided / giant impact Theia made the Moon (Mars-sized Theia hit baby Earth ~4.5 billion years ago, debris became the Moon maybe within hours - NASA 2022 sim; no-Moon world: darker nights, much smaller tides, tilt could wobble more)',
    category='space / planets',
    hook='two planets rushing together cold open -> FLASH -> debris ring clumps into the MOON by s4 -> Theia hits lava baby Earth -> HOURS?! stat -> portal -> moonless dark night -> tides split -> wobbling Earth -> poll',
)
DROPS = []

SEA, SEA_SH, LAND, LAND_SH = '#3d7bfd', '#2a56c0', '#47c2a0', '#2f9a80'
LAVA, LAVA_SH = '#ff8a3c', '#d9542a'
TH, TH_SH = '#c9785a', '#9a5040'
MOON, MOON_SH = '#e9e4d4', '#bdb5a0'
BLOBS = [(0.0, -0.35, 0.42, 0.30), (0.9, 0.1, 0.38, 0.45), (1.9, -0.15, 0.50, 0.35), (2.8, 0.35, 0.30, 0.25),
         (3.7, -0.4, 0.35, 0.22), (4.6, 0.15, 0.45, 0.40), (5.5, -0.05, 0.30, 0.30)]

def space_bg(T, seed=5, n=110):
    T.flat(rect(-1500, -1500, 4100, 5000), '#120a2e')
    rng = np.random.default_rng(seed)
    for i in range(n): T.dot(rng.uniform(-200, 1280), rng.uniform(-200, 2120), rng.uniform(1.5, 4), '#ffffff')

def globe(T, x, y, r, rot, lava=0.0):
    """cartoon Earth with generic land blobs; lava 0..1 turns it into a glowing young Earth"""
    T.glow(x, y, r, mixc('#9fd0ff', '#ffb070', lava), rings=((1.22, 0.10), (1.1, 0.15)))
    T.shape(ellipse_pts(x, y, r, r, 56), mixc(SEA, LAVA, lava), shadow=mixc(SEA_SH, LAVA_SH, lava), shade_dir=(1, 0.4), shade_w=0.28, lw=max(4, r*0.03))
    for lon, lat, w, h in BLOBS:
        a = lon + rot; ca, sa = math.cos(a), math.sin(a)
        if ca < 0.18: continue
        bx = x + r*0.82*sa*math.sqrt(max(0, 1 - lat*lat)); by = y + r*lat*0.9
        T.shape(ellipse_pts(bx, by, r*w*0.5*ca, r*h*0.5, 24), mixc(LAND, '#5a2a2a', lava), shadow=mixc(LAND_SH, '#3a1a1a', lava),
                shade_dir=(1, 0.4), shade_w=0.3, lw=max(3, r*0.022))

def ball(T, x, y, r, col, sh, craters=True):
    T.shape(ellipse_pts(x, y, r, r, 48), col, shadow=sh, shade_dir=(1, 0.45), shade_w=0.3, lw=max(4, r*0.035))
    if craters:
        for dx, dy, cr in ((-0.35, -0.3, 0.18), (0.25, 0.2, 0.14), (-0.1, 0.45, 0.1), (0.4, -0.35, 0.09)):
            T.shape(ellipse_pts(x + dx*r, y + dy*r, cr*r, cr*r, 16), sh, lw=max(2, r*0.02))

def boom(T, x, y, k, r=300):
    """impact flash: rings + spikes, k 0..1 (grows then fades)"""
    if k <= 0 or k >= 1: return
    a = 1 - k
    T.glow(x, y, r*(0.4 + 0.8*k), '#fff2a0')
    T.shape(ellipse_pts(x, y, r*(0.3 + 0.9*k), r*(0.3 + 0.9*k), 40), '#ffe066', lw=8, alpha=a)
    T.shape(ellipse_pts(x, y, r*(0.15 + 0.5*k), r*(0.15 + 0.5*k), 40), '#ffffff', lw=6, alpha=a)
    for i in range(10):
        ang = i*math.pi/5 + 0.3
        T.stroke([(x + math.cos(ang)*r*0.4*(0.5 + k), y + math.sin(ang)*r*0.4*(0.5 + k)),
                  (x + math.cos(ang)*r*(0.7 + 0.7*k), y + math.sin(ang)*r*(0.7 + 0.7*k))], lw=12, col='#ff8a3c', alpha=a)

def debris(T, x, y, R, t, clump, n=36):
    """ring of hot rocks around Earth; clump 0..1 pulls them into one Moon"""
    mx, my = x + R, y - R*0.15
    for i in range(n):
        ang = i*2*math.pi/n + t*0.9
        px, py = x + math.cos(ang)*R, y + math.sin(ang)*R*0.32
        px += (mx - px)*clump; py += (my - py)*clump
        T.dot(px, py, 10 + 6*math.sin(i*1.7), mixc('#ffb070', MOON, clump))
    if clump > 0.4:
        k = back((clump - 0.4)/0.5, 1.6)
        ball(T, mx, my, 95*k, MOON, MOON_SH)

def sh_cold(K, T, t, u):
    """two planets rush together, FLASH at about 1.9 s; Kiko shocked"""
    T.cx, T.cy, T.z = 540, 980, 1.1 - 0.06*ease(u/2.0)
    space_bg(T)
    m = ease(u/1.9)
    if u < 1.95:
        globe(T, 260 + 170*m, 820, 210, 0.3*u)
        ball(T, 900 - 260*m, 760 + 40*m, 130, TH, TH_SH)
    else:
        globe(T, 440, 820, 220, 0.3*u, lava=clamp((u - 1.9)/0.4))
    boom(T, 590, 800, (u - 1.85)/0.9, 380)
    K.kiko(T, t, **pose('shock', 'hands_head', x=230, y=1760, look=(0.8, -0.4), jit=jitter(t, 3)))
    K.nova(T, t, **pose('smug', 'hips', x=880, y=1760))
    label(T.c, 'TWO PLANETS', 540, 320, 120, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'COLLIDE?!', 540, 470, 150, '#ff4fa3', 0.03, back((u - 0.25)/0.3, 1.6))

def sh_moon(K, T, t, u):
    """the hero reveal: hot debris ring around Earth clumps into the MOON (Moon visible by about second 4)"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.02*u
    space_bg(T, 9)
    globe(T, 430, 1100, 260, 0.2*u, lava=1 - 0.5*ease(u/2.5))
    debris(T, 430, 1100, 430, t, ease((u - 0.5)/1.3))
    label(T.c, 'IT ALREADY', 540, 300, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'HAPPENED!', 540, 440, 130, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.5))
    k = back((u - 1.5)/0.3, 1.5)
    label(T.c, '= OUR MOON!', 700, 1520, 110, '#ffffff', -0.03, k)

def sh_theia(K, T, t, u):
    """4.5 billion years ago: Theia flies in and smacks the glowing baby Earth, splash of rock"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.03*u
    space_bg(T, 11)
    hit = 3.0
    m = ease(u/hit)
    globe(T, 430, 1150, 300, 0.15*u, lava=0.75 if u < hit else 1.0)
    if u < hit + 0.1:
        tx, ty = 1050 - 430*m, 600 + 330*m
        ball(T, tx, ty, 150, TH, TH_SH)
        label(T.c, 'THEIA', min(tx, 880), ty - 200, 80, '#ffb070', 0.05, back((u - 0.6)/0.3, 1.5))
        label(T.c, '(MARS-SIZED)', min(tx, 880), ty - 125, 40, '#ffffff', 0, back((u - 0.9)/0.3, 1.5), FONT, 6)
    boom(T, 640, 950, (u - hit + 0.1)/1.0, 360)
    if u > hit:
        for i in range(16):
            ang = -0.9 + i*0.14; d = 120 + 520*ease((u - hit)/1.3)
            T.dot(640 + math.cos(ang)*d, 950 + math.sin(ang)*d*0.8, 14 - (i % 3)*3, '#ffb070')
    label(T.c, '4.5 BILLION', 540, 300, 120, '#ffd43b', -0.03, back(u/0.3, 1.5))
    label(T.c, 'YEARS AGO', 540, 440, 110, '#ffffff', 0.03, back((u - 0.2)/0.3, 1.5))
    label(T.c, 'BABY EARTH', 380, 1530, 70, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))

def moon_icon(T, t, u):
    debris(T, 540, 1500, 330, t, ease((u - 0.3)/1.6), n=28)

def sh_dark(K, T, t, u):
    """moonless parallel world: dark night, an empty dotted circle where the Moon should be, Kiko with a torch"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    K.world(T, t, True)
    T.flat(rect(-1500, -1500, 4100, 5000), '#05031a', alpha=0.45)
    k = back((u - 0.3)/0.4, 1.4)
    for i in range(20):
        a = i*math.pi/10 + 0.2*t
        T.dot(800 + math.cos(a)*95*k, 300 + math.sin(a)*95*k, 7, '#c9b8ff')
    label(T.c, '?', 800, 330, 120, '#c9b8ff', 0.05, k)
    beam = 0.5 + 0.5*math.sin(t*3)
    T.shape([(360, 1500), (1080, 1180 + 120*beam), (1080, 1560 + 120*beam)], '#fff6b0', lw=0, alpha=0.25)
    K.kiko(T, t, **pose('worried', 'point', x=300, look=(0.8, -0.4), jit=jitter(t, 3)))
    K.nova(T, t, **pose('neutral', 'hips', x=860))
    label(T.c, 'NO MOON =', 400, 300, 105, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'DARK NIGHTS!', 450, 450, 115, '#4fd8ff', 0.03, back((u - 0.3)/0.3, 1.5))

def tide_panel(T, t, x0, w, amp, col_bg):
    T.flat(rect(x0, -500, w, 3000), col_bg)
    T.shape([(x0, 1500), (x0 + w, 1250), (x0 + w, 2500), (x0, 2500)], '#f2d6a8', shadow='#d9b880', lw=6)
    lvl = 1300 - amp*math.sin(t*2.2)
    pts = [(x0 + i*w/12, lvl + 14*math.sin(i*1.3 + t*5)) for i in range(13)] + [(x0 + w, 2500), (x0, 2500)]
    T.shape(pts, '#3d8fe0', shadow='#2a66b0', shade_dir=(0, 1), shade_w=0.3, lw=6, alpha=0.95)
    T.stroke([(x0 + 40, 1300 - amp), (x0 + w - 40, 1300 - amp)], lw=5, col='#ffffff', alpha=0.6)
    T.stroke([(x0 + 40, 1300 + amp), (x0 + w - 40, 1300 + amp)], lw=5, col='#ffffff', alpha=0.6)

def sh_tides(K, T, t, u):
    """split: our world big tide range (with Moon) vs no-Moon world small tide range"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    tide_panel(T, t, -500, 1040, 210, '#7fb8f0')
    tide_panel(T, t, 540, 1100, 70, '#2a1f5c')
    T.stroke([(540, -500), (540, 2500)], lw=10, col='#ffffff')
    ball(T, 300, 760, 70, MOON, MOON_SH)
    label(T.c, 'OUR WORLD', 270, 580, 70, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'NO MOON', 810, 580, 70, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.5))
    label(T.c, 'BIG TIDES', 270, 1560, 70, '#ffffff', 0, back((u - 0.6)/0.3, 1.5))
    label(T.c, 'TINY TIDES', 810, 1560, 70, '#4fd8ff', 0, back((u - 1.0)/0.3, 1.5))
    label(T.c, 'TIDES SHRINK!', 540, 330, 120, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))

def sh_wobble(K, T, t, u):
    """Earth with its axis rocking more and more, sun / snow icons flipping = wild seasons"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    space_bg(T, 21)
    amp = 0.4 + 0.35*ease(u/2.5)
    a = amp*math.sin(t*2.6)
    cx, cy, r = 540, 1150, 300
    globe(T, cx, cy, r, 0.4*t)
    dx, dy = math.sin(a)*r*1.35, -math.cos(a)*r*1.35
    T.stroke([(cx - dx, cy - dy), (cx + dx, cy + dy)], lw=12, col='#ff4fa3')
    T.dot(cx + dx, cy + dy, 16, '#ff4fa3')
    hot = math.sin(t*2.6) > 0
    if hot:
        T.glow(180, 1650, 70, '#fff6b0'); T.shape(ellipse_pts(180, 1650, 70, 70, 30), '#ffe066', shadow='#ffc93c', lw=6)
    else:
        for i in range(3):
            ang = i*math.pi/3
            T.stroke([(900 - math.cos(ang)*75, 1650 - math.sin(ang)*75), (900 + math.cos(ang)*75, 1650 + math.sin(ang)*75)], lw=12, col='#bfe8ff')
    label(T.c, 'TILT WOBBLES', 540, 300, 115, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'WILD SEASONS!', 540, 450, 115, '#ffd43b', 0.03, back((u - 0.5)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_moon, sfx='swoop')
    K.custom(K.L(2), sh_theia, sfx='swoop')
    K.stat(K.L(3), 'HOURS?!', label_txt='TO BUILD THE MOON', sub='NASA supercomputer simulation (2022)', col='#ffb070', icon=moon_icon)
    K.hook(K.L(4), portal_line=4, portal_f=0.55)
    K.arrive(tag_text='WORLD #31 · THEIA MISSED', hold=1.2)
    K.custom(K.S(5) + 0.5, sh_dark, sfx='boing')
    K.custom(K.L(6), sh_tides, sfx='swoop')
    K.custom(K.L(7), sh_wobble, sfx='swoop')
    K.end(K.L(8), poll=('MOON EARTH', 'NO-MOON EARTH'))

def thumbnail(c, K):
    """'PLANETS COLLIDED?!' + shocked Kiko, planet smash with a flash, 'IT MADE OUR MOON!' sticker (all in the video)"""
    burst(c, W, H, 600, 1150, '#ffb070', '#2a1040', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    globe(T, 520, 1230, 290, 0.3, lava=0.0)
    ball(T, 850, 980, 150, TH, TH_SH)
    boom(T, 740, 1060, 0.22, 220)
    ball(T, 860, 1560, 85, MOON, MOON_SH)
    P = pose('shock', 'hands_head'); P.update(x=230, y=2300, s=1.6, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'TWO PLANETS', 540, 250, 135, max_w=1000)
    big_text(c, 'COLLIDED?!', 540, 440, 155, hl=0, hl_col='#ff4fa3', max_w=1010)
    emoji_burst(c, 820, 700, 170, ' ', '#3a8fd8', 0.12)
    label(c, 'IT MADE', 820, 680, 62, '#ffffff', 0.12, 1.0)
    label(c, 'OUR MOON!', 815, 755, 66, '#ffe066', 0.12, 1.0)
    arrow(c, 1000, 1700, 950, 1600, '#ffd43b', 28)
