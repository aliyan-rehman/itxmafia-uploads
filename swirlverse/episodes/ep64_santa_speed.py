# SPINE: Kiko asks how fast Santa must fly, so everything fast races once around the Earth and the lap time keeps
# collapsing (2 days -> 90 min -> 3.5 min) until Santa does it in 14 seconds, so he's gone before you hear a bell.
"""EP64 - How FAST Does Santa Have to Fly? (Short, FORMATS.md §4d LADDER; seasonal, 10 days before Christmas)
Format: LADDER with one shared yardstick (one lap of the Earth). Mandatory K.punch frame 0 ('6 MILLION' /
'MPH SANTA?!' + sleigh streaking round the globe + shocked Kiko) and a seamless loop (loop=True).
Topic family: SPEED / motion physics + Christmas. Today's earlier Shorts were animal hearts and earworms. Not a variant of
'How FAST is a shooting star' (12-10): different question, yardstick and rungs; it reuses that ladder's lesson (flattest
retention curve on the channel).
Experiment (one variable): SAME LAP, COLLAPSING CLOCK + a payoff tied to the viewer's own watch time ('since this video
started he has lapped Earth TWICE': real, the line lands after 28.9 s = 2 x 14.4 s).
Gate score: curiosity 5, relatable 5, visual 5, fact certainty 4 (the Santa number is an estimate and is told as one
scientist's sums), freshness 3 (Santa physics is a yearly classic; the one-lap race + watch-time twist is ours) = 22/25.
Facts (checked 2026-12-15, 2+ sources):
- Santa: ~10 million km/h to reach 700 million children in 31 hours (time zones): Dr Katy Sheen, University of Exeter,
  2016 (Exeter news, EurekAlert); TIME gives the same as 6 million mph. Independent estimates land close: PopSci 2012
  (Silverberg, NC State) 5,083,000 mph; ABC News 2005 175 million miles in 31 h = ~5.6 million mph (our division).
- Equator 40,075 km / 24,901 mi (Space.com). Lap at 10 million km/h = 14.4 s (our division).
- Airliner cruise 550-600 mph, ~900 km/h (FLYING Magazine); 40,075/900 = 44.5 h, 'about two days' non-stop.
- Space station: an orbit every ~90 min (NASA SVS; Caltech Cool Cosmos says 92).
- Parker Solar Probe: 692,000 km/h / 430,000 mph, the fastest spacecraft (Guinness; SciTechDaily/NASA) -> a lap's
  distance in 3.5 min (our division; it really flies around the Sun).
- Speed of sound ~1,225 km/h (~761 mph): 10,000,000/1,225 = ~8,160, 'about 8,000 times' (ABC News: 7,800 times).
  Anything faster than sound passes you before its sound arrives.
Safety: generic folklore Santa, no named reindeer, no brands, no 'he isn't real' message; family-friendly."""
import math
import cairo
import numpy as np
from shortkit import *
from thumbkit import burst, big_text, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How fast does Santa have to fly?", cap="How FAST does Santa have to fly?!", gap=0.5),
    dict(who=N, text="Let's race once around the Earth! A jet takes about two days.",
         cap="Let's race ONCE around the Earth! A jet takes about 2 DAYS.", gap=0.12),
    dict(who=N, text="The space station? Ninety minutes.", cap="The space station? 90 MINUTES.", gap=0.12),
    dict(who=N, text="The fastest spacecraft ever? Three and a half minutes!",
         cap="The FASTEST spacecraft ever? 3.5 MINUTES!", gap=0.12),
    dict(who=K_, text="So Santa needs, like, one minute?", cap="So Santa needs, like... ONE minute?", gap=0.12),
    dict(who=N, text="Nope! A scientist did the sums. About six million miles an hour! One lap takes fourteen seconds!",
         cap="NOPE! A scientist did the sums. About 6 MILLION miles an hour! One lap takes 14 SECONDS!", gap=0.15),
    dict(who=N, text="That's eight thousand times the speed of sound. He's gone before you hear a bell!",
         cap="That's 8,000 times the speed of SOUND. He's GONE before you hear a bell!", gap=0.15),
    dict(who=N, text="And since this video started? He's lapped the Earth twice!",
         cap="And since this video started? He's lapped the Earth TWICE!", gap=0.12),
    dict(who=K_, text="Magic or math? Comment below!", cap="MAGIC or MATH? Comment below!", gap=1.0),
]
META = dict(
    id='ep64_santa_speed', loop=True, follow=False, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="How FAST Does Santa Have to Fly? \U0001F300 #Swirlverse",
    description=("How fast does Santa have to fly to visit everyone in one night? Let's race once around the Earth! \U0001F385\n"
                 "• A passenger jet: about 2 days\n"
                 "• The space station: about 90 minutes\n"
                 "• NASA's Parker Solar Probe, the fastest spacecraft ever (430,000 mph / 692,000 km/h): it would cover that "
                 "distance in about 3.5 minutes\n"
                 "• Santa: about 14 seconds!\n"
                 "A University of Exeter scientist estimated he'd need about 10 million km/h (6 million mph) to reach "
                 "700 million children in 31 hours, thanks to time zones. That's about 8,000 times the speed of sound, so "
                 "he'd be gone before you heard a single bell.\n"
                 "Magic or math? Comment below \U0001F447 Send this to someone who's on the nice list!\n\n"
                 "Sources: University of Exeter (2016), TIME, Popular Science, ABC News, Guinness World Records, NASA, "
                 "FLYING Magazine, Space.com. Lap times are our own sums using Earth's equator (40,075 km / 24,901 miles).\n\n"
                 "#shorts #science #christmas #santa #space #swirlverse"),
    tags=['how fast does santa fly', 'santa speed', 'how fast is santa', 'santa science', 'christmas science', 'santa claus',
          'physics of santa', 'parker solar probe', 'space station', 'speed comparison', 'science facts', 'science shorts',
          'christmas', 'swirlverse', 'animation'],
    topic="how fast does santa have to fly / one-lap-of-Earth speed ladder (Santa ~10 million km/h, 6 million mph, 700M children in 31 h - Univ. of Exeter 2016, EurekAlert, TIME; PopSci 5.08M mph; ABC News ~5.6M mph; jet 550-600 mph = ~2 days - FLYING; ISS 90 min - NASA; Parker Solar Probe 692,000 km/h = 3.5 min - Guinness, SciTechDaily; equator 40,075 km - Space.com; ~8,000x sound)",
    category='speed / motion physics (Christmas)',
    hook="K.punch '6 MILLION' / 'MPH SANTA?!' + sleigh streaking round the globe + shocked Kiko at frame 0 -> snowy night village, sleigh crosses the moon -> same globe, one lap each with a collapsing clock + 4-slot board (Santa '???'): jet 2 DAYS, station 90 MIN, fastest spacecraft 3.5 MIN -> Kiko guesses 1 MINUTE -> speedometer slams: 6 MILLION MPH -> Santa lap 14 SECONDS -> village: sleigh flashes by, the JINGLE rings arrive late, 8,000x SOUND -> LAP 1, LAP 2 counter with the real video clock -> punch frame rebuilt with MAGIC! / MATH! chips (loop=True)",
)
DROPS = []
EXTRA_SFX = []
GOLD_, RED, ICE = '#ffd43b', '#ff3d4f', '#7fd8ff'
FUR, FUR_SH, CREAM = '#a87c58', '#7d5a40', '#f2e6cf'
SEA, SEA_SH, LAND, LAND_SH = '#3d7bfd', '#2a56c0', '#47c2a0', '#2f9a80'
BLOBS = [(0.0, -0.35, 0.75, 0.55), (0.9, 0.15, 0.65, 0.75), (1.9, -0.2, 0.85, 0.6), (2.8, 0.35, 0.55, 0.45),
         (3.7, -0.4, 0.6, 0.4), (4.6, 0.15, 0.8, 0.7), (5.5, -0.05, 0.55, 0.55)]

