# SPINE: the plane climbs and the cabin air gets thinner, so the air trapped behind your eardrum pushes it OUT (like the
# snack bag puffing up), until a swallow opens a pencil-lead-thin tube, the air rushes through and POP: even again.
"""EP47 - Why Do Your Ears POP on a Plane? (Short, WHY format, 11th WHY)
Format: WHY (everyday body mystery). Mandatory K.punch frame-0 hook ('EARS POP?!' + a puffed-up snack bag at a plane
window + shocked Kiko, all visible at 0.0 s) and a seamless loop (last frame = frame 0). No portal.
Topic family: body / air pressure + travel (holiday flights in December). Today's earlier Shorts were space / Earth history
(Earth rings, 02:30) and sound / winter physics (snow quiet, 07:30), so this is a different family.
Experiment (one variable): TWIN VISUAL. One everyday object (the snack bag) puffs up on screen in sync with the hidden body
part (the eardrum), so the viewer sees the invisible thing through a thing they already know. Compare % viewed and
likes/views with Mint / Penguin / Snow quiet.
Gate score: curiosity 4 (everyone feels it, few know the tube), relatable 5 (anyone who has flown or driven up a mountain),
visual 4 (bag puffs + eardrum bulges + POP), fact certainty 5 (Mayo Clinic, UTHealth Houston, Popular Science, FAA rule,
Smithsonian), freshness 3 (common question; our bag-and-eardrum twin animation + loop) = 21/25.
Facts (checked, 2+ sources each):
- Airliner cabins are pressurized like being on a mountain: FAA 14 CFR 25.841 says cabin pressure altitude of not more than
  8,000 ft at the maximum operating altitude (Cornell LII); Smithsonian Air & Space 'How Things Work: Cabin Pressure' gives
  an example cabin at 7,000 ft while cruising at 35,000 ft.
- Sealed snack bags puff up at altitude because outside pressure falls while the air inside stays the same: Science Sparks
  ('Why do crisp packets puff up at high altitude'), North Dakota Atmospheric Resource Board 2016 ('can cause your potato
  chip bags to expand').
- The eustachian tube connects the middle ear to the back of the nose/throat and keeps air pressure even; when pressures
  don't match the eardrum can't move normally; the tube often can't react fast enough to quick changes: Mayo Clinic
  'Airplane ear'; Popular Science 2025 ('a narrow passageway that connects the middle ear to the upper throat').
- The tube is about the width of a pencil lead: UTHealth Houston ORL 'Ears and altitude' (2020).
- Swallowing, yawning (and chewing gum) open the tube; the pop is the tube opening and air rushing through: Mayo Clinic,
  UTHealth Houston, Popular Science.
- Babies have narrower tubes; a bottle or pacifier can help (description only): UTHealth Houston, Mayo Clinic.
Sources: Mayo Clinic, UTHealth Houston (ORL), Popular Science, FAA 14 CFR 25.841 (Cornell LII), Smithsonian Air & Space,
Science Sparks, North Dakota Atmospheric Resource Board.
No real people, no brands. Generic snack bag (no logo or words), generic plane cabin (our own drawings). Not medical advice."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why do my ears pop on a plane?", cap="Why do my ears POP on a PLANE?", gap=0.1),
    dict(who=N, text="Look at your snack bag. It puffs up too!", cap="Look at your SNACK BAG... it PUFFS UP too!", gap=0.12),
    dict(who=N, text="Up high, the cabin air is thinner. Like standing on a mountain!",
         cap="Up high, the cabin air is THINNER... like standing on a MOUNTAIN!", gap=0.1),
    dict(who=N, text="So the air stuck behind your eardrum pushes it out. Just like the bag!",
         cap="So the air STUCK behind your EARDRUM pushes it OUT... just like the BAG!", gap=0.12),
    dict(who=K_, text="So how does it get out?", cap="So how does it get OUT?", gap=0.1),
    dict(who=N, text="A tiny tube, thin as a pencil lead, opens when you swallow or yawn. Air rushes through. Pop!",
         cap="A tiny TUBE, thin as a PENCIL LEAD, opens when you SWALLOW or YAWN. Air rushes through... POP!", gap=0.12),
    dict(who=K_, text="Chew gum or yawn? Comment below, and send this to someone flying home for the holidays!",
         cap="CHEW GUM or YAWN? Comment below... and send this to someone flying home for the HOLIDAYS!", gap=1.3),
]
META = dict(
    id='ep47_ears_pop_plane', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Do Your Ears POP on a Plane? \U0001F300 #Swirlverse",
    description=("Why do your ears pop on a plane? ✈️ Look at your snack bag: it puffs up too! Airliner cabins are "
                 "pressurized, but only like standing on a mountain (up to 8,000 ft / 2,400 m), so the air is thinner "
                 "than at the airport.\n"
                 "The air trapped behind your eardrum is still at ground pressure, so it pushes the eardrum out, just like "
                 "the air in the bag. A tiny tube (the eustachian tube, about as thin as a pencil lead) links your middle "
                 "ear to the back of your throat. Swallowing, yawning or chewing gum opens it, air rushes through... POP! "
                 "On the way down it works the other way round. Babies have narrower tubes, which is why a bottle or "
                 "pacifier can help them. If your ears hurt for a long time, talk to a doctor.\n"
                 "Team CHEW GUM or team YAWN? Comment below \U0001F447\n\n"
                 "Sources: Mayo Clinic, UTHealth Houston (Otorhinolaryngology), Popular Science, FAA 14 CFR 25.841, "
                 "Smithsonian Air & Space, Science Sparks, North Dakota Atmospheric Resource Board.\n\n"
                 "#shorts #science #ears #airplane #funfacts #swirlverse"),
    tags=['why do your ears pop on a plane', 'ears popping', 'airplane ear', 'eustachian tube', 'why do ears pop',
          'cabin pressure', 'chip bag on plane', 'air pressure', 'body facts', 'why facts', 'science facts',
          'science shorts', 'holiday travel', 'swirlverse', 'animation'],
    topic="why do your ears pop on a plane / airplane ear (cabin pressurized like a mountain, max 8,000 ft cabin altitude - FAA 14 CFR 25.841, Smithsonian 7,000 ft example; sealed snack bag puffs up as outside pressure drops; air behind the eardrum pushes it out; eustachian tube ~pencil-lead thin opens on swallow / yawn / chew, air rushes through = pop - Mayo Clinic, UTHealth Houston, Popular Science)",
    category='body / air pressure + travel',
    hook="K.punch EARS POP?! + puffed snack bag at a plane window + shocked Kiko at frame 0 -> cabin: Kiko holds her ears as the plane climbs -> tray table: snack bag puffs up live (PUFF!) -> thin-air dots: AIRPORT dense vs CABIN sparse + mountain = LIKE A MOUNTAIN! -> ear cross-section: eardrum bulges OUT in sync with a mini bag -> Kiko 'how?' -> tube pinched shut, SWALLOW, tube opens, air dots rush down, eardrum snaps flat, POP! -> punch frame rebuilt with CHEW GUM / YAWN chips (loop=True, last frame = frame 0)",
)
DROPS = []

SKIN, SKIN2 = '#ffc9a8', '#e8a07c'
PINK, PINK2 = '#ff9fb8', '#e06b8c'
BAG, BAG2 = '#ff5a3c', '#c7321a'
GOLD = '#ffd43b'
AIRC = '#7fe3ff'
SKY1, SKY2 = '#4aa3ff', '#d6efff'

# ------------------------------------------------------------------ props
def snack_bag(T, x, y, puff=0.0, s=1.0, rot=0.0):
    """generic sealed snack bag centred at (x, y): sides and faces bulge out with puff (0 flat .. 1 drum-tight). No words."""
    w, h = 170*s, 230*s
    pts = []
    n = 14
    # right side top->bottom, bottom crimp, left side bottom->top, top crimp
    for i in range(n + 1):
        f = i/n; yy = -h + 2*h*f
        pts.append((w + (18 + 70*puff)*s*math.sin(math.pi*f), yy))
    for i in range(9):
        xx = w - 2*w*i/8; pts.append((xx, h + (10*s if i % 2 else 0) + 25*puff*s*math.sin(math.pi*i/8)))
    for i in range(n + 1):
        f = i/n; yy = h - 2*h*f
        pts.append((-w - (18 + 70*puff)*s*math.sin(math.pi*f), yy))
    for i in range(9):
        xx = -w + 2*w*i/8; pts.append((xx, -h - (10*s if i % 2 else 0) - 25*puff*s*math.sin(math.pi*i/8)))
    ca, sa = math.cos(rot), math.sin(rot)
    P = [(x + px*ca - py*sa, y + px*sa + py*ca) for px, py in pts]
    T.shape(P, BAG, shadow=BAG2, shade_dir=(1, 0.3), shade_w=0.35, lw=8)
    # badge (star) + shine; shine grows as the bag gets tight
    T.shape(ellipse_pts(x, y + 10*s, 95*s*(1 + 0.25*puff), 80*s*(1 + 0.15*puff)), GOLD, shadow='#e0a800', lw=6)
    st = [(x + (52 if k % 2 == 0 else 22)*s*math.cos(-math.pi/2 + k*math.pi/5), y + 10*s + (52 if k % 2 == 0 else 22)*s*math.sin(-math.pi/2 + k*math.pi/5)) for k in range(10)]
    T.shape(st, '#ffffff', lw=5)
    T.stroke([(x - w*0.75, y - h*0.6), (x - w*0.75, y - h*0.1)], lw=(10 + 12*puff)*s, col='#ffffff', alpha=0.55 + 0.3*puff)

def plane_window(T, x, y, w=300, h=420, t=0.0, climb=0.0):
    """oval cabin window with sky + clouds sliding down as the plane climbs"""
    T.shape(ellipse_pts(x, y, w/2 + 34, h/2 + 34), '#e9eef7', shadow='#b9c4d8', lw=8)
    T.shape(ellipse_pts(x, y, w/2, h/2), mixc(SKY1, '#1f4fb0', climb), lw=7)
    for i in range(3):
        cy = y - h/2 + ((i*150 + tq(t)*110) % (h + 120)) - 40
        cx = x - 60 + 70*i - 50*(i == 2)
        if abs(cy - y) < h/2 - 40:
            T.shape(ellipse_pts(cx, cy, 60, 26), '#ffffff', lw=4, alpha=0.95)

def cabin(T, t, climb=0.0):
    """plane cabin wall with a row of windows and a floor"""
    T.flat(rect(-1500, -1500, 4200, 4500), '#f3f0ea')
    T.flat(rect(-1500, 1250, 4200, 1500), '#8b93a8')
    T.flat(rect(-1500, 300, 4200, 40), '#d9d4ca')
    for i in range(-2, 5):
        plane_window(T, 120 + i*380, 700, 200, 290, t + i*0.3, climb)

def seat(T, x, y, s=1.0, col='#3a5fd9', col2='#2a43a8'):
    """seat back seen from behind/side, top at y"""
    T.shape([(x - 190*s, y + 60*s), (x - 170*s, y - 10*s), (x + 170*s, y - 10*s), (x + 190*s, y + 60*s), (x + 200*s, y + 700*s), (x - 200*s, y + 700*s)],
            col, shadow=col2, shade_dir=(1, 0.2), shade_w=0.3, lw=8)
    T.shape(rect(x - 150*s, y + 20*s, 300*s, 90*s), '#ffffff', lw=5, alpha=0.9)

def air_dots(T, t, x, y, w, h, n, col=AIRC, speed=1.0, seed=0, r=16):
    for i in range(n):
        a = ((i*7919 + seed) % 997)/997.0; b = ((i*104729 + seed) % 991)/991.0
        px = x + w*(0.1 + 0.8*((a + 0.13*math.sin(t*2.3*speed + i)) % 1.0))
        py = y + h*(0.1 + 0.8*((b + 0.13*math.cos(t*2.1*speed + i*1.7)) % 1.0))
        T.shape(ellipse_pts(px, py, r, r), col, shadow='#2fb6e0', lw=4)

def mountain(T, x, y, s=1.0):
    T.shape([(x - 330*s, y), (x - 40*s, y - 470*s), (x + 60*s, y - 380*s), (x + 140*s, y - 500*s), (x + 360*s, y)], '#8a7bd6',
            shadow='#5d4fb0', shade_dir=(1, 0.2), shade_w=0.4, lw=8)
    T.shape([(x - 115*s, y - 360*s), (x - 40*s, y - 470*s), (x + 10*s, y - 410*s), (x - 30*s, y - 380*s), (x - 70*s, y - 400*s)], '#ffffff', lw=5)
    T.shape([(x + 85*s, y - 400*s), (x + 140*s, y - 500*s), (x + 200*s, y - 400*s), (x + 160*s, y - 420*s)], '#ffffff', lw=5)

# ear cross-section (board coordinates, 1080x1920 frame)
EDX = 470          # eardrum x
def ear_section(T, t, bulge=0.0, open_k=0.0, flow=0.0, jig=1.0, swallow=0.0):
    """ear canal (left) -> eardrum (bulges LEFT/out with bulge) -> middle-ear pocket of trapped air -> tube down to throat.
    open_k widens the tube from pinched to open; flow moves air dots down the tube."""
    # head skin block
    T.shape([(-1500, -1500), (2600, -1500), (2600, 3000), (-1500, 3000)], SKIN, shadow=SKIN2, shade_dir=(1, 0.3), shade_w=0.25, lw=8)
    # outer ear (left edge)
    T.shape(ellipse_pts(40, 800, 120, 260), SKIN, shadow=SKIN2, shade_dir=(-1, 0), shade_w=0.4, lw=8)
    T.shape(ellipse_pts(55, 800, 60, 170), SKIN2, lw=6)
    # ear canal (outside air)
    T.shape([(40, 700), (EDX, 690), (EDX, 910), (40, 900)], '#fff5ec', lw=7)
    air_dots(T, t, 120, 700, EDX - 160, 200, 4, '#bfefff', 0.6, 3, 13)
    # middle-ear pocket
    T.shape(ellipse_pts(EDX + 190, 800, 200, 230), PINK, shadow=PINK2, shade_dir=(1, 0.3), shade_w=0.3, lw=8)
    # tube: from pocket bottom down-right to the throat
    tw = 10 + 46*open_k
    path = [(EDX + 230 + 260*f + 30*math.sin(f*math.pi), 1010 + 440*f) for f in [i/10 for i in range(11)]]
    T.stroke(path, lw=tw + 16, col='#1d1420')
    T.stroke(path, lw=tw, col='#ffe3ea')
    # throat
    T.shape([(EDX + 420, 1420), (2600, 1420), (2600, 3000), (EDX + 420, 3000)], '#d9506f', shadow='#a83350', shade_dir=(1, 0), shade_w=0.3, lw=8)
    if swallow > 0:
        yy = 1500 + 260*swallow
        T.shape(ellipse_pts(EDX + 610, yy, 90, 50), '#ff8aa5', lw=6, alpha=1 - 0.6*swallow)
    # trapped air dots (fewer leave as they flow)
    n_in = int(round(16 - 9*flow))
    air_dots(T, t, EDX + 20, 600, 340, 400, n_in, AIRC, 1.0 + 2.5*jig*bulge, 11, 17)
    if open_k > 0.2 and flow > 0:
        for i in range(6):
            ph = (t*1.6 + i/6.0) % 1.0
            j = min(10, int(ph*10)); f = ph*10 - j
            a = path[j]; b = path[min(10, j + 1)]
            T.shape(ellipse_pts(a[0] + (b[0] - a[0])*f, a[1] + (b[1] - a[1])*f, 15, 15), AIRC, shadow='#2fb6e0', lw=4, alpha=min(1, flow*1.5))
    # eardrum: curved membrane, bulging LEFT (outward) with bulge
    drum = [(EDX - 110*bulge*math.sin(math.pi*f), 660 + 280*f) for f in [i/16 for i in range(17)]]
    T.stroke(drum, lw=34, col='#1d1420')
    T.stroke(drum, lw=20, col='#ffd0a0')

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#6fc3ff', '#14306e')

def punch_hero(T, t, x, y, k):
    """punch hero: plane window on the left, big drum-tight snack bag in front, POP star"""
    plane_window(T, 250, 760, 300, 430, t, 0.4)
    snack_bag(T, 360, 1180, 1.0, 1.05*k, -0.12)
    T.shape([(700 + 120*math.cos(-math.pi/2 + q*math.pi/7)*(1 if q % 2 == 0 else 0.55), 760 + 120*math.sin(-math.pi/2 + q*math.pi/7)*(1 if q % 2 == 0 else 0.55)) for q in range(14)],
            GOLD, shadow='#e0a800', lw=7)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.5, -0.1))

def sh_cabin(K, T, t, u):
    """cabin: Kiko behind a seat holds her ears; windows darken as the plane climbs; tilt"""
    T.cx, T.cy, T.z = 540, 1080, 1.12 - 0.04*ease(u/1.6)
    cabin(T, t, ease(u/2.0)*0.5)
    K.kiko(T, t, **pose('worried', 'hands_head', x=560, y=1700, s=0.95, face=1, jit=jitter(t, 4), look=(0.3, -0.2)))
    seat(T, 200, 1240, 1.0); seat(T, 940, 1240, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'CLIMBING...', 540, 300, 110, '#ffffff', -0.04, 1.0 if u > 0.05 else back(u/0.05))

def sh_bag(K, T, t, u):
    """tray table close-up: the snack bag puffs up live; altitude readout climbs"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.05*u
    T.flat(rect(-1500, -1500, 4200, 4500), '#f3f0ea')
    plane_window(T, 860, 650, 260, 380, t, 0.6)
    T.shape([(-200, 1300), (1300, 1300), (1300, 1460), (-200, 1460)], '#c9ccd6', shadow='#9da2b3', shade_dir=(0, 1), shade_w=0.4, lw=8)
    snack_bag(T, 440, 1060, ease((u - 0.2)/1.4), 1.05, 0.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    ft = int(35000*ease(u/1.6)/1000)*1000
    label(T.c, 'PLANE: %s FT' % format(ft, ','), 540, 300, 90, '#ffffff', -0.02, 1.0 if u > 0.05 else back(u/0.05))
    label(T.c, 'PUFF!', 760, 1120, 130, BAG, 0.08, back((u - 1.1)/0.25, 1.7))

def sh_thin(K, T, t, u):
    """two air boxes: AIRPORT (dense dots) vs CABIN (sparse dots), then a mountain rises under the cabin box"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#14306e', '#1f3f86')
    k1 = back(u/0.25, 1.5); k2 = back((u - 0.5)/0.25, 1.5)
    if k1 > 0.01:
        T.shape(rect(90, 520, 400, 520), '#1a2a55', lw=8)
        air_dots(T, t, 90, 520, 400, 520, 22, AIRC, 1.0, 5, 18)
    if k2 > 0.01:
        T.shape(rect(590, 520, 400, 520), '#1a2a55', lw=8)
        air_dots(T, t, 590, 520, 400, 520, 9, AIRC, 1.0, 9, 18)
    m = ease((u - 1.5)/0.7)
    if m > 0:
        mountain(T, 760, 1560 + 300*(1 - m), 0.72)
    label(T.c, 'AIRPORT', 290, 450, 80, '#ffffff', -0.02, k1)
    label(T.c, 'CABIN', 790, 450, 80, GOLD, 0.02, k2)
    label(T.c, 'THINNER AIR', 540, 300, 110, AIRC, -0.03, back((u - 0.9)/0.3, 1.6))
    label(T.c, 'UP TO 8,000 FT!', 540, 1120, 92, '#ffffff', 0.02, back((u - 2.0)/0.3, 1.6))

def sh_ear(K, T, t, u):
    """ear cross-section: the eardrum bulges OUT while a mini bag in the corner puffs in sync"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    b = ease((u - 0.3)/1.6)
    ear_section(T, t, bulge=b, open_k=0.0)
    snack_bag(T, 180, 1250, b, 0.55, 0.1)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'EARDRUM', 300, 1010, 80, '#ffffff', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'TRAPPED AIR', 680, 480, 76, AIRC, 0.02, back((u - 0.5)/0.3, 1.6))
    label(T.c, 'PUSHED OUT!', 540, 300, 120, BAG, -0.04, back((u - 1.6)/0.3, 1.7))
    if b > 0.3:
        for i in range(3):
            yy = 720 + i*80
            T.shape([(EDX - 60*b - 70, yy), (EDX - 60*b - 20, yy - 24), (EDX - 60*b - 20, yy + 24)], GOLD, lw=5)

