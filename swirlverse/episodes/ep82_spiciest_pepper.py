# SPINE: Kiko meets hotter and hotter peppers (bell -> jalapeno -> habanero -> Pepper X), so ONE SPICE METER
# fills rung by rung while his face goes red and steams, until pure capsaicin (16 million) BURSTS the meter, and the
# twist: spicy isn't a taste at all, it trips the body's HEAT alarm (fake fire).
"""EP82 - Which Pepper Is the SPICIEST in the World? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('2.5 MILLION?!' / 'THE HOTTEST PEPPER' + wrinkly Pepper X with flames + full spice meter)
and a seamless loop (loop=True).
Topic family: FOOD / SPICE CHEMISTRY + SENSES (first spice topic). Different family from today's SHORT-A (animal teeth)
and SHORT-C (weather / fall speed), and from yesterday's (animal eyes, hand-warmer chemistry, star twinkle).
Experiment (one variable): THE CHARACTER IS THE GAUGE. Kiko's face (red cheeks, steam, then fire breath) heats up
rung by rung next to a log-scale spice meter that finally BURSTS. Compare 40-80% retention with the mechanical gauges
(ep81 speedometer needle, ep80 tooth counter).
Gate score: curiosity 5, relatable 5, visual 5, fact certainty 4, freshness 3 = 22/25.
Facts (checked 2026-12-22):
- Bell pepper: 0 SHU (NIST 'How do you measure the heat of a pepper?'; U Minnesota Duluth chili page).
- Jalapeno: 2,000-8,000 SHU (NPR 2023; NIST); 2,500-8,000 (UMN); 2,500-10,000 (Penn State Extension).
  Said 'about 5,000', inside every range.
- Habanero: 100,000-350,000 SHU (UMN; Penn State Extension). Said 'up to 350,000'.
- Pepper X: Guinness World Records' hottest chili (Oct 2023), 'average of 2.693 million' SHU (NPR 2023);
  NIST lists '3.2 million'. Said 'over two and a half million', true for both.
- Pure capsaicin: '16,000,000 Scoville units' (U of Bristol Molecule of the Month); 15,000,000-16,000,000 (UMN).
- Scoville = how many times the extract must be diluted in sugar water before tasters stop feeling it (NIST).
- Spicy is not a taste: 'Our bodies detect spice using a completely different system than the one for taste'
  (Popular Science); spicy foods 'excite the receptors in the skin that normally respond to heat', pain fibres
  (Scientific American, Barry Green); capsaicin activates TRPV1, a receptor on pain-sensing nerves that detects heat
  (UC Davis Health, 2026). 'The body is fooled' (Paul Rozin via Popular Science) -> 'FAKE FIRE' label.
Not used: Carolina Reaper numbers (1.64M avg NPR vs 1.5-2.5M PSU, not needed), TRPV1 temperature threshold
(JHU only), milk vs water remedies (not checked), resiniferatoxin."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Which pepper is the spiciest in the whole world?", cap="Which PEPPER is the SPICIEST in the world?!", gap=0.2),
    dict(who=N, text="A bell pepper scores zero heat units.", cap="A BELL PEPPER scores ZERO heat units.", gap=0.12),
    dict(who=N, text="A jalapeno? About five thousand.", cap="A JALAPEÑO? About 5,000!", gap=0.12),
    dict(who=N, text="A habanero? Up to three hundred fifty thousand!", cap="A HABANERO? Up to 350,000!", gap=0.12),
    dict(who=N, text="But the world record, Pepper X, scores over two and a half million!",
         cap="But the WORLD RECORD, Pepper X, scores over 2.5 MILLION!", gap=0.12),
    dict(who=N, text="And pure capsaicin, the spicy stuff itself? Sixteen million!",
         cap="And PURE CAPSAICIN, the spicy stuff itself? 16 MILLION!", gap=0.12),
    dict(who=K_, text="So why does spicy feel like fire?", cap="So why does SPICY feel like FIRE?!", gap=0.12),
    dict(who=N, text="Because spicy isn't a taste. It sets off the sensors that warn you about heat!",
         cap="Because SPICY isn't a TASTE. It sets off your HEAT alarm sensors!", gap=0.15),
    dict(who=K_, text="Team mild, or team wild?", cap="Team MILD, or Team WILD?!", gap=1.9),
]
META = dict(
    id='ep82_spiciest_pepper', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Pepper Is the SPICIEST in the World? \U0001F300 #Swirlverse",
    description=("Which pepper is the spiciest in the world? \U0001F336\ufe0f\U0001F525 Let's climb the Scoville scale:\n"
                 "• Bell pepper: 0 heat units\n"
                 "• Jalapeño: about 2,000 to 8,000\n"
                 "• Habanero: about 100,000 to 350,000\n"
                 "• Pepper X (Guinness World Records' hottest pepper since 2023): over 2.5 million\n"
                 "• Pure capsaicin, the spicy chemical itself: about 16 million!\n"
                 "Plot twist: spicy isn't a taste. Capsaicin sets off the nerve sensors that normally warn you about heat, "
                 "so your mouth feels like it's burning when it isn't.\n"
                 "Team mild or team wild? \U0001F447 Send this to your spice-loving friend!\n\n"
                 "Sources: NIST, NPR, Penn State Extension, University of Bristol, University of Minnesota Duluth, "
                 "Scientific American, Popular Science, UC Davis Health.\n\n"
                 "#shorts #science #food #funfacts #spicy #swirlverse"),
    tags=['spiciest pepper in the world', 'hottest pepper in the world', 'pepper x', 'scoville scale',
          'why is spicy food hot', 'is spicy a taste', 'capsaicin', 'habanero', 'jalapeno',
          'food science', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="which pepper is the spiciest / Scoville ladder (bell 0 - NIST, UMN; jalapeno ~2,000-8,000 - NPR, NIST, UMN, PSU; habanero 100,000-350,000 - UMN, PSU; Pepper X Guinness 2023 2.693M avg - NPR, 3.2M - NIST; pure capsaicin 16M - U Bristol, UMN; spicy is not a taste, capsaicin trips heat/pain receptors (TRPV1) - Popular Science, Scientific American, UC Davis Health)",
    category='food / spice chemistry + senses',
    hook="K.punch '2.5 MILLION?!' / 'THE HOTTEST PEPPER' + wrinkly Pepper X with flames + nearly-full spice meter at frame 0 -> lineup of 4 peppers + a vial with '?' -> ONE LOG SPICE METER: bell 0 -> jalapeno 5,000 (cheeks pink) -> habanero 350,000 (steam) -> Pepper X 2.5M (Kiko: NOPE) -> capsaicin 16M bursts the meter -> Kiko fire breath -> tongue sensors ring HEAT ALARM, 'FAKE FIRE' -> punch frame with TEAM MILD / TEAM WILD chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ORANGE, GREEN = '#ffd43b', '#ff3d4f', '#ff8a1f', '#3fb950'
T_RUNG = [0.0, 0.0, 0.0, 0.0]
T_CAPS = [0.0]
T_REV = [0.0, 0.0, 0.0, 0.0]
# name, shu value, final label, kind, kiko heat
RUNGS = [('BELL PEPPER', 0, '0', 'bell', 0.0), ('JALAPEÑO', 5000, '~5,000', 'jal', 0.35),
         ('HABANERO', 350000, 'UP TO 350,000', 'hab', 0.75), ('PEPPER X', 2.6e6, '2.5 MILLION+', 'px', 0.85)]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def rotp(pts, x, y, rot):
    cr, sr = math.cos(rot), math.sin(rot)
    return [(x + (px - x)*cr - (py - y)*sr, y + (px - x)*sr + (py - y)*cr) for px, py in pts]

PEP = dict(bell=('#3fb950', '#2a8a3a'), jal=('#2f8f3a', '#1f6a2a'), hab=('#ff8a1f', '#d9620c'), px=('#c8d93a', '#93a622'))
def pepper(T, kind, x, y, L, rot=0.0, glow=0.0):
    """pepper hanging from its stem at the top; (x, y) = body centre, L = body length"""
    col, sh = PEP[kind]
    if kind == 'bell':
        R = L*0.48
        pts = [(x + R*(1 + 0.07*math.cos(4*a))*math.cos(a)*0.95, y + R*(1 + 0.07*math.cos(4*a))*math.sin(a)*1.05) for a in np.linspace(0, 2*math.pi, 60, endpoint=False)]
        top = (x, y - R*1.05)
    else:
        prof = dict(jal=lambda v: 0.17*math.sin(math.pi*(0.12 + 0.88*v))**0.6,
                    hab=lambda v: 0.32*math.sin(math.pi*v)**0.55*(1.15 - 0.45*v)*(1 + 0.05*math.sin(v*14)),
                    px=lambda v: 0.2*math.sin(math.pi*v)**0.6*(1 + 0.2*math.sin(v*26))*(1.1 - 0.5*v))[kind]
        bend = dict(jal=0.16, hab=0.04, px=0.28)[kind]
        n = 30; Ls = L if kind != 'hab' else L*0.85
        cxy = [(x + bend*L*math.sin(v*math.pi*0.9)**2, y - Ls/2 + Ls*v) for v in np.linspace(0, 1, n)]
        left, right = [], []
        for i, v in enumerate(np.linspace(0, 1, n)):
            w = L*prof(v)
            left.append((cxy[i][0] - w, cxy[i][1])); right.append((cxy[i][0] + w, cxy[i][1]))
        pts = left + right[::-1]
        top = cxy[0]
    pts = rotp(pts, x, y, rot)
    if glow > 0.01:
        for k in range(3):
            T.shape(ellipse_pts(x, y, L*(0.62 + 0.12*k), L*(0.62 + 0.12*k), 40), RED, line=False, alpha=0.12*glow)
    T.shape(pts, col, shadow=sh, shade_dir=(1, 0.3), shade_w=0.3, lw=max(6, L/40))
    tx, ty = rotp([top], x, y, rot)[0]
    hl = rotp([(x - L*0.12, y - L*0.12)], x, y, rot)[0]
    T.dot(hl[0], hl[1], L*0.05, '#ffffff')
    s1 = rotp([(top[0], top[1] + 6), (top[0] + L*0.05, top[1] - L*0.12), (top[0] + L*0.14, top[1] - L*0.2)], x, y, rot)
    T.stroke(s1, lw=max(10, L/16), col='#2f6b2a')
    T.shape(ellipse_pts(tx, ty + 4, L*0.13, L*0.05, 20), '#3d8a35', lw=max(5, L/50))

def flame(T, x, y, h, w, t, seed=0):
    """upward flame (base at x, y)"""
    for (k, col) in ((1.0, ORANGE), (0.62, GOLD_)):
        pts = []
        for i in range(25):
            a = i/24
            ww = w*k*math.sin(math.pi*a)**0.8*(1 - a*0.5)
            yy = y - h*k*a
            pts.append((x - ww + 6*math.sin(t*14 + a*8 + seed), yy))
        for i in range(24, -1, -1):
            a = i/24
            ww = w*k*math.sin(math.pi*a)**0.8*(1 - a*0.5)
            pts.append((x + ww + 6*math.sin(t*13 + a*7 + seed), y - h*k*a))
        pts.append((x + 8*math.sin(t*20 + seed), y - h*k*1.25))
        T.shape(pts, col, lw=6 if k == 1 else 4, line=(k == 1))

def fire_breath(T, x, y, L, t, k=1.0):
    """sideways flame out of a mouth at (x, y), pointing left"""
    if k <= 0.01: return
    tq_ = math.floor(t*12)/12
    for (q, col) in ((1.0, RED), (0.78, ORANGE), (0.5, GOLD_)):
        pts = []
        n = 16
        for i in range(n + 1):
            a = i/n
            ww = L*0.26*q*(a**0.5)*(1 - 0.35*a)
            jag = (1.0 if i % 2 else 0.55) + 0.15*math.sin(tq_*17 + i*3)
            pts.append((x - L*k*q*a, y - ww*jag))
        pts.append((x - L*k*q*1.12, y + 10*math.sin(tq_*9)))
        for i in range(n, -1, -1):
            a = i/n
            ww = L*0.26*q*(a**0.5)*(1 - 0.35*a)
            jag = (1.0 if i % 2 == 0 else 0.55) + 0.15*math.sin(tq_*13 + i*5)
            pts.append((x - L*k*q*a, y + ww*jag))
        T.shape(pts, col, lw=6 if q == 1 else 4, line=(q == 1))

def steam(T, x, y, s, t, k):
    if k <= 0.01: return
    for j in range(3):
        ph = (t*1.2 + j/3) % 1
        r = (18 + 28*ph)*s*2
        T.shape(ellipse_pts(x + 20*math.sin(ph*6 + j)*s*2, y - ph*170*s*2, r, r*0.85, 18), '#ffffff', line=False, alpha=0.75*(1 - ph)*k)

def heat_face(K, T, t, x, y, s, h, P, face=1):
    """draw Kiko, then his heat: red cheeks, steam out of both ears, a little shake"""
    jit = jitter(t, 7*h) if h > 0.5 else 0
    K.kiko(T, t, **dict(P, x=x, y=y, s=s, jit=jit, face=face))
    hy = y - 520*s
    if h > 0.01:
        for cx in (-85, 85):
            T.shape(ellipse_pts(x + jit + cx*s, hy + 70*s, 44*s, 30*s, 24), RED, line=False, alpha=min(0.85, 0.95*h))
    if h > 0.45:
        for ex in (-150, 150):
            steam(T, x + jit + ex*s, hy - 10*s, s, t + (0.5 if ex > 0 else 0), (h - 0.45)/0.4)

def lvl(shu): return 0.0 if shu <= 1 else clamp(math.log10(shu)/7.0, 0, 1.08)

def spice_meter(c, x, y0, y1, level, t=0.0, burst_k=0.0):
    """vertical log meter: y0 = bottom (0 SHU), y1 = top (10 M). level 0..1.08"""
    w = 84
    c.save()
    c.new_path(); c.rectangle(x - w/2 - 10, y1 - 30, w + 20, y0 - y1 + 60)
    c.set_source_rgba(0.08, 0.05, 0.14, 0.88); c.fill()
    c.arc(x, y0 + 40, 70, 0, 2*math.pi); c.set_source_rgba(0.08, 0.05, 0.14, 0.88); c.fill()
    # fill
    yl = y0 - (y0 - y1)*min(level, 1.0)
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *hexc('#5cc85a')[:3]); g.add_color_stop_rgb(0.5, *hexc(GOLD_)[:3]); g.add_color_stop_rgb(1, *hexc(RED)[:3])
    c.rectangle(x - w/2 + 8, yl, w - 16, y0 - yl + 10); c.set_source(g); c.fill()
    c.arc(x, y0 + 40, 54, 0, 2*math.pi); c.set_source_rgb(*hexc('#5cc85a' if level < 0.4 else (GOLD_ if level < 0.75 else RED))[:3]); c.fill()
    c.set_line_width(8); c.set_source_rgb(1, 1, 1)
    c.rectangle(x - w/2, y1 - 20, w, y0 - y1 + 40); c.stroke()
    c.restore()
    for i, txt in enumerate(['0', '1K', '10K', '100K', '1M', '10M']):
        lv = [0, 3, 4, 5, 6, 7][i]/7.0
        yy = y0 - (y0 - y1)*lv
        c.move_to(x + w/2, yy); c.line_to(x + w/2 + 22, yy); c.set_line_width(6); c.set_source_rgb(1, 1, 1); c.stroke()
        label(c, txt, x + w/2 + 80, yy + 18, 50, '#ffffff', 0, 1.0)
    if burst_k > 0.01:   # the cap blows off the top
        for i in range(12):
            a = -math.pi/2 + (i - 5.5)*0.1
            r0, r1 = 40, 40 + 150*burst_k
            c.move_to(x + r0*math.cos(a), y1 - 30 + r0*math.sin(a)); c.line_to(x + r1*math.cos(a), y1 - 30 + r1*math.sin(a))
            c.set_line_width(14); c.set_source_rgba(*hexc(GOLD_ if i % 2 else RED)[:3], 1.0); c.stroke()

def roll(a, b, u):
    return a + (b - a)*ease(u)

def fmt(v):
    if v >= 1e6: return '{:.1f} MILLION'.format(v/1e6)
    return '{:,}'.format(int(round(v)))

def vial(T, x, y, s, t, glow=1.0):
    for k in range(3):
        T.shape(ellipse_pts(x, y, 210*s + 40*k, 260*s + 40*k, 40), ORANGE, line=False, alpha=0.12*glow)
    T.shape([(x - 90*s, y - 200*s), (x + 90*s, y - 200*s), (x + 90*s, y + 200*s), (x - 90*s, y + 200*s)], '#e8f6ff', shadow='#b8d8ec', lw=8, alpha=0.9)
    rng = np.random.default_rng(3)
    for j in range(26):
        cx = x + rng.uniform(-70, 70)*s; cy = y + rng.uniform(20, 185)*s
        T.shape(ellipse_pts(cx, cy, 15*s, 11*s, 10), ORANGE, lw=4)
    T.shape([(x - 105*s, y - 250*s), (x + 105*s, y - 250*s), (x + 105*s, y - 195*s), (x - 105*s, y - 195*s)], '#2b2735', lw=6)

def tongue(T, x, y, w, h):
    pts = [(x - w/2, y - h + h*a) for a in np.linspace(0, 1, 10)]
    pts += [(x + (w/2)*math.cos(a), y + h*0.45*math.sin(a)) for a in np.linspace(math.pi, 0, 30)]
    pts += [(x + w/2, y - h*a) for a in np.linspace(0, 1, 10)]
    T.shape([(px, py) for px, py in pts], '#ff8fa8', shadow='#e06a86', shade_dir=(1, 0.2), shade_w=0.25, lw=10)
    T.stroke([(x, y - h*0.95), (x, y + h*0.3)], lw=6, col='#e06a86')

# ------------------------------------------------------------------ shots
def item(T, i, x, y, t, s=1.0):
    if i < 4: pepper(T, RUNGS[i][3], x, y, 150*s, rot=0.15*math.sin(t*2 + i))
    else: vial(T, x, y, 0.5*s, t, glow=0.0)

def sh_lineup(K, T, t, u):
    c = T.c
    grad(c, '#3a1f5a', '#a33b5a')
    T.cx, T.cy, T.z = 540, 960, 1.04 - 0.04*ease(u/2)
    for i in range(5):
        x = 120 + i*210; y = 900 + 16*math.sin(t*3 + i)
        k = back((u + 0.2 - 0.12*i)/0.25, 1.6)
        if k <= 0.01: continue
        item(T, i, x, y, t, 0.9*k)
        label(c, '?', x, 1110, 90, GOLD_, 0, k)
    K.kiko(T, t, **pose('confused', 'shrug', x=540, y=1660, s=0.45, look=(0, -0.7)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'SPICIEST?', 540, 320, 150, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def rung_at(t):
    return max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])

def sh_ladder(K, T, t, u):
    i = rung_at(t)
    c = T.c
    bgs = [('#bfe8c8', '#7cc48c'), ('#d8f0a0', '#e0a040'), ('#ffb347', '#d0402a'), ('#7a1a2a', '#2a0a18')]
    grad(c, *bgs[i])
    tt = t - T_RUNG[i]
    T.cx, T.cy, T.z = 560, 960, 1.0 + 0.04*min(tt, 3)/3
    kind, h = RUNGS[i][3], RUNGS[i][4]
    hprev = RUNGS[i - 1][4] if i else 0.0
    hh = roll(hprev, h, (tt - 0.3)/0.8)
    k = 0.55 + 0.45*back((tt + 0.02)/0.3, 1.6)
    pepper(T, kind, 520, 900 + 12*math.sin(t*2.5), 380*k, rot=0.12*math.sin(t*1.7), glow=1.0 if i == 3 else 0.0)
    if i == 3:
        heat_face(K, T, t, 860, 1640, 0.52, hh, pose('shock', 'hands_head', look=(-0.8, -0.5), o=0.8), face=1)
        label(c, 'NOPE!', 860, 1180, 90, '#ffffff', 0.08, back((tt - 0.8)/0.25, 1.7))
    else:
        P = pose('happy', 'point', look=(-0.8, -0.5)) if i == 0 else (pose('worried', 'point', look=(-0.8, -0.5), o=0.5) if i == 1 else pose('shock', 'hands_head', look=(-0.8, -0.5), o=0.8))
        heat_face(K, T, t, 860, 1640, 0.52, hh, P)
    T.cx, T.cy, T.z = 540, 960, 1.0
    prev = RUNGS[i - 1][1] if i else 0
    tr = t - T_REV[i]
    lv = roll(lvl(prev), lvl(RUNGS[i][1]), tr/0.7)
    spice_meter(c, 110, 1430, 560, lv, t)
    if tr > 0.7:
        txt = RUNGS[i][2]
    else:
        v = 10**(lv*7) if lv > 0.01 else 0
        txt = fmt(v)
    label(c, txt, 590, 400, 120 if len(txt) < 10 else 1150/len(txt), GOLD_ if i < 3 else RED, -0.02, 1.0)
    label(c, 'HEAT UNITS', 590, 490, 56, '#ffffff', 0, 1.0)
    label(c, RUNGS[i][0], 590, 200, 96, '#ffffff', -0.02, 0.6 + 0.4*back((tt - 0.05)/0.25, 1.7))

def sh_caps(K, T, t, u):
    c = T.c
    grad(c, '#2a0a18', '#0a0510')
    tt = t - T_CAPS[0]
    sh = 10*math.sin(tt*45)*math.exp(-max(0, tt - 1.0)*3) if tt > 1.0 else 0
    T.cx, T.cy, T.z = 560 + sh, 960, 1.0 + 0.04*u
    vial(T, 560, 940, 1.0 + 0.04*math.sin(t*5), t)
    heat_face(K, T, t, 880, 1660, 0.45, 0.6, pose('shock', 'hands_head', look=(-0.8, -0.6), o=0.8))
    T.cx, T.cy, T.z = 540, 960, 1.0
    lv = roll(lvl(2.6e6), 1.06, (tt - 0.3)/0.7)
    spice_meter(c, 110, 1430, 560, lv, t, burst_k=back((tt - 1.0)/0.3, 1.5) if tt > 1.0 else 0)
    label(c, '16 MILLION!' if tt > 1.0 else ('2.5 MILLION+' if tt < 0.3 else fmt(min(16e6, 10**(lv*7)))), 590, 400, 120, RED if tt > 1.0 else GOLD_, -0.02, 1.0)
    label(c, 'HEAT UNITS', 590, 490, 56, '#ffffff', 0, 1.0)
    label(c, 'PURE CAPSAICIN', 590, 200, 90, '#ffffff', -0.02, 1.0)

def sh_fire(K, T, t, u):
    c = T.c
    grad(c, '#ff7a3a', '#7a1a2a')
    T.cx, T.cy, T.z = 540, 960, 1.0
    for i in range(16):
        a = i*math.pi/8 + u*0.3
        c.move_to(540, 1100); c.line_to(540 + 1600*math.cos(a), 1100 + 1600*math.sin(a)); c.line_to(540 + 1600*math.cos(a + 0.1), 1100 + 1600*math.sin(a + 0.1)); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.07); c.fill()
    x, y, s = 700, 1820, 0.85
    heat_face(K, T, t, x, y, s, 1.0, pose('shock', 'arms_up', look=(-0.6, -0.3), o=1.0))
    mx, my = x + 5*s, y - 420*s
    fire_breath(T, mx - 30*s, my, 620, t, back(u/0.25, 1.3))
    label(c, 'FIRE?!', 540, 330, 190, GOLD_, -0.04, back((u + 0.05)/0.25, 1.6))

def sh_why(K, T, t, u):
    c = T.c
    grad(c, '#2a1f4a', '#140c2a')
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*u
    tongue(T, 540, 1250, 820, 520)
    rng = np.random.default_rng(4)
    sens = [(300 + 120*j + (40 if r % 2 else 0), 860 + 150*r) for r in range(3) for j in range(4)]
    for n, (sx, sy) in enumerate(sens):
        t_hit = 0.5 + 0.12*n
        hit = u > t_hit + 0.5
        dx = sx + 20*math.sin(n)
        # capsaicin molecule falling onto the sensor
        fy = sy - 420 + 420*ease((u - t_hit)/0.5)
        if u > t_hit - 0.3 and not hit:
            T.shape(ellipse_pts(dx, fy - 40, 16, 12, 12), ORANGE, lw=4)
        T.stroke([(sx, sy + 70), (sx, sy + 10)], lw=8, col='#7a3a8a')
        T.shape(ellipse_pts(sx, sy, 34, 34, 20), RED if hit else '#c9b6ff', lw=6)
        if hit:
            flame(T, sx, sy - 34, 80, 26, t, seed=n)
            T.shape(ellipse_pts(sx, sy, 50, 50, 20), RED, line=False, alpha=0.25 + 0.15*math.sin(t*14 + n))
    # alarm bell
    bk = back((u - 1.4)/0.3, 1.7)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'HEAT ALARM!', 540, 320, 140, RED, -0.03 + 0.02*math.sin(t*20), bk)
    label(c, 'NOT A TASTE', 540, 470, 86, '#ffffff', 0.02, back((u - 0.1)/0.25, 1.6))
    label(c, 'YOUR TONGUE', 540, 1500, 56, '#ffffff', 0, 1.0)
    label(c, 'FAKE FIRE!', 540, 1640, 110, GOLD_, 0.03, back((u - 2.2)/0.25, 1.7))

PUNCH_BG = ('#ff7a3a', '#3a0a18')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    flame(T, 610, 1150, 470, 240, 0.4, seed=2)
    pepper(T, 'px', 540, 860, 420, rot=0.15, glow=1.0)
    spice_meter(T.c, 110, 1300, 720, 0.93, 0.0)

def punch_kiko_heat(K, T, t):
    # red cheeks + steam on the big punch Kiko (x=760, y=1900, s=1.0)
    hy = 1900 - 520
    for cx in (-85, 85):
        T.shape(ellipse_pts(760 + cx, hy + 70, 44, 30, 24), RED, line=False, alpha=0.8)

def shots(K):
    P = dict(sub='THE HOTTEST PEPPER', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    for j in range(4): T_RUNG[j] = K.S(j + 1); T_REV[j] = K.S(j + 1)
    T_REV[3] = K.at(4, 0.55) - 0.7
    T_CAPS[0] = K.at(5, 0.74) - 1.0
    K.punch(0.0, '2.5 MILLION?!', **P)
    t0, f0 = K.edl[-1]
    def punch0(T, t, f0=f0): f0(T, t); punch_kiko_heat(K, T, t)
    K.edl[-1] = (t0, punch0)
    K.custom(K.S(0) + 1.0, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_ladder, sfx='swoop')
    K.custom(K.L(5), sh_caps, sfx='whistle_down')
    K.custom(K.L(6), sh_fire, sfx='swoop')
    K.custom(K.L(7), sh_why, sfx='swoop')
    K.sfx += [(T_RUNG[0] + 0.5, 'chime', 0.22), (T_RUNG[1] + 0.5, 'chime4', 0.24), (T_RUNG[2] + 0.5, 'chime4', 0.26),
              (T_REV[3] + 0.7, 'pop2', 0.28), (T_CAPS[0] + 1.0, 'pop2', 0.3), (K.at(7, 0.35), 'pop', 0.2)]
    K.sfx += [(K.S(0) + 1.0 + 0.12*j, 'pop', 0.16) for j in range(5)]
    EXTRA_SFX[:] = [(T_CAPS[0] + 0.95, S.impact(1.4), 0.2), (K.L(6) + 0.05, S.whoosh(0.8, 200, 3000, 4), 0.18)]
    t_end = K.L(8); K.punch(t_end, '2.5 MILLION?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))); punch_kiko_heat(K, T, t)
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 270, 1455, 'TEAM MILD!', '#3fb950', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 270, 1590, 'TEAM WILD!', '#ff3d4f', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff7a3a', '#3a0a18', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    flame(T, 450, 1330, 500, 260, 0.4, seed=2)
    pepper(T, 'px', 380, 1060, 470, rot=0.15, glow=1.0)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=2080, s=0.85))
    for cx in (-85, 85):
        T.shape(ellipse_pts(820 + cx*0.85, 2080 - 520*0.85 + 70*0.85, 38, 26, 24), RED, line=False, alpha=0.8)
    big_text(c, '2.5 MILLION', 540, 240, 190, max_w=1000)
    big_text(c, 'SPICY?!', 540, 450, 210, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 780, 760, 170, 'WORLD RECORD', '#ff3d4f', 0.08)
