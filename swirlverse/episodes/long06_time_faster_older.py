"""LONG06 - Why does time go faster as you get older? (WHY format, with a parallel-world test)
Research gate (2026-11-29): curiosity 5, relatable 5, visual 4, certainty 4, freshness 3 = 21/25.
Fresh angle: the 'same-day world' parallel test (a year with nothing new squeezes into one memory) + the holiday paradox.
Facts and sources:
- Wittmann & Lehnhoff 2005, Psychological Reports 97: 921-935 (LMU Munich): 499 people aged 14-94. For the last hour,
  week or month there was no age difference; for 'the last 10 years' felt speed rose with age, peaking around 50, then
  stayed steady (Scientific American, 'Why Does Time Fly as We Get Older?'; Friedman & Janssen 2010 found the same pattern).
- Ratio idea (Paul Janet, 1877): for a 5-year-old one year is 20% of their life, for a 50-year-old 2% (Scientific American;
  arithmetic).
- Memory / novelty: we judge time by memorable events; routine days 'smooth themselves out' (William James 1890, via
  Scientific American).
- Holiday paradox (Claudia Hammond, 'Time Warped', BPS Annual Conference 2012): holidays feel fast at the time but long
  looking back; we judge time prospectively and retrospectively (ScienceDaily / British Psychological Society 2012;
  The Marginalian 2013).
- Adrian Bejan (Duke engineer), 'Why the Days Seem Shorter as We Get Older', European Review 2019: the rate of acquiring
  and processing mental images decreases with age (Cambridge Core European Review; Duke release via Neuroscience News 2019).
  Presented in the video as 'one engineer's idea', not settled science.
Original cast only. The same-day world is imagined and labelled as a parallel world."""
LINES = [
 {"who": "KIKO", "text": "Nova! When I was five, summer holidays lasted forever. This year? Gone in a blink!", "gap": 0.4, "ch": 1},
 {"who": "NOVA", "text": "Grandpa says the same thing. He says whole years just fly by now.", "gap": 0.4, "ch": 1},
 {"who": "KIKO", "text": "So is time actually speeding up?!", "gap": 0.4, "ch": 1},
 {"who": "NOVA", "text": "The clock isn't. But your brain might feel like it is. Let's find out.", "gap": 0.9, "ch": 1},
 {"who": "NOVA", "text": "In our world, scientists in Germany asked about five hundred people, aged fourteen to ninety four, how fast time felt.", "gap": 0.35, "ch": 2,
  "cap": "In our world, scientists in Germany asked about 500 people, aged 14 to 94, how fast time felt."},
 {"who": "NOVA", "text": "For the last hour, or the last week, every age gave about the same answer.", "gap": 0.35, "ch": 2},
 {"who": "NOVA", "text": "But the last ten years? The older people were, the faster those years seemed, rising until about age fifty.", "gap": 0.35, "ch": 2,
  "cap": "But the last 10 years? The older people were, the faster those years seemed, rising until about age 50."},
 {"who": "KIKO", "text": "So it's the big chunks of time that shrink!", "gap": 0.35, "ch": 2},
 {"who": "NOVA", "text": "Exactly. And scientists have a few ideas why.", "gap": 0.9, "ch": 2},
 {"who": "NOVA", "text": "Idea one: the ratio. For a five year old, one year is twenty percent of their whole life.", "gap": 0.35, "ch": 3,
  "cap": "Idea one: the ratio. For a 5-year-old, one year is 20% of their whole life."},
 {"who": "NOVA", "text": "For a fifty year old, one year is only two percent.", "gap": 0.35, "ch": 3,
  "cap": "For a 50-year-old, one year is only 2%."},
 {"who": "KIKO", "text": "So my year is a giant slice of cake, and Grandpa's is a tiny crumb?", "gap": 0.4, "ch": 3},
 {"who": "NOVA", "text": "Idea two: memories. New things leave lots of memories. Same old days blur into one.", "gap": 0.35, "ch": 3},
 {"who": "NOVA", "text": "Idea three, from one engineer: older brains may take in fewer mental snapshots every second.", "gap": 0.35, "ch": 3},
 {"who": "KIKO", "text": "So my brain is a camera, and Grandpa's camera clicks a bit slower. Got it.", "gap": 0.9, "ch": 3},
 {"who": "NOVA", "text": "But in this parallel world... every single day is exactly the same. Same breakfast. Same road. Same everything.", "gap": 0.4, "ch": 4},
 {"who": "KIKO", "text": "Toast again? Wait. Is it Monday... or still Monday?", "gap": 0.4, "ch": 4},
 {"who": "NOVA", "text": "With nothing new to remember, a whole year squeezes into one blurry memory.", "gap": 0.4, "ch": 4},
 {"who": "KIKO", "text": "It feels like my birthday was last week. But it was a year ago!", "gap": 0.9, "ch": 4},
 {"who": "NOVA", "text": "But here's the catch. Time plays tricks in two directions.", "gap": 0.35, "ch": 5},
 {"who": "NOVA", "text": "A fun holiday flies by while you're on it. But looking back, it feels long. Psychologists call it the holiday paradox.", "gap": 0.35, "ch": 5},
 {"who": "NOVA", "text": "And a boring wait drags on right now, but later, it leaves almost nothing in your memory.", "gap": 0.35, "ch": 5},
 {"who": "KIKO", "text": "So boring days are slow and short at the same time? Rude.", "gap": 0.9, "ch": 5},
 {"who": "NOVA", "text": "Here's the good side. You can stretch your years.", "gap": 0.35, "ch": 6},
 {"who": "NOVA", "text": "Try new places, new hobbies, even a new way home. Every first makes a fresh memory.", "gap": 0.35, "ch": 6},
 {"who": "KIKO", "text": "So adventure is basically a time machine!", "gap": 0.35, "ch": 6},
 {"who": "NOVA", "text": "A memory machine. And that's the next best thing.", "gap": 0.9, "ch": 6},
 {"who": "NOVA", "text": "So... would you live in the same-day world, cozy but super fast? Or a brand new world, every day?", "gap": 0.4, "ch": 7},
 {"who": "KIKO", "text": "Brand new! Every single day!", "gap": 0.45, "ch": 7},
 {"who": "NOVA", "text": "What would you pick? Comment below. A new parallel world, every day.", "gap": 1.8, "ch": 7},
]
CHAPTERS = {1: 'Gone in a blink', 2: 'Is it real?', 3: 'Three ideas', 4: 'The same-day world',
            5: 'The holiday paradox', 6: 'How to stretch a year', 7: 'Your turn'}
