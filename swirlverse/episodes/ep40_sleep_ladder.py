# SPINE: we climb the SLEEP LADDER from the animal that sleeps least to the one that sleeps most, so each rung's
# 24-hour bar fills further and its animal nods off - the 'lazy' sloth gets stuck halfway, and the koala sleeps almost the whole day.
"""EP40 - Which animal sleeps the MOST? (Short, FORMATS.md §4d LADDER / ranking, IS IT TRUE?-style twist on the sloth)
Topic family: animals / sleep (new this week). Yesterday's and today's Shorts: food / radiation (bananas) and Earth /
gravity physics (fall through the Earth).
Experiment (one variable): first §4d LADDER Short - frame 0 shows the WHOLE ladder with every value hidden ('?'), then
one rung is revealed every ~3 s with a number pop, smallest first, biggest last, then the loop.
Gate score: curiosity 4 (which animal wins? is it the sloth?), relatable 4 (everyone sleeps; families + pets), visual 4
(5 sleeping animals + filling 24-hour bars), fact certainty 5 (peer-reviewed studies + zoo/Nat Geo/Guinness), freshness 4
(lists exist, our angle = live ladder + the sloth MYTH twist + the 2-hour elephant) = 21/25.
Facts (checked, 2+ sources each):
- Wild African elephants (2 matriarchs, Botswana, wrist-actigraphy) slept only about 2 hours a day on average, the
  shortest recorded for any mammal (Gravett et al. 2017, PLOS ONE, Wits University; Science News 2017; Yale e360).
- Adults need 7+ hours (CDC); the script says 'around eight' as a round, family-friendly number.
- Wild three-toed sloths in Panama slept about 9.6 hours a day, versus about 16 hours in captivity (Rattenborg et al.
  2008, Biology Letters, Max Planck Institute for Ornithology press release; National Geographic; Live Science).
- Little brown bats sleep about 19.9 hours a day (Guinness World Records 'most sleep for a mammal'; UW 'Neuroscience
  for Kids' animal sleep table, from Zepelin/Siegel data).
- Koalas sleep or rest about 18-22 hours a day, saving energy because eucalyptus leaves give little energy (National
  Geographic 'Koalas 101'; San Diego Zoo Wildlife Alliance). Script says 'up to twenty-two'.
Sources: PLOS ONE (Gravett 2017), Science News, Biology Letters (Rattenborg 2008) / Max Planck, National Geographic,
San Diego Zoo, Guinness World Records.
No real people, no brands."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal sleeps the most? Let's climb the sleep ladder!",
         cap="Which animal sleeps the MOST? Let's climb the SLEEP LADDER!", gap=0.15),
    dict(who=N, text="Wild elephants? Only about two hours a day!",
         cap="Wild elephants? Only about 2 HOURS a day!", gap=0.12),
    dict(who=N, text="You need around eight.", cap="YOU need around 8.", gap=0.12),
    dict(who=K_, text="Then the lazy sloth wins!", cap="Then the LAZY SLOTH wins!", gap=0.1),
    dict(who=N, text="Nope! Wild sloths sleep only about ten.", cap="NOPE! Wild sloths sleep only about 10.", gap=0.12),
    dict(who=N, text="Little brown bats? Twenty hours!", cap="Little brown bats? 20 HOURS!", gap=0.12),
    dict(who=N, text="But koalas snooze up to twenty-two hours, saving energy from their leafy diet!",
         cap="But KOALAS snooze up to 22 HOURS, saving energy from their leafy diet!", gap=0.2),
    dict(who=K_, text="Koala life or elephant life? Comment below. New mystery every day!",
         cap="KOALA life or ELEPHANT life? Comment below. New mystery every day!", gap=1.3),
]
META = dict(
    id='ep40_sleep_ladder', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Which Animal Sleeps the MOST? \U0001F300 #Swirlverse",
    description=("Which animal sleeps the most? Let's climb the sleep ladder! \U0001F634\n"
                 "• Wild African elephants: only about 2 hours a day (2017 study, the least of any mammal measured)\n"
                 "• You: adults need 7+ hours, around 8\n"
                 "• Sloths: only about 10 hours in the wild (about 16 in zoos) - not so lazy!\n"
                 "• Little brown bats: about 20 hours\n"
                 "• Koalas: up to 22 hours, saving energy because eucalyptus leaves give so little\n"
                 "Koala life or elephant life? Comment below \U0001F447 Send this to your sleepiest friend!\n\n"
                 "Sources: PLOS ONE (Gravett et al. 2017), Biology Letters (Rattenborg et al. 2008, Max Planck), "
                 "National Geographic, San Diego Zoo, Guinness World Records.\n\n"
                 "#shorts #science #animals #sleep #funfacts #koala #swirlverse"),
    tags=['which animal sleeps the most', 'animals that sleep the most', 'how much do animals sleep', 'koala sleep',
          'sloth sleep', 'elephant sleep 2 hours', 'bat sleep 20 hours', 'animal facts', 'sleep ladder', 'science facts',
          'science shorts', 'swirlverse', 'animation'],
    topic='which animal sleeps the most / animal sleep ladder (wild African elephants ~2 h - Gravett 2017 PLOS ONE; humans ~8 h; wild sloths ~9.6 h vs ~16 h captive - Rattenborg 2008; little brown bat ~19.9 h; koala 18-22 h, low-energy eucalyptus diet)',
    category='animals / sleep',
    hook='K.punch 22 HOURS ASLEEP?! with the whole 5-rung sleep ladder hidden (?) at frame 0 -> Kiko asks -> one ladder shot per rung: elephant 2 H, YOU 8 H, Kiko sure the sloth wins, NOPE! sloth only ~10 H (16 in zoos), bat 20 H, koala 22 H fills almost the whole day -> punch frame rebuilt with KOALA! / ELEPHANT! poll chips (loop=True)',
)
DROPS = []

BG = ('#3b2f8f', '#120c33')
INK = '#1d1420'
KG, KG2, KW = '#a7a9b4', '#7f8290', '#f1eee9'
RUNGS = [  # name, hours, bar colour
    ('ELEPHANT', 2, '#7fd0ff'),
    ('YOU', 8, '#7dff9a'),
    ('SLOTH', 10, '#ffb13b'),
    ('BAT', 20, '#c58cff'),
    ('KOALA', 22, '#ff4fa3'),
]
ROW_Y = [1500, 1310, 1120, 930, 740]       # bottom rung (least sleep) -> top rung (most sleep)
BX0, BX1 = 300, 960                         # 24-hour bar span (world coords)
_K = [None]

# ------------------------------------------------------------------ animal heads (original toon designs)
def eyes(T, t, x, y, s, asleep, gap=40, r=11):
    for sx in (-1, 1):
        if asleep:
            T.stroke([(x + sx*gap*s - 14*s, y), (x + sx*gap*s, y + 8*s), (x + sx*gap*s + 14*s, y)], lw=6*s, col=INK)
        else:
            T.dot(x + sx*gap*s, y, r*s, INK); T.dot(x + sx*gap*s + 4*s, y - 5*s, 4*s, '#ffffff')

def elephant(T, t, x, y, s, asleep=False):
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*95*s, y - 5*s, 70*s, 85*s), '#9aa6c4', shadow='#7a86a6', lw=7*s)
        T.shape(ellipse_pts(x + sx*95*s, y - 5*s, 42*s, 55*s), '#e8b4c4', lw=0, line=False)
    T.shape(ellipse_pts(x, y - 10*s, 78*s, 75*s), '#aab6d4', shadow='#8590b0', lw=8*s)
    sw = 8*math.sin(t*2)*s
    T.stroke([(x, y + 30*s), (x + 4*s, y + 90*s), (x + 18*s + sw, y + 125*s)], lw=34*s, col=INK)
    T.stroke([(x, y + 30*s), (x + 4*s, y + 90*s), (x + 18*s + sw, y + 125*s)], lw=24*s, col='#aab6d4')
    eyes(T, t, x, y - 20*s, s, asleep, gap=34)

def sloth(T, t, x, y, s, asleep=False):
    T.shape(ellipse_pts(x, y, 88*s, 80*s), '#a8825c', shadow='#86643f', lw=8*s)
    T.shape(ellipse_pts(x, y + 8*s, 66*s, 56*s), '#f2dfc1', lw=0, line=False)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*30*s, y - 2*s, 26*s, 16*s), '#4a3324', lw=0, line=False)
    eyes(T, t, x, y - 2*s, s, asleep, gap=30, r=8)
    T.shape(ellipse_pts(x, y + 22*s, 13*s, 9*s), INK, lw=0, line=False)
    T.stroke([(x - 18*s, y + 40*s), (x, y + 48*s), (x + 18*s, y + 40*s)], lw=5*s, col=INK)

def bat(T, t, x, y, s, asleep=False):
    flap = 0.0 if asleep else 0.12*math.sin(t*9)
    for sx in (-1, 1):
        wx = x + sx*60*s
        pts = [(wx, y - 20*s), (wx + sx*110*s, y - 70*s - 40*s*flap), (wx + sx*100*s, y + 10*s), (wx + sx*70*s, y - 5*s), (wx + sx*50*s, y + 30*s), (wx, y + 30*s)]
        T.shape(pts, '#5a3d6e', shadow='#3e2850', lw=6*s)
        T.shape([(x + sx*28*s, y - 50*s), (x + sx*52*s, y - 105*s), (x + sx*62*s, y - 40*s)], '#7a5a8e', lw=6*s)
    T.shape(ellipse_pts(x, y, 62*s, 58*s), '#7a5a8e', shadow='#5a3d6e', lw=7*s)
    eyes(T, t, x, y - 6*s, s, asleep, gap=24, r=9)
    T.shape([(x - 8*s, y + 24*s), (x - 3*s, y + 36*s), (x + 2*s, y + 24*s)], '#ffffff', lw=3*s)

def koala(T, t, x, y, s, asleep=False):
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*85*s, y - 45*s, 50*s, 46*s), KG, shadow=KG2, lw=7*s)
        T.shape(ellipse_pts(x + sx*88*s, y - 42*s, 30*s, 27*s), KW, lw=0, line=False)
    T.shape(ellipse_pts(x, y, 88*s, 74*s), KG, shadow=KG2, shade_dir=(1, 0.5), shade_w=0.25, lw=8*s)
    eyes(T, t, x, y - 10*s, s, asleep, gap=38, r=9)
    T.shape(ellipse_pts(x, y + 22*s, 26*s, 34*s), '#3b3440', shadow='#25202a', lw=6*s)

def you_head(T, t, x, y, s, asleep=False):
    """generic kid face with a star badge = 'YOU' (not a named character)"""
    T.shape(ellipse_pts(x, y, 72*s, 76*s), '#f6c9a0', shadow='#e0a87c', lw=8*s)
    T.shape(ellipse_pts(x, y - 52*s, 74*s, 34*s), '#4a2e22', lw=6*s)
    eyes(T, t, x, y - 2*s, s, asleep, gap=28, r=9)
    T.stroke([(x - 18*s, y + 34*s), (x, y + 42*s), (x + 18*s, y + 34*s)], lw=5*s, col=INK)

HEADS = [elephant, you_head, sloth, bat, koala]

def zzz(T, t, x, y, s, k=1.0):
    if k <= 0.02: return
    for i in range(3):
        ph = (t*0.7 + i/3) % 1
        X, Y = T.xf((x + 30*s*i + 20*ph*s, y - 70*s*i - 40*ph*s))
        label(T.c, 'z', X, Y, (40 + 14*i)*s*T.z*k, '#ffffff', 0.2, 1.0 - 0.6*ph, 'Luckiest Guy', 6*s*T.z)

# ------------------------------------------------------------------ the ladder
def rung_fill(i, t, reveal):
    """0..1 fill of rung i at time t; reveal = list of reveal times (None = hidden)"""
    r = reveal[i]
    if r is None or t < r: return 0.0
    return ease((t - r)/0.9)

def ladder(T, t, reveal, focus=None, show_title=True):
    c = T.c
    # rails
    for x in (245, 1010):
        T.stroke([(x, 1600), (x, 650)], lw=26, col='#8a5a3a')
        T.stroke([(x, 1600), (x, 650)], lw=14, col='#c98a5a')
    for i, (name, hrs, col) in enumerate(RUNGS):
        y = ROW_Y[i]
        f = rung_fill(i, t, reveal)
        hl = focus == i
        # bar track (24 h)
        T.shape(rect(BX0, y - 48, BX1 - BX0, 96), '#241a4a' if not hl else '#33266a', lw=8)
        for h in (6, 12, 18):
            xh = BX0 + (BX1 - BX0)*h/24
            T.stroke([(xh, y - 44), (xh, y + 44)], lw=3, col='#5a4c8a')
        if f > 0.01:
            w = (BX1 - BX0)*hrs/24*f
            T.shape(rect(BX0, y - 48, max(w, 4), 96), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=8)
        # value text inside the track
        X, Y = T.xf((BX0 + 150, y))
        if reveal[i] is None or t < reveal[i]:
            label(c, '?', X, Y, 86*T.z, '#ffd43b', 0.0, 1.0)
        else:
            v = hrs*f
            txt = ('%d H' % round(v)) if f < 0.999 else ('%d H' % hrs)
            label(c, txt, X, Y, 78*T.z, '#ffffff', -0.03, back((t - reveal[i])/0.3, 1.6))
        # animal head on the left
        asleep = f > 0.6
        HEADS[i](T, t, 140, y, 0.6 if not hl else 0.68, asleep)
        nX, nY = T.xf((BX1 - 150, y))
        label(c, name, nX, nY, max(50*T.z, 48), '#ffffff' if not hl else '#ffd43b', 0, 1.0, FONT, 9*T.z)
    if show_title:
        label(c, 'THE SLEEP LADDER', 540, 330, 110, '#ffffff', -0.03, 1.0)
        label(c, 'HOURS ASLEEP PER DAY (OUT OF 24)', 540, 460, 48, '#ffd43b', 0.0, 1.0, FONT, 9)

def bg(T):
    c = T.c
    g = cairo.RadialGradient(540, 900, 80, 540, 900, 1300)
    g.add_color_stop_rgb(0, *hexc(BG[0])[:3]); g.add_color_stop_rgb(1, *hexc(BG[1])[:3]); c.set_source(g); c.paint()
    for i in range(30):
        x = (i*137.5) % 1080; y = (i*251.3) % 1920
        T.dot(x, y, 2 + (i % 3), '#ffffff')

def ladder_hero(T, t, x, y, k):
    """punch hero: the whole ladder, every value hidden, inside the punch frame (below the punch words)"""
    old = (T.cx, T.cy, T.z)
    T.cx, T.cy, T.z = 540, 1120 - (880 - 960)/0.7, 0.7
    ladder(T, 0.0, [None]*5, show_title=False)
    T.cx, T.cy, T.z = old

REVEAL = [None]*5

NOTES = {0: ('LEAST OF ANY MAMMAL!', '#7fd0ff', None), 1: ('ADULTS NEED 7+', '#7dff9a', None),
         2: ('NOPE! NOT #1', '#ff2d55', '(ABOUT 16 IN ZOOS)'), 3: ('HANGING UPSIDE DOWN', '#c58cff', None),
         4: ('ALMOST ALL DAY!', '#ffd43b', 'LEAVES = LOW ENERGY')}

def make_rung(i, z=1.0):
    """one ladder shot per rung: the ladder fills below, the rung's animal is shown BIG on top and falls asleep"""
    def fn(K, T, t, u):
        bg(T)
        T.cx, T.cy, T.z = 540, 1010 + (12 if i % 2 else -12)*ease(u/1.5), z + (0.04 if i % 2 else 0.0) + 0.015*u
        ladder(T, t, REVEAL, focus=i, show_title=False)
        # focus panel (screen space): big animal + value
        f = rung_fill(i, t, REVEAL)
        old = (T.cx, T.cy, T.z); T.cx, T.cy, T.z = 540, 960, 1.0
        T.glow(250, 420, 170, RUNGS[i][2], rings=((1.25, 0.18), (1.05, 0.25)))
        HEADS[i](T, t, 250, 430, 1.55, f > 0.6)
        if f > 0.6: zzz(T, t, 380, 420, 1.3)
        T.cx, T.cy, T.z = old
        name, hrs, col = RUNGS[i]
        r = REVEAL[i]
        if r is None or t < r:
            label(T.c, '? HRS', 730, 360, 130, '#ffd43b', -0.04, 1.0)
        else:
            label(T.c, '%d HRS' % hrs, 730, 360, 140, col, -0.04, back((t - r)/0.3, 1.7))
            note, ncol, sub = NOTES[i]
            label(T.c, note, 700, 500, 52, ncol, 0.02, back((t - r - 0.35)/0.3, 1.5), FONT, 10)
            if sub: label(T.c, sub, 700, 580, 48, '#ffffff', 0.0, back((t - r - 0.7)/0.3, 1.4), FONT, 9)
    return fn

