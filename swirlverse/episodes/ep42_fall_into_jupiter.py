# SPINE: a real NASA probe, then Kiko in a magic suit, sink down Jupiter's depth ladder, so every rung is hotter and more
# crushing (106,000 mph clouds -> probe lost at 58 min -> air turns liquid -> liquid metal -> a 20,000 C core) and there is
# never any ground to land on.
"""EP42 - What happens if YOU fall into Jupiter? (Short, FORMATS.md §4d LADDER + 'YOU' EXTREME combined, no portal)
Topic family: space / planets (last space Short was 12-03). Yesterday's last Short: winter physics (tongue on a frozen
pole); the Short before: animals / sleep ladder.
Experiment (one variable): first Short that COMBINES the two §4d shapes - a 'What Happens If YOU...' title with a hidden
depth LADDER at frame 0 (5 rungs, all '?'), revealed rung by rung as the faller sinks through them (show it happening).
Gate score: curiosity 5 (is there a bottom?), relatable 3, visual 5 (layer ladder + falling Kiko + probe), fact certainty 4
(NASA mission page + NASA quick-look summary; Juno mission site + The Conversation/Space.com + EarthSky), freshness 3
(Jupiter dives exist; our angle = real Galileo-probe numbers as the first rungs + live depth ladder) = 20/25.
Facts (checked, 2+ sources each):
- Galileo probe entered Jupiter's atmosphere on 7 Dec 1995 at about 106,000 mph (~170,000 km/h, ~47 km/s)
  (NASA science.nasa.gov Galileo probe page; NASA quick-look science summary 1996).
- It sent data for about 58 minutes (57.6 min) before heat and pressure ended it; at the last signal the pressure was about
  23 bar (22.7 atm = ~23x Earth's air) and ~152 C (NASA page; NASA quick-look summary).
- Jupiter has no solid surface; gases blend gradually into liquid (Juno mission site SwRI; Space.com / The Conversation
  2024; EarthSky 2024).
- About 1,000 miles (1,600 km) down, hydrogen behaves as a liquid (Space.com/The Conversation; EarthSky; Juno site:
  'less than 1% of the radius', ~1,000 bar).
- Deeper, the pressure (millions of times Earth's air) squeezes hydrogen into liquid metallic hydrogen (Juno site ~2
  million bar; Space.com/The Conversation; EarthSky).
- Core about 20,000 C (35,000 F), over 3 times hotter than the Sun's surface (~5,500 C) (Juno site; Space.com; EarthSky).
- A person could not survive: Kiko wears an imaginary 'magic suit' (said on screen and in the description).
Sources: NASA (Galileo probe mission page), NASA Galileo Probe quick-look summary (1996), NASA Juno mission site (SwRI),
Space.com / The Conversation (2024), EarthSky (2024).
No real people, no brands or logos (the probe is a plain generic capsule)."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="What happens if I jump into Jupiter?", cap="What happens if I JUMP into JUPITER?!", gap=0.15),
    dict(who=N, text="NASA's probe hit its clouds at a hundred and six thousand miles an hour!",
         cap="NASA's probe hit its clouds at 106,000 MPH (170,000 km/h)!", gap=0.12),
    dict(who=N, text="It lasted fifty-eight minutes before the heat and crushing air beat it.",
         cap="It lasted 58 MINUTES before the heat and crushing air beat it.", gap=0.12),
    dict(who=K_, text="My magic suit keeps falling! Where's the ground?", cap="My MAGIC SUIT keeps falling! Where's the GROUND?!", gap=0.1),
    dict(who=N, text="There isn't any! A thousand miles down, the air turns into liquid.",
         cap="There ISN'T any! 1,000 miles (1,600 km) down, the air turns LIQUID.", gap=0.12),
    dict(who=N, text="Deeper, the hydrogen is squeezed into liquid metal!", cap="Deeper, the hydrogen is squeezed into LIQUID METAL!", gap=0.12),
    dict(who=N, text="And the core? About twenty thousand degrees Celsius. Over three times hotter than the Sun's surface!",
         cap="And the core? About 20,000°C (35,000°F). Over 3x HOTTER than the Sun's surface!", gap=0.2),
    dict(who=K_, text="Would you jump in? Comment below. A new parallel world, every day.",
         cap="Would YOU jump in? Comment below. A new parallel world, every day.", gap=1.3),
]
META = dict(
    id='ep42_fall_into_jupiter', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="What Happens If YOU Fall Into JUPITER? \U0001F300 #Swirlverse",
    description=("What happens if you jump into Jupiter? Let's fall down the depth ladder! \U0001FA90\n"
                 "• NASA's Galileo probe hit Jupiter's clouds at about 106,000 mph (170,000 km/h) in 1995\n"
                 "• It sent data for about 58 minutes, until heat and pressure (about 23x Earth's air) ended it\n"
                 "• There is no solid ground: about 1,000 miles (1,600 km) down, the gas slowly becomes liquid\n"
                 "• Deeper, millions of times Earth's air pressure squeeze hydrogen into a liquid metal\n"
                 "• The core: about 20,000°C (35,000°F), over 3x hotter than the Sun's surface\n"
                 "(Kiko wears an imaginary magic suit: no real person could survive this.)\n"
                 "Would YOU jump in? Comment below \U0001F447 Send this to your space-nerd friend!\n\n"
                 "Sources: NASA (Galileo probe mission page and 1996 quick-look science summary), NASA Juno mission "
                 "(SwRI), Space.com / The Conversation (2024), EarthSky (2024).\n\n"
                 "#shorts #science #space #jupiter #whatif #planets #swirlverse"),
    tags=['what happens if you fall into jupiter', 'fall into jupiter', 'jump into jupiter', 'jupiter has no surface',
          'inside jupiter', 'galileo probe', 'jupiter core', 'metallic hydrogen', 'planets', 'space facts', 'what if',
          'science shorts', 'swirlverse', 'animation'],
    topic='what happens if you fall into jupiter / Jupiter depth ladder (Galileo probe 1995 entry ~106,000 mph, ~58 min of data, ~23 bar and ~152 C at last signal; no solid surface; hydrogen liquid ~1,000 mi / 1,600 km down; liquid metallic hydrogen at millions of bar; core ~20,000 C, 3x+ the Sun surface)',
    category='space / planets',
    hook='K.punch INTO JUPITER?! with the whole 5-rung depth ladder hidden (?) at frame 0 -> whole ladder with Kiko above Jupiter -> the probe sinks: CLOUD TOPS 106,000 MPH, PROBE LIMIT 58 MIN (23x air) -> Kiko in a magic suit falling through cloud bands: GROUND?! -> Kiko sinks on down the same ladder: 1,000 MI = LIQUID, LIQUID METAL, CORE 20,000 C (3x+ the Sun surface) -> punch frame rebuilt with JUMP IN! / NO WAY! poll chips (loop=True)',
)
DROPS = []

SPACE = ('#3a2a7a', '#0a0820')
INK = '#1d1420'
RUNGS = [  # name, value, row colour, value colour, top note
    ('CLOUD TOPS', '106,000 MPH', '#d9a46a', '#ffd43b', 'NASA PROBE, 1995'),
    ('PROBE LIMIT', '58 MIN', '#a8582e', '#ff6b6b', "23x EARTH'S AIR"),
    ('1,000 MI', 'AIR = LIQUID', '#2f6fb8', '#7fd0ff', 'NO GROUND!'),
    ('DEEPER', 'LIQUID METAL', '#7d84a8', '#e8ecff', 'MILLIONS x AIR'),
    ('CORE', '20,000°C', '#ffcf6a', '#ffffff', "3x+ THE SUN'S SURFACE"),
]
ROW_Y = [720, 900, 1080, 1260, 1440]       # row centres, top (clouds) -> bottom (core)
ROW_H = 180
X0, X1 = 60, 1020
REVEAL = [None]*5
_K = [None]

# ------------------------------------------------------------------ props
def stars(T, t, n=40, seed=5):
    for i in range(n):
        x = (i*137.5 + seed*91) % 1080; y = (i*251.3 + seed*53) % 1920
        T.dot(x, y, (3 + (i % 3)*2)*(0.8 + 0.2*math.sin(t*3 + i)), '#ffffff')

def bg(T, t):
    c = T.c
    g = cairo.RadialGradient(540, 900, 80, 540, 900, 1300)
    g.add_color_stop_rgb(0, *hexc(SPACE[0])[:3]); g.add_color_stop_rgb(1, *hexc(SPACE[1])[:3]); c.set_source(g); c.paint()
    stars(T, t)

def jupiter_ball(T, t, x, y, r):
    T.glow(x, y, r*1.02, '#ffd9a0', rings=((1.15, 0.15),))
    T.shape(ellipse_pts(x, y, r, r, 48), '#e6c08e', shadow='#b98a5a', lw=7)
    for k, (dy, h, col) in enumerate(((-0.55, 0.14, '#b9764a'), (-0.2, 0.18, '#c98a5a'), (0.18, 0.12, '#a8582e'), (0.5, 0.14, '#c98a5a'))):
        ys = [y + (dy - h/2 + h*j/8)*r for j in range(9)]
        hx = [r*0.97*math.sqrt(max(0.0, 1 - ((yy - y)/r)**2)) for yy in ys]
        pts = [(x + w_, yy) for w_, yy in zip(hx, ys)] + [(x - w_, yy) for w_, yy in reversed(list(zip(hx, ys)))]
        T.shape(pts, col, lw=0, line=False, alpha=0.9)
    T.shape(ellipse_pts(x + r*0.35, y + r*0.3, r*0.2, r*0.11, 24), '#c8452e', lw=4)

def probe(T, t, x, y, s, chute=False, hot=0.0):
    """generic entry capsule (no logos): heat-shield cone + body; optional parachute; hot = entry glow 0..1"""
    if hot > 0.02:
        T.glow(x, y + 30*s, 70*s, '#ffb040', rings=((1.8, 0.25*hot), (1.3, 0.4*hot)))
        for i in range(3):
            T.stroke([(x + (i - 1)*28*s, y - 60*s), (x + (i - 1)*34*s, y - (150 + 40*i)*s)], lw=10*s, col='#ffd43b', alpha=0.7*hot)
    if chute:
        T.shape([(x - 90*s, y - 150*s), (x - 60*s, y - 210*s), (x, y - 230*s), (x + 60*s, y - 210*s), (x + 90*s, y - 150*s)], '#ffffff', shadow='#d6d6e6', lw=6*s)
        for sx in (-1, 1): T.stroke([(x + sx*88*s, y - 150*s), (x + sx*30*s, y - 30*s)], lw=3*s, col=INK)
    T.shape([(x - 60*s, y - 30*s), (x + 60*s, y - 30*s), (x + 40*s, y + 30*s), (x - 40*s, y + 30*s)], '#c9ccd8', shadow='#9a9eb0', lw=6*s)
    T.shape(ellipse_pts(x, y + 40*s, 66*s, 26*s, 24), '#6b4a2e', lw=6*s)

def faller(K, T, t, x, y, s, emo='excited', bubble=True):
    """Kiko in her magic suit (glowing bubble), centred at (x, y)"""
    if bubble:
        T.glow(x, y, 400*s, '#9ff0ff', rings=((1.1, 0.18),))
    K.kiko(T, t, **pose(emo, 'arms_up', x=x, y=y + 330*s, s=s))
    if bubble:
        T.shape(ellipse_pts(x, y - 20*s, 400*s, 420*s, 40), '#bff6ff', lw=5*s, alpha=0.22)

# ------------------------------------------------------------------ the depth ladder
def revealed(i, t): return REVEAL[i] is not None and t >= REVEAL[i]

def ladder(T, t, focus=None, names=True):
    c = T.c
    jupiter_ball(T, t, 175, 560, 70)
    if names:
        X, Y = T.xf((375, 565)); label(c, 'JUPITER', X, Y, max(52*T.z, 48), '#ffd9a0', -0.02, 1.0)
    for i, (name, val, col, vcol, note) in enumerate(RUNGS):
        y = ROW_Y[i]
        hl = focus == i
        T.shape(rect(X0, y - ROW_H/2, X1 - X0, ROW_H), col, shadow=mixc(col, '#000000', 0.3), shade_dir=(0, 1), shade_w=0.3, lw=8 if not hl else 12)
        if i == 0:                                   # cloud stripes
            for k in range(3): T.stroke([(X0 + 10, y - 50 + k*45), (X1 - 10, y - 40 + k*45 + 8*math.sin(t + k))], lw=10, col='#f2d0a0', alpha=0.5)
        if i == 2:                                   # liquid ripples
            for k in range(3): T.stroke([(X0 + 40 + k*300 + 30*math.sin(t*2 + k), y + 50), (X0 + 160 + k*300 + 30*math.sin(t*2 + k), y + 50)], lw=6, col='#a8e0ff', alpha=0.6)
        if i == 3:                                   # metal sheen
            T.stroke([(X0 + 30, y - 60), (X1 - 30, y - 60)], lw=8, col='#ffffff', alpha=0.35 + 0.2*math.sin(t*4))
        if i == 4:
            T.glow(540, y, 120*(1 + 0.05*math.sin(t*6)), '#fff6c0', rings=((1.6, 0.3), (1.2, 0.4)))
        nX, nY = T.xf((215, y))
        if names: label(c, name, nX, nY, max(46*T.z, 48), '#ffffff' if not hl else '#ffd43b', 0, 1.0, FONT, 9*T.z)
        vX, vY = T.xf((800, y))
        if revealed(i, t):
            label(c, val, vX, vY, 54*T.z, vcol, -0.03, back((t - REVEAL[i])/0.3, 1.6))
        else:
            label(c, '?', vX, vY, max(90*T.z, 72), '#ffd43b', 0.0, 1.0)

def seg(t, pts):
    """piecewise-linear (eased) position along [(time, y), ...]"""
    if t <= pts[0][0]: return pts[0][1]
    for (a, ya), (b, yb) in zip(pts, pts[1:]):
        if t <= b: return ya + (yb - ya)*ease((t - a)/max(b - a, 1e-6))
    return pts[-1][1]

PROBE_PATH = []
KIKO_PATH = []

def draw_fallers(K, T, t):
    if PROBE_PATH and t < KIKO_PATH[0][0]:
        py = seg(t, PROBE_PATH)
        hot = clamp(1 - abs(py - 690)/120) if py < 760 else 0.0
        probe(T, t, 540, py, 0.55, chute=py > 760, hot=hot)
    elif KIKO_PATH:
        ky = seg(t, KIKO_PATH)
        faller(K, T, t, 540, ky, 0.2, emo='shock' if ky > 1180 else 'excited')

def ladder_hero(T, t, x, y, k):
    """punch hero: the whole depth ladder, all '?', Kiko about to drop in"""
    old = (T.cx, T.cy, T.z)
    T.cx, T.cy, T.z = 540, 1116, 0.7
    ladder(T, 0.0, names=False)
    faller(_K[0], T, t, 540, 560, 0.22, emo='shock')
    T.cx, T.cy, T.z = old

def make_rung(i, dz=0.0, dy=0.0):
    def fn(K, T, t, u):
        bg(T, t)
        T.cx, T.cy, T.z = 540, 1010 + dy*ease(u/1.5), 1.0 + dz + 0.012*u
        ladder(T, t, focus=i)
        draw_fallers(K, T, t)
        T.cx, T.cy, T.z = 540, 960, 1.0
        name, val, col, vcol, note = RUNGS[i]
        if revealed(i, t):
            label(T.c, val, 540, 250, 125 if len(val) < 10 else 1250/len(val), vcol, -0.04, back((t - REVEAL[i])/0.3, 1.7))
            label(T.c, note, 540, 400, 64 if len(note) < 16 else 1000/len(note), '#ffffff', 0.02, back((t - REVEAL[i] - 0.35)/0.3, 1.5), FONT, 10)
        else:
            label(T.c, name + '?', 540, 300, 110 if len(name) < 10 else 1100/len(name), '#ffd43b', -0.04, 1.0)
    return fn

def sh_wide(K, T, t, u):
    bg(T, t)
    T.cx, T.cy, T.z = 540, 1010, 0.98 + 0.02*u
    ladder(T, t)
    faller(K, T, t, 540, 560 - 40*math.sin(u*2), 0.2, emo='excited')
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HOW DEEP', 540, 250, 120, '#ffffff', -0.04, 1.0)
    label(T.c, 'CAN YOU FALL?', 540, 390, 100, '#ffd43b', 0.03, 1.0)

def sh_kiko(K, T, t, u):
    """big: Kiko in her magic suit falling through orange cloud bands (they stream UP = she falls), looking down"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc('#e6b47a')[:3]); g.add_color_stop_rgb(1, *hexc('#7a3a22')[:3]); c.set_source(g); c.paint()
    for k in range(7):
        y = (k*320 - u*900) % 2240 - 160
        T.shape(rect(-100, y, 1300, 90 + 30*(k % 2)), ('#f2d0a0', '#c98a5a', '#b9764a')[k % 3], lw=0, line=False, alpha=0.55)
    for i in range(6):
        x = 200 + i*140
        off = (u*1400 + i*170) % 900
        T.stroke([(x, 1500 - off), (x, 1500 - off - 160)], lw=8, col='#ffffff', alpha=0.7)
    T.cx, T.cy, T.z = 540, 980 + 10*math.sin(u*8), 1.0
    faller(K, T, t, 540, 1050, 0.7, emo='shock')
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, "WHERE'S THE", 540, 240, 100, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.5))
    label(c, 'GROUND?!', 540, 380, 140, '#ffd43b', 0.03, back((u - 0.25)/0.3, 1.6))
    label(c, 'MAGIC SUIT ON', 820, 1560, 52, '#9ff0ff', -0.05, 1.0, FONT, 10)