# ------------------------------------------------------------------ sound: synthesized sleigh bells
def jingle(n=4, per=0.15, v=0.6):
    sr = S.SR; out = np.zeros(int((n*per + 0.5)*sr)); tt = np.arange(int(0.4*sr))/sr
    one = sum(a*np.sin(2*np.pi*f*tt) for f, a in ((3150, 1), (4220, .8), (5480, .6), (6870, .4)))*np.exp(-tt*16)
    one = one*np.minimum(1, tt/0.003)
    for i in range(n):
        a = int(i*per*sr); out[a:a + len(one)] += one*(1.0 if i % 2 == 0 else 0.6)
    return S.norm(out, v)

# ------------------------------------------------------------------ props
def placed(T, x, y, rot, flip, fn):
    """draw fn() rotated / mirrored about the world point (x, y)"""
    X, Y = T.xf((x, y)); c = T.c
    c.save(); c.translate(X, Y); c.rotate(rot)
    if flip: c.scale(-1, 1)
    c.translate(-X, -Y); fn(); c.restore()

def lw_(v, s): return max(3, v*min(1, s*1.6))

def deer(T, x, y, s, t, seed=0):
    g = math.sin(t*16 + seed)
    for i, lx in enumerate((-85, -45, 45, 85)):
        d = g*(40 if i % 2 else -40)
        T.stroke([(x + lx*s, y + 40*s), (x + (lx + d)*s, y + 135*s)], lw=24*s + 6, col='#1b1422')
        T.stroke([(x + lx*s, y + 40*s), (x + (lx + d)*s, y + 135*s)], lw=24*s, col=FUR_SH)
    T.shape(ellipse_pts(x - 145*s, y - 30*s, 24*s, 20*s, 14), CREAM, lw=lw_(5, s))
    T.shape(ellipse_pts(x, y, 145*s, 72*s, 32), FUR, shadow=FUR_SH, shade_dir=(0.2, 1), shade_w=0.3, lw=lw_(7, s))
    T.shape([(x + 80*s, y - 40*s), (x + 130*s, y - 130*s), (x + 185*s, y - 100*s), (x + 135*s, y + 20*s)], CREAM, lw=lw_(6, s))
    hx, hy = x + 170*s, y - 150*s
    for d in (-12, 22):
        T.stroke([(hx + d*s, hy - 50*s), (hx + (d - 25)*s, hy - 120*s), (hx + (d - 10)*s, hy - 185*s)], lw=max(3, 13*s), col='#e0c99a')
        T.stroke([(hx + (d - 22)*s, hy - 115*s), (hx + (d + 35)*s, hy - 155*s)], lw=max(3, 11*s), col='#e0c99a')
    T.shape(ellipse_pts(hx - 45*s, hy - 40*s, 34*s, 15*s, 14), FUR_SH, lw=lw_(5, s))
    T.shape(ellipse_pts(hx, hy, 66*s, 62*s, 26), FUR, lw=lw_(7, s))
    T.shape(ellipse_pts(hx + 58*s, hy + 25*s, 48*s, 34*s, 20), CREAM, lw=lw_(6, s))
    T.dot(hx + 92*s, hy + 14*s, 14*s, '#1d1a2e')
    T.shape(ellipse_pts(hx + 12*s, hy - 12*s, 19*s, 22*s, 14), '#ffffff', lw=lw_(4, s)); T.dot(hx + 18*s, hy - 10*s, 10*s, '#1d1a2e')
    T.stroke([(x + 92*s, y - 70*s), (x + 150*s, y - 35*s)], lw=max(4, 18*s), col=RED)

