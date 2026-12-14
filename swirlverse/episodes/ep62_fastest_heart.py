# SPINE: Kiko climbs a heartbeat ladder (blue whale -> elephant -> you -> mouse -> hummingbird) while the heart on screen
# beats faster and the 1-second heartbeat strip fills with more spikes, until the top rung turns out to be a shrew
# smaller than your thumb, so the tiniest heart beats the fastest (25 times every second).
"""EP62 - Which Animal's Heart Beats the FASTEST? (Short, FORMATS.md §4d LADDER, animal bodies / heart family)
Format: §4d LADDER (6 rungs at 0 s, values hidden, the last name hidden too) with a plot-twist winner (a shrew, not the
hummingbird Kiko bets on). Mandatory K.punch frame 0 ('1,500 BEATS' / 'EVERY MINUTE?!' + a tiny shrew under a giant
beating heart + a dense heartbeat strip, all visible at 0.0 s) and a seamless loop (loop=True, the last frame rebuilds
frame 0 with WHALE! / SHREW! chips).
Topic family: animal bodies / heart. Yesterday's last Short was weather / condensation (see your breath), so this is
different (last animal Short was the hearing ladder on 12-13).
Experiment (one variable): REAL-TEMPO HEARTBEAT SOUND. Each rung plays its heartbeat at the REAL speed (whale: one
deep thud, then '30 SECONDS TO THE NEXT BEAT'; elephant ~1 thud in 2 s; you ~70/min; mouse 10/s; hummingbird 20/s;
shrew 25/s = a buzz), with a '1 SECOND' heartbeat strip that fills with real-count spikes. Compare % viewed and
likes/views with the other ladders (Hearing, Light age, Divers, Coldest).
Interactive beat: 'Feel yours!' on the YOU rung.
Gate score: curiosity 4 (which animal + twist), relatable 4 (your own heartbeat, feel it now), visual 4 (heart + spike
strip + real-tempo sound), fact certainty 4 (Stanford/Live Science, MSD Vet Manual, UCL, Audubon, Aarhus Univ,
Wikipedia citing Jurgens et al. 1996), freshness 4 (heart-rate ladders are rare in Shorts; the shrew is little known)
= 20/25.
Facts (checked, 2+ sources each):
- Blue whale: as low as 2 beats per minute during a dive (average minimum 4-8), 25-37 at the surface: Stanford News
  2019 (Goldbogen et al., PNAS 2019); Live Science 2019. -> told as 'as slow as 2 beats a minute'.
- Elephant ~30 bpm: UCL Grant Museum ('around 30 times a minute'); MSD Veterinary Manual (25-35).
- Human resting 60-100 bpm: Aarhus University 2026 news; UCL ('around 75-80'). -> 'about 70'.
- Mouse 450-750 bpm: MSD Veterinary Manual; UCL ('up to 700'). -> 'about 600'.
- Hummingbird ~1,200 bpm when active: Audubon / BirdNote ('An active hummingbird's heart pumps at 1,200 beats per
  minute'); A-Z Animals 'This Tiny Bird's Heart Beats 1,200 Times a Minute'. -> told as 'a FLYING hummingbird'.
- Etruscan shrew (about 1.8 g, ~4 cm body, smaller than a thumb): heart up to 1,511 beats/min = 25 beats/s
  (Wikipedia, citing Jurgens et al. 1996); shrew resting rate up to 17 beats/s = ~1,020/min (Aarhus University 2026,
  Earth.com); A-Z Animals (~1,000/min average). -> 'up to 1,500, 25 beats every second'.
Sources: Stanford News, Live Science, MSD Veterinary Manual, UCL, Audubon, Aarhus University, Earth.com, Wikipedia.
No real people, no brands. Generic original drawings (whale, elephant, mouse, hummingbird, shrew, heart)."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal's heart beats the fastest?", cap="Whose heart beats the FASTEST?", gap=0.06),
    dict(who=N, text="A blue whale? As slow as two beats a minute!", cap="A BLUE WHALE? As slow as 2 beats a minute!", gap=0.08),
    dict(who=N, text="An elephant? About thirty.", cap="An ELEPHANT? About 30.", gap=0.08),
    dict(who=N, text="You? About seventy. Feel yours!", cap="YOU? About 70. Feel yours!", gap=0.08),
    dict(who=N, text="A mouse? Six hundred!", cap="A MOUSE? 600!", gap=0.08),
    dict(who=N, text="A flying hummingbird? Twelve hundred!", cap="A FLYING HUMMINGBIRD? 1,200!", gap=0.08),
    dict(who=K_, text="So the hummingbird wins!", cap="So the HUMMINGBIRD wins!", gap=0.08),
    dict(who=N, text="Nope! A shrew smaller than your thumb. Up to fifteen hundred. Twenty-five beats every second!",
         cap="NOPE! A SHREW smaller than your thumb: up to 1,500! 25 beats EVERY SECOND!", gap=0.1),
    dict(who=K_, text="So in one minute, it beats more than my heart does in twenty!",
         cap="In 1 minute it beats more than MY heart does in 20!", gap=0.1),
    dict(who=K_, text="Whale heart or shrew heart? Comment below!",
         cap="WHALE heart or SHREW heart? Comment below!", gap=1.3),
]
META = dict(
    id='ep62_fastest_heart', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Which Animal's Heart Beats the FASTEST? \U0001F300 #Swirlverse",
    description=("Which animal's heart beats the fastest? Let's climb the heartbeat ladder! ❤️\n"
                 "• Blue whale: as slow as 2 beats a minute on a deep dive (Stanford, 2019)\n"
                 "• Elephant: about 30 beats a minute\n"
                 "• You: about 60-100 at rest (feel yours!)\n"
                 "• Mouse: about 450-750\n"
                 "• A flying hummingbird: about 1,200\n"
                 "• The winner is tiny: the Etruscan shrew, smaller than your thumb (about 2 grams). Its heart can "
                 "beat up to about 1,500 times a minute. That's 25 beats every second!\n"
                 "Whale heart or shrew heart? Comment below \U0001F447 Send this to someone whose heart races "
                 "for snacks \U0001F602\n\n"
                 "Sources: Stanford University (Goldbogen et al. 2019, PNAS), Live Science, MSD Veterinary Manual, "
                 "UCL Grant Museum, Audubon/BirdNote, Aarhus University, Earth.com.\n\n"
                 "#shorts #science #animals #heart #sciencefacts #swirlverse"),
    tags=['which animal has the fastest heart rate', 'fastest heartbeat animal', 'heart rate', 'animal heart rate',
          'blue whale heart', 'hummingbird heart', 'etruscan shrew', 'heartbeat', 'animal facts', 'science shorts',
          'science facts', 'swirlverse', 'animation', 'what if'],
    topic="which animal's heart beats the fastest / heart-rate ladder (blue whale as low as 2 bpm on a dive - Stanford 2019 Goldbogen PNAS, Live Science; elephant ~30 - UCL, MSD Vet Manual 25-35; human 60-100 - Aarhus Univ, UCL; mouse 450-750 - MSD, UCL up to 700; flying hummingbird ~1,200 - Audubon/BirdNote, A-Z Animals; Etruscan shrew up to 1,511 bpm = 25/s - Wikipedia (Jurgens 1996), shrew resting up to 17/s ~1,020 - Aarhus Univ, Earth.com)",
    category='animals / bodies / heart',
    hook="K.punch '1,500 BEATS' / 'EVERY MINUTE?!' + tiny shrew under a giant racing heart + dense 1-second heartbeat strip at frame 0 -> HEARTBEAT LADDER wide (6 rungs, values hidden, last name '???') -> one scene per rung with the heart beating and the heartbeat SOUND at the real tempo + a '1 SECOND' strip filling with spikes: whale 2 (one thud, '30 SECONDS TO THE NEXT BEAT'), elephant 30, you 70 ('feel yours!'), mouse 600, flying hummingbird 1,200 -> Kiko 'hummingbird wins!' -> NOPE: Etruscan shrew next to a thumb, 1,500 = 25 every second (buzz) -> full ladder 'SHREW WINS!' -> 1 shrew minute = 20+ of your minutes -> Kiko: whale or shrew? -> punch frame rebuilt with WHALE! / SHREW! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []

INK = '#1d1420'
GOLD = '#ffd43b'
RED = '#ff3d5a'
RUNGS = [  # name, bpm, label, bar colour
    ('BLUE WHALE', 2, '2 / MIN', '#4fb8ff'),
    ('ELEPHANT', 30, '30 / MIN', '#b9a9c9'),
    ('YOU', 70, '70 / MIN', '#ffd43b'),
    ('MOUSE', 600, '600 / MIN', '#ffa94d'),
    ('HUMMINGBIRD', 1200, '1,200 / MIN', '#4fffc8'),
    ('TINY SHREW', 1500, '1,500 / MIN', '#ff5fa2'),
]
NR = len(RUNGS)
ROW_Y = [650, 815, 980, 1145, 1310, 1475]
BX0, BX1 = 290, 1010
REVEAL = [None]*NR
HMAX = 1500.0
SUBS = ['1 BEAT EVERY 30 SECONDS!', '1 BEAT EVERY 2 SECONDS', 'FEEL YOURS!', '10 BEATS EVERY SECOND!',
        '20 BEATS EVERY SECOND!', '25 BEATS EVERY SECOND!']

def bgcol(i):
    return [('#1f6fb0', '#04142e'), ('#e8b57a', '#7a4a2a'), ('#ff9a7a', '#8a2a4a'), ('#c9b3ff', '#4a2f8a'),
            ('#6fd6a0', '#0d4a3a'), ('#ff8ab8', '#4a0f3a')][i]

# ------------------------------------------------------------------ helpers
def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    c.set_source(g); c.paint()

def heart_pts(x, y, s, n=48):
    pts = []
    for j in range(n):
        a = 2*math.pi*j/n
        hx = 16*math.sin(a)**3
        hy = -(13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a))
        pts.append((x + hx*s, y + hy*s))
    return pts

def beat_times(i, t):
    """beat times (seconds) for rung i, starting at its reveal"""
    r = REVEAL[i]
    if r is None: return []
    per = 60.0/RUNGS[i][1]
    if i == 0: return [r]
    n = int((t - r)/per) + 1 if t >= r else 0
    return [r + k*per for k in range(max(0, n))]

def pulse_k(i, t):
    """heart scale pulse for the real tempo; fast hearts vibrate (too fast for frames)"""
    r = REVEAL[i]
    if r is None or t < r: return 1.0
    bpm = RUNGS[i][1]
    if bpm <= 240:
        bs = beat_times(i, t)
        if not bs: return 1.0
        d = t - bs[-1]
        return 1.0 + 0.22*math.exp(-d*9)
    return 1.0 + 0.06*math.sin(t*2*math.pi*7.3) + 0.04*math.sin(t*2*math.pi*11.1)

def heart(T, t, x, y, s=1.0, k=1.0, glow=True, col=RED):
    if k <= 0.01: return
    s = s*k
    if glow: T.glow(x, y, 120*s, '#ff6f8a', rings=((2.0, 0.12), (1.4, 0.22)))
    T.shape(heart_pts(x, y, 9*s), col, shadow=mixc(col, '#000000', 0.3), shade_dir=(1, 1), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x - 60*s, y - 50*s, 26*s, 16*s, 14), '#ffffff', lw=0, line=False, alpha=0.6)

def strip(T, t, i, y=1290, x0=90, x1=990, h=120, title=True):
    """'1 SECOND' heartbeat strip: the last second of beats, scrolling, real spike count"""
    c = T.c
    T.shape(rect(x0, y - h/2, x1 - x0, h), '#0b1a14', lw=7)
    for gx in range(int(x0) + 60, int(x1), 60):
        T.stroke([(gx, y - h/2 + 6), (gx, y + h/2 - 6)], lw=2, col='#1f4a3a')
    bs = beat_times(i, t) if REVEAL[i] is not None else []
    w = x1 - x0
    pts = []
    xs = np.linspace(x0 + 8, x1 - 8, 360)
    for X in xs:
        tt = t - 1.0 + (X - x0)/w            # time at this x (right edge = now)
        v = 0.0
        for b in bs[-40:]:
            d = tt - b
            if -0.02 < d < 0.05:
                v += (math.exp(-((d - 0.006)/0.006)**2) - 0.35*math.exp(-((d - 0.02)/0.007)**2))
        pts.append((X, y + 18 - v*(h*0.62)))
    T.stroke(pts, lw=6, col='#4fffa0')
    if title:
        label(c, '1 SECOND OF HEARTBEATS', 540, y - h/2 - 26, 48, '#ffffff', 0, 1.0, FONT, 7)

# ------------------------------------------------------------------ the animals (original generic drawings)
def whale(T, t, x, y, s=1.0):
    """side view blue whale facing left: long body, throat grooves, tiny dorsal fin, flukes"""
    bob = 8*math.sin(t*1.2)
    def P(px, py): return (x + px*s, y + py*s + bob)
    body = [(-430, 10), (-400, -50), (-280, -95), (-60, -100), (160, -75), (330, -35), (420, -12), (425, 10), (330, 30),
            (160, 60), (-60, 95), (-280, 90), (-400, 60)]
    T.shape([P(*p) for p in [(410, -6), (540, -70), (505, 0), (540, 70), (410, 8)]], '#3f5f86', lw=7)
    T.shape([P(*p) for p in body], '#5a7fa8', shadow='#3f5f86', shade_dir=(0, -1), shade_w=0.3, lw=8)
    T.shape([P(*p) for p in [(-400, 40), (-280, 82), (-60, 85), (100, 50), (-200, 50)]], '#c9d8e8', lw=0, line=False)
    for j in range(5):
        T.stroke([P(-360 + j*50, 52 + j*4), P(-240 + j*50, 70 + j*3)], lw=4*s, col='#8aa3bf')
    T.shape([P(*p) for p in [(240, -60), (275, -100), (300, -50)]], '#3f5f86', lw=6)
    T.shape([P(*p) for p in [(-210, 60), (-130, 150), (-110, 75)]], '#3f5f86', lw=6)
    ex, ey = P(-330, -18)
    T.shape(ellipse_pts(ex, ey, 13*s + 4, 13*s + 4, 12), '#ffffff', lw=4); T.dot(ex - 2, ey, 7*s + 2, INK)
    T.stroke([P(-428, 12), P(-330, 22), P(-280, 18)], lw=5, col=INK)

def elephant(T, t, x, y, s=1.0):
    """side view elephant facing left: big ears, curling trunk"""
    sw = math.sin(t*2)*0.15
    G, Gs = '#a9a3b8', '#857e96'
    for lx in (-120, -40, 90, 160):
        T.shape(rect(x + (lx - 35)*s, y + 60*s, 70*s, 200*s), Gs if lx in (-40, 160) else G, lw=7)
    T.shape(ellipse_pts(x + 40*s, y, 230*s, 150*s, 40), G, shadow=Gs, shade_dir=(0, 1), shade_w=0.25, lw=8)
    T.stroke([(x + 265*s, y - 30*s), (x + 300*s, y + 60*s)], lw=10*s, col=Gs)
    hx, hy = x - 200*s, y - 60*s
    trunk = [(hx - 60*s, hy + 20*s), (hx - 110*s, hy + 120*s), (hx - 120*s, hy + 220*s),
             (hx - 90*s + 40*sw*s, hy + 280*s), (hx - 50*s + 60*sw*s, hy + 260*s)]
    T.stroke(trunk, lw=52*s, col=Gs); T.stroke(trunk, lw=40*s, col=G)
    T.shape(ellipse_pts(hx, hy, 120*s, 110*s, 32), G, shadow=Gs, lw=8)
    T.shape(ellipse_pts(hx + 90*s, hy + 10*s, 95*s, 140*s, 28), '#c4bdd2', shadow=Gs, lw=7)
    T.shape(ellipse_pts(hx - 50*s, hy - 30*s, 14*s, 16*s, 12), '#ffffff', lw=4); T.dot(hx - 52*s, hy - 28*s, 7*s, INK)

def mouse(T, t, x, y, s=1.0):
    """front-view mouse with huge round ears"""
    b = 4*math.sin(t*6)
    T.stroke([(x + 80*s, y + 260*s), (x + 200*s, y + 240*s + 15*math.sin(t*5)), (x + 250*s, y + 180*s)], lw=10*s, col='#ff9fb8')
    T.shape(ellipse_pts(x, y + 170*s + b, 120*s, 130*s, 36), '#c9c3d9', shadow='#a7a0bd', lw=8)
    T.shape(ellipse_pts(x, y + 200*s + b, 60*s, 80*s, 24), '#ece8f5', lw=0, line=False)
    er = 110*s
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*120*s, y - 110*s + b, er, er, 32), '#d6d0e6', lw=7)
        T.shape(ellipse_pts(x + sx*120*s, y - 110*s + b, er*0.62, er*0.62, 24), '#ffb3c8', lw=5)
    T.shape(ellipse_pts(x, y - 10*s + b, 105*s, 90*s, 36), '#d6d0e6', lw=8)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*38*s, y - 30*s + b, 18*s, 22*s, 12), '#ffffff', lw=5)
        T.dot(x + sx*38*s, y - 26*s + b, 8*s, INK)
        for j in (-1, 1):
            T.stroke([(x + sx*30*s, y + 40*s + b + j*6*s), (x + sx*150*s, y + 30*s + b + j*22*s)], lw=4, col='#5a5470')
    T.shape(ellipse_pts(x, y + 35*s + b, 16*s, 13*s, 10), '#ff6f9a', lw=5)

def hummingbird(T, t, x, y, s=1.0):
    """side view hovering hummingbird facing left, wings a blur"""
    hv = 10*math.sin(t*5)
    y = y + hv
    for j in range(3):   # wing blur
        a = -0.9 + 0.9*j
        T.shape(ellipse_pts(x + 40*s + 120*s*math.sin(a)*0.3, y - 110*s + 40*s*j, 70*s, 170*s, 24), '#cfe9ff', lw=0,
                line=False, alpha=0.35)
    T.shape([(x + 120*s, y + 10*s), (x + 260*s, y + 60*s), (x + 250*s, y + 110*s), (x + 110*s, y + 50*s)], '#1f7a5a', lw=6)
    T.shape(ellipse_pts(x + 30*s, y + 20*s, 140*s, 75*s, 32), '#2fbf7a', shadow='#1f8a5a', shade_dir=(0, 1), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x - 20*s, y + 50*s, 80*s, 35*s, 24), '#e8fff2', lw=0, line=False)
    T.shape(ellipse_pts(x - 110*s, y - 30*s, 70*s, 62*s, 28), '#2fbf7a', shadow='#1f8a5a', lw=8)
    T.shape(ellipse_pts(x - 110*s, y + 12*s, 50*s, 22*s, 18), '#ff3d6e', lw=0, line=False)   # ruby throat
    T.stroke([(x - 170*s, y - 35*s), (x - 360*s, y - 15*s)], lw=10*s, col=INK)
    T.shape(ellipse_pts(x - 125*s, y - 45*s, 14*s, 14*s, 12), '#ffffff', lw=4); T.dot(x - 128*s, y - 45*s, 7*s, INK)
    T.stroke([(x + 40*s, y - 40*s), (x + 140*s, y - 180*s)], lw=14*s, col='#9fd8ff', alpha=0.7)

def shrew(T, t, x, y, s=1.0):
    """side view shrew facing left: long wiggly pointed snout, tiny eye, small round ear, long tail"""
    w = 6*math.sin(t*14)*s
    T.stroke([(x + 120*s, y + 30*s), (x + 230*s, y + 10*s), (x + 300*s, y - 30*s)], lw=10*s, col='#8a6a5a')
    T.shape(ellipse_pts(x, y, 140*s, 80*s, 32), '#8a6a5a', shadow='#6a4e42', shade_dir=(0, -1), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x - 10*s, y + 35*s, 100*s, 38*s, 24), '#c9b3a8', lw=0, line=False)
    T.shape([(x - 110*s, y - 45*s), (x - 230*s + w, y + 0*s), (x - 245*s + w, y + 12*s), (x - 110*s, y + 40*s)],
            '#8a6a5a', lw=7)
    T.dot(x - 245*s + w, y + 8*s, 11*s, '#ff8fb0')
    for j in (-1, 1):
        T.stroke([(x - 200*s + w, y + 5*s), (x - 260*s + w, y + (5 + 25*j)*s)], lw=3, col=INK)
    T.shape(ellipse_pts(x - 70*s, y - 70*s, 26*s, 22*s, 14), '#b08a7a', lw=5)
    T.dot(x - 130*s, y - 18*s, 9*s, INK)
    for fx in (-70, 70):
        T.shape(ellipse_pts(x + fx*s, y + 78*s, 22*s, 12*s, 10), '#ffb3c8', lw=4)

def thumb(T, x, y, s=1.0):
    """a generic human thumb (for scale), pointing up"""
    T.shape([(x - 85*s, y + 260*s), (x - 95*s, y - 120*s), (x - 60*s, y - 230*s), (x, y - 260*s), (x + 60*s, y - 230*s),
             (x + 95*s, y - 120*s), (x + 85*s, y + 260*s)], '#ffd2b3', shadow='#e0a888', shade_dir=(1, 0), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x, y - 150*s, 55*s, 75*s, 24), '#ffe9dc', lw=5)
    for j in range(2):
        T.stroke([(x - 60*s, y + (30 + j*25)*s), (x + 60*s, y + (30 + j*25)*s)], lw=4, col='#d9957a')

def icon(T, t, i, x, y):
    """tiny row icons for the ladder"""
    if i == 0: whale(T, t, x + 5, y, 0.12)
    elif i == 1: elephant(T, t, x + 10, y - 5, 0.17)
    elif i == 2:
        T.shape(ellipse_pts(x, y, 42, 50, 24), '#ffd2b3', lw=5)
        T.shape([(x - 44, y - 10), (x - 30, y - 52), (x + 30, y - 52), (x + 44, y - 10), (x, y - 30)], '#3a2a4a', lw=4)
        for sx in (-1, 1): T.dot(x + sx*15, y + 2, 6, INK)
    elif i == 3: mouse(T, t, x, y + 5, 0.2)
    elif i == 4: hummingbird(T, t, x + 20, y, 0.2)
    elif i == 5: shrew(T, t, x + 15, y + 5, 0.28)
    else:
        T.shape(ellipse_pts(x, y, 34, 34, 16), GOLD, lw=5)
        label(T.c, '?', x, y + 17, 50, '#ffffff', 0, 1.0, FONT, 6)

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
        T.shape(rect(BX0, y - 62, BX1 - BX0, 124), '#2a0b1a' if not hl else '#5a1a3a', lw=8)
        if f > 0.01:
            w = max((BX1 - BX0)*(v/HMAX)*f, 22)
            T.shape(rect(BX0, y - 62, w, 124), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), shade_w=0.2, lw=7)
        label(c, lab_ if f > 0 else '? / MIN', BX0 + 360, y + 38, 58, '#ffffff' if f > 0 else GOLD, -0.02, 1.0, FONT, 9)
        nm = name if (i < NR - 1 or f > 0) else '???'
        label(c, nm, BX0 + 360, y - 20, 48, GOLD if hl else '#ffffff', 0, 1.0, FONT, 8)
        icon(T, t, i if (i < NR - 1 or f > 0) else 6, 150, y)
    if show_title:
        label(c, 'THE HEARTBEAT LADDER', 540, 300, 88, '#ffffff', -0.03, 1.0)
        label(c, 'BEATS PER MINUTE', 540, 440, 66, GOLD, 0.02, 1.0, FONT, 9)

def ladder_bg(T, t):
    grad(T.c, '#8f2f5a', '#1a0620')

# ------------------------------------------------------------------ Kiko reacting
def kiko_react(K, T, t, i, x=200, y=1840, s=0.48):
    if i <= 1:
        K.kiko(T, t, **pose('happy', 'finger_up', x=x, y=y, s=s, look=(0.5, -0.3)))
    else:
        K.kiko(T, t, **pose('shock', 'hands_head', x=x, y=y, s=s, look=(0.5, -0.3)))

# ------------------------------------------------------------------ shots
PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.6, -0.2))

def punch_hero(T, t, x, y, k):
    """frame-0 hero: a giant racing heart above a tiny shrew + a dense 1-second strip (25 spikes)"""
    vib = 1.0 + 0.05*math.sin(t*2*math.pi*7.3)
    heart(T, t, 540, 685, 1.3*k*vib)
    shrew(T, t, 400, 1150, 0.95*k)
    # static dense strip: 25 spikes in one second
    y0 = 960
    T.shape(rect(90, y0 - 60, 900, 120), '#0b1a14', lw=7)
    pts = []
    for X in np.linspace(98, 982, 500):
        ph = ((X - 98)/884*25 + t*25) % 1.0
        v = math.exp(-((ph - 0.3)/0.06)**2) - 0.35*math.exp(-((ph - 0.5)/0.07)**2)
        pts.append((X, y0 + 18 - v*74))
    T.stroke(pts, lw=6, col='#4fffa0')

def sh_wide(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    ladder(T, t)

def make_rung(i):
    """the animal, its heart beating at the real tempo, the 1-second strip filling, Kiko reacting"""
    def fn(K, T, t, u):
        name, v, lab_, col = RUNGS[i]
        r = REVEAL[i] if REVEAL[i] is not None else t + 1
        top, bot = bgcol(i)
        grad(T.c, top, bot)
        T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
        pk = pulse_k(i, t)
        if i == 0:
            for j in range(10):   # bubbles
                bx = (j*157 + 40) % 900 + 60; by = 1800 - ((t*90 + j*230) % 1300)
                T.shape(ellipse_pts(bx, by, 12 + j % 3*6, 12 + j % 3*6, 14), '#bfefff', lw=4, alpha=0.5)
            whale(T, t, 560, 900, 1.0)
            heart(T, t, 470, 900, 0.62, pk, glow=t >= r)
        elif i == 1:
            elephant(T, t, 600, 880, 1.0)
            heart(T, t, 640, 880, 0.5, pk, glow=t >= r)
        elif i == 2:
            K.kiko(T, t, **pose('happy', 'rest', x=330, y=1190, s=0.8, look=(0.5, -0.2)))
            heart(T, t, 760, 820, 0.85, pk)
        elif i == 3:
            mouse(T, t, 420, 820, 1.05)
            heart(T, t, 800, 760, 0.6, pk)
        elif i == 4:
            for j in range(4):
                T.shape(ellipse_pts(130 + j*260, 1110, 90, 40, 20), '#ff7ab8', lw=5, alpha=0.6)   # flowers
            hummingbird(T, t, 470, 860, 1.05)
            heart(T, t, 830, 700, 0.55, pk)
        else:
            thumb(T, 800, 840, 0.95)
            shrew(T, t, 430, 900, 1.15)
            heart(T, t, 430, 690, 0.6, pk)
            if t >= r: label(T.c, 'SMALLER THAN YOUR THUMB!', 540, 1112, 52, '#ffffff', 0.02, back((t - r - 0.6)/0.3, 1.6), FONT, 8)
        T.cx, T.cy, T.z = 540, 960, 1.0
        strip(T, t, i)
        if i != 2:
            kiko_react(K, T, t, i)
        if t >= r:
            kk = back((t - r)/0.3, 1.7)
            label(T.c, lab_, 540, 300, 128 if len(lab_) < 10 else 108, col, -0.04, kk)
            label(T.c, SUBS[i], 540, 420, 58 if len(SUBS[i]) < 22 else 52, '#ffffff', 0.02, back((t - r - 0.3)/0.3, 1.6), FONT, 9)
        else:
            label(T.c, '? / MIN', 540, 300, 140, GOLD, -0.04, 1.0)
        label(T.c, name if i != 2 else 'YOUR HEART', 540, 545, 70, '#ffffff', 0.02, 1.0, FONT, 9)
        if i == 0 and t >= r + 0.9:
            label(T.c, 'NEXT BEAT IN 30 SECONDS...', 540, 1430, 50, GOLD, 0, back((t - r - 0.9)/0.3, 1.6), FONT, 8)
    return fn

def sh_kiko(K, T, t, u):
    """Kiko, smug, next to the hummingbird: hummingbird wins"""
    grad(T.c, *bgcol(4))
    T.cx, T.cy, T.z = 540, 960, 1.0
    hummingbird(T, t, 620, 820, 0.8)
    heart(T, t, 860, 1150, 0.45, pulse_k(4, t))
    K.kiko(T, t, **pose('smug', 'point', x=360, y=1820, s=0.85, look=(0.4, -0.4)))
    label(T.c, 'HUMMINGBIRD', 540, 290, 112, GOLD, -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'WINS!', 540, 430, 112, GOLD, 0.03, back((u - 0.2)/0.3, 1.6))

def sh_full(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ladder(T, t, focus=5, show_title=False)
    label(T.c, 'SHREW WINS!', 540, 300, 130, '#ff5fa2', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'THE TINIEST HEART!', 540, 440, 70, '#ffffff', 0.02, back((u - 0.35)/0.3, 1.6), FONT, 9)

def sh_compare(K, T, t, u):
    """1 shrew minute vs 20+ of your minutes: two hearts, two counters"""
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    shrew(T, t, 300, 1000, 0.75)
    heart(T, t, 300, 760, 0.45, 1.0 + 0.06*math.sin(t*2*math.pi*7.3))
    heart(T, t, 790, 760, 0.45, 1.0 + 0.2*math.exp(-((t*70/60.0) % 1.0)*6))
    K.kiko(T, t, **pose('shock', 'hands_head', x=790, y=1560, s=0.62, look=(-0.4, -0.3)))
    label(T.c, '1 MIN', 300, 1220, 90, '#ff5fa2', -0.03, back((u - 0.1)/0.3, 1.6))
    label(T.c, '=', 545, 800, 130, '#ffffff', 0, back((u - 0.4)/0.3, 1.6))
    label(T.c, '20+ MIN', 790, 1640, 90, GOLD, 0.03, back((u - 0.7)/0.3, 1.6))
    label(T.c, 'SAME NUMBER', 540, 300, 104, '#ffffff', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OF HEARTBEATS!', 540, 430, 80, GOLD, 0.02, back((u - 0.25)/0.3, 1.6), FONT, 9)

def sh_choice(K, T, t, u):
    ladder_bg(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    whale(T, t, 290, 900, 0.42)
    shrew(T, t, 820, 920, 0.8)
    heart(T, t, 290, 1110, 0.3, 1.0 + 0.2*math.exp(-((t*0.5) % 1.0)*6), glow=False)
    heart(T, t, 820, 1110, 0.3, 1.0 + 0.06*math.sin(t*2*math.pi*7.3), glow=False)
    label(T.c, 'WHALE', 270, 560, 80, '#4fb8ff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'OR', 540, 720, 70, '#ffffff', 0, back((u - 0.25)/0.3, 1.6))
    label(T.c, 'SHREW?', 810, 560, 80, '#ff5fa2', 0.04, back((u - 0.45)/0.3, 1.6))
    K.kiko(T, t, **pose('excited', 'shrug', x=540, y=1840, s=0.75, look=(0, -0.3)))

# ------------------------------------------------------------------ real-tempo heartbeat sound (the experiment)
SR_ = 44100
def lubdub(deep=1.0, short=False):
    """one heartbeat: 'lub' + softer 'dub' (deep = lower pitch for big hearts); short = a single quick thump"""
    d = 0.045 if short else 0.32
    tt = np.arange(int(d*SR_))/SR_
    out = np.zeros(len(tt))
    f0 = 55*deep
    def thump(off, g, dec):
        n0 = int(off*SR_)
        if n0 >= len(tt): return
        u = tt[:len(tt) - n0]
        out[n0:] += np.sin(2*np.pi*np.cumsum(f0 + 40*np.exp(-u*30))/SR_)*np.exp(-u*dec)*g
    thump(0, 1.0, 60 if short else 16)
    if not short: thump(0.17, 0.65, 20)
    e = np.minimum(1, tt/0.002)
    return out*e*0.9

def beats_track(i, t_from, t_to):
    """the heartbeat at rung i's real tempo, placed between t_from and t_to (seconds), as one array starting at t_from"""
    bpm = RUNGS[i][1]
    per = 60.0/bpm
    deep = [0.7, 0.85, 1.0, 1.4, 1.8, 2.0][i]
    short = bpm > 300
    one = lubdub(deep, short)
    n = int((t_to - t_from)*SR_) + len(one) + 10
    out = np.zeros(n)
    k = 0
    while True:
        bt = k*per
        if bt > (t_to - t_from) or (i == 0 and k > 0): break
        a = int(bt*SR_); out[a:a + len(one)] += one
        k += 1
    fade = np.ones(n); m = int(0.06*SR_); fade[-m:] = np.linspace(1, 0, m)
    return out*fade

