# SPINE: Kiko steps out of a dark doorway into bright sunshine, so his nose fires a sneeze: the light signal on the eye
# nerve leaks into the nose nerve running right beside it, and the brain answers with ACHOO.
"""EP57 - Why does the SUN make you sneeze? (Short, WHY format)
Format: WHY (everyday body mystery). Mandatory K.punch frame-0 hook ('SUN SNEEZE?!' + 'UP TO 1 IN 3 PEOPLE!' + a blazing
sun + a mid-sneeze Kiko, all visible at 0.0 s) and a seamless loop (last frame = frame 0). No portal.
Topic family: human body / reflexes (nerves). Yesterday's Shorts were cold-temperature space physics (coldest place
ladder) and food psychology (orange cup); today's 02:30 Short was animal senses (highest hearing). So this is a
different family. US prime-time slot: 'why does the sun make me sneeze' is a common US search question.
Experiment (one variable): REPEATED PHYSICAL GAG. The phenomenon really happens on screen 3 times (doorway ~2 s, nerve
diagram ~15 s, family ~21 s), each with a white light flash + a synthesized 'ah-tchoo' sound effect, to test whether a
repeated sensory jolt holds viewers through the usual 3-6 s drop. Compare % viewed / likes per view with Ears POP,
Static shock, Mint.
Gate score: curiosity 5 (light makes you sneeze?!), relatable 5 (1 in 3 people do it, everyone knows one), visual 4
(dark doorway -> sun -> ACHOO; eye nerve sparks into the nose nerve), fact certainty 4 (prevalence + inheritance well
sourced; the mechanism is stated as 'scientists think'), freshness 4 (mostly text articles; few animated Shorts) = 22/25.
Facts (checked, 2+ sources each):
- 18-35% of people have the photic sneeze reflex (Scientific American; Cleveland Clinic); 'as many as 1 in 3 people'
  (Live Science); PBS: an estimated 10-35%. Script: 'up to one in three people'.
- Nickname ACHOO: Autosomal Dominant Compelling Helio-Ophthalmic Outburst (PBS, Live Science, Cleveland Clinic).
- Typical trigger: stepping from a dark place into bright light / sunlight (Cleveland Clinic: 'moving from a darker to
  a lighter environment, like walking outside or driving out of a tunnel'; Live Science; Scientific American).
- Usually 1 to a few sneezes (Cleveland Clinic; Scientific American: typically two or three).
- Inherited, dominant trait: 50% chance if one parent has it (Cleveland Clinic; Live Science; PBS). Script: 'it runs in
  families'.
- Why (stated as 'scientists think'): the most common theory is crossed signals between the optic nerve (eye) and the
  trigeminal nerve (face/nose itch); not proven (PBS: 'most prevalent theory ... crossed between the trigeminal nerve
  ... and the optic nerve', 'large, in-depth studies ... are lacking'; Cleveland Clinic: circuits 'cross-talk';
  Live Science: 'still unsure').
- Aristotle asked about it in the 4th century BC (PBS, Live Science) - not used in the script (time).
Sources: Scientific American, Cleveland Clinic (health.clevelandclinic.org), PBS NewsHour, Live Science.
Safety note: no one looks straight at the sun; Kiko steps into sunshine. No real people, no brands."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does sunshine make me sneeze?", cap="Why does SUNSHINE make me SNEEZE?!", gap=1.45),
    dict(who=N, text="You're not alone! Up to one in three people sneeze when they step into bright light.",
         cap="You're NOT alone! Up to 1 in 3 people sneeze when they step into BRIGHT light!", gap=0.1),
    dict(who=N, text="It even has a real name. The ACHOO syndrome!", cap="It even has a REAL name: the ACHOO syndrome!", gap=0.1),
    dict(who=K_, text="But the sun is in my eyes, not my nose!", cap="But the sun is in my EYES... not my NOSE!", gap=0.08),
    dict(who=N, text="Scientists think two nerves get crossed. Bright light zaps your eye nerve, and the nose nerve right next to it feels it too.",
         cap="Scientists think two nerves get CROSSED! Bright light zaps your EYE nerve... and the NOSE nerve right next to it feels it too!", gap=0.55),
    dict(who=N, text="Your brain thinks your nose itches. And it runs in families!",
         cap="Your brain thinks your nose ITCHES! And it runs in FAMILIES!", gap=0.1),
    dict(who=K_, text="Do you sneeze in the sun? Team achoo or team nope? Comment below!",
         cap="Do YOU sneeze in the sun? Team ACHOO or team NOPE? Comment below!", gap=1.3),
]
META = dict(
    id='ep57_sun_sneeze', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does the SUN Make You Sneeze? \U0001F300 #Swirlverse",
    description=("Why do some people sneeze when they step into bright sunlight? It's real: up to 1 in 3 people have the "
                 "photic sneeze reflex, nicknamed the ACHOO syndrome (Autosomal Dominant Compelling Helio-Ophthalmic "
                 "Outburst). ☀️\U0001F927\n"
                 "It usually happens when you walk from a dark place into bright light, like leaving a building or a tunnel. "
                 "Scientists think the signals get crossed: bright light excites the eye (optic) nerve, and the nearby "
                 "trigeminal nerve, which feels a tickle in your nose, reacts too, so your brain fires a sneeze. It isn't "
                 "proven yet, but it does run in families: if one parent has it, you have about a 50% chance.\n"
                 "Team ACHOO or team NOPE? Comment below \U0001F447\n\n"
                 "Sources: Scientific American, Cleveland Clinic, PBS NewsHour, Live Science.\n\n"
                 "#shorts #science #sneeze #funfacts #humanbody #swirlverse"),
    tags=['why does the sun make you sneeze', 'photic sneeze reflex', 'achoo syndrome', 'sun sneeze', 'sneezing in sunlight',
          'why do i sneeze in the sun', 'human body facts', 'reflexes', 'nerves', 'science facts', 'science shorts',
          'body science', 'why', 'swirlverse', 'animation'],
    topic='why does the sun make you sneeze / photic sneeze reflex (18-35% of people - SciAm, Cleveland Clinic; up to 1 in 3 - Live Science; ACHOO = Autosomal Dominant Compelling Helio-Ophthalmic Outburst - PBS, Live Science, Cleveland Clinic; dark -> bright light trigger; leading theory optic nerve signals cross into the trigeminal nerve, unproven - PBS, Cleveland Clinic; dominant trait, 50% chance from one parent)',
    category='human body / reflexes (nerves)',
    hook="K.punch SUN SNEEZE?! + UP TO 1 IN 3 PEOPLE! + blazing sun + Kiko mid-sneeze with spray at frame 0 -> dark doorway: Kiko walks into the sunshine, flash, squint, ACHOO! -> 3 people step into the sun, the 3rd sneezes: UP TO 1 IN 3 -> Nova close-up: ACHOO SYNDROME letters stamp in -> Kiko close-up EYES not NOSE -> face diagram: light pulse runs up the yellow EYE NERVE, sparks jump to the blue NOSE NERVE beside it, pulse runs down to the nose, ACHOO -> Kiko + Nova step into the sun and both sneeze: RUNS IN FAMILIES -> punch frame rebuilt with TEAM ACHOO / TEAM NOPE chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []

SUN, SUN2 = '#ffe14d', '#ffb020'
DARK = '#241b33'
EYE_N, NOSE_N = '#ffd43b', '#4fd8ff'

# ------------------------------------------------------------------ sound: a soft synthesized 'ah ... tchoo'
def sneeze_sfx():
    sr = S.SR
    t1 = np.arange(int(0.32*sr))/sr
    ah = np.sin(2*np.pi*np.cumsum(260 + 220*t1/0.32)/sr)*np.minimum(1, t1/0.08)*0.35
    ah = S.filt(ah + 0.15*S.noise(0.32, 4)*np.minimum(1, t1/0.2), 'lowpass', 1800)
    gap = np.zeros(int(0.05*sr))
    t2 = np.arange(int(0.28*sr))/sr
    ch = S.filt(S.noise(0.28, 9), 'bandpass', [1400, 6500])*np.exp(-t2*14)*np.minimum(1, t2/0.006)
    ch += 0.4*np.sin(2*np.pi*np.cumsum(520 - 260*t2/0.28)/sr)*np.exp(-t2*16)
    return S.norm(np.concatenate([ah, gap, ch]), 0.85)

# ------------------------------------------------------------------ props
def sun(T, t, x, y, r, k=1.0):
    if k <= 0: return
    T.glow(x, y, r*1.9*k, '#fff3a0', rings=((1.6, 0.12), (1.25, 0.22)))
    for i in range(12):
        a = i*math.pi/6 + t*0.5
        T.shape([(x + (r*1.15)*math.cos(a - 0.12)*k, y + (r*1.15)*math.sin(a - 0.12)*k),
                 (x + (r*1.6)*math.cos(a)*k, y + (r*1.6)*math.sin(a)*k),
                 (x + (r*1.15)*math.cos(a + 0.12)*k, y + (r*1.15)*math.sin(a + 0.12)*k)], SUN, lw=6)
    T.shape(ellipse_pts(x, y, r*k, r*k), SUN, shadow=SUN2, shade_dir=(1, 0.6), shade_w=0.25, lw=8)

def spray(T, t, x, y, d=1, k=1.0, s=1.0):
    """sneeze spray: short streaks + droplets fanning out in direction d"""
    if k <= 0: return
    for i in range(9):
        a = (i - 4)*0.16
        r0, r1 = 60*s, (90 + 200*k)*s
        T.stroke([(x + d*r0*math.cos(a), y + r0*math.sin(a)), (x + d*r1*math.cos(a), y + r1*math.sin(a))],
                 lw=8*s, col='#ffffff', alpha=0.9*(1 - 0.5*k))
        T.dot(x + d*(r1 + 25*s)*math.cos(a + 0.05), y + (r1 + 25*s)*math.sin(a + 0.05), 9*s, '#bfe9ff')

def SNEEZE(**kw):
    return pose('shock', 'rest', closed=True, o=1.0, brow=-1.0, sm=-0.2, **kw)

def flash_white(c, u, t0, d=0.18, a=0.75):
    if t0 <= u < t0 + d:
        c.set_source_rgba(1, 1, 0.92, a*(1 - (u - t0)/d)); c.paint()

def outdoors(T, t, x0=-600):
    """bright outdoor strip from x0 to the right: sky, sun, grass"""
    T.flat(rect(x0, -1500, 4000, 2900), '#8fd3ff')
    T.flat(rect(x0, 300, 4000, 400), '#b5e3ff')
    T.shape(rect(x0, 1350, 4000, 1200), '#5cc46b', lw=8)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#ffe27a', '#b34a00')
PUNCH_KIKO = SNEEZE(look=(-0.3, -0.2))

def sun_hero(T, t, x, y, k):
    """punch hero: a huge blazing sun top-left with Kiko's sneeze spray flying out to the right"""
    sun(T, t, 270, 900, 190*k)
    spray(T, t, 900, 1430, 1, 0.8, 1.2)

