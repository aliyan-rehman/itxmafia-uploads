# SPINE: Kiko climbs a hearing ladder (you -> dog -> cat -> mouse -> porpoise) while the sound waves squeeze tighter and
# the frequency meter rises past what humans can hear, until the top rung turns out to be a tiny moth, so the smallest ear wins.
"""EP56 - Which Animal Hears the HIGHEST Sounds? (Short, FORMATS.md §4d LADDER, animal senses / sound family)
Format: §4d LADDER (6 rungs at 0 s, values hidden, the last name hidden too) with a plot-twist winner (a moth).
Mandatory K.punch frame 0 ('300,000 Hz?!' / 'WHO HEARS THIS?!' + a giant moth inside tight sound rings + Kiko holding
her ears, all visible at 0.0 s) and a seamless loop (loop=True, the last frame rebuilds frame 0 with DOG! / MOTH! chips).
Topic family: animal senses / sound. Yesterday's last Short was food psychology (orange cup), so this is different.
Experiment (one variable): AUDIBLE-THEN-SILENT BEEP. On the YOU rung a real beep plays; on every higher rung the
waves keep pulsing on screen but there is no beep, and a crossed-out speaker + 'TOO HIGH FOR YOU' shows, so the viewer
'hears' the limit of their own ears. Compare % viewed and likes/views with the other ladders (Sleep, Divers, Coldest).
Gate score: curiosity 5 (which animal + a twist answer), relatable 4 (your ears, dog whistles, cats),
visual 4 (sound waves squeeze tighter on one meter), fact certainty 5 (LSU table + peer-reviewed Biology Letters +
SciAm/Nature + EarthSky), freshness 4 (hearing lists exist, the wax-moth record is little known) = 22/25.
Facts (checked, 2+ sources each):
- Humans hear up to about 20,000 Hz (20 kHz), lower with age: EarthSky 2013 ('20kHz maximum, dropping to around
  12-15kHz as we age'); LSU 'How Well Do Dogs and Other Animals Hear?' table (human 64-23,000 Hz, approximate).
- Dog up to ~45,000 Hz, cat ~64,000 Hz, mouse ~91,000 Hz, porpoise ~150,000 Hz: LSU (Strain) table based on Heffner;
  dolphins ~160 kHz per EarthSky. LSU notes studies used different methods, so these are approximate (script rounds).
- Greater wax moth (Galleria mellonella) hears frequencies approaching 300 kHz, 'the highest frequency sensitivity of
  any animal': Moir, Jackson & Windmill 2013, Biology Letters 9(4):20130241 (PMC3730633); Scientific American / Nature
  2013 ('higher than any bat can squeak'); EarthSky 2013.
- Highest known bat echolocation calls 212 kHz: Moir et al. 2013 abstract; Scientific American 2013.
Sources: LSU School of Veterinary Medicine, Moir et al. 2013 (Biology Letters), Scientific American (Nature), EarthSky.
No real people, no brands. Generic original drawings (dog, cat, mouse, porpoise, moth)."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal hears the highest sounds?", cap="Which animal hears the HIGHEST sounds?", gap=0.06),
    dict(who=N, text="You? Up to twenty thousand hertz. Hear that beep?", cap="YOU? Up to 20,000 Hz. Hear that BEEP?", gap=0.08),
    dict(who=N, text="A dog? Forty-five thousand!", cap="A DOG? 45,000 Hz!", gap=0.08),
    dict(who=N, text="A cat? Sixty-four thousand!", cap="A CAT? 64,000 Hz!", gap=0.08),
    dict(who=N, text="A mouse? Ninety-one thousand!", cap="A MOUSE? 91,000 Hz!", gap=0.08),
    dict(who=N, text="A porpoise? A hundred and fifty thousand!", cap="A PORPOISE? 150,000 Hz!", gap=0.08),
    dict(who=K_, text="So the porpoise wins!", cap="So the PORPOISE wins!", gap=0.08),
    dict(who=N, text="Nope! A tiny moth. Three hundred thousand! Higher than any bat can squeak!",
         cap="NOPE! A tiny MOTH: 300,000 Hz! Higher than any BAT can squeak!", gap=0.1),
    dict(who=N, text="Scientists think it helps the moth hear hungry bats coming!",
         cap="Scientists think it helps the moth hear hungry BATS coming!", gap=0.1),
    dict(who=K_, text="Dog ears or moth ears? Comment below!",
         cap="DOG ears or MOTH ears? Comment below!", gap=1.3),
]
META = dict(
    id='ep56_highest_hearing', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Which Animal Hears the HIGHEST Sounds? \U0001F300 #Swirlverse",
    description=("Which animal hears the highest sounds? Let's climb the hearing ladder! \U0001F442\n"
                 "• You: up to about 20,000 Hz (vibrations per second), less as we get older\n"
                 "• Dog: about 45,000 Hz\n"
                 "• Cat: about 64,000 Hz\n"
                 "• Mouse: about 91,000 Hz\n"
                 "• Porpoise: about 150,000 Hz\n"
                 "• The winner is tiny: the greater wax moth hears up to about 300,000 Hz, the highest of any animal "
                 "ever measured (2013). That's higher than any bat can squeak (the highest known bat calls are about "
                 "212,000 Hz). Scientists think it helps the moth hear hungry bats coming.\n"
                 "Dog ears or moth ears? Comment below \U0001F447 Send this to someone who never listens \U0001F602\n\n"
                 "Sources: LSU School of Veterinary Medicine (hearing ranges), Moir, Jackson & Windmill 2013 "
                 "(Biology Letters), Scientific American, EarthSky.\n\n"
                 "#shorts #science #animals #hearing #sciencefacts #swirlverse"),
    tags=['which animal has the best hearing', 'best hearing animal', 'animal hearing', 'hearing range', 'wax moth',
          'dog hearing', 'cat hearing', 'highest frequency', 'ultrasound', 'animal facts', 'science shorts',
          'science facts', 'swirlverse', 'animation', 'what if'],
    topic="which animal hears the highest sounds / hearing-frequency ladder (human ~20 kHz - EarthSky, LSU 23 kHz; dog ~45 kHz, cat ~64 kHz, mouse ~91 kHz, porpoise ~150 kHz - LSU (Heffner data), dolphins ~160 kHz EarthSky; greater wax moth ~300 kHz, highest of any animal - Moir, Jackson & Windmill 2013 Biology Letters, SciAm/Nature, EarthSky; top bat calls 212 kHz - Moir 2013, SciAm)",
    category='animals / senses / sound',
    hook="K.punch '300,000 Hz?!' / 'WHO HEARS THIS?!' + giant moth inside tight sound rings + Kiko holding her ears at frame 0 -> HEARING LADDER wide (6 rungs, values hidden, last name '???') -> one scene per rung, waves squeeze tighter and the side meter rises: you 20k (real beep), dog 45k, cat 64k, mouse 91k, porpoise 150k (silent + 'TOO HIGH FOR YOU') -> Kiko 'porpoise wins!' -> NOPE: wax moth 300k, bat 212k below it -> full ladder 'MOTH WINS!' -> night sky: bat swoops in with its call waves, moth hears it and dives away (bat 212k vs moth 300k) -> Kiko: dog or moth ears? -> punch frame rebuilt with DOG! / MOTH! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []

INK = '#1d1420'
GOLD = '#ffd43b'
RUNGS = [  # name, Hz, label, bar colour
    ('YOU', 20000, '20,000 Hz', '#ffd43b'),
    ('DOG', 45000, '45,000 Hz', '#ffa94d'),
    ('CAT', 64000, '64,000 Hz', '#ff7b54'),
    ('MOUSE', 91000, '91,000 Hz', '#ff5fa2'),
    ('PORPOISE', 150000, '150,000 Hz', '#4fb8ff'),
    ('TINY MOTH', 300000, '300,000 Hz', '#4fffc8'),
]
NR = len(RUNGS)
ROW_Y = [650, 815, 980, 1145, 1310, 1475]
BX0, BX1 = 290, 1010
REVEAL = [None]*NR
HMAX = 300000.0

def bgcol(i):
    return [('#3a8fd8', '#0d2a52'), ('#ffcf7a', '#c46a2a'), ('#ff9a7a', '#8a2a4a'), ('#c9b3ff', '#4a2f8a'),
            ('#2fa8d8', '#06305a'), ('#1b3a3a', '#03120f')][i]

# ------------------------------------------------------------------ helpers
def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()

def stars(T, t, n=60, seed=1, a=1.0):
    for i in range(n):
        x = (i*137.5 + seed*41) % 1080; y = (i*263.1 + seed*29) % 1920
        tw = 0.6 + 0.4*math.sin(t*3 + i)
        T.dot(x, y, 2 + (i % 3), mixc('#000000', '#ffffff', a*tw))

def waves(T, t, x, y, n, col='#ffffff', r0=60, r1=520, speed=1.0, side=0, alpha=0.85, lw=9):
    """sound rings travelling outward; n = rings on screen (more rings = higher pitch = tighter waves).
    side: 0 = full circles, -1 = only the left arcs (coming in from the left), 1 = right arcs"""
    span = r1 - r0
    ph = (t*speed*0.6) % 1.0
    for k in range(n):
        f = ((k + ph)/n)
        r = r0 + span*f
        a = alpha*(1 - f)**0.6
        if side == 0:
            pts = ellipse_pts(x, y, r, r, 60)
            T.stroke(pts + [pts[0]], lw=lw, col=col, alpha=a)
        else:
            a0 = math.pi*0.72 if side < 0 else -math.pi*0.28
            pts = [(x + r*math.cos(a0 + j*math.pi*0.56/24), y + r*math.sin(a0 + j*math.pi*0.56/24)) for j in range(25)]
            T.stroke(pts, lw=lw, col=col, alpha=a)

def speaker(T, x, y, s=1.0, muted=False, k=1.0):
    if k <= 0.01: return
    s = s*k
    T.shape([(x - 60*s, y - 30*s), (x - 25*s, y - 30*s), (x + 20*s, y - 70*s), (x + 20*s, y + 70*s), (x - 25*s, y + 30*s),
             (x - 60*s, y + 30*s)], '#ffffff', lw=7*s)
    if muted:
        T.stroke([(x + 45*s, y - 40*s), (x + 115*s, y + 40*s)], lw=14*s, col='#ff4f6a')
        T.stroke([(x + 45*s, y + 40*s), (x + 115*s, y - 40*s)], lw=14*s, col='#ff4f6a')
    else:
        for j in range(2):
            r = (55 + j*35)*s
            pts = [(x + 25*s + r*math.cos(a), y + r*math.sin(a)) for a in np.linspace(-0.8, 0.8, 12)]
            T.stroke(pts, lw=9*s, col='#ffffff')

# ------------------------------------------------------------------ the animals (original generic drawings)
DOGC, DOG_EAR = '#d9a066', '#8a5a33'
def dog(T, t, x, y, s=1.0, perk=0.0):
    """sitting dog, front view, ears perk up with perk"""
    sh = mixc(DOGC, '#000000', 0.18)
    T.shape(ellipse_pts(x, y + 170*s, 150*s, 190*s, 36), DOGC, shadow=sh, lw=8)
    T.shape(ellipse_pts(x, y + 210*s, 80*s, 120*s, 28), '#f6e2c4', lw=0, line=False)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*80*s, y + 350*s, 55*s, 30*s, 18), DOGC, lw=6)
        ea = -0.3 - 0.9*perk
        tipx, tipy = x + sx*(150 + 20*perk)*s, y + (40 - 190*perk)*s
        T.shape([(x + sx*60*s, y - 70*s), (tipx, tipy), (x + sx*120*s, y + 20*s)], DOG_EAR, lw=6)
    T.shape(ellipse_pts(x, y - 20*s, 115*s, 105*s, 36), DOGC, shadow=sh, lw=7)
    T.shape(ellipse_pts(x, y + 35*s, 62*s, 45*s, 28), '#f6e2c4', lw=6)
    T.shape(ellipse_pts(x, y + 10*s, 22*s, 15*s, 16), '#2a1a14', lw=4)
    for ex in (-42, 42): T.dot(x + ex*s, y - 45*s, 14*s, '#2a1a14')
    T.shape(ellipse_pts(x, y + 72*s, 22*s, 20*s, 18), '#ff7a90', lw=5)
    wag = math.sin(t*10)*0.5
    T.stroke([(x + 130*s, y + 300*s), (x + 210*s, y + (250 - 60*wag)*s)], lw=20*s, col=sh)

CATC, CAT_S = '#ffa94d', '#e0822a'
def cat(T, t, x, y, s=1.0, perk=0.0):
    """sitting cat, front view, big pointy ears that swivel"""
    sw = math.sin(t*3)*0.15
    tail = [(x + 120*s + i*18*s, y + 330*s - i*i*4*s) for i in range(8)]
    T.stroke(tail, lw=24*s, col=CAT_S)
    T.shape(ellipse_pts(x, y + 190*s, 130*s, 180*s, 36), CATC, shadow=CAT_S, lw=8)
    T.shape(ellipse_pts(x, y + 230*s, 70*s, 110*s, 28), '#fff1dc', lw=0, line=False)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*65*s, y + 360*s, 45*s, 25*s, 18), CATC, lw=6)
        b = x + sx*70*s
        T.shape([(b - sx*40*s, y - 80*s), (b + sx*(50 + 20*perk)*s + sw*sx*30*s, y - (210 + 40*perk)*s), (b + sx*65*s, y - 30*s)],
                CATC, lw=6)
        T.shape([(b - sx*15*s, y - 85*s), (b + sx*(42 + 16*perk)*s + sw*sx*30*s, y - (175 + 35*perk)*s), (b + sx*45*s, y - 55*s)],
                '#ffb3c8', lw=0, line=False)
    T.shape(ellipse_pts(x, y - 10*s, 125*s, 105*s, 36), CATC, shadow=CAT_S, lw=7)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*45*s, y - 25*s, 24*s, 30*s, 18), '#c7f56b', lw=4)
        T.shape(ellipse_pts(x + sx*45*s, y - 25*s, 7*s, 24*s, 12), '#1d1420', lw=0, line=False)
        for j in (-1, 1):
            T.stroke([(x + sx*60*s, y + 30*s + j*8*s), (x + sx*170*s, y + 20*s + j*25*s)], lw=4, col='#1d1420')
    T.shape([(x - 14*s, y + 18*s), (x + 14*s, y + 18*s), (x, y + 34*s)], '#ff6f9a', lw=4)
    for j in range(3):
        T.stroke([(x - 30*s + j*30*s, y - 110*s), (x - 25*s + j*30*s, y - 80*s)], lw=7*s, col=CAT_S)

def mouse(T, t, x, y, s=1.0, perk=0.0):
    """front-view mouse with huge round ears"""
    b = 4*math.sin(t*6)
    T.stroke([(x + 80*s, y + 260*s), (x + 200*s, y + 240*s + 15*math.sin(t*5)), (x + 250*s, y + 180*s)], lw=10*s, col='#ff9fb8')
    T.shape(ellipse_pts(x, y + 170*s + b, 120*s, 130*s, 36), '#c9c3d9', shadow='#a7a0bd', lw=8)
    T.shape(ellipse_pts(x, y + 200*s + b, 60*s, 80*s, 24), '#ece8f5', lw=0, line=False)
    er = (110 + 25*perk)*s
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*120*s, y - 110*s + b, er, er, 32), '#d6d0e6', lw=7)
        T.shape(ellipse_pts(x + sx*120*s, y - 110*s + b, er*0.62, er*0.62, 24), '#ffb3c8', lw=5)
    T.shape(ellipse_pts(x, y - 10*s + b, 105*s, 90*s, 36), '#d6d0e6', lw=8)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*38*s, y - 30*s + b, 18*s, 22*s, 12), '#ffffff', lw=5)
        T.dot(x + sx*38*s, y - 26*s + b, 8*s, '#1d1420')
        for j in (-1, 1):
            T.stroke([(x + sx*30*s, y + 40*s + b + j*6*s), (x + sx*150*s, y + 30*s + b + j*22*s)], lw=4, col='#5a5470')
    T.shape(ellipse_pts(x, y + 35*s + b, 16*s, 13*s, 10), '#ff6f9a', lw=5)

def porpoise(T, t, x, y, s=1.0, ang=0.0):
    """side view porpoise facing left, small rounded head, no beak"""
    bob = 8*math.sin(t*1.6)
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py):
        return (x + (px*ca - py*sa)*s, y + (px*sa + py*ca)*s + bob)
    body = [(-300, 0), (-250, -60), (-120, -100), (60, -95), (220, -55), (330, -12), (335, 10), (220, 40), (60, 80),
            (-120, 75), (-250, 45)]
    T.shape([P(*p) for p in [(315, -8), (440, -34), (405, 0), (440, 34), (315, 8)]], '#5f7590', lw=7)   # flat flukes
    T.shape([P(*p) for p in body], '#7a92ad', shadow='#5c728c', shade_dir=(0, -1), shade_w=0.3, lw=8)
    T.shape([P(*p) for p in [(-260, 30), (-120, 70), (60, 75), (200, 38), (-60, 40)]], '#dfe8f2', lw=0, line=False)
    T.shape([P(*p) for p in [(-10, -98), (60, -185), (110, -88)]], '#5f7590', lw=7)
    T.shape([P(*p) for p in [(-120, 55), (-170, 140), (-60, 70)]], '#5f7590', lw=6)
    ex, ey = P(-215, -20)
    T.shape(ellipse_pts(ex, ey, 16*s, 16*s, 14), '#ffffff', lw=4); T.dot(ex - 3*s, ey, 8*s, '#1d1420')
    mx, my = P(-275, 18)
    T.stroke([(mx, my), P(-250, 30), P(-215, 22)], lw=5, col='#1d1420')   # smile

MOTHC, MOTH_S = '#d8c39a', '#a8906a'
def moth(T, t, x, y, s=1.0, flap=True):
    """a fuzzy, friendly moth seen from above: 4 dusty wings, feathery antennae"""
    fl = 0.12*math.sin(t*16) if flap else 0.0
    for sx in (-1, 1):
        k = 1 - abs(fl)
        T.shape([(x + sx*20*s, y - 30*s), (x + sx*(260*k)*s, y - 230*s), (x + sx*(330*k)*s, y - 120*s), (x + sx*(250*k)*s, y + 10*s),
                 (x + sx*25*s, y + 20*s)], MOTHC, shadow=MOTH_S, shade_dir=(sx, 0.4), shade_w=0.3, lw=8)
        T.shape([(x + sx*20*s, y + 25*s), (x + sx*(220*k)*s, y + 60*s), (x + sx*(200*k)*s, y + 190*s), (x + sx*30*s, y + 120*s)],
                '#c7ae84', shadow=MOTH_S, lw=8)
        T.shape(ellipse_pts(x + sx*190*k*s, y - 110*s, 40*s*k, 34*s, 20), '#8a6f4a', lw=5)
        T.shape(ellipse_pts(x + sx*190*k*s, y - 110*s, 16*s*k, 14*s, 12), '#f6e7c8', lw=0, line=False)
        T.stroke([(x + sx*8*s, y - 120*s), (x + sx*70*s, y - 260*s), (x + sx*120*s, y - 300*s)], lw=7*s, col='#6b5536')
        for j in range(5):
            bx, by = x + sx*(20 + j*20)*s, y - (150 + j*30)*s
            T.stroke([(bx, by), (bx + sx*30*s, by + 12*s)], lw=4*s, col='#6b5536')
    T.shape(ellipse_pts(x, y + 30*s, 42*s, 150*s, 28), '#bfa57a', shadow='#8f7650', lw=7)
    for j in range(4):
        T.stroke([(x - 36*s, y + (-10 + j*45)*s), (x + 36*s, y + (-10 + j*45)*s)], lw=5*s, col='#8f7650')
    T.shape(ellipse_pts(x, y - 110*s, 52*s, 48*s, 24), '#cdb38a', lw=7)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*24*s, y - 120*s, 17*s, 20*s, 14), '#1d1420', lw=3)
        T.dot(x + sx*20*s, y - 127*s, 6*s, '#ffffff')
    T.stroke([(x - 18*s, y - 88*s), (x, y - 80*s), (x + 18*s, y - 88*s)], lw=5*s, col='#1d1420')
    # the hearing spot (the ear is on the body, under the wings)
    T.glow(x, y - 20*s, 26*s, '#4fffc8', rings=((2.6, 0.18), (1.7, 0.35), (1.2, 0.8)))

def bat_icon(T, x, y, s=1.0):
    T.shape([(x, y - 20*s), (x - 60*s, y - 50*s), (x - 120*s, y - 20*s), (x - 95*s, y + 5*s), (x - 60*s, y - 5*s), (x - 35*s, y + 25*s),
             (x, y + 10*s), (x + 35*s, y + 25*s), (x + 60*s, y - 5*s), (x + 95*s, y + 5*s), (x + 120*s, y - 20*s), (x + 60*s, y - 50*s)],
            '#8a6aa8', lw=6)
    for sx in (-1, 1):
        T.shape([(x + sx*8*s, y - 22*s), (x + sx*20*s, y - 55*s), (x + sx*28*s, y - 22*s)], '#8a6aa8', lw=5)
        T.dot(x + sx*12*s, y - 8*s, 5*s, '#ffffff')

def icon(T, t, i, x, y):
    """tiny row icons for the ladder"""
    if i == 0:
        T.shape(ellipse_pts(x, y, 42, 58, 24), '#ffd2b3', lw=5)
        T.stroke([(x - 10, y - 30), (x + 18, y - 20), (x + 10, y + 10), (x - 5, y + 20)], lw=6, col='#c48a6a')
    elif i == 1:
        T.shape(ellipse_pts(x, y, 50, 46, 24), DOGC, lw=5)
        for sx in (-1, 1): T.shape([(x + sx*30, y - 30), (x + sx*62, y - 10), (x + sx*48, y + 30)], DOG_EAR, lw=4)
        T.dot(x, y + 8, 9, '#2a1a14')
    elif i == 2:
        T.shape(ellipse_pts(x, y + 6, 52, 44, 24), CATC, lw=5)
        for sx in (-1, 1): T.shape([(x + sx*14, y - 30), (x + sx*42, y - 66), (x + sx*48, y - 16)], CATC, lw=4)
    elif i == 3:
        for sx in (-1, 1): T.shape(ellipse_pts(x + sx*38, y - 30, 32, 32, 18), '#d6d0e6', lw=4)
        T.shape(ellipse_pts(x, y + 6, 42, 38, 20), '#d6d0e6', lw=5)
    elif i == 4:
        T.shape([(x - 60, y), (x - 30, y - 25), (x + 30, y - 22), (x + 60, y), (x + 30, y + 18), (x - 30, y + 18)], '#7a92ad', lw=5)
        T.shape([(x + 55, y), (x + 80, y - 25), (x + 80, y + 25)], '#5f7590', lw=4)
    elif i == 5:
        moth(T, t, x, y + 10, 0.22, flap=False)
    else:
        T.shape(ellipse_pts(x, y, 34, 34, 16), GOLD, lw=5)
        X, Y = T.xf((x, y + 17))
        label(T.c, '?', X, Y, 50, '#ffffff', 0, 1.0, FONT, 6)

# ------------------------------------------------------------------ frequency meter (right side)
MX, MY0, MY1 = 985, 640, 1520
def my(v):
    return MY1 - (MY1 - MY0)*clamp(v/HMAX)

def meter(T, t, v):
    """vertical meter, 0 at the bottom, 300,000 Hz at the top. Above the YOU line it is the 'can't hear' zone."""
    T.shape(rect(MX - 34, MY0 - 30, 68, MY1 - MY0 + 50), '#f4f8fb', lw=7)
    yv = my(v)
    T.shape(rect(MX - 16, yv, 32, MY1 - yv + 10), GOLD if v <= 21000 else '#4fffc8', lw=0, line=False)
    yh = my(20000)
    T.stroke([(MX - 34, yh), (MX - 80, yh)], lw=9, col='#ff4f6a')
    T.shape([(MX - 80, yv), (MX - 125, yv - 28), (MX - 125, yv + 28)], GOLD, lw=6)
    speaker(T, MX - 10, MY1 + 110, 0.55, muted=v > 21000)