META = dict(id='long06_time_faster_older', title='Why Does Time Go FASTER as You Get Older? \U0001F300 Swirlverse',
    description=("Kiko's summer was gone in a blink, and Grandpa says whole years fly by. Is time really speeding up?\n"
                 "Real science first: a survey of about 500 people aged 14 to 94 found the last hour or week felt the same at every age, "
                 "but the last 10 years felt faster the older people were (rising until about 50). Then three ideas why: the ratio "
                 "(one year is 20% of a 5-year-old's life but 2% of a 50-year-old's), memories (new things leave more of them), and one "
                 "engineer's idea that older brains take in fewer mental snapshots. Then we test it in a parallel world where every day "
                 "is exactly the same... plus the holiday paradox and how to stretch your years.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: Wittmann & Lehnhoff 2005, Psychological Reports (via Scientific American); Claudia Hammond, British "
                 "Psychological Society 2012 (holiday paradox); Bejan 2019, European Review (Duke University); William James 1890.\n\n"
                 "#whyfacts #timeperception #psychology #science #swirlverse"),
    tags=['why does time go faster as you get older', 'time perception', 'why time flies', 'holiday paradox',
          'psychology facts', 'brain facts', 'parallel world', 'what if', 'science for everyone', 'swirlverse'])
THINK = (5, 6)
# ===== SHOTS =====
from longkit import *

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'

def clock(T, x, y, r, t, speed=1.0, wings=0.0, face='#ffffff'):
    if wings > 0.01:
        for sx in (-1, 1):
            fl = 0.3*math.sin(t*14)
            pts = [(x + sx*r*0.8, y - r*0.2)]
            for k in range(5):
                a = -0.2 - k*0.28 + fl
                pts.append((x + sx*(r*0.8 + r*1.3*wings*math.cos(a)), y - r*0.2 + r*1.3*wings*math.sin(a)))
            pts.append((x + sx*r*0.8, y + r*0.2))
            T.shape(pts, '#ffffff', shadow='#d6d3e6', shade_dir=(0, 1), shade_w=0.3, lw=6)
    T.shape(ellipse_pts(x, y, r*1.08, r*1.08, 36), '#ff6f9a', lw=7)
    T.shape(ellipse_pts(x, y, r, r, 36), face, lw=6)
    for k in range(12):
        a = k*math.pi/6
        T.stroke([(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a)), (x + r*0.9*math.cos(a), y + r*0.9*math.sin(a))], lw=5)
    am = t*speed*2.0; ah = t*speed*0.25
    T.stroke([(x, y), (x + r*0.75*math.sin(am), y - r*0.75*math.cos(am))], lw=8)
    T.stroke([(x, y), (x + r*0.5*math.sin(ah), y - r*0.5*math.cos(ah))], lw=11)
    T.dot(x, y, r*0.08)

