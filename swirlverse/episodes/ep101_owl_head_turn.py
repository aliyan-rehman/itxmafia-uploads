# SPINE: Kiko tries to look behind himself and gets stuck at ~80 deg, while the owl's head keeps turning past 90 and
# 180 to 270 (the top-view dial fills three quarters) because its tube eyes are locked in place, so the neck does the
# turning: 14 neck bones twist and the arteries slide in extra-wide bone holes, with backup blood pools, so nothing pinches.
"""EP101 - How Do OWLS Turn Their Heads So FAR? (Short, FORMATS.md WHY, animals / birds anatomy)
Mandatory K.punch frame 0 ('270° HEAD TURN!' / 'HOW DO OWLS DO IT?' + an owl mid-turn with a 270 deg arrow around its
head and a top-view dial + shocked Kiko) and a seamless loop (loop=True).
Topic family: ANIMALS / ANATOMY (first owl topic). Different family from yesterday's two Shorts (ep99 stomach growl:
human body / digestion; ep100 Earth closest to the Sun: space / orbit). WHY format, not a ladder.
US audience (~90% of views, family / TV viewing): owls are a globally known, family-friendly animal; 'animal' words
already bring us search views (koala, animal heartbeat, millipede, loudest animals in audience.json search_terms28).
Experiment (one variable): a ROTATING-SPHERE hero (the owl's face slides around its head like a real 3D turn, with a
top-view dial filling 0 -> 270 deg) as one continuous transformation the eye follows.
Gate score: curiosity 5, relatable 4, visual 5, fact certainty 4, freshness 3 = 21/25.
People wonder: National Geographic, Smithsonian, NPR, Discover, Farmers' Almanac, WSU Ask Dr. Universe (kids'
question), Countryfile (Dec 2026 article) all answer 'how do owls turn their heads so far' - a perennial question.
Fresh angle: Kiko vs the owl head-to-head with live angle dials (~80 vs 270), and WHY it must turn: tube eyes.
Facts (checked 2027-01-02, pages fetched):
- Up to 270 degrees: 'a maximum of 270 degrees without breaking blood vessels or tearing tendons' (National
  Geographic, on the Johns Hopkins study, Science, Feb 1 2013); 'an astonishing 270 degrees ... They can do this in both
  directions' (Countryfile, 30 Dec 2026); 'some owls can ... turn their heads 270 degrees to the left or the right'
  (WSU Ask Dr. Universe). Not a full 360 (Countryfile headline).
- Tube eyes: 'fixed eye sockets, which means their eyeballs can't rotate' (National Geographic); 'tube-shaped eyes, they
  can't move around the sockets much' (Countryfile); 'can't move their eyeballs around in their eye sockets very well' (WSU).
- Neck bones: 'humans have just seven vertebrae in their necks, owls have 14' (Countryfile); 7 cervical vertebrae in
  humans is standard anatomy.
- Blood vessels: 'The opening a vessel flows through is about ten times the size of the vessel itself' (WSU); 'some of
  the arteries pass through enlarged spaces in the neck vertebrae' and 'vessels beneath the jaw could even expand to
  store blood' (Countryfile); 'arteries also swell to collect any excess blood' + backup arteries (National Geographic).
- You: normal neck rotation about 70-90 deg each side (Harvard Mass Eye and Ear neck range-of-motion table; Physiopedia
  normative values ~80 deg). Said as 'about 80 degrees'.
- Left out: the 'air cushion' claim and study sample details (not on the pages we read)."""
import math
import random
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How does an owl turn its head so far?!", cap="How do OWLS turn their heads SO FAR?!", gap=0.2),
    dict(who=N, text="You can turn your head about eighty degrees. An owl? Up to two hundred seventy!",
         cap="YOU: about 80°. An OWL: up to 270°!", gap=0.12),
    dict(who=N, text="That's three quarters of a full circle, and it can go either way.",
         cap="3/4 of a CIRCLE, and EITHER WAY!", gap=0.12),
    dict(who=N, text="Why? Its eyes are shaped like tubes, locked in place. So the whole head turns instead.",
         cap="TUBE EYES are LOCKED, so the HEAD turns!", gap=0.12),
    dict(who=N, text="It has fourteen neck bones. You have just seven.", cap="14 NECK BONES. You have just 7!", gap=0.12),
    dict(who=K_, text="Wait, wouldn't that pinch its blood?", cap="Wouldn't that PINCH its blood?!", gap=0.12),
    dict(who=N, text="Nope! Its arteries run through extra wide holes, and blood pools under the jaw as backup.",
         cap="Extra-WIDE bone holes + BACKUP blood pools!", gap=0.15),
    dict(who=K_, text="Owl neck: cool, or creepy?", cap="OWL NECK: COOL or CREEPY?!", gap=1.9),
]
META = dict(
    id='ep101_owl_head_turn', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How Do OWLS Turn Their Heads So FAR? \U0001F300 #Swirlverse",
    description=("How do owls turn their heads so far? \U0001F989\n"
                 "\u2022 You can turn your head about 80 degrees each way. An owl can turn its head up to 270 degrees, "
                 "three quarters of a circle, in either direction (not a full 360).\n"
                 "\u2022 Why? Owl eyes are tube-shaped and fixed in their sockets, so they can barely move. "
                 "The whole head turns instead.\n"
                 "\u2022 Owls have 14 neck bones (vertebrae). Humans have 7.\n"
                 "\u2022 A 2013 Johns Hopkins study found how they don't pinch their blood supply: arteries run "
                 "through bone openings about 10 times wider than the vessel, and vessels under the jaw can swell "
                 "to store blood as a backup.\n"
                 "Owl neck: cool or creepy? \U0001F447 Send this to someone who can't even look over their shoulder!\n\n"
                 "Sources: National Geographic, Countryfile (BBC), Washington State University (Ask Dr. Universe), "
                 "Johns Hopkins University (Science, 2013).\n\n"
                 "#shorts #science #owls #animals #funfacts #swirlverse"),
    tags=['how do owls turn their heads', 'owl head turn', 'owl 270 degrees', 'why can owls turn their heads',
          'owl neck', 'owl eyes', 'owl facts', 'animal facts', 'bird facts', 'science shorts', 'fun facts',
          'swirlverse', 'animation'],
    topic="how do owls turn their heads so far / owl 270 deg head turn (up to 270 deg, either direction, not 360 - National Geographic on Johns Hopkins Science 2013, Countryfile 2026, WSU Ask Dr. Universe; tube-shaped eyes fixed in sockets - NatGeo, Countryfile, WSU; 14 neck vertebrae vs 7 in humans - Countryfile; arteries through bone openings ~10x the vessel, enlarged spaces, vessels under jaw store blood, backup arteries - WSU, Countryfile, NatGeo; human neck rotation ~70-90 deg each side - Harvard Mass Eye and Ear, Physiopedia)",
    category='animals / birds anatomy',
    hook="K.punch '270° HEAD TURN!' + owl mid-turn with a 270 arrow and dial -> night branch: Kiko strains to look back, his dial stops at 80 (STUCK) while the owl's face slides round its head 90 -> 180 (back of head) -> 270 and the owl dial fills 3/4 -> the owl turns back the other way (EITHER WAY) -> eye cutaway: Kiko's ball eye swivels, the owl's tube eye is padlocked, the head turns instead -> neck columns stack 7 vs 14 bones, the owl column twists -> neck cross-section: artery slides in a huge bone hole while twisting, blood pools swell under the jaw (BACKUP) -> punch frame with COOL / CREEPY chips (loop=True)",
)
GOLD_, RED, CYAN, BLUE, ORANGE, GREEN = '#ffd43b', '#ff3d4f', '#4fd8ff', '#3a7bff', '#ff8a1f', '#5be37a'
OWL, OWL_S, BELLY, DISC, TUFT = '#8a5a3c', '#6a4028', '#e9cfa4', '#f3e2c2', '#5e3a22'
EYE_Y = '#ffc61a'

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def night(T, t, moon=True):
    c = T.c
    grad(c, '#0b1238', '#2a3f8a')
    rnd = random.Random(3)
    for i in range(40):
        x, y = rnd.uniform(0, 1080), rnd.uniform(0, 1300); tw = 0.5 + 0.5*math.sin(t*3 + i)
        c.arc(x, y, 2.5 + (i % 3), 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.35 + 0.4*tw); c.fill()
    if moon:
        T.glow(880, 330, 80, '#fff6c8')
        T.shape(ellipse_pts(880, 330, 80, 80, 40), '#fff2c8', shadow='#e7d08f', shade_dir=(1, 0.5), shade_w=0.25, lw=7)