def shots(K):
    _K[0] = K
    REVEAL[0] = K.at(1, 0.6); REVEAL[1] = K.at(2, 0.45); REVEAL[2] = K.at(4, 0.62)
    REVEAL[3] = K.at(5, 0.62); REVEAL[4] = K.at(6, 0.35)
    PROBE_PATH[:] = [(K.S(1), 520), (REVEAL[0], 720), (REVEAL[1], 900), (K.E(2) + 0.2, 930)]
    KIKO_PATH[:] = [(K.S(3), 880), (K.S(4), 900), (REVEAL[2], 1080), (REVEAL[3], 1260), (REVEAL[4], 1440)]
    PUNCH = dict(sub='HOW DEEP CAN YOU FALL?', hero=ladder_hero, bg=SPACE, kiko_pose=pose('shock', 'hands_head', look=(-0.3, -0.3)))
    K.punch(0.0, 'INTO JUPITER?!', **PUNCH)
    K.custom(1.3, sh_wide, sfx='swoop')
    K.custom(K.L(1), make_rung(0, 0.0, 10), sfx='whistle_down')
    K.custom(K.L(2), make_rung(1, 0.04, -10), sfx='swoop')
    K.custom(K.L(3), sh_kiko, sfx='whistle_down')
    K.custom(K.L(4), make_rung(2, 0.0, 12), sfx='swoop')
    K.custom(K.L(5), make_rung(3, 0.04, -12), sfx='swoop')
    K.custom(K.L(6), make_rung(4, 0.0, 10), sfx='swoop')
    for i, r in enumerate(REVEAL):
        K.sfx += [(r, 'pop2', 0.24), (r + 0.6, 'chime' if i != 1 else 'nope', 0.18)]
    # LOOP ending: rebuild the punch frame (zoom runs backwards so the last frame == frame 0); poll chips bottom-left
    t_end = K.L(7)
    K.punch(t_end, 'INTO JUPITER?!', **PUNCH)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 250, 1350, 'JUMP IN!', '#ff4fa3', k1)
        poll_chip(T.c, 250, 1490, 'NO WAY!', '#3a8fd8', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'FALL INTO JUPITER?!' + Jupiter + Kiko falling in her bubble (as in the video) + 'NO GROUND!' sticker"""
    _K[0] = K
    burst(c, W, H, 540, 1150, '#ffb070', '#2a1240', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    jupiter_ball(T, 0.3, 540, 1380, 520)
    faller(K, T, 0.3, 540, 860, 0.42, emo='shock')
    for i in range(4):
        T.stroke([(420 + i*80, 560 - (i % 2)*40), (420 + i*80, 420 - (i % 2)*40)], lw=9, col='#ffffff', alpha=0.85)
    big_text(c, 'FALL INTO', 540, 230, 150, max_w=1010)
    big_text(c, 'JUPITER?!', 540, 400, 175, hl=0, hl_col='#ffd84a', max_w=1010)
    emoji_burst(c, 300, 1700, 190, 'NO GROUND!', '#ff4f6a', -0.08)