# ------------------------------------------------------------------ Kiko reacting
def kiko_react(K, T, t, i, x=230, y=1820, s=0.52):
    if i == 0:
        K.kiko(T, t, **pose('happy', 'finger_up', x=x, y=y, s=s, look=(0.5, -0.3)))
    else:
        K.kiko(T, t, **pose('confused' if i < 3 else 'shock', 'shrug' if i < 3 else 'hands_head', x=x, y=y, s=s, look=(0.5, -0.3)))

# ------------------------------------------------------------------ the ladder
def rung_fill(i, t):
    r = REVEAL[i]
    if r is None or t < r: return 0.0
    return ease((t - r)/0.9)

def ladder(T, t, focus=None, show_title=True):
    c = T.c
    for i, (name, v, lab_, col) in enumerate(RUNGS):
        y = ROW_Y[i]
        f = rung_fill(i, t)
        hl = focus == i
        T.shape(rect(BX0, y - 62, BX1 - BX0, 124), '#0b1530' if not hl else '#1a3a5a', lw=8)
        if f > 0.01:
            w = max((BX1 - BX0)*(v/HMAX)*f, 18)
            T.shape(rect(BX0, y - 62, w, 124), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=7)
        X, Y = T.xf((BX0 + 360, y + 38))
        label(c, lab_ if f > 0 else '? Hz', X, Y, 58*T.z, '#ffffff' if f > 0 else GOLD, -0.02, 1.0, FONT, 9*T.z)
        nX, nY = T.xf((BX0 + 360, y - 20))
        nm = name if (i < NR - 1 or f > 0) else '???'
        label(c, nm, nX, nY, max(48*T.z, 48), GOLD if hl else '#ffffff', 0, 1.0, FONT, 8*T.z)
        icon(T, t, i if (i < NR - 1 or f > 0) else 6, 150, y)
    if show_title:
        label(c, 'THE HEARING LADDER', 540, 300, 92, '#ffffff', -0.03, 1.0)
        label(c, 'WHO HEARS THE HIGHEST?', 540, 440, 66, GOLD, 0.02, 1.0, FONT, 9)