def branch(T, y, x0=-60, x1=1140):
    T.shape([(x0, y - 22), (x1, y - 34), (x1, y + 24), (x0, y + 30)], '#5a3a22', shadow='#3e2716', shade_dir=(0, 1), shade_w=0.4, lw=8)
    T.shape([(700, y - 24), (820, y - 110), (850, y - 95), (760, y - 22)], '#5a3a22', lw=7)
    T.shape(ellipse_pts(850, y - 120, 40, 22, 16), '#2f7a4a', lw=6)

def owl(T, x, y, s, ang, t, blink=False, twist=True, back=False):
    """front-view owl; ang = head turn in degrees (+ = face slides to the viewer's right). The head is drawn as a
    sphere: each feature sits at a longitude and is only drawn while it faces us, squashed by cos()."""
    a = math.radians(ang + (180 if back else 0))
    # wings + body
    for sx in (-1, 1):
        T.shape([(x + sx*95*s, y - 120*s), (x + sx*150*s, y + 20*s), (x + sx*120*s, y + 170*s), (x + sx*70*s, y + 140*s)],
                OWL_S, lw=7)
    T.shape(ellipse_pts(x, y + 20*s, 130*s, 175*s, 40), OWL, shadow=OWL_S, shade_dir=(1, 0.3), shade_w=0.25, lw=8)
    if back:   # seen from behind: folded wings meet over the back, dark chevrons, no belly
        for sx in (-1, 1):
            T.shape([(x, y - 130*s), (x + sx*120*s, y - 40*s), (x + sx*100*s, y + 150*s), (x + sx*10*s, y + 190*s)], OWL_S, lw=7)
        for r in range(4):
            cy = y + (-60 + r*55)*s
            T.stroke([(x - 60*s, cy), (x, cy + 18*s), (x + 60*s, cy)], lw=6, col=TUFT)
    else:
        T.shape(ellipse_pts(x, y + 60*s, 85*s, 125*s, 32), BELLY, lw=6)
    for r in (range(3) if not back else []):
        for k in range(3 - (r == 2)):
            cx = x + (k - (1 if r != 2 else 0.5))*48*s; cy = y + (10 + r*55)*s
            T.stroke([(cx - 14*s, cy - 8*s), (cx, cy + 6*s), (cx + 14*s, cy - 8*s)], lw=5, col='#a8764e')
    # feet
    for sx in ((-1, 1) if not back else ()):
        for k in (-1, 0, 1):
            T.stroke([(x + sx*45*s, y + 185*s), (x + sx*45*s + k*16*s, y + 215*s)], lw=9, col='#f2b33a')
    # neck twist stripes (the neck turns about half as far as the head)
    hx, hy, R = x, y - 190*s, 125*s
    if twist:
        for k in range(6):
            lon = k*math.pi/3 + a*0.5
            if math.cos(lon) > 0.05:
                sx_ = x + 80*s*math.sin(lon)
                T.stroke([(sx_, y - 125*s), (sx_ + 6*s, y - 85*s)], lw=6, col=OWL_S, alpha=0.8)
    # head sphere
    T.shape(ellipse_pts(hx, hy, R, R*0.92, 48), OWL, shadow=OWL_S, shade_dir=(1, 0.3), shade_w=0.22, lw=8)
    # ear tufts
    for side in (-1, 1):
        lon = side*0.55 + a; f = math.cos(lon)
        if f > -0.3:
            ex = hx + R*0.85*math.sin(lon)
            T.shape([(ex - 24*s, hy - R*0.75), (ex + side*10*s, hy - R*1.18), (ex + 26*s, hy - R*0.7)], TUFT, lw=6)
    # back-of-head feather streaks
    for k in (-1, 0, 1):
        lon = math.pi + k*0.35 + a; f = math.cos(lon)
        if f > 0.05:
            bx = hx + R*0.8*math.sin(lon)
            T.stroke([(bx, hy - R*0.55), (bx + 4*s*k, hy + R*0.5)], lw=7, col=OWL_S, alpha=min(1, f*2))
            T.stroke([(bx - 10*s, hy - R*0.1), (bx, hy + R*0.05), (bx + 10*s, hy - R*0.1)], lw=5, col=TUFT, alpha=min(1, f*2))
    # facial discs + eyes
    for side in (-1, 1):
        lon = side*0.5 + a; f = math.cos(lon)
        if f > 0.02:
            ex = hx + R*0.62*math.sin(lon)
            T.shape(ellipse_pts(ex, hy - 8*s, 58*s*f + 2, 62*s, 28), DISC, lw=6)
            if blink:
                T.stroke([(ex - 36*s*f, hy - 8*s), (ex + 36*s*f, hy - 8*s)], lw=8)
            else:
                T.shape(ellipse_pts(ex, hy - 8*s, 38*s*f + 1, 40*s, 24), EYE_Y, lw=6)
                T.shape(ellipse_pts(ex, hy - 6*s, 20*s*f + 1, 22*s, 18), '#1b1422', line=False)
                T.dot(ex + 6*s*f, hy - 16*s, 6*s, '#ffffff')
    # beak
    lon = a; f = math.cos(lon)
    if f > 0.05:
        bx = hx + R*0.7*math.sin(lon)
        T.shape([(bx - 18*s*f, hy + 30*s), (bx + 18*s*f, hy + 30*s), (bx, hy + 78*s)], '#f29a1f', lw=6)
    return hx, hy, R

