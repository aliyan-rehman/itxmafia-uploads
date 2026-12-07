# SPINE: Kiko licks a frozen metal pole, so the metal drains her tongue's heat faster than blood can bring it back,
# so her spit freezes into tiny ice hooks and she is STUCK, until warm water melts the ice and she pops free.
"""EP41 - Why does your tongue STICK to a frozen pole? (Short, WHY format, 8th WHY)
Format: WHY (everyday winter mystery). Mandatory K.punch frame-0 hook ('STUCK?!' with Kiko's tongue already frozen to a
frosty lamppost, fully visible at 0.0 s) and a seamless loop (last frame = frame 0). No portal.
Topic family: winter physics / heat (conduction + freezing). Yesterday's two Shorts were Earth gravity (fall through the
Earth) and animals / sleep (sleep ladder), so this is a different family. December + US prime time (07:30 PKT): a classic
American winter dare, with a brand-new 2026 lab angle (84 pig tongues, NTNU).
Experiment (one variable): HOOK = the main character is already IN the problem at frame 0 (Kiko stuck to the pole),
instead of a claim card with Kiko reacting next to a hero object.
Gate score: curiosity 5 ('why does it grab you?!'), relatable 4 (every snowy-country kid has heard the dare),
visual 5 (tongue on a frosty pole, heat arrows, ice hooks, warm-water release), fact certainty 4 (Live Science / Cornell,
Wonderopolis, Alberta Health, NTNU via EurekAlert + Discover, Univ. of Illinois Physics Van), freshness 4 (2026 pig-tongue
study is new; few Shorts explain the ice hooks) = 22/25.
Facts (checked, 2+ sources each):
- Metal conducts heat much better than your tongue (up to ~400x), so it takes heat faster than your blood can replace it;
  the tongue's moisture freezes below 32 F / 0 C (Live Science quoting Frank DiSalvo, Cornell; Wonderopolis).
- The water freezes inside tiny pores and surface bumps of the tongue and the pole, locking them together
  (Live Science; Wonderopolis: grooves and crevices).
- Wood conducts heat far worse than metal, which is why metal feels colder than wood at the same temperature
  (University of Illinois Physics Van; Live Science on conduction) -> the spit on wood stays wet and doesn't lock.
- Don't pull: NTNU (Norway) researchers stuck 84 pig tongues to a frozen metal lamppost; in 54% of the tests pulling tore
  part of the tongue; the highest risk was between -5 and -15 C (23 to 5 F) (EurekAlert / NTNU release 5 Mar 2026;
  Discover Magazine 2026; Head & Face Medicine).
- What to do: don't pull; pour warm water on the metal and the stuck part, or breathe warm air on it; call for help if
  it won't come free (Alberta Health Services MyHealth; Live Science; Wonderopolis).
Sources: Live Science, Wonderopolis (National Center for Families Learning), Alberta Health Services MyHealth,
EurekAlert / NTNU 2026 (Jarmund et al., Head & Face Medicine), Discover Magazine, University of Illinois Physics Van.
No real people, no brands, no movie references (original street, plain lamppost)."""
import math
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Help! My tongue is stuck to the pole!", cap="HELP! My tongue is STUCK to the pole!", gap=0.15),
    dict(who=N, text="Cold metal steals heat from your tongue, way faster than your blood can warm it back up.",
         cap="Cold METAL steals heat from your tongue, way faster than your blood can warm it back up!", gap=0.15),
    dict(who=N, text="So your spit freezes into tiny ice hooks, and they lock your tongue to the metal.",
         cap="So your SPIT freezes into tiny ICE HOOKS... and they LOCK your tongue to the metal!", gap=0.15),
    dict(who=K_, text="But the wooden fence didn't grab me!", cap="But the WOODEN fence didn't grab me!", gap=0.1),
    dict(who=N, text="Wood moves heat super slowly, so your spit stays wet.",
         cap="WOOD moves heat super slowly, so your spit stays WET.", gap=0.15),
    dict(who=N, text="Never pull! Scientists stuck eighty-four pig tongues to a frozen lamppost, and pulling tore them in over half the tests.",
         cap="NEVER PULL! Scientists stuck 84 pig tongues to a frozen lamppost... pulling tore them in over HALF the tests!", gap=0.15),
    dict(who=N, text="Pour warm water on it, and the ice lets go.", cap="Pour WARM water on it... and the ice lets go!", gap=0.15),
    dict(who=K_, text="Ever been stuck? Comment below, and send this to the friend who would lick it!",
         cap="Ever been stuck? Comment below... and send this to the friend who would LICK it!", gap=1.3),
]
SNOW = palette(OUR, sky=bands('#7fa6cf', '#e6f0fa'), sun=False)
META = dict(
    id='ep41_tongue_frozen_pole', loop=True, our_set='street', par_set='street', our_palette=SNOW, par_palette=PAR,
    title="Why Does Your Tongue STICK to a Frozen Pole? \U0001F300 #Swirlverse",
    description=("Why does your tongue stick to a frozen metal pole? Metal moves heat up to about 400 times better than "
                 "your tongue, so it pulls the heat out faster than your blood can bring it back. The wet spit freezes "
                 "into tiny bits of ice inside the bumps of your tongue and the metal, and that ice locks them together. "
                 "Wood moves heat very slowly, so your spit stays wet and nothing sticks. ❄️\n"
                 "Never pull! In a 2026 study in Norway, scientists stuck 84 pig tongues to a frozen lamppost, and pulling "
                 "tore part of the tongue in 54% of the tests. Pour warm (not hot) water on the metal and the tongue, and "
                 "get help if it won't come free.\n"
                 "Ever been stuck? Comment below \U0001F447\n\n"
                 "Sources: Live Science (Cornell's Frank DiSalvo), Wonderopolis, Alberta Health Services MyHealth, "
                 "NTNU / EurekAlert 2026 (Head & Face Medicine), Discover Magazine, University of Illinois Physics Van.\n\n"
                 "#shorts #science #winter #physics #funfacts #whyfacts #swirlverse"),
    tags=['tongue stuck to pole', 'why does your tongue stick to frozen metal', 'frozen pole', 'tongue stuck to metal',
          'winter science', 'heat conduction', 'why facts', 'science facts', 'physics for kids', 'science shorts',
          'christmas science', 'swirlverse', 'animation'],
    topic='why does your tongue stick to a frozen pole / tundra tongue (metal conducts heat up to ~400x better than the tongue - Live Science/Cornell, Wonderopolis; saliva freezes below 0 C in tiny pores and bumps = ice lock; wood conducts heat poorly so spit stays wet - Illinois Physics Van; NTNU 2026: 84 pig tongues on a frozen lamppost, pulling tore tissue in 54% of tests, worst -5 to -15 C; fix: warm water, do not pull - Alberta Health)',
    category='winter physics / heat (conduction, freezing)',
    hook='K.punch STUCK?! with Kiko already frozen to a frosty lamppost at frame 0 -> snowy street, Nova runs in -> board: heat arrows pour from tongue into metal, UP TO 400x, tongue edge turns blue -> close-up: spit layer freezes into ICE HOOKS in the bumps -> Kiko: wooden fence? -> split METAL (ice, STUCK!) vs WOOD (wet, FINE!) -> DON\'T PULL! 84 pig tongues, 54% TORN stat -> warm water pour, ice melts, POP free -> punch frame rebuilt with YES, ONCE! / NEVER! poll chips (loop=True, last frame = frame 0)',
)
DROPS = []