def sh_how(K, T, t, u):
    """Kiko close in her seat, pressing her ear, confused"""
    T.cx, T.cy, T.z = 520, 1180, 1.7
    cabin(T, t, 0.5)
    K.kiko(T, t, **pose('confused', 'hands_head', x=540, y=1700, s=0.95, face=1, look=(0.4, -0.3)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HOW?!', 540, 330, 150, GOLD, -0.05, back(u/0.25, 1.7))

def sh_tube(K, T, t, u):
    """zoomed ear: highlight the pinched tube (PENCIL-LEAD THIN), then a SWALLOW wave starts it opening"""
    T.cx, T.cy, T.z = 640, 1050, 1.12 + 0.04*u
    op = ease((u - 1.9)/0.6)*0.5
    ear_section(T, t, bulge=1.0, open_k=op, swallow=ease((u - 1.6)/0.8) if u > 1.6 else 0.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'TINY TUBE', 540, 300, 120, '#ffffff', -0.03, back(u/0.25, 1.6))
    label(T.c, 'PENCIL-LEAD THIN!', 540, 440, 84, GOLD, 0.02, back((u - 0.5)/0.3, 1.6))
    label(T.c, 'THROAT', 950, 1440, 60, '#ffffff', 0, back((u - 0.9)/0.3, 1.5))
    label(T.c, 'SWALLOW!', 520, 1560, 100, '#ffffff', -0.04, back((u - 1.6)/0.3, 1.7))

def sh_pop(K, T, t, u):
    """tube opens wide, air rushes down, eardrum snaps flat: POP!"""
    T.cx, T.cy, T.z = 560, 1000, 1.05 - 0.03*u
    op = 0.5 + 0.5*ease(u/0.3)
    snap = ease((u - 0.6)/0.25)
    ear_section(T, t, bulge=1.0 - snap, open_k=op, flow=ease(u/0.8))
    T.cx, T.cy, T.z = 540, 960, 1.0
    if u > 0.6:
        flash(T.c, t, t - u + 0.6, 0.1, 0.35)
    label(T.c, 'POP!', 540, 330, 190, GOLD, -0.06, back((u - 0.6)/0.2, 1.9))
    label(T.c, 'EVEN AGAIN!', 540, 1500, 96, '#ffffff', 0.02, back((u - 1.2)/0.3, 1.6))

def shots(K):
    K.punch(0.0, 'EARS POP?!', sub='SNACK BAG PUFFS TOO!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_cabin, sfx='swoop')
    K.custom(K.L(1), sh_bag, sfx='whistle_up')
    K.sfx += [(K.L(1) + 1.15, 'pop2', 0.22)]
    K.custom(K.L(2), sh_thin, sfx='pop')
    K.sfx += [(K.L(2) + 1.5, 'swoop', 0.2)]
    K.custom(K.L(3), sh_ear, sfx='swoop')
    K.sfx += [(K.L(3) + 1.6, 'boing', 0.2)]
    K.custom(K.L(4), sh_how, sfx='pop2')
    K.custom(K.L(5), sh_tube, sfx='swoop')
    t_pop = K.at(5, 0.68)
    K.custom(t_pop, sh_pop, sfx='bubble')
    K.sfx += [(t_pop + 0.6, 'pop', 0.4)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(6)
    K.punch(t_end, 'EARS POP?!', sub='SNACK BAG PUFFS TOO!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 300, 1440, 'CHEW GUM', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 300, 1580, 'YAWN', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'EARDRUM PUFFS UP?!' + the puffed bag (both shown in the video) + shocked Kiko + sticker"""
    burst(c, W, H, 540, 1150, '#e6f6ff', '#1c6f9a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    plane_window(T, 230, 900, 280, 400, 0.3, 0.4)
    snack_bag(T, 380, 1320, 1.0, 1.1, -0.12)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1930, s=1.0, face=-1))
    big_text(c, 'EARDRUM', 540, 240, 170, max_w=1010)
    big_text(c, 'PUFFS UP?!', 540, 430, 170, hl=0, hl_col='#9fdcff', max_w=1010)
    emoji_burst(c, 820, 760, 130, 'POP!', '#ff7a1a', 0.12)
