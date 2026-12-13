# SPINE: salt grains land on an icy step and dissolve into its thin film of water, so the salt bits push the water
# molecules apart and they can't lock back into ice: the ice melts into slush, until it gets too cold and salt stops.
"""EP58 - Why does SALT melt ice? (Short, WHY format)
Format: WHY (everyday winter mystery). Mandatory K.punch frame-0 hook ('SALT VS ICE?!' + 'IT STOPS AT 15°F?!' + an ice
block with salt grains melting holes into it + a shocked Kiko, all visible at 0.0 s) and a seamless loop. No portal.
Topic family: winter chemistry (freezing-point depression). Today's earlier Shorts were animal senses (highest hearing
ladder) and the human body (sun sneeze), so this is a different family. December: road and sidewalk salting season in
the US (our biggest audience), 'why does salt melt ice' is a classic search question.
Experiment (one variable): NUMBER TEASE IN FRAME 0, PAID LATE. The punch sub-tease names a specific surprising number
('IT STOPS AT 15°F?!') that pays off at ~75% (too-cold step: the salt just sits there). Compare the 50-80% part of the
retention curve and % viewed with Earth RINGS (vague tease 'IT MAY BE REAL!') and the other WHY Shorts.
Gate score: curiosity 4 (everyone has seen salted roads; few know how or that it can fail), relatable 5 (icy steps,
salted roads), visual 4 (salt grains boring holes in ice; molecules pushed apart; frosty step where salt does nothing),
fact certainty 5 (FHWA, Univ. of Minnesota LTAP, Scientific American, PBS), freshness 3 (text explainers are common;
the 15°F limit twist and molecule animation are rarer in Shorts) = 21/25.
Facts (checked, 2+ sources each):
- Pure water freezes at 32°F / 0°C (Scientific American; HowStuffWorks).
- Salt needs liquid water to work: it dissolves into the thin layer of water on the ice ('the salt must be in a solution
  with liquid water' - Scientific American / The Conversation; 'there has to be at least a tiny bit of water' -
  HowStuffWorks).
- Mechanism: dissolved salt splits into ions that get between water molecules and make it harder for them to form ice
  crystals (PBS NewsHour: ions 'disperse water molecules, pushing them apart, and making it harder for ice to form';
  Scientific American: 'The salt impedes the ability of the water molecules to form solid ice crystals').
- Salt (sodium chloride) brine can stay liquid down to about -6°F / -21°C (eutectic, 23.3% NaCl - FHWA-RD-95-202
  Appendix A; Univ. of Minnesota LTAP SmartWinterSalt: eutectic -6°F).
- Rock salt is effective down to about 15°F (-9°C); below that it works very slowly and melts little ice
  (Univ. of Minnesota LTAP: 'effective down to about 15°F. Below 15°F, it will work very slowly'; HowStuffWorks: below
  about 15°F (minus 9 C) 'the salt won't have any effect'; Scientific American: works 'to around 15 F').
- Road salt is rock salt (halite), the same chemical as table salt (HowStuffWorks).
Sources: Scientific American (The Conversation), PBS NewsHour, University of Minnesota LTAP (SmartWinterSalt), US
FHWA report FHWA-RD-95-202, HowStuffWorks.
Safety/brands: no brands, no real people, nobody gets hurt (Kiko only wobbles on the icy step)."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does salt make ice melt?", cap="Why does SALT make ICE melt?!", gap=1.45),
    dict(who=N, text="Ice always has a super thin film of water on top. Salt dissolves into it.",
         cap="Ice always has a super THIN film of WATER on top. Salt dissolves into it!", gap=0.1),
    dict(who=N, text="Then the tiny salt bits push the water apart, so it can't lock back into ice. The ice just keeps melting!",
         cap="Then the tiny salt bits push the water APART... so it can't lock back into ICE! The ice just keeps MELTING!", gap=0.1),
    dict(who=N, text="Pure water freezes at zero Celsius. Salty water can stay liquid down to minus twenty-one!",
         cap="Pure water freezes at 0°C (32°F). SALTY water can stay liquid down to −21°C (−6°F)!", gap=0.1),
    dict(who=K_, text="So salt works in any cold?", cap="So salt works in ANY cold?", gap=0.08),
    dict(who=N, text="Nope! Below about fifteen Fahrenheit, minus nine Celsius, rock salt barely works.",
         cap="NOPE! Below about 15°F (−9°C), rock salt barely WORKS!", gap=0.1),
    dict(who=K_, text="Salt or sand on your steps? Comment below!", cap="SALT or SAND on your steps? Comment below!", gap=1.3),
]
META = dict(
    id='ep58_salt_ice', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does SALT Melt Ice? \U0001F300 #Swirlverse",
    description=("Why does salt melt ice on roads and steps? Ice always has a super thin film of liquid water on top. Salt "
                 "dissolves into it, and the salt bits get between the water molecules, so they can't lock back into ice. "
                 "The ice keeps melting, but nothing refreezes. \U0001F9C2\U0001F9CA\n"
                 "Pure water freezes at 0°C (32°F), but salty water can stay liquid down to about −21°C (−6°F). The catch: "
                 "below about 15°F (−9°C), rock salt works very slowly and barely melts anything.\n"
                 "Salt or sand on your steps? Comment below \U0001F447\n\n"
                 "Sources: US FHWA deicing report (FHWA-RD-95-202), University of Minnesota LTAP SmartWinterSalt, "
                 "Scientific American / The Conversation, PBS NewsHour, HowStuffWorks.\n\n"
                 "#shorts #science #winter #chemistry #funfacts #swirlverse"),
    tags=['why does salt melt ice', 'salt melts ice', 'road salt', 'freezing point depression', 'how does salt melt ice',
          'winter science', 'ice science', 'chemistry for kids', 'salt and ice', 'science facts', 'science shorts',
          'why', 'winter', 'swirlverse', 'animation'],
    topic="why does salt melt ice / freezing-point depression (thin liquid film on ice, salt dissolves into it - SciAm/The Conversation, HowStuffWorks; ions push water molecules apart so they can't form ice - PBS NewsHour, SciAm; pure water 0 C / 32 F; NaCl brine liquid down to -21 C / -6 F eutectic - FHWA-RD-95-202, U of Minnesota LTAP; rock salt effective to ~15 F / -9 C, barely works below - U of Minnesota LTAP, HowStuffWorks, SciAm)",
    category='winter chemistry (freezing-point depression)',
    hook="K.punch SALT VS ICE?! + IT STOPS AT 15°F?! + ice block with salt grains melting holes + shocked Kiko at frame 0 -> icy front step: salt rains down, holes melt into the ice -> zoom: THIN WATER FILM shimmers on the ice, grains sink in -> molecule board: ice lattice rows melt away at the top while salt ions bump loose water molecules so they can't rejoin -> two thermometers PURE 0°C vs SALTY -21°C -> Kiko close-up ANY COLD? -> frosty night step, thermometer drops to 15°F, salt grains just sit on the ice: TOO COLD! -> punch frame rebuilt with TEAM SALT / TEAM SAND chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []

ICE, ICE2, ICE_HI = '#bfefff', '#8fd3f0', '#ffffff'
WATER = '#4fb6ff'
SALT_C = '#ffffff'
NA_C, CL_C = '#ffd43b', '#5cc46b'

# ------------------------------------------------------------------ sound: salt sprinkle (gritty hiss) + ice crackle
def sprinkle_sfx(d=0.9):
    t = np.arange(int(d*S.SR))/S.SR
    n = S.filt(S.noise(d, 21), 'bandpass', [2500, 9000])
    grains = (np.random.default_rng(5).random(len(t)) > 0.9985).astype(float)
    g = np.convolve(grains, np.exp(-np.arange(200)/25.0), 'same')
    x = (0.25*n + g*S.filt(S.noise(d, 22), 'highpass', 3000))*np.minimum(1, t/0.05)*np.minimum(1, (d - t)/0.2)
    return S.norm(x, 0.7)

def crackle_sfx(d=0.6):
    t = np.arange(int(d*S.SR))/S.SR
    x = np.zeros(len(t)); rng = np.random.default_rng(9)
    for i in range(9):
        p = int(rng.random()*0.85*len(t)); L = 900
        seg = S.filt(S.noise(L/S.SR, 30 + i), 'bandpass', [800, 5000])*np.exp(-np.arange(L)/120.0)
        x[p:p + L] += seg[:len(x[p:p + L])]
    return S.norm(x, 0.6)

# ------------------------------------------------------------------ props
def grain(T, x, y, s=1.0, rot=0.0):
    """a little cube of salt"""
    r = 16*s
    pts = [(x + r*math.cos(rot + a), y + r*math.sin(rot + a)) for a in (0.785, 2.356, 3.927, 5.498)]
    T.shape(pts, SALT_C, shadow='#d8e2ea', lw=4)

def ice_block(T, t, x, y, w, h, holes=0.0, frost=0.0, n=7, seed=0):
    """slab of ice with a shiny top; `holes` 0..1 grows melted salty puddles under the grains on top"""
    T.shape(rect(x - w/2, y, w, h), ICE, shadow=ICE2, shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    T.stroke([(x - w/2 + 30, y + 30), (x - w/2 + 120, y + 30)], lw=10, col=ICE_HI, alpha=0.9)
    T.stroke([(x + w/2 - 160, y + h - 40), (x + w/2 - 60, y + h - 40)], lw=8, col=ICE_HI, alpha=0.6)
    rng = np.random.default_rng(seed)
    xs = [x - w/2 + w*(i + 0.5)/n + rng.uniform(-20, 20) for i in range(n)]
    for i, gx in enumerate(xs):
        if holes > 0:
            hw = (26 + 40*holes)*(0.8 + 0.4*rng.random()); hd = 10 + 70*holes
            T.shape(ellipse_pts(gx, y + 4, hw, hd, 24, 0, math.pi) + [(gx - hw, y + 4)], WATER, shadow='#2f8fd8', lw=5)
            grain(T, gx, y + 4 + hd*0.4, 0.55*(1 - 0.6*holes), i*0.7)
        else:
            grain(T, gx, y - 12, 0.9, i*0.7)
    if frost > 0:
        for i in range(14):
            fx = x - w/2 + w*(i + 0.5)/14
            T.stroke([(fx - 14, y - 6), (fx + 14, y + 6)], lw=4, col='#ffffff', alpha=0.8*frost)
            T.stroke([(fx + 14, y - 6), (fx - 14, y + 6)], lw=4, col='#ffffff', alpha=0.8*frost)

def salt_hero(T, t, x, y, k):
    """punch hero: a big ice block with salt grains melting holes into it, more salt falling from above"""
    ice_block(T, t, 400, 800, 660*k, 340*k, holes=0.75, n=5, seed=3)
    T.shape(ellipse_pts(400, 1170, 420*k, 50*k), WATER, shadow='#2f8fd8', lw=6)          # melt puddle
    for i in range(4):
        dy = ((t*1.2 + i*0.27) % 1.0)*60
        T.shape(ellipse_pts(160 + i*160, 1150 + dy*0.3 - 12, 14, 20), WATER, lw=4)
    for i in range(10):
        gx = 200 + (i*61) % 470; gy = 560 + (i*97) % 230
        grain(T, gx, gy, 0.75, i*0.9 + t*2)
    label(T.c, 'MELTING!', 400, 1280, 70, WATER, 0.04, 1.0, FONT, 10)

def winter_bg(T, t, night=0.0):
    """winter front yard: sky, snowy ground, house wall + 3 front steps"""
    sky = mixc('#9fd8ff', '#1b2350', night)
    T.flat(rect(-1500, -1500, 4500, 4500), sky)
    for i in range(22):
        sx = (i*173 + t*30*(1 + i % 3)) % 1300 - 100
        sy = (i*311 + t*120*(1 + i % 2)) % 1500 + 150
        T.dot(sx, sy, 6 + (i % 3)*3, '#ffffff')
    T.shape(rect(-200, 400, 760, 1100), mixc('#f2c9a0', '#6a5a7a', night), lw=8)       # house wall
    T.shape(rect(200, 620, 220, 560), mixc('#8a4f2f', '#3a2a3a', night), lw=8)          # door
    T.dot(390, 920, 14, '#ffd43b')
    T.shape(rect(-600, 1480, 2400, 600), '#f4fbff', shadow='#d5e9f5', lw=8)            # snowy ground

def steps(T, t, holes=0.0, frost=0.0, seed=0):
    for i in range(3):
        y = 1180 + i*110; w = 520 + i*100
        T.shape(rect(330 - w/2, y, w, 110), '#b9b2c4', lw=7)
        ice_block(T, t, 330, y - 30, w - 20, 40, holes=holes, frost=frost, n=4 + i, seed=seed + i)

def thermo(T, x, y, h, level, col, label_txt='', k=1.0):
    """thermometer: tube height h, level 0..1"""
    if k <= 0.01: return
    T.shape(rect(x - 34, y - h, 68, h), '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y + 30, 62, 62), col, lw=8)
    T.flat(rect(x - 18, y - h*level, 36, h*level + 20), col)
    for i in range(6):
        T.stroke([(x + 34, y - h*i/6 - 10), (x + 60, y - h*i/6 - 10)], lw=5)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#7fe0ff', '#123a6b')
PUNCH_KIKO = pose('shock', 'hands_head', look=(-0.5, -0.3))

def sh_step(K, T, t, u):
    """icy front step: Kiko wobbles, salt rains down from above, holes melt into the ice around each grain"""
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.02*u
    winter_bg(T, t)
    melt = ease((u - 0.8)/1.6)
    steps(T, t, holes=melt, seed=1)
    wob = math.sin(u*9)*0.12*(1 - ease(u/1.2))
    K.kiko(T, t, **pose('worried', 'arms_up', x=880, y=1660, s=0.85, face=-1, headtilt=wob, look=(-0.4, 0.3)))
    if u < 1.4:
        for i in range(16):
            gx = 160 + (i*53) % 520; gy = 300 + ((u*1500 + i*90) % 900)
            if gy < 1150: grain(T, gx, gy, 0.7, i + u*6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SALT!', 330, 330, 130, '#ffffff', -0.05, back((u - 0.1)/0.25, 1.6))
    label(T.c, 'ICE MELTS!', 600, 520, 110, WATER, 0.04, back((u - 1.2)/0.3, 1.6))

def sh_film_a(K, T, t, u):
    """first half: just the ice and its shimmering water film (no salt yet), slow push-in"""
    return sh_film(K, T, t, -5.0 + 0*u, cam=(540, 980, 1.25 - 0.04*u), lab=u)

def sh_film(K, T, t, u, cam=None, lab=None):
    """zoom on the ice: a shimmering thin film of water on top; a salt grain lands, sinks in and dissolves"""
    T.cx, T.cy, T.z = cam or (540, 960, 1.0 + 0.03*u)
    T.flat(rect(-500, -500, 2100, 3000), '#16304f')
    T.shape(rect(-100, 1000, 1300, 900), ICE, shadow=ICE2, shade_dir=(1, 0.6), shade_w=0.25, lw=10)
    wav = [(x, 1000 - 28 - 8*math.sin(x*0.02 + t*5)) for x in range(-100, 1240, 40)]
    T.shape(wav + [(1200, 1004), (-100, 1004)], WATER, shadow='#2f8fd8', lw=7, alpha=0.95)
    for i in range(5):
        sx = 120 + i*210 + 30*math.sin(t*2 + i)
        T.stroke([(sx, 978), (sx + 50, 978)], lw=6, col='#ffffff', alpha=0.7)
    gy = 500 + 470*ease(u/0.9)
    dis = clamp((u - 1.0)/1.4)
    if u < 0: dis = -1
    if 0 <= dis < 1:
        grain(T, 540, gy + 18*dis, 3.2*(1 - 0.85*dis), 0.3)
    if dis > 0:
        for i in range(10):
            a = i*0.63 + t; r = 60 + 220*dis
            T.dot(540 + r*math.cos(a), 975 + 0.18*r*math.sin(a), 14, NA_C if i % 2 else CL_C)
    T.cx, T.cy, T.z = 540, 960, 1.0
    if lab is not None:
        label(T.c, 'THIN WATER FILM', 540, 1240, 96, WATER, -0.03, 1.0)
        label(T.c, 'ALWAYS!', 540, 380, 120, '#ffffff', 0.03, back((lab - 0.8)/0.3, 1.5))
        return
    label(T.c, 'THIN WATER FILM', 540, 1240, 96, WATER, -0.03, 1.0)
    label(T.c, 'SALT DISSOLVES!', 540, 330, 110, '#ffffff', 0.03, back((u - 1.1)/0.3, 1.5))

def molecule(T, x, y, s=1.0, col='#4fb6ff', rot=0.0):
    T.shape(ellipse_pts(x, y, 30*s, 30*s, 24), col, lw=5)
    for a in (rot - 0.9, rot + 0.9):
        T.shape(ellipse_pts(x + 34*s*math.cos(a), y - 34*s*math.sin(a), 15*s, 15*s, 16), '#ffffff', lw=4)

def sh_molecules(K, T, t, u):
    """board: ice lattice at the bottom (locked rows); top rows break free and melt; salt ions (yellow/green) mill around
    the loose water molecules and bump them away every time they try to rejoin the lattice."""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    board(T, t, '#14284a', '#1f3a63')
    rows = 6; melted = 3*ease((u - 0.8)/3.2)           # how many top rows have melted
    for r in range(rows):
        locked = r >= melted
        for cidx in range(7):
            bx = 150 + cidx*130 + (65 if r % 2 else 0); by = 1500 - r*95
            if locked:
                molecule(T, bx, by, 0.95, '#8fd3f0', 0.0)
            elif r < melted:
                pass
        if locked and r < rows - 1:
            for cidx in range(7):
                bx = 150 + cidx*130 + (65 if r % 2 else 0); by = 1500 - r*95
                T.stroke([(bx, by), (bx + 65, by - 95)], lw=4, col='#bfefff', alpha=0.5)
    # free (melted) water molecules wander above the ice
    nfree = int(7*melted)
    top = 1500 - max(0, int(math.ceil(rows - melted)) - 1)*95
    for i in range(nfree):
        fx = 150 + (i*97) % 800 + 40*math.sin(t*3 + i)
        fy = 760 + (i*53) % 330 + 30*math.cos(t*2.5 + i*1.7)
        molecule(T, fx, fy, 0.95, WATER, t*2 + i)
    # salt ions
    ik = ease((u - 0.3)/0.6)
    for i in range(8):
        ix = 180 + (i*131) % 760 + 50*math.sin(t*2.2 + i*2)
        iy = 640 + (i*71) % 420 + 40*math.cos(t*1.9 + i)
        if ik > 0:
            T.shape(ellipse_pts(ix, iy, 24*ik, 24*ik, 20), NA_C if i % 2 else CL_C, lw=5)
    # a molecule tries to rejoin, bonk, bounced away
    cyc = (u % 1.6)/1.6
    if u > 1.2:
        mx = 540; my = 1100 + 140*math.sin(cyc*math.pi)
        molecule(T, mx, my, 1.1, WATER, 0)
        if 0.4 < cyc < 0.65:
            T.shape(ellipse_pts(mx + 70, my + 40, 26, 26, 20), NA_C, lw=5)
            label(T.c, 'BONK!', mx + 210, my - 40, 70, '#ffd43b', 0.1, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SALT PUSHES', 540, 300, 104, '#ffffff', -0.03, back((u - 0.2)/0.3, 1.5))
    label(T.c, 'WATER APART!', 540, 440, 104, NA_C, 0.03, back((u - 0.5)/0.3, 1.5))
    label(T.c, 'ICE', 540, 1600, 64, '#bfefff', 0, 1.0, FONT, 10)

def sh_thermos_b(K, T, t, u):
    """second half: push in on the SALTY thermometer as it drops to -21°C"""
    return sh_thermos(K, T, t, u + 1.0, cam=(660, 1000, 1.18 + 0.03*u))

def sh_thermos(K, T, t, u, cam=None):
    """two thermometers: PURE water freezes at 0°C / 32°F; SALTY water stays liquid to -21°C / -6°F"""
    T.cx, T.cy, T.z = cam or (540, 960, 1.0 + 0.012*u)
    zc = cam is not None
    if zc:
        board(T, t, '#1f2a4a', '#2c3a63')
        thermo(T, 300, 1340, 620, 0.55, '#4fb6ff')
        thermo(T, 780, 1340, 620, 0.10, '#ff4fa3')
        T.shape(ellipse_pts(780, 1530, 150, 50), WATER, shadow='#2f8fd8', lw=6)
        T.cx, T.cy, T.z = 540, 960, 1.0
        label(T.c, 'SALTY WATER', 540, 330, 104, '#ff4fa3', -0.03, 1.0)
        label(T.c, '−21°C', 540, 520, 200, '#ffffff', 0.03, 1.0 + 0.04*math.sin(u*5))
        label(T.c, '(−6°F)', 540, 680, 80, '#bfefff', 0, 1.0, FONT, 10)
        label(T.c, 'STILL LIQUID!', 540, 1560, 80, WATER, 0, back((u - 1.3)/0.3, 1.5))
        return
    board(T, t, '#1f2a4a', '#2c3a63')
    l1 = 0.55
    l2 = 0.55 - 0.45*ease((u - 1.2)/1.4)
    thermo(T, 300, 1340, 620, l1, '#4fb6ff')
    thermo(T, 780, 1340, 620, l2, '#ff4fa3')
    T.shape(ellipse_pts(300, 1530, 150, 50), ICE, shadow=ICE2, lw=6)
    T.shape(ellipse_pts(780, 1530, 150, 50), WATER, shadow='#2f8fd8', lw=6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'PURE', 300, 370, 100, '#ffffff', -0.03, 1.0)
    label(T.c, 'SALTY', 780, 370, 100, '#ff4fa3', 0.03, 1.0)
    label(T.c, '0°C', 300, 500, 110, '#4fb6ff', 0, back((u - 0.2)/0.3, 1.6))
    label(T.c, '32°F', 300, 610, 64, '#ffffff', 0, back((u - 0.4)/0.3, 1.6), FONT, 10)
    sal = ease((u - 1.2)/1.4)
    txt = f'{-21*sal:.0f}°C' if sal < 0.99 else '−21°C'
    label(T.c, txt, 780, 500, 110, '#ff4fa3', 0, back((u - 1.2)/0.3, 1.6))
    label(T.c, '−6°F', 780, 610, 64, '#ffffff', 0, back((u - 2.6)/0.3, 1.6), FONT, 10)
    label(T.c, 'FROZEN', 300, 1530, 52, '#ffffff', 0, 1.0, FONT, 9)
    label(T.c, 'LIQUID!', 780, 1530, 52, '#ffffff', 0, back((u - 2.2)/0.3, 1.5), FONT, 10)

def sh_step_melt(K, T, t, u):
    """back on the step, close: the holes keep growing into slush; Kiko relieved"""
    T.cx, T.cy, T.z = 430, 1250, 1.55 + 0.04*u
    winter_bg(T, t)
    steps(T, t, holes=0.7 + 0.3*ease(u/1.5), seed=1)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'KEEPS MELTING!', 540, 360, 110, WATER, -0.03, back((u - 0.1)/0.3, 1.6))

def sh_any(K, T, t, u):
    """Kiko close-up on the snowy step, hopeful thumbs... 'ANY COLD?'"""
    T.cx, T.cy, T.z = K.KIKO_X + 30, 1090, 2.0 + 0.05*u
    winter_bg(T, t)
    K.kiko(T, t, **pose('confused', 'finger_up', look=(0.3, -0.5)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ANY COLD?', 640, 380, 140, '#ffffff', 0.04, back((u - 0.1)/0.25, 1.6))

def sh_too_cold(K, T, t, u):
    """night falls on the step, thermometer drops to 15°F (-9°C); new salt grains just sit on frosty ice. TOO COLD!"""
    nt = ease(u/1.0)
    T.cx, T.cy, T.z = 540, 1000, 1.0 + 0.02*u
    winter_bg(T, t, night=0.85*nt)
    steps(T, t, holes=0.0, frost=nt, seed=7)
    lv = 0.75 - 0.5*ease((u - 0.2)/1.2)
    thermo(T, 960, 1000, 480, lv, '#ff4fa3')
    sh = u > 1.6
    K.kiko(T, t, **pose('shock' if sh else 'worried', 'hands_head' if sh else 'rest', x=880, y=1660, s=0.85, face=-1,
                        look=(-0.5, 0.4), jit=jitter(t, 5) if sh else 0))
    T.cx, T.cy, T.z = 540, 960, 1.0
    deg = 32 - 17*ease((u - 0.2)/1.2)
    label(T.c, f'{deg:.0f}°F', 830, 400, 110, '#ffffff', 0.03, 1.0)
    label(T.c, '(−9°C)', 830, 500, 64, '#bfefff', 0.0, back((u - 1.3)/0.3, 1.5), FONT, 10)
    label(T.c, 'TOO COLD!', 420, 330, 130, '#ff4fa3', -0.05, back((u - 1.6)/0.25, 1.7))
    label(T.c, 'SALT JUST SITS', 380, 960, 64, '#ffffff', 0.0, back((u - 2.0)/0.3, 1.5), FONT, 10)

def shots(K):
    K.punch(0.0, 'SALT VS ICE?!', sub='IT STOPS AT 15°F?!', hero=salt_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t_step = 1.3
    K.custom(t_step, sh_step, sfx='swoop')
    K.custom(K.L(1), sh_film_a, sfx='pop')
    K.custom(K.at(1, 0.48), sh_film, sfx='swoop')
    K.custom(K.L(2), sh_molecules, sfx='swoop')
    t_melt = K.at(2, 0.66)
    K.custom(t_melt, sh_step_melt, sfx='pop')
    K.custom(K.L(3), sh_thermos, sfx='pop')
    K.custom(K.at(3, 0.5), sh_thermos_b, sfx='swoop')
    K.custom(K.L(4), sh_any, sfx='swoop')
    t_cold = K.L(5)
    K.custom(t_cold, sh_too_cold, sfx='swoop')
    K.sfx += [(t_cold + 1.65, 'nope', 0.2)]
    # LOOP ending: rebuild the punch frame; ease back to its exact frame-0 state, poll chips bottom-left
    t_end = K.L(6)
    K.punch(t_end, 'SALT VS ICE?!', sub='IT STOPS AT 15°F?!', hero=salt_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 270, 1380, 'TEAM SALT', '#ff8a1f', back((u - 0.6)/0.3, 1.6))
        poll_chip(T.c, 270, 1520, 'TEAM SAND', '#3a8fd8', back((u - 1.1)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.6, 'pop', 0.22), (t_end + 1.1, 'pop', 0.22)]
    sp, cr = sprinkle_sfx(), crackle_sfx()
    EXTRA_SFX[:] = [(t_step + 0.05, sp, 0.35), (t_step + 1.0, cr, 0.3), (K.L(1) + 1.1, cr, 0.2), (K.L(2) + 1.0, cr, 0.25)]

def thumbnail(c, K):
    """'SALT MELTS ICE?!' + ice block with salt holes (exactly what the video shows) + shocked Kiko + '15°F' sticker"""
    burst(c, W, H, 540, 1150, '#c8f3ff', '#123a6b', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    ice_block(T, 0.3, 380, 1050, 620, 320, holes=0.65, n=6, seed=3)
    for i in range(7):
        grain(T, 160 + i*70, 820 + (i*53) % 140, 0.9, i)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=1930, s=1.05, face=-1))
    big_text(c, 'SALT', 540, 240, 190, hl=0, hl_col='#ffd43b', max_w=1010)
    big_text(c, 'MELTS ICE?!', 540, 420, 130, max_w=1010)
    emoji_burst(c, 840, 720, 160, '15°F?!', '#ff4fa3', 0.12)