def sh_wide(K, T, t, u):
    bg(T)
    T.cx, T.cy, T.z = 540, 1010, 0.98 + 0.02*u
    ladder(T, t, REVEAL)

def sh_kiko(K, T, t, u):
    """Kiko sure the sloth wins: sloth hanging from a branch in the park, Kiko points"""
    T.cx, T.cy, T.z = 520, 1100, 1.25 + 0.04*u
    K.world(T, t, False)
    T.stroke([(-300, 700), (1300, 760)], lw=46, col='#6b4a2e'); T.stroke([(-300, 700), (1300, 760)], lw=30, col='#8a5a3a')
    sw = 10*math.sin(t*1.2)
    for sx in (-1, 1):
        T.stroke([(640 + sx*50, 735), (640 + sx*40 + sw, 870)], lw=34, col='#86643f')
    T.shape(ellipse_pts(640 + sw, 960, 110, 120), '#a8825c', shadow='#86643f', lw=8)
    sloth(T, t, 640 + sw, 880, 0.9, asleep=True)
    zzz(T, t, 720, 790, 1.0)
    K.kiko(T, t, **pose('smug', 'point', x=270, look=(0.7, -0.4)))
    label(T.c, 'LAZY SLOTH = #1?', 540, 300, 110, '#ffd43b', -0.04, back((u - 0.1)/0.3, 1.6))