def santa(T, x, y, s, t):
    """generic folklore Santa, sitting; (x, y) = seat"""
    b = 5*math.sin(t*9)*s; y += b
    T.shape(ellipse_pts(x, y - 70*s, 92*s, 100*s, 30), RED, shadow='#b81f33', shade_dir=(1, 0.5), shade_w=0.25, lw=lw_(7, s))
    T.flat(rect(x - 88*s, y - 60*s, 176*s, 24*s), '#2a1a22'); T.shape(rect(x - 2*s, y - 66*s, 40*s, 36*s), GOLD_, lw=lw_(4, s))
    hx, hy = x + 12*s, y - 205*s
    T.shape(ellipse_pts(hx, hy, 68*s, 66*s, 28), '#ffd2b3', lw=lw_(7, s))
    T.shape([(hx - 64*s, hy + 5*s), (hx - 70*s, hy + 70*s), (hx - 20*s, hy + 135*s), (hx + 40*s, hy + 120*s), (hx + 76*s, hy + 60*s),
             (hx + 66*s, hy + 8*s), (hx + 30*s, hy + 30*s), (hx - 25*s, hy + 30*s)], '#ffffff', shadow='#dfe8f2', lw=lw_(6, s))
    T.shape(ellipse_pts(hx + 14*s, hy + 16*s, 18*s, 14*s, 14), '#ff9f8a', lw=lw_(4, s))
    for dx in (-18, 38): T.dot(hx + dx*s, hy - 10*s, 9*s, '#1d1a2e')
    T.stroke([(hx - 8*s, hy + 52*s), (hx + 12*s, hy + 62*s), (hx + 34*s, hy + 52*s)], lw=max(3, 7*s))
    T.shape([(hx - 68*s, hy - 30*s), (hx - 20*s, hy - 125*s), (hx - 110*s, hy - 120*s + 2*b), (hx - 130*s, hy - 100*s + 2*b),
             (hx - 60*s, hy - 165*s), (hx + 30*s, hy - 130*s), (hx + 66*s, hy - 30*s)], RED, lw=lw_(6, s))
    T.shape(ellipse_pts(hx - 128*s, hy - 88*s + 2*b, 26*s, 26*s, 16), '#ffffff', lw=lw_(5, s))
    T.shape(ellipse_pts(hx, hy - 38*s, 80*s, 24*s, 20), '#ffffff', lw=lw_(6, s))
    T.stroke([(x + 50*s, y - 110*s), (x + 150*s, y - 95*s)], lw=36*s + 6, col='#1b1422'); T.stroke([(x + 50*s, y - 110*s), (x + 150*s, y - 95*s)], lw=36*s, col=RED)
    T.shape(ellipse_pts(x + 160*s, y - 94*s, 24*s, 22*s, 14), '#ffffff', lw=lw_(5, s))

