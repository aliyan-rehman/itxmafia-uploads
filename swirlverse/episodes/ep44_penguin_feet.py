# SPINE: warm blood flowing DOWN the penguin's leg runs right next to cold blood flowing UP, so it hands its heat back
# before it reaches the feet, so the feet stay ice-cold but never freeze and the body keeps its heat.
"""EP44 - Why Don't PENGUIN Feet Freeze? (Short, WHY format, 10th WHY)
Format: WHY (animal winter mystery). Mandatory K.punch frame-0 hook ('ICE FEET!' + penguin standing on ice + shivering Kiko,
fully visible at 0.0 s) and a seamless loop (last frame = frame 0). No portal.
Topic family: animals / winter biology (body heat). Today's earlier Shorts were space (Jupiter fall, 02:30) and senses /
food chemistry (mint, 07:30), so this is a different family. December: winter + snow + penguins season.
Experiment (one variable): FIRST PAYOFF BY ~3.5 s (retention lesson 12-08: curves fall hardest at seconds 3-7). Line 1 is a
1.5 s question and the answer card ('JUST ABOVE 0 C / NEVER FROZEN') lands at ~3.3 s.
Gate score: curiosity 4 (how do they stand on ice all day?), relatable 4 (cold feet in winter, everyone knows penguins),
visual 5 (red warm tube and blue cold tube side by side, heat dots jumping across), fact certainty 4 (NIEHS, Cool Antarctica,
BBC Discover Wildlife agree), freshness 3 (some Shorts exist; our heat-swap animation + duck twist + loop) = 20/25.
Facts (checked, 2+ sources each):
- Penguin / bird feet are kept just above freezing but never freeze: NIEHS Kids ('the feet approach freezing but never reach
  it', 'stay a rather constant temperature, above freezing'); Cool Antarctica ('never allowed to get below freezing point...
  kept just above'); BBC Discover Wildlife ('a penguin cannot allow its feet to freeze').
- Counter-current heat exchange: warm arterial blood going down passes close to cold venous blood coming back, warming it,
  so little heat reaches the feet / is lost: NIEHS ('Warm arterial blood flowing down to the feet passes close to cold venous
  blood returning from the feet'), BBC Discover Wildlife, Cool Antarctica ('rete mirabile').
- Ducks and other birds of cold places use the same leg heat exchange: NIEHS (birds' feet and legs, counter-current system).
Sources: NIEHS Kids 'Why Don't Birds' Feet and Legs Get Frostbite?', Cool Antarctica 'How do penguins keep warm?',
BBC Discover Wildlife 'Do penguins get chilly feet?'.
No real people, no brands. Generic cartoon penguin and duck (our own drawings)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why don't penguin feet freeze?", cap="Why don't PENGUIN feet FREEZE?", gap=0.1),
    dict(who=N, text="They're ice cold! Just above freezing, but never frozen.",
         cap="They ARE ice cold! Just ABOVE freezing... but NEVER frozen!", gap=0.12),
    dict(who=N, text="The trick is the legs. Warm blood going down runs right next to cold blood coming up.",
         cap="The trick is the LEGS! WARM blood going DOWN runs right next to COLD blood coming UP!", gap=0.1),
    dict(who=N, text="So the warm blood hands its heat back, before it ever reaches the feet!",
         cap="So the warm blood HANDS its heat BACK... before it ever reaches the feet!", gap=0.12),
    dict(who=K_, text="So the heat stays in the body?", cap="So the heat STAYS in the body?", gap=0.1),
    dict(who=N, text="Yep! It's called counter current heat exchange. Ducks do it too!",
         cap="YEP! It's called COUNTER-CURRENT heat exchange. DUCKS do it too!", gap=0.12),
    dict(who=K_, text="Penguin feet or snow boots? Comment below, and send this to someone with cold feet!",
         cap="PENGUIN FEET or SNOW BOOTS? Comment below... and send this to someone with COLD FEET!", gap=1.3),
]
META = dict(
    id='ep44_penguin_feet', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Don't PENGUIN Feet Freeze? \U0001F300 #Swirlverse",
    description=("Why don't penguin feet freeze on the ice? \U0001F427 They ARE ice cold: a penguin keeps its feet just "
                 "above freezing, but never lets them freeze. ❄️\n"
                 "The trick is in the legs. Warm blood flowing down to the feet runs right next to cold blood flowing back "
                 "up, so the warm blood hands its heat back before it reaches the feet. The body keeps its heat, and the "
                 "feet stay just warm enough. Scientists call it counter-current heat exchange, and ducks standing on "
                 "frozen ponds use the same trick.\n"
                 "Team PENGUIN FEET or team SNOW BOOTS? Comment below \U0001F447\n\n"
                 "Sources: NIEHS (U.S. National Institute of Environmental Health Sciences), Cool Antarctica, "
                 "BBC Discover Wildlife.\n\n"
                 "#shorts #science #penguins #animalfacts #funfacts #swirlverse"),
    tags=['why dont penguins feet freeze', 'penguin feet', 'penguins', 'how do penguins stay warm',
          'countercurrent heat exchange', 'why dont ducks feet freeze', 'animal facts', 'winter science',
          'penguin facts', 'why facts', 'science facts', 'science shorts', 'christmas science', 'swirlverse', 'animation'],
    topic="why don't penguin feet freeze / counter-current heat exchange (feet kept just above freezing, never frozen - NIEHS, Cool Antarctica, BBC Discover Wildlife; warm arterial blood going down passes cold venous blood coming up and hands its heat back; body keeps its heat; ducks use the same leg trick)",
    category='animals / winter biology (body heat)',
    hook="K.punch ICE FEET! + penguin on ice + shivering Kiko at frame 0 -> snow: Kiko hops on cold feet next to a calm penguin -> thermometer at the feet: JUST ABOVE 0 C / NEVER FROZEN (~3.3 s) -> leg cross-section: red WARM tube down, blue COLD tube up, heat dots jump across (HEAT SWAP!) -> penguin body glows warm, HEAT STAYS IN -> duck on a frozen pond, same red/blue legs, DUCKS TOO! -> punch frame rebuilt with PENGUIN FEET / SNOW BOOTS chips (loop=True, last frame = frame 0)",
)
DROPS = []

ICE, ICE2 = '#e8f8ff', '#9fdcff'
WARM, WARM2 = '#ff3d4f', '#c41a2e'
COLDB, COLDB2 = '#3a7bff', '#1f4fc4'
HEATC = '#ffb13b'
ORANGE, ORANGE2 = '#ff9a2e', '#d96f0c'
BLACK, BLACK2 = '#2a2c3d', '#16172a'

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

def snowfall(T, t, n=22, seed=0):
    for i in range(n):
        r = ((i*7919 + seed) % 997)/997.0; q = ((i*104729 + seed) % 991)/991.0
        T.dot(-40 + 1160*r, (q*2000 + tq(t)*90*(0.6 + r)) % 2000 - 40, 5 + 7*r, '#ffffff')

def snow_world(T, t, floor=1500):
    """icy Antarctic set: sky gradient bands, far ice cliffs, flat ice floor"""
    for i, col in enumerate(bands('#2b6fd6', '#cdeeff')):
        T.flat(rect(-1500, -1500 + i*700, 4200, 720), col)
    T.shape([(-1500, floor - 260)] + [(x, floor - 330 + 60*math.sin(x/140) + 30*math.sin(x/53)) for x in range(-1500, 2700, 40)] +
            [(2700, floor), (-1500, floor)], '#f4fbff', shadow='#bfe2f7', shade_dir=(0, 1), shade_w=0.4, lw=7)
    T.shape([(-1500, floor), (2700, floor - 10), (2700, 4000), (-1500, 4000)], '#dff3ff', shadow='#a9d8f2', shade_dir=(0, 1), shade_w=0.5, lw=7)
    for i in range(6):
        x = -100 + i*260
        T.stroke([(x, floor + 120 + 30*(i % 2)), (x + 140, floor + 110 + 30*(i % 2))], lw=5, col='#ffffff')

def penguin(T, t, x, y, s=1.0, face=1, flap=0.0, blink=False, legs=False, leg_k=0.0, frost=0.0, glow=0.0):
    """generic cartoon penguin standing with feet at (x, y). legs=True shows a see-through leg with red/blue tubes."""
    def P(px, py): return (x + px*s*face, y + py*s)
    if glow > 0:
        T.glow(x, y - 330*s, 300*s*(0.9 + 0.1*glow), HEATC, rings=((1.4, 0.10*glow), (1.15, 0.18*glow)))
    # feet
    for fx in (-70, 70):
        T.shape([P(fx - 70, 0), P(fx - 40, -40), P(fx + 40, -40), P(fx + 75, 0), P(fx + 40, 14), P(fx, 4), P(fx - 40, 14)],
                ORANGE, shadow=ORANGE2, shade_dir=(0, 1), shade_w=0.3, lw=7)
    if frost > 0:
        crystals(T, x, y - 10*s, 120*s, 5, 3, frost)
    # body
    body = ellipse_pts(x, y - 300*s, 205*s, 290*s)
    T.shape(body, BLACK, shadow=BLACK2, shade_dir=(face, 0.3), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x + 18*s*face, y - 250*s, 150*s, 230*s), '#ffffff', shadow='#dfe8f3', shade_dir=(face, 0.4), shade_w=0.25, lw=6)
    # yellow neck patch (generic)
    T.shape(ellipse_pts(x + 70*s*face, y - 470*s, 50*s, 40*s), '#ffd43b', lw=5)
    # head
    T.shape(ellipse_pts(x + 10*s*face, y - 600*s, 140*s, 125*s), BLACK, shadow=BLACK2, shade_dir=(face, 0.3), shade_w=0.3, lw=8)
    ex, ey = x + 70*s*face, y - 625*s
    T.shape(ellipse_pts(ex, ey, 36*s, (5 if blink else 38)*s), '#ffffff', lw=5)
    if not blink: T.dot(ex + 10*s*face, ey + 4*s, 15*s, '#16172a')
    T.shape([P(115, -620), P(215, -590), P(115, -565)], ORANGE, shadow=ORANGE2, shade_dir=(0, 1), shade_w=0.4, lw=6)
    # flippers
    for side in (-1, 1):
        a = 0.25 + flap*0.6
        bx, by = x + side*185*s, y - 420*s
        T.shape([(bx, by), (bx + side*(70*math.sin(a))*s, by + 260*math.cos(a)*s), (bx + side*(10 + 40*math.sin(a))*s, by + 280*math.cos(a)*s),
                 (bx - side*30*s, by + 40*s)], BLACK, shadow=BLACK2, lw=7)
    if legs and leg_k > 0:
        # see-through leg window with warm (down) and cold (up) tubes
        T.shape(rect(x - 70*s, y - 220*s, 140*s, 230*s), '#ffe9ee', lw=6, alpha=0.9*leg_k)
        T.stroke([(x - 25*s, y - 215*s), (x - 25*s, y - 5*s)], lw=24*s, col=WARM, alpha=leg_k)
        T.stroke([(x + 25*s, y - 5*s), (x + 25*s, y - 215*s)], lw=24*s, col=COLDB, alpha=leg_k)

def thermometer(T, x, y, h=420, level=0.3, col='#3a7bff'):
    T.shape(rect(x - 34, y - h, 68, h + 40), '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y + 60, 62, 62), col, lw=8)
    T.flat(rect(x - 16, y + 20 - (h - 40)*level, 32, (h - 40)*level + 20), col)
    for i in range(7): T.stroke([(x + 12, y - h + 50 + i*52), (x + 34, y - h + 50 + i*52)], lw=5, col='#1d1420')

def kiko_feet_hop(t, u):
    return -40*abs(math.sin(u*7.5))

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#7fd8ff', '#0b2a5a')

def penguin_hero(T, t, x, y, k):
    """punch hero: big penguin on an ice floe (left), frosty ice, falling snow"""
    snowfall(T, t, 18, 3)
    T.shape([(-80, 1380), (680, 1360), (720, 1480), (-80, 1500)], '#eaf8ff', shadow='#a9d8f2', shade_dir=(0, 1), shade_w=0.4, lw=8)
    penguin(T, t, 310, 1390, 0.95*k, face=1, flap=0.15*math.sin(t*3), frost=1.0)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(-0.5, -0.1))

def sh_snow(K, T, t, u):
    """snow: Kiko (right) hops on freezing feet; the penguin (left) stands calm on the ice"""
    T.cx, T.cy, T.z = 540, 1100, 1.1 - 0.04*ease(u/1.5)
    snow_world(T, t, 1640)
    snowfall(T, t, 20, 7)
    penguin(T, t, 300, 1650, 0.85, face=1, blink=blinkf(t, 2.6))
    K.kiko(T, t, **pose('shock', 'hands_head', x=780, y=1640 + kiko_feet_hop(t, u), s=0.9, face=-1, jit=jitter(t, 5), look=(-0.6, 0.2)))
    crystals(T, 780, 1650, 120, 4, 2, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ON ICE ALL DAY?!', 540, 320, 110, '#ffffff', -0.04, 1.0 if u > 0.05 else back(u/0.05))

def sh_temp(K, T, t, u):
    """close on the penguin's feet: a thermometer sits just above the 0 line: JUST ABOVE 0 C / NEVER FROZEN"""
    T.cx, T.cy, T.z = 440, 1320, 1.55 + 0.04*u
    snow_world(T, t, 1640)
    penguin(T, t, 360, 1650, 0.95, face=1, blink=blinkf(t, 2.6), frost=0.6)
    T.cx, T.cy, T.z = 540, 960, 1.0
    thermometer(T, 860, 1250, 520, 0.18 + 0.22*ease(u/0.5))
    T.stroke([(800, 1110), (930, 1110)], lw=8, col='#ff3049')
    label(T.c, '0°C', 980, 1060, 60, '#ff3049', 0, 1, FONT, 10)
    label(T.c, 'JUST ABOVE 0°C', 540, 320, 112, COLDB, -0.03, back((u - 0.0)/0.25, 1.6))
    label(T.c, 'NEVER FROZEN!', 540, 470, 100, '#ffffff', 0.03, back((u - 0.7)/0.3, 1.6))

