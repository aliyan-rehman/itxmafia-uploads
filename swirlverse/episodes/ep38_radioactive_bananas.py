"""EP38 - Are bananas REALLY radioactive? (Short, IS IT TRUE? format, TRUE! verdict + 'YOU are more radioactive' twist)
Format: IS IT TRUE? (13th). Mandatory K.punch frame-0 hook ('RADIOACTIVE?!' + glowing banana + clicking counter, fully visible
at 0.0 s) and a loop ending ('Still eating bananas?' flows back into frame 0). No portal.
Topic family: food / everyday physics (radiation), new. Today's earlier Shorts: snow / winter weather (07:30) and
animals / evolution (17:00).
Experiment (one variable): LENGTH ~30 s, the shortest Short yet (ep36 37 s, ep37 35 s), with a plot-twist line
('YOU are ~300 bananas') as the second-to-last beat.
Gate score: curiosity 5 ('my banana is radioactive?!'), relatable 5 (everyone eats bananas), visual 4 (glowing banana,
banana truck at a port alarm, you vs banana), fact certainty 5 (EPA, McGill OSS, BBC Science Focus, Wikipedia BED with
refs), freshness 2 -> 3 with the 'you are ~300 bananas' twist (the basic fact is covered by some channels) = 22/25.
Facts (checked, 2+ sources each):
- Bananas are slightly radioactive because of potassium; a small share of natural potassium is potassium-40
  (McGill OSS; Wikipedia 'Banana equivalent dose': 0.0117% of potassium is K-40; BBC Science Focus).
- One banana ~0.1 microsievert, a tiny dose; ~100 bananas = 1 day of natural background radiation (US EPA RadTown
  'Natural radioactivity in food'; Wikipedia BED).
- A truckload of bananas can cause a false alarm on port radiation portal monitors that look for smuggled nuclear
  material (Wikipedia BED; BBC Science Focus).
- Eating bananas does not build up radioactivity: the body keeps potassium steady and flushes the extra out within hours
  (McGill OSS; Wikipedia; BBC Science Focus).
- A typical adult body holds far more K-40 than a banana: ~280x (BBC Science Focus) to ~360x (Wikipedia: ~5,400 Bq body vs
  ~15 Bq banana) -> 'about 300 times'.
Sources: US EPA RadTown, McGill Office for Science and Society, BBC Science Focus, Wikipedia (Banana equivalent dose).
No real people, no brands (plain banana, no stickers or logos)."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait. Bananas are radioactive?", cap="Wait... BANANAS are RADIOACTIVE?!", gap=0.2),
    dict(who=N, text="True! They're full of potassium, and a tiny bit of it is radioactive potassium forty.",
         cap="TRUE! They're full of potassium, and a tiny bit of it is radioactive POTASSIUM-40.", gap=0.2),
    dict(who=N, text="A whole truck of bananas can even set off the radiation alarm at a port!",
         cap="A whole TRUCK of bananas can even set off the radiation ALARM at a port!", gap=0.2),
    dict(who=K_, text="So I have to stop eating them?", cap="So I have to STOP eating them?!", gap=0.2),
    dict(who=N, text="Nope! One banana is a super tiny dose, and your body flushes the extra right out.",
         cap="NOPE! One banana is a SUPER TINY dose, and your body flushes the extra right out.", gap=0.2),
    dict(who=N, text="Plot twist: your own body is about three hundred times more radioactive than a banana!",
         cap="Plot twist: YOUR body is about 300x more radioactive than a banana!", gap=0.3),
    dict(who=K_, text="Still eating bananas? Comment below. A new parallel world, every day.",
         cap="Still eating bananas? Comment below. A new parallel world, every day.", gap=1.3),
]
META = dict(
    id='ep38_radioactive_bananas', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Are Bananas REALLY Radioactive? \U0001F300 #Swirlverse",
    description=("Are bananas really radioactive? TRUE! Bananas are full of potassium, and a tiny bit of natural potassium "
                 "is radioactive potassium-40. A whole truckload of bananas can even set off the radiation alarms at a port! "
                 "But one banana is a super tiny dose (about 0.1 microsievert; about 100 bananas = 1 day of natural "
                 "background radiation), and your body keeps its potassium steady and flushes the extra out. Plot twist: "
                 "your own body is about 300 times more radioactive than a banana! \U0001F34C\n"
                 "Still eating bananas? Comment below \U0001F447\n\n"
                 "Sources: US EPA (RadTown: natural radioactivity in food), McGill Office for Science and Society, "
                 "BBC Science Focus, 'Banana equivalent dose'.\n\n"
                 "#shorts #science #bananas #radiation #funfacts #mythorfact #swirlverse"),
    tags=['are bananas radioactive', 'radioactive bananas', 'banana radiation', 'potassium 40', 'banana equivalent dose',
          'is it true', 'myth or fact', 'science facts', 'food science', 'radiation explained', 'science shorts',
          'swirlverse', 'animation'],
    topic='are bananas radioactive / banana radioactivity (potassium-40 is ~0.0117% of natural potassium; one banana ~0.1 microsievert, ~100 bananas = 1 day of natural background - EPA; a truckload can trip port radiation portal monitors; body keeps potassium steady, no build-up; adult body ~280-360x a banana -> about 300x)',
    category='food / everyday physics (radiation)',
    hook='K.punch RADIOACTIVE?! glowing banana + clicking counter at frame 0 -> kitchen question, counter clicking at the banana -> TRUE! stamp -> potassium board with one glowing K-40 -> banana truck at the port gate, ALARM! -> Kiko worried -> tiny dose meter + FLUSHED OUT -> plot twist: Kiko glows, YOU = ~300 BANANAS -> punch frame rebuilt with YES, STILL! / NO WAY! poll chips (loop=True, last frame = frame 0)',
)
DROPS = []

BY, BY2, BTIP = '#ffd84a', '#e8b42a', '#5a4a2a'
GLOW = '#b6ff5a'

# ------------------------------------------------------------------ props
def banana(T, x, y, s=1.0, rot=0.0, glow=False, t=0.0):
    """original toon banana: thick crescent with brown tips (no stickers / brands)"""
    if glow:
        T.glow(x, y, 260*s*(1 + 0.05*math.sin(t*8)), GLOW, rings=((1.5, 0.22), (1.15, 0.38)))
    cr, sr = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px*cr - py*sr)*s, y + (px*sr + py*cr)*s)
    n = 26
    outer = [P(300*math.cos(a), -60 + 300*math.sin(a)*0.62) for a in [math.pi*(0.12 + 0.76*k/n) for k in range(n + 1)]]
    inner = [P(255*math.cos(a), -40 + 255*math.sin(a)*0.18) for a in [math.pi*(0.88 - 0.76*k/n) for k in range(n + 1)]]
    T.shape(outer + inner, BY, shadow=BY2, shade_dir=(0, 1), shade_w=0.3, lw=9*s)
    # ridge line
    T.stroke([P(285*math.cos(a), -50 + 280*math.sin(a)*0.40) for a in [math.pi*(0.2 + 0.6*k/16) for k in range(17)]], lw=5*s, col=BY2)
    # tips
    a0, a1 = outer[0], inner[-1]
    T.shape(ellipse_pts((a0[0] + a1[0])/2, (a0[1] + a1[1])/2, 16*s, 16*s), BTIP, lw=5*s)
    b0, b1 = outer[-1], inner[0]
    T.shape([b0, b1, ((b0[0] + b1[0])/2 - 40*s*cr, (b0[1] + b1[1])/2 - 40*s*sr - 30*s)], '#8a7a3a', lw=6*s)

def trefoil(T, x, y, r, col='#ffd43b', ink='#1d1420'):
    """generic radiation warning symbol"""
    T.shape(ellipse_pts(x, y, r, r), col, lw=8)
    for i in range(3):
        a = -math.pi/2 + i*2*math.pi/3
        pts = [(x, y)] + [(x + r*0.85*math.cos(a + d), y + r*0.85*math.sin(a + d)) for d in [(-0.5 + k/10)*1.05 for k in range(11)]]
        T.shape(pts, ink, lw=0, line=False)
    T.shape(ellipse_pts(x, y, r*0.2, r*0.2), col, lw=0, line=False)
    T.shape(ellipse_pts(x, y, r*0.14, r*0.14), ink, lw=0, line=False)

def counter(T, t, x, y, s=1.0, needle=0.5):
    """toon radiation counter: box + dial + wand; needle jitters (clicks)"""
    T.shape(rect(x - 120*s, y - 90*s, 240*s, 180*s), '#ffb13b', shadow='#d68a1e', lw=8*s)
    T.shape(ellipse_pts(x, y - 10*s, 80*s, 60*s), '#fff6dc', lw=6*s)
    a = math.pi*(1.1 + 0.8*needle) + 0.12*math.sin(t*37)*math.sin(t*11)
    T.stroke([(x, y + 30*s), (x + 80*s*math.cos(a), y + 30*s + 80*s*math.sin(a))], lw=7*s, col='#e0303a')
    T.stroke([(x + 120*s, y + 20*s), (x + 200*s, y + 60*s), (x + 260*s, y - 40*s)], lw=14*s, col='#3a3a48')
    T.shape(rect(x + 230*s, y - 110*s, 60*s, 90*s), '#5b5b6e', lw=6*s)

def zaps(T, t, x, y, r, n=6, col=GLOW):
    for i in range(n):
        if int(t*12 + i*5) % 4: continue
        a = i*2.1 + int(t*12)*0.7
        T.stroke([(x + r*math.cos(a), y + r*math.sin(a)), (x + (r + 60)*math.cos(a + 0.08), y + (r + 60)*math.sin(a + 0.08)),
                  (x + (r + 110)*math.cos(a - 0.05), y + (r + 110)*math.sin(a - 0.05))], lw=8, col=col)

def banana_hero(T, t, x, y, k):
    """punch hero: big glowing banana with zaps + trefoil + clicking counter"""
    banana(T, x - 60, y + 20, 1.05*k, -0.25, glow=True, t=t)
    zaps(T, t, x - 60, y + 20, 280)
    trefoil(T, x + 290, y - 230, 85)
    counter(T, t, x - 330, y + 330, 0.9, needle=0.9)

# ------------------------------------------------------------------ shots
def sh_question(K, T, t, u):
    """kitchen: banana on the table, counter pointed at it, needle jumping; question on screen"""
    T.cx, T.cy, T.z = 540, 1000, 1.08 - 0.05*ease(u/2.0)
    K.world(T, t, False)
    banana(T, 500, 800, 0.5, -0.1, glow=True, t=t)
    zaps(T, t, 500, 800, 150, 4)
    counter(T, t, 850, 800, 0.55, needle=0.85)
    K.nova(T, t, **pose('excited', 'finger_up'))
    K.kiko(T, t, **pose('shock', 'point', look=(-0.6, -0.4)))
    label(T.c, 'BANANAS', 560, 300, 140, '#ffd84a', -0.04, 1.0)
    label(T.c, 'RADIOACTIVE?!', 560, 450, 110, GLOW, 0.03, 1.0)

def sh_potassium(K, T, t, u):
    """board: banana full of K atoms, one K-40 glows and zaps"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#1f2a44', '#2b3a5e')
    banana(T, 540, 1060, 1.25, -0.15)
    pts = [(260, 980), (390, 1130), (520, 1180), (660, 1150), (790, 1050), (330, 1060), (600, 1080), (450, 1060)]
    for i, (ax, ay) in enumerate(pts):
        k = back((u - 0.1 - i*0.08)/0.25, 1.6)
        if k <= 0: continue
        hot = (i == 6)
        if hot and u > 1.4:
            T.glow(ax, ay, 90, GLOW, rings=((1.6, 0.18), (1.2, 0.25)))
            zaps(T, t, ax, ay, 60, 5)
        T.shape(ellipse_pts(ax, ay, 44*k, 44*k), GLOW if (hot and u > 1.4) else '#9fd4ff', lw=6)
        label(T.c, 'K', ax, ay + 18, 46*k, '#1d1420', 0, 1, FONT, 0)
    label(T.c, 'POTASSIUM', 540, 330, 130, '#9fd4ff', -0.03, back((u - 0.2)/0.3, 1.6))
    if u > 1.4:
        label(T.c, 'POTASSIUM-40', 540, 1500, 100, GLOW, 0.03, back((u - 1.4)/0.3, 1.6))
        label(T.c, 'A TINY BIT IS RADIOACTIVE', 540, 1640, 54, '#ffffff', 0, back((u - 1.7)/0.3, 1.4), FONT, 10)