def cal_page(T, c, x, y, w, txt, rot=0.0, col='#ff3b5c'):
    cs, sn = math.cos(rot), math.sin(rot)
    P = lambda px, py: (x + px*cs - py*sn, y + px*sn + py*cs)
    h = w*1.1
    T.shape([P(-w/2, -h/2), P(w/2, -h/2), P(w/2, h/2), P(-w/2, h/2)], '#ffffff', lw=6)
    T.shape([P(-w/2, -h/2), P(w/2, -h/2), P(w/2, -h/2 + h*0.25), P(-w/2, -h/2 + h*0.25)], col, lw=6)
    X, Y = T.xf(P(0, h*0.12))
    label(c, txt, X, Y, w*0.38*T.z, '#2a2140', rot, 1.0, 'Luckiest Guy', 4)

def pie(T, x, y, r, frac, col, t=0.0):
    T.shape(ellipse_pts(x, y, r, r, 48), '#2a2140', lw=7)
    if frac > 0.001:
        a0 = -math.pi/2
        pts = [(x, y)] + [(x + r*math.cos(a0 + 2*math.pi*frac*k/30), y + r*math.sin(a0 + 2*math.pi*frac*k/30)) for k in range(31)]
        T.shape(pts, col, lw=7)

def camera(T, x, y, s=1.0, flash_k=0.0):
    T.shape(rect(x - 150*s, y - 90*s, 300*s, 190*s), '#3a3a55', shadow='#24243a', shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.shape(rect(x - 70*s, y - 130*s, 110*s, 45*s), '#3a3a55', lw=6)
    T.shape(ellipse_pts(x, y + 5*s, 68*s, 68*s, 30), '#9fb4ff', lw=7)
    T.shape(ellipse_pts(x, y + 5*s, 38*s, 38*s, 24), '#2a2140', lw=5)
    T.dot(x - 14*s, y - 10*s, 9*s, '#ffffff')
    if flash_k > 0.01: T.glow(x + 100*s, y - 60*s, 60*s*flash_k, '#fff6a8')

def snapshot(T, x, y, w, rot, col):
    cs, sn = math.cos(rot), math.sin(rot)
    P = lambda px, py: (x + px*cs - py*sn, y + px*sn + py*cs)
    T.shape([P(-w/2, -w/2), P(w/2, -w/2), P(w/2, w/2 + w*0.18), P(-w/2, w/2 + w*0.18)], '#ffffff', lw=5)
    T.shape([P(-w*0.42, -w*0.42), P(w*0.42, -w*0.42), P(w*0.42, w*0.42), P(-w*0.42, w*0.42)], col, lw=4)

def toast(T, x, y, s=1.0):
    T.shape(ellipse_pts(x - 40*s, y - 80*s, 60*s, 50*s, 20) + ellipse_pts(x + 40*s, y - 80*s, 60*s, 50*s, 20) + rect(x - 95*s, y - 80*s, 190*s, 170*s), '#e0a35c', line=False)
    T.shape(rect(x - 95*s, y - 80*s, 190*s, 170*s), '#e0a35c', lw=7)
    T.shape(ellipse_pts(x - 40*s, y - 85*s, 60*s, 48*s, 20, math.pi, 2*math.pi), '#e0a35c', lw=7)
    T.shape(ellipse_pts(x + 40*s, y - 85*s, 60*s, 48*s, 20, math.pi, 2*math.pi), '#e0a35c', lw=7)
    T.shape(rect(x - 75*s, y - 60*s, 150*s, 130*s), '#ffe0a3', line=False)

def suitcase(T, x, y, s=1.0):
    T.shape(rect(x - 130*s, y - 100*s, 260*s, 190*s), '#ff8f3a', shadow='#e06e1a', shade_dir=(1, 0), shade_w=0.25, lw=7)
    T.shape(rect(x - 40*s, y - 140*s, 80*s, 45*s), None, lw=8)
    for k in (-1, 1): T.stroke([(x + k*70*s, y - 100*s), (x + k*70*s, y + 90*s)], lw=6, col='#c95412')

def sh_grandpa(T, t, t0, extra=None, prop=None):
    u = t - t0
    cam(T, 960, 560, 1.0 + 0.02*u); room(T, t)
    P = dict(t=t, x=1250, y=FLOOR + 140, s=0.95, face=-1, look=(-0.7, -0.2), brow=0.4, sm=0.5, armF=((-160, -120), 30))
    if extra: P.update(extra)
    draw_adult(T, P, GRANDPA)
    draw_nova(T, nova_talk(t, dict(x=560, y=FLOOR + 140, s=0.95, face=1, look=(0.8, 0), brow=0.5, sm=0.4)))
    if prop: prop(T, t, u)

# ---------- chapter 1: gone in a blink
def sh_blink(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.02*u); room(T, t)
    draw_nova(T, nova_talk(t, dict(x=560, y=FLOOR + 140, s=0.95, face=1, look=(0.8, 0.1), brow=0.4, sm=0.3)))
    draw_kiko(T, kiko_talk(t, dict(x=1320, y=FLOOR + 150, s=0.95, face=-1, look=(-0.6, -0.3), brow=-0.6, sm=-0.4, er=48,
                                    armF=((-150, -220), 20), armB=((150, -220), -20), jit=jitter(t, 2))))
    months = ['JUN', 'JUL', 'AUG']
    for i, m in enumerate(months):
        v = clamp((u - 2.6 - i*0.35)/0.9)
        if v <= 0: cal_page(T, c, 960, 300, 170, m, 0.0); continue
        cal_page(T, c, 960 + 900*ease(v)*(1 if i % 2 else -1), 300 - 380*ease(v), 170, m, v*3)
    if u > 3.6: kin(c, t, 'GONE IN A BLINK!', t0 + 3.6, 960, 120, 76, PINK, -0.02)

def sh_grandpa_years(T, t, t0):
    def prop(T, t, u):
        for i in range(5):
            v = ((u*0.6 + i/5) % 1)
            cal_page(T, T.c, 200 + 1500*v, 220 + 60*math.sin(v*6 + i), 120, str(2020 + i), v*2.0, '#3a8fd8')
        kin(T.c, t, 'YEARS FLY BY', t0 + 1.0, 960, 120, 76, GOLD, 0.02)
    sh_grandpa(T, t, t0, extra=dict(sm=0.7, brow=0.6, look=(-0.4, -0.5)), prop=prop)

def sh_speeding(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, extra=dict(brow=0.9, sm=-0.5, o=0.7, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10)))
    clock(T, 1440, 330, 80, t, 6.0 + 6*u)
    kin(c, t, 'SPEEDING UP?!', t0 + 0.4, 1500, 560, 70, PINK, 0.04)

