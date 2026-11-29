"""EP22 - Why do fingers WRINKLE in water? (Short, WHY format with a late parallel-world twist, built with shortkit)
Format: WHY (everyday body mystery) + STILL TESTING verdict + portal test ("no-wrinkle world").
Topic family: senses / body (proven family: Tickle was the best WHY start). Last 2 Shorts were VS and IS IT TRUE?.
Gate score: curiosity 4 (everyone has seen pruney fingers, few know nerves do it), relatable 5 (every bath / swim),
visual 5 (fingertip folding as a vessel squeezes, tyre treads in rain), fact certainty 4 (cause is solid; the
grip purpose is honestly shown as still debated), freshness 3 (common question; our angle = nerve-damage clue +
two tests that disagree + a no-wrinkle parallel world) = 21/25.
Facts (checked, 2+ sources):
- Wrinkling is an active process: blood vessels under the fingertip skin constrict, controlled by the autonomic
  nervous system; it is not just the outer skin soaking up water (Newcastle University 2013 press release;
  Scientific American / Nature 2013; Live Science 2013).
- Since the 1930s doctors have known the effect does not occur when the nerves in the fingers are damaged
  (Scientific American / Nature 2013).
- Changizi et al. 2011 proposed wrinkles work like rain treads (a drainage network for grip); Smulders compared
  them with car-tyre treads (Scientific American; Newcastle; Live Science).
- Kareklas, Nettle & Smulders 2013 (Biology Letters, Newcastle University): after a 30-minute warm soak, 20
  volunteers moved wet objects 12% faster with wrinkled fingers; no difference for dry objects (Newcastle; Live Science).
- Haseleu et al. 2014 (PLoS One, n=40): wrinkles did not improve dexterity with wet objects or touch sensitivity
  (PubMed 24416318). So the purpose is still being tested -> honest STILL TESTING verdict.
Sources: Newcastle University press office (2013), Scientific American (reprint of Nature news, 2013), Live Science,
PubMed / PLoS One 2014. Health: general fact only, no medical advice. No real people, no brands; generic soap bar."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why do my fingers get all wrinkly in the bath?", gap=0.3),
    dict(who=N, text="Most people think the skin just soaks up water. Nope!", gap=0.3),
    dict(who=N, text="It's your nerves! They squeeze tiny blood vessels, so the skin folds.", gap=0.3),
    dict(who=N, text="Doctors noticed it back in the nineteen thirties. Fingers with damaged nerves stay smooth.",
         cap="Doctors noticed it back in the 1930s. Fingers with damaged nerves stay smooth.", gap=0.3),
    dict(who=K_, text="But why would my body do that?", gap=0.3),
    dict(who=N, text="One idea: they're rain treads, like on a tyre, for wet grip!", gap=0.3),
    dict(who=N, text="In one test, wrinkly fingers moved wet marbles twelve percent faster.",
         cap="In one test, wrinkly fingers moved wet marbles 12% faster.", gap=0.3),
    dict(who=N, text="Another test found no difference. Still being tested!", gap=0.35),
    dict(who=N, text="But in this parallel world, fingers never wrinkle.", gap=0.3),
    dict(who=K_, text="If the tread idea is right, my wet soap keeps escaping!", gap=0.35),
    dict(who=N, text="Wrinkly grip, or smooth fingers? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep22_wrinkly_fingers', our_set='room', par_set='room',
    title="Why Do Your Fingers WRINKLE in Water? \U0001F300 #Swirlverse",
    description=("Why do fingers get wrinkly in the bath? It's not just skin soaking up water! Your nerves squeeze "
                 "tiny blood vessels under your fingertips, so the skin folds. Doctors have known since the 1930s "
                 "that fingers with damaged nerves stay smooth. One idea: wrinkles are rain treads for wet grip. "
                 "In a 2013 test, wrinkly fingers moved wet marbles 12% faster, but a 2014 test found no difference, "
                 "so scientists are still testing. And in this parallel world, fingers never wrinkle... \U0001F9FC\n"
                 "Wrinkly grip or smooth fingers? Comment below \U0001F447\n\n"
                 "Real science: Newcastle University (Kareklas, Nettle & Smulders, Biology Letters 2013), "
                 "Changizi et al. 2011 (rain-tread idea), Haseleu et al. (PLoS One 2014). "
                 "Sources: Newcastle University, Scientific American / Nature, Live Science, PubMed.\n\n"
                 "#shorts #science #wrinklyfingers #bodyfacts #whyscience #swirlverse"),
    tags=['wrinkly fingers', 'why do fingers wrinkle in water', 'pruney fingers', 'fingers wrinkle bath',
          'body facts', 'human body', 'nervous system', 'science facts', 'why science', 'parallel world',
          'science shorts', 'swirlverse', 'animation'],
    topic='why fingers wrinkle in water / pruney fingers (nerves constrict blood vessels, damaged nerves = no wrinkles since 1930s, rain-tread grip idea, 12% faster wet marbles 2013 vs no effect 2014; no-wrinkle world)',
    category='senses / body',
    hook='kiko holds up wrinkly fingers cold open -> sponge myth NOPE -> nerve squeezes vessel -> 1930s clue -> treads -> 12% vs no difference -> STILL TESTING -> portal no-wrinkle world',
)
DROPS = []

SKINC, SKINS = '#ffd7b0', '#e8b088'

def finger_pts(x, y, w, h, n=10):
    """upright finger: bottom at y, rounded top"""
    r = w/2
    pts = [(x - r, y), (x - r, y - h + r)]
    pts += [(x + r*math.cos(math.pi + i*math.pi/n), y - h + r + r*math.sin(math.pi + i*math.pi/n)) for i in range(n + 1)]
    pts += [(x + r, y)]
    return pts

def hand(T, x, y, s, wr=0.0, t=0.0):
    """big open hand (palm toward camera). wr = wrinkle amount 0..1 on the fingertips"""
    fingers = ((-105, 62, 300), (-35, 66, 360), (35, 66, 380), (105, 60, 330))
    for (fx, fw, fh) in fingers:
        T.shape(finger_pts(x + fx*s, y - 150*s, fw*s, fh*s), SKINC, shadow=SKINS, shade_dir=(1, 0.2), shade_w=0.25, lw=max(4, 8*s))
    # thumb (tilted)
    th = [(x - 150*s + 0*s, y + 60*s), (x - 245*s, y - 90*s), (x - 260*s, y - 140*s), (x - 225*s, y - 170*s), (x - 185*s, y - 140*s), (x - 120*s, y - 40*s)]
    T.shape(th, SKINC, shadow=SKINS, shade_dir=(1, 0.2), shade_w=0.25, lw=max(4, 8*s))
    T.shape([(x - 150*s, y - 180*s), (x + 150*s, y - 180*s), (x + 155*s, y + 120*s), (x + 90*s, y + 220*s), (x - 100*s, y + 220*s), (x - 160*s, y + 100*s)],
            SKINC, shadow=SKINS, shade_dir=(1, 0.2), shade_w=0.25, lw=max(4, 8*s))
    if wr > 0.02:
        for (fx, fw, fh) in fingers:
            top = y - 150*s - fh*s
            for j in range(4):
                yy = top + (40 + j*26)*s; hw = fw*s*0.36
                pts = [(x + fx*s - hw + k*hw/4, yy + math.sin(k*1.6 + j)*9*s*wr) for k in range(9)]
                T.stroke(pts, lw=max(2, 4*s), col='#b9805a')

def drop(T, x, y, r):
    T.shape([(x, y - r*1.6), (x + r*0.9, y), (x + r*0.6, y + r*0.75), (x, y + r), (x - r*0.6, y + r*0.75), (x - r*0.9, y)], '#7fd0ff', lw=max(3, r*0.15))

def soap(T, x, y, s, rot=0.0):
    pts = [(-110, -60), (110, -60), (110, 60), (-110, 60)]
    cr, sr = math.cos(rot), math.sin(rot)
    P = [(x + (px*cr - py*sr)*s, y + (px*sr + py*cr)*s) for px, py in pts]
    T.shape(P, '#ffb3d9', shadow='#e98fbd', shade_dir=(1, 0.4), shade_w=0.3, lw=max(4, 7*s))
    for (bx, by, br) in ((-150, -90, 22), (140, -100, 16), (-60, -120, 12)):
        T.shape(ellipse_pts(x + bx*s, y + by*s, br*s, br*s, 16), '#ffffff', lw=4, alpha=0.9)

def sponge(T, x, y, s):
    T.shape(rect(x - 180*s, y - 110*s, 360*s, 220*s), '#ffe066', shadow='#f2c94c', shade_dir=(1, 0.3), shade_w=0.25, lw=8)
    for (dx, dy, r) in ((-110, -50, 18), (-20, 30, 22), (80, -40, 16), (120, 50, 20), (-90, 60, 14), (20, -70, 12)):
        T.shape(ellipse_pts(x + dx*s, y + dy*s, r*s, r*s, 14), '#e0b43a', lw=4)

def tyre(T, x, y, r, t):
    T.shape(ellipse_pts(x, y, r, r, 40), '#3b3b48', shadow='#24242e', shade_dir=(1, 0.4), shade_w=0.25, lw=8)
    T.shape(ellipse_pts(x, y, r*0.5, r*0.5, 30), '#c7d3df', lw=7)
    for i in range(16):
        a = i*math.pi/8 + tq(t)*0.8
        T.stroke([(x + math.cos(a)*r*0.72, y + math.sin(a)*r*0.72), (x + math.cos(a + 0.18)*r*0.97, y + math.sin(a + 0.18)*r*0.97)], lw=10, col='#1a1a22')

# ---------------------------------------------------------------- shots
def sh_cold(K, T, t, u):
    """room: Kiko (towel time) holds up a giant wrinkly hand, the question pops"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    K.nova(T, t, **pose('smug', 'hips', x=900))
    K.kiko(T, t, **pose('shock', 'arms_up', x=210, look=(0.7, -0.6)))
    hand(T, 560, 1230, 0.72, wr=1.0, t=t)
    for i in range(3):
        drop(T, 520 + i*110, 1420 + ((tq(t)*260 + i*90) % 200), 16)
    label(T.c, 'WHY DO FINGERS', 540, 300, 110, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'WRINKLE?!', 540, 450, 150, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.6))

