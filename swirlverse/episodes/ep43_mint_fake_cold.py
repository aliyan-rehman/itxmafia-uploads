# SPINE: Kiko eats a peppermint, so menthol switches on her tongue's cold sensors and they shout COLD to her brain while
# the thermometer never moves, so the next sip of water feels like ice (and chili pulls the same trick with heat).
"""EP43 - Why does MINT feel cold? (Short, WHY format, 9th WHY)
Format: WHY (everyday sense mystery). Mandatory K.punch frame-0 hook ('FAKE COLD!' + giant frosty peppermint + Kiko
blowing icy breath, fully visible at 0.0 s) and a seamless loop (last frame = frame 0). No portal.
Topic family: senses / food chemistry (taste + temperature sensors). Yesterday's two Shorts were animals (sleep ladder) and
winter physics / heat conduction (tongue on a frozen pole); today's 02:30 Short was space (Jupiter). So this is a different
family. December + US prime time: peppermint candy season.
Experiment (one variable): HOOK = the ANSWER as a plain statement at frame 0 ('FAKE COLD!', no question mark), instead of
a question / claim with '?!' (STUCK?!, RADIOACTIVE?!, INTO JUPITER?!).
Gate score: curiosity 4 (why does a candy feel icy?), relatable 5 (everyone has had mint gum / toothpaste + cold water),
visual 4 (frost breath, sensors switching on, thermometer that never moves, fake ice vs fake fire), fact certainty 5
(Nobel Prize press release, UCSF, Live Science, Southern Cross University / The Conversation 2026), freshness 4 (few
Shorts show the 'water feels colder after mint' part; 2026 SCU explainer shows it is a live question) = 22/25.
Facts (checked, 2+ sources each):
- Mint plants make menthol (Live Science: 'menthol in mint'; UCSF: 'menthol, a natural product of mint'; SCU 2026).
- Menthol switches on the cold sensor TRPM8 in nerve endings, so the brain feels cold although nothing got colder:
  'menthol tricks our bodies into feeling cold, even though we're not' / 'The cooling is all sensation' (Live Science,
  quoting Wise); UCSF 2007 (Julius lab: TRPM8 activated by menthol and cool air; cloned 2002, Nature).
- Water feels colder after mint: the receptors are 'open and primed to sense cold, so any liquid or air that is somewhat cool
  will feel even colder than it really is' (Southern Cross University / The Conversation, Jan 2026; Live Science).
- Chili: capsaicin switches on the heat sensor TRPV1, a burning feeling with no real heat (Nobel press release 2021;
  UCSF; SCU: 'in the same way that chilli tricks your brain into sensing heat').
- David Julius and Ardem Patapoutian won the 2021 Nobel Prize in Physiology or Medicine 'for their discoveries of receptors
  for temperature and touch'; both used menthol to find TRPM8, Julius used capsaicin to find TRPV1 (nobelprize.org).
Sources: NobelPrize.org 2021 press release, UCSF News 2007, Live Science 2019, Southern Cross University / The Conversation 2026.
No real people shown, no brands (plain red-and-white peppermint swirl, plain glass of water, plain chili)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="This mint is freezing my mouth!", cap="This mint is FREEZING my mouth!", gap=0.12),
    dict(who=N, text="Nope! Your mouth didn't get any colder. It's fake cold!",
         cap="NOPE! Your mouth didn't get ANY colder. It's FAKE cold!", gap=0.12),
    dict(who=N, text="Mint makes menthol, and menthol flips on your tongue's cold sensors.",
         cap="Mint makes MENTHOL... and menthol flips ON your tongue's COLD sensors!", gap=0.12),
    dict(who=N, text="So they yell cold to your brain, with zero real cold!",
         cap="So they YELL 'COLD!' to your brain... with ZERO real cold!", gap=0.1),
    dict(who=K_, text="Then why does water feel like ice after?", cap="Then why does WATER feel like ICE after?", gap=0.1),
    dict(who=N, text="Those sensors are already switched on, so cool water feels even colder.",
         cap="Those sensors are already switched ON... so cool water feels EVEN colder!", gap=0.12),
    dict(who=N, text="Chili does it with your heat sensors. Fake fire! Finding these sensors won a Nobel Prize.",
         cap="CHILI does it with your HEAT sensors. FAKE FIRE! Finding these sensors won a NOBEL PRIZE!", gap=0.12),
    dict(who=K_, text="Team mint or team chili? Comment below, and send this to your mint lover!",
         cap="Team MINT or team CHILI? Comment below... and send this to your MINT lover!", gap=1.3),
]
META = dict(
    id='ep43_mint_fake_cold', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does MINT Feel Cold? \U0001F300 #Swirlverse",
    description=("Why does mint feel cold? Mint plants make menthol, and menthol switches on the cold sensors in your "
                 "tongue (a sensor called TRPM8). They tell your brain 'COLD!', but your mouth didn't get any colder: it's "
                 "a fake cold feeling. ❄️\n"
                 "That's also why water feels icy after mint gum or toothpaste: the cold sensors are already switched on, "
                 "so cool water feels even colder than it really is. Chili does the same trick with your heat sensors "
                 "(capsaicin and TRPV1), so it feels hot with no real heat. 🌶️ The scientists who found these sensors, "
                 "David Julius and Ardem Patapoutian, won the 2021 Nobel Prize in Physiology or Medicine.\n"
                 "Team MINT or team CHILI? Comment below \U0001F447\n\n"
                 "Sources: NobelPrize.org (2021 press release), UCSF News, Live Science, Southern Cross University / "
                 "The Conversation (2026).\n\n"
                 "#shorts #science #mint #funfacts #whyfacts #swirlverse"),
    tags=['why does mint feel cold', 'mint cold', 'menthol', 'why does water feel cold after mint', 'peppermint science',
          'fake cold', 'chili fake heat', 'TRPM8', 'senses science', 'why facts', 'science facts', 'science shorts',
          'christmas science', 'swirlverse', 'animation'],
    topic='why does mint feel cold / menthol fake cold (mint makes menthol; menthol switches on TRPM8 cold sensors, no real temperature drop - Live Science, UCSF; sensors primed so cool water feels colder - SCU/The Conversation 2026; chili capsaicin TRPV1 fake heat; Julius + Patapoutian 2021 Nobel for temperature/touch receptors)',
    category='senses / food chemistry (taste + temperature sensors)',
    hook="K.punch FAKE COLD! + frosty peppermint + Kiko icy breath at frame 0 -> room: Kiko blows frost, Nova's thermometer stays put (SAME TEMP!) -> board: menthol balls click into tongue cold sensors, they light blue -> brain gets COLD! COLD! zaps, FAKE ALARM -> Kiko sips water, freezes into an ice block -> bars: cool water alone vs after mint -> split MINT fake ice vs CHILI fake fire + NOBEL PRIZE 2021 card -> punch frame rebuilt with TEAM MINT / TEAM CHILI chips (loop=True, last frame = frame 0)",
)
DROPS = []

RED, WHITE = '#ff3049', '#ffffff'
ICE, ICE2 = '#e8f8ff', '#9fdcff'
MINT, MINT2 = '#3fd28b', '#22a868'
TONGUE, TONGUE2 = '#ff6f8e', '#d94a6c'
COLD = '#4fd8ff'
HEAT = '#ff5a3c'

# ------------------------------------------------------------------ props
def crystals(T, x, y, r, n=5, seed=1, k=1.0, col='#ffffff'):
    if k <= 0: return
    for i in range(n):
        a = i*2.4 + seed
        cx, cy = x + r*math.cos(a)*0.8, y + r*math.sin(a)*0.6
        s = (12 + 10*((i*37 + seed) % 5)/5.0)*k
        for j in range(3):
            b = j*math.pi/3
            T.stroke([(cx - s*math.cos(b), cy - s*math.sin(b)), (cx + s*math.cos(b), cy + s*math.sin(b))], lw=4, col=col)

def peppermint(T, x, y, r, spin=0.0, frost=1.0):
    """plain red-and-white swirl peppermint candy (no brand)"""
    T.shape(ellipse_pts(x, y, r, r), WHITE, shadow='#d9e6f2', shade_dir=(1, 0.5), shade_w=0.25, lw=8)
    for i in range(6):
        a0 = spin + i*math.pi/3
        pts = [(x, y)]
        for j in range(9):
            a = a0 + j*0.06
            rr = r*0.96*(j/8.0)**0.6
            pts.append((x + rr*math.cos(a + 0.35*(j/8.0)), y + rr*math.sin(a + 0.35*(j/8.0))))
        for j in range(8, -1, -1):
            a = a0 + 0.42 + j*0.02
            rr = r*0.96*(j/8.0)**0.6
            pts.append((x + rr*math.cos(a + 0.35*(j/8.0)), y + rr*math.sin(a + 0.35*(j/8.0))))
        T.shape(pts, RED, lw=0, line=False)
    T.shape(ellipse_pts(x, y, r, r), WHITE, lw=8, alpha=0.0)
    T.stroke(ellipse_pts(x, y, r, r) + [ellipse_pts(x, y, r, r)[0]], lw=8, col='#1d1420')
    T.shape(ellipse_pts(x - r*0.35, y - r*0.4, r*0.22, r*0.1), '#ffffff', lw=0, line=False, alpha=0.7)
    if frost > 0:
        for i in range(7):
            a = i*0.9 + 0.3
            T.shape(ellipse_pts(x + r*1.02*math.cos(a), y + r*1.02*math.sin(a), r*0.16, r*0.08), ICE, lw=4, alpha=0.9*frost)
        crystals(T, x, y, r*1.25, 6, 4, frost*1.4)

def mint_leaf(T, x, y, s=1.0, rot=0.3):
    cr, sr = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px*cr - py*sr)*s, y + (px*sr + py*cr)*s)
    pts = [R(-90*math.cos(a), 46*math.sin(a)*(1.1 if a < math.pi else 0.9)) for a in [i*2*math.pi/40 for i in range(40)]]
    T.shape(pts, MINT, shadow=MINT2, shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.stroke([R(-95, 0), R(80, 0)], lw=5, col=MINT2)
    for k in (-50, -10, 30):
        T.stroke([R(k, 0), R(k + 30, -28)], lw=4, col=MINT2); T.stroke([R(k, 0), R(k + 30, 28)], lw=4, col=MINT2)

def thermometer(T, x, y, h=420, level=0.55, col='#ff3049', label_txt=None):
    T.shape(rect(x - 34, y - h, 68, h + 40), '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y + 60, 62, 62), col, lw=8)
    T.flat(rect(x - 16, y + 20 - (h - 40)*level, 32, (h - 40)*level + 20), col)
    for i in range(7): T.stroke([(x + 12, y - h + 50 + i*52), (x + 34, y - h + 50 + i*52)], lw=5, col='#1d1420')

def breath(T, t, mx, my, s=1.0, dirx=1, k=1.0):
    """icy breath puffs from the mouth"""
    for i in range(5):
        ph = (t*1.1 + i/5.0) % 1.0
        bx = mx + dirx*(40 + 260*ph)*s
        by = my - 10*s - 40*ph*s + 14*math.sin(i*2 + t*4)
        r = (22 + 46*ph)*s
        T.shape(ellipse_pts(bx, by, r, r*0.75), ICE, lw=4, alpha=0.85*(1 - ph)*k)
    crystals(T, mx + dirx*170*s, my - 30*s, 90*s, 4, int(t*3) % 7, 0.9*k)

def kiko_mouth(P):
    Q = Pose(P)
    t = P.get('t', 0)
    HY = -520*(1 + 0.012*math.sin(t*3))
    return Q.p(5, HY + 100)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#4fd8ff', '#0b2a4a')

def mint_hero(T, t, x, y, k):
    """punch hero: giant frosty peppermint (left), a mint leaf and falling snow"""
    for i in range(18):
        r = ((i*7919) % 997)/997.0; q = ((i*104729) % 991)/991.0
        T.dot(40 + 1000*r, (q*1900 + tq(t)*80) % 1900, 6 + 6*r, '#ffffff')
    peppermint(T, 330, 900, 230*k, spin=0.15*t, frost=1.0)
    mint_leaf(T, 160, 1180, 0.9, -0.5)
    mint_leaf(T, 470, 1200, 0.75, 0.6)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.4, -0.2))

def punch_overlay(K, T, t, u):
    """icy breath from punch-Kiko's mouth (punch draws Kiko at x=760, y=1900, s=1.0, face=1)"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*min(u, 1.5)
    mx, my = kiko_mouth(dict(PUNCH_KIKO, x=760, y=1900, s=1.0, face=1, t=t))
    breath(T, t, mx, my, 1.0, dirx=1, k=1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0

def punch_words(T, u):
    label(T.c, 'FAKE COLD!', 540, 300, 150, '#ffffff', -0.04, 1.0 + 0.03*math.sin(u*6))
    label(T.c, 'YOUR MINT LIES!', 540, 470, 80, '#ffd43b', 0.03, 1.0)

def sh_room(K, T, t, u):
    """room: Kiko (left) blows icy breath and shivers; Nova holds a big thermometer that never moves: SAME TEMP!"""
    T.cx, T.cy, T.z = 540, 1050, 1.08 - 0.05*ease(u/2.0)
    K.world(T, t, False)
    PK = pose('shock', 'hands_head', x=300, y=1640, s=0.95, face=1, o=0.7, jit=jitter(t, 5), look=(0.6, -0.1))
    K.kiko(T, t, **PK)
    mx, my = kiko_mouth(dict(PK, t=t))
    breath(T, t, mx, my, 0.9, dirx=1)
    K.nova(T, t, **pose('smug', 'present', x=820, y=1640, s=0.92, face=-1, look=(-0.6, 0)))
    thermometer(T, 640, 1060, 380, 0.55 + 0.004*math.sin(u*10))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'SAME TEMP!', 540, 330, 130, '#ff3049', -0.04, back((u - 0.5)/0.3, 1.6))
    label(T.c, 'NOT ONE BIT COLDER', 540, 490, 66, '#ffffff', 0.02, back((u - 0.9)/0.3, 1.5), FONT, 10)