def sleigh(T, x, y, s, t, ndeer=2):
    """side view flying right; (x, y) = middle of the sled"""
    last = x + (330 + 300*(ndeer - 1))*s
    T.stroke([(x + 150*s, y - 100*s), (last, y - 40*s)], lw=max(3, 8*s), col='#ffcf6b')
    T.shape(ellipse_pts(x - 150*s, y - 130*s, 100*s, 115*s, 26), '#3fae6a', shadow='#2a8a4e', lw=lw_(7, s))     # gift sack
    T.stroke([(x - 195*s, y - 225*s), (x - 105*s, y - 225*s)], lw=max(4, 14*s), col=GOLD_)
    santa(T, x + 20*s, y - 60*s, s, t)
    T.shape([(x - 260*s, y - 120*s), (x - 190*s, y - 70*s), (x + 90*s, y - 70*s), (x + 150*s, y - 140*s), (x + 190*s, y - 130*s),
             (x + 170*s, y + 40*s), (x + 120*s, y + 70*s), (x - 180*s, y + 70*s), (x - 240*s, y + 20*s)], '#d4253a', shadow='#96162a',
            shade_dir=(0.2, 1), shade_w=0.25, lw=lw_(8, s))
    T.stroke([(x - 215*s, y - 10*s), (x + 160*s, y - 10*s)], lw=max(4, 14*s), col=GOLD_)
    for px in (-120, 80): T.stroke([(x + px*s, y + 70*s), (x + px*s, y + 110*s)], lw=max(4, 13*s), col='#c58a2e')
    T.stroke([(x - 250*s, y + 112*s), (x + 170*s, y + 112*s), (x + 235*s, y + 85*s), (x + 240*s, y + 40*s)], lw=max(5, 18*s), col=GOLD_)
    for j in range(ndeer): deer(T, x + (330 + 300*j)*s, y - 10*s + 8*s*math.sin(t*8 + j), s*0.85, t, j*1.8)

def sleigh1(T, x, y, s, t): sleigh(T, x - 130*s, y, s, t, 1)

def jet(T, x, y, s, t):
    T.shape([(x - 150*s, y - 10*s), (x - 215*s, y - 95*s), (x - 165*s, y - 95*s), (x - 90*s, y - 25*s)], '#ff8a1f', lw=lw_(6, s))
    T.shape([(x - 190*s, y - 10*s), (x - 150*s, y - 38*s), (x + 120*s, y - 40*s), (x + 190*s, y - 12*s), (x + 200*s, y + 8*s),
             (x + 150*s, y + 34*s), (x - 100*s, y + 34*s)], '#ffffff', shadow='#cfdbea', shade_dir=(0, 1), lw=lw_(7, s))
    for i in range(6): T.dot(x + (-90 + i*38)*s, y - 8*s, 9*s, '#3a6fd8')
    T.shape([(x + 30*s, y + 8*s), (x - 80*s, y + 110*s), (x - 125*s, y + 110*s), (x - 50*s, y + 8*s)], '#c3d2e6', lw=lw_(6, s))

def station(T, x, y, s, t):
    T.stroke([(x - 200*s, y), (x + 200*s, y)], lw=max(6, 18*s), col='#aab4c4')
    for px in (-190, -120, 120, 190):
        T.shape(rect(x + (px - 27)*s, y - 115*s, 54*s, 230*s), '#e39a2d', lw=lw_(6, s)); T.stroke([(x + px*s, y - 110*s), (x + px*s, y + 110*s)], lw=3, col='#8a5410')
    T.shape(rect(x - 75*s, y - 34*s, 150*s, 68*s), '#ffffff', shadow='#cfdbea', lw=lw_(7, s)); T.shape(rect(x - 26*s, y - 80*s, 52*s, 160*s), '#e8eef6', lw=lw_(6, s))

