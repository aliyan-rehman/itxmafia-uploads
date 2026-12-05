# SPINE: Kiko jumps into a tunnel straight through the Earth, so gravity speeds her up to ~18,000 mph at the core and then
# slows her to a perfect stop at the far side 38 minutes later - and then she falls back, again and again (the loop).
"""EP39 - What happens if YOU fall through the Earth? (Short, FORMATS.md §4d 'YOU' EXTREME, WHAT IF style, no portal)
Topic family: Earth / gravity physics (new for this week). Yesterday's Shorts: snow / winter weather, animals / evolution,
and today's 02:30 Short was food / radiation (bananas).
Experiment (one variable): first §4d 'YOU EXTREME' Short (second-person physical what-if with one giant image, title
'What Happens If YOU...'), frame 0 = Kiko mid-fall inside a cut-away Earth. Loop ending is built into the physics: she
falls back forever, so the last frame (Kiko jumping in again) flows into frame 0.
Gate score: curiosity 5 (would you come out the other side?), relatable 3, visual 5 (cut-away Earth, Kiko falling, speed
gauge), fact certainty 4 (AJP 2015 paper + Live Science + Science News + Wikipedia; idealised airless tunnel stated
honestly), freshness 3 (classic puzzle, our angle = the newer 38-minute answer + 'forever pendulum' loop) = 20/25.
Facts (checked, 2+ sources each):
- Falling through a straight tunnel along Earth's diameter, with no air and no friction, takes about 38 min 11 s using
  Earth's real density (Klotz, McGill University, American Journal of Physics 83, 231, March 2015); the classic
  uniform-density answer (Cooper 1966) is about 42 min (Live Science 2015; arXiv:1308.1342; Wikipedia 'Gravity train').
- You speed up all the way to the centre, then gravity slows you so you stop right at the far opening; peak speed
  about 8 km/s, ~17,900 mph (~29,000 km/h) (Klotz quoted in Live Science; arXiv:1308.1342 'near 8 km/s').
- Without air or friction you would swing back and forth like a pendulum (Live Science; arXiv:1308.1342: oscillation).
- With air inside, drag would make it take about 1.8 years just to reach the centre and you'd never reach the other
  side; with rail friction only you'd end up stuck at the centre (Science News 2016, Concannon & Giordano, arXiv:1606.01852).
- No one could really dig this: the deepest hole ever dug is about 12 km (Kola) - not used in the script.
Sources: Live Science (2015), American Journal of Physics (Klotz 2015, arXiv:1308.1342), Science News (2016),
Wikipedia 'Gravity train'.
No real people, no brands."""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Wait. What if I jump into a hole straight through the Earth?",
         cap="Wait... what if I JUMP into a hole straight through the EARTH?!", gap=0.2),
    dict(who=N, text="With no air inside, gravity pulls you faster and faster toward the center.",
         cap="With NO AIR inside, gravity pulls you FASTER and FASTER toward the center.", gap=0.1),
    dict(who=N, text="At the core, you're zooming at about eighteen thousand miles an hour!",
         cap="At the core you're zooming at about 18,000 MPH (29,000 km/h)!", gap=0.2),
    dict(who=K_, text="So I fly out the other side?", cap="So I FLY OUT the other side?!", gap=0.15),
    dict(who=N, text="Almost! Gravity slows you down, and you stop right at the top, just thirty-eight minutes later.",
         cap="ALMOST! Gravity slows you down... you stop right at the top, just 38 MINUTES later.", gap=0.15),
    dict(who=N, text="Miss the edge? You fall back. And back again. Forever!",
         cap="Miss the edge? You fall BACK. And back again. FOREVER!", gap=0.25),
    dict(who=K_, text="Would you jump in? Comment below. A new parallel world, every day.",
         cap="Would YOU jump in? Comment below. A new parallel world, every day.", gap=1.3),
]
META = dict(
    id='ep39_fall_through_earth', loop=True, our_set='park', par_set='park', our_palette=OUR, par_palette=PAR,
    title="What Happens If YOU Fall Through the EARTH? \U0001F300 #Swirlverse",
    description=("What happens if you jump into a hole straight through the Earth? In an airless tunnel, gravity pulls you "
                 "faster and faster toward the center, where you'd zoom at about 18,000 mph (8 km/s, ~29,000 km/h). Then "
                 "gravity slows you down and you stop right at the other side, about 38 minutes later (a 2015 physics paper "
                 "using Earth's real density; the old answer was 42 minutes). Miss the edge and you fall back... forever, "
                 "like a pendulum! \U0001F30D\n"
                 "Honest catch: with air in the tunnel, drag would make it take over a year just to reach the center, and "
                 "nobody can dig a hole this deep.\n"
                 "Would YOU jump in? Comment below \U0001F447\n\n"
                 "Sources: American Journal of Physics (Klotz 2015, McGill University), Live Science, Science News, "
                 "'Gravity train'.\n\n"
                 "#shorts #science #whatif #earth #gravity #physics #swirlverse"),
    tags=['what if you fell through the earth', 'hole through the earth', 'fall through the earth', 'gravity tunnel',
          'gravity train', 'what if', 'what happens if', 'earth core', 'physics', 'science facts', 'science shorts',
          'swirlverse', 'animation'],
    topic='what happens if you fall through the earth / gravity tunnel (airless straight tunnel through the centre: ~38 min with real density - Klotz 2015 AJP, ~42 min uniform; peak ~8 km/s ~18,000 mph at the core; stop at the far side then oscillate like a pendulum; with air you would take ~1.8 years to reach the centre)',
    category='Earth / gravity physics',
    hook='K.punch FALL THROUGH EARTH?! cut-away Earth with Kiko mid-fall at frame 0 -> Kiko at the edge of a deep hole in the park -> one continuous cut-away fall: speed gauge climbs to 18,000 MPH at the glowing core -> Kiko excited -> she slows to a stop at the far side, 38 MIN clock -> time-lapse pendulum BACK... AND BACK... FOREVER! -> punch frame rebuilt with YES! / NO WAY! poll chips (loop=True)',
)
DROPS = []

