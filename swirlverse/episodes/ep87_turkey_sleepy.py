# SPINE: Kiko eats the turkey and the SLEEPY meter barely moves (turkey has about the same tryptophan as chicken or
# beef), so when the whole giant holiday plate piles up, side by side, the meter climbs and Kiko's eyelids droop until
# he dozes off: the big meal did it, and the turkey walks free.
"""EP87 - Does Turkey REALLY Make You Sleepy? (Short, FORMATS.md IS IT TRUE?, food / body after a big meal)
Mandatory K.punch frame 0 ('TURKEY COMA?!' / 'IT'S A MYTH!' + roast turkey with a halo + SLEEPY meter) and a
seamless loop (loop=True).
Topic family: FOOD + BODY / AFTER-MEAL SLEEPINESS (first food-coma topic). Different family from yesterday's Shorts
(ep83 loudest animal: animals / sound; ep84 drive to the Moon: space distance; ep85 snow white: winter optics).
Timely: Christmas dinner (US, our biggest audience: 49k of ~58k views in 28 days), published Christmas Eve evening ET.
Experiment (one variable): LIVE SLEEPY METER DRIVEN BY THE PLATE. The plate fills item by item and each item pushes
one shared meter, while Kiko's eyelids follow the same meter (the character is the gauge again, but for a myth-bust).
Gate score: curiosity 4, relatable 5, visual 4, fact certainty 4, freshness 3 = 20/25.
People wonder: 'does turkey make you sleepy' is a yearly holiday question answered by Harvard Health (page updated
Apr 2026), Virginia Tech News (18 Nov 2026), NPR, McGill OSS, Scientific American, Food Network, Fox News, GoodRx.
Fresh angle: one meter that the turkey barely moves and the whole plate fills, then a MYTH stamp.
Facts (checked 2026-12-24):
- Turkey's tryptophan: a 3-ounce serving has about 250 mg, 'similar to the amount in chicken or beef' (Harvard
  Health, Shmerling); 'chicken, beef, lamb, and salmon all contain comparable amounts of tryptophan per gram, and
  both cheddar and parmesan cheese contain more' (McGill OSS, McVean 2024); 'nothing unique about turkey and its
  tryptophan content' (NPR, Stipanuk).
- Verdict: 'the turkey coma is a medical myth' (Harvard); 'Turkey Doesn't Make You Sleepy' (McGill); 'Turkey should
  not take all the blame' (Virginia Tech).
- Real causes: 'more likely just from digesting a big meal' (Harvard); overeating (NPR); 'we also tend to eat much
  more food' and a large carbohydrate-heavy meal raises blood sugar and insulin (Virginia Tech); the parasympathetic
  'rest and digest' system (McGill). Alcohol is also named (Harvard, NPR, McGill) but left out (family audience).
- Left out: 'blood rushes to the stomach' (no source of the four supports it); exact mg on screen except 'about the
  same'; supplement doses (health rule)."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Does turkey really make you sleepy?", cap="Does TURKEY really make you SLEEPY?!", gap=0.2),
    dict(who=N, text="Everyone blames the tryptophan in turkey.", cap="Everyone blames TRYPTOPHAN!", gap=0.12),
    dict(who=N, text="But chicken and beef have about the same. Some cheese has even more!",
         cap="CHICKEN + BEEF: about the SAME! CHEESE: even MORE!", gap=0.12),
    dict(who=K_, text="Then why am I so sleepy?", cap="Then why am I so SLEEPY?!", gap=0.12),
    dict(who=N, text="Look at your plate! Potatoes, stuffing, rolls, and pie!",
         cap="Look at your PLATE! Potatoes, stuffing, rolls, PIE!", gap=0.12),
    dict(who=N, text="A giant meal puts your body in rest and digest mode.",
         cap="A GIANT meal = REST AND DIGEST mode!", gap=0.12),
    dict(who=N, text="So the turkey is innocent!", cap="So the TURKEY is INNOCENT!", gap=0.15),
    dict(who=K_, text="Nap on the couch, or walk after dinner?", cap="NAP or WALK after dinner?!", gap=1.9),
]
META = dict(
    id='ep87_turkey_sleepy', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Does Turkey REALLY Make You Sleepy? \U0001F300 #Swirlverse",
    description=("Does turkey really make you sleepy? \U0001F983\U0001F634\n"
                 "\u2022 Turkey has tryptophan, but about the same amount as chicken or beef, and some cheeses (cheddar, parmesan) have even more.\n"
                 "\u2022 Doctors call the 'turkey coma' a myth.\n"
                 "\u2022 The real reason you get sleepy: the GIANT holiday meal. Lots of food and carbs at once, and your body "
                 "switches into 'rest and digest' mode.\n"
                 "\u2022 Tip from the experts: a short walk after dinner helps.\n"
                 "Nap on the couch or walk after dinner? \U0001F447 Send this to whoever blames the turkey every year!\n\n"
                 "Sources: Harvard Health Publishing, McGill Office for Science and Society, NPR, Virginia Tech News.\n\n"
                 "#shorts #science #christmas #food #funfacts #swirlverse"),
    tags=['does turkey make you sleepy', 'turkey tryptophan', 'tryptophan myth', 'food coma', 'why do you get sleepy after eating',
          'christmas dinner science', 'turkey myth', 'is it true', 'food science', 'science shorts', 'fun facts',
          'swirlverse', 'animation'],
    topic="does turkey make you sleepy / tryptophan myth + food coma (3 oz turkey ~250 mg tryptophan, similar to chicken or beef - Harvard Health; chicken, beef, lamb, salmon comparable per gram, cheddar and parmesan more - McGill OSS; nothing unique about turkey - NPR; real cause = big meal, overeating, carb-heavy meal + insulin, rest-and-digest - Harvard, NPR, Virginia Tech 2026, McGill)",
    category='food + body / after-meal sleepiness',
    hook="K.punch 'TURKEY COMA?!' / 'IT'S A MYTH!' + roast turkey with a halo + SLEEPY meter -> yawning Kiko at the table, TRYPTOPHAN? arrows onto the turkey -> 4 foods with tryptophan bars (turkey = chicken = beef, cheese taller) -> one plate fills item by item, a shared SLEEPY meter climbs (turkey slice = tiny bump) and Kiko's eyelids droop to Zzz -> MYTH! stamp, turkey with a halo walks free -> punch frame with NAP / WALK chips (loop=True)",
)
GOLD_, RED, GREEN, BLUE, PURP = '#ffd43b', '#ff3d4f', '#3fb950', '#3a7bff', '#b06bff'

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def dining(T, t):
    """warm dining room: wall, window with snow, garland, table top"""
    c = T.c
    grad(c, '#ffe2b8', '#f2b97a')
    for i in range(9):     # garland
        x = 60 + i*120; y = 120 + 30*math.sin(i*1.3)
        T.shape(ellipse_pts(x, y, 34, 26, 16), '#2f9e44', lw=5)
        c.arc(x + 10, y + 14, 9, 0, 2*math.pi); c.set_source_rgb(*hexc(RED)[:3]); c.fill()

def table(T):
    T.shape([(-40, 1250), (1120, 1250), (1120, 2000), (-40, 2000)], '#a8643a', shadow='#7f4826', shade_dir=(0, 1), lw=8)
    T.shape([(-40, 1230), (1120, 1230), (1120, 1290), (-40, 1290)], '#fff6e6', lw=7)

def turkey(T, x, y, s=1.0, halo=0.0, t=0.0):
    """roast turkey on a platter"""
    c = T.c
    T.shape(ellipse_pts(x, y + 95*s, 300*s, 70*s, 40), '#e8eef7', shadow='#c3cfe0', shade_dir=(0, 1), lw=7)
    for side in (-1, 1):   # drumsticks
        bx = x + side*190*s
        T.shape(ellipse_pts(bx, y - 10*s, 85*s, 60*s, 24), '#c2702e', shadow='#9a531c', lw=7)
        T.shape(rect(bx + side*60*s - 14*s, y - 70*s, 28*s, 50*s), '#fff7e8', lw=5)
        T.shape(ellipse_pts(bx + side*60*s, y - 75*s, 24*s, 18*s, 12), '#fff7e8', lw=5)
    T.shape(ellipse_pts(x, y + 10*s, 210*s, 130*s, 40), '#d9843a', shadow='#a85f22', shade_dir=(0.6, 1), shade_w=0.4, lw=8)
    T.stroke([(x - 120*s, y - 40*s), (x - 60*s, y - 80*s)], lw=10*s, col='#ffe2a8', alpha=0.9)
    for k in range(3):     # parsley
        T.shape(ellipse_pts(x - 230*s + k*230*s, y + 110*s, 26*s, 16*s, 10), '#2f9e44', lw=4)
    if halo > 0.01:
        c.save(); c.set_line_width(16*s)
        c.new_path(); c.save(); c.translate(x, y - 190*s); c.scale(1, 0.3); c.arc(0, 0, 150*s, 0, 2*math.pi); c.restore()
        c.set_source_rgba(*hexc(GOLD_)[:3], halo); c.stroke(); c.restore()

def drumstick(T, x, y, s=1.0):
    T.shape(rect(x + 50*s, y - 18*s, 90*s, 36*s), '#fff7e8', lw=5)
    T.shape(ellipse_pts(x + 150*s, y, 30*s, 26*s, 12), '#fff7e8', lw=5)
    T.shape(ellipse_pts(x - 10*s, y, 100*s, 72*s, 28), '#e0a050', shadow='#b97a30', lw=7)

def steak(T, x, y, s=1.0):
    T.shape([(x - 120*s, y - 40*s), (x + 30*s, y - 75*s), (x + 125*s, y - 20*s), (x + 100*s, y + 60*s), (x - 70*s, y + 70*s), (x - 130*s, y + 20*s)],
            '#a8422e', shadow='#7d2c1d', lw=7)
    T.stroke([(x - 80*s, y - 10*s), (x + 80*s, y - 40*s)], lw=8*s, col='#5a1d12', alpha=0.8)
    T.stroke([(x - 70*s, y + 30*s), (x + 90*s, y + 5*s)], lw=8*s, col='#5a1d12', alpha=0.8)

def cheese(T, x, y, s=1.0):
    T.shape([(x - 120*s, y + 60*s), (x + 120*s, y + 60*s), (x + 120*s, y - 10*s), (x - 120*s, y - 70*s)], '#ffc934', shadow='#e8a51a', lw=7)
    for hx, hy, r in ((-60, 20, 16), (30, 30, 12), (70, 0, 10), (-10, -5, 9)):
        T.shape(ellipse_pts(x + hx*s, y + hy*s, r*s, r*0.8*s, 10), '#e8a51a', lw=4)

def potatoes(T, x, y, s=1.0):
    T.shape(ellipse_pts(x, y, 95*s, 60*s, 24), '#fff3d6', shadow='#e6d2a8', shade_dir=(0, 1), lw=6)
    T.shape(rect(x - 22*s, y - 58*s, 44*s, 30*s), '#ffe066', lw=4)

def stuffing(T, x, y, s=1.0):
    for k in range(7):
        a = k*0.9; T.shape(ellipse_pts(x + 55*s*math.cos(a), y + 30*s*math.sin(a), 34*s, 26*s, 10), '#a86a34', shadow='#7f4c22', lw=4)
    T.shape(ellipse_pts(x, y - 10*s, 36*s, 26*s, 10), '#b8783e', lw=4)

def rolls(T, x, y, s=1.0):
    for dx in (-48, 48):
        T.shape(ellipse_pts(x + dx*s, y, 55*s, 42*s, 20), '#e3a052', shadow='#b97a30', lw=6)
        T.stroke([(x + dx*s - 25*s, y - 20*s), (x + dx*s + 20*s, y - 30*s)], lw=5, col='#ffe2a8')

def pie(T, x, y, s=1.0):
    T.shape([(x - 90*s, y + 45*s), (x + 90*s, y + 45*s), (x + 20*s, y - 70*s)], '#e0812a', shadow='#b8601a', lw=6)
    T.shape([(x - 95*s, y + 40*s), (x + 95*s, y + 40*s), (x + 95*s, y + 62*s), (x - 95*s, y + 62*s)], '#f4c27a', lw=5)
    T.shape(ellipse_pts(x + 10*s, y - 50*s, 26*s, 16*s, 12), '#ffffff', lw=4)

def meter(T, x, y, h, v, t=0.0, k=1.0):
    """vertical SLEEPY meter (0..1) with Zzz at the top"""
    if k <= 0.01: return
    c = T.c; w = 120
    T.shape(rect(x - w/2 - 14, y - h - 14, w + 28, h + 28), '#2a1f4a', lw=8)
    vv = clamp(v); fh = (h - 8)*vv
    if fh > 1:
        g = cairo.LinearGradient(0, y, 0, y - h)
        g.add_color_stop_rgb(0, *hexc('#7fd0ff')[:3]); g.add_color_stop_rgb(0.6, *hexc(PURP)[:3]); g.add_color_stop_rgb(1, *hexc('#5b2bd1')[:3])
        c.rectangle(x - w/2 + 4, y - 4 - fh, w - 8, fh); c.set_source(g); c.fill()
    for j in range(1, 5):
        T.stroke([(x - w/2, y - h*j/5), (x - w/2 + 30, y - h*j/5)], lw=5, col='#ffffff', alpha=0.6)
    label(c, 'SLEEPY', x, y + 70, 56, '#ffffff', 0, k)
    if vv > 0.9:
        for j in range(3):
            ph = (t*0.8 + j/3) % 1
            label(c, 'Z', x - 40 - 70*ph, y - h - 50 - 140*ph, 60 + 40*ph, '#ffffff', 0.2, (1 - ph))

def plate_fill(T, x, y, n, t):
    """big plate; n = number of items shown (0..5), each pops in"""
    T.shape(ellipse_pts(x, y, 330, 120, 48), '#ffffff', shadow='#d6dde8', shade_dir=(0, 1), lw=8)
    T.shape(ellipse_pts(x, y, 250, 85, 48), '#f3f6fb', line=False)
    items = [(turkey_slice, x + 120, y - 10), (potatoes, x - 150, y - 20), (stuffing, x - 10, y + 30),
             (rolls, x + 180, y - 90), (pie, x - 90, y - 110)]
    for j, (fn, ix, iy) in enumerate(items):
        k = back(n - j, 1.6) if n > j else 0
        if k > 0.01: fn(T, ix, iy - 20*(1 - min(1, k)), 1.05*k)

def turkey_slice(T, x, y, s=1.0):
    T.shape(ellipse_pts(x, y, 90*s, 40*s, 24), '#f2d2a8', shadow='#d9a874', lw=6)
    T.stroke([(x - 70*s, y - 20*s), (x + 70*s, y - 25*s)], lw=10*s, col='#c2702e')

def molecule(T, x, y, r, t, a=1.0):
    pts = [(x + r*math.cos(k*math.pi/3 + t), y + r*math.sin(k*math.pi/3 + t)) for k in range(6)]
    T.stroke(pts + [pts[0]], lw=6, col='#ffffff', alpha=a)

# ------------------------------------------------------------------ shots
def sh_blame(K, T, t, u):
    """lines 0-1: Kiko slumps at the table; at line 1 TRYPTOPHAN? arrows point at the turkey"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*min(u, 3)
    dining(T, t)
    t1 = K.S(1)
    yawn = 0.5 + 0.5*math.sin(t*2.2)
    K.kiko(T, t, **pose('deadpan', 'rest', x=850, y=1430, s=0.85, lid=0.35 + 0.2*yawn, o=0.3 + 0.5*yawn, look=(-0.5, 0.4)))
    table(T)
    turkey(T, 420, 1200, 1.05, t=t)
    if t < t1:
        label(c, 'TURKEY = SLEEPY?', 540, 330, 104, '#ffffff', -0.03, back((u - 0.1)/0.25, 1.7))
    else:
        k = back((t - t1 - 0.1)/0.3, 1.6)
        label(c, 'TRYPTOPHAN?', 540, 330, 120, GOLD_, -0.03, k)
        for j in range(5):
            molecule(T, 180 + j*120, 600 + 60*math.sin(t*2 + j) + (1 - ease((t - t1)/0.8))*200, 36, t + j, clamp((t - t1 - 0.2*j)/0.3))
        if k > 0.5:
            arrow(c, 420, 820, 420, 980, GOLD_)
        label(c, 'EVERYONE BLAMES IT!', 540, 470, 70, '#ffffff', 0.02, back((t - t1 - 0.5)/0.3, 1.5))