def sh_sponge(K, T, t, u):
    """myth: skin is a sponge? big red X -> NOPE!"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t)
    sponge(T, 540, 1000, 1.6)
    for i in range(5):
        drop(T, 300 + i*120, 700 + ((tq(t)*300 + i*70) % 160), 22)
    label(T.c, 'SKIN = SPONGE?', 540, 360, 110, '#ffffff', -0.03, back(u/0.3, 1.4))
    k = back((u - 1.5)/0.25, 1.8)
    if u > 1.5:
        T.stroke([(300, 780), (780, 1220)], lw=46*k, col='#ff2d55'); T.stroke([(780, 780), (300, 1220)], lw=46*k, col='#ff2d55')
        label(T.c, 'NOPE!', 540, 1460, 200, '#ff2d55', 0.04, k)

def sh_nerve(K, T, t, u):
    """fingertip cross-section: a yellow nerve sparks, the red vessel squeezes thinner, the skin top folds"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#1f2a4a', '#2c3a63')
    sq = ease((u - 1.0)/1.6)
    # skin block with wavy top
    top = [(80 + i*23, 820 + math.sin(i*0.75)*55*sq) for i in range(41)]
    T.shape(top + [(1000, 1500), (80, 1500)], SKINC, shadow=SKINS, shade_dir=(0, 1), shade_w=0.25, lw=8)
    # vessel (squeezes)
    vh = 120*(1 - 0.6*sq)
    T.shape(rect(80, 1150 - vh/2, 920, vh), '#ff5a6e', shadow='#d13a4f', shade_dir=(0, 1), shade_w=0.3, lw=7)
    # nerve with travelling spark
    npts = [(80 + i*46, 1360 + math.sin(i*0.9)*20) for i in range(21)]
    T.stroke(npts, lw=16, col='#ffd43b')
    sx = 80 + ((u*500) % 920)
    T.glow(sx, 1360 + math.sin((sx - 80)/46*0.9)*20, 40, '#fff6b0')
    label(T.c, 'NERVES', 300, 1480, 70, '#ffd43b', -0.02, back((u - 0.2)/0.3, 1.4))
    label(T.c, 'SQUEEZE', 540, 330, 120, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'BLOOD VESSELS', 540, 480, 110, '#ff8fa0', 0.02, back((u - 0.5)/0.3, 1.5))
    if u > 2.4: kin(T.c, t, 'SKIN FOLDS!', K.S(2) + 2.4, 540, 680, 90, '#7dff9a', 0.03)