STEEL, STEEL2, STEEL3 = '#aeb8c8', '#7d889c', '#dfe7f2'
TONGUE, TONGUE2 = '#ff6f8e', '#d94a6c'
ICE, ICE2 = '#e8f8ff', '#9fdcff'
HEAT = '#ff5a3c'

# ------------------------------------------------------------------ props
def snow(T, t, n=40, seed=5, x0=-60, x1=1140):
    for i in range(n):
        r = ((i*7919 + seed*131) % 997)/997.0
        q = ((i*104729 + seed*17) % 991)/991.0
        x = x0 + (x1 - x0)*r + 30*math.sin(t*1.3 + i)
        y = (q*2100 + tq(t)*(60 + 40*r)) % 2100 - 90
        T.dot(x, y, 5 + 6*r, '#ffffff')

def snow_ground(T):
    T.shape([(-1500, 1265)] + [(x, 1250 + 14*math.sin(x/90)) for x in range(-1500, 2600, 60)] + [(2580, 3600), (-1500, 3600)],
            '#f4f9ff', shadow='#cfe2f5', shade_dir=(0, 1), shade_w=0.25, lw=7)

def pole(T, x, top, bot, w=46, frost=1.0, lamp=True):
    """plain metal lamppost (no brand), with frost patches"""
    T.shape(rect(x - w, top, 2*w, bot - top), STEEL, shadow=STEEL2, shade_dir=(1, 0), shade_w=0.35, lw=8)
    T.flat(rect(x - w*0.55, top + 10, w*0.28, bot - top - 20), STEEL3, alpha=0.8)
    for k in range(int(6*frost)):
        fy = top + 80 + k*((bot - top - 160)/6.0)
        T.shape(ellipse_pts(x - w*0.2 + (k % 2)*w*0.5, fy, w*0.45, 18), ICE, lw=4, alpha=0.9)
    if lamp:
        T.shape([(x - 10, top), (x - 10, top - 120), (x + 150, top - 160), (x + 150, top - 130), (x + 10, top - 95), (x + 10, top)], STEEL, shadow=STEEL2, lw=7)
        T.shape([(x + 100, top - 140), (x + 200, top - 140), (x + 180, top - 95), (x + 120, top - 95)], '#5c6478', lw=7)
        T.shape(ellipse_pts(x + 150, top - 90, 34, 16), '#fff3b0', lw=5)
        T.shape(ellipse_pts(x + 150, top - 168, 70, 20), '#ffffff', lw=5)   # snow cap on the lamp