def sh_time_flies(T, t, t0):
    def extra(T, t, u):
        clock(T, 960, 260 - 18*math.sin(t*3), 90, t, 1.0, wings=back((u - 0.3)/0.4, 1.4))
        kin(T.c, t, 'TIME FLIES?', t0 + 0.8, 960, 430, 70, MINT, -0.03)
    sh_twoshot(T, t, t0, np_=dict(brow=0.8, sm=0.7, armF=((-200, -160), 30)), kp=dict(brow=0.7, sm=0.3, er=46, look=(-0.4, -0.5)), extra_draw=extra)

# ---------- chapter 2: is it real?
def sh_survey(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t)
    label(c, '~500 PEOPLE', W/2, 170, 100, GOLD, 0, back((u - 0.2)/0.3, 1.5))
    for i in range(30):
        r, q = divmod(i, 10)
        k = back((u - 0.6 - i*0.03)/0.25, 1.4)
        if k <= 0.01: continue
        col = mixc('#7dff9a', '#c9d2de', q/9)
        person_icon(T, 380 + q*130, 450 + r*130, 2.2*k + 0.01, col)
    if u > 3.0:
        label(c, 'AGE 14', 380, 820, 50, MINT, 0, back((u - 3.0)/0.3, 1.5))
        label(c, 'AGE 94', 1550, 820, 50, '#c9d2de', 0, back((u - 3.3)/0.3, 1.5))
    if u > 4.5: label(c, 'HOW FAST DOES TIME FEEL?', W/2, 290, 56, '#ffffff', 0, back((u - 4.5)/0.3, 1.5), FONT, 10)

def bars(T, c, u, vals, title, col, t0d=0.4):
    x0 = 420
    for i, (lab, v) in enumerate(vals):
        k = ease((u - t0d - i*0.25)/0.8)
        x = x0 + i*280; h = 520*v*k
        T.shape(rect(x - 80, 900 - h - 1, 160, h + 1), col, lw=6)
        label(c, lab, x, 960, 44, '#ffffff', 0, 1.0, FONT, 9)
    label(c, title, W/2, 190, 84, col, 0, back((u - 0.1)/0.3, 1.5))