def leg_tubes(T, t, u, x0=330, x1=750, top=560, bot=1380, swap=1.0):
    """big cross-section: red artery DOWN (left), blue vein UP (right). Heat dots jump left -> right.
    Artery fades red -> purple going down; vein warms blue -> purple -> red going up."""
    n = 12
    for i in range(n):
        f0, f1 = i/n, (i + 1)/n
        y0, y1 = top + (bot - top)*f0, top + (bot - top)*f1
        a_col = mixc(WARM, '#8a5cff', min(1, f1*1.1*swap + 0.0))
        v_col = mixc('#8a5cff', WARM, (1 - f1)*swap) if swap > 0 else COLDB
        v_col = mixc(COLDB, v_col, min(1, swap))
        T.flat(rect(x0 - 70, y0, 140, y1 - y0 + 2), a_col)
        T.flat(rect(x1 - 70, y0, 140, y1 - y0 + 2), v_col)
    T.stroke([(x0 - 70, top), (x0 - 70, bot)], lw=8, col='#1d1420'); T.stroke([(x0 + 70, top), (x0 + 70, bot)], lw=8, col='#1d1420')
    T.stroke([(x1 - 70, top), (x1 - 70, bot)], lw=8, col='#1d1420'); T.stroke([(x1 + 70, top), (x1 + 70, bot)], lw=8, col='#1d1420')
    # flow chevrons
    for i in range(5):
        ph = (t*0.8 + i/5.0) % 1.0
        ya = top + 40 + (bot - top - 80)*ph
        T.shape([(x0 - 34, ya - 20), (x0, ya + 20), (x0 + 34, ya - 20)], '#ffffff', lw=5, alpha=0.8)
        yv = bot - 40 - (bot - top - 80)*ph
        T.shape([(x1 - 34, yv + 20), (x1, yv - 20), (x1 + 34, yv + 20)], '#ffffff', lw=5, alpha=0.8)
    # heat dots jumping across
    if swap > 0:
        for i in range(7):
            ph = (t*1.3 + i*0.37) % 1.0
            yy = top + 90 + (bot - top - 180)*(i/6.0)
            xx = x0 + 70 + (x1 - x0 - 140)*ease(ph)
            T.shape(ellipse_pts(xx, yy - 40*math.sin(ph*math.pi), 24, 24), HEATC, shadow='#e07b00', lw=5, alpha=swap)