def crystals(T, x, y, r, n=5, seed=1, k=1.0):
    if k <= 0: return
    for i in range(n):
        a = i*2.4 + seed
        cx, cy = x + r*math.cos(a)*0.8, y + r*math.sin(a)*0.6
        s = (10 + 8*((i*37 + seed) % 5)/5.0)*k
        for j in range(3):
            b = j*math.pi/3
            T.stroke([(cx - s*math.cos(b), cy - s*math.sin(b)), (cx + s*math.cos(b), cy + s*math.sin(b))], lw=4, col='#ffffff')

def stuck_pose(emo='shock', gest='arms_up', free=0.0, **kw):
    return pose(emo, gest, face=-1, look=(0.5, 0.2), lean=0.06*(1 - free), o=0.45*(1 - free) + 0.1, nod=0, **kw)

def kiko_stuck(K, T, t, x, y, s=1.0, emo='shock', gest='arms_up', stuck=1.0, free=0.0, extra=None, jit_on=True):
    """Kiko facing left, tongue out and frozen to a pole on her left. free (0..1) pulls the tongue back in.
    Returns the pole x."""
    P = stuck_pose(emo, gest, free, x=x, y=y, s=s,
                   jit=(jitter(t, 4) if jit_on and emo in ('shock', 'worried') and free < 0.5 else 0))
    if extra: P.update(extra)
    Q = Pose(P)
    HY = -520*(1 + 0.012*math.sin(t*3))
    mx, my = Q.p(5, HY + 100)
    px = mx - 150*s
    pole(T, px, y - 1100*s, y + 40, w=40*s + 6, frost=1.0)
    K.kiko(T, t, **P)
    # tongue: from the mouth down-left onto the pole
    L = (1 - ease(free))
    if L > 0.02:
        ex, ey = mx - (150*s - 34*s)*L, my + 46*s*L
        pts = [(mx + 8*s, my - 6*s), (mx - 20*s, my - 4*s), (ex + 6*s, ey - 22*s), (ex - 4*s, ey - 18*s), (ex - 8*s, ey + 6*s),
               (ex, ey + 22*s), (mx - 20*s, my + 26*s), (mx + 8*s, my + 18*s)]
        T.shape(pts, TONGUE, shadow=TONGUE2, shade_dir=(0, 1), shade_w=0.3, lw=7*s)
        T.stroke([(mx - 4*s, my + 8*s), ((mx + ex)/2, (my + ey)/2 + 4*s)], lw=4*s, col=TONGUE2)
        if stuck > 0 and free < 0.3:
            crystals(T, ex - 10*s, ey, 36*s, 5, 3, stuck)
            T.shape(ellipse_pts(ex - 14*s, ey, 16*s, 26*s), ICE, lw=4, alpha=0.85)
    return px

