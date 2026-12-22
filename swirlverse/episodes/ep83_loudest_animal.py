# SPINE: one stage and ONE LOUD-O-METER: Kiko talks (60 dB), then a lion roars (114), then a tiny white bird screams
# (125, louder than a rock concert), so the meter climbs and the sound rings blast Kiko harder each time, until the
# winner, a little bat, pins the meter at 140+ ... and the soundtrack goes SILENT, because its scream is too high for
# human ears.
"""EP83 - Which Animal Is the LOUDEST? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('LOUDEST ANIMAL?!' / "AND YOU CAN'T HEAR IT!" + bat with ghost sound rings + meter at 140)
and a seamless loop (loop=True).
Topic family: ANIMAL SOUND / LOUDNESS (first loudness topic). Different family from yesterday's last Short
(ep82 spiciest pepper: food / spice chemistry) and from the other 12-22 Shorts (teeth, falling speed).
Experiment (one variable): SILENT PAYOFF. On the loudest rung the music hard-drops to silence (DROPS) and the sound
rings turn into dashed 'ghost' rings while the meter pins at 140+, so the viewer HEARS the twist (nothing). Compare
40-80% retention with the mechanical gauges (ep81 speedometer, ep80 tooth counter) and the face gauge (ep82).
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 4, freshness 4 = 22/25.
People wonder: 'loudest animal on earth' lists by IFAW (2024), AOL/A-Z Animals, Discover Wildlife (Oct 2026).
Fresh angle: the in-air ladder ending on a scream you can't hear (not the usual sperm-whale list).
Facts (checked 2026-12-23):
- Normal human voice ~60 dB (National Geographic 2019; Smithsonian Magazine 2019).
- Lion roar: 'One experiment measured a male lion roaring at 114 decibels' and 'can be heard from over 5 miles
  (8 kilometers) away' in the open savanna (Smithsonian's National Zoo, 2024); 114 dB at about 1 m and heard up to
  8 km / 5 mi (IFAW 2024).
- White bellbird: ~125 dB, loudest bird call recorded (Podos & Cohn-Haft 2019 Current Biology via National Geographic,
  Smithsonian Magazine, IFAW). NatGeo: 'similar to ... standing next to speakers at a rock concert', 'can get louder
  than live rock concerts'; ScienceDaily: loud rock concert 115-120 dB. Lives in the mountain forests of northern
  Brazil (NatGeo, Smithsonian).
- Greater bulldog bat: calls 'exceeding 140 dB SPL (at 10 cm from the bat's mouth)', 'the highest level reported so
  far for any animal in air' (Surlykke & Kalko 2008 PLoS ONE via ScienceDaily); 'over 140 decibels' (IFAW).
  Echolocation calls are ultrasonic, 'above the human hearing range' (ScienceDaily; Live Science).
- The measurements use different distances (bat 10 cm, lion/bird ~1 m): said 'in the air' only, and the description
  notes the bat was measured close to its mouth.
Not used: howler monkey (IFAW 90 dB vs Discover Wildlife 140 dB, conflict), sperm whale / pistol shrimp (underwater dB
are a different scale), the 'twice as loud' piha claim (NatGeo contradicts itself), any '10 dB = twice as loud' rule."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which animal is the loudest in the whole world?", cap="Which animal is the LOUDEST in the world?!", gap=0.2),
    dict(who=N, text="Your voice? About sixty decibels.", cap="Your VOICE? About 60 decibels.", gap=0.12),
    dict(who=N, text="A lion's roar? Up to a hundred and fourteen. You can hear it five miles away!",
         cap="A LION'S ROAR? Up to 114! You can hear it 5 MILES away!", gap=0.12),
    dict(who=N, text="But this little white bird screams at a hundred and twenty five. Louder than a rock concert!",
         cap="But this little WHITE BIRD screams at 125! LOUDER than a rock concert!", gap=0.12),
    dict(who=N, text="And the winner in the air? A bat, at over a hundred and forty!",
         cap="And the WINNER in the air? A BAT, at over 140!", gap=0.12),
    dict(who=K_, text="Wait. I can't hear anything!", cap="Wait... I can't hear ANYTHING!", gap=0.12),
    dict(who=N, text="Its scream is too high pitched for human ears. Lucky you!",
         cap="Its scream is too HIGH-PITCHED for human ears. Lucky you!", gap=0.15),
    dict(who=K_, text="Lion or bird, as your alarm clock?", cap="LION or BIRD, as your ALARM CLOCK?!", gap=1.9),
]
META = dict(
    id='ep83_loudest_animal', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Animal Is the LOUDEST in the World? \U0001F300 #Swirlverse",
    description=("Which animal is the loudest in the world? \U0001F50A Let's climb the loudness ladder (in the air):\n"
                 "• Your normal voice: about 60 decibels\n"
                 "• Lion roar: up to about 114 decibels, heard up to 5 miles (8 km) away\n"
                 "• White bellbird (Amazon, Brazil): about 125 decibels, the loudest bird ever recorded, louder than a rock concert\n"
                 "• Greater bulldog bat: over 140 decibels (measured close to its mouth), the loudest animal call measured in air!\n"
                 "Plot twist: you can't hear it. Bat echolocation calls are ultrasonic, too high-pitched for human ears.\n"
                 "Lion or bird as your alarm clock? \U0001F447 Send this to the loudest person you know!\n\n"
                 "Sources: Smithsonian's National Zoo, National Geographic, Smithsonian Magazine, IFAW, "
                 "ScienceDaily (Surlykke & Kalko 2008, PLoS ONE), Live Science.\n\n"
                 "#shorts #science #animals #funfacts #loudest #swirlverse"),
    tags=['loudest animal in the world', 'loudest animal', 'loudest bird', 'white bellbird', 'lion roar',
          'how loud is a lion roar', 'bat echolocation', 'decibels', 'animal facts', 'science shorts',
          'fun facts', 'swirlverse', 'animation'],
    topic="which animal is the loudest / in-air loudness ladder (human voice ~60 dB - NatGeo, Smithsonian Mag; lion roar 114 dB, heard 5 mi / 8 km - Smithsonian's National Zoo, IFAW; white bellbird ~125 dB, louder than a rock concert - Podos & Cohn-Haft 2019 Current Biology via NatGeo, Smithsonian Mag, IFAW; greater bulldog bat >140 dB at 10 cm, loudest animal in air, ultrasonic - Surlykke & Kalko 2008 PLoS ONE via ScienceDaily, IFAW, Live Science)",
    category='animals / sound + hearing',
    hook="K.punch 'LOUDEST ANIMAL?!' / \"AND YOU CAN'T HEAR IT!\" + bat with ghost rings + meter at 140 at frame 0 -> stage with 4 hidden '?' spots -> ONE LOUD-O-METER on one stage: Kiko talks 60 -> lion roars 114 (5 MILES badge) -> white bellbird 125 (> ROCK CONCERT) -> bat 140+, music hard-drops to silence, dashed ghost rings, Kiko '???' -> hearing-range strip (YOU CAN HEAR vs TOO HIGH) -> punch frame with TEAM LION / TEAM BIRD chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ORANGE, GREEN, CYAN = '#ffd43b', '#ff3d4f', '#ff8a1f', '#3fb950', '#4fd8ff'
T_RUNG = [0.0, 0.0, 0.0, 0.0]
T_REV = [0.0, 0.0, 0.0, 0.0]
# name, dB, label, kind
RUNGS = [('YOUR VOICE', 60, '60 dB', 'you'), ("LION'S ROAR", 114, '114 dB', 'lion'),
         ('WHITE BELLBIRD', 125, '125 dB', 'bird'), ('BULLDOG BAT', 140, '140+ dB', 'bat')]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def roll(a, b, u): return a + (b - a)*ease(u)

def lion(T, x, y, s, o=0.0, t=0.0):
    """lion head facing right-ish; (x, y) = face centre; o = mouth open 0..1"""
    mane = star(x - 10*s, y + 10*s, 250*s, 200*s, 18, rot=t*0.0)
    T.shape(mane, '#c0641e', shadow='#8f4512', shade_dir=(1, 0.3), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x - 10*s, y + 10*s, 200*s, 190*s, 40), '#a8521a', line=False)
    for ex in (-110, 90):
        T.shape(ellipse_pts(x + ex*s, y - 150*s, 48*s, 44*s, 20), '#e9a74a', shadow='#c98530', lw=7)
    T.shape(ellipse_pts(x, y, 160*s, 165*s, 44), '#f2b65a', shadow='#d49434', shade_dir=(1, 0.3), shade_w=0.3, lw=8)
    for ex in (-60, 60):
        T.shape(ellipse_pts(x + ex*s, y - 45*s, 24*s, 26*s, 16), '#ffffff', lw=5)
        T.dot(x + ex*s + 6*s, y - 42*s, 12*s, '#2b2735')
        T.stroke([(x + ex*s - 34*s, y - 86*s - 12*s*o), (x + ex*s + 28*s, y - 78*s + 6*s*o)], lw=8)
    # muzzle + mouth
    T.shape(ellipse_pts(x, y + 70*s, 95*s, 60*s + 25*s*o, 30), '#ffe2ad', lw=6)
    T.shape([(x - 26*s, y + 10*s), (x + 26*s, y + 10*s), (x, y + 38*s)], '#5a2b1a', lw=5)
    if o > 0.05:
        T.shape(ellipse_pts(x, y + 95*s + 20*s*o, 62*s, 18*s + 62*s*o, 30), '#5a1a24', lw=7)
        T.shape(ellipse_pts(x, y + 115*s + 40*s*o, 34*s, 12*s + 20*s*o, 20), '#ff7a8a', line=False)
        for fx in (-38, 38):
            T.shape([(x + fx*s - 10*s, y + 80*s), (x + fx*s + 10*s, y + 80*s), (x + fx*s, y + 110*s)], '#ffffff', lw=4)
    else:
        T.stroke([(x - 40*s, y + 95*s), (x, y + 80*s), (x + 40*s, y + 95*s)], lw=7)

def bellbird(T, x, y, s, o=0.0, t=0.0):
    """our white bird on a branch, facing right; (x, y) = body centre; o = beak open 0..1"""
    T.stroke([(x - 260*s, y + 150*s), (x + 200*s, y + 170*s)], lw=34*s, col='#6a4428')
    T.shape([(x - 150*s, y + 20*s), (x - 300*s, y + 120*s), (x - 260*s, y + 140*s), (x - 120*s, y + 70*s)], '#e8eef5', lw=6)
    T.shape(ellipse_pts(x - 20*s, y + 30*s, 150*s, 115*s, 40), '#ffffff', shadow='#d6dee8', shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x - 50*s, y + 30*s, 95*s, 60*s, 30), '#eef3f8', shadow='#cfd8e3', shade_w=0.3, lw=6)
    hx, hy = x + 95*s, y - 80*s
    T.shape(ellipse_pts(hx, hy, 85*s, 80*s, 36), '#ffffff', shadow='#d6dee8', shade_w=0.3, lw=8)
    T.shape(ellipse_pts(hx + 10*s, hy - 18*s, 18*s, 20*s, 14), '#ffffff', lw=5); T.dot(hx + 14*s, hy - 16*s, 10*s, '#2b2735')
    bx, by = hx + 70*s, hy + 8*s
    ang = 0.55*o
    up = [(bx, by - 18*s), (bx + 120*s*math.cos(ang), by - 18*s - 120*s*math.sin(ang)), (bx, by)]
    lo = [(bx, by), (bx + 115*s*math.cos(ang), by + 14*s + 115*s*math.sin(ang)), (bx, by + 18*s)]
    if o > 0.05:
        T.shape([(bx, by - 18*s), up[1], lo[1], (bx, by + 18*s)], '#5a1a24', line=False)
    T.shape(up, '#2b2735', lw=5); T.shape(lo, '#2b2735', lw=5)
    # long dangling black wattle from the top of the beak
    sw = 10*math.sin(t*5)*s
    wat = [(bx - 6*s, by - 20*s), (bx + 12*s, by - 24*s), (bx + 18*s + sw*0.4, by + 60*s), (bx + 14*s + sw, by + 170*s),
           (bx + 2*s + sw, by + 176*s), (bx - 2*s + sw*0.4, by + 60*s)]
    T.shape(wat, '#2b2735', lw=4)
    for fx in (-60, 10):
        T.stroke([(x + fx*s, y + 135*s), (x + fx*s + 10*s, y + 165*s)], lw=10, col='#2b2735')

def bat(T, x, y, s, o=0.0, t=0.0):
    """brown bat with flapping wings facing right; (x, y) = body centre; o = mouth open 0..1"""
    f = math.sin(t*9)
    for side in (-1, 1):
        tip = (x + side*330*s, y - 120*s - 90*s*f)
        pts = [(x + side*40*s, y - 50*s), (x + side*150*s, y - 140*s - 40*s*f), tip,
               (x + side*280*s, y + 10*s - 40*s*f), (x + side*230*s, y - 10*s - 20*s*f),
               (x + side*180*s, y + 50*s - 20*s*f), (x + side*130*s, y + 30*s), (x + side*90*s, y + 70*s), (x + side*40*s, y + 50*s)]
        T.shape(pts, '#5a3a5e', shadow='#3e2742', shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x, y + 10*s, 70*s, 95*s, 30), '#8a5a3a', shadow='#6a4028', shade_w=0.3, lw=8)
    hy = y - 95*s
    for ex in (-1, 1):
        T.shape([(x + ex*30*s, hy - 30*s), (x + ex*70*s, hy - 140*s), (x + ex*80*s, hy - 20*s)], '#8a5a3a', shadow='#6a4028', lw=7)
        T.shape([(x + ex*42*s, hy - 38*s), (x + ex*68*s, hy - 110*s), (x + ex*70*s, hy - 32*s)], '#d98a9a', line=False)
    T.shape(ellipse_pts(x, hy, 72*s, 64*s, 32), '#9a6a48', shadow='#6a4028', shade_w=0.3, lw=8)
    for ex in (-28, 28):
        T.shape(ellipse_pts(x + ex*s, hy - 16*s, 15*s, 17*s, 12), '#ffffff', lw=4); T.dot(x + ex*s + 3*s, hy - 14*s, 8*s, '#2b2735')
    T.shape(ellipse_pts(x, hy + 14*s, 22*s, 14*s, 14), '#5a2b1a', lw=4)
    if o > 0.05:
        T.shape(ellipse_pts(x, hy + 40*s + 6*s*o, 30*s, 8*s + 20*s*o, 20), '#5a1a24', lw=5)
        for fx in (-16, 16):
            T.shape([(x + fx*s - 5*s, hy + 32*s), (x + fx*s + 5*s, hy + 32*s), (x + fx*s, hy + 48*s)], '#ffffff', lw=3)

def rings(c, x, y, db, t, ghost=False, ang=0.0, spread=0.7, rmax=760, col='#ffffff'):
    """sound rings flying out of a mouth at (x, y) toward direction ang; more and thicker rings for higher dB"""
    n = int(2 + (db - 50)/18)
    w = 6 + (db - 50)*0.22
    for j in range(n):
        ph = (t*1.6 + j/n) % 1
        r = 60 + ph*rmax
        a = (1 - ph)**0.8
        c.save(); c.new_path()
        c.arc(x, y, r, ang - spread, ang + spread)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        if ghost:
            c.set_dash([22, 26]); c.set_line_width(w*0.6); c.set_source_rgba(*hexc(col)[:3], 0.65*a)
        else:
            c.set_line_width(w + 10); c.set_source_rgba(*hexc('#2b2735')[:3], 0.5*a); c.stroke_preserve()
            c.set_line_width(w); c.set_source_rgba(*hexc(col)[:3], 0.95*a)
        c.stroke(); c.restore()

def meter(c, x, y0, y1, db, ghost=False, t=0.0):
    """vertical segmented LOUD-O-METER: y0 = bottom (0 dB), y1 = top (150 dB)"""
    w = 96; nseg = 15
    c.save()
    c.new_path(); c.rectangle(x - w/2 - 12, y1 - 24, w + 24, y0 - y1 + 48)
    c.set_source_rgba(0.08, 0.05, 0.14, 0.9); c.fill()
    lv = clamp(db/150.0, 0, 1)
    seg = (y0 - y1)/nseg
    for i in range(nseg):
        on = (i + 0.5)/nseg <= lv
        col = GREEN if i < 7 else (GOLD_ if i < 11 else RED)
        yy = y0 - (i + 1)*seg + 5
        c.rectangle(x - w/2 + 8, yy, w - 16, seg - 10)
        if on:
            fl = 1.0 if not (ghost and i >= 12) else 0.55 + 0.45*abs(math.sin(t*10))
            c.set_source_rgba(*hexc(col)[:3], fl)
        else:
            c.set_source_rgba(1, 1, 1, 0.1)
        c.fill()
    c.set_line_width(8); c.set_source_rgb(1, 1, 1); c.rectangle(x - w/2 - 4, y1 - 16, w + 8, y0 - y1 + 32); c.stroke()
    c.restore()
    for v in (0, 50, 100, 150):
        yy = y0 - (y0 - y1)*v/150
        c.move_to(x + w/2 + 4, yy); c.line_to(x + w/2 + 24, yy); c.set_line_width(6); c.set_source_rgb(1, 1, 1); c.stroke()
        label(c, str(v), x + w/2 + 66, yy + 16, 46, '#ffffff', 0, 1.0)
    label(c, 'dB', x, y0 + 70, 56, GOLD_, 0, 1.0)

def stage_bg(c, top, bot):
    grad(c, top, bot)
    c.save()
    for i in range(7):   # spotlights
        a = (i - 3)*0.16
        c.move_to(540 + 900*math.sin(a), -40); c.line_to(540 + 160*math.sin(a) - 90, 1250); c.line_to(540 + 160*math.sin(a) + 90, 1250); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.045); c.fill()
    c.rectangle(0, 1250, 1080, 700); c.set_source_rgba(0.1, 0.05, 0.12, 0.55); c.fill()
    c.restore()

# ------------------------------------------------------------------ shots
def sh_lineup(K, T, t, u):
    c = T.c
    stage_bg(c, '#3a1f6a', '#a33b7a')
    T.cx, T.cy, T.z = 540, 960, 1.04 - 0.04*ease(u/2)
    for i in range(4):
        x = 330 + i*200; y = 880 + 14*math.sin(t*3 + i)
        k = back((u + 0.2 - 0.12*i)/0.25, 1.6)
        if k <= 0.01: continue
        T.shape(ellipse_pts(x, y, 88*k, 88*k, 30), '#2b2735', line=True, lw=8, alpha=0.85)
        label(c, '?', x, y + 10, 120*k, GOLD_, 0, 1.0)
    K.kiko(T, t, **pose('confused', 'shrug', x=540, y=1640, s=0.45, look=(0, -0.7)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'LOUDEST?', 540, 330, 160, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    meter(c, 110, 1430, 600, 0)

def rung_at(t): return max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])

def sh_ladder(K, T, t, u):
    i = rung_at(t)
    c = T.c
    bgs = [('#5aa0e6', '#2a4f9a'), ('#f0a040', '#8a3a1a'), ('#3fa87a', '#12452f'), ('#1a1440', '#05030f')]
    stage_bg(c, *bgs[i])
    tt = t - T_RUNG[i]
    tr = t - T_REV[i]
    prev = RUNGS[i - 1][1] if i else 0
    db = roll(prev, RUNGS[i][1], tr/0.7)
    hit = clamp((db - 60)/80)                       # how hard the sound hits Kiko (0..1)
    loud = i > 0 and i < 3
    sh = jitter(t, 10*hit) if loud and tr > 0.1 else 0
    T.cx, T.cy, T.z = 560 + sh, 960, 1.0 + 0.04*min(tt, 3)/3
    k = 0.55 + 0.45*back((tt + 0.02)/0.3, 1.6)
    o = 0.4 + 0.6*abs(math.sin(t*7)) if tr > 0.05 else 0.2
    ax, ay = 470, 900
    if i == 0:
        K.kiko(T, t, **pose('happy', 'wave', x=470, y=1560, s=0.62*k, look=(0.8, -0.2)))
    elif i == 1:
        lion(T, ax, ay, 1.0*k, o, t)
    elif i == 2:
        bellbird(T, ax - 40, ay + 20, 1.05*k, o, t)
    else:
        bat(T, ax, ay, 0.95*k, o, t)
    if i > 0:   # Kiko the listener on the right, blasted harder each rung
        if i == 3 and t > K.S(5) - 0.15:
            P = pose('confused', 'shrug', look=(-0.8, -0.3))
        elif i == 3:
            P = pose('worried', 'hands_head', look=(-0.8, -0.3))
        else:
            P = pose('shock', 'hands_head', look=(-0.8, -0.3), o=0.7)
        K.kiko(T, t, **dict(P, x=900 + (10*hit if loud else 0), y=1620, s=0.48, jit=sh))
    T.cx, T.cy, T.z = 540, 960, 1.0
    # sound rings from the mouth toward Kiko
    mouth = [(560, 1240), (560 - 0, 1010), (650, 830), (470, 840)][i]
    if tr > 0.05:
        rings(c, mouth[0], mouth[1], db, t, ghost=(i == 3), ang=0.15 if i else -0.2, spread=0.55 if i < 3 else 1.2,
              rmax=520 if i == 0 else 700, col=CYAN if i == 3 else '#ffffff')
    meter(c, 110, 1430, 600, db, ghost=(i == 3), t=t)
    txt = RUNGS[i][2] if tr > 0.7 else '{} dB'.format(int(round(db)))
    label(c, txt, 600, 410, 140, GOLD_ if i < 3 else RED, -0.02, 1.0)
    label(c, RUNGS[i][0], 600, 230, 96 if len(RUNGS[i][0]) < 12 else 1100/len(RUNGS[i][0]), '#ffffff', -0.02, 0.6 + 0.4*back((tt - 0.05)/0.25, 1.7))
    if i == 1:
        label(c, 'HEARD 5 MILES (8 KM) AWAY!', 600, 545, 58, '#ffffff', 0.02, back((t - K.at(2, 0.55))/0.25, 1.7))
    if i == 2:
        label(c, '> ROCK CONCERT!', 600, 545, 80, GOLD_, 0.03, back((t - K.at(3, 0.62))/0.25, 1.7))
    if i == 3:
        label(c, '???', 900, 1060, 110, '#ffffff', 0.06, back((t - K.S(5))/0.25, 1.7))
        label(c, 'TOO HIGH TO HEAR!', 600, 545, 74, CYAN, 0.02, back((t - K.at(5, 0.35))/0.25, 1.7))

def sh_pitch(K, T, t, u):
    c = T.c
    grad(c, '#1a1440', '#0a0820')
    T.cx, T.cy, T.z = 540, 960, 1.0
    # hearing strip: low -> high pitch
    x0, x1, y = 90, 990, 820
    c.save()
    c.rectangle(x0, y - 150, (x1 - x0)*0.58, 300); c.set_source_rgba(*hexc(GREEN)[:3], 0.25); c.fill()
    c.rectangle(x0 + (x1 - x0)*0.58, y - 150, (x1 - x0)*0.42, 300); c.set_source_rgba(*hexc(RED)[:3], 0.22); c.fill()
    c.set_line_width(8); c.set_source_rgb(1, 1, 1); c.rectangle(x0, y - 150, x1 - x0, 300); c.stroke()
    c.move_to(x0 + (x1 - x0)*0.58, y - 170); c.line_to(x0 + (x1 - x0)*0.58, y + 170); c.set_dash([20, 14]); c.stroke(); c.set_dash([])
    # a wave that gets tighter left -> right, drawn up to a moving cursor
    cur = x0 + (x1 - x0)*(0.3 + 0.7*clamp(ease(u/2.0)))
    c.new_path()
    ph = 0.0; px = x0
    while px <= cur:
        f = 0.012 + 0.11*((px - x0)/(x1 - x0))**1.6
        ph += f*4
        yy = y + 95*math.sin(ph - t*8)
        (c.line_to if px > x0 else c.move_to)(px, yy); px += 4
    c.set_line_width(9); c.set_source_rgb(*hexc(CYAN)[:3]); c.stroke()
    c.restore()
    label(c, 'YOU CAN HEAR', x0 + (x1 - x0)*0.29, y - 210, 64, GREEN, 0, 1.0)
    label(c, 'TOO HIGH!', x0 + (x1 - x0)*0.79, y - 210, 64, RED, 0, back((u - 1.2)/0.25, 1.6))
    label(c, 'LOW', x0 + 70, y + 215, 50, '#ffffff', 0, 1.0)
    label(c, 'HIGH PITCH', x1 - 150, y + 215, 50, '#ffffff', 0, 1.0)
    label(c, 'BAT SCREAM', x0 + (x1 - x0)*0.79, y + 300, 58, CYAN, 0.03, back((u - 1.6)/0.25, 1.6))
    bat(T, 840, 1260, 0.42, 0.8, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.kiko(T, t, **pose('happy', 'hips', x=300, y=1640, s=0.42, look=(0.8, -0.4)))
    label(c, 'LUCKY YOU!', 380, 1200, 90, GOLD_, -0.04, back((t - K.at(6, 0.72))/0.25, 1.7))
    label(c, 'WHY SILENT?', 540, 300, 130, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

PUNCH_BG = ('#3a5ad8', '#0a0820')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    rings(T.c, 470, 760, 140, 0.35, ghost=True, ang=0.4, spread=1.0, rmax=700, col=CYAN)
    bat(T, 450, 880, 1.0, 1.0, 0.3)
    meter(T.c, 105, 1330, 720, 140, ghost=True, t=0.3)

def shots(K):
    P = dict(sub="AND YOU CAN'T HEAR IT!", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    for j in range(4): T_RUNG[j] = K.L(j + 1); T_REV[j] = K.at(j + 1, 0.35)
    T_REV[3] = K.at(4, 0.7)
    K.punch(0.0, 'LOUDEST ANIMAL?!', **P)
    K.custom(K.S(0) + 1.1, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_ladder, sfx='swoop')
    K.custom(K.L(6), sh_pitch, sfx='swoop')
    # roar (filtered noise + growl) and bellbird 'BONK' tones, synthesized
    def roar(d=1.3):
        tt_ = S.T(d); g = S.filt(S.noise(d, 11), 'bandpass', [90, 900])*0.7 + 0.5*S.osc(95 + 12*np.sin(2*np.pi*6*tt_), d, 'saw')
        g = S.filt(g, 'lowpass', 1400); e = np.minimum(1, tt_/0.15)*np.exp(-np.maximum(0, tt_ - 0.5)*3.5)
        return S.norm(g*e, 0.8)
    def bonk():
        out = np.zeros(int(1.0*S.SR))
        for k_, (f, at) in enumerate(((1900, 0.0), (1450, 0.32))):
            tt_ = S.T(0.28); tone = (np.sin(2*np.pi*f*tt_) + 0.4*np.sin(2*np.pi*2*f*tt_))*np.exp(-tt_*9)
            a = int(at*S.SR); out[a:a + len(tone)] += tone
        return S.norm(out, 0.7)
    EXTRA_SFX[:] = [(T_REV[1], roar(), 0.22), (T_REV[2], bonk(), 0.2)]
    K.sfx += [(T_REV[0] + 0.7, 'chime', 0.2), (T_REV[1] + 0.7, 'chime4', 0.22), (T_REV[2] + 0.7, 'chime4', 0.24)]
    K.sfx += [(K.S(0) + 1.1 + 0.12*j, 'pop', 0.16) for j in range(4)]
    # SILENT PAYOFF: music hard-drops while the bat 'screams'
    DROPS[:] = [(T_REV[3] - 0.1, K.E(5) + 0.1)]
    t_end = K.L(7); K.punch(t_end, 'LOUDEST ANIMAL?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1470, 'TEAM LION!', '#ff8a1f', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1605, 'TEAM BIRD!', '#3fb950', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#3a5ad8', '#0a0820', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    rings(c, 420, 980, 140, 0.35, ghost=True, ang=0.3, spread=1.1, rmax=650, col=CYAN)
    bat(T, 400, 1080, 1.15, 1.0, 0.3)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=2080, s=0.85))
    big_text(c, 'LOUDEST', 540, 240, 200, max_w=1000)
    big_text(c, 'ANIMAL?!', 540, 450, 210, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 800, 760, 160, '140 dB!', '#ff3d4f', 0.08)
