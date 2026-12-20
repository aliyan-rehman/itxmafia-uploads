# SPINE: the Moon rises looking HUGE behind the rooftops, but Kiko's fingernail covers it low and high alike,
# so the giant size is made in his brain (upside down it shrinks) - test it on the closest full Moon in years.
"""EP76 - Why Does the Moon Look HUGE When It Rises? (Short, FORMATS.md WHY / MIND HACK, space + perception)
Mandatory K.punch frame 0 ('HUGE MOON?!' / 'FITS UNDER A NAIL!' + giant horizon Moon + fingertip) and a seamless loop.
Topic family: SPACE / PERCEPTION (first Moon-illusion topic). Today's other Shorts: seasonal lag (seasons / climate) and
teeth chatter (human body). Timely: the closest full Moon since 2018 rises Wed 23 Dec 2026 (8:28 p.m. EST).
Experiment (one variable): VIEWER TRY-IT. The video hands the viewer a 2-second test they can do tonight (fingernail at
arm's length) and a date to do it on, as the share trigger. Compare likes/views and comments with the demo-only Shorts.
Gate score: curiosity 4, relatable 5, visual 5, fact certainty 4, freshness 4 = 22/25.
Facts (checked 2026-12-20):
- 'The Moon's seeming bigness is an actual illusion'; 'Photographs prove that the Moon is the same width near the horizon
  as when it's high in the sky' (NASA Science, 'The Moon Illusion: Why Does the Moon Look So Big Sometimes?', upd. 2025).
- Fingernail test: 'Hold up your outstretched index finger next to the Moon... your fingernail and the Moon are about the
  same size' (NASA). Between-the-legs test: 'the Moon will be nowhere near as big as it had seemed' (NASA).
- Cause: 'we don't really know' (NASA); 'we don't fully understand how it works' (AAS's Susanna Kohler via Live Science).
  Leading idea: terrain/foreground objects make the horizon Moon seem farther away, so the brain scales it up
  (Live Science, Emmert's law / 1962 Science study; NASA mentions depth cues and the Ponzo illusion). We say 'one idea'.
- Dec 2026 full Moon: 8:28 p.m. EST Dec 23 (01:28 UTC Dec 24), a supermoon ~356,740 km / 221,667 mi away (Space.com;
  Farmers' Almanac); 'closest full moon since 2018' (AccuWeather; Farmers' Almanac; NatGeo 'biggest supermoon of 2026').
Moon pixel size is kept the SAME in every 'real' shot (r=150); only the upside-down shot draws it smaller, labelled LOOKS."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why does the Moon look so huge when it rises?", cap="Why does the Moon look so HUGE when it rises?!", gap=0.2),
    dict(who=N, text="Try this. Stretch out your arm and cover it with your fingernail.",
         cap="Try this. Stretch out your arm and cover it with your FINGERNAIL.", gap=0.12),
    dict(who=K_, text="Wait. The giant Moon fits under my nail?", cap="Wait... the GIANT Moon fits under my NAIL?!", gap=0.15),
    dict(who=N, text="Later, high in the sky? Same nail. Same Moon.", cap="Later, HIGH in the sky? Same nail. SAME Moon.", gap=0.15),
    dict(who=N, text="Photos prove it never grows. Your brain makes it look bigger!",
         cap="Photos prove it never GROWS. Your BRAIN makes it look bigger!", gap=0.12),
    dict(who=N, text="One idea: next to houses and trees, it seems far away, so your brain blows it up. But nobody knows for sure!",
         cap="One idea: next to houses and trees, it seems FAR AWAY, so your brain BLOWS IT UP. But nobody knows for sure!", gap=0.12),
    dict(who=K_, text="And upside down, between my legs, it shrinks!", cap="And UPSIDE DOWN, between my legs... it SHRINKS!", gap=0.15),
    dict(who=N, text="Test it on December twenty third. The closest full Moon in years!",
         cap="Test it on DEC 23: the CLOSEST full Moon in years!", gap=0.12),
    dict(who=N, text="So, giant Moon, or tiny fingernail? Comment below!", cap="So... GIANT Moon or tiny FINGERNAIL? Comment below!", gap=1.0),
]
META = dict(
    id='ep76_moon_illusion', loop=True, follow=False, our_set='street', par_set='street', our_palette=OUR, par_palette=PAR,
    title="Why Does the Moon Look HUGE When It Rises? \U0001F300 #Swirlverse",
    description=("Why does the Moon look so huge when it rises? \U0001F315 It's the Moon illusion!\n"
                 "• Stretch out your arm: your fingernail covers the Moon, low on the horizon AND high in the sky\n"
                 "• Photos prove the Moon is the same width near the horizon as high up (NASA)\n"
                 "• One idea: next to houses and trees it seems far away, so your brain scales it up. Scientists still don't know for sure!\n"
                 "• Look at it upside down, between your legs, and it looks much smaller (NASA's tip)\n"
                 "Try it on Dec 23, 2026 (8:28 p.m. EST): the closest full Moon since 2018!\n"
                 "Giant Moon or tiny fingernail? Comment below! \U0001F447 A new mystery every day.\n\n"
                 "Sources: NASA Science, 'The Moon Illusion: Why Does the Moon Look So Big Sometimes?'; Live Science, 'Why does the moon look "
                 "larger when it's on the horizon?'; Space.com and Farmers' Almanac (Dec 2026 full Moon); AccuWeather (closest full Moon since 2018).\n\n"
                 "#shorts #science #moon #supermoon #moonillusion #swirlverse"),
    tags=['why does the moon look bigger', 'moon illusion', 'why is the moon so big', 'supermoon december 2026', 'cold moon 2026',
          'full moon', 'moon on the horizon', 'optical illusion', 'brain tricks', 'space facts', 'science facts', 'fun facts',
          'science shorts', 'swirlverse'],
    topic="why the moon looks huge when it rises / moon illusion (same width in photos, fingernail test, between-legs test, cause not settled - NASA Science; one Earth radius, Emmert's law, 'don't fully understand' - Live Science/AAS; Dec 23 2026 8:28 pm EST full moon 356,740 km - Space.com, Farmers' Almanac; closest full moon since 2018 - AccuWeather, Farmers' Almanac)",
    category='space / perception',
    hook="K.punch 'HUGE MOON?!' / 'FITS UNDER A NAIL!' + giant orange Moon behind rooftops + fingertip with nail beside it at frame 0 -> dusk street, Moon rising behind houses, Kiko points -> POV arm rises, nail slides over the Moon and covers it -> time-lapse: Moon climbs high, same nail covers it again -> two photos with SAME WIDTH brackets -> brain pumping the Moon bigger next to houses, NOBODY KNOWS FOR SURE stamp -> upside-down world between two legs, Moon LOOKS smaller -> DEC 23 calendar + closest full Moon -> punch frame rebuilt with GIANT MOON / TINY NAIL chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, ICE, PINK, MOONC = '#ffd43b', '#7fd8ff', '#ff4fa3', '#ffd9a0'
R0 = 150   # the Moon's 'real' on-screen radius in every measuring shot

def home(T, z=1.0): T.cx, T.cy, T.z = 540, 960, z

def grad(c, stops):
    g = cairo.LinearGradient(0, 0, 0, H)
    for i, s in enumerate(stops): g.add_color_stop_rgb(i/(len(stops) - 1), *hexc(s)[:3])
    c.set_source(g); c.paint()

def stars(T, t, n=22, seed=5, ymax=1100):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x, y = rng.uniform(30, 1050), rng.uniform(80, ymax)
        T.shape(star(x, y, 12, 5, 4, 0.3), '#ffffff', lw=0, line=False, alpha=0.5 + 0.4*math.sin(t*3 + i))

def moon(T, x, y, r, col=MOONC, glow=True):
    if glow: T.glow(x, y, r, '#fff2cf', rings=((1.5, 0.12), (1.25, 0.2)))
    T.shape(ellipse_pts(x, y, r, r, 56), col, shadow=mixc(col, '#c98a3a', 0.45), shade_dir=(1, 0.3), shade_w=0.18, lw=max(5, r*0.05))
    for (dx, dy, rr) in ((-0.35, -0.25, 0.2), (0.3, 0.1, 0.26), (-0.1, 0.45, 0.14), (0.42, -0.42, 0.1)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, rr*r, rr*r*0.9, 20), mixc(col, '#c98a3a', 0.3), lw=max(3, r*0.025))

def town(T, base=1300, col='#2b2350', roof='#3a2f66', lit='#ffe38a', trees=True):
    """rooftop + tree silhouettes along the horizon (base = ground line)"""
    for (x, w, h) in ((-40, 230, 260), (190, 200, 330), (390, 240, 230), (630, 210, 300), (840, 260, 250)):
        T.shape(rect(x, base - h, w, h + 700), col, lw=8)
        T.shape([(x - 20, base - h), (x + w/2, base - h - 120), (x + w + 20, base - h)], roof, lw=8)
        T.shape(rect(x + w*0.35, base - h + 60, w*0.3, 70), lit, lw=6)
    if trees:
        for (x, s) in ((160, 1.0), (600, 0.8), (1000, 1.1)):
            T.shape([(x - 70*s, base - 40), (x, base - 300*s), (x + 70*s, base - 40)], '#1f3a3a', lw=8)

def ghost(c, x, y, r, a):
    """dashed gold outline of the hidden Moon, drawn over the nail: it fits exactly"""
    if a <= 0.01: return
    c.save(); c.new_path(); c.arc(x, y, r, 0, 2*math.pi); c.set_dash([26, 18]); c.set_line_width(12)
    c.set_source_rgba(*hexc(GOLD_, a)); c.stroke(); c.restore()

def fingertip(T, x, y, nail_w, ang=0.0, s=1.0):
    """POV index finger from below; (x, y) = centre of the nail, nail_w = nail width; ang tilts the finger."""
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda px, py: (x + px*ca - py*sa, y + px*sa + py*ca)
    fw = nail_w*1.45
    L = 1400
    body = [R(-fw/2, L), R(-fw/2, 0)] + [R(*p) for p in ellipse_pts(0, 0, fw/2, fw*0.62, 24, math.pi, 2*math.pi)] + [R(fw/2, 0), R(fw/2, L)]
    T.shape(body, '#f2b48a', shadow='#d98f66', shade_dir=(1, 0), shade_w=0.25, lw=10)
    T.shape([R(*p) for p in ellipse_pts(0, nail_w*0.15, nail_w/2, nail_w*0.62, 30)], '#ffd9d0', shadow='#f0b3a8', shade_dir=(1, 0.2), shade_w=0.2, lw=7)
    T.stroke([R(-nail_w*0.3, nail_w*0.62), R(nail_w*0.3, nail_w*0.62)], lw=5, col='#d98f66')
    for k in (1.2, 1.4):
        T.stroke([R(-fw*0.3, nail_w*k + 160), R(fw*0.3, nail_w*k + 160)], lw=6, col='#d98f66')

# ------------------------------------------------------------------ shots
def dusk(c): grad(c, ('#1c1f5c', '#5a3f8f', '#ff9f7a'))

def sh_rise(K, T, t, u):
    home(T, 1.0 + 0.025*u); c = T.c; dusk(c); stars(T, t, 14, 2, 600)
    my = 1080 - 220*ease(u/2.6)
    moon(T, 600, my, 290, '#ffc98a')
    town(T)
    K.kiko(T, t, **pose('shock', 'point', x=300, y=1760, s=0.72, face=-1, look=(0.5, -0.7)))
    if u > 0.9: label(c, 'SO HUGE?!', 540, 330, 130, GOLD_, -0.03, back((u - 0.9)/0.25, 1.7))

def sh_nail(K, T, t, u):
    home(T); c = T.c; dusk(c); stars(T, t, 14, 2, 600)
    moon(T, 540, 900, R0, '#ffc98a')
    town(T)
    v = t - K.S(1)
    k = ease((v - 1.0)/1.6)                                    # finger rises and covers the Moon
    NW = 2*R0 + 30; fy = 2300 - (2300 - (900 - 0.15*NW))*k
    fingertip(T, 540 + 60*(1 - k), fy, NW, -0.05*(1 - k))
    ghost(c, 540, 900, R0, ease((v - 2.7)/0.4))
    if 1.0 < v and t < K.S(2) + 0.3: label(c, 'ARM STRETCHED OUT', 540, 250, 76, '#ffffff', 0, back((v - 1.0)/0.25, 1.6))
    if t > K.S(2) + 0.4:
        q = back((t - K.S(2) - 0.4)/0.25, 1.8)
        label(c, 'FITS UNDER', 540, 260, 120, '#ffffff', -0.03, q)
        label(c, 'A NAIL!', 540, 400, 150, GOLD_, 0.03, q)

def sh_high(K, T, t, u):
    home(T); c = T.c
    a = ease(u/1.4)
    grad(c, (mixc('#1c1f5c', '#0b0e2e', a), mixc('#5a3f8f', '#1c1f5c', a), mixc('#ff9f7a', '#3a3f8f', a)))
    stars(T, t, 26, 4, 1100)
    mx, my = 540 + 120*(1 - a), 1150 - 550*a                   # the Moon climbs, same size
    moon(T, mx, my, R0, mixc('#ffc98a', '#fff6e0', a))
    town(T, 1500)
    if u > 1.5:
        k = ease((u - 1.5)/0.6)
        NW = 2*R0 + 30; fingertip(T, mx, 2300 - (2300 - (my - 0.15*NW))*k, NW)
        ghost(c, mx, my, R0, ease((u - 2.2)/0.3))
    v3 = t - K.at(3, 0.55)
    if v3 > 0:
        label(c, 'SAME NAIL', 540, 1180, 100, '#ffffff', -0.03, back(v3/0.22, 1.6))
        label(c, 'SAME MOON!', 540, 1320, 110, GOLD_, 0.03, back((v3 - 0.25)/0.22, 1.6))

def photo(T, x, y, w, h, low, t):
    c = T.c
    T.shape(rect(x - w/2 - 26, y - h/2 - 26, w + 52, h + 120), '#ffffff', shadow='#d9dee8', lw=9)
    c.save(); c.rectangle(x - w/2, y - h/2, w, h); c.clip()
    g = cairo.LinearGradient(0, y - h/2, 0, y + h/2)
    for i, s in enumerate(('#1c1f5c', '#5a3f8f', '#ff9f7a') if low else ('#0b0e2e', '#1c1f5c', '#2f3a7a')): g.add_color_stop_rgb(i/2, *hexc(s)[:3])
    c.set_source(g); c.paint()
    my = y + h*0.12 if low else y - h*0.1
    moon(T, x, my, 95, '#ffc98a' if low else '#fff6e0', glow=False)
    if low:
        c.save(); c.translate(x - 540*0.42, y + h/2 - 1300*0.42); c.scale(0.42, 0.42)
        T2 = Toon(c, t); T2.cx, T2.cy, T2.z = 540, 960, 1.0; town(T2, 1300, trees=False); c.restore()
    c.restore()
    T.shape(rect(x - w/2, y - h/2, w, h), '#000000', lw=8, alpha=0.0)
    return my

def sh_photos(K, T, t, u):
    home(T); c = T.c; board(T, t)
    pw, ph = 420, 560
    for i, (x, low) in enumerate(((290, True), (790, False))):
        my = photo(T, x, 900, pw, ph, low, t)
        k = ease((u - 0.8 - 0.3*i)/0.4)
        if k > 0:                                             # width bracket
            yb = 900 + ph/2 + 50
            T.stroke([(x - 95, yb), (x - 95 + 190*k, yb)], lw=12, col=GOLD_)
            T.stroke([(x - 95, yb - 22), (x - 95, yb + 22)], lw=10, col=GOLD_)
            if k >= 1: T.stroke([(x + 95, yb - 22), (x + 95, yb + 22)], lw=10, col=GOLD_)
            T.stroke([(x - 95, my), (x - 95, yb)], lw=4, col=GOLD_, alpha=0.6); T.stroke([(x + 95, my), (x + 95, yb)], lw=4, col=GOLD_, alpha=0.6)
    label(c, 'LOW', 290, 1340, 70, '#ffffff', 0, back((u + 0.02)/0.22, 1.5))
    label(c, 'HIGH', 790, 1340, 70, '#ffffff', 0, back((u - 0.1)/0.22, 1.5))
    label(c, 'PHOTOS:', 540, 330, 110, '#ffffff', -0.02, back((u + 0.02)/0.22, 1.6))
    if u > 1.6: label(c, 'SAME WIDTH!', 540, 470, 130, GOLD_, 0.03, back((u - 1.6)/0.25, 1.8))

def brain(T, x, y, s):
    T.shape(ellipse_pts(x, y, 330*s, 250*s, 56), '#ff9fc4', shadow='#e07aa3', shade_dir=(1, 0.4), shade_w=0.22, lw=10)
    for k in range(-2, 3):
        T.stroke([(x + k*110*s + 30*s*math.sin(j*1.3 + k), y - 190*s + j*55*s) for j in range(7)], lw=7, col='#c95f8a')
    T.stroke([(x - 300*s, y), (x + 300*s, y - 20*s)], lw=7, col='#c95f8a')

def sh_brain(K, T, t, u):
    home(T); c = T.c; dusk(c); stars(T, t, 14, 2, 600)
    v5 = t - K.S(5)
    grow = ease((v5 - 1.6)/2.2)                               # the brain blows it up (perception)
    pulse = 0.03*math.sin(t*9)*grow
    moon(T, 560, 1080, R0*(1 + 1.0*grow + pulse), '#ffc98a')
    town(T, 1450)
    brain(T, 540, 560, 0.62)
    # pump hose from the brain to the Moon
    T.stroke([(640, 700), (760, 820), (700, 960)], lw=16, col='#c95f8a')
    if v5 < 0.2:
        label(c, 'YOUR BRAIN', 540, 230, 110, PINK, -0.02, back((u + 0.02)/0.22, 1.6))
    if v5 > 1.0:
        T.stroke([(220, 1330), (220, 1000)], lw=14, col=ICE); T.shape([(190, 1010), (250, 1010), (220, 950)], ICE, lw=6)
        label(c, 'FAR AWAY?', 220, 900, 66, ICE, -0.03, back((v5 - 1.0)/0.22, 1.6))
    if v5 > 2.0: label(c, 'BLOW IT UP!', 540, 230, 120, GOLD_, 0.03, back((v5 - 2.0)/0.22, 1.7))
    vn = t - K.at(5, 0.72)
    if vn > 0:
        c.save(); c.translate(540, 1560); c.rotate(-0.08); k = back(vn/0.25, 1.9); c.scale(k, k)
        c.rectangle(-430, -85, 860, 170); c.set_source_rgba(*hexc('#ff3d4f')); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke()
        c.restore()
        label(c, 'NOBODY KNOWS!', 540, 1560, 96, '#ffffff', -0.08, back(vn/0.25, 1.9))

def sh_upside(K, T, t, u):
    home(T); c = T.c
    c.save(); c.translate(540, 960); c.rotate(math.pi); c.translate(-540, -960)
    dusk(c); stars(T, t, 14, 2, 600)
    moon(T, 560, 640, 90, '#ffc98a')                        # looks much smaller (screen y ~1280)
    town(T)
    c.restore()
    # Kiko's legs framing the view (POV between your legs)
    for (x0, d) in ((0, 1), (1080, -1)):
        T.shape([(x0, -50), (x0 + d*330, -50), (x0 + d*250, 1700), (x0 + d*300, 2000), (x0, 2000)], '#2b4c7e', shadow='#1f3866', shade_dir=(d, 0), shade_w=0.2, lw=10)
    k = back((u - 0.5)/0.25, 1.7)
    label(c, 'UPSIDE DOWN', 540, 320, 96, '#ffffff', -0.03, back((u + 0.02)/0.22, 1.6))
    if t > K.at(6, 0.65): label(c, 'LOOKS SMALLER!', 540, 1530, 96, GOLD_, 0.03, back((t - K.at(6, 0.65))/0.22, 1.8))

def calendar(T, x, y, mon, day, s=1.0, top='#ff3d4f'):
    c = T.c
    T.shape(rect(x - 170*s, y - 190*s, 340*s, 380*s), '#ffffff', shadow='#d9dee8', shade_dir=(1, 0.3), shade_w=0.12, lw=9)
    T.shape(rect(x - 170*s, y - 190*s, 340*s, 110*s), top, shadow=mixc(top, '#000000', 0.25), shade_dir=(0, 1), lw=9)
    for dx in (-90, 90): T.dot(x + dx*s, y - 195*s, 14*s, '#2b2735')
    label(c, mon, x, y - 135*s, 74*s, '#ffffff', 0, 1.0)
    label(c, day, x, y + 50*s, 190*s, '#2b2735', 0, 1.0, lw=0.1)

def sh_date(K, T, t, u):
    home(T, 1.0 + 0.03*u); c = T.c; grad(c, ('#0b0e2e', '#1c1f5c', '#5a3f8f')); stars(T, t, 26, 7, 1100)
    moon(T, 700, 620, 190, '#fff1d6')
    town(T, 1420)
    calendar(T, 260, 820, 'DEC', '23', 0.9)
    K.kiko(T, t, **pose('excited', 'finger_up', x=760, y=1760, s=0.66, look=(-0.2, -0.8)))
    label(c, 'CLOSEST FULL MOON', 540, 1130, 80, GOLD_, -0.02, back((u - 0.6)/0.22, 1.6))
    label(c, 'SINCE 2018!', 540, 1240, 90, '#ffffff', 0.02, back((u - 0.9)/0.22, 1.6))

PUNCH_BG = ('#ff9f7a', '#1c1f5c')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.35), blink=False)
def punch_hero(T, t, x, y, k):
    town(T, 1250, trees=False)
    moon(T, 560, 900, 230, '#ffc98a')
    fingertip(T, 175, 930, 150, -0.12)

def shots(K):
    P = dict(sub='FITS UNDER A NAIL!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'HUGE MOON?!', **P)
    K.custom(K.S(0) + 1.0, sh_rise, sfx='swoop')
    K.custom(K.L(1), sh_nail, sfx='swoop')
    K.custom(K.L(3), sh_high, sfx='swoop')
    K.custom(K.L(4), sh_photos, sfx='swoop')
    K.custom(K.L(5), sh_brain, sfx='swoop')
    K.custom(K.L(6), sh_upside, sfx='whistle_down')
    K.custom(K.L(7), sh_date, sfx='swoop')
    K.sfx += [(K.S(0) + 1.9, 'pop2', 0.26), (K.S(1) + 1.0, 'whistle_up', 0.16), (K.S(2) + 0.4, 'chime', 0.22),
              (K.at(3, 0.55), 'pop2', 0.26), (K.S(4) + 1.0, 'tick', 0.3), (K.S(4) + 1.3, 'tick', 0.3), (K.S(4) + 1.6, 'chime4', 0.22),
              (K.S(5) + 1.0, 'pop2', 0.24), (K.S(5) + 1.6, 'fwump', 0.22), (K.S(5) + 2.0, 'pop2', 0.26), (K.at(5, 0.72), 'nope', 0.26),
              (K.at(6, 0.65), 'pop2', 0.26), (K.L(7) + 0.6, 'chime', 0.2)]
    t_end = K.L(8); K.punch(t_end, 'HUGE MOON?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1585)
        poll_chip(T.c, 300, 620, 'GIANT MOON', '#ff7a1a', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 790, 620, 'TINY NAIL', '#3a8fd8', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#ff9f7a', '#1c1f5c', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    town(T, 1350, trees=False)
    moon(T, 560, 1000, 260, '#ffc98a')
    fingertip(T, 160, 1060, 160, -0.12)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=860, y=2000, s=0.85))
    big_text(c, 'GIANT MOON', 540, 250, 160, max_w=1000)
    big_text(c, 'FITS A NAIL?!', 540, 440, 160, hl=0, hl_col=GOLD_, max_w=1010)
    arrow(c, 300, 620, 190, 820)