SPACE = ('#2a2f7a', '#07081c')
OCEAN, LAND = '#3a9be8', '#5cc46b'
CRUST, MANTLE, OUTER, INNER = '#a0603a', '#ff7a2e', '#ffb43b', '#fff0a0'

# ------------------------------------------------------------------ props
def stars(T, t, n=40, seed=3):
    for i in range(n):
        x = (i*137.5 + seed*91) % 1080; y = (i*251.3 + seed*53) % 1920
        r = 3 + (i % 3)*2
        T.dot(x, y, r*(0.8 + 0.2*math.sin(t*3 + i)), '#ffffff')

def earth_cut(T, t, x, y, R, tunnel=True):
    """cut-away Earth: ocean + land rim, crust, mantle, outer core, glowing inner core, plus a straight tunnel"""
    T.glow(x, y, R*1.05, '#7fd0ff', rings=((1.12, 0.18),))
    T.shape(ellipse_pts(x, y, R, R, 64), OCEAN, shadow='#2b6aa3', lw=9)
    for a0, a1 in ((0.35, 1.2), (2.2, 2.9), (3.6, 4.4), (5.0, 5.7)):          # continents on the rim
        pts = ellipse_pts(x, y, R, R, 18, a0, a1) + ellipse_pts(x, y, R*0.93, R*0.93, 18, a1, a0)[::-1][::-1]
        pts = ellipse_pts(x, y, R, R, 18, a0, a1) + list(reversed(ellipse_pts(x, y, R*0.93, R*0.93, 18, a0, a1)))
        T.shape(pts, LAND, lw=5)
    T.shape(ellipse_pts(x, y, R*0.92, R*0.92, 64), CRUST, lw=7)
    T.shape(ellipse_pts(x, y, R*0.86, R*0.86, 64), MANTLE, shadow='#e0561e', lw=7)
    T.shape(ellipse_pts(x, y, R*0.55, R*0.55, 64), OUTER, shadow='#f09020', lw=7)
    T.glow(x, y, R*0.3*(1 + 0.04*math.sin(t*6)), '#fff6c0', rings=((1.5, 0.25), (1.2, 0.35)))
    T.shape(ellipse_pts(x, y, R*0.27, R*0.27, 48), INNER, lw=7)
    if tunnel:
        w = R*0.1
        T.shape(rect(x - w, y - R - 6, 2*w, 2*R + 12), '#1d1420', lw=0, line=False, alpha=0.88)
        T.stroke([(x - w, y - R), (x - w, y + R)], lw=4, col='#5a5a70')
        T.stroke([(x + w, y - R), (x + w, y + R)], lw=4, col='#5a5a70')

