"""EP37 - Why do KOALAS have fingerprints like ours? (Short, WHY format, with a MYTH! twist on the viral crime-scene story)
Format: WHY (7th), with the mandatory K.punch frame-0 hook ('KOALA LIKE YOU?!' + koala print = human print, fully visible at 0.0 s)
and a loop ending (Kiko's last line 'cool or creepy?' flows back into 'KOALA = YOU?!'). No portal.
Format mix: the last two Shorts were IS IT TRUE? (mosquitoes, snowflakes), so this one is WHY.
Topic family: animals / evolution + forensics ('fingerprints'), new. Today's 07:30 Short was snow / winter weather.
Experiment (one variable): an explicit SHARE trigger in the last line ('Send this to a friend')
instead of a plain poll question; shares are 0 on every video so far. Length ~33 s, similar to ep36.
Gate score: curiosity 5 ('koalas have OUR fingerprints?!' is an 'I've never heard that' fact), relatable 4 (everyone has
fingerprints, everyone knows koalas), visual 4 (two matching prints, koala paw gripping leaves), fact certainty 4 (PBS NOVA,
Live Science, Snopes, University of Adelaide paper record), freshness 3 (fact pages exist, few Shorts explain WHY + bust the
viral crime-scene story) = 20/25.
Facts (checked, 2+ sources each):
- Koala fingerprints have loops, whorls and ridges like human ones; even careful analysis under a microscope can't easily tell
  them apart (PBS NOVA; Live Science; Henneberg, Thackeray & Martin 1997, 'Fingerprint homoplasy: koalas and humans',
  University of Adelaide).
- Koalas are the only non-primates known with fingerprints; chimps and gorillas (apes) have them too (PBS NOVA; Live Science;
  Snopes).
- Koalas are marsupials; our lineages split at least ~70 million years ago (Live Science: 70 Myr; PBS: by some estimates over
  100 Myr), so the prints evolved independently (convergent evolution; PBS, Live Science).
- Best explanation: grip and touch while grabbing eucalyptus leaves on thin branches (1997 paper quoted by Live Science + PBS).
- The viral story that koala prints have confused crime-scene investigators: no evidence (Snopes; NSW police sergeant quoted:
  never heard of it; Henneberg 1996: 'extremely unlikely' to be found at a crime scene).
Sources: PBS NOVA, Live Science, Snopes, University of Adelaide digital library.
No real people shown, no brands. Koala is an original toon drawing."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait. Koalas have fingerprints like ours?",
         cap="Wait... KOALAS have fingerprints like OURS?!", gap=0.2),
    dict(who=N, text="Yep! Loops, swirls and ridges. Even under a microscope, they're super hard to tell apart.",
         cap="Yep! Loops, swirls and ridges. Even under a MICROSCOPE they're super hard to tell apart.", gap=0.2),
    dict(who=K_, text="But koalas aren't even close cousins!", cap="But koalas aren't even CLOSE cousins!", gap=0.2),
    dict(who=N, text="Right! Our family lines split over seventy million years ago. Koalas grew fingerprints all on their own.",
         cap="Right! Our family lines split over 70 MILLION years ago. Koalas grew fingerprints on their own!", gap=0.2),
    dict(who=N, text="Scientists think it's for grip. Koalas grab and feel eucalyptus leaves all day long.",
         cap="Scientists think it's for GRIP. Koalas grab and feel eucalyptus leaves all day long.", gap=0.2),
    dict(who=N, text="And the story that koala prints fooled the police? No proof. That part's a myth!",
         cap="And the story that koala prints fooled the police? No proof. That part's a MYTH!", gap=0.3),
    dict(who=K_, text="Cool, or creepy? Send this to a friend, and comment below. A new parallel world, every day.",
         cap="COOL or CREEPY? Send this to a friend, and comment below. A new parallel world, every day.", gap=1.4),
]
BUSH_OUR = palette(OUR, sky=bands('#3f8fe6', '#cfeaff'), ground='#9ccf6b', ground2='#7fb455')
META = dict(
    id='ep37_koala_fingerprints', our_set='park', par_set='park', our_palette=BUSH_OUR, par_palette=PAR,
    title="Why Do KOALAS Have Fingerprints Like Ours? \U0001F300 #Swirlverse",
    description=("Why do koalas have fingerprints like ours? Koala fingertips have loops, swirls and ridges so much like "
                 "human ones that even under a microscope they are super hard to tell apart! Koalas aren't apes: our "
                 "family lines split over 70 million years ago, so koalas grew fingerprints on their own. Scientists think "
                 "the ridges help koalas grip and feel eucalyptus leaves. And the viral story that koala prints fooled the "
                 "police? No proof, that part's a myth. \U0001F428\n"
                 "Cool or creepy? Send this to a friend and comment below \U0001F447\n\n"
                 "Real science: Henneberg, Thackeray & Martin (University of Adelaide), 'Fingerprint homoplasy: koalas and "
                 "humans', 1997. Koalas are the only known non-primates with fingerprints. Sources: PBS NOVA, Live Science, "
                 "Snopes, University of Adelaide.\n\n"
                 "#shorts #science #koala #fingerprints #animals #funfacts #swirlverse"),
    tags=['koala fingerprints', 'do koalas have fingerprints', 'koala facts', 'fingerprints', 'animal facts',
          'convergent evolution', 'why do we have fingerprints', 'koala', 'science facts', 'myth or fact',
          'science shorts', 'swirlverse', 'animation'],
    topic='why do koalas have fingerprints like ours / koala fingerprints (loops, whorls, ridges hard to tell apart even under a microscope - Henneberg et al. 1997 Univ. Adelaide; only known non-primates with prints; lineages split 70+ million years ago = convergent evolution; grip + touch for eucalyptus leaves; viral crime-scene confusion story has no evidence - Snopes)',
    category='animals / evolution + fingerprints',
    hook='K.punch KOALA = YOU?! with koala print = human print at frame 0 -> eucalyptus park question with a koala in the tree -> microscope board: two prints, LOOPS / SWIRLS / RIDGES, which is which? -> Kiko shock -> family tree split 70+ MILLION YEARS -> koala paw gripping leaves GRIP! FEEL! -> MYTH! verdict on the police story -> share-trigger poll ending (loops to frame 0)',
)
DROPS = []

KG, KG2, KW = '#a7a9b4', '#7f8290', '#f1eee9'
LEAF, LEAF2 = '#8cc7a1', '#5e9e7a'
INK = '#3a2a2a'

# ------------------------------------------------------------------ props
def fingerprint(T, x, y, r, seed=0, col='#f6d7c3', ridge=INK, kind='loop', lw=None):
    """toon fingerprint pad: oval pad + nested ridges (loop = U-shaped nested arcs, whorl = nested rings)"""
    lw = lw or max(4, r*0.035)
    pad = ellipse_pts(x, y, r*0.78, r, 60)
    T.shape(pad, col, shadow=mixc(col, '#000000', 0.18), shade_dir=(1, 0.3), shade_w=0.25, lw=max(5, r*0.05))
    n = 9
    T.c.save(); T.c.new_path(); T._path(T.X(ellipse_pts(x, y, r*0.74, r*0.96, 60))); T.c.clip()
    for i in range(1, n + 1):
        f = i/(n + 0.6)
        ph = seed*0.7 + i*0.9
        if kind == 'whorl' or i <= 3:
            pts = [(x + r*0.7*f*math.cos(a)*(1 + 0.04*math.sin(3*a + ph)),
                    y - r*0.08 + r*0.86*f*math.sin(a)*(1 + 0.04*math.cos(2*a + ph))) for a in [2*math.pi*k/50 for k in range(51)]]
        else:   # loop: arcs open to the lower left
            a0, a1 = -math.pi*1.05, math.pi*0.35
            pts = [(x + r*0.72*f*math.cos(a)*(1 + 0.05*math.sin(3*a + ph)) - r*0.06*(1 - f),
                    y - r*0.08 + r*0.9*f*math.sin(a)*(1 + 0.05*math.cos(2*a + ph))) for a in [a0 + (a1 - a0)*k/40 for k in range(41)]]
            ex, ey = pts[0]; pts = [(ex - r*0.12, ey + r*0.3*f)] + pts
        T.stroke(pts, lw=lw, col=ridge, seed=seed*13 + i)
    T.c.restore(); T.c.new_path()
    T.shape(pad, col, lw=max(5, r*0.05), alpha=0.0)

def koala(T, t, x, y, s=1.0, emo='happy', hug=True):
    """original toon koala: round grey head, fluffy ears, big dark nose, hugging pose"""
    b = 4*math.sin(t*2.2)
    # body
    T.shape(ellipse_pts(x, y + 170*s + b, 150*s, 190*s), KG, shadow=KG2, lw=8*s)
    T.shape(ellipse_pts(x, y + 210*s + b, 85*s, 120*s), KW, lw=0, line=False)
    # ears
    for sx in (-1, 1):
        ex = x + sx*150*s
        T.shape(ellipse_pts(ex, y - 85*s + b, 82*s, 75*s), KG, shadow=KG2, lw=8*s)
        T.shape(ellipse_pts(ex + sx*6*s, y - 80*s + b, 48*s, 44*s), KW, lw=0, line=False)
    # head
    T.shape(ellipse_pts(x, y + b, 150*s, 125*s), KG, shadow=KG2, shade_dir=(1, 0.5), shade_w=0.25, lw=9*s)
    # eyes
    for sx in (-1, 1):
        if emo == 'shock':
            T.shape(ellipse_pts(x + sx*62*s, y - 20*s + b, 20*s, 24*s), '#ffffff', lw=5*s)
            T.dot(x + sx*62*s, y - 18*s + b, 9*s, '#1d1420')
        elif blinkf(t, 3.1, 0.4 if sx > 0 else 0.0):
            T.stroke([(x + sx*62*s - 14*s, y - 18*s + b), (x + sx*62*s + 14*s, y - 18*s + b)], lw=6*s, col='#1d1420')
        else:
            T.dot(x + sx*62*s, y - 18*s + b, 13*s, '#1d1420')
            T.dot(x + sx*62*s + 4*s, y - 23*s + b, 4*s, '#ffffff')
    # nose
    T.shape(ellipse_pts(x, y + 38*s + b, 46*s, 58*s), '#3b3440', shadow='#25202a', lw=7*s)
    T.dot(x - 12*s, y + 15*s + b, 8*s, '#8a8494')
    # mouth
    if emo == 'shock':
        T.shape(ellipse_pts(x, y + 112*s + b, 16*s, 14*s), '#5a2430', lw=5*s)
    else:
        T.stroke([(x - 22*s, y + 104*s + b), (x, y + 114*s + b), (x + 22*s, y + 104*s + b)], lw=5*s, col='#1d1420')
    # arms
    if hug:
        for sx in (-1, 1):
            T.stroke([(x + sx*120*s, y + 120*s + b), (x + sx*175*s, y + 205*s + b)], lw=46*s, col=KG2)
            T.stroke([(x + sx*120*s, y + 120*s + b), (x + sx*175*s, y + 205*s + b)], lw=34*s, col=KG)

def leaf(T, x, y, L, a, col=LEAF):
    dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    pts = [(x + dx*L*q + nx*L*0.16*math.sin(math.pi*q), y + dy*L*q + ny*L*0.16*math.sin(math.pi*q)) for q in [k/12 for k in range(13)]]
    pts += [(x + dx*L*q - nx*L*0.16*math.sin(math.pi*q), y + dy*L*q - ny*L*0.16*math.sin(math.pi*q)) for q in [1 - k/12 for k in range(13)]]
    T.shape(pts, col, lw=5)

def euc_tree(T, t, x, base=1250, h=900):
    T.shape([(x - 40, base), (x - 22, base - h), (x + 22, base - h), (x + 40, base)], '#d8d0c4', shadow='#b3a796', lw=8)
    T.stroke([(x, base - h*0.62), (x + 230, base - h*0.86)], lw=30, col='#b3a796')
    T.stroke([(x, base - h*0.45), (x - 210, base - h*0.66)], lw=26, col='#b3a796')
    sw = 0.05*math.sin(t*1.6)
    for i in range(14):
        lx = x - 260 + (i*97) % 520; ly = base - h - 40 + (i*53) % 220
        leaf(T, lx, ly, 110, 1.2 + 0.4*((i % 3) - 1) + sw, LEAF if i % 2 else LEAF2)

def equals(T, x, y, w=90):
    for dy in (-30, 30):
        T.shape(rect(x - w, y + dy - 16, 2*w, 32), '#ffd43b', lw=8)

def two_prints_hero(T, t, x, y, k):
    """punch hero: koala head + KOALA print = HUMAN print"""
    T.glow(x, y + 40, 420, '#ffe9a8', rings=((1.3, 0.16), (1.0, 0.2)))
    koala(T, t, x - 250*k, y - 175, 0.45*k, emo='shock', hug=False)
    fingerprint(T, x - 250*k, y + 70, 170*k, seed=2, col='#cfd0d8')
    fingerprint(T, x + 250*k, y + 70, 170*k, seed=3, col='#f6d7c3')
    equals(T, x, y + 70, 70)
    label(T.c, 'KOALA', x - 250*k, y + 280, 70, '#cfd0d8', -0.03, 1)
    label(T.c, 'YOU', x + 250*k, y + 280, 70, '#ffb38a', 0.03, 1)

# ------------------------------------------------------------------ shots
def sh_question(K, T, t, u):
    """eucalyptus park, koala hugging the tree, Kiko points; question on screen"""
    T.cx, T.cy, T.z = 540, 1000, 1.08 - 0.05*ease(u/2.5)
    K.world(T, t, False)
    euc_tree(T, t, 300, 1260, 950)
    koala(T, t, 300, 700, 0.62)
    K.nova(T, t, **pose('excited', 'finger_up'))
    K.kiko(T, t, **pose('shock', 'point', look=(-0.6, -0.6)))
    label(T.c, 'KOALA', 700, 300, 140, '#ffffff', -0.04, 1.0)
    label(T.c, 'FINGERPRINTS?!', 640, 450, 110, '#ffd43b', 0.03, 1.0)

def sh_scope(K, T, t, u):
    """microscope board: two big prints, ridge words pop, then '?' which is which"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#1f2a44', '#2b3a5e')
    sl = ease(u/0.45)
    fingerprint(T, 290 - 320*(1 - sl), 1000, 230, seed=2, col='#cfd0d8')
    fingerprint(T, 790 + 320*(1 - sl), 1000, 230, seed=3, col='#f6d7c3')
    for i, (w, col) in enumerate((('LOOPS', '#7fd0ff'), ('SWIRLS', '#ffd43b'), ('RIDGES', '#ff8fa3'))):
        label(T.c, w, 540, 260 + i*120, 100, col, (-0.04, 0.03, -0.02)[i], back((u - 0.4 - i*0.45)/0.3, 1.6))
    if u > 2.4:
        k = back((u - 2.4)/0.3, 1.8)
        label(T.c, 'KOALA?', 290, 1380, 80, '#ffffff', -0.05, k)
        label(T.c, 'HUMAN?', 790, 1380, 80, '#ffffff', 0.05, k)
        label(T.c, 'WHICH IS WHICH?', 540, 1560, 80, '#ffd43b', 0, back((u - 2.8)/0.3, 1.5))
    # magnifier sweep
    mx = 290 + 500*(0.5 + 0.5*math.sin(u*1.3))
    T.stroke([(mx + 150*math.cos(a), 960 + 150*math.sin(a)) for a in [2*math.pi*i/40 for i in range(41)]], lw=16, col='#ffd43b')
    T.stroke([(mx + 106, 1066), (mx + 220, 1180)], lw=26, col='#8a5a3c')

