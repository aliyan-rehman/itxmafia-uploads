# SPINE: heat turns the drop of water hidden in a kernel into steam, so the pressure climbs until at 180 C the shell
# bursts and the starch foams out, so a starch "leg" kicks the flake into the air, and only THEN the steam rushes out: POP.
"""EP50 - Why Does POPCORN Pop? (Short, WHY format, 13th WHY)
Format: WHY (everyday food mystery). Mandatory K.punch frame-0 hook ('POPCORN LEG?!' + a flake mid-jump on its starch leg
above a hot pan + shocked Kiko, all visible at 0.0 s) and a seamless loop (last frame = frame 0). No portal.
Topic family: food / kitchen physics (movie nights, holiday popcorn garlands). Today's earlier Shorts were space / meteors
(shooting star, 02:30) and animals / survival (frozen frog, 07:30), so this is a different family.
Experiment (one variable): SLOW-MO STOPWATCH. During the payoff a big on-screen stopwatch shows the real high-speed-camera
timings (crack 0.007 s, leg 0.014 s, jump 0.021 s, pop ~0.1 s), so the viewer 'watches' the slow-motion footage science
used. Compare % viewed in the last 30% and likes/views with Ears pop / Snow quiet / Frozen frog.
Gate score: curiosity 4 (everyone has heard it, few know the leg or that the pop is steam), relatable 5 (everyone eats
popcorn), visual 5 (kernel cutaway, pressure gauge, burst, leg-kick slow-mo), fact certainty 5 (peer-reviewed 2015 paper +
Purdue + Scientific American + Smithsonian), freshness 3 (common question; our leg + 'the pop is steam, not the shell'
slow-mo stopwatch angle) = 22/25.
Facts (checked, 2+ sources each):
- Kernels hold about 13-14.5% water: Purdue University Agriculture 2020 (Hamaker: 'about 13 to 14.5 percent'); Popcorn
  Board ('13.5-14% moisture').
- Heat turns the water to steam and pressure builds inside the hull until it bursts: Purdue ('acts as a pressure cooker');
  Virot & Ponomarenko 2015, J. R. Soc. Interface ('critical pressure ~10 bar' = about 10x normal air pressure); Popcorn
  Board (135 psi ~ 9.3 bar).
- 180 C (356 F) is the critical temperature: Virot & Ponomarenko 2015 (34% popped at 170 C, 96% at 180 C); Scientific
  American and Smithsonian ('96 percent ... at 356 F').
- Starch puffs out like foam; a starch 'leg' is compressed against the pan and makes the flake jump / somersault:
  Virot & Ponomarenko 2015 ('jumps with a leg of starch'); Scientific American ('compresses and releases like a spring');
  Popcorn Board ('catapults the kernel like a gymnast').
- High-speed camera (2,900 fps): fracture ~6.9 ms, leg compressed ~13.8 ms, jump ~20.7 ms: Virot & Ponomarenko 2015;
  Smithsonian (2,900 fps).
- The 'pop' sound is the release of pressurized water vapour, not the shell cracking, and it comes after the jump (~0.1 s):
  Virot & Ponomarenko 2015 (sound starts ~106 ms); Scientific American ('about 100 milliseconds after the kernel cracks',
  'not the source of the sound'); Smithsonian.
Sources: Virot & Ponomarenko 2015 (J. R. Soc. Interface, PMC4345489), Purdue University, Scientific American, Smithsonian
Magazine, Popcorn Board.
No real people, no brands: generic pan and kitchen, our own drawings."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does popcorn pop?", cap="Why does POPCORN POP?", gap=0.1),
    dict(who=N, text="Every kernel hides a tiny drop of water inside.", cap="Every KERNEL hides a tiny drop of WATER inside!", gap=0.1),
    dict(who=N, text="Heat it, and the water turns to steam. The pressure climbs to ten times normal air!",
         cap="Heat it, and the water turns to STEAM. The pressure climbs to TEN TIMES normal air!", gap=0.1),
    dict(who=N, text="At 180 degrees Celsius, the shell bursts, and the starch puffs out like foam!",
         cap="At 180°C, the SHELL BURSTS... and the starch puffs out like FOAM!", gap=0.12),
    dict(who=K_, text="So the pop is the shell cracking?", cap="So the POP is the shell CRACKING?", gap=0.1),
    dict(who=N, text="Nope! In slow motion, a starch leg kicks it up like a gymnast. Then pop: that's the steam rushing out!",
         cap="NOPE! In SLOW MOTION, a starch LEG kicks it up like a GYMNAST. Then POP: that's the STEAM rushing out!", gap=0.12),
    dict(who=K_, text="Salty or sweet? Comment below, and send this to your movie night buddy!",
         cap="SALTY or SWEET? Comment below... and send this to your MOVIE NIGHT buddy!", gap=1.3),
]
META = dict(
    id='ep50_popcorn_pop', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does POPCORN Pop? \U0001F300 #Swirlverse",
    description=("Why does popcorn pop? \U0001F37F Every kernel hides a tiny drop of water (about 14% of its weight). "
                 "Heat it and the water turns to steam, building pressure to about 10 times normal air pressure.\n"
                 "At about 180°C (356°F) the shell bursts and the soft starch puffs out like foam. High-speed cameras "
                 "(2,900 frames a second) showed that a starch 'leg' presses on the pan and kicks the popcorn into the air "
                 "like a gymnast, about 0.02 seconds after the crack. And the POP sound? It isn't the shell breaking: it's "
                 "the steam rushing out, about a tenth of a second later.\n"
                 "Team SALTY or team SWEET? Comment below \U0001F447\n\n"
                 "Sources: Virot & Ponomarenko 2015, Journal of the Royal Society Interface; Purdue University; Scientific "
                 "American; Smithsonian Magazine; Popcorn Board.\n\n"
                 "#shorts #science #popcorn #funfacts #swirlverse"),
    tags=['why does popcorn pop', 'popcorn', 'how does popcorn pop', 'popcorn science', 'popcorn slow motion',
          'food science', 'kitchen science', 'steam pressure', 'why facts', 'science facts', 'science shorts',
          'fun facts', 'movie night', 'swirlverse', 'animation'],
    topic="why does popcorn pop / popcorn physics (kernel ~13-14.5% water - Purdue, Popcorn Board; steam pressure ~10 bar ~10x air - Virot & Ponomarenko 2015, Popcorn Board 135 psi; critical temperature 180 C / 356 F, 96% pop - Virot 2015, SciAm, Smithsonian; starch foam + starch 'leg' makes it jump like a gymnast - Virot 2015, SciAm, Popcorn Board; 2,900 fps: crack ~7 ms, leg ~14 ms, jump ~21 ms; pop sound = steam release ~0.1 s, not the shell cracking - Virot 2015, SciAm, Smithsonian)",
    category='food / kitchen physics',
    hook="K.punch POPCORN LEG?! + flake kicking off a hot pan on its starch leg + shocked Kiko at frame 0 -> kitchen: Kiko at a hot pan, kernels jiggling -> kernel cutaway: WATER INSIDE ~14% -> drop boils into steam dots, gauge needle to x10 -> thermometer to 180°C / 356°F, shell bursts, foam flake grows -> Kiko 'shell cracking?' -> SLOW-MO stopwatch: crack 0.007 s, leg 0.014 s, jump 0.021 s -> steam puff POP = STEAM! at 0.1 s -> punch frame rebuilt with SALTY / SWEET chips (loop=True)",
)
DROPS = []

HULL, HULL2 = '#ffb21a', '#d17a00'
TIP = '#fff1c9'
CREAM, CREAM2 = '#fffaf0', '#efd49c'
WATER, WATER2 = '#4fb6ff', '#1f7fd0'
STEAM = '#e8f6ff'
PAN, PAN2 = '#3b3f4f', '#23252f'
HOT = '#ff5a2a'
GOLD = '#ffd43b'

# ------------------------------------------------------------------ props
def kernel_pts(x, y, r, rot=0.0):
    """teardrop kernel: round top, pointed bottom (tip down when rot=0)"""
    P = []
    for i in range(48):
        a = 2*math.pi*i/48
        ca = math.cos(a)
        px = r*math.sin(a)*(1 - 0.42*max(0.0, -ca)**1.4)
        py = -r*ca*(1.3 if ca < 0 else 1.0)
        cr, sr = math.cos(rot), math.sin(rot)
        P.append((x + px*cr - py*sr, y + px*sr + py*cr))
    return P

def kernel(T, x, y, s=1.0, rot=0.0, glow=0.0, crack=0.0):
    r = 60*s
    T.shape(kernel_pts(x, y, r, rot), mixc(HULL, HOT, 0.6*glow), shadow=HULL2, shade_dir=(1, 0.3), shade_w=0.35, lw=7)
    cr, sr = math.cos(rot), math.sin(rot)
    tx, ty = x - 1.2*r*sr, y + 1.2*r*cr
    T.shape(ellipse_pts(tx, ty, 0.18*r, 0.14*r), TIP, lw=5)
    T.stroke([(x - 0.45*r*cr - (-0.55*r)*sr, y - 0.45*r*sr + (-0.55*r)*cr), (x - 0.2*r*cr + 0.6*r*sr, y - 0.2*r*sr - 0.6*r*cr)],
             lw=8*s, col='#ffffff', alpha=0.5)
    if crack > 0:
        n = 7; pts = []
        for i in range(n):
            f = i/(n - 1); xx = -0.85*r + 1.7*r*f*min(1, crack*1.5); yy = -0.45*r + (0.18*r if i % 2 else -0.12*r)
            pts.append((x + xx*cr - yy*sr, y + xx*sr + yy*cr))
        T.stroke(pts, lw=9*s, col='#1d1420')
        T.stroke(pts, lw=4*s, col=CREAM)

def flake(T, x, y, s=1.0, rot=0.0, k=1.0):
    """popped popcorn: cluster of cream puffs + a bit of orange hull underneath"""
    if k <= 0.01: return
    cr, sr = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px*cr - py*sr)*s*k, y + (px*sr + py*cr)*s*k)
    hx, hy = P(0, 70)
    T.shape([P(-45, 55), P(0, 100), P(45, 55), P(0, 70)], HULL, shadow=HULL2, lw=6)
    for (px, py, rr) in [(-70, 10, 62), (70, 5, 64), (0, 45, 60), (-35, -55, 66), (45, -60, 62), (0, -10, 58), (-80, -40, 45), (85, -35, 44)]:
        cx, cy = P(px, py)
        T.shape(ellipse_pts(cx, cy, rr*s*k, rr*s*k*0.92), CREAM, shadow=CREAM2, shade_dir=(1, 0.5), shade_w=0.4, lw=6)

def leg(T, x0, y0, x1, y1, w=46):
    """starch leg: a cream column from the flake down to the pan"""
    T.stroke([(x0, y0), (x1, y1)], lw=w + 14, col='#1d1420')
    T.stroke([(x0, y0), (x1, y1)], lw=w, col=CREAM)
    T.shape(ellipse_pts(x1, y1, w*0.75, w*0.35), CREAM, shadow=CREAM2, lw=5)

def kernel_cut(T, t, x, y, s=1.0, water=1.0, steam=0.0, glow=0.0):
    """cutaway kernel: orange hull ring, cream starch inside, blue water drop that boils into jittering steam dots"""
    r = 60*s
    T.shape(kernel_pts(x, y, r, 0), mixc(HULL, HOT, 0.6*glow), shadow=HULL2, shade_dir=(1, 0.3), shade_w=0.3, lw=8)
    T.shape(kernel_pts(x, y + 4*s, r*0.82, 0), '#fff0c8', lw=5)
    if water > 0.02:
        wr = 22*s*water
        T.shape([(x + wr*math.sin(a)*(1 - 0.5*max(0, math.cos(a))), y + 6*s - wr*math.cos(a)*(1.5 if math.cos(a) > 0 else 1.0))
                 for a in [2*math.pi*i/40 for i in range(40)]], WATER, shadow=WATER2, lw=6)
    n = int(14*steam)
    for i in range(n):
        a = ((i*7919) % 997)/997.0*2*math.pi; d = (0.25 + 0.5*((i*104729) % 991)/991.0)*r*0.75
        sp = 1 + 5*steam
        px = x + d*math.cos(a + t*sp*0.7 + i) + 5*s*math.sin(t*20*sp + i)
        py = y + 8*s + 1.1*d*math.sin(a + t*sp*0.9 + i*1.3)
        T.shape(ellipse_pts(px, py, 9*s, 9*s), STEAM, shadow='#9fc9e8', lw=4)

def pan(T, x, y, s=1.0, heat=1.0, t=0.0):
    """frying pan seen at an angle: rim ellipse, dark inside, handle; red heat glow under"""
    if heat > 0:
        for i in range(3):
            yy = y + 150*s + i*30*s
            T.stroke([(x - 300*s + 600*s*f, yy + 14*s*math.sin(f*12 + tq(t)*9 + i)) for f in [j/20 for j in range(21)]],
                     lw=10*s, col=HOT, alpha=0.7*heat)
    T.shape([(x + 360*s, y - 10*s), (x + 640*s, y - 60*s), (x + 650*s, y - 20*s), (x + 380*s, y + 40*s)], '#5a3a22', shadow='#3a2412', lw=7)
    T.shape(ellipse_pts(x, y + 40*s, 400*s, 120*s), PAN, shadow=PAN2, shade_dir=(0, 1), shade_w=0.5, lw=8)
    T.shape(ellipse_pts(x, y, 380*s, 100*s), '#555b70', lw=6)
    T.shape(ellipse_pts(x, y + 8*s, 330*s, 78*s), PAN2, lw=0, line=False)

def gauge(T, c, x, y, v, k=1.0):
    """pressure dial: needle from x1 to x10"""
    if k <= 0.01: return
    R = 150*k
    T.shape(ellipse_pts(x, y, R + 18*k, R + 18*k), '#e9eef7', shadow='#b9c4d8', lw=8)
    T.shape(ellipse_pts(x, y, R, R), '#ffffff', lw=5)
    for i in range(10):
        a = math.radians(-220 + 260*i/9)
        T.stroke([(x + 0.78*R*math.cos(a), y + 0.78*R*math.sin(a)), (x + 0.95*R*math.cos(a), y + 0.95*R*math.sin(a))],
                 lw=8*k, col=HOT if i >= 7 else '#1d1420')
    a = math.radians(-220 + 260*(v - 1)/9)
    T.stroke([(x, y), (x + 0.8*R*math.cos(a), y + 0.8*R*math.sin(a))], lw=14*k, col='#e0263a')
    T.shape(ellipse_pts(x, y, 20*k, 20*k), '#1d1420', lw=4)

def thermo(T, x, y, v, k=1.0):
    """thermometer, v 0..1 fill"""
    if k <= 0.01: return
    T.shape([(x - 45*k, y - 360*k), (x + 45*k, y - 360*k), (x + 45*k, y + 200*k), (x - 45*k, y + 200*k)], '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y + 240*k, 80*k, 80*k), '#e0263a', shadow='#a3122a', lw=8)
    top = y + 200*k - 540*k*v
    T.shape([(x - 22*k, top), (x + 22*k, top), (x + 22*k, y + 220*k), (x - 22*k, y + 220*k)], '#e0263a', lw=0, line=False)

def kitchen(T):
    T.flat(rect(-1500, -1500, 4200, 4500), '#ffe9c9')
    for i in range(-6, 12):
        for j in range(-3, 8):
            T.flat(rect(i*140 + 4, j*140 + 4, 132, 132), '#fff3df')
    T.flat(rect(-1500, 1250, 4200, 1500), '#c98a5a')
    T.flat(rect(-1500, 1250, 4200, 26), '#9e6a40')

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#ffcf5a', '#8a2a0a')

def punch_hero(T, t, x, y, k):
    """punch hero: hot pan, a flake kicking off on its starch leg, a few kernels in the pan"""
    pan(T, 430, 1180, 0.95, 1.0, t)
    kernel(T, 260, 1185, 0.6, 0.4); kernel(T, 560, 1195, 0.6, -0.3)
    leg(T, 400, 900, 380, 1150, 52)
    flake(T, 410, 820, 1.05*k, -0.35)
    for (px, py) in [(250, 700), (580, 690)]:
        T.stroke([(px, py), (px + (40 if px > 400 else -40), py - 60)], lw=10, col='#ffffff', alpha=0.85)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.6, -0.2), blink=False)

def sh_kitchen(K, T, t, u):
    """kitchen: Kiko at the stove, kernels jiggle in the hot pan"""
    T.cx, T.cy, T.z = 540, 1100, 1.1 - 0.04*ease(u/1.6)
    kitchen(T)
    pan(T, 420, 1230, 0.9, 1.0, t)
    for i, (px, rot) in enumerate([(240, 0.3), (360, -0.5), (480, 0.8), (580, -0.2), (330, 1.2)]):
        kernel(T, px + 6*math.sin(t*30 + i), 1225 + 5*math.cos(t*27 + i*2) - 12*abs(math.sin(t*9 + i)), 0.5, rot + 0.3*math.sin(t*8 + i))
    K.kiko(T, t, **pose('confused', 'point', x=880, y=1760, s=0.85, face=-1, look=(-0.5, 0.2)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'WHY POP?!', 540, 330, 130, GOLD, -0.04, 1.0 if u > 0.05 else back(u/0.05))

def sh_inside(K, T, t, u):
    """zoom into a cutaway kernel: the water drop pulses inside"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#5a2a0a', '#6e3612')
    z = 3.6 + 0.6*ease(u/2.0)
    kernel_cut(T, t, 540, 1000, z*(1 + 0.02*math.sin(t*6)), water=1.0 + 0.08*math.sin(t*7))
    label(T.c, 'WATER INSIDE!', 540, 300, 115, WATER, -0.03, back((u - 0.4)/0.3, 1.6))
    label(T.c, 'ABOUT 14%', 540, 450, 90, '#ffffff', 0.02, back((u - 1.2)/0.3, 1.6))