# ------------------------------------------------------------------ shots
def stuck_hero(T, t, x, y, k):
    """punch hero: snow + thermometer (Kiko + pole are drawn by the punch overlay)"""
    snow(T, t, 26, 2)
    tx, ty = 170, 960
    T.shape(rect(tx - 34, ty - 300, 68, 380), '#ffffff', lw=8)
    T.shape(ellipse_pts(tx, ty + 110, 62, 62), '#3a8fd8', lw=8)
    T.flat(rect(tx - 16, ty - 40, 32, 150), '#3a8fd8')
    for i in range(6): T.stroke([(tx + 10, ty - 260 + i*55), (tx + 30, ty - 260 + i*55)], lw=5, col='#1d1420')
    label(T.c, '-10°C', tx, ty - 360, 64, '#9fdcff', 0, 1)
    label(T.c, '14°F', tx, ty + 230, 56, '#ffffff', 0, 1)

PUNCH_BG = ('#3aa0ff', '#0b1838')

def punch_overlay(K, T, t, u):
    """re-draw the punch camera and put Kiko frozen to the pole on top of the punch background"""
    sh = 6*math.sin(u*40)*math.exp(-u*3)
    T.cx, T.cy, T.z = 540 + sh, 960, 1.0 + 0.03*min(u, 1.5)
    T.flat(rect(-600, 1560, 2400, 900), '#f4f9ff', alpha=0.9)
    kiko_stuck(K, T, t, 760, 1900, 1.0, 'shock', 'arms_up', jit_on=False)
    T.cx, T.cy, T.z = 540, 960, 1.0

def sh_street(K, T, t, u):
    """snowy street: Kiko stuck to the lamppost, Nova runs in from the left"""
    T.cx, T.cy, T.z = 560, 1080, 1.12 - 0.08*ease(u/1.6)
    K.world(T, t, False); snow_ground(T)
    nx = -150 + 380*ease(u/0.9)
    K.nova(T, t, **pose('shock', 'arms_up', x=nx, y=1640, s=0.85, face=1, look=(0.6, 0)))
    kiko_stuck(K, T, t, 860, 1660, 0.85, 'shock', 'arms_up')
    snow(T, t, 40, 4)

def tongue_block(T, x, y, w, h, cool=0.0):
    col = mixc(TONGUE, '#8fb8ff', cool)
    T.shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, shadow=mixc(TONGUE2, '#6a8fd8', cool), shade_dir=(0, 1), shade_w=0.25, lw=8)