def dial(c, x, y, r, deg, col, txt=None, k=1.0, sign=1, warn=False):
    """top view of a head: grey circle, dashed 'forward' ray up, coloured wedge swept to deg, a beak at the tip"""
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.arc(0, 0, r, 0, 2*math.pi); c.set_source_rgba(0.06, 0.05, 0.14, 0.88); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke()
    d = max(0.0, deg)
    if d > 0.5:
        a0 = -math.pi/2
        c.move_to(0, 0)
        if sign > 0: c.arc(0, 0, r - 10, a0, a0 + math.radians(d))
        else: c.arc_negative(0, 0, r - 10, a0, a0 - math.radians(d))
        c.close_path(); c.set_source_rgba(*hexc(col)[:3], 0.85); c.fill()
    c.move_to(0, 0); c.line_to(0, -r); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5); c.set_dash([12, 10]); c.stroke(); c.set_dash([])
    ea = -math.pi/2 + sign*math.radians(d)
    c.arc(0, 0, r*0.36, 0, 2*math.pi); c.set_source_rgb(*hexc('#e9cfa4')[:3]); c.fill_preserve(); c.set_source_rgb(0.1, 0.08, 0.12); c.set_line_width(6); c.stroke()
    bx, by = r*0.5*math.cos(ea), r*0.5*math.sin(ea)
    px, py = -math.sin(ea), math.cos(ea)
    c.move_to(bx + px*16, by + py*16); c.line_to(bx - px*16, by - py*16); c.line_to(r*0.78*math.cos(ea), r*0.78*math.sin(ea)); c.close_path()
    c.set_source_rgb(*hexc('#f29a1f')[:3]); c.fill_preserve(); c.set_source_rgb(0.1, 0.08, 0.12); c.set_line_width(5); c.stroke()
    c.restore()
    if txt:
        label(c, txt, x, y + r*k + 70, 70, RED if warn else '#ffffff', 0, k)

