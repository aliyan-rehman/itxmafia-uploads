# SPINE: the same storm cloud drops a snowflake, a raindrop, golf-ball hail and giant hail one by one,
# so one SPEED GAUGE needle climbs from 2 mph to over 100 mph (as fast as a fastball), while the snowflake takes ~1 hour to land.
"""EP81 - Which Falls FASTEST: Snow, Rain or HAIL? (Short, FORMATS.md §4d LADDER)
Mandatory K.punch frame 0 ('100 MPH HAIL?!' / 'SNOW? ONLY 2!' + giant hailstone with speed streaks + tiny drifting
snowflake) and a seamless loop (loop=True).
Topic family: WEATHER / FALLING-SPEED PHYSICS (first fall-speed topic). Different family from yesterday's Shorts
(animal eyes, hand-warmer chemistry, star twinkle) and from today's SHORT-A (animal teeth). US winter + storm season.
Experiment (one variable): ONE LIVE SPEEDOMETER NEEDLE as the ladder gauge (every rung moves the same needle,
mph + km/h), plus a real-time slow drift for the snowflake. Compare 40-80% retention with the tooth counter (ep80).
Gate score: curiosity 4, relatable 5, visual 5, fact certainty 4, freshness 4 = 22/25.
Facts (checked 2026-12-22):
- Snowflakes: 'between 1-6 feet per second' (Fox Weather, citing Chanhassen Villager) = ~0.7-4 mph; 'between one and four
  miles per hour', rimed flakes up to ~9 mph (Country Life 2021); stellar crystal 'a mere 1.5 mph', rimed '9 mph'
  (NBC News / Libbrecht). Said as 'about 2 mph' (3 km/h), inside every range.
- Snowflake time to ground: '45 minutes to an hour' (Fox Weather); 'almost an hour' (Country Life). Said 'about an hour'.
- Raindrops: largest drops 'about 10 meters per second' (NASA GPM FAQ); large drop 'about 10 meters per second or about
  20 mph' (UW-Madison Weather Guys). Said 'about 20 mph' (32 km/h) for a BIG raindrop.
- Hail 1-1.75 in (golf ball 1.68 in): '25 and 40 mph' (NOAA NSSL Severe Weather 101; weather.com citing NSSL).
  Said 'up to 40 mph' (64 km/h).
- Hail > 4 in: 'fall at over 100 mph' (NSSL); 'comparable to a baseball thrown from a major league pitcher - near 100 mph'
  (weather.com citing NSSL). Said 'over 100 mph' (160 km/h) and 'as fast as a pro pitcher's fastball'.
Not used: largest US hailstone date (NSSL June 23 vs weather.com July 23, 2010), small drizzle speeds, skydivers."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Snow, rain, or hail. Which one falls the fastest?", cap="SNOW, RAIN or HAIL: which falls FASTEST?!", gap=0.2),
    dict(who=N, text="A snowflake drifts down at only about two miles an hour.", cap="A SNOWFLAKE drifts down at only about 2 MPH.", gap=0.12),
    dict(who=N, text="A big raindrop? About twenty!", cap="A BIG RAINDROP? About 20 MPH!", gap=0.12),
    dict(who=N, text="Golf ball hail? Up to forty!", cap="GOLF BALL HAIL? Up to 40 MPH!", gap=0.12),
    dict(who=N, text="But giant hail, over four inches wide, can fall at over a hundred miles an hour!",
         cap="But GIANT hail, over 4 INCHES wide, can fall at over 100 MPH!", gap=0.12),
    dict(who=K_, text="That's as fast as a pro pitcher's fastball!", cap="That's as fast as a PRO PITCHER'S FASTBALL!", gap=0.12),
    dict(who=N, text="And that little snowflake? It can take about an hour to land.",
         cap="And that little SNOWFLAKE? It can take about 1 HOUR to land.", gap=0.15),
    dict(who=K_, text="Catch a snowflake, or dodge the hail?", cap="CATCH a snowflake, or DODGE the hail?!", gap=1.9),
]
META = dict(
    id='ep81_falling_fastest', loop=True, follow=False, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Which Falls FASTEST: Snow, Rain or HAIL? \U0001F300 #Swirlverse",
    description=("Which falls fastest: snow, rain or hail? \u2744\ufe0f\U0001F327\ufe0f Let's race them:\n"
                 "• Snowflake: about 1 to 4 mph (2-6 km/h), and it can take about an hour to reach the ground\n"
                 "• Big raindrop: about 20 mph (32 km/h)\n"
                 "• Golf-ball hail (1 to 1.75 inches): about 25 to 40 mph (40-64 km/h)\n"
                 "• Giant hail over 4 inches wide: over 100 mph (160 km/h), as fast as a pro pitcher's fastball!\n"
                 "Catch a snowflake or dodge the hail? \U0001F447 Send this to someone who loves snow days!\n\n"
                 "Sources: NOAA National Severe Storms Laboratory, NASA GPM, UW-Madison Weather Guys, weather.com, "
                 "Fox Weather, Country Life, NBC News.\n\n"
                 "#shorts #science #weather #funfacts #snow #swirlverse"),
    tags=['which falls faster snow rain or hail', 'how fast does snow fall', 'how fast does hail fall',
          'how fast do raindrops fall', 'snowflake speed', 'hail speed', 'giant hail', 'terminal velocity',
          'weather facts', 'science shorts', 'fun facts', 'snow', 'swirlverse', 'animation'],
    topic="which falls fastest snow rain or hail / fall-speed ladder (snowflake ~1-4 mph, ~1 h to land - Fox Weather, Country Life, NBC News; big raindrop ~10 m/s ~20 mph - NASA GPM, UW-Madison Weather Guys; 1-1.75 in hail 25-40 mph, >4 in hail over 100 mph ~ MLB fastball - NOAA NSSL, weather.com)",
    category='weather / falling speed',
    hook="K.punch '100 MPH HAIL?!' / 'SNOW? ONLY 2!' + giant hailstone with streaks + tiny drifting snowflake at frame 0 -> storm cloud with 4 hidden fallers -> ONE SPEEDOMETER: snowflake 2 -> raindrop 20 -> golf-ball hail 40 -> giant hail 100+ (needle slams) -> fastball side by side -> snowflake drift with a 1-hour clock -> punch frame with CATCH! / DODGE! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE, ICE2, BLUE = '#ffd43b', '#ff3d4f', '#e8f6ff', '#9fd6f5', '#4fb4ff'
T_RUNG = [0.0, 0.0, 0.0]
T_GIANT = [0.0]
RUNGS = [('SNOWFLAKE', 2, '2 MPH', '3 km/h'), ('BIG RAINDROP', 20, '20 MPH', '32 km/h'), ('GOLF BALL HAIL', 40, '40 MPH', '64 km/h')]

# ------------------------------------------------------------------ helpers
def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

PUFF = [(-0.78, 0.10, 0.30), (-0.45, -0.18, 0.42), (0.0, -0.36, 0.50), (0.45, -0.16, 0.42), (0.80, 0.10, 0.29)]
def cloud_pts(x, y, w, t=0, flat=1.0):
    out = []
    for i in range(121):
        a = math.pi + math.pi*i/120
        dx, dy = math.cos(a), math.sin(a); best = 0.3
        for (px, py, r) in PUFF:
            py2 = py + 0.015*math.sin(t*2 + px*5)
            b = dx*px + dy*(py2 - 0.05); d = b*b - (px*px + (py2 - 0.05)**2 - r*r)
            if d > 0: best = max(best, b + math.sqrt(d))
        out.append((x + w*best*dx, y - 0.28*w + w*best*dy))
    xs = out[0][0], out[-1][0]
    out += [(xs[1] - 0.02*w, y - 0.12*w), (xs[1] - 0.14*w, y - 0.01*w)] + [(x + w*q, y) for q in (0.5, 0, -0.5)] + [(xs[0] + 0.14*w, y - 0.01*w), (xs[0] + 0.02*w, y - 0.12*w)]
    return [(px, y + (py - y)*flat) for px, py in out]

def cloud(T, x, y, w, t, col='#8a93b8', sh='#5d6690'):
    T.shape(cloud_pts(x, y, w, t), col, shadow=sh, shade_dir=(0.1, 1), shade_w=0.3, lw=9)

def flake(T, x, y, r, rot=0.0, col=ICE):
    lw = max(5, r*0.12)
    for w, cc in ((lw + 9, None), (lw, col)):
        for i in range(6):
            a = rot + i*math.pi/3
            T.stroke([(x, y), (x + r*math.cos(a), y + r*math.sin(a))], lw=w, col=cc, seed=i)
            for f in (0.45, 0.72):
                bx, by = x + r*f*math.cos(a), y + r*f*math.sin(a)
                for s in (-1, 1):
                    b = a + s*math.pi/3
                    T.stroke([(bx, by), (bx + r*0.25*math.cos(b), by + r*0.25*math.sin(b))], lw=w*0.8, col=cc, seed=i*7 + s)
    T.dot(x, y, r*0.16, ICE2)

def drop(T, x, y, r, col=BLUE):
    T.shape([(x, y - 1.7*r)] + [(x + r*math.cos(a), y + r*math.sin(a)) for a in np.linspace(-0.5, math.pi + 0.5, 18)], col, shadow='#2a7fd0', shade_dir=(1, 0.4), shade_w=0.25, lw=6)
    T.dot(x - r*0.35, y - r*0.1, r*0.22, '#ffffff')

def hail(T, x, y, r, seed=1):
    rng = np.random.default_rng(seed)
    pts = []
    for k in range(28):
        a = k*2*math.pi/28
        rr = r*(1 + 0.09*math.sin(a*5 + seed) + 0.05*rng.uniform(-1, 1))
        pts.append((x + rr*math.cos(a), y + rr*math.sin(a)))
    T.shape(pts, '#eef6ff', shadow='#a9c4e0', shade_dir=(0.6, 0.7), shade_w=0.35, lw=max(5, r/12))
    for k in range(3):
        T.stroke(ellipse_pts(x, y, r*(0.75 - 0.22*k), r*(0.7 - 0.2*k), 30), lw=max(3, r/22), col='#c7dcf2')
    T.dot(x - r*0.38, y - r*0.38, r*0.16, '#ffffff')

def streaks(T, x, y, r, n, L, col='#ffffff', t=0.0):
    for j in range(n):
        dx = (j - (n - 1)/2)*(1.6*r/max(1, n - 1))
        ll = L*(0.6 + 0.4*math.sin(j*2.3 + t*9)**2)
        T.stroke([(x + dx, y - r*0.9 - 10), (x + dx, y - r*0.9 - 10 - ll)], lw=max(4, r/9), col=col, seed=j)

def baseball(T, x, y, r, rot=0.0):
    T.shape(ellipse_pts(x, y, r, r, 36), '#ffffff', shadow='#d9dde8', shade_dir=(0.6, 0.6), lw=max(5, r/12))
    for s in (-1, 1):
        pts = [(x + s*r*0.55 + s*r*0.18*math.cos(a), y + r*0.85*math.sin(a)) for a in np.linspace(-1.2, 1.2, 14)]
        T.stroke(pts, lw=max(4, r/14), col=RED)

def gauge(c, x, y, r, mph, col=GOLD_, big=None, small=None, k=1.0):
    """speedometer 0..100+ mph: needle angle from -180 to 0 degrees"""
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.new_path(); c.arc(0, 0, r + 26, math.pi, 2*math.pi); c.close_path()
    c.set_source_rgba(0.08, 0.05, 0.14, 0.92); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(*hexc(col)[:3]); c.stroke()
    # coloured band green -> yellow -> red
    for i in range(30):
        a0 = math.pi + i*math.pi/30; a1 = a0 + math.pi/30 + 0.01
        q = i/29
        cc = mixc('#5cc85a', '#ffd43b', min(1, q*2)) if q < 0.5 else mixc('#ffd43b', '#ff3d4f', (q - 0.5)*2)
        c.new_path(); c.arc(0, 0, r - 4, a0, a1); c.arc_negative(0, 0, r - 40, a1, a0); c.close_path()
        c.set_source_rgba(*hexc(cc)); c.fill()
    for v in (0, 25, 50, 75, 100):
        a = math.pi + math.pi*v/100
        c.move_to((r - 46)*math.cos(a), (r - 46)*math.sin(a)); c.line_to((r - 70)*math.cos(a), (r - 70)*math.sin(a))
        c.set_line_width(7); c.set_source_rgb(1, 1, 1); c.stroke()
    a = math.pi + math.pi*clamp(mph/100, 0, 1.06)
    c.move_to(-14*math.sin(a), 14*math.cos(a)); c.line_to((r - 30)*math.cos(a), (r - 30)*math.sin(a)); c.line_to(14*math.sin(a), -14*math.cos(a)); c.close_path()
    c.set_source_rgb(*hexc(RED)[:3]); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(*LINE); c.stroke()
    c.arc(0, 0, 22, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    c.restore()
    if big: label(c, big, x, y - r*0.38*k, 92*k, col, 0, 1.0)
    if small: label(c, small, x, y + 58*k, 56*k, '#ffffff', 0, 1.0)

def lerp_mph(t, t0, a, b, d=0.7):
    return a + (b - a)*ease((t - t0)/d)

def draw_item(T, i, x, y, t, s=1.0):
    if i == 0: flake(T, x, y, 60*s, rot=t*0.8)
    elif i == 1: drop(T, x, y, 48*s)
    elif i == 2: hail(T, x, y, 50*s, seed=2)
    else: hail(T, x, y, 120*s, seed=5)

# ------------------------------------------------------------------ shots
def sh_lineup(K, T, t, u):
    c = T.c
    grad(c, '#2a3360', '#6a7fb0')
    T.cx, T.cy, T.z = 540, 960, 1.04 - 0.04*ease(u/2)
    cloud(T, 540, 700, 470, t)
    for i in range(4):
        x = 190 + i*233; y = 900 + 18*math.sin(t*3 + i)
        k = back((u + 0.2 - 0.12*i)/0.25, 1.6)
        if k <= 0.01: continue
        T.stroke([(x, 700), (x, y - 70)], lw=4, col='#ffffff')
        draw_item(T, i, x, y, t, 0.85*k if i < 3 else 0.55*k)
        label(c, '? MPH', x, 1080, 62, GOLD_, 0, k)
    K.kiko(T, t, **pose('confused', 'shrug', x=540, y=1660, s=0.45, look=(0, -0.7)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(c, 'FASTEST?', 540, 300, 150, '#ffffff', -0.03, back((u + 0.05)/0.25, 1.6))

def sh_race(K, T, t, u):
    i = max([j for j, t0 in enumerate(T_RUNG) if t >= t0] + [0])
    c = T.c
    bgs = [('#cfe3ff', '#8fb3e8'), ('#5a78b8', '#2a3f7a'), ('#3a3f66', '#1a1d38')]
    grad(c, *bgs[i])
    T.cx, T.cy, T.z = 540, 960, 1.0
    tt = t - T_RUNG[i]
    # background rain / snow for mood
    rng = np.random.default_rng(7 + i)
    for j in range(26):
        sp = [60, 900, 1500][i]
        x0 = rng.uniform(0, 1080); y0 = (rng.uniform(0, 1920) + tt*sp) % 1500 + 500
        if i == 0: T.dot(x0 + 20*math.sin(t + j), y0, 6, '#ffffff')
        else: T.stroke([(x0, y0), (x0, y0 - (40 if i == 1 else 70))], lw=4, col='#b9d3f5')
    cloud(T, 540, 780, 430, t)
    # the hero falls through the frame: snowflake drifts, faster rungs fly past
    if i == 0:
        y = 860 + 55*tt; x = 540 + 90*math.sin(tt*1.6)
        flake(T, x, y, 85, rot=tt*0.7)
    else:
        period = [0, 0.75, 0.5][i]
        ph = (tt % period)/period
        y = 820 + ph*1150; x = 540
        streaks(T, x, y, 60, 3 if i == 1 else 5, 120 + 140*i, t=t)
        draw_item(T, i, x, y, t, 1.3)
    if i == 2:
        K.kiko(T, t, **pose('shock', 'hands_head', x=850, y=1640, s=0.5, look=(-0.8, -0.6), jit=jitter(t, 4)))
    else:
        K.kiko(T, t, **pose('happy' if i == 0 else 'confused', 'point', x=850, y=1640, s=0.5, look=(-0.8, -0.6)))
    prev = [0, 2, 20][i]
    mph = lerp_mph(t, T_RUNG[i], prev, RUNGS[i][1])
    gauge(c, 540, 470, 250, mph, big=None, small=None)
    label(c, RUNGS[i][2] if tt > 0.5 else '{} MPH'.format(int(round(mph))), 540, 600, 100, GOLD_, 0, 1.0)
    label(c, RUNGS[i][3] if tt > 0.5 else '{} km/h'.format(int(round(mph*1.609))), 540, 690, 56, '#ffffff', 0, 1.0)
    label(c, RUNGS[i][0], 540, 140, 88, '#ffffff', -0.02, back((tt - 0.05)/0.25, 1.7))

def sh_giant(K, T, t, u):
    c = T.c
    grad(c, '#2a1a3a', '#0c0818')
    tt = t - T_GIANT[0]
    sh = 10*math.sin(tt*45)*math.exp(-max(0, tt - 0.9)*3) if tt > 0.9 else 0
    T.cx, T.cy, T.z = 540 + sh, 960, 1.0 + 0.05*u
    cloud(T, 540, 760, 480, t, col='#4a4f70', sh='#2e3250')
    y = 1060 + 300*ease(tt/1.0)
    streaks(T, 540, y, 140, 7, 260, t=t)
    hail(T, 540, y, 150, seed=5)
    if tt > 1.0:
        label(c, '4+ INCHES', 540, y + 200, 70, ICE, 0.03, back((tt - 1.0)/0.25, 1.7))
    K.kiko(T, t, **pose('shock', 'hands_head', x=860, y=1650, s=0.5, look=(-0.7, -0.8), jit=jitter(t, 5)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    mph = lerp_mph(t, T_GIANT[0], 40, 104, 1.0) + (2*math.sin(t*30) if tt > 1.0 else 0)
    gauge(c, 540, 470, 250, mph, col=RED)
    label(c, '100+ MPH!' if tt > 1.0 else '{} MPH'.format(int(round(min(mph, 100)))), 540, 600, 100, RED if tt > 1.0 else GOLD_, 0, 1.0)
    label(c, '160+ km/h' if tt > 1.0 else '{} km/h'.format(int(round(min(mph, 100)*1.609))), 540, 690, 56, '#ffffff', 0, 1.0)
    label(c, 'GIANT HAIL', 540, 140, 88, '#ffffff', -0.02, 1.0)

def sh_fastball(K, T, t, u):
    c = T.c
    grad(c, '#2a1f4a', '#140c2a')
    T.cx, T.cy, T.z = 540, 960, 1.0
    # left lane: hail falling down, right lane: baseball flying across, same speed tag
    c.set_source_rgba(1, 1, 1, 0.08); c.rectangle(60, 520, 440, 880); c.fill(); c.rectangle(580, 520, 440, 880); c.fill()
    ph = (u*1.6) % 1.0
    hy = 700 + ph*660
    streaks(T, 280, hy, 90, 5, 260, t=t); hail(T, 280, hy, 95, seed=5)
    bx = 600 + ((u*1.6 + 0.3) % 1.0)*400; by = 1060
    for j in range(4): T.stroke([(bx - 80 - 60*j, by - 40 + 26*j), (bx - 200 - 60*j, by - 40 + 26*j)], lw=8, col='#ffffff', seed=j)
    baseball(T, bx, by, 70, rot=t*8)
    label(c, 'HAIL', 280, 470, 84, ICE, 0, 1.0)
    label(c, 'FASTBALL', 800, 470, 84, '#ffffff', 0, 1.0)
    label(c, '= SAME SPEED!', 540, 1510, 110, GOLD_, -0.02, back((u - 0.3)/0.3, 1.6))
    label(c, '~100 MPH', 540, 300, 150, RED, -0.03, back((u + 0.05)/0.25, 1.6))

def sh_slow(K, T, t, u):
    c = T.c
    grad(c, '#cfe3ff', '#eef6ff')
    T.cx, T.cy, T.z = 540, 960, 1.0
    cloud(T, 540, 560, 380, t, col='#ffffff', sh='#cfe0f5')
    # ground with snow
    T.shape([(-50, 1600)] + [(x, 1590 + 14*math.sin(x/120)) for x in range(-50, 1150, 50)] + [(1130, 2000), (-50, 2000)], '#ffffff', shadow='#d6e6f7', lw=8)
    y = 700 + 30*u; x = 400 + 120*math.sin(u*1.3)
    flake(T, x, y, 75, rot=u*0.6)
    # big clock: minute hand races round, hour hand creeps
    cx, cy, r = 760, 1000, 190
    T.shape(ellipse_pts(cx, cy, r, r, 48), '#ffffff', shadow='#d9dde8', lw=12)
    for h in range(12):
        a = h*math.pi/6
        T.stroke([(cx + r*0.78*math.sin(a), cy - r*0.78*math.cos(a)), (cx + r*0.9*math.sin(a), cy - r*0.9*math.cos(a))], lw=7)
    am = u*2.2*math.pi/1.0
    T.stroke([(cx, cy), (cx + r*0.8*math.sin(am), cy - r*0.8*math.cos(am))], lw=12, col='#2b2735')
    ah = am/12
    T.stroke([(cx, cy), (cx + r*0.5*math.sin(ah), cy - r*0.5*math.cos(ah))], lw=16, col=RED)
    T.dot(cx, cy, 18, '#2b2735')
    K.kiko(T, t, **pose('confused', 'shrug', x=300, y=1600, s=0.5, look=(0.3, -0.9)))
    label(c, '~1 HOUR', 540, 300, 170, GOLD_, -0.03, back((u + 0.05)/0.25, 1.6))
    label(c, 'TO LAND!', 760, 1290, 90, '#2b2735' if False else '#ffffff', 0.03, back((u - 0.4)/0.25, 1.7))

PUNCH_BG = ('#5a78b8', '#120c2a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.75, -0.45), blink=False)
def punch_hero(T, t, x, y, k):
    streaks(T, 470, 900, 150, 7, 380, t=0.0)
    hail(T, 470, 900, 165, seed=5)
    flake(T, 870, 760, 70, rot=0.3)
    label(T.c, '2 MPH', 870, 880, 56, '#ffffff', 0.04, 1.0)

def shots(K):
    P = dict(sub='SNOW? ONLY 2!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    T_RUNG[0] = K.S(1); T_RUNG[1] = K.S(2); T_RUNG[2] = K.S(3)
    T_GIANT[0] = K.at(4, 0.25)
    K.punch(0.0, '100 MPH HAIL?!', **P)
    K.custom(K.S(0) + 0.9, sh_lineup, sfx='swoop')
    K.custom(K.L(1), sh_race, sfx='swoop')
    K.custom(K.L(4), sh_giant, sfx='whistle_down')
    K.custom(K.L(5), sh_fastball, sfx='swoop')
    K.custom(K.L(6), sh_slow, sfx='swoop')
    K.sfx += [(T_RUNG[0] + 0.5, 'chime', 0.22), (T_RUNG[1] + 0.5, 'chime4', 0.24), (T_RUNG[2] + 0.5, 'chime4', 0.26),
              (T_GIANT[0] + 1.0, 'pop2', 0.3), (K.at(5, 0.3), 'pop', 0.2), (K.at(6, 0.5), 'bubble', 0.2)]
    K.sfx += [(K.S(0) + 0.9 + 0.12*j, 'pop', 0.16) for j in range(4)]
    EXTRA_SFX[:] = [(T_GIANT[0] + 0.95, S.impact(1.4), 0.2)]
    t_end = K.L(7); K.punch(t_end, '100 MPH HAIL?!', **P); t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 270, 1380, 'CATCH SNOW!', '#4fb4ff', back((u - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 270, 1520, 'DODGE HAIL!', '#ff3d4f', back((u - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#5a78b8', '#120c2a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    streaks(T, 430, 1000, 190, 7, 420, t=0.0)
    hail(T, 430, 1000, 210, seed=5)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=820, y=2080, s=0.85))
    big_text(c, '100 MPH', 540, 240, 200, max_w=1000)
    big_text(c, 'HAIL?!', 540, 450, 210, hl=0, hl_col=GOLD_, max_w=1010)
    emoji_burst(c, 760, 760, 170, 'SNOW: 2 MPH', '#4fb4ff', 0.08)