def sh_compare(K, T, t, u):
    """line 2: 4 foods with tryptophan bars: turkey = chicken = beef, cheese taller"""
    c = T.c
    grad(c, '#2a1f4a', '#4b2f8a')
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'TRYPTOPHAN', 540, 230, 110, GOLD_, -0.02, 1.0)
    foods = [(turkey, 'TURKEY', 0.6), (drumstick, 'CHICKEN', 0.6), (steak, 'BEEF', 0.6), (cheese, 'CHEESE', 0.95)]
    base = 1150
    for j, (fn, name, v) in enumerate(foods):
        x = 150 + j*260
        k = 0.35 + 0.65*ease((u - 0.25*j)/0.4)
        if k <= 0: continue
        bh = 560*v*k
        T.shape(rect(x - 70, base - bh, 140, bh), (GREEN if name != 'CHEESE' else GOLD_), lw=7)
        if fn is turkey: fn(T, x, base + 170, 0.42)
        else: fn(T, x, base + 160, 0.8)
        label(c, name, x, base + 330, 54, '#ffffff', 0, clamp(k*2))
    ks = back((t - K.at(2, 0.4))/0.3, 1.6)
    if ks > 0.01:
        T.stroke([(70, base - 360), (750, base - 360)], lw=8, col='#ffffff', alpha=0.9)
        label(c, 'SAME!', 410, base - 430, 100, '#ffffff', -0.03, ks)
    label(c, 'MORE!', 930, base - 640, 96, GOLD_, 0.05, back((t - K.at(2, 0.72))/0.3, 1.6))