def turn_arrow(c, x, y, r, k=1.0, deg=270, col=GOLD_):
    if k <= 0.01: return
    a0 = -math.pi/2 + 0.15; a1 = a0 + math.radians(deg)*k
    c.new_path(); c.arc(x, y, r, a0, a1)
    c.set_source_rgb(0.1, 0.08, 0.12); c.set_line_width(36); c.stroke()
    c.new_path(); c.arc(x, y, r, a0, a1); c.set_source_rgb(*hexc(col)[:3]); c.set_line_width(22); c.stroke()
    hx, hy = x + r*math.cos(a1), y + r*math.sin(a1); tx, ty = -math.sin(a1), math.cos(a1)
    nx, ny = math.cos(a1), math.sin(a1)
    c.move_to(hx + tx*46, hy + ty*46); c.line_to(hx + nx*36, hy + ny*36); c.line_to(hx - nx*36, hy - ny*36); c.close_path()
    c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(0.1, 0.08, 0.12); c.set_line_width(7); c.stroke()

def lock(T, x, y, s):
    c = T.c
    c.new_path(); c.arc(x, y - 40*s, 30*s, math.pi, 2*math.pi); c.set_source_rgb(0.1, 0.08, 0.12); c.set_line_width(22*s); c.stroke()
    c.new_path(); c.arc(x, y - 40*s, 30*s, math.pi, 2*math.pi); c.set_source_rgb(0.8, 0.82, 0.88); c.set_line_width(12*s); c.stroke()
    T.shape([(x - 48*s, y - 40*s), (x + 48*s, y - 40*s), (x + 48*s, y + 40*s), (x - 48*s, y + 40*s)], GOLD_, lw=7)
    T.dot(x, y, 10*s, '#1b1422')