def sh_door(K, T, t, u):
    """dark hallway (left) -> doorway -> bright sunshine (right). Kiko walks out, light hits his eyes, squints, ACHOO!"""
    T.cx, T.cy, T.z = 540, 1060, 1.05
    outdoors(T, t, 540)
    sun(T, t, 880, 500, 110)
    T.flat(rect(-1500, -1500, 2040, 4000), DARK)
    T.shape(rect(500, 380, 60, 1000), '#4a3b5e', lw=8)                    # door frame
    T.shape(rect(-1500, 1350, 2040, 1200), '#3a2f4a', lw=8)
    walk = ease(u/0.8)
    x = 230 + 430*walk
    hit = u > 0.7
    sq = 0.0 if not hit else min(1.0, (u - 0.7)/0.25)
    if u < 0.7:
        P = pose('neutral', 'rest', x=x, y=1640, s=0.92, face=1, look=(0.6, 0), bob=-abs(math.sin(u*9))*14)
    elif u < 1.15:
        P = pose('worried', 'rest', x=x, y=1640, s=0.92, face=1, lid=0.5 + 0.4*sq, o=0.5, headtilt=-0.12*sq)
    else:
        P = SNEEZE(x=x, y=1640, s=0.92, face=1, headtilt=0.18, jit=jitter(t, 8))
    K.kiko(T, t, **P)
    if hit:
        T.glow(x + 30, 1640 - 520*0.92, 260*(1 - 0.5*clamp((u - 0.7)/0.6)), '#fff6b0')
    if u > 1.15:
        spray(T, t, x + 150, 1640 - 430*0.92, 1, ease((u - 1.15)/0.25), 0.9)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'DARK', 250, 330, 90, '#8f86a8', -0.04, 1.0)
    label(T.c, 'BRIGHT!', 800, 640, 100, '#ffd43b', 0.04, back((u - 0.7)/0.25, 1.6) if u < 1.15 else 0)
    label(T.c, 'ACHOO!', 700, 760, 150, '#ffffff', -0.06, back((u - 1.15)/0.25, 1.8))
    flash_white(T.c, u, 0.7)

