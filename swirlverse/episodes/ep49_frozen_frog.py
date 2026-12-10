# SPINE: winter freezes the wood frog solid and its heart stops, but its liver floods every cell with sugar, so the ice
# grows only BETWEEN the cells, so in spring it thaws heart-first, then brain, then legs, and hops away alive.
"""EP49 - How Does This Frog Survive Being FROZEN? (Short, WHY format, 12th WHY)
Format: WHY (animal winter mystery). Mandatory K.punch frame-0 hook ('FROZEN SOLID!' / 'STILL ALIVE?!' + a wood frog
inside a block of ice + shocked Kiko, all visible at 0.0 s) and a seamless loop (loop=True, last frame = frame 0). No portal.
Topic family: animals / survival (amphibian freeze tolerance). Yesterday's Shorts were space (Earth rings), sound / winter
(snow quiet) and body / air pressure (ears pop); today's SHORT-A was space / meteors. So this is a different family.
US angle: wood frogs live across North America, from the US Northeast and Midwest to Alaska (our biggest audience is US).
Experiment (one variable): HEARTBEAT SOUND STORY. A soft heartbeat (lub-dub) is heard under line 1, stops dead when the
heart freezes (music drop to near-silence for ~1 s), and restarts in spring exactly when 'HEART FIRST!' lands.
Gate score: curiosity 5 (frozen solid and alive?!), relatable 3 (winter, frogs everyone knows), visual 5 (frog in an ice
block, heart freezing and restarting, ice growing between cells), fact certainty 5 (NPS, National Geographic, Audubon agree),
freshness 3 (some Shorts exist; our heart-first thaw + heartbeat sound + cell-level ice animation) = 21/25.
Facts (checked, 2+ sources each):
- Wood frogs freeze solid in winter for months (up to ~7-8 months in Alaska): NPS Gates of the Arctic 'Biological Miracle'
  ('freeze solid for up to eight months each year'); Audubon 2014 ('For as long as seven months, up to 60 percent of their
  bodies freeze solid'). We say 'for months'.
- Heart stops, breathing stops: NPS ('No heartbeat. No breathing.'); Audubon ('They stop breathing. Their heart stops
  beating.'); National Geographic ('heart, brain, and all' freeze).
- The liver pumps out large amounts of glucose (sugar) into the cells, which protects them (cryoprotectant, 'antifreeze'):
  NPS ('the wood frog's liver produces large amounts of glucose that flushes into every cell'); National Geographic ('the
  frog's liver pumps out incredible amounts of glucose ... the insides of cells to keep them from shrinking and dying');
  Audubon (glucose, as much as 10x normal).
- Ice forms outside the cells and organs, not inside: NPS ('around the outsides of cells and organs ... prevents ice from
  forming inside the cells'); National Geographic ('Ice then slowly forms around the outside of organs and cells').
- In spring it thaws; the heart starts first, then the brain, then the legs: NPS ('First the heart starts beating. Then the
  brain activates. Finally, the legs move.'); National Geographic / Audubon (they thaw and come back to life in spring).
Sources: National Park Service (Gates of the Arctic), National Geographic, Audubon.
No real people, no brands. Generic cartoon wood frog (our own drawing)."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import mixer, sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="This frog is frozen solid... and it's still alive?", cap="This frog is FROZEN SOLID... and still ALIVE?!", gap=0.1),
    dict(who=N, text="It's a wood frog. In winter, its heart stops. No heartbeat. No breathing. For months!",
         cap="It's a WOOD FROG. In winter, its HEART STOPS. No heartbeat. No breathing. For MONTHS!", gap=0.1),
    dict(who=N, text="The secret is sugar! Its liver floods every cell with sugar, like antifreeze.",
         cap="The secret is SUGAR! Its liver floods every cell with sugar... like ANTIFREEZE!", gap=0.1),
    dict(who=N, text="So the ice only grows outside the cells, never inside.",
         cap="So the ICE only grows OUTSIDE the cells... NEVER inside!", gap=0.1),
    dict(who=K_, text="And in spring?", cap="And in SPRING?", gap=0.06),
    dict(who=N, text="It thaws! First the heart starts beating, then the brain, then the legs. Hop!",
         cap="It THAWS! First the HEART starts beating... then the BRAIN... then the LEGS. HOP!", gap=0.1),
    dict(who=K_, text="Frozen frog or sleepy bear? Comment below, and send this to someone who's always cold!",
         cap="FROZEN FROG or SLEEPY BEAR? Comment below... and send this to someone who's ALWAYS COLD!", gap=1.3),
]
META = dict(
    id='ep49_frozen_frog', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How Does This Frog Survive Being FROZEN? \U0001F300 #Swirlverse",
    description=("This frog freezes SOLID every winter... and comes back to life! \U0001F438❄️\n"
                 "The wood frog lives in the forests of North America, all the way up to Alaska. In winter it freezes "
                 "for months: its heart stops beating and it stops breathing.\n"
                 "The secret is sugar. Its liver floods every cell with glucose, which works like antifreeze, so the ice "
                 "only grows around the outside of the cells and never inside them.\n"
                 "In spring it thaws from the inside out: first the heart starts beating, then the brain wakes up, and "
                 "finally the legs move. Hop!\n"
                 "Team FROZEN FROG or team SLEEPY BEAR? Comment below \U0001F447\n\n"
                 "Sources: U.S. National Park Service (Gates of the Arctic), National Geographic, Audubon.\n\n"
                 "#shorts #science #frogs #animalfacts #funfacts #swirlverse"),
    tags=['wood frog', 'frozen frog', 'frog freezes solid', 'how do frogs survive winter', 'wood frog freeze',
          'frog comes back to life', 'animal facts', 'winter science', 'frog facts', 'why facts', 'science facts',
          'science shorts', 'alaska wood frog', 'swirlverse', 'animation'],
    topic="how does the wood frog survive being frozen / freeze tolerance (frozen solid for months, up to ~60% of body frozen, heart and breathing stop - NPS, Audubon, National Geographic; liver floods cells with glucose like antifreeze; ice forms outside cells, not inside - NPS, NatGeo; thaws heart first, then brain, then legs - NPS)",
    category='animals / survival (amphibian freeze tolerance)',
    hook="K.punch FROZEN SOLID! / STILL ALIVE?! + frog in an ice block at frame 0 -> snowy forest floor, Kiko finds the frosted frog under leaves -> heart board: heart beats (heard), freezes, flatline: NO HEARTBEAT / NO BREATHING / FOR MONTHS -> frog x-ray: liver glows, sugar dots flood the body: SUGAR = ANTIFREEZE -> cell zoom: ice crystals grow between round cells, never inside -> spring sun melts the block, heart restarts (heard) HEART FIRST! -> brain -> legs -> HOP! -> punch frame rebuilt with FROZEN FROG / SLEEPY BEAR chips (loop=True)",
)
DROPS = []          # filled in shots(K): near-silence while the heart is frozen
EXTRA_SFX = []      # heartbeat thumps, filled in shots(K)

# ------------------------------------------------------------------ heartbeat sfx (soft lub-dub, original synth)
def _heart():
    a = S.kick(0.9); b = S.kick(0.6)
    out = np.zeros(int(0.6*S.SR)); out[:len(a)] += a[:len(out)]
    o2 = int(0.17*S.SR); n2 = min(len(b), len(out) - o2); out[o2:o2 + n2] += b[:n2]
    out = S.filt(out, 'lowpass', 180)
    return S.norm(out, 0.9)
mixer.SFX['heart'] = _heart

FROG, FROG2 = '#c98a4f', '#9a6233'
MASK = '#3e2616'
BELLY = '#f4e3c2'
ICE, ICE2 = '#d6f2ff', '#8fd0f5'
SUGAR = '#fff3a8'
LIVER = '#a8324a'
HEARTC, HEARTC2 = '#ff3d5a', '#c41a3a'
GREEN = '#7ad86b'

# ------------------------------------------------------------------ props
def crystals(T, x, y, r, n=5, seed=1, k=1.0, col='#ffffff', size=1.0):
    if k <= 0: return
    for i in range(n):
        a = i*2.4 + seed
        cx, cy = x + r*math.cos(a)*0.8, y + r*math.sin(a)*0.6
        s = (12 + 10*((i*37 + seed) % 5)/5.0)*k*size
        for j in range(3):
            b = j*math.pi/3
            T.stroke([(cx - s*math.cos(b), cy - s*math.sin(b)), (cx + s*math.cos(b), cy + s*math.sin(b))], lw=4, col=col)

def snowfall(T, t, n=22, seed=0):
    for i in range(n):
        r = ((i*7919 + seed) % 997)/997.0; q = ((i*104729 + seed) % 991)/991.0
        T.dot(-40 + 1160*r, (q*2000 + tq(t)*90*(0.6 + r)) % 2000 - 40, 5 + 7*r, '#ffffff')

def heart_pts(cx, cy, s, n=60):
    pts = []
    for i in range(n):
        a = 2*math.pi*i/n
        x = 16*math.sin(a)**3
        y = -(13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a))
        pts.append((cx + x*s/16, cy + y*s/16))
    return pts

def frog(T, t, x, y, s=1.0, face=1, frost=0.0, blink=False, eye_open=1.0, hop=0.0, xray=0.0, sugar=0.0, heart_k=0.0, beat=0.0):
    """generic cartoon wood frog, FRONT view, sitting with feet at (x, y). Tan-brown body, dark eye mask stripes.
    xray>0 shows a see-through belly with the heart (top) and liver (bottom); sugar>0 floods sugar cubes out of the liver."""
    yy = y - hop
    body_col = mixc(FROG, '#cfe9f5', 0.5*frost)
    sh_col = mixc(FROG2, '#8fb8cf', 0.5*frost)
    belly = mixc(BELLY, '#eef9ff', 0.5*frost)
    # back legs (thighs folded at the sides, or stretched down when hopping)
    for sd in (-1, 1):
        if False:
            T.shape([(x + sd*120*s, yy - 120*s), (x + sd*200*s, yy - 20*s), (x + sd*170*s, yy + 120*s), (x + sd*110*s, yy + 130*s),
                     (x + sd*90*s, yy - 40*s)], body_col, shadow=sh_col, lw=7)
            T.shape([(x + sd*100*s, yy + 120*s), (x + sd*190*s, yy + 150*s), (x + sd*150*s, yy + 175*s), (x + sd*70*s, yy + 160*s)], body_col, shadow=sh_col, lw=6)
        else:
            T.shape(ellipse_pts(x + sd*175*s, yy - 90*s, 95*s, 85*s*(1 + 0.004*hop)), body_col, shadow=sh_col, shade_dir=(sd, 0.6), shade_w=0.35, lw=7)
            T.shape([(x + sd*130*s, yy), (x + sd*200*s, yy - 22*s), (x + sd*290*s, yy - 10*s), (x + sd*300*s, yy + 6*s), (x + sd*150*s, yy + 12*s)],
                    body_col, shadow=sh_col, lw=6)
    # body
    T.shape(ellipse_pts(x, yy - 150*s, 200*s, 150*s), body_col, shadow=sh_col, shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x, yy - 110*s, 125*s, 95*s), belly, lw=5)
    # spots
    for (px, py) in ((-150, -200), (150, -190), (-120, -110), (140, -95)):
        T.dot(x + px*s, yy + py*s, 15*s, mixc(FROG2, '#8fb8cf', 0.5*frost))
    # front legs + webbed hands
    for sd in (-1, 1):
        T.shape([(x + sd*70*s, yy - 90*s), (x + sd*95*s, yy - 6*s), (x + sd*130*s, yy + 4*s), (x + sd*60*s, yy + 6*s), (x + sd*40*s, yy - 80*s)],
                body_col, shadow=sh_col, lw=6)
    # x-ray belly window
    if xray > 0:
        T.shape(ellipse_pts(x, yy - 130*s, 150*s, 120*s), '#ffe9ee', lw=6, alpha=0.95*xray)
        T.shape(ellipse_pts(x - 10*s, yy - 85*s, 95*s, 42*s), LIVER, shadow='#7d1f33', lw=5, alpha=xray)
        hs = 50*s*(1 + 0.14*beat)
        T.shape(heart_pts(x + 20*s, yy - 185*s, hs), mixc('#bfe6ff', HEARTC, heart_k), shadow=mixc('#7fb8dc', HEARTC2, heart_k), lw=5, alpha=xray)
        if sugar > 0:
            for i in range(18):
                a = i*2.39996
                r = (25 + 115*((i*0.6180339) % 1.0))*sugar*s
                px = x - 10*s + r*math.cos(a)*1.0
                py = yy - 120*s + r*math.sin(a)*0.75
                T.shape(rect(px - 11*s, py - 11*s, 22*s, 22*s), SUGAR, lw=3, alpha=min(1, sugar*1.5)*xray)
    # head (wide, flat) on top of the body
    hy = yy - 300*s
    T.shape(ellipse_pts(x, hy, 190*s, 110*s), body_col, shadow=sh_col, shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    # wide mouth smile
    T.stroke([(x - 120*s, hy + 30*s), (x - 60*s, hy + 55*s), (x, hy + 62*s), (x + 60*s, hy + 55*s), (x + 120*s, hy + 30*s)], lw=6, col='#1d1420')
    # big eye bumps + dark eye mask (the wood frog's 'robber mask')
    for sd in (-1, 1):
        ex, ey = x + sd*105*s, hy - 85*s
        T.shape([(ex + sd*45*s, ey + 25*s), (x + sd*178*s, hy - 5*s), (x + sd*168*s, hy + 28*s), (ex + sd*25*s, ey + 55*s)], MASK, lw=3)
        T.shape(ellipse_pts(ex, ey, 68*s, 64*s), body_col, shadow=sh_col, lw=7)
        op = 0.1 if blink else eye_open
        T.shape(ellipse_pts(ex, ey, 48*s, max(5, 46*op)*s), '#ffffff' if frost < 0.5 else '#e8f6ff', lw=5)
        if op > 0.3: T.dot(ex + sd*4*s, ey + 4*s, 22*s*op, '#16172a')
        if op <= 0.3: T.stroke([(ex - 44*s, ey), (ex + 44*s, ey)], lw=5, col='#1d1420')
    if frost > 0:
        crystals(T, x, yy - 200*s, 190*s, 7, 3, frost, size=s*1.6)

def ice_block(T, x, y, w, h, k=1.0, melt=0.0):
    """translucent ice block (bottom centre at x, y); melt shrinks it and adds drips"""
    if k <= 0: return
    hh = h*(1 - 0.85*melt); ww = w*(1 - 0.2*melt)
    pts = [(x - ww/2, y), (x - ww/2 + 10, y - hh), (x + ww/2 - 6, y - hh - 8), (x + ww/2, y)]
    T.shape(pts, ICE, shadow=ICE2, shade_dir=(1, 0.4), shade_w=0.25, lw=8, alpha=0.42*k)
    T.stroke([(x - ww/2 + 40, y - hh + 40), (x - ww/2 + 120, y - hh + 40)], lw=10, col='#ffffff', alpha=0.9*k)
    T.stroke([(x - ww/2 + 40, y - hh + 80), (x - ww/2 + 70, y - hh + 80)], lw=10, col='#ffffff', alpha=0.9*k)
    if melt > 0:
        for i in range(4):
            dx = x - ww/2 + 40 + i*(ww - 80)/3
            T.shape(ellipse_pts(dx, y + 30 + 20*(i % 2), 14, 20), '#9fdcff', lw=4, alpha=min(1, melt*2))

def leaves(T, y, seed=0, n=9, snow=1.0):
    cols = ['#b5652b', '#d98a3a', '#8a4b22', '#c97a2e']
    for i in range(n):
        x = -60 + i*140 + 40*math.sin(i*1.7 + seed)
        a = 0.4*math.sin(i*2.3 + seed)
        T.shape([(x - 70*math.cos(a), y - 70*math.sin(a) + 10*(i % 3)), (x, y - 26 + 10*(i % 3)),
                 (x + 70*math.cos(a), y + 70*math.sin(a) + 10*(i % 3)), (x, y + 26 + 10*(i % 3))],
                mixc(cols[i % 4], '#e8f4ff', 0.35*snow), lw=5)

def forest_floor(T, t, floor=1500, snow=1.0, spring=0.0):
    sky_a = mixc('#7fb6e8', '#8fd8ff', spring); sky_b = mixc('#dff1ff', '#fff3c4', spring)
    for i, col in enumerate(bands(sky_a, sky_b)):
        T.flat(rect(-1500, -1500 + i*700, 4200, 720), col)
    for i in range(7):     # tree trunks
        x = -120 + i*230
        T.shape(rect(x, -400, 70 + 20*(i % 2), floor + 380), '#6b4a34', shadow='#4f3424', lw=6)
        if snow > 0: T.shape(rect(x - 6, floor - 380 - 30*(i % 3), 90, 22), '#ffffff', lw=4, alpha=snow)
    ground = mixc('#7a5a3e', '#f2f9ff', snow*0.92)
    ground = mixc(ground, '#6cc45a', spring)
    T.shape([(-1500, floor - 40), (2700, floor - 20), (2700, 4000), (-1500, 4000)], ground, shadow=mixc(ground, '#000000', 0.15), shade_dir=(0, 1), shade_w=0.5, lw=7)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#8fe0ff', '#0b2a5a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.5, -0.1))

def punch_hero(T, t, x, y, k):
    """punch hero: a frosty wood frog inside a block of ice, upper left of centre"""
    snowfall(T, t, 16, 5)
    frog(T, t, 370, 1290, 1.0*k, face=1, frost=1.0, eye_open=0.15)
    ice_block(T, 370, 1340, 700, 600, 1.0)

def sh_forest(K, T, t, u):
    """snowy forest floor: the frosted frog lies under leaves; Kiko (right) bends in shock"""
    T.cx, T.cy, T.z = 540, 1150, 1.12 - 0.04*ease(u/1.5)
    forest_floor(T, t, 1500)
    snowfall(T, t, 20, 9)
    frog(T, t, 330, 1620, 0.85, face=1, frost=1.0, eye_open=0.15)
    leaves(T, 1680, 2, 5)
    K.kiko(T, t, **pose('shock', 'hands_head', x=800, y=1650, s=0.85, face=-1, jit=jitter(t, 4), look=(-0.6, 0.3)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'FROZEN...', 540, 300, 120, '#ffffff', -0.04, 1.0 if u > 0.05 else back(u/0.05))
    label(T.c, '...ALIVE?!', 540, 450, 120, '#ffd43b', 0.04, back((u - 0.9)/0.3, 1.6))

STOP = [0.0]     # time the heart freezes (set in shots)

def sh_heart(K, T, t, u):
    """heart board: the heart beats (heard), frost creeps over it, it stops; the ECG line flattens.
    NO HEARTBEAT / NO BREATHING / FOR MONTHS"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    fz = ease((t - STOP[0] + 0.6)/0.6)          # 0 -> 1 as it freezes
    board(T, t, mixc('#3a1430', '#14233f', fz), mixc('#4d1d40', '#1d3157', fz))
    beat = 0.0 if fz >= 1 else max(0.0, math.sin(t*2*math.pi*1.25))**8*(1 - fz)
    col = mixc(HEARTC, '#bfe6ff', fz); col2 = mixc(HEARTC2, '#7fb8dc', fz)
    T.shape(heart_pts(540, 900, 300*(1 + 0.08*beat)), col, shadow=col2, shade_dir=(1, 0.5), lw=10)
    crystals(T, 540, 880, 220, 7, 4, fz, size=2.0)
    # ECG strip
    pts = []
    for i in range(61):
        xx = 120 + i*14
        ph = (xx/840.0 + t*0.9) % 1.0
        spike = 0 if fz >= 1 else (1 - fz)*(-160*math.exp(-((ph - 0.5)/0.02)**2) + 60*math.exp(-((ph - 0.54)/0.02)**2))
        pts.append((xx, 1380 + spike))
    T.shape(rect(90, 1220, 900, 300), '#0d1a12', lw=6)
    T.stroke(pts, lw=8, col=mixc('#5dff8a', '#9fdcff', fz))
    T.cx, T.cy, T.z = 540, 960, 1.0
    k0 = back((t - STOP[0])/0.25, 1.6)
    label(T.c, 'NO HEARTBEAT', 540, 300, 112, '#ffffff', -0.03, k0)
    label(T.c, 'NO BREATHING', 540, 1640, 96, '#9fdcff', 0.02, back((t - K.at(1, 0.78))/0.25, 1.6))
    label(T.c, 'FOR MONTHS!', 540, 460, 104, '#ffd43b', 0.03, back((t - K.at(1, 0.9))/0.25, 1.6))
    label(T.c, 'WOOD FROG', 540, 300, 104, '#ffd43b', 0, 1.0) if t < STOP[0] else None