def sh_heat(K, T, t, u):
    """board: tongue (left) touching metal (right); heat arrows race into the metal; tongue edge cools blue"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.02*u
    board(T, t, '#14233f', '#1d3157')
    tongue_block(T, 90, 760, 450, 520, cool=0.0)
    cool = 0.75*ease((u - 0.8)/2.0)
    T.shape(rect(400, 760, 140, 520), mixc(TONGUE, '#9fd0ff', cool), lw=0, line=False)
    T.shape(rect(540, 680, 450, 680), STEEL, shadow=STEEL2, shade_dir=(1, 0), shade_w=0.3, lw=8)
    T.flat(rect(600, 700, 40, 640), STEEL3, alpha=0.7)
    label(T.c, 'TONGUE', 315, 700, 70, '#ffb3c4', -0.03, 1, FONT, 10)
    label(T.c, 'METAL', 765, 620, 70, '#dfe7f2', 0.03, 1, FONT, 10)
    for i in range(7):                 # heat flowing out of the tongue into the metal, fast
        ph = (u*1.4 + i/7.0) % 1.0
        yy = 800 + i*70
        x0 = 180 + 700*ph
        a = 1.0 - max(0, (ph - 0.75)/0.25)
        T.stroke([(x0, yy), (x0 + 70, yy)], lw=16, col=HEAT, alpha=a)
        T.shape([(x0 + 70, yy - 22), (x0 + 108, yy), (x0 + 70, yy + 22)], HEAT, lw=5, alpha=a)
    # blood (slow) bringing heat back from the left
    for i in range(3):
        ph = (u*0.35 + i/3.0) % 1.0
        T.shape(ellipse_pts(110 + 220*ph, 1310, 26, 18), '#e0303a', lw=5)
    label(T.c, 'BLOOD: TOO SLOW', 300, 1390, 60, '#ff8fa3', 0, back((u - 1.2)/0.3, 1.4), FONT, 10)
    label(T.c, 'HEAT THIEF!', 540, 330, 130, HEAT, -0.04, back((u - 0.15)/0.3, 1.6))
    label(T.c, 'METAL: UP TO 400x', 540, 1490, 90, '#ffd43b', 0.02, back((u - 0.6)/0.3, 1.5))
    label(T.c, 'BETTER AT MOVING HEAT', 540, 1590, 60, '#ffd43b', 0.0, back((u - 0.8)/0.3, 1.5), FONT, 10)

def bumpy(x0, x1, y, amp, n, ph=0.0):
    return [(x0 + (x1 - x0)*i/n, y + amp*math.sin(i*1.9 + ph) + amp*0.6*math.sin(i*3.7 + ph)) for i in range(n + 1)]

def sh_ice(K, T, t, u):
    """macro close-up: bumpy tongue on top, bumpy metal below, the spit layer freezes into ice hooks between them"""
    T.cx, T.cy, T.z = 540, 960, 1.04 - 0.03*u
    board(T, t, '#14233f', '#1d3157')
    top = bumpy(-40, 1120, 930, 34, 18, 0.3)
    bot = bumpy(-40, 1120, 1080, 30, 18, 2.1)
    T.shape([(-40, 520)] + top + [(1120, 520)], TONGUE, shadow=TONGUE2, shade_dir=(0, -1), shade_w=0.25, lw=8)
    f = ease((u - 0.5)/1.6)
    gap = top + list(reversed(bot))
    T.shape(gap, mixc('#7fd0ff', ICE, f), lw=6, alpha=0.95)
    T.shape([(-40, 1480)] + bot + [(1120, 1480)], STEEL, shadow=STEEL2, shade_dir=(0, 1), shade_w=0.3, lw=8)
    if f > 0.05:                      # ice hooks growing into the bumps
        for i in range(1, 18, 2):
            tx, ty = top[i]; bx, by = bot[i]
            k = clamp(f*1.6 - (i % 5)*0.08)
            T.shape([(tx - 34, ty + 4), (tx + 34, ty + 4), ((tx + bx)/2, ty + (by - ty)*0.55*k + 14)], '#ffffff', lw=6)
            T.shape([(bx - 34, by - 4), (bx + 34, by - 4), ((tx + bx)/2, by - (by - ty)*0.55*k - 14)], '#ffffff', lw=6)
        crystals(T, 540, 1005, 300, 7, 2, f)
    label(T.c, 'SPIT', 160, 1005, 64, '#1d3157', 0, 1 - f, FONT, 8)
    label(T.c, 'TONGUE', 540, 640, 80, '#ffffff', -0.02, 1, FONT, 10)
    label(T.c, 'METAL', 540, 1330, 80, '#ffffff', 0.02, 1, FONT, 10)
    label(T.c, 'ICE HOOKS!', 540, 330, 140, ICE2, -0.04, back((u - 1.0)/0.3, 1.6))
    if u > 2.4:
        label(T.c, 'LOCKED!', 540, 1640, 120, '#ff2d55', 0.05, back((u - 2.4)/0.3, 1.8))

def sh_fence(K, T, t, u):
    """Kiko, still stuck, points at a wooden fence behind"""
    T.cx, T.cy, T.z = 640, 1180, 1.35 + 0.04*u
    K.world(T, t, False); snow_ground(T)
    for i in range(7):
        fx = 40 + i*70
        T.shape([(fx - 26, 1500), (fx - 26, 1180), (fx, 1150), (fx + 26, 1180), (fx + 26, 1500)], '#b9824f', shadow='#8f5f35', lw=6)
    T.shape(rect(0, 1240, 500, 30), '#a06c3e', lw=6); T.shape(rect(0, 1400, 500, 30), '#a06c3e', lw=6)
    kiko_stuck(K, T, t, 900, 1700, 0.85, 'confused', 'point', extra=dict(armF=((150, -40), -40)))
    snow(T, t, 24, 6)

def wood_block(T, x, y, w, h):
    T.shape(rect(x, y, w, h), '#c48a55', shadow='#9a6537', shade_dir=(1, 0), shade_w=0.3, lw=8)
    for i in range(5):
        T.stroke([(x + 20, y + 60 + i*h/5.5), (x + w*0.5, y + 40 + i*h/5.5), (x + w - 20, y + 70 + i*h/5.5)], lw=5, col='#9a6537')

def sh_split(K, T, t, u):
    """METAL vs WOOD split: few slow heat arrows into wood, spit stays wet; metal side frozen"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#2a3f66'); T.flat(rect(540, -500, 1100, 3000), '#5a3a26')
    T.stroke([(540, -100), (540, 2100)], lw=10, col='#1d1420')
    # metal side
    tongue_block(T, 60, 700, 220, 360, cool=0.6)
    T.shape(rect(280, 640, 200, 480), STEEL, shadow=STEEL2, lw=8)
    T.shape(rect(266, 720, 30, 300), ICE, lw=4); crystals(T, 280, 870, 90, 5, 1, 1.0)
    for i in range(3):
        ph = (u*1.4 + i/3.0) % 1.0
        T.stroke([(90 + 330*ph, 780 + i*110), (150 + 330*ph, 780 + i*110)], lw=14, col=HEAT, alpha=1 - ph)
    # wood side
    tongue_block(T, 600, 700, 220, 360, cool=0.0)
    wood_block(T, 820, 640, 200, 480)
    for i in range(3):
        ph = (u*0.25 + i/3.0) % 1.0
        T.stroke([(640 + 60*ph, 780 + i*110), (690 + 60*ph, 780 + i*110)], lw=14, col=HEAT, alpha=0.6)
    dripy = 1010 + 60*((u*0.8) % 1)
    T.shape([(812, dripy - 26), (826, dripy), (812, dripy + 14), (798, dripy)], '#7fd0ff', lw=5)
    label(T.c, 'METAL', 270, 420, 100, '#dfe7f2', -0.04, back((u - 0.05)/0.3, 1.5))
    label(T.c, 'WOOD', 810, 420, 100, '#ffd39a', 0.04, back((u - 0.25)/0.3, 1.5))
    label(T.c, 'STUCK!', 270, 1300, 100, '#ff2d55', -0.05, back((u - 0.6)/0.3, 1.7))
    label(T.c, 'STAYS WET!', 810, 1300, 84, '#7dff9a', 0.05, back((u - 1.0)/0.3, 1.7))
    label(T.c, 'SLOW HEAT', 810, 1470, 62, '#ffffff', 0, back((u - 1.3)/0.3, 1.4), FONT, 10)
    label(T.c, 'FAST HEAT', 270, 1470, 62, '#ffffff', 0, back((u - 1.3)/0.3, 1.4), FONT, 10)