def sh_clue(K, T, t, u):
    """two hands after a soak: normal one wrinkly, damaged-nerve one smooth"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    hand(T, 290, 1250, 0.62, wr=1.0, t=t)
    hand(T, 800, 1250, 0.62, wr=0.0, t=t)
    label(T.c, '1930s CLUE', 540, 330, 120, '#ffd43b', -0.03, back(u/0.3, 1.4))
    label(T.c, 'NERVES OK', 290, 1460, 62, '#7dff9a', 0, back((u - 0.5)/0.3, 1.4))
    label(T.c, 'WRINKLES', 290, 1540, 54, '#ffffff', 0, back((u - 0.6)/0.3, 1.4))
    label(T.c, 'NERVE DAMAGED', 800, 1460, 56, '#ff8fa0', 0, back((u - 1.4)/0.3, 1.4))
    label(T.c, 'STAYS SMOOTH!', 800, 1540, 54, '#ffffff', 0, back((u - 1.5)/0.3, 1.4))

def sh_tread(K, T, t, u):
    """rain: a treaded tyre next to a wrinkly fingertip"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#1f2a4a', '#2c3a63')
    for i in range(14):
        rx = (i*83 + 40) % 1080; ry = (tq(t)*900 + i*137) % 1300 + 500
        T.stroke([(rx, ry), (rx - 12, ry + 50)], lw=6, col='#7fd0ff')
    tyre(T, 300, 1080, 210, t)
    T.shape(finger_pts(790, 1400, 230, 640, 14), SKINC, shadow=SKINS, shade_dir=(1, 0.2), shade_w=0.25, lw=8)
    for j in range(6):
        yy = 860 + j*52
        T.stroke([(700 + k*22.5, yy + math.sin(k*1.5 + j)*14) for k in range(9)], lw=6, col='#b9805a')
    label(T.c, 'RAIN TREADS?', 540, 340, 130, '#ffd43b', -0.03, back(u/0.3, 1.4))
    label(T.c, '= WET GRIP', 540, 1560, 96, '#ffffff', 0.02, back((u - 0.8)/0.3, 1.4))

