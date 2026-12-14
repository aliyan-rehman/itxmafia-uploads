# SPINE: the temperature in a northern forest drops to -60°C, so the fir's needles shut in their water under wax, its
# cells fill with sugar and push their water out, and the ice grows between the cells instead of inside: the tree lives.
"""EP60 - How do Christmas trees survive -60°C? (Short, WHY format)
Format: WHY (seasonal nature mystery). Mandatory K.punch frame-0 hook ('TREE VS −60°C?!' + 'HOW IS IT ALIVE?!' + a
snow-capped fir next to a thermometer at -60°C + a shocked Kiko, all visible at 0.0 s) and a seamless loop. No portal.
Topic family: PLANTS (first plant/tree Short on the channel). Yesterday's Shorts were human body (sun sneeze) and winter
chemistry (salt + ice); today's SHORT-A was space / light. December: Christmas trees are in every US home (our biggest
audience), so the question is seasonal and relatable.
Experiment (one variable): FIRST PLANT TOPIC FAMILY (with the seasonal 'Christmas trees' words in the title). Compare
views at 48 h, % viewed and likes/views with the animal and body WHY Shorts.
Gate score: curiosity 4 (a living thing that survives -60°C), relatable 5 (Christmas trees, snowy evergreens), visual 4
(wax shield on a needle, starch -> sugar, ice growing between cells, a twig dipped in liquid nitrogen), fact certainty
4 (Frontiers review + USDA FS record, Nature 1960, Let's Talk Science, Penn State Extension, Virginia DOF, HowStuffWorks,
MPR), freshness 4 (the classic 'why evergreens stay green' is common; the -60°C / liquid-nitrogen survival angle is
rare in Shorts) = 21/25.
Facts (checked, 2+ sources each):
- Boreal evergreens (pine, spruce, fir) stand above the snow all winter; extreme-cold-tolerant woody plants 'survive
  prolonged exposure to temperatures below -40°C and minimum temperatures below -60°C' (Strimbeck et al. 2015,
  Frontiers in Plant Science, review; same abstract on USDA Forest Service Treesearch 49739). Siberian fir (Abies
  sibirica) needles survived below -80°C in lab freezing tests (same review, Table 1). We say 'minus sixty'.
- Spruce and fir are Christmas-tree kinds (common knowledge; Christmas trees are firs, spruces, pines).
- Needles: thin, small surface area and a thick waxy cuticle, so they lose little water (Let's Talk Science: 'thick,
  waxy cuticles', 'less surface area'; HowStuffWorks: 'A waxy coating on the needles also helps keep water from
  evaporating'; MPR News; Penn State Extension; Virginia DOF).
- Sugar as antifreeze: trees convert starch into sugars in their cells, lowering the freezing point (Virginia DOF:
  'converting starches into sugars within their cells'; Penn State Extension: sugar content 'lowers each cell's
  internal freezing point'; Let's Talk Science: sugary sap 'has a freezing point lower ... more difficult to freeze').
- Extracellular freezing: water moves out of living cells into the spaces between them, so ice forms between cells, not
  inside (Let's Talk Science: ice 'draws liquid water out of the tree's cells', nucleators sent 'in between cells';
  Penn State Extension: 'move water out of their living cells into their intercellular zones'; Virginia DOF; Sakai
  1960 Nature: 'extra-cellular freezing').
- Liquid nitrogen: 'many of these species can also survive immersion in liquid nitrogen at -196°C' (Strimbeck et al.
  2015 / USDA FS); Sakai 1960, Nature 185:393, 'Survival of the Twig of Woody Plants at −196° C' (after slow freezing
  to -30°C). Told as 'in lab tests, some twigs survived'.
- -60°C = -76°F; -196°C = -321°F (conversion).
Sources: Strimbeck et al. 2015 Frontiers in Plant Science (USDA Forest Service), Sakai 1960 Nature, Let's Talk Science,
Penn State Extension, Virginia Department of Forestry, HowStuffWorks, MPR News.
Safety/brands: no brands, no real people; the liquid-nitrogen dip is shown as a lab test with tongs and gloves."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How do Christmas trees survive a freezing winter?", cap="How do CHRISTMAS TREES survive the FREEZE?!", gap=1.4),
    dict(who=N, text="Wild firs and spruces in the far north live through minus sixty Celsius!",
         cap="Wild FIRS and SPRUCES in the far north live through −60°C (−76°F)!", gap=0.1),
    dict(who=N, text="Their needles are thin and coated in wax, so they hardly lose any water.",
         cap="Their needles are THIN and coated in WAX... so they hardly lose any WATER!", gap=0.1),
    dict(who=N, text="Inside, they turn starch into sugar. Sugary water is much harder to freeze.",
         cap="Inside, they turn STARCH into SUGAR. Sugary water is much HARDER to freeze!", gap=0.1),
    dict(who=N, text="Then they push water out of their cells, so the ice grows between the cells, not inside them!",
         cap="Then they push WATER out of their cells... so ICE grows BETWEEN the cells, not inside!", gap=0.1),
    dict(who=K_, text="How cold can they go?", cap="How COLD can they go?!", gap=0.08),
    dict(who=N, text="In lab tests, some twigs even survived liquid nitrogen. Minus one hundred ninety-six!",
         cap="In LAB tests, some twigs even survived LIQUID NITROGEN: −196°C!", gap=0.1),
    dict(who=K_, text="Pine tree or leafy tree? Comment below!", cap="PINE tree or LEAFY tree? Comment below!", gap=1.3),
]
META = dict(
    id='ep60_tree_freeze', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How Do Christmas Trees Survive −60°C? \U0001F300 #Swirlverse",
    description=("How do Christmas trees survive the freezing winter? Wild firs and spruces in the far north live through "
                 "about −60°C (−76°F)! \U0001F332❄️\n"
                 "Their thin needles are coated in wax, so they hardly lose water. Inside, the tree turns starch into "
                 "sugar, and sugary water is harder to freeze. Then water moves out of the living cells, so ice grows "
                 "BETWEEN the cells, not inside them. In lab tests, some winter twigs even survived liquid nitrogen at "
                 "−196°C!\n"
                 "Pine tree or leafy tree? Comment below \U0001F447\n\n"
                 "Sources: Strimbeck et al. 2015, Frontiers in Plant Science (USDA Forest Service), Sakai 1960 (Nature), "
                 "Let's Talk Science, Penn State Extension, Virginia Department of Forestry, HowStuffWorks.\n\n"
                 "#shorts #science #christmastree #nature #funfacts #swirlverse"),
    tags=['how do trees survive winter', 'christmas tree', 'evergreen trees', 'why do pine trees stay green',
          'trees in winter', 'how trees survive cold', 'plant science', 'winter science', 'nature facts',
          'science facts', 'science shorts', 'christmas science', 'why', 'swirlverse', 'animation'],
    topic="how do Christmas trees / boreal evergreens survive -60 C (survive below -40 C long and below -60 C minimum, many survive liquid nitrogen -196 C - Strimbeck et al. 2015 Frontiers / USDA FS; Sakai 1960 Nature twig at -196 C; thin waxy needles lose little water - Let's Talk Science, HowStuffWorks, MPR, PSU; starch -> sugar lowers freezing point - Virginia DOF, PSU, Let's Talk Science; water moves out of cells, ice forms between cells - Let's Talk Science, PSU, DOF, Sakai)",
    category='plants / trees in winter',
    hook="K.punch TREE VS −60°C?! + HOW IS IT ALIVE?! + snow-capped fir + thermometer at -60 + shocked Kiko at frame 0 -> snowy northern forest, Kiko shivering, snow falls -> thermometer push-in drops to -60°C / -76°F, firs stay green -> giant needle: water drops bounce off the WAX SHIELD -> cell board: starch chains break into sugar cubes, freezing-point dial drops -> cell grid: water flows out, ice crystals grow BETWEEN the cells, cells stay green -> Kiko close-up HOW COLD? -> lab: tongs dip a twig into a fogging liquid-nitrogen flask, -196°C, STILL ALIVE -> punch frame rebuilt with TEAM PINE / TEAM LEAFY chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []

FIR, FIR2, FIR_D = '#2fa35a', '#1f7a43', '#155c33'
SNOW, SNOW2 = '#ffffff', '#d5e9f5'
WATER = '#4fb6ff'
WAX = '#bff6ff'
SUGAR = '#fff1a8'
ICE, ICE2 = '#dff7ff', '#8fd3f0'
COLD = '#4fd8ff'

# ------------------------------------------------------------------ sound: wind + crystal tinkle
def wind_sfx(d=1.6):
    t = np.arange(int(d*S.SR))/S.SR
    n = S.filt(S.noise(d, 41), 'bandpass', [300, 1400])
    env = np.minimum(1, t/0.3)*np.minimum(1, (d - t)/0.5)*(0.7 + 0.3*np.sin(t*5))
    return S.norm(n*env, 0.6)

def tinkle_sfx(d=0.8):
    t = np.arange(int(d*S.SR))/S.SR
    x = np.zeros(len(t))
    for i, (f, st) in enumerate([(2637, 0.0), (3136, 0.12), (3520, 0.24), (4186, 0.36)]):
        p = int(st*S.SR); L = len(t) - p
        x[p:] += np.sin(2*np.pi*f*np.arange(L)/S.SR)*np.exp(-np.arange(L)/(0.12*S.SR))
    return S.norm(x, 0.5)

def fizz_sfx(d=1.2):
    t = np.arange(int(d*S.SR))/S.SR
    n = S.filt(S.noise(d, 43), 'highpass', 2500)
    return S.norm(n*np.minimum(1, t/0.05)*np.exp(-t*1.6), 0.6)

# ------------------------------------------------------------------ props
def fir(T, x, yb, h, snow=1.0, tint=0.0, seed=0):
    """a toon fir: brown trunk + 4 green tiers, each tier with a white snow cap"""
    w = h*0.62
    T.shape(rect(x - h*0.05, yb - h*0.12, h*0.1, h*0.14), '#7a4a2a', lw=6)
    col = mixc(FIR, '#2f7a6a', tint); sh = mixc(FIR2, '#245a55', tint)
    for i in range(4):
        tb = yb - h*0.1 - i*h*0.2; tw = w*(1 - i*0.2); th = h*0.36
        T.shape([(x - tw/2, tb), (x + tw/2, tb), (x, tb - th)], col, shadow=sh, shade_dir=(1, 0.3), shade_w=0.4, lw=7)
        if snow > 0:
            f = 0.42
            T.shape([(x - tw*f/2, tb - th*(1 - f)), (x + tw*f/2, tb - th*(1 - f)), (x, tb - th)], SNOW, lw=5,
                    alpha=snow)
            for j in range(3):
                bx = x - tw/2 + tw*(j + 0.5)/3
                T.shape(ellipse_pts(bx, tb, tw*0.12, h*0.02, 16), SNOW, lw=4, alpha=snow)

def thermo(T, x, y, h, level, col, k=1.0):
    if k <= 0.01: return
    T.shape(rect(x - 34, y - h, 68, h), '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y + 30, 62, 62), col, lw=8)
    T.flat(rect(x - 18, y - h*level, 36, h*level + 20), col)
    for i in range(6):
        T.stroke([(x + 34, y - h*i/6 - 10), (x + 60, y - h*i/6 - 10)], lw=5)

def snowfall(T, t, n=26, spd=1.0):
    for i in range(n):
        sx = (i*173 + t*30*(1 + i % 3)) % 1300 - 100
        sy = (i*311 + t*140*spd*(1 + i % 2)) % 1700 + 100
        T.dot(sx, sy, 6 + (i % 3)*3, '#ffffff')

def tree_hero(T, t, x, y, k):
    """punch hero: a big snow-capped fir with frost sparkles + a thermometer reading -60°C"""
    T.shape(ellipse_pts(380, 1330, 380*k, 60*k), SNOW, shadow=SNOW2, lw=6)
    fir(T, 380, 1330, 820*k, snow=1.0)
    for i in range(6):
        a = t*3 + i
        sx = 200 + (i*67) % 360; sy = 700 + (i*131) % 520
        r = 10 + 6*math.sin(a)
        T.stroke([(sx - r, sy), (sx + r, sy)], lw=5, col='#ffffff')
        T.stroke([(sx, sy - r), (sx, sy + r)], lw=5, col='#ffffff')
    thermo(T, 960, 1100, 400, 0.06, COLD)
    label(T.c, '−60°C', 770, 720, 84, COLD, 0.04, 1.0)

def north_bg(T, t, dark=0.0):
    sky = mixc('#8fcfff', '#16224f', dark)
    T.flat(rect(-1500, -1500, 4500, 4500), sky)
    T.shape([(-300, 1100), (250, 760), (700, 1100)], mixc('#cfe6f7', '#5a6a9a', dark), lw=6)    # far hills
    T.shape([(400, 1100), (900, 700), (1400, 1100)], mixc('#bcdcf2', '#4f5f90', dark), lw=6)
    T.shape(rect(-600, 1100, 2400, 1000), SNOW, lw=8)
    for i, (fx, fh) in enumerate([(-40, 420), (150, 520), (980, 460), (1120, 380), (60, 300)]):
        fir(T, fx, 1170 + (i % 2)*40, fh, snow=1.0, tint=0.3*dark)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#9fe8ff', '#123a6b')
PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.5, -0.3))

def sh_forest(K, T, t, u):
    """snowy northern forest: snow falls, Kiko shivers next to a big fir that stays green"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.02*u
    north_bg(T, t, dark=0.15)
    fir(T, 420, 1560, 900, snow=1.0)
    K.kiko(T, t, **pose('worried', 'hands_head', x=860, y=1700, s=0.85, face=-1, look=(-0.4, -0.3), jit=jitter(t, 4)))
    snowfall(T, t)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'BRRR!', 820, 1130, 90, COLD, 0.06, back((u - 0.3)/0.25, 1.6))
    label(T.c, 'STILL GREEN?!', 540, 330, 120, '#ffffff', -0.03, back((u - 0.9)/0.3, 1.6))