def shots(K):
    _K[0] = K
    # reveal each rung shortly after its number is spoken
    REVEAL[0] = K.at(1, 0.55); REVEAL[1] = K.at(2, 0.55); REVEAL[2] = K.at(4, 0.45)
    REVEAL[3] = K.at(5, 0.6); REVEAL[4] = K.at(6, 0.32)
    K.punch(0.0, '22 HOURS ASLEEP?!', sub='WHICH ANIMAL?', hero=ladder_hero, bg=BG, kiko_pose=pose('shock', 'hands_head', look=(-0.3, -0.3)))
    K.custom(1.3, sh_wide, sfx='swoop')
    K.custom(K.L(1), make_rung(0), sfx='swoop')
    K.custom(K.L(2), make_rung(1), sfx='swoop')
    K.custom(K.L(3), sh_kiko, sfx='boing')
    K.custom(K.L(4), make_rung(2), sfx='swoop')
    K.custom(K.L(5), make_rung(3), sfx='swoop')
    K.custom(K.L(6), make_rung(4), sfx='swoop')
    for i, r in enumerate(REVEAL):
        K.sfx += [(r, 'pop2', 0.24), (r + 0.85, 'chime' if i != 2 else 'nope', 0.18)]
    # LOOP ending: rebuild the punch frame (runs backwards so the last frame == frame 0); poll chips bottom-left
    t_end = K.L(7)
    K.punch(t_end, '22 HOURS ASLEEP?!', sub='WHICH ANIMAL?', hero=ladder_hero, bg=BG, kiko_pose=pose('shock', 'hands_head', look=(-0.3, -0.3)))
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t0_
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 250, 1330, 'KOALA!', '#ff4fa3', k1)
        poll_chip(T.c, 250, 1470, 'ELEPHANT!', '#3a8fd8', k2)
    t0_ = t_shot
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'SLEEPS 22 HOURS?!' + big sleeping koala + mini ladder bars (as in the video) + 'NOT THE SLOTH!' sticker"""
    _K[0] = K
    burst(c, W, H, 540, 1150, '#5a4cc8', '#120c33', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    for i, (name, hrs, col) in enumerate(RUNGS):
        y = 1660 - i*0  # single stacked mini chart on the right
    # mini bars (right side)
    for i, (name, hrs, col) in enumerate(RUNGS):
        y = 1720 - i*150
        T.shape(rect(600, y - 50, 400, 100), '#241a4a', lw=7)
        T.shape(rect(600, y - 50, 400*hrs/24, 100), col, lw=7)
        label(c, '%s %dH' % (name, hrs), 800, y, 46, '#ffffff', 0, 1.0, FONT, 8)
    koala(T, 0.3, 300, 1180, 2.4, asleep=True)
    zzz(T, 0.4, 420, 960, 2.0)
    big_text(c, 'SLEEPS', 540, 240, 150, max_w=1010)
    big_text(c, '22 HOURS?!', 540, 420, 170, hl=0, hl_col='#ffd84a', max_w=1010)
    emoji_burst(c, 760, 760, 210, 'NOT SLOTH!', '#ff4f6a', 0.1)