def probe(T, x, y, s, t):
    """sun probe: flat white heat shield in front, small body, two panels"""
    T.shape([(x - 60*s, y - 45*s), (x - 160*s, y - 105*s), (x - 185*s, y - 75*s), (x - 80*s, y - 15*s)], '#3a6fd8', lw=lw_(6, s))
    T.shape([(x - 60*s, y + 45*s), (x - 160*s, y + 105*s), (x - 185*s, y + 75*s), (x - 80*s, y + 15*s)], '#3a6fd8', lw=lw_(6, s))
    T.shape([(x - 120*s, y - 36*s), (x + 70*s, y - 62*s), (x + 70*s, y + 62*s), (x - 120*s, y + 36*s)], '#b9c2d0', shadow='#8f9aac', lw=lw_(7, s))
    T.shape(rect(x + 70*s, y - 110*s, 42*s, 220*s), '#ffffff', shadow='#ffd9a8', lw=lw_(7, s))

def globe(T, x, y, r, rot):
    T.glow(x, y, r, '#9fd0ff', rings=((1.2, 0.10), (1.09, 0.15)))
    T.shape(ellipse_pts(x, y, r, r, 56), SEA, shadow=SEA_SH, shade_dir=(1, 0.4), shade_w=0.28, lw=8)
    for lon, lat, w, h in BLOBS:
        a = lon + rot; ca, sa = math.cos(a), math.sin(a)
        if ca < 0.18: continue
        T.shape(ellipse_pts(x + r*0.82*sa*math.sqrt(1 - lat*lat), y + r*lat*0.9, r*w*0.5*ca, r*h*0.5, 24), LAND, shadow=LAND_SH, shade_dir=(1, 0.4), shade_w=0.3, lw=5)
    T.shape(ellipse_pts(x, y - r*0.90, r*0.36, r*0.10, 24), '#ffffff', lw=5); T.shape(ellipse_pts(x, y + r*0.91, r*0.32, r*0.08, 24), '#ffffff', lw=5)

def stars(T, t, top='#2a1a6e', bot='#0b0624', seed=5, rush=0.0):
    c = T.c; g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3]); c.set_source(g); c.paint()
    rng = np.random.default_rng(seed)
    for i in range(90):
        x, y, r = rng.uniform(0, 1400), rng.uniform(0, 1920), rng.uniform(2, 5)
        if rush: x = (x - t*rush*(0.5 + r/5)) % 1400 - 160; T.stroke([(x, y), (x + rush*0.05*(r/3), y)], lw=r, col='#cfe6ff')
        else: T.dot(x, y, r, '#ffffff')

GX, GY, GR, OX, OY, TILT = 540, 880, 265, 385, 130, -0.16
def orbit_pt(a, k=1.0):
    ex, ey = OX*k*math.cos(a), OY*k*math.sin(a)
    return GX + ex*math.cos(TILT) - ey*math.sin(TILT), GY + ex*math.sin(TILT) + ey*math.cos(TILT)

def lap_scene(T, t, u, fn, s, speed, col, a0=2.75, trail=1.5):
    """the globe with `fn` flying round it (front half left -> right), trail behind, hidden behind the Earth on the far side"""
    a = a0 - u*speed*2*math.pi
    front = math.sin(a) > 0
    def tr(want):
        pts = [];
        for q in np.linspace(a, a + min(trail, u*speed*2*math.pi + 0.15), 34):
            if (math.sin(q) > 0) == want: pts.append(orbit_pt(q))
            elif len(pts) > 1: T.stroke(pts, lw=20, col=col, alpha=0.75); pts = []
            else: pts = []
        if len(pts) > 1: T.stroke(pts, lw=20, col=col, alpha=0.75)
    def veh():
        x, y = orbit_pt(a); ks = s*(1.0 + 0.25*math.sin(a))
        x2, y2 = orbit_pt(a - 0.03); flip = not front
        rot = math.atan2(y2 - y, x2 - x)
        if flip: rot = rot - math.pi
        rot = math.atan2(math.sin(rot), math.cos(rot)); rot = max(-0.5, min(0.5, rot))
        placed(T, x, y, rot, flip, lambda: fn(T, x, y, ks, t))
    tr(False)
    if not front: veh()
    globe(T, GX, GY, GR, -t*0.5)
    tr(True)
    if front: veh()

