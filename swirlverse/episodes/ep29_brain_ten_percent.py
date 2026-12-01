"""EP29 - Do we really only use 10% of our brain? (Short, IS IT TRUE? format with a parallel-world twist, built with shortkit)
Format: IS IT TRUE? (verdict MYTH!) + portal twist ("10% brain world"). Topic family: brain / mind
(today's Shorts were Earth / climate at 07:30 and body / joints at 17:00, and the long was space, so this is a different family).
Gate score: curiosity 5 (one of the most-repeated brain claims; movies and ads still use it), relatable 5 (everyone has a
brain and has heard it), visual 4 (brain zones lighting up one by one, 2% vs 20% bars, a dim 10% brain), fact certainty 5
(neuroscience consensus, many sources), freshness 2 (common myth; our angle is the energy-cost argument plus a parallel
world where people really use 10%) = 21/25.
Facts (checked, 2+ sources each):
- Brain scans (PET / fMRI) show activity across virtually the whole brain; over the course of a day nearly all regions
  are used, just not all at the same moment (Scientific American "Do People Only Use 10 Percent of Their Brains?";
  MIT McGovern Institute 2024; Britannica).
- The brain is about 2% of body weight but uses about 20% of the body's energy (Scientific American; MIT McGovern).
- Damage to almost any area, even small, causes some loss of ability; there is no unused spare region
  (Scientific American; Wikipedia "Ten percent of the brain myth"; Univ. of Washington Neuroscience for Kids).
- Origin unclear: often traced to misreadings of early-1900s psychology and a 1936 self-help book preface
  ("nearly 100 years ago"); no study ever found it (Wikipedia; BPS The Psychologist; Britannica).
Sources: Scientific American, MIT McGovern Institute, Britannica, BPS The Psychologist.
No real people as characters, no brands, no movie references. Generic cartoon brain, old book, room, street."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Do we really use only ten percent of our brain?", cap="Do we really use only 10% of our BRAIN?", gap=0.3),
    dict(who=N, text="Nope! Brain scans show almost every part lights up during a day.",
         cap="NOPE! Brain scans show almost EVERY part lights up during a day.", gap=0.3),
    dict(who=N, text="Your brain is only about two percent of your body weight...",
         cap="Your brain is only about 2% of your body weight...", gap=0.2),
    dict(who=K_, text="...but it burns about twenty percent of your energy!", cap="...but it burns about 20% of your ENERGY!", gap=0.3),
    dict(who=N, text="Why would your body feed a brain that's ninety percent asleep?",
         cap="Why feed a brain that's 90% asleep?", gap=0.3),
    dict(who=N, text="And damage to almost any small spot causes a problem. There are no spare parts!", gap=0.3),
    dict(who=K_, text="So where did ten percent come from?", cap="So where did 10% come from?", gap=0.25),
    dict(who=N, text="Nobody's sure. It spread through old self-help books nearly a hundred years ago.",
         cap="Nobody's sure. It spread through old self-help books nearly 100 years ago.", gap=0.3),
    dict(who=N, text="Only ten percent? Myth! You use all of it, just not all at once.",
         cap="Only 10%? MYTH! You use ALL of it, just not all at once.", gap=0.35),
    dict(who=N, text="But in this parallel world, we really do use only ten percent!", cap="But in this parallel world, we really DO use only 10%!", gap=0.3),
    dict(who=K_, text="Nova, what's two plus... um... who's Nova?", cap="Nova, what's 2 plus... um... who's Nova?", gap=0.35),
    dict(who=N, text="Ten percent world, or full brain? Comment below. A new parallel world, every day.",
         cap="10% world, or full brain? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep29_brain_ten_percent', our_set='room', par_set='street',
    title="Do We REALLY Only Use 10% of Our Brain? \U0001F300 #Swirlverse",
    description=("Do we really only use 10% of our brain? Nope! Brain scans show almost every part of the brain becomes "
                 "active during a normal day, just not all at the same moment. Your brain is only about 2% of your body "
                 "weight but burns about 20% of your energy, so your body would never feed a brain that's 90% asleep. "
                 "And damage to almost any small area causes a problem: there are no spare parts. The 10% idea spread "
                 "through old self-help books nearly 100 years ago, but no study ever found it. Myth! But in this "
                 "parallel world, people really DO use only 10%... \U0001F9E0\n"
                 "10% world or full brain? Comment below \U0001F447\n\n"
                 "Sources: Scientific American, MIT McGovern Institute, Britannica, BPS The Psychologist.\n\n"
                 "#shorts #science #brain #neuroscience #mythbusting #swirlverse"),
    tags=['10 percent of brain', 'do we only use 10 of our brain', '10% brain myth', 'brain myth', 'how much of our brain do we use',
          'brain facts', 'neuroscience', 'human brain', 'myth or fact', 'science myths', 'parallel world', 'science shorts',
          'swirlverse', 'animation'],
    topic='do we only use 10% of our brain / ten percent brain myth (scans show nearly all regions active over a day, brain 2% of body weight but ~20% of energy, damage to almost any spot causes problems, myth spread via self-help books ~1930s; 10%-brain world)',
    category='brain / mind',
    hook='claim on screen at 0 s (10%?) + NOPE + brain lighting up zone by zone by s3 -> 2% vs 20% bars -> 90% asleep? -> no spare parts brain -> old book -> MYTH verdict -> portal 10% world (Kiko forgets Nova)',
)
DROPS = []

PINK, PSH = '#ffb3c8', '#f08fae'
ZONES = [(-190, -70, '#ffd43b'), (-60, -120, '#4fd8ff'), (80, -110, '#7dff9a'), (200, -40, '#ff8a3d'),
         (-140, 60, '#c58cff'), (20, 30, '#ff4fa3'), (170, 90, '#4fd8ff'), (240, 150, '#ffd43b')]

def brain(T, x, y, s=1.0, lit=0.0, t=0.0, dim=False):
    """side view of a brain (front left); lit = how many of the 8 zones glow (0..8, fractional fades in)"""
    col, sh = (PINK, PSH) if not dim else ('#9a8a96', '#7a6a76')
    pts = []
    for i in range(48):
        a = 2*math.pi*i/48; r = 1 + 0.06*math.sin(9*a)
        pts.append((x + 300*s*r*math.cos(a), y + 200*s*r*math.sin(a)*(1 if math.sin(a) < 0 else 0.8)))
    T.shape([(x + 60*s, y + 130*s), (x + 120*s, y + 140*s), (x + 100*s, y + 280*s), (x + 60*s, y + 270*s)], col, lw=7)
    T.shape(pts, col, shadow=sh, shade_dir=(1, 0.4), shade_w=0.2, lw=8)
    for i, (zx, zy, zc) in enumerate(ZONES):
        k = clamp(lit - i)
        if k > 0:
            pul = 0.85 + 0.15*math.sin(tq(t)*8 + i)
            T.glow(x + zx*s, y + zy*s, 85*s, zc, ((1.6, 0.18*k), (1.1, 0.4*k)))
            T.shape(ellipse_pts(x + zx*s, y + zy*s, 62*s*k*pul, 48*s*k*pul, 24), zc, lw=max(3, 5*s), alpha=0.85)
    for k in range(5):
        cx = x - 230*s + k*100*s
        T.stroke([(cx, y - 120*s), (cx + 30*s, y - 60*s), (cx - 10*s, y), (cx + 30*s, y + 60*s)], lw=max(3, 6*s), col=sh)

def sh_cold(K, T, t, u):
    """room: Kiko points at a floating brain with only one zone lit; '10%?' claim on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    K.nova(T, t, **pose('smug', 'hips', x=880))
    K.kiko(T, t, **pose('confused', 'point', x=230, look=(0.8, -0.4)))
    brain(T, 560, 730, 0.6, 1.0, t)
    label(T.c, 'ONLY 10%', 540, 300, 140, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OF YOUR BRAIN?', 540, 460, 110, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.6))

def sh_scan(K, T, t, u):
    """board: brain zones light up one by one, a clock runs to '24 HOURS', NOPE! stamp"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#14183a', '#22285a')
    brain(T, 540, 1000, 1.25, 1 + 7*ease((u - 0.3)/2.6), t)
    kin(T.c, t, 'NOPE!', t - u + 0.05, 540, 330, 190, '#ff4fa3', -0.06)
    hrs = int(24*ease((u - 0.3)/2.6))
    label(T.c, f'{hrs:02d}:00', 540, 1470, 100, '#7dff9a', 0, back((u - 0.3)/0.3, 1.4))
    label(T.c, 'ALMOST ALL OF IT!', 540, 1620, 80, '#ffffff', 0, back((u - 2.0)/0.3, 1.4), FONT, 10)

def weight_icon(T, t, u):
    brain(T, 540, 1450, 0.5, 0, t)

def sh_asleep(K, T, t, u):
    """board: a brain mostly asleep (dim, Zzz) with one lit zone, an energy plug feeding it, '?!'"""
    T.cx, T.cy, T.z = 540, 960, 1.02 + 0.02*ease(u/2)
    board(T, t)
    brain(T, 540, 1000, 1.1, 1.0, t, dim=True)
    for i in range(3):
        k = ((u*0.8 + i/3) % 1)
        label(T.c, 'Z', 760 + 80*k + i*10, 760 - 260*k, 60 + 50*k, '#c9b8ff', 0.1, 1 - k)
    label(T.c, '90% ASLEEP?', 540, 330, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'WASTE OF ENERGY!', 540, 1560, 90, '#ff4fa3', 0.02, back((u - 1.4)/0.3, 1.5))

def sh_spare(K, T, t, u):
    """board: brain with small red X spots appearing; each spot pops a lost-skill tag; NO SPARE PARTS"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.012*u
    board(T, t, '#1f2a4a', '#2c3a63')
    brain(T, 540, 1000, 1.2, 8, t)
    for i, ((zx, zy, _), name) in enumerate(zip((ZONES[0], ZONES[3], ZONES[5]), ('TALKING', 'SEEING', 'MOVING'))):
        k = back((u - 0.5 - i*0.7)/0.25, 2.0)
        if k > 0:
            cx, cy = 540 + zx*1.2, 1000 + zy*1.2
            T.stroke([(cx - 40*k, cy - 40*k), (cx + 40*k, cy + 40*k)], lw=16, col='#ff2d55')
            T.stroke([(cx - 40*k, cy + 40*k), (cx + 40*k, cy - 40*k)], lw=16, col='#ff2d55')
            label(T.c, name + '?', (250, 540, 830)[i], 1430, 64, '#ffd43b', (-0.06, 0.03, 0.06)[i], k)
    label(T.c, 'SMALL DAMAGE =', 540, 330, 100, '#ffffff', -0.02, back(u/0.3, 1.4))
    label(T.c, 'BIG PROBLEM', 540, 460, 110, '#ff4fa3', 0.02, back((u - 0.2)/0.3, 1.4))
    label(T.c, 'NO SPARE PARTS!', 540, 1640, 100, '#7dff9a', -0.03, back((u - 2.6)/0.3, 1.5))

def sh_book(K, T, t, u):
    """board: an old dusty self-help book opens, '10%!' flies out, 'NO STUDY EVER FOUND IT' stamp"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*ease(u/2)
    board(T, t, '#3a2a1a', '#4a3826')
    op = ease((u - 0.2)/0.6)
    T.shape(rect(190, 900, 350, 480), '#8b5a2b', shadow='#6b4220', shade_dir=(1, 0), shade_w=0.2, lw=9)
    T.shape([(540, 900), (540 + 350*op, 900 - 40*op), (540 + 350*op, 1340 - 40*op), (540, 1380)], '#f5e6c8', lw=9)
    for k in range(5):
        yy = 990 + k*70
        T.stroke([(240, yy), (490, yy)], lw=6, col='#c9a26b')
    kin(T.c, t, '10%!', t - u + 0.8, 700 + 30*math.sin(tq(t)*3), 700, 170, '#ffd43b', 0.08)
    label(T.c, 'OLD SELF-HELP BOOKS', 540, 330, 90, '#ffffff', -0.02, back(u/0.3, 1.4))
    label(T.c, '~100 YEARS AGO', 540, 460, 80, '#ffd43b', 0.02, back((u - 0.2)/0.3, 1.4))
    label(T.c, 'NO STUDY EVER FOUND IT', 540, 1560, 72, '#7dff9a', -0.03, back((u - 2.4)/0.3, 1.5))

def sh_dim(K, T, t, u):
    """parallel street: Kiko with a mostly dim brain bubble, confused at Nova; '???' and '10% MODE'"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.nova(T, t, **pose('shock', 'hands_head', x=880))
    K.kiko(T, t, **pose('confused', 'shrug', x=260, look=(0.8, -0.3)))
    T.shape(ellipse_pts(330, 640, 230, 170, 30), '#ffffff', lw=8)
    brain(T, 330, 640, 0.55, 1.0, t, dim=True)
    label(T.c, '10% MODE', 540, 300, 120, '#ffd43b', -0.03, back((u - 0.1)/0.3, 1.5))
    kin(T.c, t, '???', t - u + 1.6, 600, 880, 120, '#ff4fa3', 0.06)

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_scan, sfx='swoop')
    K.stat(K.L(2), '2%', label_txt='OF YOUR WEIGHT', sub='about 1.4 kg / 3 lb', col='#7fd0ff', icon=weight_icon)
    K.compare(K.L(3), 'BODY WEIGHT', 'ENERGY USED', 2, 20, title='YOUR BRAIN', unit='%')
    K.custom(K.L(4), sh_asleep, sfx='blip')
    K.custom(K.L(5), sh_spare, sfx='pop')
    K.kcu(K.L(6), par=False, emo='confused', gest='shrug')
    K.custom(K.L(7), sh_book, sfx='swoop')
    K.verdict(K.L(8), 'MYTH!', sub='you use all of it, just not all at once')
    K.hook(K.L(9), portal_line=9, portal_f=0.45)
    K.arrive(tag_text='WORLD #29 · 10% BRAINS')
    K.custom(K.S(10) + 0.2, sh_dim, sfx='boing')
    K.end(K.L(11), poll=('10% WORLD', 'FULL BRAIN'))

def thumbnail(c, K):
    """'YOUR BRAIN 90% ASLEEP?!' (asked in the video) + shocked Kiko + big glowing brain (all zones lit, as in the video), 'MYTH!' sticker (the verdict in the video)"""
    burst(c, W, H, 620, 1150, '#fff3c4', '#4fd8ff', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    brain(T, 690, 1170, 1.05, 8, 0.3)
    P = pose('shock', 'hands_head'); P.update(x=210, y=2300, s=1.6, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'YOUR BRAIN', 540, 250, 190, max_w=1000)
    big_text(c, '90% ASLEEP?!', 540, 470, 170, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 820, 760, 170, 'MYTH!', '#ff2d55', 0.12)
