# SPINE: the SAME hot chocolate is poured into white, red, cream and orange cups, so 57 tasters' eyes change the taste:
# the orange and cream cups taste more chocolatey, because the warm cup makes the brown look richer before the first sip.
"""EP55 - Does hot chocolate taste BETTER in an orange cup? (Short, IS IT TRUE? format, 14th IS IT TRUE?)
Format: IS IT TRUE? (TRUE! verdict, 'in a real taste test'). Mandatory K.punch frame-0 hook ('TASTES BETTER?!' + giant
orange mug next to a plain white mug + shocked Kiko, all visible at 0.0 s) and a seamless loop (last frame = frame 0).
No portal.
Topic family: food psychology / senses (how what you SEE changes what you TASTE). Yesterday's Shorts were ocean animals
(deepest divers), electricity / winter physics (static shock) and sky astronomy (later sunsets); today's 02:30 Short was
cold physics (coldest place ladder). So this is a different family. December + US prime time: hot-chocolate season.
Experiment (one variable): TRY-IT-AT-HOME ending. The last line gives a home test anyone can do tonight with two mugs
('same cocoa, two mugs'), a share trigger, instead of only a poll. Compare comments/shares and likes/views with Mint /
Popcorn / Ears pop.
Gate score: curiosity 5 (a cup colour changes taste?!), relatable 5 (everyone drinks from mugs; hot cocoa season),
visual 4 (one pot poured into 4 coloured cups, taste meters fill), fact certainty 4 (one peer-reviewed study, reported by
Oxford, ScienceDaily/EurekAlert, Scientific American, CBS), freshness 4 (few Shorts; most coverage is 2013 text news)
= 22/25.
Facts (checked, 2+ sources each):
- Piqueras-Fiszman & Spence, 'The Influence of the Color of the Cup on Consumers' Perception of a Hot Beverage',
  Journal of Sensory Studies 27(5):324-331, 2012 (Universitat Politecnica de Valencia + University of Oxford).
- 57 participants tasted hot chocolate from four same-size plastic cups: white, cream (dark cream), red and orange
  (orange with a white inside) (Oxford abstract, ScienceDaily/EurekAlert Jan 2013, Scientific American 2013).
- The orange and cream cups enhanced the chocolate flavour and people liked the drink more (Oxford abstract;
  ScienceDaily/EurekAlert: flavour better in orange or cream cups than white or red; SciAm: orange-cup cocoa rated more
  likable and 'chocolaty').
- Sweetness and aroma were hardly changed, but in the cream cup it was rated slightly sweeter and more aromatic
  (ScienceDaily/EurekAlert; Oxford abstract).
- Why (stated as 'scientists think'): the cup colour sets expectations; the orange cup may make the cocoa's brown look
  richer (SciAm summary of the researchers). Piqueras-Fiszman: the container's colour 'can enhance some attributes like
  taste and aroma' and there is 'no fixed rule' for which colour (ScienceDaily/EurekAlert).
- Honest limits: one study; the script says 'in a 2012 taste test' and avoids 'always'.
Sources: University of Oxford (publication abstract), ScienceDaily / EurekAlert (IFT / Wiley release, Jan 2013),
Scientific American 60-Second Science (Jan 2013), CBS News (Jan 2013).
No real people shown, no brands (plain coloured mugs, plain pot)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Whoa! Hot chocolate tastes better in the orange cup!",
         cap="WHOA! Hot chocolate tastes BETTER in the ORANGE cup!", gap=0.1),
    dict(who=N, text="Same hot chocolate! But scientists tested it: white, red, cream and orange cups.",
         cap="SAME hot chocolate! But scientists TESTED it: white, red, cream and orange cups!", gap=0.1),
    dict(who=N, text="Fifty seven tasters. Orange and cream won. More chocolatey, and people liked it more!",
         cap="57 tasters. ORANGE and CREAM won! More CHOCOLATEY... and people liked it MORE!", gap=0.12),
    dict(who=K_, text="But how? It's the same drink!", cap="But HOW?! It's the SAME drink!", gap=0.08),
    dict(who=N, text="Your eyes taste first! Scientists think the warm cup makes the brown look richer, so your brain expects more chocolate.",
         cap="Your EYES taste first! The warm cup makes the brown look RICHER... so your brain expects MORE chocolate!", gap=0.1),
    dict(who=K_, text="Try it tonight. Same cocoa, two mugs! Team orange or team white? Comment below!",
         cap="Try it TONIGHT: same cocoa, TWO mugs! Team ORANGE or team WHITE? Comment below!", gap=1.3),
]
META = dict(
    id='ep55_orange_cup', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Does Hot Chocolate Taste BETTER in an Orange Cup? \U0001F300 #Swirlverse",
    description=("Does hot chocolate really taste better in an orange cup? In a 2012 taste test (Journal of Sensory Studies, "
                 "University of Oxford + Universitat Politecnica de Valencia), 57 people tasted hot chocolate from white, "
                 "cream, red and orange cups. The orange and cream cups made it taste more chocolatey, and people liked it "
                 "more. ☕\n"
                 "Why? Your eyes 'taste' first: scientists think the warm-coloured cup makes the brown cocoa look richer, so "
                 "your brain expects more chocolate. In the cream cup it even tasted a little sweeter. It's one study, so "
                 "try it yourself tonight: same cocoa, two mugs!\n"
                 "Team ORANGE or team WHITE? Comment below \U0001F447\n\n"
                 "Sources: Piqueras-Fiszman & Spence 2012 (Journal of Sensory Studies; University of Oxford), "
                 "ScienceDaily / EurekAlert (2013), Scientific American (2013).\n\n"
                 "#shorts #science #hotchocolate #funfacts #psychology #swirlverse"),
    tags=['does hot chocolate taste better in an orange cup', 'hot chocolate orange cup', 'cup color taste',
          'hot chocolate science', 'food psychology', 'taste test', 'colour changes taste', 'cocoa', 'is it true',
          'science facts', 'science shorts', 'christmas science', 'brain tricks', 'swirlverse', 'animation'],
    topic='does hot chocolate taste better in an orange cup / cup colour changes taste (Piqueras-Fiszman & Spence 2012, J Sensory Studies: 57 tasters, white/cream/red/orange cups, orange + cream enhanced chocolate flavour and liking, cream slightly sweeter + more aromatic - Oxford abstract, ScienceDaily/EurekAlert, SciAm; warm cup may make brown look richer = expectation)',
    category='food psychology / senses (vision changes taste)',
    hook="K.punch TASTES BETTER?! + IN AN ORANGE CUP! + giant orange mug beside a white mug + Kiko shock at frame 0 -> room: Kiko sips from the orange mug (YUM!), Nova holds the same pot (SAME COCOA?!) -> board: one pot pours into 4 cups white/red/cream/orange -> 57 TASTERS row + CHOCOLATEY meters fill: white + red low, cream + orange high (WINNERS) -> TRUE! stamp 'in a 2012 taste test' -> Kiko close-up HOW?! -> eye board: eye looks at the orange cup, brown glows richer, brain bubble MORE CHOCOLATE!, tongue YES! (EYES TASTE FIRST) -> punch frame rebuilt with TRY IT TONIGHT + TEAM ORANGE / TEAM WHITE chips (loop=True, last frame = frame 0)",
)
DROPS = []

ORANGE, ORANGE2 = '#ff8a1f', '#d9660a'
WHITE_C, WHITE2 = '#ffffff', '#d9dde6'
RED_C, RED2 = '#ff3049', '#c41530'
CREAM_C, CREAM2 = '#f3dcae', '#d4b57c'
COCOA, COCOA2 = '#7a4428', '#5a2e18'
CUPS = [('WHITE', WHITE_C, WHITE2, 0.30), ('RED', RED_C, RED2, 0.34), ('CREAM', CREAM_C, CREAM2, 0.86), ('ORANGE', ORANGE, ORANGE2, 0.92)]

# ------------------------------------------------------------------ props
def steam(T, t, x, y, s=1.0, k=1.0):
    if k <= 0: return
    for i in range(3):
        ph = (t*0.7 + i/3.0) % 1.0
        xs = x + (i - 1)*40*s
        pts = [(xs + 18*s*math.sin(j*0.9 + t*3 + i), y - (j*26 + ph*60)*s) for j in range(7)]
        T.stroke(pts, lw=9*s, col='#ffffff', alpha=0.75*(1 - ph)*k)

def mug(T, t, x, y, s=1.0, col=ORANGE, col2=ORANGE2, fill=0.85, hot=1.0, rich=0.0, handle=1):
    """plain mug, bottom-centre at (x, y); fill = cocoa level 0..1; rich glows the cocoa warmer"""
    w, h = 150*s, 210*s
    body = [(x - w, y - h), (x + w, y - h), (x + w*0.88, y), (x - w*0.88, y)]
    hx = x + handle*w*0.96
    T.shape(ellipse_pts(hx + handle*38*s, y - h*0.5, 58*s, 70*s), col, shadow=col2, lw=8)
    T.shape(ellipse_pts(hx + handle*38*s, y - h*0.5, 26*s, 36*s), '#00000000' if False else mixc(col2, '#1d1420', 0.2), lw=6)
    T.shape(body, col, shadow=col2, shade_dir=(1, 0.2), shade_w=0.28, lw=8)
    T.shape(ellipse_pts(x, y - h, w, 34*s), '#ffffff' if fill <= 0 else mixc(col, '#ffffff', 0.5), lw=7)
    if fill > 0:
        cc = mixc(COCOA, '#a8572a', rich)
        T.shape(ellipse_pts(x, y - h + 4*s, w*0.86, 26*s*0.86), cc, lw=5)
        T.shape(ellipse_pts(x - w*0.25, y - h, w*0.22, 7*s), '#ffffff', lw=0, line=False, alpha=0.35)
        if rich > 0:
            T.glow(x, y - h, w*0.8*rich, '#ffb35a', sy=0.3)
    steam(T, t, x, y - h - 30*s, s, hot)

def pot(T, x, y, s=1.0, tilt=0.0):
    cr, sr = math.cos(tilt), math.sin(tilt)
    def R(px, py): return (x + (px*cr - py*sr)*s, y + (px*sr + py*cr)*s)
    T.shape([R(-120, -90), R(120, -90), R(110, 90), R(-110, 90)], '#9aa7b8', shadow='#6f7c8f', shade_dir=(1, 0), shade_w=0.3, lw=8)
    T.shape([R(120, -80), R(170, -100), R(170, -70), R(118, -50)], '#9aa7b8', lw=7)
    T.shape([R(-120, -40), R(-260, -40), R(-260, -10), R(-120, -10)], '#3a3346', lw=6)
    return R(170, -85)

def taster(T, x, y, s, col, emo_k=0.0):
    T.shape(ellipse_pts(x, y + 60*s, 46*s, 52*s), col, lw=5)
    T.shape(ellipse_pts(x, y, 38*s, 38*s), '#ffd9b8', lw=5)
    T.dot(x - 12*s, y - 4*s, 5*s, '#1d1420'); T.dot(x + 12*s, y - 4*s, 5*s, '#1d1420')
    T.stroke([(x - 12*s, y + 14*s), (x, y + (14 + 8*emo_k)*s), (x + 12*s, y + 14*s)], lw=4*s, col='#1d1420')

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#ffb35a', '#4a1a08')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.5, -0.1))

def cup_hero(T, t, x, y, k):
    """punch hero: a giant steaming orange mug (front) with a plain white mug behind it, a sparkle burst"""
    mug(T, t, 180, 1000, 0.75, WHITE_C, WHITE2, 0.85, 1.0, 0.0)
    mug(T, t, 360, 1260, 1.25*k, ORANGE, ORANGE2, 0.85, 1.0, 0.6)
    for i in range(5):
        a = i*1.26 + t*0.8
        T.shape(star(360 + 300*math.cos(a), 920 + 170*math.sin(a), 30, 12, 4, a), '#fff2a0', lw=4)

def punch_words(c, u):
    label(c, 'TASTES BETTER?!', 540, 300, 140, '#ffffff', -0.04, 1.0 + 0.03*math.sin(u*6))
    label(c, 'IN AN ORANGE CUP!', 540, 470, 80, '#ffd43b', 0.03, 1.0)

def sh_room(K, T, t, u):
    """room: Kiko (left) sips from the orange mug, YUM!; Nova (right) holds the same pot: SAME COCOA?!"""
    T.cx, T.cy, T.z = 540, 1080, 1.1 - 0.05*ease(u/2.0)
    K.world(T, t, False)
    PK = pose('happy', 'rest', x=300, y=1640, s=0.95, face=1, look=(0.5, 0.1), armF=((60, -330), -20))
    K.kiko(T, t, **PK)
    mug(T, t, 480, 1330, 0.55, ORANGE, ORANGE2, 0.8, 1.0, 0.4, handle=-1)
    K.nova(T, t, **pose('smug', 'present', x=820, y=1640, s=0.92, face=-1, look=(-0.6, 0)))
    pot(T, 640, 1400, 0.55, 0.15)
    mug(T, t, 660, 1620, 0.45, WHITE_C, WHITE2, 0.8, 1.0, 0.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'YUM!', 260, 700, 110, '#ffd43b', -0.08, back((u - 0.1)/0.3, 1.7))
    label(T.c, 'SAME COCOA?!', 540, 330, 120, '#ffffff', -0.04, back((u - 0.4)/0.3, 1.6))

def sh_pour(K, T, t, u):
    """board: one pot glides along and fills four cups: white, red, cream, orange (the same drink in every cup)"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#3a2216', '#4d2e1e')
    xs = [150, 400, 650, 900]
    dur = 0.55
    for i, (name, col, col2, _) in enumerate(CUPS):
        f = ease((u - 0.2 - i*dur)/dur)
        mug(T, t, xs[i], 1380, 0.62, col, col2, f if f > 0.05 else 0, f, 0.0, handle=1)
        label(T.c, name, xs[i], 1480, 56, col if name != 'WHITE' else '#ffffff', 0, back((u - 0.2 - i*dur)/0.3, 1.4), FONT, 10)
    px = xs[0] + (xs[3] - xs[0])*clamp((u - 0.2)/(4*dur))
    spout = pot(T, px - 150, 900, 0.8, 0.55)
    if 0.1 < u < 0.2 + 4*dur:
        T.stroke([spout, (spout[0] + 6, spout[1] + 160), (px, 1230)], lw=22, col=COCOA)
    label(T.c, 'SAME HOT CHOCOLATE', 540, 330, 96, '#ffd43b', -0.03, back((u - 0.05)/0.3, 1.5))
    label(T.c, '4 CUP COLORS', 540, 1580, 80, '#ffffff', 0.02, back((u - 1.0)/0.3, 1.5))

