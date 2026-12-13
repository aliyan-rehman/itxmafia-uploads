# SPINE: Kiko looks farther and farther up the night sky (Moon -> Sun -> Sirius -> Seven Sisters -> Andromeda) and a
# "LIGHT LEFT IN..." calendar rewinds farther each time a beam of light lands in Kiko's eye, so the faintest smudge in
# the sky turns out to be light that left long before modern humans existed.
"""EP59 - How OLD Is the Light You See at Night? (Short, FORMATS.md §4d LADDER, space / light family)
Format: §4d LADDER (5 hidden rungs at 0 s, oldest last). Mandatory K.punch frame 0 ('2.5 MILLION' /
'YEAR-OLD LIGHT?!' + the Andromeda smudge with a light beam reaching Kiko, all visible at 0.0 s) and a seamless
loop (loop=True, the last frame rebuilds frame 0 with MOON! / ANDROMEDA! poll chips).
Topic family: space / light. Yesterday's last Short was winter chemistry (salt melts ice), so this is a different family.
Experiment (one variable): REWINDING CALENDAR. In every rung a light beam travels from the object into Kiko's eye while a
'LIGHT LEFT...' calendar card rewinds (1.3 s ago -> 8 min ago -> 2018 -> ~1580 -> 2,500,000 years ago). Compare %
viewed and likes/views with the other ladders (Shooting star speed, Deepest divers, Coldest place, Highest hearing).
Gate score: curiosity 5 ('you are seeing the past'), relatable 4 (everyone looks at the Moon and stars), visual 4 (beam
into the eye + rewinding calendar), fact certainty 5 (NASA, ESA, PBS, AMNH, Smithsonian, StarDate, Science News),
freshness 3 (light-travel facts are known; our ladder with real 'left in' years is less common) = 21/25.
Facts (checked, 2+ sources each):
- Moonlight takes about 1.3 s to reach us: AMNH OLogy ('about 1.3 seconds'), PBS Seeing in the Dark ('1 and 1/3
  seconds'), ESA stellar distances table (1.28 light-seconds).
- Sunlight takes about 8 min 20 s: Smithsonian How Things Fly ('about 8 minutes and 20 seconds'), PBS ('8 and 1/3
  minutes'), ESA (499 light-seconds).
- Sirius, the brightest star in the night sky, is 8.6 light-years away: ESA (parallax, '8.6 light-years'); PBS
  ('roughly 9'). 2026 - 8.6 = light that left around 2018.
- Pleiades (Seven Sisters) about 444 light-years: Science News 2014 (VLBI, Science paper), ESA table 450 ly. So the light
  left around 1580, before the telescope was invented (1608).
- Andromeda Galaxy 2.5 million light-years, visible to the naked eye from a dark site, 'the farthest object that most
  people can see with their eyes alone': NASA Hubble Messier 31 page, StarDate, PBS. Modern humans (Homo sapiens) appeared
  about 300,000 years ago (Smithsonian Human Origins), so the light left long before modern humans.
Sources: NASA, ESA, PBS, AMNH, Smithsonian, StarDate, Science News.
No real people, no brands. Generic original drawings (Moon, Sun, star, cluster, galaxy smudge, calendar card)."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How old is the light you see at night?", cap="How OLD is the LIGHT you see at night?", gap=0.06),
    dict(who=N, text="Moonlight? One point three seconds old.", cap="MOONLIGHT? 1.3 SECONDS old.", gap=0.08),
    dict(who=N, text="Sunlight? Eight minutes old.", cap="SUNLIGHT? 8 MINUTES old.", gap=0.08),
    dict(who=N, text="Sirius, the brightest star? Its light left in twenty eighteen!",
         cap="SIRIUS, the brightest star? Its light left in 2018!", gap=0.08),
    dict(who=N, text="The Seven Sisters? About four hundred forty years. Before telescopes existed!",
         cap="The SEVEN SISTERS? About 440 YEARS: before TELESCOPES existed!", gap=0.08),
    dict(who=K_, text="And that faint smudge?", cap="And that faint SMUDGE?", gap=0.08),
    dict(who=N, text="The Andromeda galaxy. Two and a half million years old. Long before modern humans!",
         cap="The ANDROMEDA GALAXY: 2.5 MILLION years old. Long before MODERN HUMANS!", gap=0.1),
    dict(who=K_, text="Moon or Andromeda, what are you looking for tonight? Comment below!",
         cap="MOON or ANDROMEDA: what are YOU looking for tonight? Comment below!", gap=1.3),
]
META = dict(
    id='ep59_light_age', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How OLD Is the Light You See at Night? \U0001F300 #Swirlverse",
    description=("How old is the light you see at night? Every time you look up, you see the past! ✨\n"
                 "• The Moon: its light is about 1.3 seconds old\n"
                 "• The Sun: about 8 minutes 20 seconds old (never look straight at it!)\n"
                 "• Sirius, the brightest star: 8.6 light-years away, so its light left around 2018\n"
                 "• The Seven Sisters (Pleiades): about 444 light-years, so that light left around 1580, "
                 "before the telescope was invented\n"
                 "• The Andromeda Galaxy: 2.5 million light-years away, the farthest thing most people can see "
                 "with their eyes alone. Its light left long before modern humans existed (about 300,000 years ago).\n"
                 "Moon or Andromeda, what are you looking for tonight? Comment below \U0001F447\n\n"
                 "Sources: NASA, ESA, PBS, AMNH, Smithsonian, StarDate, Science News.\n\n"
                 "#shorts #science #space #stargazing #sciencefacts #swirlverse"),
    tags=['how old is the light we see', 'speed of light', 'light years', 'andromeda galaxy', 'seeing the past',
          'stargazing', 'night sky', 'pleiades', 'sirius', 'space facts', 'science shorts', 'science facts',
          'swirlverse', 'animation', 'what if'],
    topic="how old is the light you see at night / light-age ladder (Moon 1.3 s - AMNH, PBS, ESA; Sun 8 min 20 s - Smithsonian, PBS, ESA; Sirius 8.6 ly, light left ~2018 - ESA, PBS; Pleiades ~444 ly, left ~1580 before the telescope (1608) - Science News 2014, ESA; Andromeda 2.5 million ly, farthest naked-eye object, older than Homo sapiens ~300k yr - NASA, StarDate, PBS, Smithsonian)",
    category='space / light',
    hook="K.punch '2.5 MILLION' / 'YEAR-OLD LIGHT?!' + Andromeda smudge with a light beam into shocked Kiko's eye at frame 0 -> LIGHT LADDER wide with 5 hidden rungs -> one sky scene per rung: a beam travels from the object into stargazing Kiko's eye while the LIGHT LEFT calendar rewinds (1.3 s, 8 min, 2018, ~1580, 2,500,000 yrs ago) -> full ladder 'ANDROMEDA WINS!' -> Kiko: Moon or Andromeda? -> punch frame rebuilt with MOON! / ANDROMEDA! chips (loop=True)",
)
DROPS = []

GOLD = '#ffd43b'
BEAM = '#fff3a8'
# name, label value, calendar text, bar fraction (log of light age), bar colour
RUNGS = [
    ('THE MOON', '1.3 SECONDS', '1.3 SEC AGO', 0.10, '#dfe6ee'),
    ('THE SUN', '8 MINUTES', '8 MIN AGO', 0.28, '#ffb23b'),
    ('SIRIUS', '8.6 YEARS', '2018', 0.62, '#9fd8ff'),
    ('SEVEN SISTERS', '~440 YEARS', '~1580', 0.75, '#7f9bff'),
    ('ANDROMEDA', '2.5 MILLION YEARS', '2,500,000 YRS AGO', 1.0, '#e08cff'),
]
NR = len(RUNGS)
ROW_Y = [700, 880, 1060, 1240, 1420]
BX0, BX1 = 250, 1030
REVEAL = [None]*NR

# ------------------------------------------------------------------ helpers
def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()

def stars(T, t, n=70, seed=1, a=1.0, ymax=1920):
    for i in range(n):
        x = (i*137.5 + seed*41) % 1080; y = (i*263.1 + seed*29) % ymax
        tw = 0.6 + 0.4*math.sin(t*3 + i)
        T.dot(x, y, 2 + (i % 3), mixc('#000000', '#ffffff', a*tw))

def hill(T, col='#1d2a4a', sh='#121b33'):
    T.shape([(-40, 1560), (200, 1500), (540, 1530), (860, 1490), (1120, 1540), (1120, 1960), (-40, 1960)], col,
            shadow=sh, shade_dir=(0, 1), lw=8)

# ------------------------------------------------------------------ the 5 sky objects (original generic drawings)
def moon(T, t, x, y, s=1.0):
    T.glow(x, y, 150*s, '#fff8d8', rings=((1.6, 0.10), (1.25, 0.18)))
    T.shape(ellipse_pts(x, y, 150*s, 150*s), '#f2f0e4', shadow='#c9c6b4', lw=8*s)
    for (cx, cy, r) in ((-50, -40, 30), (45, 30, 40), (-20, 70, 20), (60, -60, 18)):
        T.shape(ellipse_pts(x + cx*s, y + cy*s, r*s, r*s), '#d8d4c2', lw=4*s)

def sun(T, t, x, y, s=1.0):
    for i in range(14):
        a = i*math.pi/7 + t*0.3
        T.stroke([(x + 190*s*math.cos(a), y + 190*s*math.sin(a)), (x + 250*s*math.cos(a), y + 250*s*math.sin(a))],
                 lw=14*s, col='#ffd43b')
    T.glow(x, y, 160*s, '#ffcf40', rings=((1.5, 0.15), (1.2, 0.3)))
    T.shape(ellipse_pts(x, y, 160*s, 160*s), '#ffd43b', shadow='#ff9f1c', lw=8*s)

def bright_star(T, t, x, y, s=1.0, col='#cfeaff'):
    tw = 1.0 + 0.12*math.sin(t*9)
    T.glow(x, y, 40*s*tw, col, rings=((3.0, 0.12), (2.0, 0.3), (1.4, 0.6)))
    for a in (0, math.pi/2):
        T.shape([(x + 170*s*tw*math.cos(a), y + 170*s*tw*math.sin(a)), (x + 14*s*math.cos(a + math.pi/2), y + 14*s*math.sin(a + math.pi/2)),
                 (x - 170*s*tw*math.cos(a), y - 170*s*tw*math.sin(a)), (x - 14*s*math.cos(a + math.pi/2), y - 14*s*math.sin(a + math.pi/2))],
                '#ffffff', lw=0, line=False)
    T.dot(x, y, 26*s, '#ffffff')

SIS = [(-120, -40), (-60, -90), (10, -55), (70, -110), (120, -30), (40, 30), (-40, 50)]
def cluster(T, t, x, y, s=1.0):
    T.glow(x, y, 160*s, '#5f7bff', rings=((1.6, 0.06), (1.2, 0.1)))
    for i, (dx, dy) in enumerate(SIS):
        tw = 1.0 + 0.15*math.sin(t*6 + i*1.7)
        T.glow(x + dx*s, y + dy*s, 14*s*tw, '#bcd4ff', rings=((2.4, 0.2), (1.5, 0.5)))
        T.dot(x + dx*s, y + dy*s, 12*s*tw, '#ffffff')

def galaxy(T, t, x, y, s=1.0, k=1.0):
    """faint tilted oval smudge (a spiral galaxy seen at an angle)"""
    for j in range(6):
        rr = (330 - j*50)*s
        T.shape(ellipse_pts(x, y, rr, rr*0.34, 48), mixc('#4a2f8f', '#ffe9c8', j/5.0), lw=0, line=False, alpha=0.28*k)
    T.glow(x, y, 30*s, '#fff1d6', rings=((3.0, 0.25*k), (2.0, 0.45*k), (1.4, 0.8*k)))

OBJ = [moon, sun, bright_star, cluster, galaxy]

def icon(T, t, i, x, y):
    if i == 0: T.shape(ellipse_pts(x, y, 46, 46), '#f2f0e4', lw=5)
    elif i == 1: T.shape(ellipse_pts(x, y, 46, 46), '#ffd43b', shadow='#ff9f1c', lw=5)
    elif i == 2:
        T.shape([(x, y - 55), (x + 10, y - 10), (x + 55, y), (x + 10, y + 10), (x, y + 55), (x - 10, y + 10), (x - 55, y), (x - 10, y - 10)], '#ffffff', lw=4)
    elif i == 3:
        for (dx, dy) in SIS: T.dot(x + dx*0.33, y + dy*0.33 + 10, 7, '#bcd4ff')
    else:
        T.shape(ellipse_pts(x, y, 58, 22), '#c9a8ff', lw=4, alpha=0.9); T.dot(x, y, 10, '#fff1d6')

# ------------------------------------------------------------------ light beam + calendar card + stargazing Kiko
EYE = (330, 1265)   # Kiko's eye area in the rung scenes (Kiko at x=300, y=1640, s=0.62, looking up-right)

def beam(T, t, x0, y0, x1, y1, f):
    """a dashed light path from the object, with a glowing photon that travels along it (f: 0 -> 1)"""
    f = clamp(f)
    n = 16
    for j in range(n):
        a, b = j/n, (j + 0.5)/n
        if a > f: break
        b = min(b, f)
        T.stroke([(x0 + (x1 - x0)*a, y0 + (y1 - y0)*a), (x0 + (x1 - x0)*b, y0 + (y1 - y0)*b)], lw=10, col=BEAM, alpha=0.85)
    px, py = x0 + (x1 - x0)*f, y0 + (y1 - y0)*f
    T.glow(px, py, 18, '#fffbe0', rings=((3.0, 0.25), (2.0, 0.45), (1.4, 0.9)))
    T.dot(px, py, 14, '#ffffff')
    if f >= 0.999:   # arrival sparkle at the eye
        for i in range(8):
            a = i*math.pi/4 + t*2
            T.stroke([(x1 + 30*math.cos(a), y1 + 30*math.sin(a)), (x1 + 52*math.cos(a), y1 + 52*math.sin(a))], lw=6, col=BEAM)

def calendar(T, txt, k, x=790, y=1330, flip=0.0):
    """'LIGHT LEFT' card; flip > 0 shakes the page while it rewinds"""
    if k <= 0.01: return
    c = T.c
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    T.shape(rect(x - 250, y - 150, 500, 300), '#fffaf0', shadow='#e3d9c4', lw=8)
    T.shape(rect(x - 250, y - 150, 500, 90), '#ff4f6a', lw=8)
    for rx in (-150, 150):
        T.shape(ellipse_pts(x + rx, y - 150, 18, 30), '#5a6274', lw=5)
    label(c, 'LIGHT LEFT', x, y - 88, 52, '#ffffff', 0, 1.0, FONT, 7)
    sz = 96 if len(txt) <= 6 else (70 if len(txt) <= 11 else 52)
    jig = 8*math.sin(flip*60)*(1 if flip > 0 else 0)
    label(c, txt, x + jig, y + 70, sz, '#3a6fe8', 0, 1.0)
    c.restore()

def rewind_text(i, f):
    """the calendar value while it rewinds (f 0 -> 1)"""
    if i == 0: return '%.1f SEC AGO' % (1.3*clamp(f)) if f < 1 else '1.3 SEC AGO'
    if i == 1: return '%d MIN AGO' % max(1, round(8*clamp(f))) if f < 1 else '8 MIN AGO'
    if i == 2: return str(int(round(2026 - 8*clamp(f))))
    if i == 3: return '~' + str(int(round((2026 - 446*clamp(f))/10)*10)) if f < 1 else '~1580'
    v = int(2500000*clamp(f)**2)
    return '{:,} YRS AGO'.format(v) if f < 1 else '2,500,000 YRS AGO'

def gazer(K, T, t, emo='excited', gest='rest', x=300, y=1640, s=0.62, look=(0.7, -0.8), **kw):
    K.kiko(T, t, **pose(emo, gest, x=x, y=y, s=s, look=look, **kw))

# ------------------------------------------------------------------ the ladder
def rung_fill(i, t):
    r = REVEAL[i]
    if r is None or t < r: return 0.0
    return ease((t - r)/0.9)

def ladder(T, t, focus=None, show_title=True):
    c = T.c
    for i, (name, lab_, cal, frac, col) in enumerate(RUNGS):
        y = ROW_Y[i]
        f = rung_fill(i, t)
        hl = focus == i
        T.shape(rect(BX0, y - 66, BX1 - BX0, 132), '#0b1530' if not hl else '#2a1f5a', lw=8)
        if f > 0.01:
            w = max((BX1 - BX0)*frac*f, 18)
            T.shape(rect(BX0, y - 66, w, 132), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=7)
        X, Y = T.xf((BX0 + 390, y + 40))
        txt = lab_ if f > 0 else '???'
        label(c, txt, X, Y, (60 if len(txt) < 12 else 50)*T.z, '#ffffff' if f > 0 else GOLD, -0.02, 1.0, FONT, 9*T.z)
        nX, nY = T.xf((BX0 + 390, y - 22))
        label(c, name, nX, nY, max(48*T.z, 48), GOLD if hl else '#ffffff', 0, 1.0, FONT, 8*T.z)
        icon(T, t, i, 135, y)
    if show_title:
        label(c, 'THE LIGHT LADDER', 540, 300, 100, '#ffffff', -0.03, 1.0)
        label(c, 'HOW OLD IS IT?', 540, 440, 76, GOLD, 0.02, 1.0, FONT, 9)

def ladder_bg(T, t):
    grad(T.c, '#1a2f6f', '#03061a')
    stars(T, t, 50, 9, 0.6)

# ------------------------------------------------------------------ shots
def punch_hero(T, t, x, y, k):
    """frame-0 hero: the Andromeda smudge over a starry hill, a beam already reaching Kiko's eye"""
    stars(T, t, 60, 4, 0.9, 1500)
    galaxy(T, t, 600, 820, 1.15*k)
    hill(T)
    beam(T, t, 600, 820, 680, 1400, 1.0)

PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.5, -0.8))

def punch_shot(K, t0):
    K.punch(t0, '2.5 MILLION', sub='YEAR-OLD LIGHT?!', hero=punch_hero, bg=('#2a3f9a', '#03061a'),
            kiko_pose=PUNCH_KIKO)

def sh_wide(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    ladder(T, t)

OBJ_POS = [(790, 760, 0.9), (800, 900, 0.8), (800, 780, 1.0), (790, 780, 1.1), (720, 800, 0.95)]

def make_rung(i):
    """night sky over a hill: the object, a light beam into Kiko's eye, and the LIGHT LEFT calendar rewinding"""
    def fn(K, T, t, u):
        name, lab_, cal, frac, col = RUNGS[i]
        r = REVEAL[i] if REVEAL[i] is not None else t + 1
        t0 = t - u
        if i == 1:
            grad(T.c, '#ff9a5a', '#4a2f6f')        # evening: the Sun low over the hill
        else:
            grad(T.c, ['#14235a', '', '#0d1640', '#0a1033', '#070a24'][i], '#020414')
            stars(T, t, 70, 3 + i, 0.9, 1500)
        T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
        ox, oy, os_ = OBJ_POS[i]
        OBJ[i](T, t, ox, oy, os_)
        hill(T, '#2a2a4a' if i == 1 else '#1d2a4a')
        # beam travels while the line plays, landing at the reveal
        bf = clamp((t - t0 - 0.2)/max(0.3, r - t0 - 0.2))
        beam(T, t, ox - 60, oy + 40, EYE[0] + 40, EYE[1], bf)
        T.cx, T.cy, T.z = 540, 960, 1.0
        if i == 1:
            gazer(K, T, t, 'proud', 'rest')         # eyes closed: never stare at the Sun
            label(T.c, 'NEVER STARE AT THE SUN!', 540, 560, 56, '#ffffff', 0, 1.0, FONT, 8)
        else:
            gazer(K, T, t, 'shock' if i == 4 and t >= r else 'excited', 'hands_head' if i == 4 and t >= r else 'rest')
        # calendar rewinds as the beam travels, then lands on the true value
        rf = clamp((t - t0 - 0.2)/max(0.3, r - t0 - 0.2))
        calendar(T, rewind_text(i, rf), back((u - 0.05)/0.3, 1.6), flip=(t if rf < 1 else 0))
        if t >= r:
            kk = back((t - r)/0.3, 1.7)
            label(T.c, lab_, 540, 300, 140 if len(lab_) < 11 else 96, col, -0.04, kk)
        else:
            label(T.c, '???', 540, 300, 140, GOLD, -0.04, 1.0)
        label(T.c, name, 540, 450, 80, '#ffffff', 0.02, 1.0, FONT, 9)
    return fn

def sh_smudge(K, T, t, u):
    """Kiko points at the faint smudge (Andromeda before it is named)"""
    grad(T.c, '#070a24', '#020414')
    stars(T, t, 80, 11, 0.9, 1500)
    T.cx, T.cy, T.z = 540 + 60*ease(u/1.5), 900, 1.0 + 0.15*ease(u/1.5)
    galaxy(T, t, 720, 800, 0.95, 0.7)
    hill(T)
    T.cx, T.cy, T.z = 540, 960, 1.0
    gazer(K, T, t, 'confused', 'point', look=(0.8, -0.8), face=-1)
    label(T.c, 'WHAT IS THAT?', 540, 300, 120, GOLD, -0.03, back((u - 0.05)/0.3, 1.6))

def sh_full(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ladder(T, t, focus=4, show_title=False)
    label(T.c, 'ANDROMEDA WINS!', 540, 300, 112, '#e08cff', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OLDER THAN HUMANS!', 540, 440, 76, '#ffffff', 0.02, back((u - 0.35)/0.3, 1.6), FONT, 9)

def sh_choice(K, T, t, u):
    grad(T.c, '#14235a', '#020414')
    stars(T, t, 70, 13, 0.9, 1500)
    T.cx, T.cy, T.z = 540, 960, 1.0
    moon(T, t, 270, 860, 0.75)
    galaxy(T, t, 810, 860, 0.6)
    hill(T)
    label(T.c, 'MOON', 270, 600, 90, '#f2f0e4', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OR', 540, 760, 70, '#ffffff', 0, back((u - 0.25)/0.3, 1.6))
    label(T.c, 'ANDROMEDA?', 800, 600, 76, '#e08cff', 0.04, back((u - 0.45)/0.3, 1.6))
    gazer(K, T, t, 'excited', 'shrug', x=540, y=1660, s=0.62, look=(0, -0.6))

def shots(K):
    for i in range(4):
        REVEAL[i] = K.at(i + 1, 0.62)
    REVEAL[4] = K.at(6, 0.4)
    punch_shot(K, 0.0)
    K.custom(1.3, sh_wide, sfx='swoop')
    K.custom(K.at(1, 0.12), make_rung(0), sfx='whistle_up')
    for i in range(1, 4):
        K.custom(K.L(i + 1), make_rung(i), sfx='whistle_up')
    K.custom(K.L(5), sh_smudge, sfx='boing')
    K.custom(K.L(6), make_rung(4), sfx='whistle_up')
    K.custom(K.at(6, 0.8), sh_full, sfx='swoop')
    K.custom(K.L(7), sh_choice, sfx='swoop')
    for r in REVEAL:
        K.sfx += [(r, 'pop2', 0.24), (r + 0.85, 'chime', 0.16)]
    # LOOP ending: rebuild the punch frame; it runs back to its exact frame-0 state at the end; poll chips bottom-left
    t_end = K.at(7, 0.6)
    punch_shot(K, t_end)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 270, 1380, 'MOON!', '#8a96a8', k1)
        poll_chip(T.c, 330, 1520, 'ANDROMEDA!', '#a64fd8', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'YOU SEE THE PAST?' + '2.5 MILLION YEARS!' + Andromeda + beam + shocked Kiko (as in the video)"""
    burst(c, W, H, 540, 1150, '#2a3f9a', '#03061a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    punch_hero(T, 0.3, 540, 860, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=760, y=1930, s=1.0))
    big_text(c, 'YOU SEE THE PAST?', 540, 240, 120, max_w=1010)
    big_text(c, '2.5 MILLION YEARS!', 540, 410, 120, hl=0, hl_col='#e08cff', max_w=1010)
    emoji_burst(c, 300, 1150, 170, 'REALLY?!', '#ff5a1f', -0.12)