def truck(T, x, y, s=1.0):
    T.shape(rect(x - 380*s, y - 330*s, 520*s, 300*s), '#e6e2da', shadow='#c4bdb0', lw=9*s)
    for i in range(4):
        for j in range(2):
            banana(T, x - 300*s + i*120*s, y - 230*s + j*110*s, 0.22*s, 0.2*(i % 2) - 0.1)
    T.shape(rect(x + 150*s, y - 240*s, 200*s, 210*s), '#3a8fd8', shadow='#2b6aa3', lw=9*s)
    T.shape(rect(x + 230*s, y - 215*s, 100*s, 80*s), '#bfe6ff', lw=6*s)
    for wx in (x - 260*s, x + 40*s, x + 260*s):
        T.shape(ellipse_pts(wx, y - 20*s, 55*s, 55*s), '#2a2630', lw=7*s)
        T.dot(wx, y - 20*s, 20*s, '#9a96a6')

def sh_port(K, T, t, u):
    """port gate: banana truck rolls between two detector pillars, red lights flash ALARM!"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-200, -200, 1500, 1300), '#7cc4f0'); T.flat(rect(-200, 1100, 1500, 1200), '#8a8f99')
    for i in range(5): T.flat(rect(-100 + i*300, 1300, 150, 24), '#f1f1f1')
    for cx_, col in ((420, '#ff7a3b'), (760, '#3ab0a0')):     # stacked containers in the back
        T.shape(rect(cx_ - 130, 960, 260, 140), col, lw=7); T.shape(rect(cx_ - 130, 820, 260, 140), mixc(col, '#ffffff', 0.25), lw=7)
    tx = -500 + 1050*ease(u/1.1)
    truck(T, tx, 1350, 1.0)
    alarm = u > 1.0
    for px in (110, 970):
        T.shape(rect(px - 45, 760, 90, 600), '#dcdce4', shadow='#b0b0bc', lw=8)
        on = alarm and int(t*8) % 2 == 0
        T.shape(ellipse_pts(px, 720, 55, 55), '#ff2d40' if on else '#7a2a30', lw=7)
        if on: T.glow(px, 720, 90, '#ff5060', rings=((1.8, 0.2),))
    label(T.c, 'RADIATION CHECK', 540, 300, 80, '#ffffff', 0, 1, FONT, 10)
    if alarm:
        label(T.c, 'ALARM!', 540, 470, 190, '#ff2d40', -0.05 + 0.03*math.sin(t*20), back((u - 1.0)/0.25, 1.8))
        if u > 1.7:
            label(T.c, 'IT WAS BANANAS!', 540, 1520, 100, '#ffd84a', 0.03, back((u - 1.7)/0.3, 1.6))

def sh_tiny(K, T, t, u):
    """dose meter barely moves for one banana -> TINY DOSE!, then kidney flush arrow -> FLUSHED OUT!"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#1d3b2c', '#28513d')
    banana(T, 300, 760, 0.55, -0.2)
    # meter
    T.shape(ellipse_pts(760, 780, 210, 210, 60, math.pi, 2*math.pi) + [(970, 780), (550, 780)], '#fff6dc', lw=8)
    for i in range(9):
        a = math.pi + i*math.pi/8
        T.stroke([(760 + 170*math.cos(a), 780 + 170*math.sin(a)), (760 + 200*math.cos(a), 780 + 200*math.sin(a))], lw=6, col='#1d1420')
    T.shape(ellipse_pts(760, 780, 210, 210, 20, math.pi*1.75, 2*math.pi) + [(760, 780)], '#ff8fa3', lw=0, line=False, alpha=0.7)
    a = math.pi + 0.05 + 0.02*math.sin(t*30)
    T.stroke([(760, 780), (760 + 180*math.cos(a), 780 + 180*math.sin(a))], lw=10, col='#e0303a')
    label(T.c, 'TINY DOSE!', 540, 380, 150, '#7dff9a', -0.04, back((u - 0.2)/0.3, 1.6))
    if u > 1.8:
        k = back((u - 1.8)/0.3, 1.5)
        for i in range(3):
            ax = 300 + i*240
            T.stroke([(ax, 1180), (ax, 1420)], lw=26, col='#7fd0ff')
            T.shape([(ax - 50, 1400), (ax + 50, 1400), (ax, 1470)], '#7fd0ff', lw=6)
        label(T.c, 'EXTRA FLUSHED OUT!', 540, 1620, 96*k, '#ffffff', 0.03, 1.0)

