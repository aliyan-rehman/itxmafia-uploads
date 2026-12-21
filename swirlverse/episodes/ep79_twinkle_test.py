# SPINE: starlight zig-zags through drifting pockets of warm and cold air, so the pinpoint star jumps and flashes
# (twinkles), while the planet's tiny disk sends many beams whose wiggles even out, so it shines steady.
"""EP79 - Why Do Stars Twinkle But Planets DON'T? (Short, WHY format)
Mandatory K.punch frame 0 ('TWINKLE TEST!' / 'STAR or PLANET?' + flashing star vs steady planet) and a seamless loop.
Topic family: SPACE / OPTICS (atmospheric refraction). Different family from today's earlier Shorts (animal eye-size
ladder = animals, hand warmer = chemistry). Winter nights are long, so the viewer can try it tonight.
Experiment (one variable): LIVE SIDE-BY-SIDE BRIGHTNESS METERS. Star and planet sit side by side, each with a
live brightness bar: the star's bar jumps, the planet's bar barely moves, so the difference is watched happening.
Gate score: curiosity 4, relatable 5, visual 5, fact certainty 5, freshness 3 = 22/25.
Facts (checked 2026-12-21):
- Cause: starlight 'is refracted ... by the various temperature and density layers in Earth's atmosphere' (EarthSky);
  'temperature variations in the air' distort it (Hong Kong Observatory); 'layers of wobbling air' (Space.com);
  'scattered and recombined as it passes through the atmosphere' (Ask Dr. Universe, Washington State University).
- Stars act as points of light; planets 'appear not as pinpoints, but as tiny disks' whose light 'cancel[s] each other
  out ... planets appear to shine steadily' (EarthSky); 'planets are not point sources in the sky, but have width'
  (Space.com); planets are 'not so small as the stars, which can be treated as points of light' (HKO).
- In space: 'astronauts don't see stars twinkle' (WSU); 'In space, high above the atmosphere, stars don't twinkle at all'
  (Space.com); 'If you could see stars and planets from outer space, both would shine steadily' (EarthSky).
- Caveat: planets can twinkle when low in the sky (EarthSky), so the try-it line says 'probably'.
Not used: colour flashing of Sirius (one source names it), adaptive optics (not in sources)."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why do stars twinkle, but planets don't?",
         cap="Why do STARS twinkle... but PLANETS don't?!", gap=0.25),
    dict(who=N, text="Stars aren't flickering. Our air is! Pockets of warm and cold air bend the starlight back and forth.",
         cap="Stars aren't flickering. Our AIR is! Warm and cold air BENDS the starlight.", gap=0.12),
    dict(who=N, text="A star is so far away, it's just one tiny dot of light. Every bend makes it jump and flash.",
         cap="A star is so far away, it's ONE tiny dot. Every bend makes it JUMP and FLASH!", gap=0.12),
    dict(who=K_, text="So why is the planet so steady?", cap="So why is the PLANET so steady?", gap=0.12),
    dict(who=N, text="It's much closer, so it's a tiny disk. All its little dots wiggle too, but together they even out.",
         cap="It's closer, so it's a tiny DISK. All its dots wiggle too... but together they EVEN OUT!", gap=0.12),
    dict(who=N, text="And up in space, above the air, astronauts see stars that don't twinkle at all!",
         cap="And up in SPACE, above the air, astronauts see stars that DON'T twinkle at all!", gap=0.15),
    dict(who=N, text="Tonight, find a bright dot. Twinkling? Probably a star. Steady? Probably a planet!",
         cap="TONIGHT: find a bright dot. Twinkling? Probably a STAR. Steady? Probably a PLANET!", gap=0.15),
    dict(who=K_, text="Team star, or team planet?", cap="Team STAR, or team PLANET?", gap=1.9),
]
META = dict(
    id='ep79_twinkle_test', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Do Stars Twinkle But Planets DON'T? \U0001F300 #Swirlverse",
    description=("Why do stars twinkle but planets don't? \u2728\U0001FA90 The stars aren't flickering: our air is! "
                 "Pockets of warm and cold air bend starlight back and forth on its way to your eyes.\n"
                 "\u2022 A star is so far away that it's a single point of light, so every bend makes it jump and flash\n"
                 "\u2022 A planet is much closer, so it shows a tiny disk: its many points wiggle too, but they even out\n"
                 "\u2022 Above the air, astronauts see stars shine steadily, with no twinkle at all\n"
                 "\u2022 Try it tonight: a twinkling dot is probably a star, a steady one is probably a planet "
                 "(planets low on the horizon can twinkle too)\n"
                 "Team STAR or team PLANET? \U0001F447 Send this to someone who loves the night sky!\n\n"
                 "Sources: EarthSky, Hong Kong Observatory, Space.com, Ask Dr. Universe (Washington State University).\n\n"
                 "#shorts #science #space #astronomy #funfacts #swirlverse"),
    tags=['why do stars twinkle', 'why do planets not twinkle', 'stars twinkle', 'star or planet', 'twinkle twinkle',
          'scintillation', 'night sky', 'astronomy for kids', 'space facts', 'science shorts', 'fun facts',
          'swirlverse', 'animation'],
    topic="why do stars twinkle but planets don't / scintillation (warm and cold air layers refract starlight - EarthSky, Hong Kong Observatory, Space.com, WSU Ask Dr. Universe; stars = points, planets = tiny disks that average out - EarthSky, Space.com, HKO; no twinkle in space - WSU, Space.com, EarthSky; low planets can twinkle - EarthSky)",
    category='space / optics',
    hook="K.punch 'TWINKLE TEST!' / 'STAR or PLANET?' + flashing star vs steady planet at frame 0 -> one beam zig-zags through drifting warm/cold air to Kiko's eye, the star he sees jumps and flashes -> side by side: star (1 beam) vs planet disk (7 beams) with live brightness meters -> space: above the air the stars stop twinkling -> rooftop try-it: twinkling = STAR, steady = PLANET -> punch frame with TEAM STAR / TEAM PLANET chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, PINK, WARM, COLD = '#ffd43b', '#ff3d4f', '#7fd8ff', '#ff7ab8', '#ff8a3d', '#3db4ff'

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def night(c, t, seed=1, n=60, tw=True, y1=1920):
    grad(c, '#06081f', '#1b1550', y1)
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = rng.uniform(0, 1080); y = rng.uniform(0, 1500); r = rng.uniform(1.5, 4)
        a = 0.35 + 0.65*(flick(t, i) if tw else 0.8)
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

def flick(t, s):
    """0..1 jumpy twinkle signal"""
    v = 0.5 + 0.25*math.sin(t*17.3 + s*2.1) + 0.15*math.sin(t*29.1 + s*5.7) + 0.1*math.sin(t*41.7 + s)
    return clamp(v)

def sparkle(T, x, y, r, b=1.0, col='#ffffff', glowcol='#bfe6ff'):
    """a 4-point star of size r with brightness b (0..1)"""
    if b <= 0.02: return
    T.glow(x, y, r*0.9*b, glowcol, rings=((1.6, 0.12*b), (1.1, 0.22*b)))
    T.shape(star(x, y, r*(0.55 + 0.45*b), r*0.18, 4, -math.pi/2), col, lw=6, alpha=clamp(0.35 + 0.65*b))
    T.dot(x, y, r*0.16, '#ffffff')

def planet(T, x, y, r, glowk=1.0):
    T.glow(x, y, r, '#ffcf8a', rings=((1.7, 0.12*glowk), (1.3, 0.2*glowk)))
    T.shape(ellipse_pts(x, y, r, r, 40), '#f2b36b', shadow='#c97f3d', shade_dir=(0.7, 0.5), shade_w=0.35, lw=8)
    for k, (dy, col) in enumerate(((-0.45, '#d98d4a'), (-0.1, '#fbe0b8'), (0.25, '#d98d4a'), (0.55, '#e8a868'))):
        hw = r*math.sqrt(max(0.0, 1 - dy*dy))*0.92
        T.stroke([(x - hw, y + dy*r), (x - hw*0.3, y + dy*r + r*0.05), (x + hw*0.3, y + dy*r - r*0.04), (x + hw, y + dy*r)], lw=max(6, r*0.12), col=col)

def blobs(T, t, y0, y1, alpha=0.5, n=9, seed=4):
    """drifting warm and cold air pockets between y0 and y1"""
    rng = np.random.default_rng(seed)
    for i in range(n):
        bx = (rng.uniform(-200, 1280) + t*rng.uniform(40, 90)*(1 if i % 2 else -1)) % 1480 - 200
        by = rng.uniform(y0, y1); rx = rng.uniform(150, 260); ry = rng.uniform(60, 100)
        col = WARM if i % 2 else COLD
        T.shape(ellipse_pts(bx, by + 14*math.sin(t*1.3 + i), rx, ry, 30), col, lw=0, line=False, alpha=alpha)

def beam_path(t, sx, sy, ex, ey, layers, seed=0.0, amp=1.0):
    """light path from (sx, sy) to near (ex, ey), bent at each air layer. returns points and the final slope."""
    pts = [(sx, sy)]; x = sx; slope = (ex - sx)/(ey - sy)
    ys = [sy] + layers + [ey]
    for i in range(1, len(ys)):
        if i > 1:
            slope += amp*0.22*math.sin(t*(5.1 + 1.7*i) + seed + i*1.9)
        x += slope*(ys[i] - ys[i - 1]); pts.append((x, ys[i]))
    return pts, slope

def beam(T, pts, col='#fff3a8', lw=12, alpha=0.95):
    T.stroke(pts, lw=lw + 10, col=col, alpha=0.25*alpha)
    T.stroke(pts, lw=lw, col=col, alpha=alpha)

def meter(T, x, y, val, col, title):
    """vertical brightness bar, bottom at (x, y)"""
    hgt, w = 230, 70
    T.shape(rect(x - w/2, y - hgt, w, hgt), '#1a1440', lw=7)
    T.shape(rect(x - w/2 + 9, y - 9 - (hgt - 18)*clamp(val), w - 18, (hgt - 18)*clamp(val)), col, lw=0, line=False)
    label(T.c, title, *T.xf((x, y + 45)), 50, '#ffffff', 0, 1.0)

AIR = [620, 760, 900, 1040, 1180]

# ------------------------------------------------------------------ shots
def sh_air(K, T, t, u):
    """lines 0-2: one beam zig-zags through drifting air pockets to Kiko; the star he sees jumps and flashes"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.04*ease(u/8)
    c = T.c; night(c, t, 3, 40)
    i = 0 if t < K.S(1) else (1 if t < K.S(2) else 2)
    show_air = clamp((t - K.S(1) + 0.2)/0.5)
    T.shape(rect(-100, 520, 1300, 820), '#4a6fd8', lw=0, line=False, alpha=0.12*show_air)
    blobs(T, t, 560, 1300, 0.42*show_air)
    if show_air > 0.5:
        label(c, 'WARM', *T.xf((180, 1330)), 54, WARM, -0.05, show_air)
        label(c, 'COLD', *T.xf((900, 1330)), 54, COLD, 0.05, show_air)
    ex, ey = 520, 1330
    amp = 0.25 + 0.75*show_air
    pts, sl = beam_path(t, 540, 330, ex, ey, AIR, 0.0, amp)
    beam(T, pts, alpha=0.4 + 0.6*show_air)
    b = 0.55 + 0.45*flick(t, 1) if show_air > 0 else 0.9
    sparkle(T, 540, 330, 70, 0.9)
    # where Kiko SEES the star: follow the last slope back up
    if i == 2:
        ax = pts[-1][0] - sl*(ey - 330)
        sparkle(T, ax, 430, 95, b, glowcol='#fff3a8')
        T.stroke([(ax - 120, 430), (ax - 80, 430)], lw=6, col='#ffffff', alpha=0.6*b)
        T.stroke([(ax + 80, 430), (ax + 120, 430)], lw=6, col='#ffffff', alpha=0.6*b)
    K.kiko(T, t, **pose('confused' if i == 0 else ('shock' if i == 2 else 'neutral'), 'point' if i == 0 else 'rest',
                        x=560, y=1700, s=0.62, look=(0.0, -1.0)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    if i == 0:
        label(c, 'WHY THE TWINKLE?', 540, 150, 104, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    elif i == 1:
        label(c, 'OUR AIR BENDS IT!', 540, 150, 108, GOLD_, -0.03, back((t - K.S(1))/0.25, 1.6))
    else:
        label(c, 'JUMP + FLASH!', 540, 150, 120, GOLD_, -0.03, back((t - K.S(2))/0.25, 1.6))

def sh_split(K, T, t, u):
    """lines 3-4: star (1 beam) vs planet disk (7 beams) side by side with live brightness meters"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    c = T.c; night(c, t, 5, 30)
    blobs(T, t, 640, 1150, 0.35, n=8, seed=9)
    T.stroke([(540, 330), (540, 1600)], lw=8, col='#ffffff', alpha=0.5)
    reveal = clamp((t - K.S(4))/0.6)
    # star side
    sp, _ = beam_path(t, 270, 420, 270, 1250, [620, 760, 900, 1040], 0.0, 1.0)
    beam(T, sp, lw=10)
    sb = 0.5 + 0.5*flick(t, 2)
    sparkle(T, sp[-1][0], 1250, 60, sb, glowcol='#fff3a8')
    sparkle(T, 270, 420, 60, 0.9)
    label(c, 'STAR', 270, 290, 92, '#ffffff', -0.03, 1.0)
    label(c, '1 DOT', 270, 520, 54, ICE, 0, 1.0)
    meter(T, 270, 1570, sb, '#fff3a8', 'FLICKER!' if t > K.S(4) + 0.4 else '')
    # planet side: many beams leave the disk; their wiggles average out
    planet(T, 810, 450, 78)
    label(c, 'PLANET', 810, 290, 92, '#ffffff', 0.03, 1.0)
    nb = 7; tot = 0.0; ends = []
    for k in range(nb):
        x0 = 810 + (k - 3)*20
        pp, _ = beam_path(t, x0, 450, x0, 1250, [620, 760, 900, 1040], k*2.3 + 1.0, 1.0)
        if reveal > 0: beam(T, pp, lw=5, col='#ffd9a8', alpha=0.25 + 0.6*reveal)
        else: beam(T, pp, lw=5, col='#ffd9a8', alpha=0.18)
        ends.append(pp[-1][0]); tot += flick(t, k + 7)
    pb = clamp(0.82 + 0.06*(tot/nb - 0.5))
    planet(T, sum(ends)/nb, 1250, 38, glowk=pb)
    meter(T, 810, 1570, pb, '#ffcf8a', 'STEADY!' if t > K.S(4) + 0.4 else '')
    if reveal > 0:
        label(c, 'TINY DISK!', 810, 560, 70, GOLD_, 0.03, back(reveal*1.5, 1.6))
        label(c, 'MANY DOTS EVEN OUT', 540, 165, 76, GOLD_, -0.02, back((t - K.at(4, 0.55))/0.25, 1.6))
    else:
        label(c, 'WHY SO STEADY?', 540, 165, 96, GOLD_, -0.02, back((u + 0.05)/0.25, 1.6))

def sh_space(K, T, t, u):
    """line 5: above the air, the stars stop twinkling"""
    T.cx, T.cy, T.z = 540, 960 + 60*ease(u/3), 1.0
    c = T.c; grad(c, '#02030d', '#0a0b26')
    rng = np.random.default_rng(11)
    for i in range(70):
        x = rng.uniform(0, 1080); y = rng.uniform(0, 1000)
        c.arc(x, y, rng.uniform(1.5, 4), 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    for (x, y, r) in ((200, 560, 46), (860, 420, 52), (640, 760, 38)):
        sparkle(T, x, y, r, 1.0)
    # Earth + air band at the bottom, stars seen through the air still twinkle
    T.shape(ellipse_pts(540, 2700, 1500, 1200, 80), '#3d8fe0', shadow='#2a6bb8', lw=8)
    T.shape(ellipse_pts(540, 2700, 1560, 1270, 80), '#7fd8ff', lw=0, line=False, alpha=0.25)
    # astronaut Kiko in a bubble helmet
    K.kiko(T, t, **pose('happy', 'wave', x=540, y=1420, s=0.55, look=(0.3, -0.8)))
    T.shape(ellipse_pts(540, 1420 - 330, 150, 150, 40), '#bfe6ff', lw=7, alpha=0.25)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'NO AIR =', 540, 150, 112, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))
    label(c, 'NO TWINKLE!', 540, 290, 124, GOLD_, 0.03, back((u - 0.5)/0.25, 1.6))
    label(c, 'STEADY', 860, 520, 52, ICE, 0, back((u - 1.0)/0.25, 1.6))

def roof(T, t):
    T.shape([(-50, 1500), (540, 1320), (1130, 1500), (1130, 1950), (-50, 1950)], '#3a2a5a', shadow='#2a1d45', lw=8)
    for k in range(5): T.stroke([(-50 + k*240, 1500 - k*0), (540, 1320)], lw=0.1, col='#3a2a5a', alpha=0.0)
    T.shape(rect(760, 1260, 90, 160), '#6a4a3a', lw=7)

def sh_tonight(K, T, t, u):
    """line 6: rooftop try-it, a twinkling star and a steady planet tagged"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*ease(u/4)
    c = T.c; night(c, t, 7, 50)
    roof(T, t)
    sb = 0.45 + 0.55*flick(t, 3)
    sparkle(T, 270, 640, 74, sb, glowcol='#fff3a8')
    planet(T, 790, 700, 34, glowk=0.9)
    K.kiko(T, t, **pose('excited', 'point', x=430, y=1820, s=0.55, face=1, look=(0.5, -1.0)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'TRY IT TONIGHT!', 540, 160, 110, GOLD_, -0.03, back((u + 0.05)/0.25, 1.6))
    k1 = back((t - K.at(6, 0.4))/0.25, 1.6); k2 = back((t - K.at(6, 0.72))/0.25, 1.6)
    label(c, 'TWINKLES', 270, 820, 62, '#ffffff', -0.03, k1)
    label(c, '= STAR', 270, 900, 66, GOLD_, -0.03, k1)
    label(c, 'STEADY', 790, 820, 62, '#ffffff', 0.03, k2)
    label(c, '= PLANET', 790, 900, 66, '#ffcf8a', 0.03, k2)

PUNCH_BG = ('#5a3fd8', '#0b0826')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    sb = 0.55 + 0.45*flick(t, 4)
    sparkle(T, 270, 860, 150, sb, glowcol='#fff3a8')
    planet(T, 330, 1260, 95)
    label(T.c, 'STAR', *T.xf((270, 1060)), 64, '#ffffff', -0.04, 1.0)
    label(T.c, 'PLANET', *T.xf((330, 1420)), 64, '#ffcf8a', 0.04, 1.0)

def shots(K):
    P = dict(sub='STAR or PLANET?', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, 'TWINKLE TEST!', **P)
    K.custom(K.S(0) + 1.0, sh_air, sfx='swoop')
    K.custom(K.L(3), sh_split, sfx='swoop')
    K.custom(K.L(5), sh_space, sfx='swoop')
    K.custom(K.L(6), sh_tonight, sfx='swoop')
    K.sfx += [(K.S(1) + 0.2, 'whistle_down', 0.16), (K.S(2) + 0.3, 'chime4', 0.2), (K.S(4) + 0.3, 'chime', 0.22),
              (K.S(5) + 0.4, 'chime4', 0.2), (K.at(6, 0.4), 'pop', 0.22), (K.at(6, 0.72), 'pop', 0.22)]
    t_end = K.L(7); K.punch(t_end, 'TWINKLE TEST!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 640, 'TEAM STAR!', '#c9a21f', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 780, 'TEAM PLANET!', '#d9782a', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#5a3fd8', '#0b0826', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    sparkle(T, 290, 900, 190, 1.0, glowcol='#fff3a8')
    planet(T, 330, 1330, 110)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=860, y=2050, s=0.85))
    big_text(c, 'STAR', 540, 240, 190, max_w=1000)
    big_text(c, 'OR PLANET?!', 540, 440, 170, hl=1, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 760, 760, 160, 'TWINKLE!', '#ff3d4f', 0.1)