def sensor(T, x, y, on, s=1.0):
    """a cup-shaped cold sensor on the tongue surface; on (0..1) lights it blue"""
    col = mixc('#8a6fb0', COLD, on)
    T.shape([(x - 44*s, y - 50*s), (x - 26*s, y + 40*s), (x + 26*s, y + 40*s), (x + 44*s, y - 50*s), (x + 18*s, y - 50*s),
             (x + 12*s, y + 6*s), (x - 12*s, y + 6*s), (x - 18*s, y - 50*s)], col, lw=6)
    if on > 0.5:
        T.glow(x, y - 10*s, 60*s, COLD)
        crystals(T, x, y - 80*s, 40*s, 3, int(x) % 7, (on - 0.5)*2)

def sh_tongue(K, T, t, u):
    """board: tongue cross-section with 5 cold sensors; green MENTHOL balls fall from a mint and click into them -> blue"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#14233f', '#1d3157')
    T.shape([(-60, 1180)] + [(x, 1180 + 18*math.sin(x/60)) for x in range(-60, 1160, 40)] + [(1140, 1900), (-60, 1900)],
            TONGUE, shadow=TONGUE2, shade_dir=(0, 1), shade_w=0.3, lw=8)
    xs = [140, 340, 540, 740, 940]
    for i, x in enumerate(xs):
        land = 0.5 + i*0.32
        on = ease((u - land)/0.2)
        sensor(T, x, 1200, on)
        # menthol ball falling into the sensor
        fall = clamp((u - (land - 0.55))/0.55)
        if 0 < fall < 1.0:
            by = 640 + (1190 - 640)*ease(fall)
            T.shape(ellipse_pts(x, by, 30, 30), MINT, shadow=MINT2, lw=6)
        if fall >= 1.0:
            T.shape(ellipse_pts(x, 1180, 26, 26), MINT, shadow=MINT2, lw=6)
    peppermint(T, 540, 560, 95, spin=0.5*u, frost=0.0)
    label(T.c, 'MENTHOL', 540, 330, 130, MINT, -0.04, back((u - 0.1)/0.3, 1.6))
    label(T.c, 'COLD SENSORS', 540, 1460, 90, COLD, 0.02, back((u - 0.8)/0.3, 1.5))
    label(T.c, 'SWITCHED ON!', 540, 1580, 80, '#ffffff', 0.0, back((u - 1.8)/0.3, 1.6))

def brain_icon(T, x, y, s=1.0, col='#ff9fd1'):
    pts = ellipse_pts(x, y, 230*s, 170*s)
    T.shape(pts, col, shadow=mixc(col, '#000000', 0.2), shade_dir=(0, 1), shade_w=0.3, lw=8)
    for k in (-120, -40, 40, 120):
        T.stroke([(x + k*s, y - 140*s), (x + (k + 30)*s, y - 40*s), (x + (k - 20)*s, y + 60*s), (x + k*s, y + 140*s)], lw=6, col=mixc(col, '#000000', 0.35))

def sh_brain(K, T, t, u):
    """nerve zaps race up into the brain shouting COLD!, while a real thermometer beside stays flat: FAKE ALARM"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#2a1f4a', '#3a2e63')
    brain_icon(T, 540, 700, 1.0)
    T.stroke([(540, 1600), (520, 1300), (560, 1100), (540, 880)], lw=14, col='#ffd43b')
    for i in range(4):
        ph = (u*1.6 + i/4.0) % 1.0
        yy = 1600 - 720*ph
        T.shape(star(540 + 20*math.sin(i + u*8), yy, 40, 16, 5, u*4), COLD, lw=5)
    shake = 8*math.sin(u*30) if u > 0.5 else 0
    for i, (dx, dy) in enumerate(((-300, 420), (300, 420), (0, 340))):
        k = back((u - 0.3 - i*0.25)/0.25, 1.7)
        label(T.c, 'COLD!', 540 + dx + shake, 700 - dy + 60, 110, COLD, (-0.1, 0.1, 0.0)[i], k)
    crystals(T, 540, 700, 280, 7, 3, ease((u - 0.4)/0.5))
    thermometer(T, 880, 1500, 330, 0.55)
    label(T.c, 'REAL TEMP', 880, 1680, 54, '#ffffff', 0, 1, FONT, 10)
    label(T.c, 'FAKE ALARM!', 470, 1250, 110, '#ff3049', -0.05, back((u - 1.1)/0.3, 1.7))