def sh_leg(K, T, t, u):
    """leg cross-section board: WARM tube down, COLD tube up, then the heat starts jumping across"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#14233f', '#1d3157')
    sw = ease((u - 1.6)/0.6)
    leg_tubes(T, t, u, swap=sw)
    # little penguin body at the top, orange foot at the bottom
    T.shape(ellipse_pts(540, 380, 330, 120), BLACK, shadow=BLACK2, lw=8)
    T.shape(ellipse_pts(540, 360, 230, 70), '#ffffff', lw=5)
    T.shape([(200, 1400), (880, 1400), (960, 1500), (120, 1500)], ORANGE, shadow=ORANGE2, shade_dir=(0, 1), shade_w=0.3, lw=8)
    label(T.c, 'WARM DOWN', 330, 1600, 86, WARM, -0.03, back((u - 0.1)/0.3, 1.6))
    label(T.c, 'COLD UP', 750, 1600, 86, '#7fb2ff', 0.03, back((u - 0.9)/0.3, 1.6))
    label(T.c, 'BODY', 540, 380, 70, '#ffd43b', 0, 1, FONT, 10)

def sh_swap(K, T, t, u):
    """zoom into the gap: HEAT SWAP! big heat dots leap from the warm tube to the cold one"""
    T.cx, T.cy, T.z = 540, 980, 1.22 + 0.04*u
    board(T, t, '#14233f', '#1d3157')
    leg_tubes(T, t, u, swap=1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HEAT SWAP!', 540, 300, 140, HEATC, -0.04, back(u/0.25, 1.7))
    label(T.c, 'HEAT GOES BACK UP', 540, 1640, 74, '#ffffff', 0.02, back((u - 0.9)/0.3, 1.5))

def sh_body(K, T, t, u):
    """the penguin's body glows warm, arrows loop heat back up: HEAT STAYS IN; Kiko nods (left)"""
    T.cx, T.cy, T.z = 540, 1150, 1.12 - 0.04*u
    snow_world(T, t, 1640)
    snowfall(T, t, 16, 11)
    penguin(T, t, 640, 1650, 0.95, face=-1, glow=ease(u/0.5), legs=True, leg_k=1.0, blink=blinkf(t, 2.6))
    K.kiko(T, t, **pose('excited', 'rest', x=220, y=1650, s=0.85, face=1, look=(0.6, -0.2)))
    for i in range(3):
        ph = (t*0.9 + i/3.0) % 1.0
        yy = 1600 - 600*ph
        T.shape([(640 - 30, yy + 30), (640, yy - 20), (640 + 30, yy + 30)], HEATC, lw=5, alpha=1 - ph)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HEAT STAYS IN!', 540, 320, 124, HEATC, -0.04, back((u - 0.05)/0.3, 1.6))

