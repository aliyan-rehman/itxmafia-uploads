"""EP28 - Does cracking your knuckles cause arthritis? (Short, IS IT TRUE? format with a parallel-world twist, built with shortkit)
Format: IS IT TRUE? (verdict MYTH!) + portal twist ("firework-loud knuckles world"). Topic family: body / joints & habits
(today's 07:30 Short was Earth / climate, so this is a different family).
Gate score: curiosity 5 (parents and teachers say it to every kid), relatable 5 (most people crack or know a cracker),
visual 4 (two hands, 36,500 counter, x-ray hands, joint bubble), fact certainty 4 (one-person experiment + larger
studies agree, mechanism filmed by MRI), freshness 3 (common question; our angle is the one-hand 50-year self-test
plus a parallel world where every crack is firework-loud) = 21/25.
Facts (checked, 2+ sources each):
- A doctor (Donald Unger) cracked the knuckles of his LEFT hand at least twice a day for over 50 years and never his
  right hand (control); at least ~36,500 cracks; X-rays showed no arthritis in either hand and no difference between
  them. Letter in Arthritis & Rheumatism 1998; 2009 Ig Nobel Prize in Medicine. (The Conversation "Monday's medical
  myth"; McGill Office for Science and Society; Arthritis UK - which says 60 years; we say "over 50", true for all.)
  The video does not show or name him on screen (no real people as characters); only hands and x-rays.
- Larger studies: 2011 radiography study of 215 people (20% crackers): arthritis 18% in crackers vs 21% in
  non-crackers, no link (McGill OSS; PubMed 21383216). 1990 study of 300 people: no arthritis link, but crackers had
  more hand swelling and weaker grip (Arthritis UK; McGill) - so the verdict adds "if it hurts, see a doctor".
- The pop: when the joint surfaces separate, a gas-filled cavity suddenly forms in the synovial fluid; MRI video
  filmed it in 2015 (University of Alberta, Kawchuk et al., PLOS ONE 2015; ScienceDaily; Science News).
Sources: The Conversation, McGill OSS, Arthritis UK, University of Alberta (PLOS ONE 2015).
No real people as characters, no brands. Generic cartoon hands, x-rays, joint diagram, street."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Does cracking your knuckles give you arthritis?", cap="Does cracking your knuckles give you ARTHRITIS?", gap=0.3),
    dict(who=N, text="One doctor tested it on himself for over fifty years!", cap="One doctor tested it on himself for 50+ years!", gap=0.3),
    dict(who=N, text="He cracked his left hand at least twice a day, and never his right.",
         cap="LEFT hand: cracked twice a day. RIGHT hand: never.", gap=0.3),
    dict(who=K_, text="That's over thirty six thousand cracks!", cap="That's over 36,500 cracks!", gap=0.3),
    dict(who=N, text="And the X-rays? No arthritis in either hand.", cap="And the X-rays? NO arthritis in EITHER hand.", gap=0.3),
    dict(who=N, text="Bigger studies agree. Crackers don't get more arthritis.", gap=0.3),
    dict(who=K_, text="So what's that pop sound?", gap=0.25),
    dict(who=N, text="Pull a joint apart, and a gas bubble suddenly forms in the fluid inside. MRI scans filmed it!", gap=0.3),
    dict(who=N, text="Cracking causes arthritis? Myth! But if it ever hurts, see a doctor.",
         cap="Cracking causes arthritis? MYTH! But if it ever hurts, see a doctor.", gap=0.35),
    dict(who=N, text="But in this parallel world, every crack is as loud as a firework!", gap=0.3),
    dict(who=K_, text="One stretch, and the whole street wakes up!", gap=0.35),
    dict(who=N, text="Crack them, or leave them alone? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep28_knuckle_crack', our_set='room', par_set='street',
    title="Does Cracking Your Knuckles Cause ARTHRITIS? \U0001F300 #Swirlverse",
    description=("Does cracking your knuckles cause arthritis? One doctor tested it on himself: he cracked the knuckles "
                 "of his LEFT hand at least twice a day for over 50 years (more than 36,500 cracks) and never his right. "
                 "X-rays found no arthritis in either hand! Bigger studies agree: knuckle crackers don't get more "
                 "arthritis. The pop is a gas bubble suddenly forming in the joint fluid, filmed by MRI in 2015. "
                 "Myth! (If a joint ever hurts or swells, see a doctor.) But in this parallel world, every crack is as "
                 "loud as a firework... \U0001F4A5\n"
                 "Crack them or leave them alone? Comment below \U0001F447\n\n"
                 "Real science: Unger's 50+ year self-test (Arthritis & Rheumatism 1998, Ig Nobel 2009); 2011 study: "
                 "arthritis in 18% of crackers vs 21% of non-crackers; University of Alberta MRI study (PLOS ONE 2015). "
                 "Sources: The Conversation, McGill Office for Science and Society, Arthritis UK, University of Alberta.\n\n"
                 "#shorts #science #knucklecracking #humanbody #mythbusting #swirlverse"),
    tags=['cracking knuckles', 'does cracking knuckles cause arthritis', 'knuckle cracking', 'why do knuckles crack',
          'is cracking your knuckles bad', 'arthritis myth', 'body facts', 'human body', 'myth or fact',
          'science myths', 'parallel world', 'science shorts', 'swirlverse', 'animation'],
    topic='does cracking your knuckles cause arthritis / knuckle cracking (doctor cracked left hand 2x a day for 50+ years, never right, ~36,500 cracks, no arthritis in either hand; 2011 study 18% vs 21%; pop = gas cavity forming in joint fluid, MRI 2015; firework-loud knuckles world)',
    category='body / joints',
    hook='kiko cracks knuckles cold open (CRACK!) + question at 0 s -> 50+ YEARS self-test by s3 -> left vs right hand -> 36,500 counter -> x-ray hands no arthritis -> 18% vs 21% bars -> joint bubble POP -> MYTH verdict -> portal firework-loud world',
)
DROPS = []

SKINC, SKINS = '#ffd7b0', '#e8b088'
XB, XBONE = '#0d2a4a', '#e8f4ff'

def finger_pts(x, y, w, h, n=10):
    r = w/2
    pts = [(x - r, y), (x - r, y - h + r)]
    pts += [(x + r*math.cos(math.pi + i*math.pi/n), y - h + r + r*math.sin(math.pi + i*math.pi/n)) for i in range(n + 1)]
    pts += [(x + r, y)]
    return pts

def hand(T, x, y, s, mirror=1, col=SKINC, sh=SKINS):
    """open hand, palm to camera; mirror=-1 flips (thumb on the right)"""
    m = mirror
    for (fx, fw, fh) in ((-105, 62, 300), (-35, 66, 360), (35, 66, 380), (105, 60, 330)):
        T.shape(finger_pts(x + m*fx*s, y - 150*s, fw*s, fh*s), col, shadow=sh, shade_dir=(1, 0.2), shade_w=0.25, lw=max(4, 8*s))
        for j in (0.45, 0.72):
            yy = y - 150*s - fh*s*j
            T.stroke([(x + m*fx*s - fw*s*0.25, yy), (x + m*fx*s + fw*s*0.25, yy)], lw=max(2, 4*s), col=sh)
    th = [(x - m*150*s, y + 60*s), (x - m*245*s, y - 90*s), (x - m*260*s, y - 140*s), (x - m*225*s, y - 170*s), (x - m*185*s, y - 140*s), (x - m*120*s, y - 40*s)]
    T.shape(th, col, shadow=sh, shade_dir=(1, 0.2), shade_w=0.25, lw=max(4, 8*s))
    T.shape([(x - 150*s, y - 180*s), (x + 150*s, y - 180*s), (x + 155*s, y + 120*s), (x + 90*s, y + 220*s), (x - 100*s, y + 220*s), (x - 160*s, y + 100*s)],
            col, shadow=sh, shade_dir=(1, 0.2), shade_w=0.25, lw=max(4, 8*s))

def xray_hand(T, x, y, s, mirror=1):
    """bones only: finger bones + palm bones on a dark x-ray film"""
    m = mirror
    for (fx, fh) in ((-105, 300), (-35, 360), (35, 380), (105, 330)):
        segs = (0.0, 0.42, 0.72, 1.0); base = y - 150*s
        for a, b in zip(segs, segs[1:]):
            y0 = base - fh*s*a - 8*s; y1 = base - fh*s*b + 8*s
            T.shape(rect(x + m*fx*s - 14*s, y1, 28*s, y0 - y1), XBONE, lw=max(2, 4*s), amp=0.6)
            T.dot(x + m*fx*s, y0, 16*s, XBONE)
        T.shape(rect(x + m*fx*s*0.8 - 12*s, y - 150*s, 24*s, 260*s), XBONE, lw=max(2, 4*s), amp=0.6)
    T.shape([(x - m*120*s, y + 80*s), (x - m*200*s, y - 60*s), (x - m*230*s, y - 140*s), (x - m*205*s, y - 150*s), (x - m*170*s, y - 70*s), (x - m*100*s, y + 50*s)],
            XBONE, lw=max(2, 4*s), amp=0.6)
    T.shape(ellipse_pts(x, y + 150*s, 130*s, 60*s, 24), XBONE, lw=max(2, 4*s))

def sparks(T, x, y, r, t, col='#ffd43b'):
    for i in range(8):
        a = i*math.pi/4 + 0.2
        k = 0.7 + 0.3*math.sin(tq(t)*20 + i)
        T.stroke([(x + math.cos(a)*r*0.45, y + math.sin(a)*r*0.45), (x + math.cos(a)*r*k, y + math.sin(a)*r*k)], lw=10, col=col)

def sh_cold(K, T, t, u):
    """room: Kiko laces fingers and cracks them, CRACK! pops, question on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 1000, 1.12 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    K.nova(T, t, **pose('worried', 'hands_head', x=880))
    K.kiko(T, t, **pose('excited', 'arms_up', x=250, look=(0.8, -0.2)))
    hand(T, 495, 1420, 0.4, 1); hand(T, 625, 1420, 0.4, -1)
    if (u % 0.9) < 0.5: sparks(T, 560, 1200, 130, t)
    kin(T.c, t, 'CRACK!', 0.15, 560, 1040, 110, '#ff4fa3', -0.08)
    label(T.c, 'CRACKING KNUCKLES', 540, 300, 100, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, '= ARTHRITIS?', 540, 450, 140, '#ffd43b', 0.03, back((u - 0.2)/0.3, 1.6))