def sh_plate(K, T, t, u):
    """lines 3-5: plate fills item by item, shared SLEEPY meter climbs, Kiko's eyelids droop"""
    c = T.c
    T.cx, T.cy, T.z = 540, 960, 1.0
    dining(T, t)
    t3, t4, t5 = K.S(3), K.S(4), K.S(5)
    # items: turkey slice at line 3 start, then potatoes / stuffing / rolls / pie spread over line 4
    if t < t4:
        n = ease((t - t3 - 0.2)/0.4)
    else:
        n = 1 + 4*clamp((t - t4 - 0.3)/(K.E(4) - t4 - 0.2))
    PL = [n]
    # meter: turkey bump only 0.12, each side ~0.18, then rest-and-digest pushes to 1
    v = 0.12*clamp(n) + 0.17*clamp(n - 1, 0, 4)
    if t >= t5: v = v + (1.0 - v)*ease((t - t5 - 0.2)/1.2)
    vs = 0.12*min(1, n) if t < t4 else v
    meter(T, 950, 1080, 640, vs, t)
    lid = clamp(0.1 + 0.85*vs, 0, 0.92)
    zz = vs > 0.95
    K.kiko(T, t, **pose('deadpan', 'rest', x=430, y=1440, s=0.9, lid=lid, closed=zz, o=0.15, sm=0.2, look=(0.2, 0.4),
                       rot=-0.08*clamp((vs - 0.7)/0.3)))
    table(T)
    plate_fill(T, 470, 1420, PL[0], t)
    if t < t4:
        label(c, 'TURKEY = TINY BUMP', 470, 300, 84, '#ffffff', -0.02, back((t - t3 - 0.6)/0.3, 1.6))
    elif t < t5:
        label(c, 'THE GIANT PLATE!', 470, 300, 100, GOLD_, -0.03, back((t - t4 - 0.1)/0.3, 1.6))
    else:
        label(c, 'REST & DIGEST', 470, 300, 104, '#7fd0ff', -0.03, back((t - t5 - 0.1)/0.3, 1.6))
        label(c, 'MODE: ON', 470, 440, 80, '#ffffff', 0.03, back((t - t5 - 0.4)/0.3, 1.6))