def tiny_person(T, t, x, y, s, shirt, hair, sneeze=0.0):
    """simple background person (not a main cast close-up): body, head, eyes; sneeze closes the eyes and opens the mouth"""
    T.shape([(x - 60*s, y), (x - 50*s, y - 200*s), (x + 50*s, y - 200*s), (x + 60*s, y)], shirt, lw=7)
    hy = y - 280*s
    T.shape(ellipse_pts(x, hy, 80*s, 80*s), '#ffd9b8', shadow='#f0b98f', lw=7)
    T.shape(ellipse_pts(x, hy - 50*s, 84*s, 40*s, 30, math.pi, 2*math.pi) + [(x + 84*s, hy - 40*s), (x - 84*s, hy - 40*s)], hair, lw=6)
    if sneeze > 0.5:
        T.stroke([(x - 40*s, hy), (x - 14*s, hy + 4*s)], lw=6); T.stroke([(x + 14*s, hy + 4*s), (x + 40*s, hy)], lw=6)
        T.shape(ellipse_pts(x, hy + 42*s, 18*s, 20*s), '#7a1f2b', lw=5)
    else:
        T.dot(x - 26*s, hy, 9*s, '#1d1420'); T.dot(x + 26*s, hy, 9*s, '#1d1420')
        T.stroke([(x - 20*s, hy + 36*s), (x, hy + 44*s), (x + 20*s, hy + 36*s)], lw=5)