def sh_meters(K, T, t, u):
    """57 TASTERS row, then a CHOCOLATEY meter fills above each cup: white + red low, cream + orange high"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    label(T.c, '57 TASTERS', 540, 300, 120, '#ffffff', -0.03, back(u/0.3, 1.5))
    for i in range(12):
        k = ease((u - 0.1 - i*0.03)/0.2)
        if k > 0: taster(T, 70 + i*85, 470 - 20*(1 - k), 0.85, ['#4fd8ff', '#ff4fa3', '#ffd43b', '#5cc46b'][i % 4], ease((u - 2.2)/0.4))
    label(T.c, 'CHOCOLATEY?', 540, 640, 70, '#c9b8ff', 0, back((u - 0.4)/0.3, 1.4), FONT, 10)
    xs = [150, 400, 650, 900]
    for i, (name, col, col2, v) in enumerate(CUPS):
        mug(T, t, xs[i], 1560, 0.5, col, col2, 0.85, 0.6, 0.6 if v > 0.5 else 0.0)
        k = ease((u - 0.7 - i*0.35)/0.6); h = 600*v*k
        T.shape(rect(xs[i] - 70, 1360 - h, 140, max(h, 2)), col, shadow=col2, shade_dir=(1, 0), shade_w=0.2, lw=7)
        if v > 0.5 and k > 0.9:
            T.shape(star(xs[i], 1360 - h - 60, 54, 22, 5, u), '#ffd43b', lw=5)
    label(T.c, 'WINNERS!', 775, 1700, 90, '#ffd43b', 0.03, back((u - 2.2)/0.3, 1.7))

def sh_how(K, T, t, u):
    """Kiko close-up, puzzled, holding the orange mug: HOW?!"""
    T.cx, T.cy, T.z = 360, 1120, 1.75 + 0.04*u
    K.world(T, t, False)
    K.kiko(T, t, **pose('confused', 'shrug', x=360, y=1640, s=0.95, face=1, look=(0.3, -0.4), jit=jitter(t, 3)))
    mug(T, t, 520, 1330, 0.45, ORANGE, ORANGE2, 0.8, 1.0, 0.3, handle=1)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HOW?!', 540, 330, 170, '#ffd43b', -0.05, back((u - 0.05)/0.25, 1.8))

def eye_icon(T, x, y, s, look=0.0):
    T.shape(ellipse_pts(x, y, 150*s, 90*s), '#ffffff', lw=8)
    T.shape(ellipse_pts(x + look*40*s, y, 56*s, 56*s), '#3a8fd8', lw=6)
    T.dot(x + look*48*s, y, 26*s, '#1d1420')
    T.dot(x + look*48*s - 14*s, y - 14*s, 9*s, '#ffffff')

def sh_eyes(K, T, t, u):
    """board: an eye looks at the orange cup, the brown cocoa glows richer, the brain bubble says MORE CHOCOLATE!,
    then the tongue agrees: YES!"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#3a2216', '#4d2e1e')
    eye_icon(T, 260, 760, 1.1, look=0.8)
    rich = ease((u - 0.6)/0.8)
    mug(T, t, 760, 1100, 0.95, ORANGE, ORANGE2, 0.85, 1.0, rich)
    for i in range(5):
        ph = (u*1.4 + i/5.0) % 1.0
        T.dot(400 + 260*ph, 790 + 120*ph, 10, '#ffd43b')
    label(T.c, 'EYES TASTE FIRST!', 540, 300, 104, '#ffffff', -0.03, back((u - 0.05)/0.3, 1.5))
    label(T.c, 'RICHER BROWN', 760, 660, 66, '#ffb35a', 0.03, back((u - 0.9)/0.3, 1.5), FONT, 10)
    kb = back((u - 1.9)/0.3, 1.5)
    if kb > 0:
        T.shape(ellipse_pts(330, 1360, 290*kb, 130*kb), '#ffffff', lw=8)
        T.shape(ellipse_pts(470, 1520, 26*kb, 20*kb), '#ffffff', lw=6)
        T.shape(ellipse_pts(520, 1590, 14*kb, 11*kb), '#ffffff', lw=5)
        label(T.c, 'MORE', 330, 1340, 70, COCOA, -0.02, kb)
        label(T.c, 'CHOCOLATE!', 330, 1420, 70, COCOA, -0.02, kb)
    # tongue says YES
    kt = ease((u - 3.4)/0.3)
    if kt > 0:
        T.shape(ellipse_pts(780, 1550, 150*kt, 80*kt), '#ff6f8e', shadow='#d94a6c', lw=7)
        T.stroke([(780, 1490), (780, 1590)], lw=5, col='#d94a6c')
        label(T.c, 'YES!', 780, 1420, 100, '#ffd43b', 0.06, back((u - 3.5)/0.25, 1.8))