def sh_free(K, T, t, u):
    """line 6: MYTH! stamp, the turkey wears a halo"""
    c = T.c
    grad(c, '#2a1f4a', '#4b2f8a')
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    turkey(T, 540, 1250, 1.2, halo=ease(u/0.5), t=t)
    k = 1 + 1.6*(1 - ease(u/0.18)) if u < 0.18 else 1.0
    c.save(); c.translate(540, 560); c.rotate(-0.12); c.scale(k, k)
    c.select_font_face('Luckiest Guy'); fs = 240; c.set_font_size(fs); e = c.text_extents('MYTH!'); pad = 40
    c.rectangle(-e.x_advance/2 - pad, -fs*0.75 - pad, e.x_advance + 2*pad, fs*0.85 + 2*pad)
    c.set_source_rgba(*hexc(RED)); c.set_line_width(22); c.stroke()
    c.move_to(-e.x_advance/2, 0); c.text_path('MYTH!'); c.set_source_rgb(*LINE); c.set_line_width(fs*0.12); c.stroke_preserve()
    c.set_source_rgba(*hexc(RED)); c.fill(); c.restore()
    label(c, 'TURKEY IS INNOCENT!', 540, 870, 86, '#ffffff', 0.02, back((u - 0.4)/0.3, 1.5))
    K.kiko(T, t, **pose('happy', 'wave', x=880, y=1640, s=0.42, look=(-0.6, -0.4)))