def marbles_icon(T, t, u):
    for i in range(6):
        k = ease((u - 0.3 - i*0.12)/0.5)
        x = 180 + i*145; y = 1500 - math.sin(k*math.pi)*120
        T.shape(ellipse_pts(x, y, 46, 46, 20), ('#4fd8ff', '#ff4fa3', '#7dff9a', '#ffd43b')[i % 4], shadow='#2a2a3a', lw=6)
        T.dot(x - 14, y - 14, 10, '#ffffff')

def sh_slip(K, T, t, u):
    """parallel room: smooth-fingered Kiko, wet soap shoots out of his hands again and again"""
    T.cx, T.cy, T.z = 540, 1000, 1.05 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.nova(T, t, **pose('smug', 'present', x=930))
    K.kiko(T, t, **pose('shock', 'arms_up', x=280, look=(0.6, -0.8)))
    p = (u*0.9) % 1.0
    sx = 380 + 380*p; sy = 1180 - math.sin(p*math.pi)*260
    soap(T, sx, sy, 0.75, rot=p*6)
    drop(T, sx - 60, sy + 90, 14); drop(T, sx + 50, sy + 110, 12)
    label(T.c, 'SMOOTH FINGERS', 540, 330, 104, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'SLIP!', 540, 490, 150, '#ffd43b', 0.04, back((u - 0.3)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_sponge, sfx='swoop')
    K.custom(K.L(2), sh_nerve, sfx='blip')
    K.custom(K.L(3), sh_clue, sfx='swoop')
    K.kcu(K.L(4), par=False, emo='confused', gest='shrug')
    K.custom(K.L(5), sh_tread, sfx='swoop')
    K.stat(K.L(6), '12%', 'FASTER', sub='wet marbles, wrinkly fingers (2013 test)', count=(0, 12, '{:.0f}%'), icon=marbles_icon)
    K.verdict(K.L(7), 'STILL TESTING', col='#ffd43b', sub='a 2014 test found no difference')
    K.hook(K.L(8), portal_line=8, portal_f=0.5)
    K.arrive(tag_text='WORLD #22 · NO WRINKLES')
    K.custom(K.S(9) + 0.6, sh_slip, sfx='boing')
    K.end(K.L(10), poll=('WRINKLY GRIP', 'SMOOTH FINGERS'))

def thumbnail(c, K):
    """huge 'WRINKLY FINGERS?', giant wrinkly hand + shocked Kiko, 'IT'S NERVES!' sticker (all in the video)"""
    burst(c, W, H, 700, 1150, '#fff3c4', '#3a8fd8', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    hand(T, 720, 1420, 1.15, wr=1.0)
    for i in range(4): drop(T, 520 + i*130, 1820 - (i % 2)*60, 22)
    P = pose('shock', 'hands_head'); P.update(x=230, y=2300, s=1.7, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'WRINKLY', 540, 250, 190, max_w=1000)
    big_text(c, 'FINGERS?!', 540, 470, 200, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 280, 800, 190, "IT'S NERVES!", '#ff2d55', -0.12)
    arrow(c, 420, 900, 600, 960, '#ffd43b', 30)
