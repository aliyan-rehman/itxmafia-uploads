# SPINE: a squeeze ring travels down Kiko's EMPTY gut pushing gas bubbles and juice, so the empty tube booms like a
# drum (big sound rings) and sweeps the leftovers + bacteria out; then a sandwich drops in, the same squeeze keeps going
# but the food muffles it, so the rings shrink to a whisper. The growl is the gut's cleaning crew, not just a monster.
"""EP99 - Why Does Your Stomach GROWL? (Short, FORMATS.md WHY, human body / digestion)
Mandatory K.punch frame 0 ('TUMMY MONSTER?!' / 'WHY YOUR STOMACH GROWLS' + a giant stomach with a monster mouth and
GRRR sound rings + shocked Kiko) and a seamless loop (loop=True).
Topic family: HUMAN BODY / DIGESTION (first stomach / gut topic). Different family from yesterday's two Shorts
(ep97 How FAST are you moving: space / motion; ep98 Which bird flies highest: animals / birds). Not a LADDER (the
last 5 Shorts were ladders: format mix rule). Timely: big holiday / New Year's Eve meals for the US audience.
Experiment (one variable): TRAVELLING SQUEEZE WAVE inside a cut-away gut tube (one continuous motion the eye follows
along the whole tube) instead of a ladder board.
Gate score: curiosity 4, relatable 5, visual 4, fact certainty 4, freshness 3 = 20/25.
People wonder: Scientific American 'Ask the experts', Live Science, Harvard Health, WSU Ask Dr. Universe (Oct 2025)
all answer it: a perennial kids' and adults' question.
Fresh angle: the growl as the gut's CLEANING CREW (the migrating motor complex sweep) + loud-when-empty vs
muffled-when-full, shown with the same squeeze ring.
Facts (checked 2026-12-31):
- Sound = muscle contractions (peristalsis) squeezing gas and fluid along the gut; 'just as often' from the small
  intestine as the stomach (Scientific American); 'the sound caused by these muscle contractions' moving 'gas, food
  and liquids' (Live Science); 'fluid and gas ... moving around' (WSU); gas propelled by contractions (Harvard Health).
- Cleaning wave: after the stomach and intestine are empty for 'approximately two hours', migrating complexes start
  and 'repeat every one to two hours until the next meal', clearing 'mucus, remaining foodstuffs and bacteria'; after
  feeding they subside (Scientific American). Live Science: clearing 'excess liquid, solid or microbial debris'.
  Wikipedia 'Migrating motor complex': cycles of roughly 90-120 min in the fasting state.
- Loud when empty: louder 'when the stomach and intestines are empty and so the organs' contents don't muffle the
  noise' (Scientific American); 'nothing in there to muffle the noise' (WSU); loud when the tract is empty (Live
  Science). Also happens when full: 'on an empty or full stomach' (SA); 'when it's hungry or when it's full' (Live
  Science, Tiffany Weir).
- Name: borborygmi, ancient Greek, onomatopoeia, 'translates as rumbling' (SA); 'made to mimic the sound' (WSU).
- Left out: motilin as the trigger (SA only mentions infusion), ghrelin (popular press only, and the sources don't agree
  whether it drives the growl), the 3/min and 12/min rhythm numbers (one source). No medical advice given."""
