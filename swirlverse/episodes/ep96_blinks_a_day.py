# SPINE: one giant eye keeps blinking while ONE blink counter rolls from 1 minute (15) to 1 day (15,000) to 1 year
# (5 million), so Kiko asks why the world never goes dark, and the cut-away head shows the brain switching its seeing
# parts off for every blink, so you never notice (and a screen stare makes the counter crawl).
"""EP96 - How Many Times Do You BLINK a Day? (Short, FORMATS.md §4d LADDER + "YOU", human body / eyes + brain)
Mandatory K.punch frame 0 ('15,000 BLINKS?!' / 'EVERY SINGLE DAY!' + giant blinking eye + counter) and loop=True.
Topic family: HUMAN BODY / EYES + BRAIN (first blinking topic). Different family from today's earlier Short ep95
(physics / heat) and yesterday's ep93 (bugs) / ep94 (buoyancy).
Experiment (one variable): BLINK-ALONG. The hero eye blinks on screen in sync with a soft tick while the counter rolls,
so the viewer sees (and hears) the count happen, then the twist shows the brain dimming at the same blinks.
Gate score: curiosity 4, relatable 5, visual 4, fact certainty 5, freshness 4 = 22/25.
People wonder: 'how many times do you blink a day' is a People-Also-Ask staple with articles from Cleveland Clinic,
Healthline and All About Vision (updated 2026); 'why don't we notice blinking' has its own Q&A threads. Fresh angle:
counter ladder + the brain hiding the blackout + the screen-stare drop.
Facts (checked 2026-12-28):
- About 15-20 blinks a minute (Smithsonian 2012; Healthline 2026), 14-17 (Cleveland Clinic), 15 (All About Vision).
  Shown as 'about 15'.
- About 14,400-19,200 a day awake (Healthline); 13,440-16,320 (Cleveland Clinic, 16 h awake). Shown as 'about 15,000'.
- 'More than 5 million times each year' (UW Neuroscience for Kids, 2005); 14,400 x 365 = 5.26 million (our arithmetic).
- Each blink lasts about 0.1-0.4 s (Healthline) / 0.10-0.15 s (UW).
- Bristow et al. 2005, Current Biology 15:1296-1300, University College London: blinking suppresses activity in brain
  areas that respond to visual input, 'so we don't notice the change' (Cell Press / EurekAlert release 2005; UW page).
- Screens: blink rate drops to about 5 a minute (Cleveland Clinic); about one third as often (All About Vision);
  66% less (Healthline). Shown as 'about a third as often'."""
