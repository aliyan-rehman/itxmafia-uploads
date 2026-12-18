# SPINE: two icicles grow side by side and only the one with a pinch of salt turns wavy, so real roof icicles (salty water) wear
# ripples about 1 cm apart, so the last question (why?) is still an open mystery that loops back to the wavy icicle.
"""EP71 - Why Do Icicles Have RIPPLES? (Short, FORMATS.md WHY, winter physics)
Mandatory K.punch frame 0 ('WAVY ICE?!' / 'LOOK CLOSER!' + giant rippled icicle) and a seamless loop (loop=True).
Topic family: ICE / CRYSTAL GROWTH (winter physics). Yesterday: big numbers (count to a billion) and an animal (green polar bear);
today SHORT-A: geology (deepest hole).
Experiment (one variable): HONEST UNSOLVED ENDING - the payoff is 'scientists still don't know exactly why', used as the share trigger,
after a side-by-side lab race (pure vs a pinch of salt).
Gate score: curiosity 4, relatable 4, visual 5, fact certainty 4, freshness 5 = 22/25.
Facts (checked 2026-12-18):
- Natural icicles often have ripples around their circumference; the ripple wavelength is close to 1 cm (about 0.4 in) and
  remarkably universal (Chen & Morris 2013, New Journal of Physics 15:103012 / arXiv 1301.4734; AIP Inside Science 2013).
- University of Toronto lab: icicles grown in a refrigerated box on a support rotating once every 4 minutes, fed by a dripping
  nozzle; icicles from pure (distilled) water do not grow ripples ('are smooth' - AIP), water with a little dissolved salt does;
  even very small levels of impurity (about 20 mg per litre) trigger them (arXiv 1301.4734; U of T news 2022).
- Roof runoff / melted natural icicle water carried small amounts of ions (Na, Cl, Ca) and 'typically produced ripply icicles' (arXiv).
- Ladan, Morris et al. 2022, Physical Review E: impurities trapped inside rippled icicles form chevron patterns; the findings
  'do not resolve the mechanism' - Morris: 'so far unexplained' (U of T news Dec 2022, phys.org).
Not used: ripples creeping upward (only mm per hour), exact salt numbers."""
import math
import cairo
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait. Why is this icicle wavy?", cap="Wait... why is this icicle WAVY?!", gap=0.3),
    dict(who=N, text="Look closer! Outdoor icicles often have ripples, about one centimeter apart. That's less than half an inch!",
         cap="Look closer! Outdoor icicles often have RIPPLES, about 1 cm apart. That's less than HALF an inch!", gap=0.2),
    dict(who=K_, text="Can we grow our own?", cap="Can we GROW our own?", gap=0.15),
    dict(who=N, text="Scientists in Toronto did! Pure water grew smooth icicles.",
         cap="Scientists in Toronto did! PURE water grew SMOOTH icicles.", gap=0.15),
    dict(who=N, text="But add a tiny pinch of salt, and ripples appear!", cap="But add a tiny pinch of SALT, and RIPPLES appear!", gap=0.2),
    dict(who=N, text="Water running off a roof carries tiny bits of salt. So real icicles go wavy!",
         cap="Water running off a roof carries tiny bits of SALT. So real icicles go WAVY!", gap=0.15),
    dict(who=K_, text="But why does salt make ripples?", cap="But WHY does salt make ripples?", gap=0.12),
    dict(who=N, text="Nobody knows for sure. It's still a mystery!", cap="Nobody knows for sure. It's still a MYSTERY!", gap=0.35),
    dict(who=N, text="So, smooth icicle, or wavy icicle?", cap="So... SMOOTH icicle or WAVY icicle?", gap=1.0),
]
META = dict(
    id='ep71_icicle_ripples', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="Why Do Icicles Have RIPPLES? \U0001F300 #Swirlverse",
    description=("Why are icicles wavy? \U0001F9CA Look closely at an icicle outside: it often has little ripples about 1 cm (0.4 in) apart!\n"
                 "• Scientists at the University of Toronto grew icicles in a spinning, freezing lab box\n"
                 "• Icicles made from pure water grew smooth\n"
                 "• Add a tiny pinch of salt and ripples appear, about 1 cm apart, whatever the size\n"
                 "• Water running off a roof carries tiny bits of salt and minerals, so real icicles often go wavy\n"
                 "• Why salt makes the ripples is still not fully explained!\n"
                 "Smooth icicle or wavy icicle? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: Chen & Morris 2013, New Journal of Physics ('On the origin and evolution of icicle ripples'); "
                 "AIP Inside Science 2013; Ladan et al. 2022, Physical Review E; University of Toronto News 2022.\n\n"
                 "#shorts #science #icicles #winter #physics #swirlverse"),
    tags=['why do icicles have ripples', 'icicle ripples', 'why are icicles wavy', 'icicles', 'how do icicles form', 'icicle science',
          'winter science', 'ice science', 'salt and ice', 'physics shorts', 'science facts', 'fun facts', 'science shorts', 'swirlverse'],
    topic="why icicles have ripples / icicle ripples (wavelength ~1 cm universal - Chen & Morris 2013 NJP, AIP Inside Science; pure-water icicles smooth, a little dissolved salt makes ripples - U of Toronto 2013/2022, arXiv 1301.4734; roof runoff makes ripply icicles - arXiv; mechanism still unexplained - Ladan et al. 2022 PRE, U of T news)",
    category='winter physics / ice crystal growth',
    hook="K.punch 'WAVY ICE?!' / 'LOOK CLOSER!' + giant rippled icicle + magnifier at frame 0 -> snowy roof at dusk, zoom onto one icicle with a 1 cm ruler -> lab box: two nozzles, PURE grows smooth, +SALT grows ripples (hours clock) -> roof melt with salt specks turns a whole row wavy -> Kiko + salt shaker WHY?! -> board: STILL A MYSTERY + chevrons inside -> punch frame rebuilt with SMOOTH / WAVY chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE = '#ffd43b', '#ff3d4f', '#7fd8ff'
ICE_F, ICE_S = '#cdeeff', '#8ccbf0'

# ------------------------------------------------------------------ the icicle (tapered, optional ripples of fixed wavelength)
def icicle(T, x, y0, L, w, amp=0.0, wave=40.0, ph=0.0, drip=None, alpha=0.92, glint=True):
    """hangs from (x, y0), length L, top width w; amp = ripple bulge as a fraction of the local radius"""
    if L < 8: return
    n = max(24, int(L/5)); R, Lp = [], []
    for i in range(n + 1):
        s = i/n; y = y0 + L*s
        hw = (w/2)*(1 - s)**0.85
        rip = amp*hw*math.sin(2*math.pi*(y - y0)/wave + ph) if s < 0.97 else 0
        R.append((x + hw + rip, y)); Lp.append((x - hw - rip*0.9, y))
    T.shape(Lp + R[::-1], ICE_F, shadow=ICE_S, shade_dir=(1, 0.2), shade_w=0.35, lw=8, alpha=alpha, amp=0.8)
    if amp > 0.02:                                                 # ring lines at the bulges
        k = 0
        while True:
            y = y0 + wave*(0.25 + k) - ph*wave/(2*math.pi); k += 1
            if y > y0 + L*0.9: break
            if y < y0 + 6: continue
            s = (y - y0)/L; hw = (w/2)*(1 - s)**0.85*(1 + amp)
            T.stroke([(x - hw*0.85, y - 3), (x, y + hw*0.18), (x + hw*0.85, y - 3)], lw=6, col='#6fb2e0', alpha=min(1.0, amp*6))
    if glint:
        T.stroke([(x - w*0.22, y0 + 18), (x - w*0.12*0.7, y0 + L*0.55)], lw=max(5, w*0.07), col='#ffffff', alpha=0.85)
    if drip is not None and 0 <= drip < 1:                         # one falling drop
        dy = y0 + L + 10 + 320*drip**2
        T.shape(ellipse_pts(x, dy, 9, 13, 14), '#bfe9ff', lw=4)

def ruler(c, x, y0, y1, step, col='#ffd43b'):
    c.set_source_rgba(1, 0.83, 0.23, 0.95); c.rectangle(x - 24, y0, 48, y1 - y0); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()
    y = y0
    while y <= y1 + 1:
        c.move_to(x - 24, y); c.line_to(x + 8, y); c.set_line_width(6); c.stroke(); y += step
        mid = y - step/2
        if mid < y1: c.move_to(x - 24, mid); c.line_to(x - 6, mid); c.set_line_width(4); c.stroke()

def grad(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def snowfall(c, t, n=40, seed=3, a=0.9):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, vv, rr = rng.uniform(-40, 1120), rng.uniform(90, 200), rng.uniform(5, 11)
        c.arc(x0 + 30*math.sin(t*1.3 + i), (rng.uniform(0, 1920) + vv*t) % 1960 - 20, rr, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

def roof(T, t, y=520):
    """dusk winter house front: wall, window glow, roof edge with snow (icicles hang from y)"""
    c = T.c; grad(c, '#24306f', '#7a86c8')
    T.dot(880, 200, 60, '#fff3c4'); T.dot(905, 185, 52, mixc('#24306f', '#3a4a8f', 0.5))
    for i, (sx, sy) in enumerate(((120, 130), (330, 80), (560, 170), (720, 90), (1010, 330), (240, 300))):
        T.shape(star(sx, sy, 14, 5, 4, 0.3), '#ffffff', lw=0, line=False, alpha=0.6 + 0.4*math.sin(t*3 + i))
    T.shape(rect(-100, y, 1300, 1500), '#d9875f', shadow='#b86a48', shade_dir=(0, 1), shade_w=0.08, lw=9)
    for k in range(12): T.stroke([(-100, y + 120 + 110*k), (1200, y + 120 + 110*k)], lw=4, col='#b86a48')
    T.shape(rect(330, 1040, 420, 330), '#ffe38a', shadow='#ffc94d', shade_dir=(0, 1), lw=9)
    T.stroke([(540, 1040), (540, 1370)], lw=12); T.stroke([(330, 1205), (750, 1205)], lw=12)
    T.shape([(-120, y - 230), (1200, y - 230), (1200, y), (-120, y)], '#5b4a7a', shadow='#45385e', shade_dir=(0, 1), lw=9)
    T.shape([(-120, y - 300), (1200, y - 300), (1200, y - 200), (1100, y - 185), (900, y - 205), (650, y - 180), (400, y - 205), (150, y - 182), (-120, y - 200)],
            '#ffffff', shadow='#d5e6f7', shade_dir=(0, 1), shade_w=0.25, lw=9)
    T.shape(rect(-120, y - 18, 1320, 36), '#3e3252', lw=8)
    T.shape(rect(-120, 1700, 1320, 400), '#ffffff', shadow='#d5e6f7', shade_dir=(0, -1), shade_w=0.05, lw=9)

def magnifier(T, x, y, r, k=1.0):
    if k <= 0.01: return
    r *= k
    T.stroke([(x + r*0.7, y + r*0.7), (x + r*1.6, y + r*1.6)], lw=40*k, col='#7a4a2a')
    T.shape(ellipse_pts(x, y, r, r, 48), '#ffffff', lw=14, alpha=0.18)
    T.stroke(ellipse_pts(x, y, r, r, 48) + [ellipse_pts(x, y, r, r, 48)[0]], lw=22*k, col='#2b2735')

def shaker(T, x, y, s=1.0, tilt=0.0):
    cr, sr = math.cos(tilt), math.sin(tilt)
    def Q(p): return [(x + s*(a*cr - b*sr), y + s*(a*sr + b*cr)) for a, b in p]
    T.shape(Q([(-55, -90), (55, -90), (62, 110), (-62, 110)]), '#ffffff', shadow='#cfd9e8', shade_dir=(1, 0), lw=8)
    T.shape(Q([(-60, -150), (60, -150), (55, -90), (-55, -90)]), '#b8c3d6', shadow='#8f9bb2', lw=8)
    for dx in (-25, 0, 25): T.dot(*Q([(dx, -150)])[0], 7*s, '#2b2735')
    label(T.c, 'S', *Q([(0, 20)])[0], 70*s, '#5a6b88', -tilt*0, 1.0)

def lab(T, t):
    c = T.c; grad(c, '#cfefff', '#9fd2f2')
    for k in range(9): T.stroke([(-50, 200 + 220*k), (1150, 200 + 220*k)], lw=3, col='#b8e1f7')
    T.shape(rect(60, 560, 960, 1080), '#eaf7ff', shadow='#c3e3f7', shade_dir=(1, 0.3), shade_w=0.06, lw=10, alpha=0.55)
    T.shape(rect(60, 560, 960, 90), '#5d6b8a', shadow='#46526d', shade_dir=(0, 1), lw=9)
    T.stroke([(540, 650), (540, 1630)], lw=8, col='#9fc3de')
    for x in (300, 780):
        T.shape([(x - 22, 650), (x + 22, 650), (x + 14, 715), (x - 14, 715)], '#8d99b4', lw=7)
    for i in range(3): T.dot(140 + 50*i, 605, 12, ('#ff6b6b', '#ffd43b', '#6bff9b')[i])
    label(c, 'FREEZER', 860, 605, 52, '#bff0ff', 0, 1.0)

def spin_arrow(T, x, y, t):
    pts = [(x + 70*math.cos(a), y + 18*math.sin(a)) for a in np.linspace(0.3 + t*1.6, 0.3 + t*1.6 + 4.4, 24)]
    T.stroke(pts, lw=7, col='#ff4fa3')

def chevrons(T, x, y0, L, w, t, k=1.0):
    for i in range(7):
        y = y0 + 90 + i*L/9; hw = (w/2)*(1 - (y - y0)/L)**0.85*0.7
        if hw < 8: continue
        T.stroke([(x - hw, y - hw*0.6), (x, y), (x + hw, y - hw*0.6)], lw=6, col='#c9a46a', alpha=0.8*k)

# ------------------------------------------------------------------ shots
def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z

ROW = [(70, 420, 70), (230, 640, 96), (420, 520, 84), (640, 780, 150), (860, 470, 80), (1020, 600, 92)]
def sh_roof(K, T, t, u):
    v = t - K.S(1); q = ease((v - 0.8)/1.6)
    T.cx, T.cy, T.z = 540 + 100*q, 960 + 40*q, 1.0 + 1.0*q
    roof(T, t)
    for i, (x, L, w) in enumerate(ROW): icicle(T, x, 520, L, w, 0.24 if i == 3 else 0.16, 40.0, ph=0.0 if i == 3 else i, drip=((t*0.45 + i*0.37) % 1) if i % 2 else None)
    home(T); c = T.c
    snowfall(c, t, 30, 5)
    if v < 1.2: label(c, 'LOOK CLOSER!', 540, 300, 140, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    else:
        mx = 640 + 120*0; k = back((v - 2.4)/0.3, 1.5)
        if k > 0.01:
            ruler(c, 760, 1000 - 80*0.25, 1480, 80, GOLD_)
            label(c, '1 CM APART', 760, 880, 80, GOLD_, -0.04, k)
            label(c, '= 0.4 INCH', 760, 1560, 70, '#ffffff', 0.03, back((v - 3.4)/0.3, 1.5))
        label(c, 'RIPPLES!', 400, 300, 170, ICE, -0.03, back((v - 1.2)/0.22, 1.8))

T_SALT = [0.0]
def sh_lab(K, T, t, u):
    home(T); lab(T, t); c = T.c
    g0 = K.S(3); gl = ease((t - g0)/2.6)                           # pure grows during line 3
    gr = ease((t - T_SALT[0])/1.7)                                 # salty one grows after the pinch
    for x in (300, 780): spin_arrow(T, x, 690, t)
    icicle(T, 300, 715, 40 + 760*gl, 150, 0.0, drip=((t*0.9) % 1) if gl > 0 else None)
    icicle(T, 780, 715, 40 + 760*gr, 150, 0.22*ease((t - T_SALT[0] - 0.2)/1.3), wave=58, drip=((t*0.9 + 0.5) % 1) if gr > 0 else None)
    if t >= g0 - 0.1:
        label(c, 'PURE WATER', 300, 470, 70, '#ffffff', -0.02, back((t - g0 + 0.1)/0.25, 1.5))
        if gl > 0.95: label(c, 'SMOOTH', 300, 1560, 84, ICE, 0.03, back((t - g0 - 2.6)/0.22, 1.7))
    if t >= T_SALT[0] - 0.5:
        label(c, '+ PINCH OF SALT', 780, 470, 62, GOLD_, 0.02, back((t - T_SALT[0] + 0.5)/0.25, 1.5))
        st = t - T_SALT[0]
        if st < 1.2:
            shaker(T, 930, 620 + 30*ease(st/0.3), 0.7, -2.2)
            for i in range(10):
                a = (st*2 + i*0.1) % 1; T.dot(820 + 20*math.sin(i*2.3) - 40*a, 650 + 120*a, 7, '#ffffff')
        if gr > 0.6: label(c, 'RIPPLES!', 780, 1560, 96, GOLD_, -0.03, back((t - T_SALT[0] - 1.3)/0.22, 1.8))
    hrs = int(clamp((t - g0)/max(0.5, K.E(4) - g0))*12)
    if t >= g0: label(c, f'{hrs} HOURS', 540, 300, 110, '#ffffff', -0.02, 1.0)
    else:
        label(c, 'ICICLE LAB', 540, 300, 140, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
        K.kiko(T, t, **pose('excited', 'arms_up', x=540, y=1760, s=0.62, look=(0, -0.6)))

def sh_rain(K, T, t, u):
    home(T, 1.0); roof(T, t); c = T.c; v = t - K.S(5)
    a = ease((v - 1.2)/2.0)
    for i in range(16):                                            # meltwater with sparkly salt specks
        q = (t*0.7 + i*0.173) % 1; x = ROW[i % 6][0] + 18*math.sin(i)
        y = 240 + 300*q
        T.shape(ellipse_pts(x, y, 10, 14, 12), '#bfe9ff', lw=4)
        T.dot(x + 4, y + 2, 5, GOLD_)
    for i, (x, L, w) in enumerate(ROW): icicle(T, x, 520, L*(0.75 + 0.25*a), w, 0.16*a, ph=i, drip=((t*0.45 + i*0.37) % 1) if i % 2 else None)
    label(c, 'TINY BITS OF SALT', 540, 140, 92, GOLD_, -0.02, back((u + 0.02)/0.22, 1.6))
    if a > 0.5: label(c, 'WAVY!', 540, 1530, 170, ICE, 0.03, back((v - 2.2)/0.22, 1.8))

def sh_why(K, T, t, u):
    home(T); c = T.c; burst(c, W, H, 540, 1000, '#59c8ff', '#23308f', spin=t*0.1)
    icicle(T, 260, -20, 1150, 230, 0.18, wave=62)
    shaker(T, 820, 820, 1.1, 0.35*math.sin(t*9))
    K.kiko(T, t, **pose('confused', 'shrug', x=700, y=1760, s=0.82, look=(-0.5, -0.5)))
    label(c, 'WHY?!', 660, 330, 230, GOLD_, -0.04, back((u + 0.02)/0.22, 1.9))

def sh_mystery(K, T, t, u):
    home(T); board(T, t); c = T.c; v = t - K.S(7)
    icicle(T, 330, 520, 980, 260, 0.18, wave=62, alpha=0.75)
    chevrons(T, 330, 520, 980, 260, t, clamp(v/0.6))
    for i in range(5):
        a = t*0.9 + i*1.26; x, y = 330 + 300*math.cos(a), 930 + 360*math.sin(a)
        label(c, '?', x, y, 110, ('#ff4fa3', '#4fd8ff', '#ffd43b', '#8cf25c', '#ffffff')[i], 0.2*math.sin(t + i), 1.0)
    K.nova(T, t, **pose('excited', 'finger_up', x=820, y=1760, s=0.7, look=(-0.7, -0.4)))
    label(c, 'STILL A', 540, 230, 120, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    label(c, 'MYSTERY!', 540, 380, 170, '#ff4fa3', 0.02, back((u - 0.12)/0.22, 1.8))

PUNCH_BG = ('#7fd8ff', '#1a2a6e')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    icicle(T, 300, 560, 1180, 300, 0.17, wave=70, alpha=0.95)
    magnifier(T, 300, 980, 190, 1.0)

def shots(K):
    P = dict(sub='LOOK CLOSER!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_SALT[0] = K.at(4, 0.18)
    K.punch(0.0, 'WAVY ICE?!', **P)
    K.custom(K.L(1), sh_roof, sfx='swoop')
    K.custom(K.L(2), sh_lab, sfx='swoop')
    K.custom(K.L(5), sh_rain, sfx='swoop')
    K.custom(K.L(6), sh_why, sfx='boing')
    K.custom(K.L(7), sh_mystery, sfx='whistle_down')
    K.sfx += [(K.S(1) + 2.4, 'pop2', 0.28), (K.S(3), 'chime', 0.2), (K.S(3) + 2.6, 'pop2', 0.28), (T_SALT[0] + 1.6, 'chime4', 0.24),
              (K.S(5) + 2.2, 'pop2', 0.28)]
    K.sfx += [(T_SALT[0] + 0.1*j, 'tick', 0.25) for j in range(6)] + [(K.S(3) + 0.6*j, 'bloop', 0.14) for j in range(8)]
    t_end = K.L(8); K.punch(t_end, 'WAVY ICE?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1140)
        poll_chip(T.c, 300, 620, 'SMOOTH', '#3a8fd8', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 780, 620, 'WAVY', '#ff4fa3', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]
    EXTRA_SFX[:] = [(K.S(5) - 0.1, S.pour(1.4), 0.12)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#7fd8ff', '#1a2a6e', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    icicle(T, 250, 820, 1000, 230, 0.0, alpha=0.95)
    icicle(T, 610, 820, 1000, 230, 0.2, wave=66, alpha=0.95)
    label(c, 'PURE', 250, 760, 80, '#ffffff', -0.03, 1.0); label(c, '+SALT', 610, 760, 80, GOLD_, 0.03, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=900, y=1980, s=0.8))
    big_text(c, 'SALT DID', 540, 250, 170, max_w=1000)
    big_text(c, 'THIS?!', 540, 450, 220, hl=0, hl_col=ICE, max_w=1010)
    arrow(c, 860, 1080, 700, 1150)