def sh_same_answer(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#1f2a4a', '#2c3a63')
    bars(T, c, u, [('AGE 15', 0.5), ('AGE 30', 0.5), ('AGE 50', 0.5), ('AGE 70', 0.5), ('AGE 90', 0.5)], 'LAST HOUR / WEEK', SKYB)
    if u > 2.4: kin(c, t, 'ALL THE SAME', t0 + 2.4, W/2, 330, 66, '#ffffff', -0.02)

def sh_ten_years(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#3a1f2e', '#4c2a3c')
    bars(T, c, u, [('AGE 15', 0.35), ('AGE 30', 0.6), ('AGE 50', 0.9), ('AGE 70', 0.9), ('AGE 90', 0.9)], 'LAST 10 YEARS', '#ff8fb8')
    if u > 3.2: kin(c, t, 'FASTER UNTIL ~50', t0 + 3.2, W/2, 320, 64, GOLD, 0.02)

def sh_chunks(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, extra=dict(brow=0.8, sm=0.6, er=46, look=(-0.6, -0.3), armF=((-120, -200), 20)))
    k = clamp(1 - 0.5*ease((u - 0.6)/1.2))
    cal_page(T, c, 1440, 320, 130*k, '10 YRS', -0.1, '#3a8fd8')
    kin(c, t, 'SHRINKING!', t0 + 1.0, 1500, 600, 70, PINK, 0.04)

def sh_ideas(T, t, t0):
    sh_ncu(T, t, t0, extra=dict(brow=0.8, sm=0.6, armF=((-150, -140), 40), look=(0.8, -0.2)))
    kin(T.c, t, '3 IDEAS', t0 + 0.6, 1250, 220, 110, GOLD, -0.04)

# ---------- chapter 3: three ideas
def sh_ratio5(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#1f3a2a', '#2c5040')
    label(c, 'IDEA 1: THE RATIO', W/2, 140, 80, MINT, 0, back(u/0.3, 1.4))
    draw_kiko(T, dict(t=t, x=520, y=FLOOR + 200, s=0.7, face=1, look=(0.8, -0.2), brow=0.6, sm=0.7, er=44))
    label(c, 'AGE 5', 520, 330, 60, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    pie(T, 1250, 520, 250, 0.2*ease((u - 1.0)/1.2), GOLD)
    if u > 2.4: kin(c, t, '1 YEAR = 20%', t0 + 2.4, 1250, 870, 76, GOLD, -0.02)

def sh_ratio50(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#1f3a2a', '#2c5040')
    draw_adult(T, dict(t=t, x=520, y=FLOOR + 230, s=0.7, face=1, look=(0.8, -0.2), brow=0.5, sm=0.5), GRANDPA)
    label(c, 'AGE 50+', 520, 280, 60, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    pie(T, 1250, 520, 250, 0.02*ease((u - 0.6)/0.8), GOLD)
    if u > 1.6: kin(c, t, '1 YEAR = 2%', t0 + 1.6, 1250, 870, 76, GOLD, 0.02)
    if u > 1.6:
        a = -math.pi/2 + 0.06
        T.stroke([(1250 + 400*math.cos(a) + 140, 260), (1250 + 280*math.cos(a) + 20, 330)], lw=12, col=PINK)
        label(c, 'TINY!', 1480, 220, 60, PINK, 0.05, back((u - 1.8)/0.3, 1.5))

def sh_cake_crumb(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, extra=dict(brow=0.9, sm=0.9, er=48, look=(-0.6, -0.2), armF=((-200, -120), 30)))
    k = back((u - 0.4)/0.3, 1.5)
    if k > 0.01:
        T.shape([(1380, 400), (1380 + 160*k, 360), (1380 + 160*k, 430), (1380, 470)], '#ffb3c8', shadow='#f08fae', shade_dir=(0, 1), shade_w=0.3, lw=7)
        T.shape([(1380, 385), (1380 + 160*k, 345), (1380 + 160*k, 360), (1380, 400)], '#ffffff', lw=6)
        label(c, 'MY YEAR', 1560, 170, 56, '#ffffff', 0, k)
    if u > 2.2:
        T.dot(1450, 580, 8, '#ffb3c8'); kin(c, t, "GRANDPA'S CRUMB", t0 + 2.2, 1530, 780, 50, GOLD, 0.03)

def sh_memories(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#2a1f4a', '#3a2e63')
    label(c, 'IDEA 2: MEMORIES', W/2, 140, 80, '#c9a7ff', 0, back(u/0.3, 1.4))
    label(c, 'NEW THINGS', 520, 270, 56, MINT, 0, back((u - 0.4)/0.3, 1.5))
    cols = ['#ffd43b', '#7dff9a', '#4fd8ff', '#ff8fb8', '#ff8f3a', '#c9a7ff']
    for i in range(6):
        k = back((u - 0.7 - i*0.2)/0.3, 1.5)
        if k > 0.01: snapshot(T, 360 + (i % 3)*170, 450 + (i//3)*220, 140*k, (i - 2.5)*0.08, cols[i])
    if u > 2.8:
        label(c, 'SAME OLD DAYS', 1400, 270, 56, '#c9d2de', 0, back((u - 2.8)/0.3, 1.5))
        m = ease((u - 3.2)/1.4)
        for i in range(6):
            sx = 1240 + (i % 3)*160; sy = 450 + (i//3)*220
            snapshot(T, sx + (1400 - sx)*m, sy + (560 - sy)*m, 140, 0.0, '#8e8aa8')
        if m > 0.9: kin(c, t, 'BLUR!', t0 + 4.6, 1400, 820, 70, '#c9d2de', 0.04)

def sh_snapshots(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#1f2a4a', '#2c3a63')
    label(c, 'IDEA 3: SNAPSHOTS', W/2, 140, 80, SKYB, 0, back(u/0.3, 1.4))
    label(c, "(one engineer's idea)", W/2, 235, 42, '#ffffff', 0, back((u - 0.3)/0.3, 1.5), FONT, 9)
    for row, (lab, rate, y) in enumerate((('YOUNG', 4.0, 470), ('OLDER', 2.0, 780))):
        label(c, lab, 260, y, 56, MINT if row == 0 else GOLD, 0, back((u - 0.6 - row*0.4)/0.3, 1.5))
        n = int(max(0, u - 0.8)*rate)
        for j in range(min(n, 8)):
            snapshot(T, 520 + j*165, y, 120, 0.05*((j % 3) - 1), ('#ffd43b', '#7dff9a', '#4fd8ff', '#ff8fb8')[j % 4])
    if u > 4.0: kin(c, t, 'FEWER PER SECOND', t0 + 4.0, 1300, 620, 54, PINK, -0.02)

def sh_brain_camera(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, extra=dict(brow=0.7, sm=0.8, er=46, look=(-0.6, -0.2), armF=((-200, -200), 30)))
    fk = 1.0 if (u % 0.9) < 0.12 else 0.0
    camera(T, 1440, 330, 0.6, fk)
    kin(c, t, 'CLICK!', t0 + 0.5, 1520, 140, 70, '#ffffff', 0.04)

# ---------- chapter 4: the same-day world
def sh_sameday(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#3b1f8c', '#4c2fa0')
    label(c, 'EVERY DAY THE SAME', W/2, 150, 90, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    for i, d in enumerate(['MON', 'MON', 'MON', 'MON', 'MON']):
        k = back((u - 0.6 - i*0.3)/0.3, 1.5)
        if k <= 0.01: continue
        x = 330 + i*315
        T.shape(rect(x - 130, 340, 260, 460), '#ffffff', lw=6)
        label(c, d, x, 400, 56, '#7b5cff', 0, 1.0)
        toast(T, x, 560, 0.7*k)
        T.stroke([(x - 100, 740), (x + 100, 740)], lw=8, col='#8e8aa8')
    if u > 3.6: kin(c, t, 'SAME. SAME. SAME.', t0 + 3.6, W/2, 920, 70, GOLD, -0.02)

def sh_toast_again(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, par=True, extra=dict(brow=-0.6, sm=-0.5, er=46, look=(-0.6, 0.3), armF=((-150, -80), 40)))
    toast(T, 1440, 400, 0.7)
    kin(c, t, 'TOAST AGAIN?', t0 + 0.3, 1520, 160, 70, GOLD, 0.03)
    if u > 1.6: tag(c, t, 'MONDAY #365', t0 + 1.6, '#ff8fb8', 260)

def sh_squeeze(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#3b1f8c', '#4c2fa0')
    m = ease((u - 0.8)/2.0)
    for i in range(12):
        r, q = divmod(i, 6)
        sx, sy = 260 + q*280, 420 + r*300
        x = sx + (960 - sx)*m; y = sy + (560 - sy)*m
        snapshot(T, x, y, 170*(1 - 0.3*m), 0.0, mixc('#ffd43b', '#8e8aa8', m))
    label(c, '1 YEAR', W/2, 150, 90, GOLD, 0, back((u - 0.2)/0.3, 1.5))
    if m > 0.95: kin(c, t, '= 1 BLURRY MEMORY', t0 + 2.9, W/2, 900, 70, '#ffffff', 0.02)

def sh_birthday(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, par=True, extra=dict(brow=0.9, sm=-0.5, o=0.7, er=50, look=(-0.6, 0.2), armF=((-150, -160), 30)))
    cake(T, 1450, 560, 0.6, 0.0, t)
    kin(c, t, 'LAST WEEK?!', t0 + 0.5, 1500, 160, 76, PINK, 0.04)
    if u > 2.4: tag(c, t, 'NOPE: 1 YEAR AGO', t0 + 2.4, GOLD, 280)

# ---------- chapter 5: the holiday paradox
def sh_catch(T, t, t0):
    sh_ncu(T, t, t0, extra=dict(brow=-0.2, sm=0.3, armF=((-150, -100), 40), look=(0.8, -0.1)))
    kin(T.c, t, 'TWO-WAY TRICK', t0 + 0.6, 1250, 220, 80, PINK, -0.03)

def sh_paradox(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#1f3a3a', '#2c5050')
    label(c, 'FUN HOLIDAY', W/2, 140, 84, GOLD, 0, back(u/0.3, 1.4))
    suitcase(T, W/2, 330, 0.6)
    label(c, 'RIGHT NOW', 520, 580, 56, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))
    clock(T, 470, 770, 100, t, 10.0)
    label(c, 'FAST!', 700, 770, 60, MINT, 0, back((u - 1.2)/0.3, 1.5))
    if u > 2.8:
        label(c, 'LOOKING BACK', 1400, 580, 56, '#ffffff', 0, back((u - 2.8)/0.3, 1.5))
        for i in range(6):
            k = back((u - 3.0 - i*0.15)/0.3, 1.5)
            if k > 0.01: snapshot(T, 1180 + (i % 3)*220, 700 + (i//3)*140, 100*k, (i - 2.5)*0.1, ('#ffd43b', '#4fd8ff', '#ff8fb8')[i % 3])
    if u > 5.5: kin(c, t, 'HOLIDAY PARADOX', t0 + 5.5, W/2, 470, 66, PINK, -0.02)

def sh_boring_wait(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#2a2a3a', '#3a3a4c')
    label(c, 'BORING WAIT', W/2, 140, 84, '#c9d2de', 0, back(u/0.3, 1.4))
    label(c, 'RIGHT NOW', 520, 330, 56, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    clock(T, 520, 580, 170, t, 0.15)
    label(c, 'S L O W', 520, 840, 60, '#ff8fb8', 0, back((u - 0.9)/0.3, 1.5))
    if u > 2.4:
        label(c, 'LATER', 1400, 330, 56, '#ffffff', 0, back((u - 2.4)/0.3, 1.5))
        snapshot(T, 1400, 580, 120, 0.05, '#8e8aa8')
        label(c, 'ALMOST NOTHING', 1400, 840, 56, '#c9d2de', 0, back((u - 2.8)/0.3, 1.5))

def sh_rude(T, t, t0):
    sh_kcu(T, t, t0, extra=dict(brow=-0.7, sm=-0.3, er=44, look=(-0.4, 0.1), armF=((-150, -80), 40)))
    clock(T, 1440, 300, 75, t, 0.2)
    kin(T.c, t, 'RUDE!', t0 + 2.2, 1520, 150, 90, PINK, 0.05)

# ---------- chapter 6: how to stretch a year
def sh_stretch(T, t, t0):
    u = t - t0
    sh_ncu(T, t, t0, extra=dict(brow=0.8, sm=0.8, armF=((-150, -160), 40), look=(0.8, -0.2)))
    k = ease((u - 0.5)/1.2)
    cal_page(T, T.c, 900, 300, 90 + 50*k, 'YEAR', 0.0, MINT)
    kin(T.c, t, 'STRETCH IT!', t0 + 0.8, 1440, 600, 80, MINT, -0.03)

def sh_new_way(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 520, 1.0 + 0.02*u); street(T, t, par=False)
    x = 300 + 110*u
    draw_kiko(T, kiko_talk(t, dict(x=x, y=FLOOR + 150, s=0.85, face=1, look=(0.8, -0.3), brow=0.8, sm=0.9, er=46)))
    items = [('NEW PLACE', '#ffd43b'), ('NEW HOBBY', '#7dff9a'), ('NEW WAY HOME', '#4fd8ff')]
    for i, (txt, col) in enumerate(items):
        if u > 0.6 + i*1.1: kin(c, t, txt, t0 + 0.6 + i*1.1, 520 + i*450, 200 + (i % 2)*90, 56, col, (i - 1)*0.04)
    for i in range(int(clamp((u - 3.8)/2.0)*5)):
        snapshot(T, 1300 + i*110, 560 - (i % 2)*60, 100, (i - 2)*0.1, ('#ffd43b', '#7dff9a', '#4fd8ff', '#ff8fb8', '#ff8f3a')[i])
    if u > 4.4: kin(c, t, '+ FRESH MEMORY', t0 + 4.4, 1500, 420, 56, '#ffffff', 0.03)

def sh_time_machine(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, extra=dict(brow=0.9, sm=1.0, er=48, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10)))
    clock(T, 1440, 300, 70, t, -3.0, wings=0.8)
    kin(c, t, 'TIME MACHINE!', t0 + 0.5, 1500, 130, 76, GOLD, -0.04)

def sh_memory_machine(T, t, t0):
    def extra(T, t, u):
        for i in range(5):
            a = i*1.25 + t*0.6
            snapshot(T, 960 + 330*math.cos(a), 300 + 110*math.sin(a), 90, a*0.2, ('#ffd43b', '#7dff9a', '#4fd8ff', '#ff8fb8', '#c9a7ff')[i])
        kin(T.c, t, 'MEMORY MACHINE', t0 + 0.5, 960, 120, 70, MINT, 0.02)
    sh_twoshot(T, t, t0, np_=dict(brow=0.7, sm=0.8, armF=((-200, -120), 30)), kp=dict(brow=0.8, sm=0.9, er=46), extra_draw=extra)

# ---------- chapter 7: your turn
def sh_poll(T, t, t0):
    sh_end(T, t, t0, poll=('SAME-DAY WORLD', 'BRAND NEW DAYS'), poll_t=(1.4, 4.2))

def sh_brand_new(T, t, t0):
    u = t - t0; c = T.c
    sh_kcu(T, t, t0, par=True, extra=dict(brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t, 3)))
    kin(c, t, 'BRAND NEW!', t0 + 0.3, 1450, 160, 90, '#3a8fd8', -0.04)


def shots(LK):
    EDL = [
        (0.0, lambda T, t: sh_blink(T, t, 0.0)),
        (L(1), lambda T, t: sh_grandpa_years(T, t, L(1))),
        (L(2), lambda T, t: sh_speeding(T, t, L(2))),
        (L(3), lambda T, t: sh_time_flies(T, t, L(3))),
        (L(4), lambda T, t: sh_survey(T, t, L(4))),
        (L(5), lambda T, t: sh_same_answer(T, t, L(5))),
        (L(6), lambda T, t: sh_ten_years(T, t, L(6))),
        (L(7), lambda T, t: sh_chunks(T, t, L(7))),
        (L(8), lambda T, t: sh_ideas(T, t, L(8))),
        (L(9), lambda T, t: sh_ratio5(T, t, L(9))),
        (L(10), lambda T, t: sh_ratio50(T, t, L(10))),
        (L(11), lambda T, t: sh_cake_crumb(T, t, L(11))),
        (L(12), lambda T, t: sh_memories(T, t, L(12))),
        (L(13), lambda T, t: sh_snapshots(T, t, L(13))),
        (L(14), lambda T, t: sh_brain_camera(T, t, L(14))),
        (E(14) - 0.1, lambda T, t: sh_portal(T, t, E(14) - 0.1)),
        (L(15) + 0.3, lambda T, t: sh_par_room(T, t, L(15) + 0.3, 'WORLD #17 · EVERY DAY THE SAME')),
        (at(15, 0.4), lambda T, t: sh_sameday(T, t, at(15, 0.4))),
        (L(16), lambda T, t: sh_toast_again(T, t, L(16))),
        (L(17), lambda T, t: sh_squeeze(T, t, L(17))),
        (L(18), lambda T, t: sh_birthday(T, t, L(18))),
        (L(19), lambda T, t: sh_catch(T, t, L(19))),
        (L(20), lambda T, t: sh_paradox(T, t, L(20))),
        (L(21), lambda T, t: sh_boring_wait(T, t, L(21))),
        (L(22), lambda T, t: sh_rude(T, t, L(22))),
        (L(23), lambda T, t: sh_stretch(T, t, L(23))),
        (L(24), lambda T, t: sh_new_way(T, t, L(24))),
        (L(25), lambda T, t: sh_time_machine(T, t, L(25))),
        (L(26), lambda T, t: sh_memory_machine(T, t, L(26))),
        (L(27), lambda T, t: sh_poll(T, t, L(27))),
        (L(28), lambda T, t: sh_brand_new(T, t, L(28))),
        (L(29), lambda T, t: sh_poll(T, t, L(29) - 5.0)),
    ]
    return EDL, S(15), set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1300, 600, '#ffd0e6', '#7b2f6a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    clock(T, 1000, 330, 150, 0.7, 1.0, wings=1.0)
    draw_kiko(T, dict(t=3.0, x=480, y=1500, s=1.45, face=1, look=(0.7, -0.5), brow=0.9, sm=-0.9, o=1.0, er=50, armF=((-170, -80), 30)))
    for i, yr in enumerate(('2024', '2025', '2026')):
        cal_page(T, c, 1000 + (i - 1)*190, 760 + (i % 2)*30, 130, yr, (i - 1)*0.25, '#3a8fd8')
    big_text(c, 'YEARS', 1520, 210, 180); big_text(c, 'SHRINK?!', 1520, 410, 170, hl=0, hl_col='#ffffff', hl_box='#ff2d55')
    emoji_burst(c, 1540, 700, 175, '2%?!', '#ffd43b', -0.12)
    arrow(c, 1360, 640, 1190, 440, '#ff2d55', 26)