PUNCH_BG = ('#ff8a3d', '#3a0f2a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    turkey(T, 420, 1000, 1.05, halo=1.0, t=t)
    meter(T, 120, 1560, 300, 0.15, t)

KREF = [None]
def shots(K):
    KREF[0] = K
    P = dict(sub="IT'S A MYTH!", hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'TURKEY COMA?!', **P)
    K.custom(K.S(0) + 1.1, sh_blame, sfx='swoop')
    K.custom(K.L(2), sh_compare, sfx='swoop')
    K.custom(K.L(3), sh_plate, sfx='swoop')
    K.custom(K.L(6), sh_free, sfx='swoop')
    K.sfx += [(K.at(2, 0.4), 'chime', 0.2), (K.at(2, 0.72), 'pop', 0.2), (K.S(3) + 0.3, 'pop', 0.2)]
    for j in range(4):
        K.sfx += [(K.S(4) + 0.3 + (j + 1)*(K.E(4) - K.S(4) - 0.2)/4 - 0.1, 'pop', 0.2)]
    K.sfx += [(K.S(5) + 0.3, 'chime4', 0.2), (K.S(6) + 0.12, 'pop2', 0.26)]
    t_end = K.L(7); K.punch(t_end, 'TURKEY COMA?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 790, 770, 'NAP!', '#7b4dff', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 790, 900, 'WALK!', '#2f9e44', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff8a3d', '#3a0f2a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    turkey(T, 360, 1200, 1.1, halo=1.0)
    K.kiko(T, 0.3, **pose('deadpan', 'rest', x=820, y=1920, s=0.95, lid=0.7, o=0.6, look=(-0.6, -0.2), blink=False))
    big_text(c, 'TURKEY', 540, 240, 210, max_w=1000)
    big_text(c, 'SLEEPY?!', 540, 450, 210, hl=0, hl_col=GOLD_, max_w=1000)
    emoji_burst(c, 820, 790, 175, 'MYTH?!', '#ff3d4f', -0.08)