def cal_icon(T, t, u):
    T.shape(rect(330, 1300, 420, 300), '#ffffff', lw=8)
    T.shape(rect(330, 1300, 420, 80), '#ff4fa3', lw=8)
    yr = int(50*ease((u - 0.2)/1.2))
    label(T.c, f'YEAR {yr}', 540, 1490, 64, '#ffd43b', 0, 1, lw=10)

def sh_hands(K, T, t, u):
    """split: LEFT hand cracking (sparks, x2 A DAY) vs RIGHT hand resting (NEVER)"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    T.flat(rect(-500, -500, 1040, 3000), '#ff8fb8'); T.flat(rect(540, -500, 1100, 3000), '#8fd0ff')
    sl = ease(u/0.35)
    hand(T, 270 - 300*(1 - sl), 1250, 0.68, 1)
    hand(T, 810 + 300*(1 - sl), 1250, 0.68, -1)
    if u > 0.4 and (u % 0.7) < 0.4: sparks(T, 270, 900, 170, t, '#ffffff')
    T.stroke([(540, 0), (540, 1920)], lw=10, col='#1d1a2e')
    label(T.c, 'LEFT', 270, 380, 110, '#ffffff', -0.04, back((u - 0.15)/0.3, 1.5))
    label(T.c, 'RIGHT', 810, 380, 110, '#ffffff', 0.04, back((u - 0.3)/0.3, 1.5))
    label(T.c, 'CRACK x2', 270, 520, 80, '#ffd43b', -0.03, back((u - 0.5)/0.3, 1.5))
    label(T.c, 'A DAY', 270, 620, 70, '#ffd43b', -0.03, back((u - 0.6)/0.3, 1.5))
    label(T.c, 'NEVER!', 810, 560, 100, '#1d3a8a', 0.03, back((u - 1.6)/0.3, 1.5))
    label(T.c, '50+ YEARS', 540, 1600, 120, '#ffffff', -0.02, back((u - 2.2)/0.3, 1.5))

def crack_icon(T, t, u):
    hand(T, 460, 1560, 0.42, 1); hand(T, 620, 1560, 0.42, -1)
    if (u % 0.5) < 0.25: sparks(T, 540, 1400, 110, t)

def sh_xray(K, T, t, u):
    """x-ray film: both hands' bones, green 'NO ARTHRITIS' stamps on both"""
    T.cx, T.cy, T.z = 540, 960, 1.02 - 0.02*ease(u/2)
    T.flat(rect(-2000, -2000, 6000, 6000), '#05121f')
    T.shape(rect(60, 560, 960, 1120), XB, lw=10)
    xray_hand(T, 300, 1250, 0.6, 1); xray_hand(T, 780, 1250, 0.6, -1)
    sc = (math.sin(tq(t)*3) + 1)/2
    T.flat(rect(60, 560 + 1100*sc, 960, 14), '#7fd0ff', alpha=0.5)
    label(T.c, 'X-RAY', 540, 340, 130, '#7fd0ff', -0.03, back(u/0.3, 1.5))
    for i, x in enumerate((300, 780)):
        k = back((u - 1.2 - i*0.4)/0.25, 2.0)
        label(T.c, 'OK!', x, 1500, 120, '#7dff9a', (-0.12, 0.1)[i], k)
    label(T.c, 'NO ARTHRITIS', 540, 1760, 90, '#ffffff', 0, back((u - 2.0)/0.3, 1.5))