def sh_steam(K, T, t, u):
    """the drop boils into steam dots that jitter faster; kernel glows; gauge needle climbs to x10"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#5a2a0a', '#6e3612')
    b = ease((u - 0.3)/1.4)
    p = ease((u - 1.6)/2.0)
    kernel_cut(T, t, 400, 1080, 3.4*(1 + 0.03*p*math.sin(t*40)), water=1 - b, steam=b*(0.6 + 0.4*p), glow=p)
    gauge(T, T.c, 840, 760, 1 + 9*p, back((u - 1.4)/0.3, 1.5))
    label(T.c, 'STEAM!', 400, 300, 130, STEAM, -0.04, back((u - 0.8)/0.3, 1.6))
    label(T.c, 'x10', 840, 990, 120, HOT, 0.03, back((u - 3.0)/0.3, 1.8))
    label(T.c, 'PRESSURE', 840, 540, 70, '#ffffff', 0, back((u - 1.5)/0.3, 1.5))

def sh_burst(K, T, t, u, dur):
    """thermometer climbs to 180°C / 356°F, then the shell bursts and the foam flake grows"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#5a2a0a', '#6e3612')
    tb = 0.42*dur
    v = ease(u/max(0.1, tb))
    thermo(T, 880, 980, 0.2 + 0.75*v, 1.0)
    label(T.c, '%d°C' % int(20 + 160*v), 880, 470, 92, '#ffffff', 0.0, 1.0)
    label(T.c, '356°F', 880, 1370, 64, GOLD, 0.0, back((u - tb + 0.4)/0.3, 1.5))
    if u < tb:
        kernel(T, 400 + 6*math.sin(t*45)*v, 1000, 3.0, 0.0, glow=v, crack=ease((u - tb + 0.35)/0.3))
    else:
        g = back((u - tb)/0.45, 1.4)
        flake(T, 400, 960, 2.0, -0.1, g)
        flash(T.c, t, t - u + tb, 0.12, 0.5)
        label(T.c, 'BURST!', 400, 330, 150, GOLD, -0.05, back((u - tb)/0.2, 1.9))
        label(T.c, 'STARCH FOAM', 400, 1500, 80, '#ffffff', 0.02, back((u - tb - 0.8)/0.3, 1.6))