import math
import cairo
from shortkit import *
from thumbkit import burst, big_text, emoji_burst, arrow

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="How many times do you blink in one day?", cap="How many times do you BLINK in one DAY?!", gap=0.3),
    dict(who=N, text="About fifteen times every minute.", cap="About 15 BLINKS every MINUTE", gap=0.2),
    dict(who=N, text="So, about fifteen thousand times a day!", cap="So about 15,000 a DAY!", gap=0.2),
    dict(who=N, text="And over five million times a year!", cap="Over 5 MILLION a YEAR!", gap=0.3),
    dict(who=K_, text="Then why don't I see it go dark?", cap="Then why don't I see it go DARK?!", gap=0.2),
    dict(who=N, text="Your brain switches down its seeing parts for every blink, so you don't notice!",
         cap="Your BRAIN dims its SEEING parts for every blink, so you don't NOTICE!", gap=0.25),
    dict(who=N, text="But stare at a screen, and you blink about a third as often.",
         cap="Stare at a SCREEN? You blink about 1/3 as OFTEN!", gap=0.3),
    dict(who=K_, text="Did you just blink? Yes, or no?", cap="Did you just BLINK? YES or NO?!", gap=2.5),
]
META = dict(
    id='ep96_blinks_a_day', loop=True, follow=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="How Many Times Do You BLINK a Day? \U0001F300 #Swirlverse",
    description=("How many times do you blink? \U0001F441\uFE0F The blink ladder:\n"
                 "• About 15 blinks every minute\n"
                 "• About 15,000 blinks a day while you're awake\n"
                 "• Over 5 million blinks a year!\n"
                 "Each blink lasts only about a tenth of a second. So why doesn't the world go dark? A 2005 University College London study found the brain turns down its seeing areas during every blink, so you don't notice the change.\n"
                 "And when you stare at a screen, you blink only about a third as often.\n"
                 "Did you blink while watching? \U0001F447 Send this to a friend and watch them start counting \U0001F604\n\n"
                 "Sources: Cleveland Clinic, Healthline, All About Vision, Smithsonian, Bristow et al. 2005 (Current Biology, UCL), UW Neuroscience for Kids. (Yearly total is rounded arithmetic.)\n\n"
                 "#shorts #science #humanbody #brain #funfacts #swirlverse"),
    tags=['how many times do you blink a day', 'blinking', 'why do we blink', 'blink rate', 'human body facts',
          'brain facts', 'eye facts', 'screen time eyes', 'science shorts', 'fun facts', 'swirlverse', 'animation'],
    topic="how many times do you blink a day / blink ladder (about 15 per minute - Smithsonian, Healthline, Cleveland Clinic 14-17, All About Vision 15; about 15,000 a day awake - Healthline 14,400-19,200, Cleveland Clinic 13,440-16,320; over 5 million a year - UW Neuroscience for Kids + arithmetic 5.26 M; blink 0.1-0.4 s - Healthline, UW 0.10-0.15 s; brain suppresses visual areas during blinks so we don't notice - Bristow et al. 2005 Current Biology (UCL) via Cell Press/EurekAlert + UW; screens about a third as often - Cleveland Clinic 5/min, All About Vision 1/3, Healthline 66% less)",
    category='human body / eyes + brain',
    hook="K.punch '15,000 BLINKS?!' / 'EVERY SINGLE DAY!' + giant eye mid-blink + BLINKS counter -> ONE giant eye blinking in sync with ticks while ONE counter rolls: 1 MINUTE 15 (stopwatch) -> 1 DAY 15,000 (sun + moon sweep) -> 1 YEAR 5,000,000+ (calendar pages fly) -> Kiko POV, eyelids sweep over the room -> cut-away head: eye closes and the brain's SEEING zone dims (VISION: PAUSED) each blink -> Kiko stares at a phone, 15/MIN vs 5/MIN bars -> punch frame with YES / NO chips (loop=True)",
)
GOLD_, RED, CYAN, PINK = '#ffd43b', '#ff3d4f', '#4fd8ff', '#ff4fa3'
SKIN = '#f2b48a'
RUNGS = [('IN 1 MINUTE', 15, '15'), ('IN 1 DAY', 15000, '15,000'), ('IN 1 YEAR', 5000000, '5,000,000+')]
R_T = [0.0]*3
BLINKS = []      # global blink times (the hero eye + ticks)

def grad(c, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)[:3]); g.add_color_stop_rgb(1, *hexc(b)[:3]); c.set_source(g); c.paint()