def sh_minus60(K, T, t, u):
    """push-in: thermometer plunges from 0 to -60°C as night falls on the forest; the firs stay green"""
    dk = ease(u/1.6)
    T.cx, T.cy, T.z = 560, 1000, 1.05 + 0.04*u
    north_bg(T, t, dark=0.75*dk)
    fir(T, 330, 1560, 860, snow=1.0, tint=0.2*dk)
    lv = 0.8 - 0.72*ease((u - 0.2)/1.8)
    thermo(T, 840, 1450, 700, lv, COLD)
    snowfall(T, t, spd=1.6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    deg = -60*ease((u - 0.2)/1.8)
    txt = '0°C' if deg > -0.5 else (f'{deg:.0f}°C'.replace('-', '−') if deg > -59.5 else '−60°C')
    label(T.c, txt, 540, 330, 190, '#ffffff', -0.03, 1.0 + 0.03*math.sin(u*6))
    label(T.c, '(−76°F)', 540, 500, 80, '#bfefff', 0, back((u - 2.0)/0.3, 1.5), FONT, 10)
    label(T.c, 'STILL ALIVE!', 540, 650, 100, '#5cff8a', 0.03, back((u - 2.4)/0.3, 1.6))

def needle(T, t, x, y, L, th, wax=1.0, drops_u=None):
    """a giant needle seen sideways, with a glossy wax coat; water drops inside bounce off the wax"""
    pts = ellipse_pts(x, y, L/2, th/2, 48)
    if wax > 0:
        T.shape(ellipse_pts(x, y, L/2 + 30*wax, th/2 + 30*wax, 48), WAX, lw=6, alpha=0.85*wax)
    T.shape(pts, FIR, shadow=FIR2, shade_dir=(0, 1), shade_w=0.35, lw=8)
    for i in range(4):
        sx = x - L*0.35 + i*L*0.23
        T.stroke([(sx, y - th*0.1), (sx + L*0.12, y - th*0.1)], lw=5, col='#7fe0a0', alpha=0.8)
    if wax > 0:
        T.stroke([(x - L*0.3, y - th/2 - 18), (x + L*0.1, y - th/2 - 24)], lw=10, col='#ffffff', alpha=0.9*wax)
    if drops_u is not None:
        for i in range(5):
            cyc = ((drops_u*0.9 + i*0.21) % 1.0)
            dx = x - L*0.35 + i*L*0.17
            dy = y - (th/2 + 24)*math.sin(cyc*math.pi)       # rise to the wax edge and fall back
            T.shape(ellipse_pts(dx, dy, 18, 24, 20), WATER, lw=4)

def sh_needle(K, T, t, u):
    """zoom on a needle: a glossy WAX coat appears; water drops rise to the edge and bounce back in"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.03*u
    board(T, t, '#14325a', '#1d416f')
    wk = ease((u - 0.4)/0.6)
    needle(T, t, 540, 1050, 900, 170, wax=wk, drops_u=u)
    hit = ((u*0.9) % 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'THIN NEEDLE', 540, 330, 110, '#5cff8a', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'WAX SHIELD!', 540, 1400, 110, WAX, 0.03, back((u - 0.6)/0.3, 1.6))
    label(T.c, 'WATER STAYS IN', 540, 1560, 72, '#ffffff', 0, back((u - 1.6)/0.3, 1.5), FONT, 10)

def cell_box(T, x, y, w, h, scale=1.0, col='#7fe0a0'):
    w *= scale; h *= scale
    T.shape(rect(x - w/2, y - h/2, w, h), col, shadow='#4fbf7a', shade_dir=(1, 0.5), shade_w=0.25, lw=7)
    T.shape(ellipse_pts(x + w*0.18, y - h*0.15, w*0.14, h*0.14, 20), '#3f9a60', lw=5)

def sh_sugar(K, T, t, u):
    """inside one cell: starch chains snap into loose sugar cubes; a freezing-point dial drops below 0"""
    T.cx, T.cy, T.z = 540, 980, 1.0 + 0.02*u
    board(T, t, '#1c2f4f', '#26406a')
    cell_box(T, 450, 1050, 760, 860)
    br = ease((u - 0.6)/1.2)
    rng = np.random.default_rng(4)
    for ch in range(3):
        cx0, cy0 = 130, 900 + ch*190
        for j in range(6):
            bx = cx0 + j*70; by = cy0
            if br > 0:
                a = rng.uniform(0, 6.28); r = 55*br*rng.uniform(0.4, 1.0)
                bx += r*math.cos(a + t*0.8); by += r*math.sin(a + t*0.8)
            if br < 0.5 and j < 5:
                T.stroke([(cx0 + j*70, cy0), (cx0 + (j + 1)*70, cy0)], lw=8, col='#c9a46a', alpha=1 - 2*br)
            if br < 0.5:
                T.shape(ellipse_pts(bx, by, 30, 30, 20), '#e8cf9a', lw=5)
            else:
                T.shape(rect(bx - 26, by - 26, 52, 52), SUGAR, shadow='#e9d27a', lw=5)
    fz = ease((u - 1.6)/1.0)
    thermo(T, 960, 1380, 560, 0.55 - 0.35*fz, COLD)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'STARCH', 540, 300, 104, '#e8cf9a', -0.03, back((u - 0.05)/0.3, 1.5) if br < 0.5 else 0)
    label(T.c, 'SUGAR!', 540, 300, 130, SUGAR, -0.03, back((u - 1.2)/0.3, 1.6) if br >= 0.5 else 0)
    label(T.c, 'NATURAL ANTIFREEZE', 540, 1570, 76, COLD, 0.02, back((u - 1.8)/0.3, 1.5))

def ice_star(T, x, y, r):
    if r < 3: return
    for a in range(3):
        ang = a*math.pi/3
        T.stroke([(x - r*math.cos(ang), y - r*math.sin(ang)), (x + r*math.cos(ang), y + r*math.sin(ang))], lw=7, col=ICE2)
    T.shape(ellipse_pts(x, y, r*0.35, r*0.35, 12), ICE, lw=4)

def sh_between(K, T, t, u):
    """cell grid: blue water drops flow out of every cell into the gaps; ice crystals grow BETWEEN the cells,
    the cells shrink a little but stay green and whole"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.02*u
    board(T, t, '#13284a', '#1c3866')
    out = ease((u - 0.3)/1.8)
    sc = 1.0 - 0.18*out
    xs, ys = [270, 540, 810], [760, 1030, 1300]
    for cx in xs:
        for cy in ys:
            cell_box(T, cx, cy, 230, 230, sc)
            for d in range(4):
                a = d*math.pi/2 + 0.6
                r = 30 + 120*((u*0.8 + d*0.25) % 1.0)
                if out > 0.02 and out < 0.98:
                    T.shape(ellipse_pts(cx + r*math.cos(a), cy + r*math.sin(a), 12, 16, 16), WATER, lw=3)
    for gx in [405, 675]:
        for gy in [895, 1165]:
            ice_star(T, gx, gy, 70*out)
    for gx in [405, 675]:
        for gy in [640, 1430]:
            ice_star(T, gx, gy, 45*out)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ICE GROWS OUTSIDE', 540, 330, 96, ICE, -0.03, back((u - 0.4)/0.3, 1.5))
    label(T.c, 'CELLS STAY SAFE!', 540, 1570, 100, '#5cff8a', 0.03, back((u - 2.0)/0.3, 1.6))

def sh_how_cold(K, T, t, u):
    T.cx, T.cy, T.z = K.KIKO_X + 30, 1090, 2.0 + 0.05*u
    north_bg(T, t, dark=0.2)
    K.kiko(T, t, **pose('excited', 'finger_up', look=(0.3, -0.5)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HOW COLD?!', 640, 380, 140, '#ffffff', 0.04, back((u - 0.1)/0.25, 1.6))

def sh_lab(K, T, t, u):
    """lab test: gloved tongs lower a little fir twig into a fogging flask of liquid nitrogen, -196°C; still alive"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.02*u
    board(T, t, '#1a1f3a', '#262c52')
    T.shape(rect(-200, 1500, 1500, 500), '#c9ced8', lw=8)                         # lab bench
    T.shape([(330, 1500), (750, 1500), (720, 1050), (360, 1050)], '#e8f6ff', shadow='#b9dbee', lw=8, alpha=0.9)
    T.shape(ellipse_pts(540, 1050, 180, 34, 32), '#bfe9ff', lw=6)
    T.shape(rect(360, 1150, 360, 340), '#d8f2ff', lw=0, line=False, alpha=0.6)    # the liquid
    for i in range(7):                                                            # fog
        fx = 400 + i*45 + 30*math.sin(t*2 + i); fy = 1000 - ((t*90 + i*60) % 300)
        T.shape(ellipse_pts(fx, fy, 60, 36, 20), '#ffffff', lw=0, line=False, alpha=0.85)
    dip = ease((u - 0.3)/0.8) - ease((u - 2.4)/0.6)
    ty = 620 + 520*dip
    T.stroke([(900, 300), (600, ty - 80)], lw=16, col='#8a8f9a')                   # tongs
    T.shape(ellipse_pts(930, 280, 70, 50, 20), '#3a8fd8', lw=6)                    # gloved hand
    T.stroke([(560, ty - 90), (560, ty + 110)], lw=10, col='#7a4a2a')              # twig
    for j in range(6):
        yy = ty - 60 + j*30
        T.stroke([(560, yy), (500, yy + 26)], lw=7, col=FIR)
        T.stroke([(560, yy), (620, yy + 26)], lw=7, col=FIR)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'LAB TEST', 300, 300, 80, '#ffd43b', -0.05, 1.0)
    label(T.c, '−196°C', 600, 470, 170, COLD, 0.03, back((u - 0.6)/0.3, 1.6))
    label(T.c, 'LIQUID NITROGEN', 600, 630, 70, '#ffffff', 0, back((u - 0.9)/0.3, 1.5), FONT, 10)
    label(T.c, 'SURVIVED!', 540, 1580, 120, '#5cff8a', -0.03, back((u - 2.7)/0.3, 1.6))

def shots(K):
    K.punch(0.0, 'TREE VS −60°C?!', sub='HOW IS IT ALIVE?!', hero=tree_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t_f = 1.3
    K.custom(t_f, sh_forest, sfx='swoop')
    K.custom(K.L(1), sh_minus60, sfx='swoop')
    K.custom(K.L(2), sh_needle, sfx='pop')
    K.custom(K.L(3), sh_sugar, sfx='swoop')
    K.custom(K.L(4), sh_between, sfx='swoop')
    K.custom(K.L(5), sh_how_cold, sfx='pop')
    t_lab = K.L(6)
    K.custom(t_lab, sh_lab, sfx='swoop')
    t_end = K.L(7)
    K.punch(t_end, 'TREE VS −60°C?!', sub='HOW IS IT ALIVE?!', hero=tree_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 270, 1380, 'TEAM PINE', '#2fa35a', back((u - 0.6)/0.3, 1.6))
        poll_chip(T.c, 270, 1520, 'TEAM LEAFY', '#ff8a1f', back((u - 1.1)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.6, 'pop', 0.22), (t_end + 1.1, 'pop', 0.22)]
    EXTRA_SFX[:] = [(t_f + 0.05, wind_sfx(), 0.3), (K.L(4) + 1.2, tinkle_sfx(), 0.3), (t_lab + 0.7, fizz_sfx(), 0.3),
                    (t_lab + 2.9, tinkle_sfx(), 0.25)]

def thumbnail(c, K):
    """'TREE VS −60°C' + snowy fir + thermometer (what the video shows) + shocked Kiko + 'STILL ALIVE?!' sticker"""
    burst(c, W, H, 540, 1150, '#c8f3ff', '#123a6b', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    T.shape(ellipse_pts(360, 1420, 360, 60), SNOW, shadow=SNOW2, lw=6)
    fir(T, 360, 1420, 900, snow=1.0)
    thermo(T, 930, 1000, 330, 0.06, COLD)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=1930, s=1.05, face=-1))
    big_text(c, 'TREE VS', 540, 240, 170, hl=0, hl_col='#5cff8a', max_w=1010)
    big_text(c, '−60°C?!', 540, 420, 170, max_w=1010)
    emoji_burst(c, 190, 580, 130, 'ALIVE?!', '#ff4fa3', -0.12)