def faller(K, T, t, x, y, s, up=False, emo='excited'):
    """tiny Kiko inside the tunnel, feet first, arms up, with speed lines"""
    K.kiko(T, t, **pose(emo, 'arms_up', x=x, y=y + 330*s, s=s, rot=(math.pi if up else 0.0), o=0.6))

def speed_lines(T, t, x, y, h, up=False, k=1.0):
    if k <= 0.05: return
    for i in range(4):
        dx = (-1)**i*(28 + 10*i)
        off = ((t*900*(1 if not up else -1)) + i*70) % 200
        yy = y - (h + off) if not up else y + (h + off)
        T.stroke([(x + dx, yy), (x + dx, yy - 120*k*(1 if not up else -1))], lw=7, col='#ffffff', alpha=0.85)

def gauge(T, t, x, y, v, top=18000, k=1.0, unit='MPH'):
    """speed gauge card: needle + big number"""
    if k <= 0.02: return
    c = T.c
    T.shape(rect(x - 200*k, y - 150*k, 400*k, 300*k), '#141026', shadow='#0b0818', lw=8)
    cx_, cy_ = x, y + 40*k
    for i in range(11):
        a = math.pi + i*math.pi/10
        T.stroke([(cx_ + 120*k*math.cos(a), cy_ + 120*k*math.sin(a)), (cx_ + 150*k*math.cos(a), cy_ + 150*k*math.sin(a))], lw=6, col='#ffffff')
    a = math.pi + math.pi*clamp(v/top) + 0.03*math.sin(t*40)*clamp(v/top)
    T.stroke([(cx_, cy_), (cx_ + 140*k*math.cos(a), cy_ + 140*k*math.sin(a))], lw=11, col='#ff3d4e')
    T.dot(cx_, cy_, 16*k, '#ffd43b')
    label(c, '{:,}'.format(int(round(v/100.0)*100)), x, y - 80*k, 78*k, '#ffd43b', 0, 1.0)
    label(c, unit, x, y + 110*k, 48*k, '#ffffff', 0, 1.0, FONT, 8)

def clock(T, t, x, y, r, mins, k=1.0):
    if k <= 0.02: return
    T.shape(ellipse_pts(x, y, r*k, r*k), '#fff6dc', lw=9)
    for i in range(12):
        a = i*math.pi/6
        T.stroke([(x + r*0.8*k*math.cos(a), y + r*0.8*k*math.sin(a)), (x + r*0.92*k*math.cos(a), y + r*0.92*k*math.sin(a))], lw=6, col='#1d1420')
    am = -math.pi/2 + 2*math.pi*mins/60.0
    T.shape(ellipse_pts(x, y, r*0.85*k, r*0.85*k, 40, -math.pi/2, am) + [(x, y)], '#ffb13b', lw=0, line=False, alpha=0.6)
    T.stroke([(x, y), (x + r*0.75*k*math.cos(am), y + r*0.75*k*math.sin(am))], lw=9, col='#e0303a')
    T.dot(x, y, 10*k, '#1d1420')

def earth_hero(T, t, x, y, k):
    """punch hero: cut-away Earth, Kiko mid-fall just above the core, speed lines"""
    stars(T, t)
    earth_cut(T, t, x, y + 40, 400*k)
    fy = y + 40 - 190*k
    speed_lines(T, t, x, fy - 50, 40)
    faller(_K[0], T, t, x, fy, 0.24*k, emo='shock')