def human_icon(T, x, y, s):
    T.shape(ellipse_pts(x, y - 70*s, 55*s, 55*s), '#ffcfa8', lw=6)
    T.shape([(x - 60*s, y), (x + 60*s, y), (x + 50*s, y + 130*s), (x - 50*s, y + 130*s)], '#4fa3ff', lw=6)

def sh_tree(K, T, t, u):
    """family tree: one trunk splits into two branches, human at one tip, koala at the other; 70+ MILLION YEARS"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    g = ease(u/1.2)
    T.stroke([(540, 1650), (540, 1650 - 450*min(1, g*2))], lw=34, col='#b98a5e')
    if g > 0.5:
        q = ease((g - 0.5)*2)
        for sx in (-1, 1):
            T.stroke([(540, 1200), (540 + sx*300*q, 1200 - 420*q)], lw=28, col='#b98a5e')
    if u > 1.0:
        k = back((u - 1.0)/0.3, 1.5)
        human_icon(T, 240, 700, 1.1*k)
        koala(T, t, 840, 650, 0.45*k, hug=False)
    label(T.c, '70+ MILLION', 540, 300, 130, '#ffd43b', -0.04, back((u - 0.2)/0.3, 1.6))
    label(T.c, 'YEARS APART', 540, 440, 100, '#ffffff', 0.03, back((u - 0.5)/0.3, 1.6))
    if u > 2.6:
        label(T.c, 'EVOLVED TWICE!', 540, 1560, 90, '#7dff9a', -0.02, back((u - 2.6)/0.3, 1.6))

def sh_grip(K, T, t, u):
    """big koala paw closing on eucalyptus leaves, ridges glowing, GRIP! + FEEL!"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*u
    board(T, t, '#1d3b2c', '#28513d')
    T.stroke([(-100, 1250), (1200, 1050)], lw=60, col='#b3a796')
    for i in range(7):
        leaf(T, 120 + i*140, 1150 - i*28, 160, -1.1 + 0.3*(i % 3), LEAF if i % 2 else LEAF2)
    cl = ease((u - 0.3)/0.8)
    px, py = 560, 900 + 140*cl
    T.shape(ellipse_pts(px, py, 210, 170), KG, shadow=KG2, lw=9)
    for j, (fx, fy) in enumerate(((-150, 120), (-60, 170), (60, 170), (150, 120))):
        dx, dy = px + fx, py + fy - 40*(1 - cl)
        fingerprint(T, dx, dy, 62, seed=j, col='#55505c', ridge='#c9c4cf', lw=4)
    if u > 0.9:
        label(T.c, 'GRIP!', 300, 420, 140, '#ffd43b', -0.06, back((u - 0.9)/0.3, 1.7))
    if u > 1.6:
        label(T.c, 'FEEL!', 780, 560, 140, '#7fd0ff', 0.06, back((u - 1.6)/0.3, 1.7))