def sh_sugar(K, T, t, u):
    """x-ray frog: the liver glows and sugar cubes flood the body: SUGAR = ANTIFREEZE"""
    T.cx, T.cy, T.z = 540, 1080, 1.35 + 0.04*u
    forest_floor(T, t, 1500)
    sg = ease((u - 0.6)/1.6)
    if u > 0.3:
        T.glow(530, 1335, 150, LIVER, rings=((1.5, 0.18), (1.2, 0.25)))
    frog(T, t, 540, 1420, 1.0, face=1, frost=0.6, eye_open=0.15, xray=1.0, sugar=sg)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SUGAR', 540, 300, 140, SUGAR, -0.04, back((u - 0.15)/0.3, 1.6))
    label(T.c, '= ANTIFREEZE!', 540, 450, 104, '#ffffff', 0.03, back((u - 1.9)/0.3, 1.6))
    label(T.c, 'LIVER', 150, 1330, 64, '#ff8aa0', 0, back((u - 0.4)/0.3, 1.5))
    T.c.set_line_width(8); T.c.set_source_rgb(1, 0.54, 0.63); T.c.move_to(230, 1330); T.c.line_to(330, 1330); T.c.stroke()

def cell(T, x, y, r, sugar=1.0):
    T.shape(ellipse_pts(x, y, r, r*0.92), '#ffc9d4', shadow='#e99aab', shade_dir=(1, 0.5), shade_w=0.3, lw=7)
    T.dot(x - r*0.15, y - r*0.1, r*0.28, '#c4577a')
    for i in range(6):
        a = i*1.05 + x*0.01
        px, py = x + r*0.55*math.cos(a), y + r*0.5*math.sin(a)
        T.shape(rect(px - 10, py - 10, 20, 20), SUGAR, lw=3, alpha=sugar)