ROWS = [('JET', '2 DAYS', '#ff8a1f'), ('SPACE STATION', '90 MIN', '#e8c25a'), ('FASTEST CRAFT', '3.5 MIN', ICE), ('SANTA', '14 SEC', RED)]
REVEAL = [None]*4
def scoreboard(T, t, focus):
    c = T.c
    for i, (nm, val, col) in enumerate(ROWS):
        x = 285 + (i % 2)*510; y = 1330 + (i//2)*170
        on = REVEAL[i] is not None and t >= REVEAL[i]
        T.shape(rect(x - 240, y - 74, 480, 148), mixc(col, '#1b1038', 0.35 if on else 0.8), lw=9 if i == focus else 6)
        if i == focus: T.stroke([(x - 240, y - 74), (x + 240, y - 74), (x + 240, y + 74), (x - 240, y + 74), (x - 240, y - 74)], lw=7, col='#ffffff')
        label(c, nm, x, y - 36, 50, '#ffffff', 0, 1.0, FONT, 9)
        label(c, val if on else '???', x, y + 32, 70, GOLD_ if on else '#ffffff', 0, back((t - REVEAL[i])/0.25, 1.8) if on else 1.0)

# ------------------------------------------------------------------ village
def village(T, t):
    c = T.c
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, *hexc('#1a1450')[:3]); g.add_color_stop_rgb(1, *hexc('#6a4ab8')[:3]); c.set_source(g); c.paint()
    rng = np.random.default_rng(2)
    for i in range(60): T.dot(rng.uniform(-50, 1130), rng.uniform(0, 1000), rng.uniform(2, 4.5), '#ffffff')
    T.glow(800, 640, 165, '#fff2c8'); T.shape(ellipse_pts(800, 640, 165, 165), '#fff2c8', shadow='#eed9a0', shade_dir=(1, 0.5), shade_w=0.2, lw=7)
    T.shape([(-400, 1180)] + [(x, 1130 - 50*math.sin(x/170)) for x in range(-400, 1500, 40)] + [(1480, 1500), (-400, 1500)], '#b9c6ef', lw=7)
    for (x, w, h, wall, roof) in ((30, 230, 210, '#b5573f', '#ffffff'), (430, 220, 190, '#3f7d8c', '#ffffff'), (790, 260, 240, '#8c5fa8', '#ffffff')):
        T.shape(rect(x, 1290 - h, w, h), wall, lw=7)
        T.shape([(x - 25, 1290 - h + 6), (x + w/2, 1290 - h - 115), (x + w + 25, 1290 - h + 6)], roof, shadow='#cfdcf5', lw=7)
        for wx in (x + 35, x + w - 95): T.shape(rect(wx, 1290 - h + 55, 60, 70), '#ffe27a', lw=6)
    T.shape([(-400, 1290)] + [(x, 1285 + 12*math.sin(x/90)) for x in range(-400, 1500, 40)] + [(1480, 2600), (-400, 2600)], '#f4f9ff', shadow='#d5e2f7', shade_w=0.1, lw=8)

def snowfall(T, t, n=34):
    rng = np.random.default_rng(7)
    for i in range(n):
        x0, y0, sp = rng.uniform(0, 1080), rng.uniform(0, 1920), rng.uniform(60, 150)
        T.dot((x0 + 25*math.sin(t + i)) % 1080, (y0 + t*sp) % 1920, rng.uniform(4, 8), '#ffffff')

def streak(T, x0, x1, y, h=70, a=0.9):
    for j, col in enumerate((RED, GOLD_, '#ffffff', GOLD_, RED)):
        yy = y - h + j*h*0.5
        T.stroke([(x0, yy + 10), ((x0 + x1)/2, yy), (x1, yy - 4)], lw=h*0.36, col=col, alpha=a)

