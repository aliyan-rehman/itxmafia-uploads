# SPINE: Kiko clicks the little metal disc, so a white crystal wave sweeps through the clear liquid pack and the
# thermometer climbs to 54 C (129 F): the liquid FREEZES and that freezing is what makes it hot.
"""EP78 - Why Does a Hand Warmer Get HOT When It FREEZES? (Short, WHY format)
Mandatory K.punch frame 0 ('FREEZES = HOT?!' / 'CLICK... 54°C!' + half-crystal pack + thermometer at 54)
and a seamless loop (loop=True).
Topic family: KITCHEN / EVERYDAY CHEMISTRY (phase change, latent heat). First hand-warmer topic. Different family
from yesterday's Shorts (seasonal lag = weather, teeth chatter = human body, Moon illusion = space/perception) and
from today's SHORT-A (animal eyes). Winter + US cold-weather angle (hand warmers in December).
Experiment (one variable): LIVE DUAL GAUGE. The crystal wave (solid %) and the thermometer climb TOGETHER in one
uncut shot, so the cause (freezing) and the effect (heat) are watched at the same time.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 5, freshness 3 = 22/25.
Facts (checked 2026-12-21):
- The pack holds sodium acetate dissolved in water (BBC Science Focus; Institute of Making; Frostburg State: sodium
  acetate trihydrate).
- Supersaturated: 'containing more sodium acetate than there should be', 'can be stable until it's subjected to some
  type of mechanical shock' (Allan Blackman, AUT, The Conversation 2026); 'supersaturated solution of sodium acetate'
  (Stony Brook physics demos); 'supercooled below its freezing point of 54°C' (Frostburg State).
- The disc: bending it gives 'nucleation sites for crystals to form' (BBC Science Focus); 'rough surfaces on the
  disk ... that allow crystals to grow' (Frostburg); it 'nucleates on the disc, eventually crystallizing the entire
  pack' (SFU physics demos).
- Heat: 'heating the hand warmer up to 54°C' (BBC Science Focus); 'warms to a toasty 54°C' (Frostburg). 54 C = 129 F.
- Reset: 'boiling it in a pan of water to liquefy the crystals' (BBC); 'it must be boiled to put the heat back into the
  sodium acetate' (Stony Brook); 'very hot or boiling water for a few minutes' (SFU).
Not used: how long it stays warm (one source only: 'up to 30 minutes', Institute of Making); iron warmers."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does this hand warmer get hot when it freezes?",
         cap="Why does this hand warmer get HOT when it FREEZES?!", gap=0.25),
    dict(who=N, text="Inside is water with a salt called sodium acetate. Way more than should fit!",
         cap="Inside: water + a salt called SODIUM ACETATE. Way MORE than should fit!", gap=0.12),
    dict(who=N, text="So it should turn solid. But it stays liquid, just waiting.",
         cap="So it SHOULD turn solid... but it stays LIQUID, just waiting.", gap=0.12),
    dict(who=K_, text="Then what's the little metal disc for?", cap="Then what's the little METAL DISC for?", gap=0.12),
    dict(who=N, text="Click! It gives crystals a place to start, and the whole pack freezes solid.",
         cap="CLICK! It gives crystals a place to START... and the whole pack FREEZES solid!", gap=0.12),
    dict(who=N, text="And freezing gives off heat. Up to fifty four degrees Celsius. That's one hundred twenty nine Fahrenheit!",
         cap="And FREEZING gives off HEAT. Up to 54°C. That's 129°F!", gap=0.15),
    dict(who=N, text="Boil it, and it melts back into a liquid, ready to click again!",
         cap="BOIL it, and it melts back into a LIQUID, ready to CLICK again!", gap=0.15),
    dict(who=K_, text="Click warmer, or cozy mittens?", cap="CLICK warmer, or cozy MITTENS?", gap=1.9),
]
META = dict(
    id='ep78_hand_warmer', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does a Hand Warmer Get HOT When It FREEZES? \U0001F300 #Swirlverse",
    description=("How do click hand warmers work? \U0001F9E4\U0001F525 The clear liquid inside is water with a LOT of a salt "
                 "called sodium acetate dissolved in it, more than should fit. It should turn solid, but it stays "
                 "liquid, waiting.\n"
                 "• Click the little metal disc and it gives crystals a place to start\n"
                 "• A wave of white crystals sweeps through the whole pack: it freezes solid\n"
                 "• Freezing gives off heat, so the pack warms up to about 54°C (129°F)\n"
                 "• Boil the pack and the crystals melt back into liquid, ready to click again\n"
                 "Click warmer or cozy mittens? \U0001F447 Send this to someone with cold hands!\n\n"
                 "Sources: BBC Science Focus, The Conversation (Allan Blackman, Auckland University of Technology), "
                 "Stony Brook University and Simon Fraser University physics demos, Frostburg State University chemistry.\n\n"
                 "#shorts #science #chemistry #funfacts #winter #swirlverse"),
    tags=['how do hand warmers work', 'hand warmer', 'click hand warmer', 'reusable hand warmer', 'sodium acetate',
          'hot ice', 'supersaturated solution', 'why do hand warmers get hot', 'chemistry', 'winter science',
          'fun facts', 'science shorts', 'swirlverse', 'animation'],
    topic="why does a click hand warmer get hot / reusable sodium acetate hand warmer (supersaturated sodium acetate stays liquid below its 54 C freezing point - The Conversation/AUT, Stony Brook, Frostburg; click disc gives nucleation sites - BBC Science Focus, Frostburg, SFU; warms to ~54 C / 129 F - BBC Science Focus, Frostburg; boil to reset - BBC, Stony Brook, SFU)",
    category='chemistry / phase change',
    hook="K.punch 'FREEZES = HOT?!' / 'CLICK... 54°C!' + half-crystal pack + thermometer at frame 0 -> clear pack, crowded salt bits (TOO MUCH!) -> SHOULD BE SOLID, still liquid at room temp -> Kiko + disc close-up -> CLICK: crystal wave + thermometer climb together (one uncut shot) -> 54°C / 129°F, warm hands -> boiling pot melts it back -> punch frame with CLICK! / MITTENS! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, PINK = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7ab8'
T_CLICK = [0.0]
PX, PY, PW, PH = 540, 980, 620, 820            # main pack (centre, size)

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def rrect(x, y, w, h, r, n=8):
    pts = []
    for (cx, cy, a0) in ((x + w - r, y + r, -math.pi/2), (x + w - r, y + h - r, 0), (x + r, y + h - r, math.pi/2), (x + r, y + r, math.pi)):
        for k in range(n + 1):
            a = a0 + k*(math.pi/2)/n; pts.append((cx + r*math.cos(a), cy + r*math.sin(a)))
    return pts

def _path(c, T, pts):
    c.new_path()
    for i, p in enumerate(pts): (c.move_to if i == 0 else c.line_to)(*T.xf(p))
    c.close_path()

def pack(T, x, y, w, h, t, solid=0.0, disc=None, wob=1.0, crowd=0.0, glowk=0.0):
    """hand-warmer pouch centred at (x, y). solid = 0..1 fraction of the crystal front's reach from the disc."""
    c = T.c
    pts = rrect(x - w/2, y - h/2, w, h, min(w, h)*0.18)
    if glowk > 0: T.glow(x, y, max(w, h)*0.62, '#ff8a3d', rings=((1.25, 0.16*glowk), (1.05, 0.22*glowk)))
    T.shape(pts, '#9fdcff', shadow='#6fbfe8', shade_dir=(0.6, 0.6), shade_w=0.3, lw=10)
    dx, dy = disc if disc else (x + w*0.12, y + h*0.18)
    # liquid shimmer
    c.save(); _path(c, T, pts); c.clip()
    for k in range(5):
        yy = y - h/2 + h*(0.15 + 0.17*k) + 8*math.sin(t*2 + k)*wob
        T.stroke([(x - w/2, yy), (x - w/4, yy - 10*wob), (x + w/4, yy + 10*wob), (x + w/2, yy)], lw=5, col='#c9efff', alpha=0.6)
    if crowd > 0:                                   # dissolved salt bits, too many
        rng = np.random.default_rng(3)
        for i in range(int(140*crowd)):
            px = rng.uniform(x - w/2 + 20, x + w/2 - 20); py = rng.uniform(y - h/2 + 20, y + h/2 - 20)
            px += 6*math.sin(t*5 + i); py += 6*math.cos(t*4 + i*1.3)
            T.dot(px, py, 9*T.z if False else 9, '#ffffff')
    # crystal front
    if solid > 0:
        R = solid*max(math.hypot(cx_ - dx, cy_ - dy) for cx_ in (x - w/2, x + w/2) for cy_ in (y - h/2, y + h/2))*1.02
        c.new_path(); c.arc(*T.xf((dx, dy)), R*T.z, 0, 2*math.pi)
        c.set_source_rgba(0.97, 0.98, 1.0, 0.97); c.fill_preserve(); c.clip()
        rng = np.random.default_rng(7)
        for i in range(160):
            a = rng.uniform(0, 2*math.pi); r0 = rng.uniform(0, math.hypot(w, h)); L = rng.uniform(30, 90)
            p0 = (dx + r0*math.cos(a), dy + r0*math.sin(a)); aa = a + rng.uniform(-0.5, 0.5)
            T.stroke([p0, (p0[0] + L*math.cos(aa), p0[1] + L*math.sin(aa))], lw=4, col='#c4ccdc')
        c.reset_clip(); _path(c, T, pts); c.clip()
        if solid < 0.999:                           # bright front ring
            c.new_path(); c.arc(*T.xf((dx, dy)), R*T.z, 0, 2*math.pi); c.set_line_width(16*T.z); c.set_source_rgba(1, 1, 1, 0.9); c.stroke()
    c.restore()
    T.shape(pts, '#ffffff', lw=10, alpha=0.0)       # re-ink the outline on top
    c.save(); _path(c, T, pts); c.set_line_width(10*T.z); c.set_source_rgb(*LINE); c.stroke(); c.restore()
    # highlight
    T.stroke([(x - w/2 + 40, y - h/2 + 70), (x - w/2 + 40, y - h/6)], lw=14, col='#ffffff', alpha=0.55)
    # metal disc
    T.shape(ellipse_pts(dx, dy, 52, 52, 28), '#c9ced8', shadow='#8f97a6', shade_dir=(0.6, 0.6), shade_w=0.35, lw=6)
    for k in range(-1, 2): T.stroke([(dx - 30, dy + k*16), (dx + 30, dy + k*16)], lw=3, col='#7d8596')