import math
import random
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does my stomach growl like a monster?", cap="Why does your STOMACH GROWL?!", gap=0.2),
    dict(who=N, text="Your gut muscles squeeze, pushing gas and juice along. That's the rumble!",
         cap="Gut muscles SQUEEZE gas + juice: RUMBLE!", gap=0.12),
    dict(who=N, text="When it's been empty for about two hours, a cleaning wave starts.",
         cap="EMPTY for ~2 HOURS? A CLEANING WAVE starts!", gap=0.12),
    dict(who=N, text="It sweeps leftover food and bacteria down the tube, every one to two hours.",
         cap="It SWEEPS leftovers + bacteria, every 1-2 HOURS!", gap=0.12),
    dict(who=N, text="And with no food inside to muffle it, it booms like a drum!",
         cap="No food to MUFFLE it = it BOOMS like a DRUM!", gap=0.12),
    dict(who=K_, text="Wait, so it growls when I'm full too?", cap="So it growls when I'm FULL too?!", gap=0.12),
    dict(who=N, text="Yep! Food just makes it quieter. Its name, borborygmi, is Greek for rumbling.",
         cap="YES! Food just MUFFLES it. BORBORYGMI = RUMBLING!", gap=0.15),
    dict(who=K_, text="Cleaning crew, or hungry monster?", cap="CLEANING CREW or MONSTER?!", gap=1.9),
]
META = dict(
    id='ep99_stomach_growl', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Does Your Stomach GROWL? \U0001F300 #Swirlverse",
    description=("Why does your stomach growl? \U0001F9DF\u200d\u2642\ufe0f\U0001F354\n"
                 "\u2022 The rumble comes from your gut muscles squeezing gas and fluid along your stomach and "
                 "small intestine.\n"
                 "\u2022 When your stomach and intestines have been empty for about 2 hours, a 'cleaning wave' "
                 "starts and repeats every 1-2 hours until you eat, sweeping out leftover food, mucus and bacteria.\n"
                 "\u2022 It's loudest when you're empty, because there's no food inside to muffle the sound. "
                 "It happens when you're full too, just quieter.\n"
                 "\u2022 Its science name, borborygmi, comes from ancient Greek and was made to sound like the rumble.\n"
                 "Cleaning crew or hungry monster? \U0001F447 Send this to someone whose stomach always growls in class!\n\n"
                 "Sources: Scientific American, Live Science, Harvard Health Publishing, "
                 "Washington State University (Ask Dr. Universe).\n\n"
                 "#shorts #science #humanbody #funfacts #biology #swirlverse"),
    tags=['why does your stomach growl', 'stomach growling', 'why does my stomach growl', 'borborygmi',
          'stomach rumbling', 'migrating motor complex', 'hungry stomach', 'human body facts', 'body science',
          'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="why does your stomach growl / borborygmi (gut muscle contractions squeeze gas and fluid, stomach + small intestine - Scientific American, Live Science, WSU, Harvard Health; cleaning wave starts after ~2 h empty, repeats every 1-2 h until a meal, clears leftovers, mucus, bacteria, stops after eating - Scientific American, Live Science, Wikipedia MMC 90-120 min; louder when empty, nothing to muffle it, also when full - SA, WSU, Live Science; borborygmi Greek onomatopoeia = rumbling - SA, WSU)",
    category='human body / digestion',
    hook="K.punch 'TUMMY MONSTER?!' + giant stomach with monster mouth and GRRR rings -> cut-away gut tube: a squeeze ring travels down pushing gas bubbles + juice, sound rings pop out (RUMBLE) -> clock spins 0 -> 2 h, the tube empties, a gold CLEANING WAVE sweeps crumbs + little bacteria down the tube (EVERY 1-2 HOURS) -> empty tube booms like a drum (huge rings, LOUD meter) -> sandwich chunks drop in, the same squeeze rings shrink (quiet meter), BORBORYGMI = RUMBLING -> punch frame with CLEAN CREW / MONSTER chips (loop=True)",
)
GOLD_, RED, CYAN, BLUE, ORANGE, GREEN = '#ffd43b', '#ff3d4f', '#4fd8ff', '#3a7bff', '#ff8a1f', '#5be37a'
GUT, GUT_S, LUMEN = '#ff9fb4', '#e86f8c', '#7a2442'
JUICE = '#c8f56a'

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def dots_bg(c, t, a=0.12):
    for i in range(36):
        x = (i*397.3) % 1080; y = (i*211.7 + t*20) % 1920
        c.arc(x, y, 6 + (i % 3)*4, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

# gut centreline (world coords) with a radius at each vertex: esophagus -> J-shaped stomach -> winding small intestine
GUT_PTS = [(600, 560, 34), (590, 660, 40), (560, 740, 90), (480, 840, 130), (450, 980, 140), (510, 1100, 125),
           (640, 1130, 100), (750, 1060, 60), (800, 990, 38),
           (860, 1010, 38), (900, 1110, 38), (820, 1200, 38), (600, 1215, 38), (380, 1230, 38), (260, 1300, 38),
           (330, 1385, 38), (560, 1400, 38), (800, 1410, 38), (880, 1480, 38), (780, 1555, 38), (540, 1565, 38),
           (330, 1560, 38)]
_SEG = []
_tot = 0.0
for _i in range(len(GUT_PTS) - 1):
    a, b = GUT_PTS[_i], GUT_PTS[_i + 1]; l = math.hypot(b[0] - a[0], b[1] - a[1]); _SEG.append((a, b, _tot, l)); _tot += l
GUT_LEN = _tot
S_PYL = sum(l for (_, _, _, l) in _SEG[:8])/GUT_LEN       # where the stomach ends (pylorus)

def gut_at(s):
    """(x, y, r) at fraction s of the tube length"""
    d = clamp(s)*GUT_LEN
    for (a, b, d0, l) in _SEG:
        if d <= d0 + l:
            f = (d - d0)/l if l else 0
            return (a[0] + (b[0] - a[0])*f, a[1] + (b[1] - a[1])*f, a[2] + (b[2] - a[2])*f)
    a = GUT_PTS[-1]; return a

def squeeze(s, sw, width=0.05, depth=0.45):
    if sw is None: return 1.0
    return 1.0 - depth*math.exp(-((s - sw)/width)**2)

def gut(T, sw=None, full=0.0, glow_k=0.0):
    """the tube: dark outline discs, pink wall discs, dark lumen discs (variable radius + travelling squeeze at sw)"""
    c = T.c
    n = 260
    pts = []
    for i in range(n + 1):
        s = i/n; x, y, r = gut_at(s); pts.append((s, x, y, r*squeeze(s, sw)))
    for col, add, mul in (('#1b1422', 10, 1.0), (GUT, 0, 1.0), (LUMEN, 0, 0.62)):
        c.set_source_rgb(*hexc(col)[:3])
        for (s, x, y, r) in pts:
            X, Y = T.xf((x, y)); c.arc(X, Y, (r*mul + add)*T.z, 0, 2*math.pi); c.fill()
    # food filling the stomach (warm brown chunks inside the lumen)
    if full > 0.01:
        rnd = random.Random(5)
        for i in range(int(40*full)):
            s = rnd.uniform(0.05, S_PYL*0.95); x, y, r = gut_at(s)
            ox, oy = rnd.uniform(-0.5, 0.5)*r, rnd.uniform(-0.5, 0.5)*r
            col = rnd.choice(['#d99a4e', '#f2c66d', '#7fbf4d', '#c0563f'])
            T.shape(ellipse_pts(x + ox, y + oy, 22, 18, 12), col, lw=4)
    # glossy highlight along the stomach
    c.set_source_rgba(1, 1, 1, 0.25)
    for (s, x, y, r) in pts[::6]:
        if s < S_PYL:
            X, Y = T.xf((x - r*0.45, y - r*0.35)); c.arc(X, Y, r*0.18*T.z, 0, 2*math.pi); c.fill()
    if glow_k > 0.01 and sw is not None:
        x, y, r = gut_at(sw)
        g = cairo.RadialGradient(*T.xf((x, y)), 10, *T.xf((x, y)), 220*T.z)
        g.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.55*glow_k); g.add_color_stop_rgba(1, 1, 0.85, 0.3, 0)
        c.set_source(g); c.arc(*T.xf((x, y)), 220*T.z, 0, 2*math.pi); c.fill()

def contents(T, t, sw, n=10, gas=True, juice=True, crumbs=False, bugs=False, spread=0.22):
    """gas bubbles / juice drops / crumbs / bacteria pushed just ahead of the squeeze ring"""
    rnd = random.Random(11)
    for i in range(n):
        off = rnd.uniform(0.01, spread); s = sw + off
        if s > 1.0: continue
        x, y, r = gut_at(s)
        ox, oy = rnd.uniform(-0.35, 0.35)*r, rnd.uniform(-0.35, 0.35)*r + 4*math.sin(t*6 + i)
        kind = i % 4
        if gas and kind in (0, 2):
            T.shape(ellipse_pts(x + ox, y + oy, 16 + (i % 3)*5, 16 + (i % 3)*5, 16), '#ffffff', lw=4, alpha=0.95)
        elif juice and kind == 1:
            T.shape(ellipse_pts(x + ox, y + oy, 14, 12, 12), JUICE, lw=4)
        if crumbs and kind in (1, 3):
            T.shape([(x + ox - 14, y + oy - 8), (x + ox + 12, y + oy - 12), (x + ox + 10, y + oy + 10), (x + ox - 12, y + oy + 12)], '#d99a4e', lw=4)
        if bugs and kind in (0, 2):
            bug(T, x - ox*0.6, y - oy*0.6, 15, t + i)

def bug(T, x, y, r, t):
    """tiny friendly bacterium: green capsule with dot eyes"""
    a = 0.4*math.sin(t*4)
    pts = [(x + r*1.4*math.cos(a + k*math.pi/12)*(1 if k < 12 else 1), y + r*0.8*math.sin(a + k*math.pi/12)) for k in range(24)]
    T.shape(pts, GREEN, lw=4)
    for dx in (-5, 5):
        T.c.arc(*T.xf((x + dx, y - 3)), 2.6*T.z, 0, 2*math.pi); T.c.set_source_rgb(0.1, 0.08, 0.12); T.c.fill()

def rings(T, x, y, k, t, big=1.0, col='#ffffff', n=3):
    """sound rings popping out from a point"""
    c = T.c
    if k <= 0.01: return
    for i in range(n):
        p = (t*1.6 + i/n) % 1.0
        R = (40 + 220*p)*big
        c.new_path(); c.arc(*T.xf((x, y)), R*T.z, -0.9, 0.9)
        c.set_source_rgba(*hexc(col)[:3], k*(1 - p)); c.set_line_width((10 + 6*big)*T.z); c.stroke()
        c.new_path(); c.arc(*T.xf((x, y)), R*T.z, math.pi - 0.9, math.pi + 0.9)
        c.set_source_rgba(*hexc(col)[:3], k*(1 - p)); c.set_line_width((10 + 6*big)*T.z); c.stroke()

def clock(T, x, y, r, hours, k=1.0):
    c = T.c
    T.shape(ellipse_pts(x, y, r, r, 40), '#ffffff', lw=8, alpha=k)
    for i in range(12):
        a = i*math.pi/6
        T.stroke([(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a)), (x + r*0.9*math.cos(a), y + r*0.9*math.sin(a))], lw=5, alpha=k)
    ah = -math.pi/2 + hours*math.pi/6; am = -math.pi/2 + hours*2*math.pi
    T.stroke([(x, y), (x + r*0.5*math.cos(ah), y + r*0.5*math.sin(ah))], lw=12, alpha=k)
    T.stroke([(x, y), (x + r*0.78*math.cos(am), y + r*0.78*math.sin(am))], lw=7, col=RED, alpha=k)