def glow(c, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rgb = hexc(col)[:3]
    g.add_color_stop_rgba(0, *rgb, 0.85*a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def lid_at(t):
    """0 open .. 1 closed, a 0.14 s blink around each time in BLINKS"""
    v = 0.0
    for b in BLINKS:
        d = abs(t - b)
        if d < 0.07: v = max(v, 1 - d/0.07)
    return v

def fmt(v): return '{:,}'.format(int(round(v)))

# ------------------------------------------------------------------ props
def almond(c, x, y, rx, ry):
    c.new_path(); c.move_to(x - rx, y)
    c.curve_to(x - rx*0.5, y - ry*1.35, x + rx*0.5, y - ry*1.35, x + rx, y)
    c.curve_to(x + rx*0.5, y + ry*1.35, x - rx*0.5, y + ry*1.35, x - rx, y); c.close_path()

def eye(c, x, y, r, lid, look=(0.0, 0.0), iris='#2fa8d8'):
    rx, ry = r, r*0.62
    c.save(); almond(c, x, y, rx, ry); c.clip()
    c.set_source_rgb(1, 1, 1); c.paint()
    ix, iy = x + look[0]*r*0.25, y + look[1]*r*0.15
    c.arc(ix, iy, r*0.42, 0, 2*math.pi); c.set_source_rgb(*hexc(iris)[:3]); c.fill()
    for k in range(14):                       # iris streaks
        a = k*math.pi/7
        c.move_to(ix + r*0.24*math.cos(a), iy + r*0.24*math.sin(a)); c.line_to(ix + r*0.4*math.cos(a), iy + r*0.4*math.sin(a))
        c.set_source_rgba(0.1, 0.35, 0.55, 0.6); c.set_line_width(r*0.025); c.stroke()
    c.arc(ix, iy, r*0.2, 0, 2*math.pi); c.set_source_rgb(0.05, 0.04, 0.1); c.fill()
    c.arc(ix - r*0.13, iy - r*0.13, r*0.08, 0, 2*math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    # lids: top comes down 85%, bottom up 15%
    top = y - ry*1.4; edge = top + (ry*1.4 + ry*0.15)*lid*0.0 + (2*ry*1.4*0.85)*lid
    c.rectangle(x - rx - 5, top - 5, 2*rx + 10, edge - top + 5); c.set_source_rgb(*hexc(SKIN)[:3]); c.fill()
    bot = y + ry*1.4; be = bot - (2*ry*1.4*0.15)*lid
    c.rectangle(x - rx - 5, be, 2*rx + 10, bot - be + 5); c.set_source_rgb(*hexc(SKIN)[:3]); c.fill()
    c.restore()
    # lash line on the lid edge
    if lid > 0.02:
        c.save(); almond(c, x, y, rx + 4, ry + 4); c.clip()
        c.move_to(x - rx, edge); c.line_to(x + rx, edge); c.set_source_rgb(*LINE); c.set_line_width(r*0.05); c.stroke(); c.restore()
    almond(c, x, y, rx, ry); c.set_source_rgb(*LINE); c.set_line_width(max(6, r*0.045)); c.stroke()
    # lashes on the top lid edge (follow the lid)
    ly = y - ry*1.0 + (ry*2.0)*lid
    for k in range(7):
        u = (k + 1)/8; lx = x - rx*0.8 + 1.6*rx*u
        yy = ly - ry*0.35*math.sin(math.pi*u)*(1 - lid)
        c.move_to(lx, yy); c.line_to(lx + (u - 0.5)*r*0.25, yy - r*0.16*(1 - 0.5*lid))
        c.set_source_rgb(*LINE); c.set_line_width(max(5, r*0.035)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    # brow
    c.move_to(x - rx*0.8, y - ry*1.75); c.curve_to(x - rx*0.3, y - ry*2.15, x + rx*0.3, y - ry*2.15, x + rx*0.85, y - ry*1.8)
    c.set_source_rgb(0.25, 0.15, 0.1); c.set_line_width(r*0.1); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def counter(c, t, j, u_roll, y=290):
    """top panel: BLINKS + one rolling number + the time unit"""
    c.save(); c.rectangle(40, y - 170, 1000, 340); c.set_source_rgba(0.05, 0.04, 0.14, 0.9); c.fill_preserve()
    c.set_source_rgb(*hexc(CYAN)[:3]); c.set_line_width(8); c.stroke(); c.restore()
    label(c, 'BLINKS', 540, y - 115, 56, CYAN, 0, 1.0)
    if j < 0:
        label(c, '?', 540, y + 10, 150, '#ffffff', 0, 1.0 + 0.04*math.sin(t*6)); return
    name, val, txt = RUNGS[j]
    prev = RUNGS[j - 1][1] if j else 0
    v = prev + (val - prev)*ease(u_roll)
    s = txt if u_roll >= 1 else fmt(v)
    label(c, s, 540, y + 10, min(150, 900/(0.62*max(3, len(txt)))), GOLD_, 0, 1.0 + (0.06*back((u_roll - 1)*4, 1.5) if u_roll >= 1 else 0))
    label(c, name, 540, y + 120, 60, '#ffffff', 0, 1.0)

def stopwatch(c, x, y, r, t):
    c.arc(x, y - r - 22, 22, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke()
    a = -math.pi/2 + t*2*math.pi/1.6
    c.move_to(x, y); c.line_to(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a)); c.set_source_rgb(*hexc(RED)[:3]); c.set_line_width(9); c.stroke()
    c.arc(x, y, 10, 0, 2*math.pi); c.set_source_rgb(*LINE); c.fill()

def sun_moon(c, t, u):
    """the sun sweeps over the eye, then the moon: one whole day"""
    for k, (col, ph) in enumerate((('#ffd43b', 0.0), ('#eef3ff', 0.5))):
        a = math.pi + math.pi*clamp(u*2 - k)
        if 0 < u*2 - k < 1.05:
            x = 540 + 430*math.cos(a); y = 1080 + 520*math.sin(a)
            glow(c, x, y, 120, col, 0.8)
            c.arc(x, y, 58, 0, 2*math.pi); c.set_source_rgb(*hexc(col)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()

def calendar(c, x, y, s, t, u):
    months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
    m = min(11, int(u*12))
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-110, -100, 220, 210); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    c.rectangle(-110, -100, 220, 64); c.set_source_rgb(*hexc(RED)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.stroke()
    c.restore()
    label(c, months[m], x, y - 68*s, 46*s, '#ffffff', 0, 1.0)
    label(c, str(1 + (int(u*365) % 28)), x, y + 40*s, 80*s, '#2a1f4a', 0, 1.0)
    # flying page
    fu = (u*12) % 1
    if u < 0.999:
        c.save(); c.translate(x + 260*fu, y - 30 - 260*fu); c.rotate(fu*2.5); c.scale(s*(1 - 0.4*fu), s*(1 - 0.4*fu))
        c.rectangle(-90, -80, 180, 160); c.set_source_rgba(1, 1, 1, 1 - fu); c.fill(); c.restore()

def brain(c, x, y, s, dim):
    """simple cartoon brain; the back 'SEEING' zone glows unless dimmed"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path()
    for i in range(13):
        a = math.pi*(1 + i/12.0)
        bx, by = 230*math.cos(a), 150*math.sin(a) - 10
        c.arc(bx, by, 62, 0, 2*math.pi); c.close_path()
    c.rectangle(-230, -40, 460, 120)
    c.set_source_rgb(*hexc('#ff9fc0')[:3]); c.fill()
    for i in range(6):                          # squiggles
        c.move_to(-180 + i*70, -120 + (i % 2)*30); c.curve_to(-150 + i*70, -60, -200 + i*70, -10, -160 + i*70, 40)
        c.set_source_rgba(0.75, 0.3, 0.45, 0.8); c.set_line_width(9); c.stroke()
    # seeing zone at the back (right side = back of head here)
    lit = 1 - dim
    c.arc(165, -20, 80, 0, 2*math.pi)
    c.set_source_rgb(*hexc(mixc('#5a3a6a', '#ffe14d', lit))[:3]); c.fill()
    c.restore()
    if lit > 0.3: glow(c, x + 165*s, y - 20*s, 170*s*lit, '#ffe14d', 0.7*lit)

def phone(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(-0.12); c.scale(s, s)
    c.rectangle(-95, -170, 190, 340); c.set_source_rgb(*LINE); c.fill()
    c.rectangle(-80, -150, 160, 300); c.set_source_rgb(*hexc(mixc('#4fd8ff', '#ff4fa3', 0.5 + 0.5*math.sin(t*3)))[:3]); c.fill()
    for k in range(3):
        c.rectangle(-60, -120 + k*80, 120, 50); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()
    glow(c, x, y, 260*s, '#7fd0ff', 0.5)

# ------------------------------------------------------------------ shots
EX, EY = 540, 1060

def cur(t):
    r = -1
    for j in range(3):
        if t >= R_T[j] > 0: r = j
    return r

ROLL = [0.5, 1.2, 1.3]

def sh_eye(K, T, t, u):
    c = T.c
    j = cur(t)
    grad(c, ['#2a1f6a', '#ff9f4a', '#1a1450'][max(0, j)] if j != 1 else '#3a6ad8', '#1a1450' if j != 1 else '#14123a')
    if j == 1: sun_moon(c, t, clamp((t - R_T[1])/2.2))
    ur = clamp((t - R_T[j])/ROLL[j]) if j >= 0 else 0
    rr = [350, 330, 310][max(0, j)]
    eye(c, EX, EY, rr, lid_at(t), look=(0.25*math.sin(t*1.3), 0.0))
    if j == 0: stopwatch(c, 190, 1450, 95, t - R_T[0])
    if j == 2: calendar(c, 200, 1430, 1.0, t, clamp((t - R_T[2])/1.6))
    counter(c, t, j, ur)
    K.kiko(T, t, **pose('excited' if j >= 1 else 'confused', 'point' if j >= 0 else 'shrug', x=880, y=1740, s=0.7, look=(-0.8, -0.4),
                         blink=lid_at(t) > 0.5))
    if j >= 0 and ur >= 1:
        label(c, ['TINY!', 'WOW!', '5 MILLION!'][j], 330, 1595, 70, PINK, 0.08, back((t - R_T[j] - ROLL[j])/0.25, 1.8))

def sh_pov(K, T, t, u):
    """Kiko's view of the room with eyelids sweeping over it"""
    c = T.c
    T.cx, T.cy, T.z = 540, 1050, 1.0
    K.world(T, t, False)
    K.nova(T, t, **pose('happy', 'wave', x=560, y=1640, s=0.95, look=(0, 0)))
    lid = lid_at(t)
    if lid > 0.01:                               # lids from top and bottom (never fully black: a dark warm skin tone)
        h = 980*lid
        c.rectangle(0, 0, W, h); c.set_source_rgb(0.42, 0.22, 0.2); c.fill()
        c.rectangle(0, H - 980*lid, W, 980*lid); c.set_source_rgb(0.42, 0.22, 0.2); c.fill()
        c.move_to(0, h); c.line_to(W, h); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke()
    label(c, "KIKO'S VIEW", 540, 210, 64, CYAN, -0.03, 1.0)
    # eyelash frame hint at the top
    for k in range(9):
        x = 60 + k*120
        c.move_to(x, 0); c.line_to(x + 30, 70); c.set_source_rgba(*LINE, 0.8); c.set_line_width(12); c.stroke()

def sh_brain(K, T, t, u):
    """cut-away head: eye at the front closes, the SEEING zone at the back dims with every blink"""
    c = T.c
    grad(c, '#1e2a6a', '#0e1238')
    lid = lid_at(t)
    # head profile (facing left)
    c.save(); c.translate(560, 1000)
    c.new_path(); c.arc(40, -60, 380, math.pi*0.95, math.pi*2.25)
    c.line_to(260, 420); c.line_to(-120, 420); c.line_to(-170, 260); c.line_to(-330, 210); c.line_to(-300, 120); c.line_to(-370, 60)
    c.close_path(); c.set_source_rgb(*hexc(SKIN)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke()
    c.restore()
    brain(c, 600, 880, 1.15, lid)
    eye(c, 285, 1060, 75, lid, look=(-0.8, 0))
    # nerve path from eye to seeing zone
    c.move_to(330, 1060); c.curve_to(450, 1080, 620, 1020, 780, 880)
    c.set_source_rgba(1, 0.88, 0.3, 0.9*(1 - lid)); c.set_line_width(12); c.set_dash([24, 16], -t*120); c.stroke(); c.set_dash([])
    label(c, 'SEEING PART', 790, 690, 54, GOLD_, 0, 1.0)
    if lid > 0.4:
        label(c, 'VISION: PAUSED', 540, 1520, 84, PINK, -0.03, 1.0)
    else:
        label(c, 'VISION: ON', 540, 1520, 84, '#7dff9a', -0.03, 1.0)
    label(c, '1 BLINK = A SPLIT SECOND', 540, 300, 72, '#ffffff', 0, back((u + 0.1)/0.3, 1.5))

def sh_screen(K, T, t, u):
    c = T.c
    grad(c, '#2a1f4a', '#0f0b25')
    glow(c, 330, 1050, 520, '#4fd8ff', 0.35)
    phone(c, 330, 1060, 1.0, t)
    K.kiko(T, t, **pose('deadpan', 'rest', x=760, y=1760, s=0.78, look=(-1.0, 0.1), lid=0.0, blink=False))
    # bars: normal vs screen
    k1 = back((u + 0.1)/0.3, 1.6); k2 = back((u - 0.6)/0.3, 1.6)
    by = 640
    c.rectangle(90, by - 260*k1, 180, 260*k1); c.set_source_rgb(*hexc('#7dff9a')[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    c.rectangle(330, by - 87*k2, 180, 87*k2); c.set_source_rgb(*hexc(PINK)[:3]); c.fill_preserve(); c.set_source_rgb(*LINE); c.stroke()
    label(c, '15', 180, by - 300*k1, 70, '#ffffff', 0, k1)
    label(c, '5', 420, by - 130, 70, '#ffffff', 0, k2)
    label(c, 'NORMAL', 180, by + 50, 46, '#ffffff', 0, k1)
    label(c, 'SCREEN', 420, by + 50, 46, '#ffffff', 0, k2)
    label(c, 'BLINKS A MINUTE', 300, 240, 58, CYAN, 0, k1)
    label(c, '1/3!', 820, 520, 120, GOLD_, 0.08, back((u - 1.2)/0.3, 1.8))

PUNCH_BG = ('#2fa8d8', '#140c3a')
PUNCH_KIKO = pose('shock', 'hands_head', o=0.85, look=(-0.85, -0.6), blink=False)
def punch_hero(T, t, x, y, k):
    c = T.c
    eye(c, 450, 980, 330, 0.45, look=(0.3, 0))

def shots(K):
    R_T[0] = K.at(1, 0.15); R_T[1] = K.at(2, 0.25); R_T[2] = K.at(3, 0.2)
    # blink times: a calm rhythm, faster while each counter rolls (blink-along), and clear blinks in POV + brain shots
    b = K.S(0) + 1.4
    while b < K.L(4):
        j = cur(b)
        rolling = j >= 0 and b < R_T[j] + ROLL[j]
        BLINKS.append(b); b += 0.28 if rolling else 0.85
    for i in (4, 5):
        s, e = K.S(i), K.E(i)
        b = s + 0.45
        while b < e - 0.2: BLINKS.append(b); b += 1.05
    P = dict(sub='EVERY SINGLE DAY!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.punch(0.0, '15,000 BLINKS?!', **P)
    K.custom(K.S(0) + 1.1, sh_eye, sfx='swoop')
    K.custom(K.L(4), sh_pov, sfx='swoop')
    K.custom(K.L(5), sh_brain, sfx='swoop')
    K.custom(K.L(6), sh_screen, sfx='swoop')
    for bt in BLINKS: K.sfx += [(bt, 'blip', 0.07)]
    for j in range(3): K.sfx += [(R_T[j] + ROLL[j], 'chime', 0.18 + 0.02*j)]
    K.sfx += [(K.S(6) + 1.3, 'pop2', 0.24)]
    t_end = K.L(7); K.punch(t_end, '15,000 BLINKS?!', **P); t2_, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, t2_ + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        uu = t - t2_; out = clamp((K.TOTAL - 0.2 - t)/0.2)
        poll_chip(T.c, 300, 1380, 'YES!', '#ff4fa3', back((uu - 0.3)/0.3, 1.6)*out)
        poll_chip(T.c, 300, 1525, 'NO!', '#3a8fd8', back((uu - 0.9)/0.3, 1.6)*out)
    K.edl[-1] = (t2_, loop_shot)
    K.sfx += [(t_end + 0.3, 'pop', 0.22), (t_end + 0.9, 'pop', 0.22)]

def thumbnail(c, K):
    burst(c, W, H, 540, 1050, '#2fa8d8', '#140c3a', spin=0.1)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    eye(c, 450, 1080, 310, 0.45, look=(0.3, 0))
    K.kiko(T, 0.3, **pose('shock', 'hands_head', x=830, y=1920, s=0.75, o=0.85, look=(-0.85, -0.6), blink=False))
    big_text(c, '15,000', 540, 250, 200, hl=0, hl_col=GOLD_, max_w=980)
    big_text(c, 'BLINKS A DAY?!', 540, 450, 130, max_w=980)
    emoji_burst(c, 260, 1530, 160, '5M A YEAR!', '#ff3d4f', -0.08)