CELLS = [(300, 820), (720, 780), (520, 1140), (240, 1300), (820, 1220), (420, 1560), (780, 1620)]

def sh_cells(K, T, t, u):
    """zoom inside: round cells full of sugar; ice crystals GROW in the gaps between them, never inside"""
    T.cx, T.cy, T.z = 540, 1080, 1.0 + 0.03*u
    gk = ease(u/2.4)
    T.flat(rect(-2000, -2000, 6000, 6000), mixc('#5a8fb8', '#2f5f8a', gk))
    for gx in range(0, 1100, 75):
        for gy in range(560, 1950, 75):
            if any((gx - cx)**2 + (gy - cy)**2 < 175**2 for cx, cy in CELLS): continue
            h = ((gx*7919 + gy*104729) % 997)/997.0
            if h < gk*1.1:
                crystals(T, gx, gy, 6, 1, gx + gy, min(1, (gk*1.1 - h)*4), col='#ffffff', size=2.6)
    for (cx, cy) in CELLS:
        cell(T, cx, cy, 130, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ICE OUTSIDE', 540, 300, 118, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.6))
    label(T.c, 'NEVER INSIDE!', 540, 450, 108, '#ffd43b', 0.03, back((u - 1.2)/0.3, 1.6))

RESTART = [0.0]
SEQ = [0.0, 0.0, 0.0]   # heart, brain, legs times

def sh_spring(K, T, t, u):
    """spring: the sun melts the ice block, the heart restarts (heard), then brain, then legs light up; HOP!"""
    T.cx, T.cy, T.z = 540, 1150, 1.15 - 0.05*ease(u/3)
    sp = ease(u/1.2)
    forest_floor(T, t, 1500, snow=1 - sp, spring=sp)
    T.glow(900, 200, 160, '#ffd43b', rings=((1.6, 0.18), (1.3, 0.25)))
    T.shape(ellipse_pts(900, 200, 120, 120), '#ffd43b', shadow='#ffb13b', lw=7)
    hop_t = SEQ[2] + 0.5
    hop = 0.0 if t < hop_t else 260*math.sin(min(1, (t - hop_t)/0.6)*math.pi)
    hx = 360 + (0 if t < hop_t else 260*ease((t - hop_t)/0.6))
    alive = ease((t - SEQ[0])/0.3)
    beat = max(0.0, math.sin((t - SEQ[0])*2*math.pi*1.25))**8 if t > SEQ[0] else 0
    frog(T, t, hx, 1640, 1.05, face=1, frost=1 - alive, eye_open=0.15 + 0.85*ease((t - SEQ[1])/0.3),
         blink=blinkf(t, 2.6) and t > SEQ[1] + 0.5, hop=hop, xray=1.0 if t < hop_t else 0.0, heart_k=alive, beat=beat)
    if hop > 20:
        for i in range(3): T.stroke([(hx - 120 + i*120, 1700 - hop*0.3), (hx - 140 + i*120, 1760)], lw=8, col='#ffffff', alpha=0.8)
    ice_block(T, 380, 1700, 560, 470, 1.0 - ease((u - 0.2)/1.4), melt=ease(u/1.4))
    T.cx, T.cy, T.z = 540, 960, 1.0
    icons = [('HEART', HEARTC, SEQ[0]), ('BRAIN', '#ff9ad5', SEQ[1]), ('LEGS', GREEN, SEQ[2])]
    for i, (w, col, ts) in enumerate(icons):
        k = back((t - ts)/0.25, 1.6)
        if k > 0:
            poll_chip(T.c, 200 + i*340, 470, f'{i + 1}. {w}', col, k)
    label(T.c, 'HEART FIRST!', 540, 300, 120, '#ffffff', -0.03, back((t - SEQ[0])/0.25, 1.6)) if t < hop_t else \
        label(T.c, 'HOP!', 540, 300, 170, GREEN, -0.05, back((t - hop_t)/0.25, 1.8))

def shots(K):
    STOP[0] = K.at(1, 0.42)
    SEQ[0] = K.at(5, 0.25); SEQ[1] = K.at(5, 0.6); SEQ[2] = K.at(5, 0.8)
    K.punch(0.0, 'FROZEN SOLID!', sub='STILL ALIVE?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_forest, sfx='swoop')
    K.custom(K.L(1), sh_heart, sfx='pop')
    K.custom(K.L(2), sh_sugar, sfx='chime')
    K.sfx += [(K.L(2) + 1.0, 'bubble', 0.2)]
    K.custom(K.L(3), sh_cells, sfx='swoop')
    K.sfx += [(K.L(3) + 0.6, 'tick', 0.18), (K.L(3) + 1.1, 'tick', 0.18), (K.L(3) + 1.6, 'tick', 0.18)]
    K.custom(K.L(4), sh_spring, sfx='chime')
    K.sfx += [(SEQ[1], 'pop2', 0.22), (SEQ[2], 'pop2', 0.22), (SEQ[2] + 0.5, 'boing', 0.3)]
    # heartbeat story: beats under line 1 until the heart stops; near-silence while frozen; beats again from HEART FIRST
    hb = []
    t = K.L(1) + 0.15
    while t < STOP[0] - 0.3:
        hb.append((t, 'heart', 0.55)); t += 0.8
    t = SEQ[0]
    while t < SEQ[2] + 0.3:
        hb.append((t, 'heart', 0.55)); t += 0.8
    EXTRA_SFX[:] = hb
    DROPS[:] = [(STOP[0], STOP[0] + 1.0)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(6)
    K.punch(t_end, 'FROZEN SOLID!', sub='STILL ALIVE?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 290, 1430, 'FROZEN FROG', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 290, 1570, 'SLEEPY BEAR', '#ff7a1a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'FROZEN SOLID' + frog in an ice block (shown in the video) + shocked Kiko + 'HEART STOPS!' sticker"""
    burst(c, W, H, 540, 1150, '#e6f6ff', '#1c6f9a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    frog(T, 0.3, 360, 1430, 1.3, face=1, frost=1.0, eye_open=0.15)
    ice_block(T, 380, 1500, 700, 600, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=1930, s=1.0, face=-1))
    big_text(c, 'FROZEN SOLID', 540, 240, 170, max_w=1010)
    big_text(c, 'STILL ALIVE?!', 540, 430, 170, hl=0, hl_col='#9fdcff', max_w=1010)
    emoji_burst(c, 800, 760, 200, 'NO PULSE!', '#ff3d5a', 0.12)