_K = [None]

# ------------------------------------------------------------------ shots
def sh_edge(K, T, t, u):
    """park: a deep round hole in the grass, Kiko peeks over the edge, Nova next to it"""
    T.cx, T.cy, T.z = 540, 1050, 1.1 - 0.06*ease(u/2.0)
    K.world(T, t, False)
    T.shape(ellipse_pts(540, 1620, 230, 70), '#3a2a1e', lw=9)
    T.shape(ellipse_pts(540, 1632, 200, 54), '#0d0a12', lw=0, line=False)
    for i in range(3):                                        # little dirt mounds
        T.shape(ellipse_pts(300 + i*240, 1700 + (i % 2)*20, 60, 26), '#8a5a3a', lw=6)
    K.nova(T, t, **pose('excited', 'finger_up', x=880))
    K.kiko(T, t, **pose('excited', 'point', x=230, look=(0.8, 0.5)))
    label(T.c, 'HOLE THROUGH', 540, 300, 115, '#ffffff', -0.04, 1.0)
    label(T.c, 'THE EARTH?!', 540, 440, 125, '#ffd43b', 0.03, 1.0)

def fall_pos(f):
    """f in 0..1 over a half swing (top -> bottom): simple harmonic, y=-cos, speed=sin"""
    return -math.cos(math.pi*f), math.sin(math.pi*f)

def make_fall(K, t_a, t_b, f_a, f_b, ex=540, ey=920, R=490):
    """one continuous cut-away shot: Kiko moves from fraction f_a to f_b of the top->bottom swing between t_a and t_b"""
    def fn(K, T, t, u):
        T.cx, T.cy, T.z = 540, 960, 1.0
        c = T.c
        g = cairo.RadialGradient(540, 900, 80, 540, 900, 1300)
        g.add_color_stop_rgb(0, *hexc(SPACE[0])[:3]); g.add_color_stop_rgb(1, *hexc(SPACE[1])[:3]); c.set_source(g); c.paint()
        stars(T, t)
        earth_cut(T, t, ex, ey, R)
        p = clamp((t - t_a)/(t_b - t_a))
        f = f_a + (f_b - f_a)*p
        yy, v = fall_pos(f)
        fy = ey + R*0.95*yy
        speed_lines(T, t, ex, fy - 40, 50, k=v)
        faller(K, T, t, ex, fy, 0.24, emo=('excited' if v > 0.25 else 'happy'))
        if f_a < 0.05 and f < 0.42:
            label(c, 'NO AIR!', 850, 470, 64, '#7fd0ff', 0.06, back((u - 0.4)/0.3, 1.5), FONT, 10)
        gauge(T, t, 850, 1520, 18000*v if v < 0.985 else 18000, k=0.8)
        if 0.47 < f < 0.6:
            label(c, '18,000 MPH!', 540, 300, 130, '#ffd43b', -0.04, 1.0)
            label(c, '29,000 KM/H', 540, 430, 70, '#ffffff', 0.02, 1.0, FONT, 10)
        if f_b > 0.99 and p > 0.97:
            label(c, 'STOP!', 540, 1530, 120, '#7dff9a', 0.04, back((t - t_b + 0.01)/0.25 + 1.0, 1.6))
        if f_b > 0.99:
            clock(T, t, 220, 1500, 95, 38*clamp(f*1.02))
            label(c, '%d MIN' % int(38*clamp(f*1.02)), 220, 1650, 66, '#ffffff', 0, 1.0, FONT, 10)
    return fn