def thermo(T, x, y, temp, t, s=1.0, show=True):
    """vertical thermometer, bulb at bottom (x, y). temp in C, 0..60 range."""
    hgt = 620*s; w = 70*s
    T.shape(rrect(x - w/2, y - hgt, w, hgt, w/2 - 1), '#ffffff', shadow='#dfe6f0', shade_dir=(1, 0), lw=8)
    f = clamp((temp - 0)/60.0)
    top = y - 40*s - (hgt - 90*s)*f
    T.shape(rect(x - w*0.22, top, w*0.44, y - top), RED, lw=0, line=False)
    T.shape(ellipse_pts(x, y, 62*s, 62*s, 30), RED, shadow='#c41f30', shade_dir=(0.6, 0.6), lw=8)
    for k in range(7):
        yy = y - 40*s - (hgt - 90*s)*k/6
        T.stroke([(x + w/2, yy), (x + w/2 + 22*s, yy)], lw=4)
    if show:
        label(T.c, '%d°C' % round(temp), *T.xf((x, y - hgt - 70*s)), 92*s*T.z, '#ffffff', 0, 1.0)

def heat_waves(T, x, y, t, k):
    if k <= 0: return
    for i in range(3):
        xx = x - 120 + i*120; ph = t*3 + i
        pts = [(xx + 18*math.sin(ph + j*0.9), y - j*40 - (t*90 % 40)) for j in range(6)]
        T.stroke(pts, lw=10, col='#ff9a3d', alpha=0.8*k)