# ------------------------------------------------------------------ shots
def owl_angle_try(K, t):
    """owl head angle over lines 0-2: 0 -> 270 (line 1), then back through 0 to -270 'either way' (line 2)"""
    t1, e1, t2, e2 = K.at(1, 0.3), K.E(1), K.S(2), K.E(2)
    if t < t1: return 25*math.sin((t - K.S(0))*2.2)
    if t < e1: return 270*ease((t - t1)/(e1 - t1 - 0.2))
    if t < t2: return 270
    return 270 - 540*ease((t - t2 - 0.2)/(e2 - t2 - 0.5))

def sh_try(K, T, t, u):
    """lines 0-2: night branch. Kiko (left, on the ground) strains to look back, his dial stops at 80 (STUCK);
    the owl's face slides around its head to 270 and its dial fills three quarters; then it turns back the other way"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    night(T, t, moon=False)
    branch(T, 1250)
    ang = owl_angle_try(K, t)
    owl(T, 700, 1020, 1.0, ang, t, blink=blinkf(t, 3.1))
    # Kiko straining: his look slides to the side, head tilts, then stops
    kk = ease((t - K.at(0, 0.2))/0.9)
    kdeg = 80*kk
    K.kiko(T, t, **pose('worried' if t > K.S(1) else 'confused', 'hips', x=230, y=1860, s=0.72, look=(0.9*kk, -0.1),
                        headtilt=0.12*kk, sweat=t > K.S(1)))
    dial(c, 230, 560, 110, kdeg, RED, 'YOU ~80°' if t >= K.S(1) else None, k=1.0, warn=True)
    if t >= K.at(1, 0.15):
        label(c, 'STUCK!', 230, 380, 80, RED, -0.06, back((t - K.at(1, 0.15))/0.25, 1.7))
    d = abs(ang) if t >= K.at(1, 0.3) else 0
    sgn = 1 if ang >= 0 else -1
    dial(c, 760, 560, 130, d, GOLD_, f'OWL {int(round(d))}°' if t >= K.at(1, 0.3) else None, k=1.0, sign=sgn)
    if t < K.S(1):
        label(c, 'TURN AROUND!', 540, 230, 100, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.7))
    elif t < K.S(2):
        label(c, '270°!', 760, 250, 150, GOLD_, -0.04, back((t - K.at(1, 0.75))/0.25, 1.7) if t >= K.at(1, 0.75) else 0)
    else:
        label(c, '3/4 CIRCLE', 540, 230, 110, GOLD_, -0.03, back((t - K.S(2))/0.25, 1.7))
        label(c, 'EITHER WAY!', 760, 360, 80, '#ffffff', 0.03, back((t - K.at(2, 0.45))/0.25, 1.7) if t >= K.at(2, 0.45) else 0)

def sh_eyes(K, T, t, u):
    """line 3: eye cutaways. Your ball eye swivels left-right; the owl's tube eye is padlocked; then the head turns."""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#1a0f3a', '#4a2a8a')
    # panels
    for px, col in ((60, '#2a1f5a'), (560, '#3a1f4a')):
        T.shape([(px, 560), (px + 460, 560), (px + 460, 1120), (px, 1120)], col, lw=7)
    label(c, 'YOUR EYE', 290, 630, 64, CYAN, 0, 1.0)
    label(c, 'OWL EYE', 790, 630, 64, GOLD_, 0, 1.0)
    # ball eye swivelling
    sw = math.sin((t - K.S(3))*4.0)
    T.shape(ellipse_pts(290, 880, 150, 150, 48), '#ffffff', lw=8)
    ix = 290 + 80*sw
    T.shape(ellipse_pts(ix, 880, 58, 62, 28), '#3a8ad8', lw=6)
    T.shape(ellipse_pts(ix, 880, 28, 30, 20), '#1b1422', line=False)
    for dx in (-1, 1):
        arrow(c, 290 + dx*60, 1070, 290 + dx*190, 1070, CYAN, 20)
    # tube eye: wide lens at front, long tube, narrower back (side cut-away), locked
    T.shape([(640, 760), (760, 790), (900, 800), (960, 860), (960, 900), (900, 960), (760, 970), (640, 1000)], '#e9dcc6', lw=8)
    T.shape(ellipse_pts(640, 880, 40, 125, 28), '#ffc61a', lw=7)
    T.shape(ellipse_pts(628, 880, 18, 50, 20), '#1b1422', line=False)
    label(c, 'TUBE!', 820, 1060, 62, '#ffffff', 0, 1.0)
    lk = back((t - K.at(3, 0.3))/0.25, 1.7) if t >= K.at(3, 0.3) else 0
    if lk > 0.01:
        c.save(); c.translate(900, 760); c.scale(lk, lk); c.translate(-900, -760); lock(T, 900, 760, 1.0); c.restore()
    # owl below turning its head instead
    ha = 0 if t < K.at(3, 0.6) else 160*math.sin((t - K.at(3, 0.6))*2.6)
    owl(T, 540, 1560, 0.78, ha, t)
    label(c, 'LOCKED!', 540, 240, 130, GOLD_, -0.03, back((u - 0.05)/0.25, 1.7))
    if t >= K.at(3, 0.62):
        label(c, 'SO THE HEAD TURNS', 540, 390, 78, '#ffffff', 0.02, back((t - K.at(3, 0.62))/0.25, 1.7))