def sh_pendulum(K, T, t, u):
    """time-lapse: Kiko swings back and forth through the planet, trail + counter"""
    T.cx, T.cy, T.z = 540, 960, 1.0 - 0.04*ease(u/2.5)
    c = T.c
    g = cairo.RadialGradient(540, 900, 80, 540, 900, 1300)
    g.add_color_stop_rgb(0, *hexc(SPACE[0])[:3]); g.add_color_stop_rgb(1, *hexc(SPACE[1])[:3]); c.set_source(g); c.paint()
    stars(T, t)
    ex, ey, R = 540, 1110, 470
    earth_cut(T, t, ex, ey, R)
    ph = u*2.6
    yy = -math.cos(ph); v = math.sin(ph)
    fy = ey + R*0.95*yy
    T.stroke([(ex + 70, ey - R*0.9), (ex + 70, ey + R*0.9)], lw=8, col='#ffd43b', alpha=0.6)
    T.shape([(ex + 50, ey - R*0.9 + 40), (ex + 90, ey - R*0.9 + 40), (ex + 70, ey - R*0.9)], '#ffd43b', lw=4)
    T.shape([(ex + 50, ey + R*0.9 - 40), (ex + 90, ey + R*0.9 - 40), (ex + 70, ey + R*0.9)], '#ffd43b', lw=4)
    speed_lines(T, t, ex, fy - 40, 50, up=(v < 0), k=abs(v))
    faller(K, T, t, ex, fy, 0.22, emo='happy')
    swings = int(ph/math.pi)
    words = ['BACK...', 'AND BACK...', 'FOREVER!']
    for i, w in enumerate(words):
        label(c, w, 540, 220 + i*110, 95, ('#ffffff', '#ffd43b', '#ff4fa3')[i], (-0.04, 0.03, -0.03)[i], back((u - 0.2 - i*0.6)/0.3, 1.6))
    label(c, '(NO AIR, NO FRICTION)', 540, 560, 44, '#ffffff', 0, back((u - 0.5)/0.3, 1.4), FONT, 10)

def shots(K):
    _K[0] = K
    PUNCH_BG = SPACE
    K.punch(0.0, 'JUMP IN?!', sub='A HOLE THROUGH EARTH!', hero=earth_hero, bg=PUNCH_BG)
    K.custom(1.2, sh_edge, sfx='swoop')
    K.custom(K.L(1), make_fall(K, K.S(1), K.E(2) - 0.3, 0.0, 0.5), sfx='whistle_down' if False else 'swoop')
    K.kcu(K.L(3), par=False, emo='excited', gest='arms_up')
    K.custom(K.L(4), make_fall(K, K.S(4), K.E(4) - 0.6, 0.5, 1.0), sfx='swoop')
    K.custom(K.L(5), sh_pendulum, sfx='whistle_up')
    # LOOP ending: rebuild the punch frame; zoom/shake runs backwards so the last frame == frame 0; poll chips bottom-left
    t_end = K.L(6)
    K.punch(t_end, 'JUMP IN?!', sub='A HOLE THROUGH EARTH!', hero=earth_hero, bg=PUNCH_BG)
    t_shot, f_punch = K.edl[-1]
    def loop_shot(T, t):
        back_t = t_shot + min(1.5, max(0.0, K.TOTAL - 1.0/30 - t))
        f_punch(T, back_t)
        u = t - t_shot
        poll_chip(T.c, 270, 1430, 'YES!', '#ff4fa3', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 270, 1570, 'NO WAY!', '#3a8fd8', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t_shot, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22), (K.S(2) - 0.2, 'whoosh' if False else 'swoop', 0.2)]

def thumbnail(c, K):
    """'FALL THROUGH EARTH?!' + cut-away Earth with Kiko mid-fall (as in the video) + '38 MIN!' sticker + shocked Kiko"""
    _K[0] = K
    burst(c, W, H, 540, 1100, '#cfe8ff', '#1d1f6a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    earth_cut(T, 0.3, 540, 1080, 420)
    faller(K, T, 0.3, 540, 1080 - 200, 0.26, emo='shock')
    speed_lines(T, 0.3, 540, 1080 - 240, 40)
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=830, y=2000, s=0.85, look=(-0.4, -0.4)))
    big_text(c, 'FALL THROUGH', 540, 230, 140, max_w=1010)
    big_text(c, 'THE EARTH?!', 540, 400, 160, hl=1, hl_col='#ffd84a', max_w=1010)
    emoji_burst(c, 220, 1650, 110, '38 MIN!', '#ff4f6a', -0.1)