PUNCH_BG = ('#ff4f5e', '#3a0a4a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.9, look=(-0.6, -0.5))
def punch_hero(T, t, x, y, k):
    globe(T, 330, 1210, 310*k, 0.4 + t*0.3)
    streak(T, -60, 300, 865, 80)
    placed(T, 400, 865, -0.06, False, lambda: sleigh(T, 345, 865, 0.74*k, t, 2))

# ------------------------------------------------------------------ shots
def sh_ask(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.02 + 0.02*u
    village(T, t)
    f = u/1.35
    sx = 20 + 1000*f; sy = 720 - 130*math.sin(clamp(f)*math.pi)
    placed(T, sx, sy, -0.12 + 0.24*clamp(f), False, lambda: sleigh(T, sx, sy, 0.42, t, 2))
    K.kiko(T, t, **pose('excited', 'point', x=330, y=1660, s=0.95, look=(0.6, -0.9)))
    K.nova(T, t, **pose('happy', 'finger_up', x=790, y=1660, s=0.95, look=(-0.2, -0.8)))
    snowfall(T, t); T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'HOW FAST?!', 540, 320, 160, '#ffffff', -0.04, back((u + 0.05)/0.25, 1.6))

def make_lap(i, fn, s, speed, name, big, sub, extra=None):
    def f(K, T, t, u):
        T.cx, T.cy, T.z = 540, 960, 1.0
        stars(T, t)
        lap_scene(T, t, u, fn, s, speed, ROWS[i][2])
        scoreboard(T, t, i)
        r = REVEAL[i]
        if t >= r:
            label(T.c, big, 540, 310, 170 if len(big) < 10 else 136, GOLD_, -0.04, back((t - r)/0.25, 1.8))
            label(T.c, sub, 540, 455, 62, '#ffffff', 0.01, back((t - r - 0.25)/0.25, 1.5), FONT, 10)
        else:
            label(T.c, name, 540, 310, 124 if len(name) < 11 else 1400/len(name), '#ffffff', -0.03, back((u + 0.06)/0.2, 1.5))
    return f

def sh_guess(K, T, t, u):
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    stars(T, t, '#1f8a6a', '#0a2a3a')
    T.shape(ellipse_pts(790, 900, 180, 180, 48), '#ffffff', lw=12)                       # stopwatch
    T.shape(rect(760, 670, 60, 50), GOLD_, lw=8)
    for j in range(12): T.dot(790 + 145*math.sin(j*math.pi/6), 900 - 145*math.cos(j*math.pi/6), 9)
    a = u*5; T.stroke([(790, 900), (790 + 120*math.sin(a), 900 - 120*math.cos(a))], lw=15, col=RED); T.dot(790, 900, 15)
    K.kiko(T, t, **pose('smug', 'finger_up', x=390, y=1690, s=1.25, look=(0.5, -0.3)))
    label(T.c, '1 MINUTE?', 540, 320, 165, '#ffffff', -0.04, back((u - 0.25)/0.25, 1.6))

def sh_gauge(K, T, t, u):
    """speedometer slams past everything; sleigh at full speed under it"""
    T.cx, T.cy, T.z = 540 + jitter(t, 8)*ease(u/1.2), 960 + jitter(t + 1, 6)*ease(u/1.2), 1.0
    stars(T, t, '#7a1440', '#1a0624', rush=2600)
    k = ease((u - 0.2)/1.5)
    cx, cy, R = 540, 1010, 340
    T.shape([(cx + (R + 40)*math.cos(q), cy + (R + 40)*math.sin(q)) for q in np.linspace(math.pi, 2*math.pi, 40)] + [(cx + R + 40, cy + 50), (cx - R - 40, cy + 50)], '#fff7e6', lw=10)
    for j in range(5):
        q0 = math.pi + j*math.pi/5; q1 = q0 + math.pi/5
        pts = [(cx + R*math.cos(q), cy + R*math.sin(q)) for q in np.linspace(q0, q1, 12)]
        T.stroke(pts, lw=46, col=('#4fd18b', '#b7dd4f', GOLD_, '#ff9a3d', RED)[j])
    q = math.pi + math.pi*(0.03 + 0.92*k) + 0.02*math.sin(t*50)*k
    T.stroke([(cx, cy), (cx + 290*math.cos(q), cy + 290*math.sin(q))], lw=24, col='#1b1422'); T.shape(ellipse_pts(cx, cy, 40, 40), RED, lw=8)
    streak(T, -80, 330, 1390, 85)
    sleigh(T, 350, 1400, 0.66, t, 2)
    c = T.c
    label(c, f'{6_000_000*k:,.0f}', 540, 310, 178, GOLD_, -0.03, 1.0)
    label(c, 'MILES PER HOUR!', 540, 460, 84, '#ffffff', 0.01, 1.0)
    label(c, '(10 MILLION KM/H)', 540, 560, 60, ICE, 0, back((u - 1.0)/0.3, 1.5), FONT, 10)

T_PASS = [0.0]
def sh_sound(K, T, t, u):
    """the sleigh flashes by; only its streak is left when the jingle rings crawl in"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    village(T, t)
    v = u - 0.55
    if -0.1 < v < 0.14:
        sx = 540 + v*7000; streak(T, sx - 900, sx, 830, 70); sleigh(T, sx, 840, 0.5, t, 2)
    elif v >= 0.14:
        streak(T, -80, 1180, 830, 70, a=0.75*(1 - ease((v - 0.14)/1.5)))
    K.kiko(T, t, **pose('confused' if u < 3.0 else 'shock', 'hands_head' if u > 3.0 else 'finger_up', x=320, y=1680, s=0.98, look=(0.7, -0.6)))
    K.nova(T, t, **pose('excited', 'present', x=790, y=1680, s=0.95, look=(-0.5, -0.2)))
    w = u - (T_PASS[0])
    if w > 0:                                             # late sound waves, with the word inside
        for j in range(3):
            r = 140 + 210*w - j*70
            if r > 40: T.stroke([(40 + r*math.cos(q), 890 + r*math.sin(q)) for q in np.linspace(-0.55, 0.45, 20)], lw=16, col=ICE, alpha=0.9)
        label(T.c, 'JINGLE...', 300 + 50*w, 880, 84, ICE, -0.08, back(w/0.25, 1.6))
    snowfall(T, t, 24)
    label(T.c, '8,000x', 540, 310, 190, GOLD_, -0.04, back((u - 0.75)/0.25, 1.7))
    label(T.c, 'THE SPEED OF SOUND!', 540, 465, 76, '#ffffff', 0.01, back((u - 1.2)/0.25, 1.5))

def sh_laps(K, T, t, u):
    """the real video clock + LAP 1 / LAP 2 ticks"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    stars(T, t, '#1f3a9a', '#0b0624')
    lap_scene(T, t, u, sleigh1, 0.4, 0.85, RED, a0=2.9, trail=2.6)
    c = T.c
    label(c, 'YOU WATCHED', 540, 290, 84, '#ffffff', 0, 1.0)
    label(c, f'{t:.0f} SECONDS', 540, 430, 140, ICE, -0.02, 1.0)
    for j, tt in enumerate((K.at(7, 0.55), K.at(7, 0.82))):
        k = back((t - tt)/0.25, 1.8) if t > tt else 0
        poll_chip(c, 290 + j*500, 1400, f'LAP {j + 1}  DONE!', ('#d4253a', '#2f9a60')[j], k)

def shots(K):
    for i, (ln, fr) in enumerate(((1, 0.8), (2, 0.6), (3, 0.62), (5, 0.84))): REVEAL[i] = K.at(ln, fr)
    P = dict(sub='MPH SANTA?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, '6 MILLION', **P)
    K.custom(1.15, sh_ask, sfx='swoop')
    t1 = K.L(1)
    K.custom(t1, make_lap(0, jet, 0.62, 0.34, '1 LAP OF EARTH', '2 DAYS', 'NON-STOP PASSENGER JET'), sfx='swoop')
    K.custom(K.L(2), make_lap(1, station, 0.5, 0.62, 'SPACE STATION', '90 MINUTES', 'SPACE STATION'), sfx='swoop')
    K.custom(K.L(3), make_lap(2, probe, 0.6, 1.0, 'FASTEST SPACECRAFT', '3.5 MINUTES', 'PARKER SOLAR PROBE'), sfx='swoop')
    K.custom(K.L(4), sh_guess, sfx='boing')
    K.custom(K.L(5), sh_gauge, sfx='whistle_up')
    t_lap = K.at(5, 0.68)
    K.custom(t_lap, make_lap(3, sleigh1, 0.44, 0.75, 'SANTA: 1 LAP', '14 SECONDS!', '1 LAP OF EARTH'), sfx='swoop')
    K.custom(K.L(6), sh_sound, sfx='swoop')
    T_PASS[0] = K.at(6, 0.66) - K.L(6)
    K.custom(K.L(7), sh_laps, sfx='swoop')
    for r in REVEAL: K.sfx.append((r, 'pop2', 0.24))
    t_end = K.L(8)
    K.punch(t_end, '6 MILLION', **P)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - t2; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        follow_badge(T.c, t, K.TOTAL, y=1050)                 # moved down: the default spot covers Santa's face
        poll_chip(T.c, 250, 1430, 'MAGIC!', '#7a3fd0', back((u - 0.15)/0.3, 1.6)*out)
        poll_chip(T.c, 250, 1570, 'MATH!', '#1f8a5a', back((u - 0.6)/0.3, 1.6)*out)
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.15, 'pop', 0.22), (t_end + 0.6, 'pop', 0.22)]
    EXTRA_SFX[:] = [(0.05, jingle(3), 0.22), (1.3, jingle(7), 0.2), (K.L(5) + 1.0, jingle(6, 0.1), 0.16), (t_lap + 0.1, jingle(6, 0.09), 0.16),
                    (K.L(6) + 0.45, S.whoosh(0.5, 500, 6000, 4), 0.3), (K.L(6) + T_PASS[0], jingle(7), 0.3), (t_end, jingle(5), 0.2)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1000, '#ff4f5e', '#2a0a4a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    globe(T, 330, 1230, 340, 0.5); streak(T, -60, 300, 820, 85)
    placed(T, 400, 820, -0.06, False, lambda: sleigh(T, 350, 820, 0.76, 0.3, 2))
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=780, y=1930, s=1.05))
    big_text(c, 'SANTA SPEED?!', 540, 240, 150, hl=0, hl_col='#ffd43b', max_w=1010)
    big_text(c, '6 MILLION MPH', 540, 410, 140, max_w=1010)
    emoji_burst(c, 250, 1640, 200, '14 SEC LAP!', '#1f8a5a', -0.12)