def meter(T, x, y, w, k, txt, col):
    c = T.c
    c.save(); c.rectangle(x, y, w, 90); c.set_source_rgba(0.05, 0.04, 0.12, 0.85); c.fill(); c.restore()
    c.rectangle(x + 12, y + 12, (w - 24)*clamp(k), 66); c.set_source_rgb(*hexc(col)[:3]); c.fill()
    label(c, txt, x + w/2, y + 64, 56, '#ffffff', 0, 1.0)

def broom(T, x, y, s, t):
    """gold sweep band with bristles (the cleaning wave marker)"""
    T.stroke([(x - 70*s, y - 70*s), (x + 70*s, y + 70*s)], lw=14, col='#8a5a2b')
    T.shape([(x + 50*s, y + 50*s), (x + 110*s, y + 30*s), (x + 130*s, y + 130*s), (x + 30*s, y + 110*s)], GOLD_, lw=6)

def sandwich(T, x, y, s, a=1.0):
    T.shape(ellipse_pts(x, y - 34*s, 110*s, 44*s, 24, math.pi, 2*math.pi) + [(x + 110*s, y - 20*s), (x - 110*s, y - 20*s)], '#f2c66d', lw=6, alpha=a)
    T.shape([(x - 118*s, y - 20*s), (x + 118*s, y - 20*s), (x + 108*s, y), (x - 108*s, y)], '#7fbf4d', lw=5, alpha=a)
    T.shape([(x - 112*s, y), (x + 112*s, y), (x + 112*s, y + 22*s), (x - 112*s, y + 22*s)], '#c0563f', lw=5, alpha=a)
    T.shape([(x - 110*s, y + 22*s), (x + 110*s, y + 22*s), (x + 100*s, y + 56*s), (x - 100*s, y + 56*s)], '#e8b25a', lw=6, alpha=a)