def sh_dontpull(K, T, t, u):
    """Kiko about to pull; big red DON'T PULL! then the 84 pig tongues / 54% card"""
    T.cx, T.cy, T.z = 640, 1130, 1.25
    K.world(T, t, False); snow_ground(T)
    tug = 0.5 + 0.5*math.sin(u*9) if u < 1.2 else 0.0
    kiko_stuck(K, T, t, 880 + 14*tug, 1700, 0.85, 'worried', 'hands_head')
    if u > 0.25:
        k = back((u - 0.25)/0.25, 1.8)
        T.cx, T.cy, T.z = 540, 960, 1.0
        c = T.c
        c.save(); c.translate(540, 520); c.rotate(-0.08); c.scale(k, k)
        c.set_source_rgba(*hexc('#ff2d55')); c.set_line_width(20); c.rectangle(-430, -110, 860, 200); c.stroke(); c.restore()
        label(c, "DON'T PULL!", 540, 520, 150*k if k < 1 else 150, '#ff2d55', -0.08, 1)

def sh_study(K, T, t, u):
    """lab card: 84 pig tongues counted, 54% TORN when pulled"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.015*u
    board(T, t, '#2a1f4a', '#3a2e63')
    n = int(84*ease((u - 0.1)/1.1))
    for i in range(84):
        r, cl = divmod(i, 12)
        x, y = 160 + cl*69, 560 + r*62
        on = i < n
        torn = on and u > 1.5 and i < 45   # 45/84 = 54%
        col = '#ff6f8e' if on else '#4a3e70'
        T.shape(ellipse_pts(x, y, 26, 18), col, lw=4)
        if torn: T.stroke([(x - 16, y - 12), (x + 16, y + 12)], lw=5, col='#1d1420')
    label(T.c, '%d PIG TONGUES' % max(n, 1), 540, 360, 96, '#ffb3c4', -0.03, back((u - 0.05)/0.3, 1.5))
    label(T.c, '54%', 540, 1180, 230, '#ff2d55', -0.04, back((u - 1.5)/0.3, 1.7))
    label(T.c, 'TORN WHEN PULLED', 540, 1370, 80, '#ffffff', 0.02, back((u - 1.8)/0.3, 1.5))
    label(T.c, 'NTNU, NORWAY, 2026', 540, 1490, 62, '#c9b8ff', 0, back((u - 2.1)/0.3, 1.4), FONT, 10)

def kettle(T, x, y, tilt):
    cr, sr = math.cos(tilt), math.sin(tilt)
    def R(px, py): return (x + px*cr - py*sr, y + px*sr + py*cr)
    T.shape([R(-80, -70), R(80, -70), R(90, 70), R(-90, 70)], '#ff7a3b', shadow='#d65a1e', lw=7)
    T.shape([R(-80, -40), R(-150, -100), R(-160, -86), R(-90, -10)], '#ff7a3b', lw=6)
    T.stroke([R(60, -60), R(130, -20), R(110, 50)], lw=12, col='#3a3a48')
    T.shape([R(-20, -90), R(20, -90), R(20, -70), R(-20, -70)], '#3a3a48', lw=5)
    return R(-158, -95)

def sh_free(K, T, t, u):
    """Nova pours warm water on the tongue + pole; steam, ice melts, tongue pops free, FREE!"""
    T.cx, T.cy, T.z = 640, 1150, 1.25
    K.world(T, t, False); snow_ground(T)
    fr = ease((u - 1.4)/0.35)
    emo = 'worried' if fr < 0.5 else 'excited'
    px = kiko_stuck(K, T, t, 900, 1700, 0.85, emo, 'arms_up' if fr > 0.5 else 'rest', stuck=1 - ease(u/1.4), free=fr)
    sx, sy = kettle(T, px + 10 - 230, 1010, -0.5 + 0.15*math.sin(u*2))
    if u < 1.6:
        for i in range(9):                     # warm water stream
            k = (i/9.0 + u*2) % 1
            T.dot(sx + (px - 30 - sx)*k + 6*math.sin(i), sy + (1300 - sy)*k*k, 9, '#7fd0ff')
    for i in range(4):                         # steam
        ph = (u*0.8 + i/4) % 1
        T.shape(ellipse_pts(px - 40 + 30*math.sin(i + u*3), 1300 - 220*ph, 26 + 20*ph, 18 + 14*ph), '#ffffff', lw=0, line=False, alpha=0.55*(1 - ph))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'WARM WATER', 540, 330, 110, '#ffb13b', -0.03, back((u - 0.1)/0.3, 1.6))
    if fr > 0.1:
        label(T.c, 'POP! FREE!', 540, 500, 130, '#7dff9a', 0.04, back((u - 1.5)/0.25, 1.8))

def shots(K):
    K.punch(0.0, 'STUCK?!', sub='FROZEN POLE!', hero=stuck_hero, bg=PUNCH_BG, kiko_pose=stuck_pose('shock', 'arms_up', jit=0))
    t_shot, f_punch = K.edl[-1]
    def punch0(T, t):
        # punch draws its own Kiko at x=760; paint our scene over the lower half so only one Kiko shows
        f_punch(T, t)
        punch_overlay(K, T, t, t - t_shot)
        label(T.c, 'STUCK?!', 540, 300, 150, '#ffffff', -0.04, 1.0 + 0.03*math.sin((t - t_shot)*6))
        label(T.c, 'FROZEN POLE!', 540, 470, 80, '#ffd43b', 0.03, 1.0)
    K.edl[-1] = (t_shot, punch0)
    K.custom(1.25, sh_street, sfx='swoop')
    K.custom(K.L(1), sh_heat, sfx='whistle_down')
    K.custom(K.L(2), sh_ice, sfx='pop')
    K.custom(K.L(3), sh_fence, sfx='swoop')
    K.custom(K.L(4), sh_split, sfx='pop')
    K.custom(K.L(5), sh_dontpull, sfx='nope')
    K.custom(K.at(5, 0.30), sh_study, sfx='pop')
    K.custom(K.L(6), sh_free, sfx='bubble')
    K.sfx += [(K.L(6) + 1.5, 'pop2', 0.26)]
    # LOOP ending: rebuild the punch frame; it eases back to its exact frame-0 state at the end, poll chips bottom-left
    t_end = K.L(7)
    K.punch(t_end, 'STUCK?!', sub='FROZEN POLE!', hero=stuck_hero, bg=PUNCH_BG, kiko_pose=stuck_pose('shock', 'arms_up', jit=0))
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        punch_overlay(K, T, back_t, back_t - t2)
        label(T.c, 'STUCK?!', 540, 300, 150, '#ffffff', -0.04, 1.0 + 0.03*math.sin((back_t - t2)*6))
        label(T.c, 'FROZEN POLE!', 540, 470, 80, '#ffd43b', 0.03, 1.0)
        u = t - t2
        poll_chip(T.c, 300, 1330, 'YES, ONCE!', '#ff4fa3', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 300, 1470, 'NEVER!', '#3a8fd8', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'TONGUE STUCK?!' + Kiko frozen to a frosty pole (exactly what the video shows) + 'DON'T PULL!' sticker"""
    burst(c, W, H, 540, 1150, '#e6f6ff', '#1c4f9a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    snow(T, 0.3, 30, 9)
    T.flat(rect(-600, 1560, 2400, 900), '#f4f9ff', alpha=0.9)
    kiko_stuck(K, T, 0.3, 720, 1930, 1.05, 'shock', 'arms_up', jit_on=False)
    big_text(c, 'TONGUE', 540, 240, 170, max_w=1010)
    big_text(c, 'STUCK?!', 540, 430, 190, hl=0, hl_col='#9fdcff', max_w=1010)
    emoji_burst(c, 830, 700, 130, "DON'T PULL!", '#ff2d55', 0.12)