def sh_three(K, T, t, u):
    """three people step from the dark into the sun; the 3rd sneezes. UP TO 1 IN 3!"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    outdoors(T, t, -600)
    sun(T, t, 150, 700, 70)
    T.flat(rect(-600, -1500, 600*(1 - ease(u/0.5)) + 1, 4000), DARK)
    xs = [220, 540, 860]
    cols = [('#4fd8ff', '#3a2a1a'), ('#ff4fa3', '#f2c14e'), ('#5cc46b', '#6b4a2f')]
    for i, x in enumerate(xs):
        k = ease((u - 0.15 - i*0.12)/0.35)
        sn = 1.0 if (i == 2 and u > 1.4) else 0.0
        jx = jitter(t, 8) if sn else 0
        tiny_person(T, t, x + jx - 120*(1 - k), 1450, 1.15, *cols[i], sneeze=sn)
        if sn: spray(T, t, x + 90, 1450 - 290*1.15 + 50, 1, ease((u - 1.4)/0.25), 0.8)
    label(T.c, 'UP TO', 540, 300, 90, '#ffffff', -0.03, back((u - 0.3)/0.3, 1.5))
    label(T.c, '1 IN 3 PEOPLE!', 540, 450, 120, '#ffd43b', 0.03, back((u - 0.5)/0.3, 1.5))
    label(T.c, 'ACHOO!', 860, 820, 100, '#ffffff', -0.06, back((u - 1.45)/0.25, 1.8))
    flash_white(T.c, u, 1.35, 0.15, 0.5)

def achoo_letters(T, t, u):
    """ACHOO SYNDROME stamps in letter by letter above Nova"""
    word = 'ACHOO'
    for i, ch in enumerate(word):
        label(T.c, ch, 260 + i*140, 360, 170, ['#ff4fa3', '#ffd43b', '#4fd8ff', '#5cc46b', '#ff8a1f'][i], (-0.08, 0.06)[i % 2], back((u - 0.4 - i*0.12)/0.25, 1.9))
    label(T.c, 'SYNDROME', 540, 540, 100, '#ffffff', 0.02, back((u - 1.1)/0.3, 1.5))

def sh_name(K, T, t, u):
    T.cx, T.cy, T.z = K.NOVA_X - 30, 1110, 1.9 + 0.04*u
    K.world(T, t, False)
    K.nova(T, t, **pose('smug', 'finger_up', look=(-0.3, -0.4)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    achoo_letters(T, t, u)

def sh_eyes_nose(K, T, t, u):
    """Kiko close-up: points at his eyes, then his nose: EYES? NOSE?!"""
    T.cx, T.cy, T.z = K.KIKO_X + 30, 1090, 2.0 + 0.05*u
    outdoors(T, t, -1500)
    K.kiko(T, t, **pose('confused', 'finger_up', look=(0.2, -0.5), lid=0.3))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'EYES...', 330, 330, 130, '#ffd43b', -0.05, back((u - 0.1)/0.25, 1.6))
    label(T.c, 'NOT NOSE?!', 680, 500, 130, '#4fd8ff', 0.05, back((u - 1.0)/0.25, 1.6))

def face_diagram(T, t, u, fire=True):
    """big front-view face: eyes, nose, brain; the yellow EYE NERVE runs from the eye up to the brain, the blue NOSE NERVE
    runs right beside it down to the nose. A light pulse runs up the yellow wire, sparks jump, a pulse runs down the blue."""
    T.shape(ellipse_pts(540, 1000, 400, 470), '#ffd9b8', shadow='#f0b98f', shade_dir=(1, 0.3), shade_w=0.2, lw=9)
    T.shape(ellipse_pts(540, 700, 290, 170), '#ffb3c7', shadow='#ef8fac', lw=7, alpha=0.85)         # brain
    for i in range(4):
        T.stroke([(380 + i*80, 610), (410 + i*80, 680), (380 + i*80, 760)], lw=5, col='#ef8fac')
    for ex in (390, 690):
        T.shape(ellipse_pts(ex, 1000, 80, 56), '#ffffff', lw=7)
        T.dot(ex + 10, 1000, 26, '#3a8fd8'); T.dot(ex + 12, 1000, 13, '#1d1420')
    nose = [(540, 990), (500, 1150), (580, 1150)]
    T.shape(nose, '#f7b994', lw=7)
    # wires
    eye_w = [(690, 950), (660, 860), (600, 790), (560, 720)]
    nose_w = [(590, 720), (630, 800), (650, 900), (610, 1020), (560, 1130)]
    T.stroke(eye_w, lw=20, col=EYE_N)
    T.stroke(nose_w, lw=20, col=NOSE_N)
    def along(pts, f):
        f = clamp(f); segs = len(pts) - 1; j = min(int(f*segs), segs - 1); g = f*segs - j
        return (pts[j][0] + (pts[j + 1][0] - pts[j][0])*g, pts[j][1] + (pts[j + 1][1] - pts[j][1])*g)
    if not fire: return 0
    # light beams into the eye
    lk = ease(u/0.3)
    for i in range(3):
        T.stroke([(1080, 820 + i*40), (1080 - 300*lk, 900 + i*40*(1 - lk) + 60*lk)], lw=12, col='#fff3a0', alpha=0.9)
    p1 = (u - 0.3)/1.3
    if 0 < p1 < 1.05:
        x, y = along(eye_w, p1); T.glow(x, y, 60, '#fff6a0'); T.dot(x, y, 22, '#ffffff')
    sp = u - 1.6
    if 0 < sp < 1.4:
        for i in range(6):
            a = i*1.05 + t*20
            T.stroke([(600, 800), (600 + 50*math.cos(a), 800 + 50*math.sin(a))], lw=6, col='#ffffff')
    p2 = (u - 2.2)/1.4
    if 0 < p2 < 1.05:
        x, y = along(nose_w, p2); T.glow(x, y, 60, '#bff4ff'); T.dot(x, y, 22, '#ffffff')
    return u > 3.7

def sh_nerves(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.012*u
    board(T, t, '#1f2a4a', '#2c3a63')
    sneeze = face_diagram(T, t, u)
    if sneeze:
        spray(T, t, 540, 1250, 1, ease((u - 3.7)/0.25), 1.0)
        spray(T, t, 540, 1250, -1, ease((u - 3.7)/0.25), 1.0)
    label(T.c, 'EYE NERVE', 880, 1450, 70, EYE_N, -0.03, back((u - 0.4)/0.3, 1.5), FONT, 10)
    label(T.c, 'NOSE NERVE', 230, 1450, 70, NOSE_N, 0.03, back((u - 2.1)/0.3, 1.5), FONT, 10)
    label(T.c, 'CROSSED WIRES?', 540, 300, 104, '#ffffff', -0.03, back((u - 1.6)/0.3, 1.5))
    label(T.c, 'ACHOO!', 540, 1330, 120, '#ffd43b', 0.05, back((u - 3.75)/0.25, 1.8))
    flash_white(T.c, u, 3.7, 0.15, 0.45)

def sh_family(K, T, t, u):
    """Kiko and Nova step out into the sun together and both sneeze: RUNS IN FAMILIES"""
    T.cx, T.cy, T.z = 540, 1000, 1.0
    outdoors(T, t, -600)
    sun(T, t, 900, 820, 85)
    sn = u > 0.9
    if sn:
        K.kiko(T, t, **SNEEZE(x=300, y=1640, s=0.92, face=1, headtilt=0.15, jit=jitter(t, 7)))
        K.nova(T, t, **SNEEZE(x=780, y=1640, s=0.92, face=-1, headtilt=-0.15, jit=jitter(t + 0.3, 7)))
        spray(T, t, 440, 1640 - 430*0.92, 1, ease((u - 0.9)/0.25), 0.8)
        spray(T, t, 640, 1640 - 470*0.92, -1, ease((u - 1.0)/0.25), 0.8)
    else:
        K.kiko(T, t, **pose('worried', 'rest', x=300, y=1640, s=0.92, face=1, lid=0.6, o=0.4))
        K.nova(T, t, **pose('worried', 'rest', x=780, y=1640, s=0.92, face=-1, lid=0.6))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'RUNS IN', 540, 300, 110, '#ffffff', -0.03, back((u - 0.9)/0.3, 1.5))
    label(T.c, 'FAMILIES!', 540, 450, 130, '#ffd43b', 0.03, back((u - 1.2)/0.3, 1.5))
    flash_white(T.c, u, 0.85, 0.15, 0.5)

def shots(K):
    K.punch(0.0, 'SUN SNEEZE?!', sub='UP TO 1 IN 3 PEOPLE!', hero=sun_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t_door = 1.3
    K.custom(t_door, sh_door, sfx='swoop')
    K.custom(K.L(1), sh_three, sfx='pop')
    K.custom(K.L(2), sh_name, sfx='pop')
    K.sfx += [(K.L(2) + 0.4 + i*0.12, 'blip', 0.14) for i in range(5)]
    K.custom(K.L(3), sh_eyes_nose, sfx='swoop')
    t_nerv = K.at(4, 0.3)
    K.custom(K.L(4), lambda K_, T, t, u: (board(T, t, '#1f2a4a', '#2c3a63'), face_diagram(T, t, u, fire=False),
                                            label(T.c, 'TWO NERVES', 540, 300, 110, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))), sfx='pop')
    K.custom(t_nerv, sh_nerves, sfx='swoop')
    K.sfx += [(t_nerv + 1.6, 'tick', 0.2), (t_nerv + 1.75, 'tick', 0.2), (t_nerv + 1.9, 'tick', 0.2)]
    K.verdict(K.at(1, 0.62), 'TRUE!', col='#34d27b', sub='UP TO 1 IN 3 PEOPLE')
    t_fam = K.L(5)
    K.custom(t_fam, sh_family, sfx='swoop')
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(6)
    K.punch(t_end, 'SUN SNEEZE?!', sub='UP TO 1 IN 3 PEOPLE!', hero=sun_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 300, 1350, 'TEAM ACHOO', '#ff8a1f', back((u - 0.6)/0.3, 1.6))
        poll_chip(T.c, 300, 1490, 'TEAM NOPE', '#3a8fd8', back((u - 1.1)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.6, 'pop', 0.22), (t_end + 1.1, 'pop', 0.22)]
    sz = sneeze_sfx()
    EXTRA_SFX[:] = [(t_door + 0.78, sz, 0.45), (K.L(1) + 1.03, sz, 0.3), (t_nerv + 3.33, sz, 0.4), (t_fam + 0.53, sz, 0.45)]

def thumbnail(c, K):
    """'SUN = SNEEZE?!' + blazing sun + Kiko mid-sneeze (exactly what the video shows) + '1 IN 3' sticker"""
    burst(c, W, H, 540, 1150, '#fff0a8', '#c25a00', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    sun(T, 0.3, 260, 1000, 200)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=700, y=1930, s=1.1, face=1))
    spray(T, 0.3, 800, 1930 - 430*1.1, 1, 0.6, 1.0)
    big_text(c, 'THE SUN', 540, 240, 160, hl=0, hl_col='#ffb020', max_w=1010)
    big_text(c, 'MAKES YOU SNEEZE?!', 540, 410, 110, max_w=1010)
    emoji_burst(c, 820, 700, 120, '1 IN 3!', '#ff4fa3', 0.12)