def sh_ask(K, T, t, u):
    """Kiko close, holding up a popped flake, confused"""
    T.cx, T.cy, T.z = 520, 1180, 1.6
    kitchen(T)
    K.kiko(T, t, **pose('confused', 'present', x=540, y=1720, s=0.95, face=1, look=(-0.5, -0.4)))
    flake(T, 330, 1300, 0.55, 0.2)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SHELL CRACK?', 540, 330, 120, GOLD, -0.04, back(u/0.25, 1.7))

def stopwatch(c, ms, k=1.0):
    label(c, '%.3f s' % (ms/1000.0), 540, 440, 100, '#ffffff', 0.0, k)

def sh_slowmo(K, T, t, u, dur):
    """SLOW-MO: on the pan the kernel cracks (0.007 s), a starch leg presses the pan (0.014 s), it kicks up (0.021 s)"""
    T.cx, T.cy, T.z = 540, 1050, 1.05
    kitchen(T)
    pan(T, 540, 1300, 1.0, 1.0, t)
    f = clamp(u/max(0.1, dur))          # 0..1 over the shot
    c1, c2 = 0.25, 0.55                 # crack ends, leg full
    if f < c1:
        ms = 6.9*f/c1
        kernel(T, 540, 1220, 2.0, 0.15, glow=1.0, crack=ease(f/c1))
    elif f < c2:
        g = ease((f - c1)/(c2 - c1)); ms = 6.9 + 6.9*g
        leg(T, 540, 1150 - 120*g, 560, 1290, 46 + 20*g)
        flake(T, 540, 1080 - 150*g, 1.3, 0.15 + 0.3*g, 0.6 + 0.4*g)
    else:
        g = ease((f - c2)/(1 - c2)); ms = 13.8 + 6.9*min(1, g*2)
        yy = 930 - 150*g
        leg(T, 540 + 40*g, yy + 120, 560 + 30*g, yy + 230 - 40*g, 60)
        flake(T, 540 + 60*g, yy, 1.3, 0.45 + 3.2*g, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SLOW-MO', 540, 300, 120, HOT, -0.03, 1.0 if u > 0.05 else back(u/0.05))
    stopwatch(T.c, ms)
    label(T.c, 'CRACK', 230, 640, 72, GOLD, -0.05, back((f - 0.05)/0.08, 1.6) if f < c1 + 0.05 else 0)
    label(T.c, 'LEG!', 820, 900, 110, GOLD, 0.05, back((f - c1)/0.08, 1.7) if f < c2 + 0.04 else 0)
    label(T.c, 'KICK!', 840, 1000, 120, GOLD, 0.06, back((f - c2 - 0.05)/0.08, 1.7))

def sh_pop(K, T, t, u):
    """the flake somersaults while a steam jet bursts out: POP = STEAM! at 0.1 s"""
    T.cx, T.cy, T.z = 540, 1000, 1.08 - 0.04*u
    kitchen(T)
    pan(T, 540, 1300, 1.0, 1.0, t)
    fx, fy = 590, 790 + 20*math.sin(u*2)
    flake(T, fx, fy, 1.3, 3.65 + 1.4*u, 1.0)
    s = ease((u - 0.15)/0.35)
    if s > 0:
        for i in range(10):
            a = (-0.5 + 0.25*(i//2) if i % 2 == 0 else math.pi + 0.5 - 0.25*(i//2)) + 0.1*math.sin(t*9 + i)
            d = 130 + 240*s*(0.6 + 0.4*((i*37) % 10)/10)
            T.shape(ellipse_pts(fx + d*math.cos(a), fy + d*math.sin(a), 46*s, 40*s), STEAM, shadow='#bcd9ee', lw=5, alpha=0.95 - 0.4*s)
    T.cx, T.cy, T.z = 540, 960, 1.0
    stopwatch(T.c, 20.7 + 85*ease(u/0.3))
    if u > 0.2:
        flash(T.c, t, t - u + 0.2, 0.1, 0.35)
    label(T.c, 'POP!', 540, 300, 170, GOLD, -0.06, back((u - 0.2)/0.2, 1.9))
    label(T.c, '= STEAM!', 540, 1480, 120, STEAM, 0.03, back((u - 0.7)/0.3, 1.6))

def shots(K):
    K.punch(0.0, 'POPCORN LEG?!', sub='IT KICKS TO JUMP!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_kitchen, sfx='swoop')
    K.custom(K.at(1, 0.3), sh_inside, sfx='bubble')
    K.custom(K.L(2), sh_steam, sfx='swoop')
    K.sfx += [(K.L(2) + 1.6, 'whistle_up', 0.22)]
    d3 = K.L(4) - K.L(3)
    K.custom(K.L(3), lambda KK, T, t, u: sh_burst(KK, T, t, u, d3), sfx='tick')
    K.sfx += [(K.L(3) + 0.42*d3, 'pop', 0.4)]
    K.custom(K.L(4), sh_ask, sfx='pop2')
    t_pop = K.at(5, 0.66)
    dsm = t_pop - K.L(5)
    K.custom(K.L(5), lambda KK, T, t, u: sh_slowmo(KK, T, t, u, dsm), sfx='whistle_down')
    K.sfx += [(K.L(5) + 0.25*dsm, 'tick', 0.3), (K.L(5) + 0.55*dsm, 'boing', 0.3)]
    K.custom(t_pop, sh_pop, sfx='fwump')
    K.sfx += [(t_pop + 0.2, 'pop', 0.45)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(6)
    K.punch(t_end, 'POPCORN LEG?!', sub='IT KICKS TO JUMP!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 270, 1420, 'SALTY', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 270, 1560, 'SWEET', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'IT HAS A LEG?!' + a flake kicking off the pan on its starch leg (shown in the video) + shocked Kiko"""
    burst(c, W, H, 540, 1150, '#fff1c9', '#c0561a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    pan(T, 400, 1380, 1.0, 1.0, 0.3)
    leg(T, 380, 1080, 360, 1350, 60)
    flake(T, 390, 990, 1.25, -0.35)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=1930, s=1.0, face=-1))
    big_text(c, 'POPCORN', 540, 240, 170, max_w=1010)
    big_text(c, 'HAS A LEG?!', 540, 430, 160, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 830, 800, 130, 'KICK!', '#ff7a1a', 0.12)