def sh_joint(K, T, t, u):
    """joint cross-section: two bone ends in a fluid capsule; pulled apart -> a gas bubble forms -> POP"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#1f2a4a', '#2c3a63')
    g = 120*ease((u - 0.6)/0.8)
    T.shape(ellipse_pts(540, 1000, 300, 200 + g*0.6, 40), '#7fd0ff', lw=8, alpha=0.6)
    T.shape(rect(160, 1000 - 70, 300 - g*0.5, 140), '#fff2d0', lw=8)
    T.shape(ellipse_pts(460 - g*0.5, 1000, 70, 95, 24), '#fff2d0', lw=8)
    T.shape(rect(620 + g*0.5, 1000 - 70, 300, 140), '#fff2d0', lw=8)
    T.shape(ellipse_pts(620 + g*0.5, 1000, 70, 95, 24), '#fff2d0', lw=8)
    k = back((u - 1.4)/0.2, 1.8)
    if k > 0:
        T.shape(ellipse_pts(540, 1000, 60*k, 60*k, 24), '#ffffff', lw=6)
        if u < 2.2: sparks(T, 540, 1000, 190, t, '#ffd43b')
    label(T.c, 'PULL', 230, 760, 90, '#ffffff', -0.05, back((u - 0.5)/0.3, 1.5))
    label(T.c, 'PULL', 850, 760, 90, '#ffffff', 0.05, back((u - 0.6)/0.3, 1.5))
    T.stroke([(160, 840), (60, 840)], lw=12, col='#ffd43b'); T.stroke([(920, 840), (1020, 840)], lw=12, col='#ffd43b')
    kin(T.c, t, 'POP!', t - u + 1.4, 540, 640, 160, '#ff4fa3', -0.06)
    label(T.c, 'GAS BUBBLE', 540, 1330, 100, '#ffffff', 0.02, back((u - 1.8)/0.3, 1.5))
    label(T.c, 'in the joint fluid', 540, 1450, 54, '#c9b8ff', 0, back((u - 2.1)/0.3, 1.4), FONT, 10)
    label(T.c, 'FILMED BY MRI (2015)', 540, 1580, 70, '#7dff9a', -0.02, back((u - 3.4)/0.3, 1.5))

def sh_loud(K, T, t, u):
    """parallel street: Kiko stretches, BOOM rings, windows light up, Nova covers ears"""
    T.cx, T.cy, T.z = 540, 1000, 1.04 + 0.03*ease(u/2)
    K.world(T, t, True)
    K.nova(T, t, **pose('shock', 'hands_head', x=880))
    K.kiko(T, t, **pose('excited', 'arms_up', x=260, look=(0.6, -0.4)))
    ph = (u % 1.1)
    if ph < 0.7:
        for r in (1, 2, 3):
            rr = (ph*700 + r*120)
            T.stroke([(260 + rr*math.cos(a/20*math.pi*2), 900 + rr*math.sin(a/20*math.pi*2)) for a in range(21)], lw=8, col='#ffd43b', alpha=max(0, 1 - ph/0.7))
    kin(T.c, t, 'BOOM!', t - u + 0.2, 540, 330, 170, '#ff4fa3', -0.05)
    kin(T.c, t, 'KA-CRACK!', t - u + 1.3, 540, 520, 120, '#ffd43b', 0.04)

def sh_bars(K, T, t, u):
    """2011 study bars: arthritis 18% crackers vs 21% non-crackers (whole numbers while growing)"""
    T.cx, T.cy, T.z = 540, 960, 1.0; board(T, t)
    for i, (name, v, col) in enumerate((('CRACKERS', 18, '#7fd0ff'), ('NON-CRACKERS', 21, '#ff4fa3'))):
        k = ease((u - 0.3 - i*0.5)/0.8); x = 300 + i*480; h = 660*v/21*k
        T.shape(rect(x - 130, 1350 - h, 260, max(h, 2)), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.15, lw=8)
        label(T.c, name, x, 1440, 54, '#ffffff', 0, 1, FONT, 10)
        if k > 0.05: label(T.c, f'{round(v*k)}%', x, 1350 - h - 70, 90, col, 0, 1)
    label(T.c, 'HAD ARTHRITIS', 540, 330, 110, '#ffffff', -0.02, back(u/0.3, 1.4))
    label(T.c, '2011 study, 215 people', 540, 450, 54, '#c9b8ff', 0, back((u - 0.2)/0.3, 1.4), FONT, 10)
    label(T.c, 'NO LINK!', 540, 1600, 120, '#7dff9a', -0.03, back((u - 1.8)/0.3, 1.5))

def loud_icon(T, t, u):
    hand(T, 540, 1600, 0.45, 1)

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.stat(K.L(1), '50+ YRS', label_txt='ONE DOCTOR, ONE TEST', sub='on his own hands', col='#ffd43b', icon=cal_icon)
    K.custom(K.L(2), sh_hands, sfx='swoop')
    K.stat(K.L(3), '', label_txt='CRACKS!', sub='left hand only', col='#ff4fa3', count=(0, 36500, '{:,.0f}+'), icon=crack_icon)
    K.custom(K.L(4), sh_xray, sfx='blip')
    K.custom(K.L(5), sh_bars, sfx='pop')
    K.kcu(K.L(6), par=False, emo='confused', gest='shrug')
    K.custom(K.L(7), sh_joint, sfx='swoop')
    K.verdict(K.L(8), 'MYTH!', sub='if a joint ever hurts, see a doctor')
    K.hook(K.L(9), portal_line=9, portal_f=0.45)
    K.arrive(tag_text='WORLD #28 · FIREWORK KNUCKLES')
    K.custom(K.S(10) + 0.3, sh_loud, sfx='boing')
    K.end(K.L(11), poll=('CRACK THEM', 'LEAVE THEM'))

def thumbnail(c, K):
    """'CRACKED 36,500 TIMES!' + shocked Kiko, two hands with crack sparks, 'ARTHRITIS?!' sticker (all in the video)"""
    burst(c, W, H, 600, 1150, '#fff3c4', '#ff4fa3', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    hand(T, 640, 1450, 0.95, 1); hand(T, 860, 1450, 0.95, -1)
    sparks(T, 750, 1100, 260, 0.1, '#ffd43b')
    P = pose('shock', 'hands_head'); P.update(x=210, y=2300, s=1.6, face=1, look=(0.8, -0.4), jit=0)
    K.kiko(T, 1.0, **P)
    big_text(c, 'CRACKED', 540, 250, 190, max_w=1000)
    big_text(c, '36,500 TIMES!', 540, 460, 160, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 300, 790, 170, 'ARTHRITIS?!', '#ff2d55', -0.12)
    arrow(c, 450, 880, 640, 1000, '#ffd43b', 30)