def shots(K):
    for i in range(5):
        REVEAL[i] = K.at(i + 1, 0.45)
    REVEAL[5] = K.at(7, 0.3)
    K.punch(0.0, '1,500 BEATS', sub='EVERY MINUTE?!', hero=punch_hero, bg=('#ff3d6e', '#2b0f3a'), kiko_pose=PUNCH_KIKO)
    K.custom(1.2, sh_wide, sfx='swoop')
    K.custom(K.at(1, 0.1), make_rung(0), sfx='whistle_up')
    for i in range(1, 5):
        K.custom(K.L(i + 1), make_rung(i), sfx='whistle_up')
    K.custom(K.L(6), sh_kiko, sfx='boing')
    K.custom(K.L(7), make_rung(5), sfx='whistle_up')
    K.custom(K.at(7, 0.85), sh_full, sfx='swoop')
    K.custom(K.L(8), sh_compare, sfx='swoop')
    K.custom(K.L(9), sh_choice, sfx='swoop')
    for r in REVEAL:
        K.sfx += [(r, 'pop2', 0.22)]
    # EXPERIMENT: each rung's heartbeat at its REAL tempo, from the reveal until the next shot
    ends = [K.L(2), K.L(3), K.L(4), K.L(5), K.L(7) - 0.1, K.at(7, 0.85) + 0.6]
    EXTRA_SFX[:] = [(REVEAL[i] + 0.05, beats_track(i, REVEAL[i] + 0.05, ends[i]), [0.75, 0.6, 0.5, 0.32, 0.26, 0.26][i])
                    for i in range(NR)]
    # LOOP ending: rebuild the punch frame; it runs back to its exact frame-0 state at the end; poll chips bottom-left
    t_end = K.at(9, 0.6)
    K.punch(t_end, '1,500 BEATS', sub='EVERY MINUTE?!', hero=punch_hero, bg=('#ff3d6e', '#2b0f3a'), kiko_pose=PUNCH_KIKO)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        k1 = back((u - 0.4)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        k2 = back((u - 0.9)/0.3, 1.6)*clamp((K.TOTAL - 0.45 - t)/0.25)
        poll_chip(T.c, 230, 1480, 'WHALE!', '#3a8fd8', k1)
        poll_chip(T.c, 230, 1620, 'SHREW!', '#ff4fa3', k2)
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.4, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    """'FASTEST HEART?' + '25 BEATS/SEC!' + the shrew under its racing heart (as in the video) + shocked Kiko + sticker"""
    burst(c, W, H, 540, 1150, '#ff3d6e', '#2b0f3a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    heart(T, 0.3, 540, 800, 1.25)
    shrew(T, 0.3, 420, 1200, 0.95)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=1940, s=0.95))
    big_text(c, 'FASTEST HEART?', 540, 240, 120, max_w=1010)
    big_text(c, '25 BEATS/SEC!', 540, 420, 150, hl=0, hl_col='#ff5fa2', max_w=1010)
    emoji_burst(c, 270, 1500, 190, 'NOT A BIRD?!', '#ff5a1f', -0.12)