def temp_at(t):
    t0 = T_CLICK[0]
    if t < t0: return 20.0
    return 20.0 + 34.0*ease((t - t0)/5.4)

def solid_at(t):
    t0 = T_CLICK[0]
    return 0.0 if t < t0 else ease((t - t0)/4.3)

# ------------------------------------------------------------------ shots
def sh_intro(K, T, t, u):
    """lines 0-2: clear pack, crowded salt, should be solid"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*ease(u/6)
    c = T.c; grad(c, '#2a1f4a', '#4a2f7a')
    i = 0 if t < K.S(1) else (1 if t < K.S(2) else 2)
    pack(T, 470, 1000, 560, 760, t, crowd=ease((t - K.S(1))/0.8) if i >= 1 else 0.0)
    thermo(T, 900, 1240, 20, t, 0.8, show=i == 2)
    K.kiko(T, t, **pose('confused' if i == 0 else 'shock', 'point' if i == 0 else 'hands_head', x=880, y=1840, s=0.5, look=(-0.8, -0.4)))
    if i == 0:
        label(c, 'FROZEN = HOT?', 540, 280, 130, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    elif i == 1:
        label(c, 'TOO MUCH SALT!', 540, 280, 120, GOLD_, -0.03, back((t - K.S(1) - 0.2)/0.25, 1.6))
        label(c, 'SODIUM ACETATE', 540, 420, 76, '#ffffff', 0.02, back((t - K.S(1) - 0.5)/0.25, 1.6))
    else:
        label(c, 'SHOULD BE SOLID...', 540, 280, 100, '#ffffff', -0.03, back((t - K.S(2))/0.25, 1.6))
        label(c, 'STILL LIQUID!', 540, 410, 110, ICE, 0.03, back((t - K.at(2, 0.45))/0.25, 1.6))

def sh_disc(K, T, t, u):
    """line 3: close-up of the disc, Kiko curious"""
    T.cx, T.cy, T.z = 420, 900, 1.7 + 0.08*ease(u/2)
    c = T.c; grad(c, '#1d3b6a', '#2a1f4a')
    pack(T, 470, 1000, 560, 760, t, crowd=1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.kiko(T, t, **pose('confused', 'point', x=300, y=1660, s=0.5, face=-1, look=(0.9, -0.6)))
    label(c, 'METAL DISC?', 540, 300, 130, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    arrow(c, 560, 470, 700, 1230, GOLD_, 30)

def sh_click(K, T, t, u):
    """lines 4-5: CLICK -> crystal wave + thermometer together, one uncut shot"""
    tc = T_CLICK[0]
    T.cx, T.cy, T.z = 540 + 10*jitter(t, 1) * (1 if tc <= t < tc + 0.25 else 0), 960, 1.0 + 0.04*ease(u/8)
    c = T.c
    hot = clamp((temp_at(t) - 20)/34)
    grad(c, mixc('#2a1f4a', '#8a2a1a', hot*0.7), mixc('#4a2f7a', '#d2621f', hot*0.7))
    s = solid_at(t)
    pack(T, 450, 1010, 560, 760, t, solid=s, crowd=1.0 - s, glowk=hot, wob=1 - s)
    thermo(T, 900, 1330, temp_at(t), t, 0.8)
    heat_waves(T, 450, 600, t, hot*(1 if t > K.S(5) else 0.4))
    if tc - 0.2 <= t:
        k = back((t - tc)/0.2, 1.8)
        if t < tc + 1.3: label(c, 'CLICK!', 330, 1560, 120, GOLD_, -0.1, k)
    if tc <= t < tc + 0.12: c.set_source_rgba(1, 1, 1, 0.35*(1 - (t - tc)/0.12)); c.paint()
    if t < K.S(5):
        label(c, 'FREEZING...', 540, 280, 130, ICE, -0.03, back((t - tc - 0.3)/0.25, 1.6))
        label(c, '%d%% SOLID' % round(100*s), 540, 420, 84, '#ffffff', 0.02, back((t - tc - 0.5)/0.25, 1.6))
    else:
        label(c, '54°C = 129°F!', 540, 280, 130, GOLD_, -0.03, back((t - K.at(5, 0.25))/0.25, 1.6))
        label(c, 'FREEZING = HEAT!', 540, 420, 96, '#ffffff', 0.02, back((t - K.S(5))/0.25, 1.6))
        K.kiko(T, t, **pose('excited', 'arms_up', x=890, y=1730, s=0.42, look=(-0.6, -0.5)))

def sh_boil(K, T, t, u):
    """line 6: boiling pot melts the crystals back to liquid"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    c = T.c; grad(c, '#1a2f4a', '#0d1830')
    # flame
    for i in range(7):
        fx = 220 + i*105; fl = 60 + 25*math.sin(t*12 + i)
        T.shape([(fx - 30, 1640), (fx, 1640 - fl - 40), (fx + 30, 1640)], '#ff8a1f', lw=5)
        T.shape([(fx - 15, 1640), (fx, 1640 - fl*0.5 - 10), (fx + 15, 1640)], GOLD_, lw=0, line=False)
    # pot
    T.shape(rect(140, 880, 800, 740), '#9aa3b4', shadow='#6d7587', shade_dir=(1, 0), shade_w=0.3, lw=10)
    T.shape(rect(160, 960, 760, 640), '#3f8fd6', lw=0, line=False)
    for side in (-1, 1): T.shape(rect(540 + side*450 - 40, 960, 80, 40), '#6d7587', lw=8)
    melt = ease((u - 0.3)/2.2)
    pack(T, 540, 1260, 420, 520, t, solid=1.0 - melt, disc=(600, 1380), wob=melt)
    rng = np.random.default_rng(2)
    for i in range(26):
        bx = rng.uniform(190, 890); ph = (t*0.9 + rng.uniform(0, 1)) % 1
        T.shape(ellipse_pts(bx, 1580 - ph*620, 12 + 8*ph, 12 + 8*ph, 12), '#cfeaff', lw=4, alpha=0.9)
    for i in range(3):
        sx = 340 + i*200
        T.stroke([(sx + 20*math.sin(t*2 + i + j*0.8), 860 - j*60 - (t*70 % 60)) for j in range(5)], lw=14, col='#ffffff', alpha=0.4)
    label(c, 'BOIL = RESET!', 540, 290, 130, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    label(c, 'LIQUID AGAIN', 540, 430, 90, ICE, 0.02, back((u - 1.4)/0.25, 1.6))

PUNCH_BG = ('#ff7a2f', '#2b0f3a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    T.glow(380, 1080, 420, '#ffb03d', rings=((1.3, 0.18), (1.05, 0.24)))
    pack(T, 360, 1080, 430, 600, 0.0, solid=0.55, disc=(420, 1200), crowd=0.0, wob=0.0)
    thermo(T, 690, 1350, 54, 0.0, 0.62, show=False)
    heat_waves(T, 360, 700, 0.0, 1.0)

def shots(K):
    P = dict(sub='CLICK... 54°C!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_CLICK[0] = K.S(4) + 0.05
    K.punch(0.0, 'FREEZES = HOT?!', **P)
    K.custom(K.S(0) + 1.0, sh_intro, sfx='swoop')
    K.custom(K.L(3), sh_disc, sfx='swoop')
    K.custom(K.L(4), sh_click, sfx='swoop')
    K.custom(K.L(6), sh_boil, sfx='swoop')
    K.sfx += [(T_CLICK[0], 'pop2', 0.32), (T_CLICK[0] + 0.1, 'chime4', 0.22), (K.at(5, 0.25), 'chime', 0.24),
              (K.S(1) + 0.3, 'bubble', 0.2), (K.S(2) + 0.1, 'whistle_down', 0.2), (K.S(6) + 0.4, 'bubble', 0.24),
              (K.S(6) + 1.0, 'bubble', 0.2)]
    EXTRA_SFX[:] = [(T_CLICK[0], S.impact(0.9), 0.16)]
    t_end = K.L(7); K.punch(t_end, 'FREEZES = HOT?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 640, 'CLICK!', '#e0622a', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 780, 'MITTENS!', '#2a8ae0', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff7a2f', '#2b0f3a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    T.glow(380, 1150, 440, '#ffb03d', rings=((1.3, 0.18), (1.05, 0.24)))
    pack(T, 360, 1150, 450, 620, 0.0, solid=0.55, disc=(420, 1270), wob=0.0)
    thermo(T, 700, 1430, 54, 0.0, 0.62, show=False)
    heat_waves(T, 360, 760, 0.0, 1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=860, y=2050, s=0.85))
    big_text(c, 'IT FREEZES', 540, 240, 170, max_w=1000)
    big_text(c, 'TO GET HOT?!', 540, 430, 170, hl=2, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 820, 760, 170, '54°C!', '#ff3d4f', 0.1)