def ladder_bg(T, t):
    grad(T.c, '#3a2f8f', '#0a0620')
    stars(T, t, 40, 9, 0.5)

# ------------------------------------------------------------------ shots
def punch_hero(T, t, x, y, k):
    """frame-0 hero: a giant moth inside very tight sound rings"""
    waves(T, t, 540, 930, 16, '#4fffc8', r0=200, r1=560, speed=1.6, alpha=0.75, lw=7)
    moth(T, t, 540, 930, 1.15*k)

PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.6, -0.2))
NWAVES = [4, 7, 9, 12, 16, 24]

def sh_wide(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    ladder(T, t)

def make_rung(i):
    """the animal itself, sound waves squeezing in to its ear, meter rising, Kiko reacting"""
    def fn(K, T, t, u):
        name, v, lab_, col = RUNGS[i]
        prev = RUNGS[i - 1][1] if i else 0.0
        r = REVEAL[i] if REVEAL[i] is not None else t + 1
        t0 = t - u
        dk = ease((t - t0)/max(0.3, (r + 0.3) - t0))
        val = prev + (v - prev)*dk
        top, bot = bgcol(i)
        grad(T.c, top, bot)
        if i == 5: stars(T, t, 50, 4, 0.7)
        T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
        perk = clamp((t - r + 0.2)/0.4) if t >= r - 0.2 else 0.0
        if i == 0:
            waves(T, t, 470, 1050, NWAVES[0], '#ffffff', r0=120, r1=560, speed=1.0)
            K.kiko(T, t, **pose('happy', 'finger_up', x=470, y=1720, s=0.95, look=(0.4, -0.4)))
        elif i == 1:
            waves(T, t, 470, 1000, NWAVES[1], '#ffffff', r0=230, r1=600, speed=1.2)
            dog(T, t, 470, 1000, 1.25, perk)
        elif i == 2:
            waves(T, t, 470, 1000, NWAVES[2], '#ffffff', r0=230, r1=600, speed=1.3)
            cat(T, t, 470, 1020, 1.2, perk)
        elif i == 3:
            waves(T, t, 470, 960, NWAVES[3], '#ffffff', r0=250, r1=600, speed=1.4)
            mouse(T, t, 470, 1020, 1.15, perk)
        elif i == 4:
            for j in range(9):   # bubbles
                bx = (j*157 + 40) % 900 + 60; by = 1800 - ((t*120 + j*230) % 1300)
                T.shape(ellipse_pts(bx, by, 14 + j % 3*6, 14 + j % 3*6, 14), '#bfefff', lw=4, alpha=0.6)
            waves(T, t, 470, 1050, NWAVES[4], '#ffffff', r0=200, r1=600, speed=1.5)
            porpoise(T, t, 500, 1050, 1.05)
        else:
            waves(T, t, 470, 1050, NWAVES[5], '#4fffc8', r0=200, r1=600, speed=1.8, alpha=0.7, lw=7)
            moth(T, t, 470, 1050, 1.05)
        T.cx, T.cy, T.z = 540, 960, 1.0
        if i > 0:
            kiko_react(K, T, t, i)
        meter(T, t, val)
        if t >= r:
            kk = back((t - r)/0.3, 1.7)
            label(T.c, lab_, 540, 300, 128 if len(lab_) < 10 else 112, col, -0.04, kk)
            if i >= 1:
                label(T.c, 'TOO HIGH FOR YOU!', 540, 420, 58, '#ffffff', 0.02, back((t - r - 0.35)/0.3, 1.6), FONT, 9)
            else:
                label(T.c, 'BEEEEP!', 540, 420, 66, '#ffffff', 0.02, back((t - r - 0.1)/0.3, 1.6), FONT, 9)
        else:
            label(T.c, '? Hz', 540, 300, 140, GOLD, -0.04, 1.0)
        label(T.c, name if i else 'YOUR EARS', 540, 550, 72, '#ffffff', 0.02, 1.0, FONT, 9)
    return fn

def sh_kiko(K, T, t, u):
    """Kiko, smug, next to the porpoise: porpoise wins"""
    grad(T.c, *bgcol(4))
    T.cx, T.cy, T.z = 540, 960, 1.0
    waves(T, t, 560, 900, NWAVES[4], '#ffffff', r0=180, r1=520, speed=1.5, alpha=0.5)
    porpoise(T, t, 600, 880, 0.75, -0.15)
    meter(T, t, 150000)
    K.kiko(T, t, **pose('smug', 'point', x=380, y=1800, s=0.85, look=(0.4, -0.4)))
    label(T.c, 'PORPOISE WINS!', 540, 300, 112, GOLD, -0.04, back((u - 0.05)/0.3, 1.6))

def sh_moth(K, T, t, u):
    make_rung(5)(K, T, t, u)
    r = REVEAL[5]
    if r is not None and t > r + 1.6:
        k = back((t - r - 1.6)/0.3, 1.6)
        # the fastest bat call sits BELOW the moth on the meter
        yb = my(212000)
        bat_icon(T, MX - 200, yb, 0.75*k)
        X, Y = MX - 200, yb + 70
        label(T.c, 'BAT 212,000', X - 20, Y, 50, '#ffffff', 0, k, FONT, 7)

def sh_bat(K, T, t, u):
    """night sky: a bat swoops in with its call waves, the moth hears it and dives away"""
    grad(T.c, '#0d1b3a', '#02030a')
    stars(T, t, 70, 6, 0.8)
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.shape(ellipse_pts(170, 590, 70, 70, 30), '#fff4c8', lw=6)
    bx, by = -60 + 520*ease(u/3.2), 820 + 60*math.sin(u*3)
    waves(T, t, bx + 60, by, 8, '#ff9fd1', r0=40, r1=420, speed=2.0, side=1, alpha=0.8, lw=7)
    bat_icon(T, bx, by, 1.9)
    dive = ease(clamp((u - 1.2)/1.0))
    mx, my_ = 760 + 60*dive, 900 + 520*dive
    moth(T, t, mx, my_, 0.55)
    if u > 1.0:
        label(T.c, 'I HEARD THAT!', mx - 40, my_ - 230, 56, '#4fffc8', 0.04, back((u - 1.0)/0.3, 1.6), FONT, 8)
    label(T.c, 'BAT CALL: UP TO 212,000 Hz', 540, 300, 64, '#ff9fd1', -0.02, back((u - 0.05)/0.3, 1.6), FONT, 9)
    label(T.c, 'MOTH HEARS: 300,000 Hz', 540, 420, 64, '#4fffc8', 0.02, back((u - 0.4)/0.3, 1.6), FONT, 9)
    K.kiko(T, t, **pose('shock', 'hands_head', x=230, y=1820, s=0.5, look=(0.5, -0.3)))

def sh_full(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ladder(T, t, focus=5, show_title=False)
    label(T.c, 'MOTH WINS!', 540, 300, 130, '#4fffc8', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'THE TINIEST EARS!', 540, 440, 70, '#ffffff', 0.02, back((u - 0.35)/0.3, 1.6), FONT, 9)

def sh_choice(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    dog(T, t, 270, 900, 0.7, 1.0)
    moth(T, t, 810, 980, 0.6)
    label(T.c, 'DOG EARS', 270, 560, 72, '#ffa94d', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OR', 540, 720, 70, '#ffffff', 0, back((u - 0.25)/0.3, 1.6))
    label(T.c, 'MOTH EARS?', 810, 560, 72, '#4fffc8', 0.04, back((u - 0.45)/0.3, 1.6))
    K.kiko(T, t, **pose('excited', 'shrug', x=540, y=1800, s=0.8, look=(0, -0.3)))

def beep(f=1500, d=0.42):
    tt = np.arange(int(d*44100))/44100.0
    e = np.minimum(1, tt/0.01)*np.minimum(1, (d - tt)/0.05)
    return np.sin(2*np.pi*f*tt)*e*0.6

def shots(K):
    for i in range(5):
        REVEAL[i] = K.at(i + 1, 0.45)
    REVEAL[5] = K.at(7, 0.3)
    K.punch(0.0, '300,000 Hz?!', sub='WHO HEARS THIS?!', hero=punch_hero, bg=('#2f8f7a', '#03121a'), kiko_pose=PUNCH_KIKO)
    K.custom(1.2, sh_wide, sfx='swoop')
    K.custom(K.at(1, 0.1), make_rung(0), sfx='whistle_up')
    for i in range(1, 5):
        K.custom(K.L(i + 1), make_rung(i), sfx='whistle_up')
    K.custom(K.L(6), sh_kiko, sfx='boing')
    K.custom(K.L(7), sh_moth, sfx='whistle_up')
    K.custom(K.at(7, 0.8), sh_full, sfx='swoop')
    K.custom(K.L(8), sh_bat, sfx='swoop')
    K.custom(K.L(9), sh_choice, sfx='swoop')
    for r in REVEAL:
        K.sfx += [(r, 'pop2', 0.24), (r + 0.85, 'chime', 0.14)]
    # EXPERIMENT: the YOU rung plays a real audible beep; the higher rungs stay silent (too high for you)
    EXTRA_SFX[:] = [(K.at(1, 0.78), beep(), 0.5)]
    # LOOP ending: rebuild the punch frame; it runs back to its exact frame-0 state at the end; poll chips bottom-left
    t_end = K.at(9, 0.6)
    K.punch(t_end, '300,000 Hz?!', sub='WHO HEARS THIS?!', hero=punch_hero, bg=('#2f8f7a', '#03121a'), kiko_pose=PUNCH_KIKO)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 230, 1500, 'DOG!', '#ff8a2a', k1)
        poll_chip(T.c, 230, 1640, 'MOTH!', '#18b88a', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'BEST EARS?' + '300,000 Hz!' + the moth in tight sound rings (as in the video) + shocked Kiko + 'NOT A DOG?!' sticker"""
    burst(c, W, H, 540, 1150, '#2f8f7a', '#03121a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    punch_hero(T, 0.3, 540, 930, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1930, s=1.0))
    big_text(c, 'WHO HEARS THIS?', 540, 240, 120, max_w=1010)
    big_text(c, '300,000 Hz!', 540, 420, 160, hl=0, hl_col='#4fffc8', max_w=1010)
    emoji_burst(c, 270, 1450, 190, 'NOT A DOG?!', '#ff5a1f', -0.12)