def vertebra(T, x, y, w, h, col):
    T.shape([(x - w/2, y - h/2), (x + w/2, y - h/2), (x + w/2 + 14, y), (x + w/2, y + h/2), (x - w/2, y + h/2), (x - w/2 - 14, y)], col, lw=6)

def sh_bones(K, T, t, u):
    """line 4: neck columns: 7 bones stack for YOU, 14 for the OWL (the owl column sways in an S and twists)"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#0f2a3a', '#2a6a7a')
    t4, e4 = K.S(4), K.E(4)
    p = 0.15 + 0.85*clamp((t - t4 + 0.1)/((e4 - t4)*0.75))
    n_owl = int(round(14*p)); n_you = min(7, int(round(14*p*0.5*2))) if p < 0.5 else 7
    n_you = min(7, int(14*p))
    top, bot = 640, 1560
    # you (left): 7 tall bones
    hy = (bot - top)/7
    for i in range(n_you):
        vertebra(T, 270, bot - hy*(i + 0.5), 130, hy*0.72, '#f2efe6')
    # owl (right): 14 short bones in a swaying S-curve
    ho = (bot - top)/14
    for i in range(n_owl):
        f = i/13
        sx = 790 + 60*math.sin(f*math.pi*1.6 + math.sin((t - t4)*2.5)*0.8)
        vertebra(T, sx, bot - ho*(i + 0.5), 110, ho*0.7, '#fff3d6')
    label(c, f'YOU: {n_you}', 270, 550, 96, CYAN, 0, 1.0)
    label(c, f'OWL: {n_owl}', 790, 550, 96, GOLD_, 0, 1.0)
    label(c, 'NECK BONES', 540, 260, 116, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.7))
    if n_owl >= 14:
        label(c, '2x MORE!', 540, 400, 90, GOLD_, 0.03, back((t - (t4 + (e4 - t4)*0.75))/0.25, 1.7))

def sh_blood(K, T, t, u):
    """lines 5-6: Kiko worries (pinch?); neck cross-section: a red artery slides around inside a huge bone hole as the
    neck twists, never squeezed; then blood pools under the jaw swell as the backup tank"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    grad(c, '#2a0f2a', '#7a2a4a')
    t5, t6 = K.S(5), K.S(6)
    tw = math.sin((t - t5)*2.4)
    # bone slice with a big hole (rotates with the twist)
    bx, by = 540, 820
    c.save(); c.translate(bx, by); c.rotate(0.5*tw); c.translate(-bx, -by)
    T.shape(ellipse_pts(bx, by, 330, 250, 48), '#f2efe6', shadow='#cfc8b8', shade_dir=(1, 0.5), shade_w=0.2, lw=9)
    T.shape(ellipse_pts(bx, by, 190, 170, 40), '#5a1830', lw=8)
    c.restore()
    # artery: small red tube that drifts inside the hole, never touching the edge
    ax, ay = bx - 70*tw, by + 30*math.sin((t - t5)*1.7)
    T.shape(ellipse_pts(ax, ay, 46, 46, 28), RED, lw=7)
    T.shape(ellipse_pts(ax - 8, ay - 8, 24, 24, 20), '#ff8a94', line=False)
    label(c, 'NECK BONE, SLICED', 540, 480, 64, '#ffffff', 0, 1.0)
    if t < t6:
        label(c, 'PINCH?!', 540, 250, 140, RED, -0.04, back((u - 0.05)/0.25, 1.7))
        K.kiko(T, t, **pose('worried', 'hands_head', x=200, y=1900, s=0.62, look=(0.5, -0.5)))
    else:
        label(c, 'HOLE ~10x WIDER', 540, 250, 96, GOLD_, -0.03, back((t - t6)/0.25, 1.7))
        label(c, 'ARTERY', ax, ay + 100, 56, '#ffffff', 0, 1.0)
        # blood pools under the jaw swelling
        pk = ease((t - K.at(6, 0.5))/0.6)
        if pk > 0.01:
            for i, px in enumerate((330, 540, 750)):
                r = 40 + 50*pk + 6*math.sin(t*5 + i)
                T.shape(ellipse_pts(px, 1290, r, r*0.85, 28), RED, shadow='#c0283a', shade_dir=(1, 0.5), shade_w=0.25, lw=7)
            label(c, 'BACKUP BLOOD POOLS', 540, 1440, 76, '#ffffff', 0, back((t - K.at(6, 0.5))/0.25, 1.7))
            label(c, 'UNDER THE JAW', 540, 1170, 60, GOLD_, 0, back((t - K.at(6, 0.55))/0.25, 1.7) if t >= K.at(6, 0.55) else 0)