def sh_myth_intro(K, T, t, u):
    """detective magnifier over a koala print with 'POLICE FOOLED?' headline"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#2b1f2f', '#3d2b42')
    fingerprint(T, 540, 1050, 260, seed=2, col='#cfd0d8')
    for i in range(6):
        T.flat(rect(-100 + i*240, 1500, 160, 70), '#ffd43b')
        T.flat(rect(60 + i*240, 1500, 80, 70), '#1d1420')
    label(T.c, 'POLICE', 540, 300, 140, '#ffffff', -0.04, back(u/0.3, 1.6))
    label(T.c, 'FOOLED?', 540, 460, 140, '#ff8fa3', 0.03, back((u - 0.2)/0.3, 1.6))

def shots(K):
    K.punch(0.0, 'KOALA = YOU?!', sub='LOOK-ALIKE PRINTS!', hero=two_prints_hero, bg=('#ffb347', '#3a1f12'))
    K.custom(1.25, sh_question, sfx='swoop')
    K.custom(K.L(1), sh_scope, sfx='pop')
    K.kcu(K.L(2), par=False, emo='shock', gest='hands_head')
    K.custom(K.L(3), sh_tree, sfx='swoop')
    K.custom(K.L(4), sh_grip, sfx='pop')
    K.custom(K.L(5), sh_myth_intro, sfx='swoop')
    K.verdict(K.at(5, 0.55), 'MYTH!', sub='NO PROOF IT EVER HAPPENED')
    K.end(K.L(6), poll=('SO COOL!', 'SO CREEPY!'), par=False)

def thumbnail(c, K):
    """'KOALA LIKE YOU?!' + koala print = human print (in the video) + 'TWINS?!' sticker + shocked Kiko"""
    burst(c, W, H, 540, 1100, '#fff1d6', '#e08a2f', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    koala(T, 0.3, 540, 760, 0.7, emo='shock', hug=False)
    fingerprint(T, 280, 1180, 200, seed=2, col='#cfd0d8')
    fingerprint(T, 800, 1180, 200, seed=3, col='#f6d7c3')
    equals(T, 540, 1180, 80)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=540, y=1980, s=0.95, look=(0, -0.4)))
    big_text(c, 'KOALA', 540, 230, 190, max_w=1010)
    big_text(c, 'LIKE YOU?!', 540, 420, 160, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 870, 600, 120, 'TWINS?!', '#ff4f7a', 0.12)