# ------------------------------------------------------------------ shots
def sh_squeeze(K, T, t, u):
    """line 1: a squeeze ring travels down the tube pushing gas + juice; sound rings pop where it squeezes"""
    c = T.c
    grad(c, '#2a0f3a', '#6a2a7a'); dots_bg(c, t)
    T.cx, T.cy, T.z = 540, 1040, 1.0 + 0.02*min(u, 3)
    sw = ((t - K.S(1))*0.16) % 0.85
    gut(T, sw=sw, glow_k=0.6)
    contents(T, t, sw, n=12)
    x, y, r = gut_at(sw)
    rings(T, x, y, ease((t - K.at(1, 0.6))/0.3), t, big=0.9)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'SQUEEZE!', 540, 250, 120, GOLD_, -0.03, back((u - 0.05)/0.25, 1.7))
    label(c, 'GAS + JUICE = RUMBLE', 540, 390, 74, '#ffffff', 0.02, back((t - K.at(1, 0.55))/0.25, 1.7) if t >= K.at(1, 0.55) else 0)

def sh_clean(K, T, t, u):
    """lines 2-3: clock spins to 2 h with the tube empty; then a gold cleaning wave sweeps crumbs + bacteria down"""
    c = T.c
    grad(c, '#0f1f4a', '#2f5ea8'); dots_bg(c, t)
    t2, t3 = K.S(2), K.S(3)
    T.cx, T.cy, T.z = 540, 1040, 1.0
    hours = 2.0*ease((t - t2 - 0.2)/(K.E(2) - t2 - 0.6))
    if t < t3:
        sw = None if t < K.at(2, 0.75) else (t - K.at(2, 0.75))*0.18
        gut(T, sw=sw, glow_k=0.8)
        rnd = random.Random(2)
        for i in range(10):     # leftover crumbs + bacteria waiting in the empty tube
            s = rnd.uniform(0.05, 0.9); x, y, r = gut_at(s)
            if i % 2: bug(T, x, y, 15, t + i)
            else: T.shape(ellipse_pts(x, y, 14, 11, 10), '#d99a4e', lw=4)
        T.cx, T.cy, T.z = 540, 960, 1.0
        clock(T, 160, 640, 100, hours)
        label(c, f'{hours:.0f} H' if hours > 0.05 else '0 H', 160, 800, 64, GOLD_, 0, 1.0)
        label(c, 'EMPTY...', 540, 250, 120, CYAN, -0.03, back((u - 0.05)/0.25, 1.7))
        label(c, 'CLEANING WAVE!', 540, 390, 90, GOLD_, 0.02, back((t - K.at(2, 0.7))/0.25, 1.7) if t >= K.at(2, 0.7) else 0)
    else:
        sw = 0.04 + 0.9*clamp((t - t3 + 0.2)/(K.E(3) - t3 + 0.2))
        gut(T, sw=sw, glow_k=1.0)
        contents(T, t, sw, n=14, gas=False, juice=False, crumbs=True, bugs=True, spread=0.12)
        x, y, r = gut_at(sw)
        broom(T, x - 60, y - 60, 0.8, t)
        T.cx, T.cy, T.z = 540, 960, 1.0
        clock(T, 160, 640, 100, 2.0 + 1.5*clamp((t - t3)/(K.E(3) - t3)))
        label(c, 'SWEEP!', 540, 250, 130, GOLD_, -0.03, back((t - t3)/0.25, 1.7))
        label(c, 'EVERY 1-2 HOURS', 540, 390, 84, '#ffffff', 0.02, back((t - K.at(3, 0.55))/0.25, 1.7) if t >= K.at(3, 0.55) else 0)