def sh_cream(K, T, t, u):
    """bonus: cream cup tasted A BIT SWEETER (sweetness meter cream > white), sugar sparkles"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#2a1f4a', '#3a2e63')
    label(T.c, 'CREAM CUP:', 540, 320, 110, CREAM_C, -0.03, back(u/0.3, 1.5))
    label(T.c, 'A BIT SWEETER!', 540, 470, 96, '#ffffff', 0.02, back((u - 0.3)/0.3, 1.5))
    for i, (name, col, col2, v, x) in enumerate((('WHITE', WHITE_C, WHITE2, 0.55, 330), ('CREAM', CREAM_C, CREAM2, 0.72, 750))):
        mug(T, t, x, 1560, 0.6, col, col2, 0.85, 0.7, 0.0)
        k = ease((u - 0.4 - i*0.4)/0.6); h = 620*v*k
        T.shape(rect(x - 90, 1300 - h, 180, max(h, 2)), col, shadow=col2, shade_dir=(1, 0), shade_w=0.2, lw=7)
    label(T.c, 'SWEETNESS', 540, 1700, 64, '#c9b8ff', 0, back((u - 0.5)/0.3, 1.4), FONT, 10)

def shots(K):
    K.punch(0.0, 'TASTES BETTER?!', sub='IN AN ORANGE CUP!', hero=cup_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_room, sfx='swoop')
    K.sfx += [(1.35, 'pop', 0.2)]
    K.custom(K.L(1), sh_pour, sfx='bubble')
    K.sfx += [(K.L(1) + 0.2 + i*0.55, 'blip', 0.16) for i in range(4)]
    K.custom(K.L(2), sh_meters, sfx='pop')
    K.sfx += [(K.L(2) + 1.3 + i*0.35, 'blip', 0.16) for i in range(4)]
    K.verdict(K.at(2, 0.78), 'TRUE!', col='#34d27b', sub='IN A REAL 2012 TASTE TEST')
    K.custom(K.L(3), sh_how, sfx='swoop')
    K.custom(K.L(4), sh_eyes, sfx='pop')
    K.sfx += [(K.L(4) + 1.9, 'pop', 0.2), (K.L(4) + 3.5, 'chime', 0.2)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(5)
    K.punch(t_end, 'TASTES BETTER?!', sub='IN AN ORANGE CUP!', hero=cup_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 300, 1420, 'TEAM ORANGE', '#ff8a1f', back((u - 0.6)/0.3, 1.6))
        poll_chip(T.c, 300, 1560, 'TEAM WHITE', '#3a8fd8', back((u - 1.1)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.6, 'pop', 0.22), (t_end + 1.1, 'pop', 0.22)]

def thumbnail(c, K):
    """'SAME COCOA, BETTER TASTE?!' + giant orange mug + white mug + shocked Kiko (exactly what the video shows) + sticker"""
    burst(c, W, H, 540, 1150, '#ffe2bf', '#b5520f', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    mug(T, 0.3, 180, 1080, 0.75, WHITE_C, WHITE2, 0.85, 1.0, 0.0)
    mug(T, 0.3, 360, 1360, 1.3, ORANGE, ORANGE2, 0.85, 1.0, 0.6)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=780, y=1930, s=1.05, face=1))
    big_text(c, 'ORANGE CUP', 540, 240, 160, hl=0, hl_col='#ff8a1f', max_w=1010)
    big_text(c, 'TASTES BETTER?!', 540, 420, 140, max_w=1010)
    emoji_burst(c, 820, 700, 120, 'TRUE!', '#34d27b', 0.12)