def sh_twist(K, T, t, u):
    """plot twist: tiny banana vs Kiko glowing, '~300 BANANAS' counter"""
    T.cx, T.cy, T.z = 540, 980, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    g = ease((u - 0.5)/0.6)
    if g > 0:
        T.glow(700, 1250, 520*g, GLOW, rings=((1.3, 0.25), (1.0, 0.4)))
    K.kiko(T, t, **pose('shock', 'hands_head', x=700, y=1800, s=1.05, look=(-0.4, -0.3)))
    banana(T, 220, 1250, 0.35, -0.2, glow=True, t=t)
    label(T.c, 'BANANA', 220, 1430, 60, '#ffd84a', 0, 1, FONT, 8)
    label(T.c, 'PLOT TWIST:', 540, 250, 100, '#ffffff', -0.03, back(u/0.3, 1.6))
    v = 300*ease((u - 0.3)/1.2)
    label(T.c, 'YOU = %d' % max(1, v) if u < 1.5 else 'YOU = ~300', 540, 420, 140, GLOW, 0.03, back((u - 0.25)/0.3, 1.6))
    label(T.c, 'BANANAS!', 540, 570, 120, '#ffd84a', -0.02, back((u - 0.7)/0.3, 1.6))

def shots(K):
    K.punch(0.0, 'RADIOACTIVE?!', sub='YOUR BANANA!', hero=banana_hero, bg=('#7a3cff', '#140a2a'))
    K.custom(1.2, sh_question, sfx='swoop')
    K.verdict(K.L(1), 'TRUE!', col='#3ddc84', sub='BANANAS ARE A TINY BIT RADIOACTIVE')
    K.custom(K.at(1, 0.3), sh_potassium, sfx='pop')
    K.custom(K.L(2), sh_port, sfx='swoop')
    K.kcu(K.L(3), par=False, emo='worried', gest='hands_head')
    K.custom(K.L(4), sh_tiny, sfx='pop')
    K.custom(K.L(5), sh_twist, sfx='whistle_up')
    # LOOP ending (2026-12-04 rule): rebuild the punch frame; the punch eases back to its exact frame-0 state at the end,
    # with the poll chips bottom-left, clear of Kiko, the hero and the caption.
    t_end = K.L(6)
    PUNCH_BG = ('#7a3cff', '#140a2a')
    K.punch(t_end, 'RADIOACTIVE?!', sub='YOUR BANANA!', hero=banana_hero, bg=PUNCH_BG)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))   # zoom/shake run backwards -> last frame == frame 0
        f_punch(T, back_t)
        u = t - t_shot
        poll_chip(T.c, 300, 1410, 'YES, STILL!', '#ff4fa3', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 300, 1550, 'NO WAY!', '#3a8fd8', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def _ticks(t0, t1, rate):
    out, t = [], t0
    while t < t1:
        out.append((round(t, 3), 'tick', 0.16)); t += 1.0/rate*(0.6 + 0.8*((t*7.31) % 1))
    return out
EXTRA_SFX = _ticks(0.05, 1.15, 9) + _ticks(1.3, 3.0, 5)

def thumbnail(c, K):
    """'RADIOACTIVE BANANAS?!' + glowing banana + counter (in the video) + 'TRUE!' sticker + shocked Kiko"""
    burst(c, W, H, 540, 1100, '#e9ffd0', '#4a2a9a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    banana(T, 520, 1000, 1.1, -0.25, glow=True, t=0.3)
    zaps(T, 0.0, 520, 1000, 300)
    counter(T, 0.3, 200, 1350, 0.9, needle=0.9)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=760, y=1980, s=0.95, look=(-0.3, -0.4)))
    big_text(c, 'RADIOACTIVE', 540, 230, 150, max_w=1010)
    big_text(c, 'BANANAS?!', 540, 410, 170, hl=0, hl_col='#ffd84a', max_w=1010)
    emoji_burst(c, 860, 640, 120, 'TRUE!', '#2fbf6a', 0.12)