def sh_drum(K, T, t, u):
    """line 4: empty tube booms like a drum: huge rings, LOUD meter"""
    c = T.c
    grad(c, '#3a0f2a', '#a8325a'); dots_bg(c, t, 0.15)
    T.cx, T.cy, T.z = 520, 980, 1.18
    sw = 0.12 + 0.08*math.sin((t - K.S(4))*2.0)
    gut(T, sw=sw, glow_k=0.9)
    contents(T, t, sw, n=8, juice=False)
    x, y, r = gut_at(sw)
    rings(T, x, y, 1.0, t, big=1.9, n=4)
    T.cx, T.cy, T.z = 540, 960, 1.0
    meter(T, 640, 470, 400, 0.95 + 0.05*math.sin(t*20), 'LOUD!', RED)
    label(c, 'EMPTY = DRUM!', 540, 250, 116, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.7))
    label(c, 'BOOM!', 540, 390, 110, GOLD_, 0.02, back((t - K.at(4, 0.6))/0.25, 1.7) if t >= K.at(4, 0.6) else 0)

def sh_full(K, T, t, u):
    """lines 5-6: Kiko eats a sandwich; chunks fill the stomach; the same squeeze, but tiny rings; BORBORYGMI"""
    c = T.c
    t5, t6 = K.S(5), K.S(6)
    grad(c, '#13324a', '#3a8a8a'); dots_bg(c, t)
    full = ease((t - K.at(5, 0.3))/1.2)
    T.cx, T.cy, T.z = 380, 1010, 0.82
    sw = 0.2 + 0.08*math.sin((t - t5)*2.0)
    gut(T, sw=sw, full=full, glow_k=0.5)
    x, y, r = gut_at(sw)
    rings(T, x, y, 1.0, t, big=1.9 - 1.5*full, n=3)
    # sandwich bites falling down the esophagus while filling
    if 0.02 < full < 0.98:
        for i in range(3):
            p = ((t - t5)*1.3 + i/3) % 1.0
            sx, sy, _ = gut_at(0.08*p)
            T.shape(ellipse_pts(sx, sy - 120*(1 - p), 20, 16, 12), '#f2c66d', lw=4)
    T.cx, T.cy, T.z = 540, 960, 1.0
    K.kiko(T, t, **pose('confused' if t < t6 else 'happy', 'rest', x=190, y=1600, s=0.62, look=(0.6, -0.2)))
    sandwich(T, 340, 1420, 0.5, a=1 - full)
    meter(T, 640, 470, 400, 0.95 - 0.75*full, 'QUIET' if full > 0.5 else 'LOUD', mixc(RED, GREEN, full))
    if t < t6:
        label(c, 'FULL TOO?!', 540, 250, 130, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.7))
        label(c, 'FOOD = MUFFLER', 540, 390, 88, GREEN, 0.02, back((t - K.at(5, 0.7))/0.25, 1.7) if t >= K.at(5, 0.7) else 0)
    else:
        label(c, 'BORBORYGMI', 540, 250, 116, GOLD_, -0.03, back((t - K.at(6, 0.4))/0.25, 1.7) if t >= K.at(6, 0.4) else 0)
        label(c, 'GREEK FOR "RUMBLING"', 540, 390, 70, '#ffffff', 0.02, back((t - K.at(6, 0.6))/0.25, 1.7) if t >= K.at(6, 0.6) else 0)
        if t < K.at(6, 0.4):
            label(c, 'QUIETER!', 540, 250, 130, GREEN, -0.03, back((t - t6)/0.25, 1.7))