def sh_water(K, T, t, u):
    """Kiko sips a glass of water and freezes into a cartoon ice block: BRRR!"""
    T.cx, T.cy, T.z = 420, 1180, 1.45 + 0.04*u
    K.world(T, t, False)
    fr = ease((u - 0.9)/0.35)
    emo = 'confused' if fr < 0.5 else 'shock'
    PK = pose(emo, 'rest', x=360, y=1640, s=0.95, face=1, look=(0.5, 0.1), armF=((40, -300), -30),
              jit=(jitter(t, 6) if fr > 0.5 else 0))
    K.kiko(T, t, **PK)
    mx, my = kiko_mouth(dict(PK, t=t))
    gx, gy = mx + 125, my + 70 - 20*ease(u/0.6)
    T.shape([(gx - 50, gy - 120), (gx + 50, gy - 120), (gx + 40, gy + 60), (gx - 40, gy + 60)], '#dff4ff', lw=6, alpha=0.85)
    T.flat([(gx - 44, gy - 60), (gx + 44, gy - 60), (gx + 38, gy + 54), (gx - 38, gy + 54)], '#7fd0ff', alpha=0.8)
    if fr > 0:
        T.shape(rect(360 - 230, 1640 - 860, 460, 880), ICE2, lw=8, alpha=0.55*fr)
        T.stroke([(360 - 180, 1640 - 800), (360 - 120, 1640 - 740)], lw=10, col='#ffffff', alpha=fr)
        crystals(T, 360, 1100, 260, 7, 5, fr)
        breath(T, t, mx, my, 0.9, dirx=1, k=fr)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ICE WATER?!', 540, 330, 130, COLD, -0.04, back((u - 0.2)/0.3, 1.6))
    if fr > 0.1: label(T.c, 'BRRR!', 760, 760, 140, '#ffffff', 0.08, back((u - 1.0)/0.25, 1.8))