PUNCH_BG = ('#4a3a9a', '#0b1238')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    """owl mid-turn (face sliding round to the right) with a gold 270 deg arrow round its head and a top-view dial"""
    hx, hy, R = owl(T, 360, 1060, 1.15, 195, 0.3, twist=True, back=True)
    turn_arrow(T.c, hx, hy, R + 70, 1.0, 270)
    dial(T.c, 880, 880, 120, 270, GOLD_, None, k=1.0)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub="HOW DO OWLS DO IT?", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, "270° HEAD TURN!", **P)
    K.custom(K.S(0) + 1.3, sh_try, sfx='swoop')
    K.custom(K.L(3), sh_eyes, sfx='swoop')
    K.custom(K.L(4), sh_bones, sfx='swoop')
    K.custom(K.L(5), sh_blood, sfx='swoop')
    K.sfx += [(K.at(1, 0.15), 'pop', 0.22), (K.at(1, 0.75), 'chime', 0.22), (K.at(2, 0.45), 'swoop', 0.2),
              (K.at(3, 0.3), 'pop2', 0.25), (K.at(6, 0.5), 'pop', 0.22), (K.S(6) + 0.05, 'chime4', 0.2)]
    t_end = K.L(7); K.punch(t_end, "270° HEAD TURN!", **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        T.cx, T.cy, T.z = 540, 960, 1.0
        poll_chip(T.c, 300, 1500, 'COOL!', '#3a7bff', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1635, 'CREEPY!', '#ff3d4f', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1100, '#4a3a9a', '#0b1238', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    hx, hy, R = owl(T, 400, 1180, 1.35, 195, 0.3, back=True)
    turn_arrow(c, hx, hy, R + 80, 1.0, 270)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=830, y=1960, s=0.9, o=0.85, look=(-0.6, -0.4), blink=False))
    big_text(c, 'OWL HEADS', 540, 220, 170, max_w=1000)
    big_text(c, 'TURN 270°?!', 540, 420, 190, hl=1, hl_col=GOLD_, max_w=1000)
    emoji_burst(c, 860, 1020, 190, '270°', '#ff3d4f', 0.08)