PUNCH_BG = ('#a8325a', '#2a0f3a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    """giant stomach with a monster mouth and GRRR rings"""
    # J-shaped stomach bag
    outer = [(470, 560), (520, 560), (520, 660), (600, 720), (640, 860), (600, 1060), (470, 1180), (300, 1200),
             (170, 1120), (130, 960), (190, 800), (300, 700), (420, 660)]
    T.shape(outer, GUT, shadow=GUT_S, shade_dir=(1, 0.5), shade_w=0.3, lw=10)
    T.shape([(560, 1060), (660, 1050), (700, 1110), (650, 1140), (560, 1120)], GUT, lw=8)
    # angry eyes
    for ex in (290, 450):
        T.shape(ellipse_pts(ex, 860, 52, 46, 24), '#ffffff', lw=7)
        T.shape(ellipse_pts(ex + 8, 870, 22, 24, 16), '#1b1422', line=False)
    T.stroke([(230, 790), (330, 830)], lw=14); T.stroke([(510, 790), (410, 830)], lw=14)
    # monster mouth with teeth
    mouth = ellipse_pts(370, 1010, 170, 80, 32, 0, math.pi) + [(200, 1000), (540, 1000)]
    T.shape(ellipse_pts(370, 1000, 170, 90, 32, 0, math.pi), '#5a1830', lw=8)
    for i in range(6):
        tx = 225 + i*58
        T.shape([(tx, 1000), (tx + 40, 1000), (tx + 20, 1040)], '#ffffff', lw=5)
    rings(T, 600, 1000, 0.9, 0.35, big=1.3, n=3)
    label(T.c, 'GRRR!', 150, 1290, 84, GOLD_, -0.12, 1.0)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub="WHY YOUR STOMACH GROWLS", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, "TUMMY MONSTER?!", **P)
    K.custom(K.S(0) + 1.3, sh_squeeze, sfx='swoop')
    K.custom(K.L(2), sh_clean, sfx='swoop')
    K.custom(K.L(4), sh_drum, sfx='swoop')
    K.custom(K.L(5), sh_full, sfx='swoop')
    K.sfx += [(K.at(1, 0.6), 'pop', 0.22), (K.at(2, 0.7), 'chime', 0.2), (K.S(3) + 0.05, 'swoop', 0.2),
              (K.at(4, 0.6), 'pop2', 0.25), (K.at(6, 0.4), 'chime4', 0.22)]
    t_end = K.L(7); K.punch(t_end, "TUMMY MONSTER?!", **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        T.cx, T.cy, T.z = 540, 960, 1.0
        poll_chip(T.c, 330, 1440, 'CLEAN CREW!', '#3a7bff', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 330, 1575, 'MONSTER!', '#ff3d4f', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#a8325a', '#2a0f3a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    punch_hero(T, 0.3, 540, 860, 1.0)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=790, y=1920, s=0.95, o=0.85, look=(-0.6, -0.4), blink=False))
    big_text(c, 'WHY TUMMIES', 540, 220, 170, max_w=1000)
    big_text(c, 'GROWL?!', 540, 420, 220, hl=0, hl_col=GOLD_, max_w=1000)
    emoji_burst(c, 270, 1620, 230, 'GRRR!', '#ff3d4f', -0.08)