def sh_bars(K, T, t, u):
    """bars: how cold the SAME cool water feels: no mint vs after mint (sensors already on)"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#14233f', '#1d3157')
    label(T.c, 'SAME COOL WATER', 540, 330, 100, '#ffffff', -0.02, back(u/0.3, 1.4))
    label(T.c, 'HOW COLD IT FEELS', 540, 450, 62, '#c9b8ff', 0, back((u - 0.2)/0.3, 1.4), FONT, 10)
    for i, (name, v, col) in enumerate((('NO MINT', 0.38, '#7fd0ff'), ('AFTER MINT', 1.0, COLD))):
        k = ease((u - 0.3 - i*0.6)/0.7); x = 300 + i*480; h = 760*v*k
        T.shape(rect(x - 130, 1380 - h, 260, max(h, 2)), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.15, lw=8)
        label(T.c, name, x, 1470, 64, '#ffffff', 0, 1, FONT, 10)
        if i == 1 and k > 0.6:
            crystals(T, x, 1380 - h - 40, 110, 5, 2, (k - 0.6)*2.5)
    label(T.c, 'SENSORS ALREADY ON!', 540, 1620, 72, '#ffd43b', 0.02, back((u - 1.5)/0.3, 1.5))

def chili(T, x, y, s=1.0, rot=-0.4):
    cr, sr = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px*cr - py*sr)*s, y + (px*sr + py*cr)*s)
    body = [R(-40, -150), R(40, -150), R(52, -60), R(36, 60), R(8, 150), R(-4, 160), R(-26, 60), R(-50, -60)]
    T.shape(body, '#ff2b2b', shadow='#c41515', shade_dir=(1, 0), shade_w=0.3, lw=7)
    T.shape([R(-44, -150), R(44, -150), R(30, -180), R(-30, -180)], MINT2, lw=6)
    T.stroke([R(0, -180), R(10, -230), R(30, -250)], lw=10, col=MINT2)

def fire(T, t, x, y, s=1.0):
    for i in range(4):
        ph = (t*1.6 + i/4.0) % 1.0
        fx = x + (60 + 220*ph)*s
        fy = y - 60*ph*s + 12*math.sin(i*3 + t*7)
        r = (26 + 40*ph)*s
        T.shape([(fx - r, fy), (fx, fy - 1.7*r), (fx + r, fy), (fx, fy + 0.8*r)], '#ffb13b', lw=4, alpha=0.9*(1 - ph))
        T.shape([(fx - r*0.5, fy), (fx, fy - r), (fx + r*0.5, fy), (fx, fy + 0.4*r)], '#ff3d2a', lw=0, line=False, alpha=0.9*(1 - ph))

def sh_split(K, T, t, u):
    """MINT fake ice vs CHILI fake fire; both thermometers stay the same; then the NOBEL PRIZE card"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#123a5c'); T.flat(rect(540, -500, 1100, 3000), '#5c1a14')
    T.stroke([(540, -100), (540, 2100)], lw=10, col='#1d1420')
    peppermint(T, 270, 820, 130, spin=0.3*u, frost=1.0)
    chili(T, 810, 830, 1.15)
    breath(T, t, 180, 1180, 0.8, dirx=1)
    fire(T, t, 700, 1180, 0.8)
    label(T.c, 'MINT', 270, 420, 110, COLD, -0.04, back((u - 0.05)/0.3, 1.5))
    label(T.c, 'CHILI', 810, 420, 110, '#ffb13b', 0.04, back((u - 0.25)/0.3, 1.5))
    label(T.c, 'FAKE ICE', 270, 1420, 84, '#ffffff', -0.03, back((u - 0.5)/0.3, 1.6))
    label(T.c, 'FAKE FIRE', 810, 1420, 84, '#ffffff', 0.03, back((u - 0.9)/0.3, 1.6))
    label(T.c, 'COLD SENSORS', 270, 1530, 54, ICE2, 0, back((u - 1.1)/0.3, 1.4), FONT, 10)
    label(T.c, 'HEAT SENSORS', 810, 1530, 54, '#ffc9a0', 0, back((u - 1.1)/0.3, 1.4), FONT, 10)