def duck(T, t, x, y, s=1.0, face=1):
    """generic cartoon duck standing on ice (feet at x, y) with see-through red/blue legs"""
    def P(px, py): return (x + px*s*face, y + py*s)
    for fx in (-40, 40):
        T.stroke([P(fx - 10, -170), P(fx - 10, -10)], lw=22*s, col=WARM)
        T.stroke([P(fx + 12, -10), P(fx + 12, -170)], lw=22*s, col=COLDB)
        T.shape([P(fx - 60, 0), P(fx, -20), P(fx + 70, 0), P(fx, 14)], ORANGE, shadow=ORANGE2, lw=6)
    T.shape(ellipse_pts(x, y - 300*s, 230*s, 150*s), '#fff6e0', shadow='#e8d6a8', shade_dir=(0, 1), shade_w=0.3, lw=8)
    T.shape([P(-200, -330), P(-300, -400), P(-230, -300)], '#fff6e0', lw=7)
    T.shape(ellipse_pts(x + 150*s*face, y - 500*s, 105*s, 100*s), '#fff6e0', shadow='#e8d6a8', lw=8)
    T.shape([P(230, -500), P(330, -480), P(330, -455), P(230, -460)], ORANGE, shadow=ORANGE2, lw=6)
    T.dot(x + 185*s*face, y - 525*s, 16*s, '#16172a')
    T.shape(ellipse_pts(x - 10*s*face, y - 300*s, 140*s, 70*s), '#ffe9b0', lw=5)

def sh_duck(K, T, t, u):
    """a duck stands on a frozen pond with the same red/blue legs: DUCKS TOO! + COUNTER-CURRENT word card"""
    T.cx, T.cy, T.z = 540, 1150, 1.05 + 0.03*u
    snow_world(T, t, 1640)
    T.shape(ellipse_pts(540, 1700, 520, 120), '#b8e6ff', shadow='#8fd0f5', lw=7)
    duck(T, t, 560, 1700, 1.05, face=1)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'COUNTER-CURRENT', 540, 300, 104, '#ffffff', -0.03, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'HEAT EXCHANGE', 540, 430, 84, '#ffd43b', 0.02, back((u - 0.3)/0.3, 1.6))
    label(T.c, 'DUCKS TOO!', 540, 610, 120, HEATC, -0.05, back((u - 1.6)/0.3, 1.7))

def shots(K):
    K.punch(0.0, 'ICE FEET!', sub='NEVER FREEZE?!', hero=penguin_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.25, sh_snow, sfx='swoop')
    K.custom(K.L(1), sh_temp, sfx='pop')
    K.sfx += [(K.L(1) + 0.7, 'pop2', 0.22)]
    K.custom(K.L(2), sh_leg, sfx='whistle_down')
    K.sfx += [(K.L(2) + 1.6, 'bubble', 0.2)]
    K.custom(K.L(3), sh_swap, sfx='pop')
    K.custom(K.L(4), sh_body, sfx='chime')
    K.custom(K.L(5), sh_duck, sfx='swoop')
    K.sfx += [(K.L(5) + 1.6, 'pop2', 0.22)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips on the left
    t_end = K.L(6)
    K.punch(t_end, 'ICE FEET!', sub='NEVER FREEZE?!', hero=penguin_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 300, 1400, 'PENGUIN FEET', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 300, 1540, 'SNOW BOOTS', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'ICE FEET!' + big penguin on ice with the red/blue leg window (shown in the video) + shivering Kiko + sticker"""
    burst(c, W, H, 540, 1150, '#e6f6ff', '#1c6f9a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    T.shape([(-80, 1480), (700, 1460), (740, 1580), (-80, 1600)], '#eaf8ff', shadow='#a9d8f2', shade_dir=(0, 1), shade_w=0.4, lw=8)
    penguin(T, 0.3, 320, 1490, 1.05, face=1, legs=True, leg_k=1.0, frost=1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=800, y=1930, s=1.0, face=-1))
    big_text(c, 'ICE FEET', 540, 240, 170, max_w=1010)
    big_text(c, 'NEVER FREEZE?!', 540, 430, 170, hl=0, hl_col='#9fdcff', max_w=1010)
    emoji_burst(c, 820, 720, 120, 'HEAT SWAP!', '#ff7a1a', 0.12)