def sh_nobel(K, T, t, u):
    """gold medal card: NOBEL PRIZE 2021 for finding the temperature sensors"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#2a1f4a', '#3a2e63')
    k = back((u - 0.05)/0.35, 1.6)
    T.shape(ellipse_pts(540, 900, 230*k, 230*k), '#ffd43b', shadow='#d9a514', shade_dir=(1, 0.4), shade_w=0.3, lw=10)
    T.shape(ellipse_pts(540, 900, 175*k, 175*k), '#ffe680', lw=6)
    T.shape([(430, 600), (480, 680), (540, 620), (600, 680), (650, 600), (620, 520), (460, 520)], '#3a8fd8', lw=7)
    peppermint(T, 470, 910, 62*k, spin=u, frost=0.0)
    chili(T, 615, 910, 0.45*k, -0.3)
    label(T.c, 'NOBEL PRIZE', 540, 330, 130, '#ffd43b', -0.04, back((u - 0.1)/0.3, 1.6))
    label(T.c, '2021', 540, 1260, 150, '#ffffff', 0.03, back((u - 0.5)/0.3, 1.7))
    label(T.c, 'FOR FINDING THESE SENSORS', 540, 1420, 58, '#c9b8ff', 0, back((u - 0.8)/0.3, 1.4), FONT, 10)

def shots(K):
    K.punch(0.0, 'FAKE COLD!', sub='YOUR MINT LIES!', hero=mint_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t_shot, f_punch = K.edl[-1]
    def punch0(T, t):
        f_punch(T, t)
        punch_overlay(K, T, t, t - t_shot)
    K.edl[-1] = (t_shot, punch0)
    K.custom(1.25, sh_room, sfx='swoop')
    K.sfx += [(1.25 + 0.5, 'nope', 0.2)]
    K.custom(K.L(2), sh_tongue, sfx='pop')
    K.sfx += [(K.L(2) + 0.5 + i*0.32, 'blip', 0.16) for i in range(5)]
    K.custom(K.L(3), sh_brain, sfx='whistle_down')
    K.custom(K.L(4), sh_water, sfx='bubble')
    K.sfx += [(K.L(4) + 1.0, 'pop2', 0.24)]
    K.custom(K.L(5), sh_bars, sfx='pop')
    K.custom(K.L(6), sh_split, sfx='swoop')
    K.custom(K.at(6, 0.62), sh_nobel, sfx='chime')
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(7)
    K.punch(t_end, 'FAKE COLD!', sub='YOUR MINT LIES!', hero=mint_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        punch_overlay(K, T, back_t, back_t - t2)
        u = t - t2
        poll_chip(T.c, 290, 1420, 'TEAM MINT', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 290, 1560, 'TEAM CHILI', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'FAKE COLD!' + frosty peppermint + Kiko blowing icy breath (exactly what the video shows) + 'MINT LIES!' sticker"""
    burst(c, W, H, 540, 1150, '#e6f6ff', '#1c6f9a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    peppermint(T, 300, 1050, 250, spin=0.2, frost=1.0)
    PK = dict(PUNCH_KIKO, x=760, y=1930, s=1.05, face=1, t=0.3)
    K.kiko(T, 0.3, **{k: v for k, v in PK.items() if k != 't'})
    mx, my = kiko_mouth(PK)
    breath(T, 0.3, mx, my, 1.0, dirx=1)
    big_text(c, 'MINT IS', 540, 240, 170, max_w=1010)
    big_text(c, 'FAKE COLD!', 540, 430, 170, hl=0, hl_col='#9fdcff', max_w=1010)
    emoji_burst(c, 820, 700, 120, 'BRAIN TRICK!', '#3a8fd8', 0.12)
