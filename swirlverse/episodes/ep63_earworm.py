# SPINE: a catchy tune crawls into Kiko's head as a little worm and keeps looping, so the viewer hears the tune cut off one
# note early, feels their own brain reach for the missing note, and Kiko finally shrinks the worm by chewing gum.
"""EP63 - Why do songs get STUCK in your head? (Short, MIND HACK format)
Format: MIND HACK / psychology of music. K.punch frame-0 hook ('SONG STUCK?!' + '9 IN 10 PEOPLE GET IT!' + a big brain with a
singing earworm popping out of it) and a seamless loop. No portal.
Topic family: PSYCHOLOGY / MUSIC MEMORY (first music topic). Yesterday: space light, plants, weather; earlier today: animal hearts.
Timely: December holiday songs (PBS NewsHour, NPR, Scientific American, Durham University all run 'holiday earworm' pieces).
Experiment (one variable): MISSING NOTE. A short ORIGINAL 9-note tune (made for this episode, synthesized) plays once in
full, then again with the last note cut off and a pulsing '?' slot; at the very end it plays again without the last note,
and the missing note is the first sound of the video, so the loop itself resolves the tune. Compare % viewed (esp. the last
20% and rewatches) with the other sound-led Shorts (Hearing beep, Fastest heart).
Gate score: curiosity 4, relatable 5, visual 4 (worm in a brain, note track), fact certainty 5, freshness 3 (common topic, but the
play-along missing note + audio loop is our own angle) = 21/25.
Facts (checked, 2+ sources each):
- About 9 in 10 people get an earworm at least once a week (University of Reading 2015: 'over 90% ... at least once a week';
  Cleveland Clinic: 'nearly 90% of people ... at least once a week'; PMC7704448: 92% of Finnish respondents weekly).
- Familiar songs with muted gaps: the auditory cortex stays active (Kraemer et al. 2005, Nature 434:158 'Sound of silence
  activates auditory cortex'; Live Science; Dartmouth news release via EurekAlert).
- Sticky songs: usually faster, a common simple melodic shape, plus unusual leaps or repeats (APA press release 2016,
  Jakubowski et al., 3,000 people; CBS News; Durham University 2024: 'repetitive, upbeat songs with predictable melodies').
- Chewing gum: 98 volunteers; gum 'reduced the amount they heard the song by one third' (University of Reading 2015,
  Beaman et al., Q J Exp Psychol; Medical Xpress; Cleveland Clinic also lists gum). Told as 'in one study'.
Safety/brands: no real songs, no lyrics, no brands, no real people; original tune only."""
import math
import numpy as np
from shortkit import *
from toonchars import SKIN, SKIN_S
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S
import musiclib as M

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Help! This tune won't leave my head!", cap="HELP! This tune won't leave my HEAD!", gap=2.55),
    dict(who=N, text="That's an earworm! About nine in ten people get one every week.",
         cap="That's an EARWORM! About 9 in 10 people get one EVERY WEEK.", gap=0.1),
    dict(who=N, text="Now listen. What comes next?", cap="Now LISTEN... what comes NEXT?", gap=2.75),
    dict(who=N, text="Did your brain finish it? When scientists muted bits of familiar songs, the brain's hearing area stayed active!",
         cap="Did YOUR brain finish it? When scientists MUTED bits of familiar songs... the brain's hearing area stayed ACTIVE!", gap=0.1),
    dict(who=N, text="Sticky songs are usually fast and simple, with a few surprise jumps.",
         cap="Sticky songs are usually FAST and SIMPLE... with a few SURPRISE jumps!", gap=0.1),
    dict(who=K_, text="So how do I get it out?", cap="So how do I get it OUT?!", gap=0.08),
    dict(who=N, text="Chew gum! In one study, gum chewers heard the stuck song a third less.",
         cap="CHEW GUM! In one study, gum chewers heard the stuck song 1/3 LESS!", gap=0.1),
    dict(who=K_, text="Is a holiday song stuck in yours? Comment below!", cap="Is a HOLIDAY song stuck in YOURS? Comment below!", gap=2.3),
]
META = dict(
    id='ep63_earworm', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Do Songs Get STUCK in Your Head? \U0001F300 #Swirlverse",
    description=("Why do songs get stuck in your head? They're called earworms, and about 9 in 10 people get one every week. "
                 "When scientists muted bits of familiar songs, the brain's hearing area (the auditory cortex) stayed active. \U0001F3B5\n"
                 "Sticky songs are usually fast and simple, with a few surprise jumps in the melody. In one University of Reading "
                 "study with 98 volunteers, chewing gum cut how often people \"heard\" the stuck song by one third.\n"
                 "The tune in this video is our own original. Did your brain add the missing note?\n"
                 "Is a holiday song stuck in your head right now? Comment below \U0001F447\n\n"
                 "Sources: University of Reading (2015), Cleveland Clinic, Kraemer et al. 2005 (Nature), American Psychological "
                 "Association (2016), Durham University, Live Science.\n\n"
                 "#shorts #science #psychology #music #brain #funfacts #swirlverse"),
    tags=['why do songs get stuck in your head', 'earworm', 'earworms', 'song stuck in my head', 'how to get a song out of your head',
          'psychology facts', 'brain facts', 'music psychology', 'holiday songs', 'christmas songs', 'science shorts',
          'science facts', 'swirlverse', 'animation'],
    topic="why songs get stuck in your head / earworms (about 9 in 10 people weekly - Univ. of Reading 2015, Cleveland Clinic, PMC7704448; auditory cortex stays active in muted gaps of familiar songs - Kraemer et al. 2005 Nature, Live Science; sticky songs faster + simple common contour + unusual leaps - APA 2016 Jakubowski et al., Durham 2024; chewing gum cut hearing the song by one third, 98 volunteers - Univ. of Reading 2015, Medical Xpress)",
    category='psychology / music memory',
    hook="K.punch SONG STUCK?! + 9 IN 10 PEOPLE GET IT! + brain with a singing earworm + shocked Kiko at frame 0 -> room: the worm dances on Kiko's head while an original 9-note tune plays -> ten heads, nine light up -> note track plays the tune WITHOUT its last note, '?' pulses -> muted speaker vs glowing brain -> worm rides a melody path with a surprise jump -> Kiko tugs the worm -> gum bubble, 9 notes shrink to 6 -> punch frame rebuilt, tune plays minus the last note, which is the first sound of the video (loop=True)",
)
DROPS = []
EXTRA_SFX = []
TUNES = []          # (start time, number of notes played)

PINK, PINK_S = '#ff7ad1', '#d9499f'
YEL, CY, GRN = '#ffd43b', '#4fd8ff', '#7dff9a'
BR, BR_S = '#ffb3c8', '#f08fae'
COLS = (YEL, CY, GRN, '#ff8a1f')

# ------------------------------------------------------------------ the original tune (E E G D, D D F B -> C)
E8 = 0.2
MIDI = (76, 76, 79, 74, 74, 74, 77, 71, 72)
BEAT = (0, 1, 2, 3, 5, 6, 7, 8, 10)

def tune(n=9):
    out = np.zeros(int((BEAT[n - 1]*E8 + 1.0)*S.SR))
    for i in range(n):
        d = 0.9 if i == 8 else 0.5
        x = S.marimba(MIDI[i], d, 0.9) + 0.5*S.rhodes(MIDI[i], d, 0.6) + 0.22*S.marimba(MIDI[i] + 12, d, 0.6)
        a = int(BEAT[i]*E8*S.SR); out[a:a + len(x)] += x[:len(out) - a]
    return S.norm(out, 0.8)

def playing(t):
    """(note index, seconds since it started, tune start) of the tune that is sounding now, else (-1, 9, None)"""
    for (s, n) in TUNES:
        if s <= t < s + BEAT[n - 1]*E8 + 0.45:
            i = max(k for k in range(n) if s + BEAT[k]*E8 <= t + 1e-6)
            return i, t - s - BEAT[i]*E8, s
    return -1, 9.0, None

# ------------------------------------------------------------------ props
def note(T, x, y, s=1.0, col=YEL, a=1.0):
    if a <= 0.02 or s <= 0.05: return
    T.stroke([(x + 30*s, y), (x + 30*s, y - 125*s)], lw=max(8, 20*s*T.z), alpha=a)
    T.shape([(x + 24*s, y - 135*s), (x + 90*s, y - 95*s), (x + 84*s, y - 50*s), (x + 26*s, y - 92*s)], col, lw=7, alpha=a)
    T.stroke([(x + 30*s, y), (x + 30*s, y - 125*s)], lw=max(4, 9*s*T.z), col=col, alpha=a)
    T.shape([(x + (px*0.94 + py*0.34)*s, y + (-px*0.34 + py*0.94)*s) for px, py in ellipse_pts(0, 0, 42, 31, 24)], col, lw=7, alpha=a)

def worm(T, t, x, y, s=1.0, o=None, face=1, sad=False, sway=1.0):
    """our earworm: a pink segmented little singer with yellow headphones; (x, y) = where its tail sits"""
    i, u, _ = playing(t)
    if o is None: o = math.exp(-u*5) if i >= 0 else 0.0
    hop = 0.12*math.exp(-u*7) if i >= 0 else 0.0
    w = 26*sway*math.sin(t*5)
    cs = []
    for k in range(5):
        f = k/4
        cs.append((x + (w*math.sin(f*2.6) + 22*math.sin(f*6.0))*s, y - (28 + 150*f*(1 + hop))*s, (46 - 3*k)*s))
    for k, (cx, cy, r) in enumerate(cs):
        T.shape(ellipse_pts(cx, cy, r*1.08, r*0.86, 28), PINK if k % 2 == 0 else '#ff9fe0', shadow=PINK_S, shade_dir=(1, 0.4), shade_w=0.25, lw=7)
    hx, hy = cs[-1][0], cs[-1][1] - 62*s
    T.shape(ellipse_pts(hx, hy, 80*s, 74*s, 36), PINK, shadow=PINK_S, shade_dir=(1, 0.4), shade_w=0.2, lw=8)
    T.stroke([(hx + 88*s*math.cos(a), hy - 4*s + 90*s*math.sin(a)) for a in np.linspace(math.pi*1.05, math.pi*1.95, 14)], lw=max(10, 24*s*T.z))
    T.stroke([(hx + 88*s*math.cos(a), hy - 4*s + 90*s*math.sin(a)) for a in np.linspace(math.pi*1.05, math.pi*1.95, 14)], lw=max(5, 12*s*T.z), col=YEL)
    for sx in (-1, 1): T.shape(ellipse_pts(hx + sx*86*s, hy + 4*s, 22*s, 34*s, 20), YEL, shadow='#e0a800', lw=7)
    for sx in (-1, 1):
        ex, ey = hx + (sx*28 + 8*face)*s, hy - 14*s
        T.shape(ellipse_pts(ex, ey, 23*s, 26*s, 20), '#ffffff', lw=6)
        T.dot(ex + 6*s*face, ey + (8 if sad else 0)*s, 9*s)
        if sad: T.stroke([(ex - 24*s*sx, ey - 40*s), (ex + 20*s*sx, ey - 28*s)], lw=7)
    mx, my = hx + 8*s*face, hy + 34*s
    if o > 0.08: T.shape(ellipse_pts(mx, my, (14 + 12*o)*s, (6 + 20*o)*s, 20), '#7a1238', lw=6)
    else: T.stroke([(mx - 20*s, my + (8*s if sad else 0)), (mx, my + (-2*s if sad else 10*s)), (mx + 20*s, my + (8*s if sad else 0))], lw=7)
    return hx, hy

def brain(T, x, y, s=1.0, t=0.0, glow=0.0):
    """side-view brain (front = left) with the hearing area (side, above the ear) that can glow"""
    pts = []
    for i in range(54):
        a = 2*math.pi*i/54; r = 1 + 0.055*math.sin(9*a)
        pts.append((x + 320*s*r*math.cos(a), y + 215*s*r*math.sin(a)*(1 if math.sin(a) < 0 else 0.8)))
    T.shape([(x + 70*s, y + 130*s), (x + 135*s, y + 130*s), (x + 115*s, y + 275*s), (x + 70*s, y + 270*s)], BR, lw=7)
    T.shape(ellipse_pts(x + 215*s, y + 150*s, 105*s, 62*s, 28), '#e98fb0', lw=7)
    T.shape(pts, BR, shadow=BR_S, shade_dir=(1, 0.4), shade_w=0.18, lw=9)
    for (ox, oy, k) in ((-210, -70, 1), (-105, -120, 1.1), (20, -130, 1), (140, -100, 0.9), (215, -10, 0.8), (-215, 40, 0.7)):
        T.stroke([(x + (ox - 26*k)*s, y + (oy + 40*k)*s), (x + (ox - 34*k)*s, y + (oy - 8)*s), (x + (ox + 8)*s, y + (oy - 30*k)*s),
                  (x + (ox + 38*k)*s, y + oy*s), (x + (ox + 20)*s, y + (oy + 42*k)*s)], lw=7, col=BR_S)
    ax, ay = x - 10*s, y + 50*s
    T.stroke([(x - 190*s, y + 70*s), (x - 60*s, y + 5*s), (x + 120*s, y - 5*s)], lw=8, col=BR_S)
    if glow > 0:
        T.glow(ax, ay, 90*s, YEL, ((1.9, 0.22*glow), (1.45, 0.4*glow)))
        T.shape(ellipse_pts(ax, ay, 115*s, 48*s, 30), mixc(BR, YEL, glow), lw=7)
    return ax, ay

def float_notes(T, t, x, y, s=0.6, n=6, spread=260, rise=520):
    for i in range(n):
        ph = (t*0.45 + i/n) % 1.0
        note(T, x + spread*math.sin(i*2.4 + 1)*ph + 20*math.sin(t*4 + i), y - rise*ph, s*(0.6 + 0.5*ph), COLS[i % 4], min(1, 4*(1 - ph)))

def tune_notes(T, t, x, y, s=0.8):
    """each tune note that has sounded flies up and away from (x, y)"""
    for (s0, n) in TUNES:
        for k in range(n):
            v = t - s0 - BEAT[k]*E8
            if 0 <= v < 1.3:
                side = (-1, 1)[k % 2]
                note(T, x + side*(60 + 240*v) + 30*math.sin(k), y - 60 - (MIDI[k] - 70)*14 - 260*v, s*back(v/0.18, 1.8), COLS[k % 4], min(1, (1.3 - v)/0.4))

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#b48cff', '#2a0f5a')
PUNCH_KIKO = pose('shock', 'hands_head', face=-1, look=(-0.6, -0.5))

def punch_hero(T, t, x, y, k):
    brain(T, 390, 1195, 1.02*k, t, glow=0.0)
    worm(T, t, 320, 1085, 1.2*k, o=0.9, face=1, sway=0.5)
    for (nx, ny, ns, i) in ((120, 870, 1.0, 1), (570, 880, 1.15, 0), (760, 1000, 0.9, 2), (930, 890, 0.9, 3)):
        note(T, nx + 8*math.sin(t*5 + i), ny + 8*math.cos(t*4 + i), ns*k, COLS[i])

def sh_room(K, T, t, u):
    """the worm sits on Kiko's head and sings the whole tune; notes fly on every beat"""
    z = 1.28 + 0.03*u
    T.cx, T.cy, T.z = 500, 965, z
    K.world(T, t, False)
    i, v, _ = playing(t)
    bop = -16*math.exp(-v*7) if i >= 0 else 0
    X = 470
    K.kiko(T, t, **pose('worried', 'hands_head', x=X, look=(0.1, -0.9), nod=bop))
    worm(T, t, X - 10, 1000 + bop, 1.0, face=1)
    tune_notes(T, t, X, 830, 0.7)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'GET OUT OF', 540, 250, 110, '#ffffff', -0.04, 1.0)
    label(T.c, 'MY HEAD!', 540, 385, 140, YEL, 0.03, 1.0 + 0.04*math.sin(u*8))

def mini_head(T, x, y, s, hair, on, t, i):
    sk = ('#ffd9b8', '#c98a5a', '#f2c094', '#8a5a3c', '#ffe3cc')[i % 5]
    if not on: sk, hair = '#8d86a8', '#5d567a'
    b = -10*abs(math.sin(t*5 + i)) if on else 0
    T.shape(ellipse_pts(x, y + b, 78*s, 80*s, 32), sk, lw=7)
    T.shape(ellipse_pts(x, y + b - 18*s, 84*s, 70*s, 22, math.pi, 2*math.pi), hair, lw=7)
    for sx in (-1, 1):
        if on: T.stroke([(x + sx*28*s - 12*s, y + b + 12*s), (x + sx*28*s, y + b + 2*s), (x + sx*28*s + 12*s, y + b + 12*s)], lw=7)
        else: T.dot(x + sx*28*s, y + 8*s, 7*s)
    T.stroke([(x - 18*s, y + b + 38*s), (x, y + b + (48 if on else 38)*s), (x + 18*s, y + b + 38*s)], lw=7)
    if on: note(T, x + 22*s, y + b - 105*s, 0.62*s, COLS[i % 4])

def sh_nine(K, T, t, u):
    """ten heads in two rows; nine light up one after another"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.012*u
    board(T, t)
    HAIR = ('#5a3a2a', '#1b1422', '#e4572e', '#3d2a1f', '#ffd166')
    for i in range(10):
        x = 140 + (i % 5)*200; y = 880 + (i//5)*340
        on = i != 9 and u > 0.25 + i*0.12
        mini_head(T, x, y, 1.0, HAIR[(i*3) % 5], on, t, i)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, '9 IN 10', 540, 300, 190, YEL, -0.03, back((u - 0.05)/0.25, 1.6))
    label(T.c, 'PEOPLE', 540, 490, 120, '#ffffff', 0.02, back((u - 0.2)/0.25, 1.6))
    label(T.c, 'EVERY WEEK!', 540, 1480, 120, PINK, -0.02, back((u - K._week_u)/0.25, 1.6))

def sh_meet(K, T, t, u):
    """meet the earworm: big close-up, singing and swaying"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.03*u
    board(T, t, '#4a1f7a', '#5d2c96')
    T.glow(540, 1050, 300, PINK)
    float_notes(T, t, 540, 1250, 1.0, 7, 520, 620)
    worm(T, t, 540, 1480, 2.9*back(0.6 + u/0.3*0.4, 1.4), o=0.35 + 0.5*abs(math.sin(u*9)), sway=0.7)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'EARWORM!', 540, 330, 190, YEL, -0.04, back((u - 0.02)/0.22, 1.7))

def track_xy(k): return (95 + k*104 if k < 8 else 978), 1290 - (MIDI[k] - 70)*62

def sh_listen(K, T, t, u):
    """note track: the tune plays, every note lights; the LAST slot stays empty with a pulsing '?'"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.008*u
    board(T, t, '#14284a', '#1f3a63')
    for k in range(5): T.stroke([(40, 760 + k*125), (1040, 760 + k*125)], lw=5, col='#3d5f96')
    s0 = TUNES[1][0]
    for k in range(8):
        x, y = track_xy(k); v = t - s0 - BEAT[k]*E8
        if v >= 0:
            note(T, x, y, 0.95 + 0.4*math.exp(-v*6), COLS[k % 4])
        else: T.shape(ellipse_pts(x, y, 30, 30, 24), '#24426f', lw=5, alpha=0.9)
    x, y = track_xy(8); v = t - s0 - BEAT[8]*E8
    g = 1 + (0.16*abs(math.sin(v*6)) if v >= 0 else 0)
    if v >= 0: T.glow(x, y, 80*g, YEL)
    T.shape(ellipse_pts(x, y, 76*g, 76*g, 36), '#ff4fa3' if v >= 0 else '#24426f', lw=8)
    c = T.c
    label(c, '?', x, y, 120*g, '#ffffff')
    label(c, 'LISTEN...', 540, 290, 140, '#ffffff', -0.03, back((u - 0.05)/0.25, 1.5) if v < 0 else 0)
    if v >= 0:
        label(c, "WHAT'S THE", 540, 260, 118, '#ffffff', -0.03, back(v/0.22, 1.6))
        label(c, 'LAST NOTE?!', 540, 410, 140, YEL, 0.03, back((v - 0.12)/0.22, 1.6))
        label(c, 'SING IT!', 420, 1500, 110, PINK, -0.04, back((v - 0.35)/0.25, 1.6)*(1 + 0.03*math.sin(u*9)))

def sh_didyou(K, T, t, u):
    """Nova leans in: did YOUR brain finish it?"""
    T.cx, T.cy, T.z = K.NOVA_X - 60, 1080, 1.85 + 0.06*u
    K.world(T, t, False)
    K.nova(T, t, **pose('excited', 'point', look=(0, 0)))
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'DID YOUR BRAIN', 540, 270, 112, '#ffffff', -0.03, back((u - 0.02)/0.22, 1.5))
    label(T.c, 'FINISH IT?!', 540, 410, 145, YEL, 0.03, back((u - 0.25)/0.22, 1.6))

def speaker(T, x, y, s, on, t):
    T.shape(rect(x - 70*s, y - 70*s, 80*s, 140*s), '#c9c3d9', shadow='#9d95b8', lw=8)
    T.shape([(x + 10*s, y - 70*s), (x + 110*s, y - 150*s), (x + 110*s, y + 150*s), (x + 10*s, y + 70*s)], '#e8e4f2', shadow='#b9b2cf', lw=8)
    if on:
        for k in range(3):
            r = (70 + 60*k + 30*((t*3) % 1))*s
            T.stroke([(x + 120*s + r*math.cos(a), y + r*math.sin(a)) for a in np.linspace(-0.8, 0.8, 10)], lw=14, col=CY)
    else:
        for d in (-1, 1): T.stroke([(x + 165*s, y - d*60*s), (x + 285*s, y + d*60*s)], lw=34)
        for d in (-1, 1): T.stroke([(x + 165*s, y - d*60*s), (x + 285*s, y + d*60*s)], lw=20, col='#ff3049')

def sh_mute(K, T, t, u):
    """the speaker plays, then is MUTED; the brain's hearing area keeps glowing and pumping out notes"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.01*u
    board(T, t, '#2a1440', '#3d2160')
    on = u < K._mute_u
    speaker(T, 400, 600, 1.0, on, t)
    ax, ay = brain(T, 540, 1180, 1.3, t, glow=0.75 + 0.25*math.sin(u*9))
    if not on:
        for k in range(3):
            r = 120 + 70*k + 60*((u*1.6) % 1)
            T.stroke([(ax + r*1.25*math.cos(a), ay + r*0.6*math.sin(a)) for a in np.linspace(0, 6.283, 30)], lw=7, col=YEL, alpha=max(0, 0.9 - r/360))
    float_notes(T, t, 540, 930, 0.75, 5, 420, 260)
    c = T.c; m = u - K._mute_u
    label(c, 'MUSIC: ON' if on else 'MUSIC: MUTED', 540, 300, 120, CY if on else '#ff5a6e', -0.02, 1.0 if on else back(m/0.2, 1.8))
    label(c, 'HEARING AREA: ON!', 540, 1580, 104, YEL, 0.02, back((m - 0.9)/0.25, 1.6))

PATH = [(-200, 1330), (60, 1330), (180, 1230), (300, 1230), (420, 1150), (540, 1150), (640, 880), (760, 930), (880, 1030), (1000, 1080), (1300, 1080)]
def path_at(x):
    for (a, b) in zip(PATH[:-1], PATH[1:]):
        if a[0] <= x <= b[0]:
            f = ease((x - a[0])/(b[0] - a[0])); return a[1] + (b[1] - a[1])*f
    return PATH[-1][1]

def sh_path(K, T, t, u):
    """the worm rides a simple melody path: fast steps, then one big surprise jump"""
    d = K._path_d
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#123a4a', '#1b5266')
    for k in range(5): T.stroke([(-40, 780 + k*140), (1120, 780 + k*140)], lw=5, col='#2f7a94')
    pts = [(x, path_at(x) + 60) for x in range(-60, 1150, 24)]
    T.stroke(pts, lw=44); T.stroke(pts, lw=28, col=YEL)
    for i, nx in enumerate((60, 180, 300, 420, 540, 640, 880, 1000)):
        note(T, nx, path_at(nx) + 60, 0.7, COLS[(i + 1) % 4])
    ju = K._jump_u
    wx = 60 + 440*clamp(u/ju) if u < ju else 500 + 160*ease((u - ju)/0.35) + 60*clamp((u - ju - 0.35)/max(0.4, d - ju))
    hop = 40*abs(math.sin(u*9)) if u < ju else 90*math.sin(math.pi*clamp((u - ju)/0.45))
    worm(T, t, wx, path_at(wx) + 30 - hop, 1.05, o=0.9 if u > ju else 0.3 + 0.3*math.sin(u*14))
    c = T.c
    if u < K._fast_u: label(c, 'STICKY SONGS?', 540, 290, 130, '#ffffff', -0.02, back((u - 0.02)/0.22, 1.5))
    label(c, 'FAST', 260, 290, 130, CY, -0.04, back((u - K._fast_u)/0.22, 1.6))
    label(c, '+ SIMPLE', 710, 290, 130, GRN, 0.02, back((u - K._simp_u)/0.22, 1.6))
    label(c, '+ SURPRISE JUMP!', 540, 460, 108, PINK, -0.02, back((u - ju)/0.22, 1.7))

def sh_out(K, T, t, u):
    """Kiko tugs at the worm, which stretches and keeps smiling"""
    T.cx, T.cy, T.z = 470, 1010, 1.75 + 0.06*u
    K.world(T, t, False)
    pull = 10*math.sin(u*16)
    K.kiko(T, t, **pose('worried', 'arms_up', x=470, look=(0.2, -0.9), armF=((20, -330), 30), armB=((-20, -330), -30), jit=pull*0.4))
    worm(T, t, 462 + pull*0.5, 1000, 0.8 + 0.05*math.sin(u*16), o=0.5, sway=0.4)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'GET IT OUT!', 540, 320, 150, '#ffffff', -0.04, back((u - 0.02)/0.22, 1.7))

def sh_gum(K, T, t, u):
    """Kiko chews; a pink bubble grows out of his mouth and the worm on his head gets small and grumpy"""
    T.cx, T.cy, T.z = 520, 1080, 1.6 + 0.04*u
    K.world(T, t, False)
    X = 450
    ch = 0.18 + 0.16*math.sin(u*15)
    K.kiko(T, t, **pose('smug', 'hips', x=X, look=(0.4, -0.3), o=ch, nod=5*math.sin(u*15)))
    worm(T, t, X - 8, 1000, 0.95 - 0.3*ease((u - 0.3)/0.7), o=0.0, sad=u > 0.35, sway=0.4)
    r = 20 + 85*ease(u/1.3)
    bx, by = X + 5 + r*0.75, FEET - 0.92*420 + 6
    T.shape(ellipse_pts(bx, by, r, r*0.95, 36), '#ff8fd8', shadow='#e05fb4', shade_dir=(1, 0.5), shade_w=0.2, lw=7, alpha=0.95)
    T.dot(bx - r*0.35, by - r*0.4, r*0.14, '#ffffff')
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'CHEW GUM!', 540, 310, 165, PINK, -0.04, back((u - 0.02)/0.22, 1.7))

def sh_third(K, T, t, u):
    """NO GUM: 9 notes. GUM: 3 of the 9 pop away = heard 1/3 less"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#3a2468'); T.flat(rect(540, -500, 1100, 3000), '#8a2a68')
    T.flat(rect(534, -500, 12, 3000), '#1b1422')
    pu = K._third_u
    for side in (0, 1):
        for k in range(9):
            x = 135 + side*540 + (k % 3)*125; y = 860 + (k//3)*210
            gone = side == 1 and k >= 6
            v = (u - pu - 0.12*(k - 6)) if gone else -1
            if v < 0: note(T, x, y + 8*math.sin(t*6 + k + side), 0.95*back((u - 0.04*k)/0.2, 1.4), COLS[k % 4])
            else:
                if v < 0.3:
                    for j in range(8):
                        a = j*math.pi/4; r0 = 40 + 180*v
                        T.stroke([(x + r0*math.cos(a), y - 50 + r0*math.sin(a)), (x + (r0 + 34)*math.cos(a), y - 50 + (r0 + 34)*math.sin(a))], lw=9, col='#ffffff')
                for d in (-1, 1): T.stroke([(x - 36, y - 50 - d*36), (x + 36, y - 50 + d*36)], lw=14, col='#ff9fd1', alpha=min(1, v*4))
    c = T.c
    label(c, 'NO GUM', 270, 620, 105, '#ffffff', -0.03, 1.0)
    label(c, 'GUM', 810, 620, 125, PINK, 0.03, 1.0)
    label(c, 'HEARD IT', 540, 250, 110, '#ffffff', -0.02, back((u - 0.1)/0.22, 1.5))
    label(c, '1/3 LESS!', 540, 400, 160, YEL, 0.02, back((u - pu)/0.22, 1.8))
    label(c, '98 volunteers, University of Reading, 2015', 540, 1560, 50, '#ffffff', 0, 1.0, FONT, 10)

def shots(K):
    TUNES[:] = []
    end = K.TOTAL
    t1 = K.E(0) + 0.18                                  # full tune, in the clear
    t2 = K.E(2) + 0.12                                  # tune without its last note, then a hole
    t3 = end - BEAT[8]*E8                               # the missing note would land exactly on the loop point
    TUNES.extend([(t1, 9), (t2, 8), (t3, 8)])
    K.punch(0.0, 'SONG STUCK?!', sub='9 IN 10 GET IT!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.custom(1.3, sh_room, sfx=None)
    K.custom(K.L(1), sh_meet, sfx='pop')
    tn = K.at(1, 0.30); K._week_u = K.at(1, 0.83) - tn
    K.custom(tn, sh_nine, sfx='pop')
    K.custom(K.L(2), sh_listen, sfx=None)
    K.custom(K.L(3), sh_didyou, sfx='pop')
    tm = K.at(3, 0.235); K._mute_u = K.at(3, 0.44) - tm
    K.custom(tm, sh_mute, sfx='swoop')
    t4 = K.L(4)
    K._fast_u = K.at(4, 0.40) - t4; K._simp_u = K.at(4, 0.55) - t4; K._jump_u = K.at(4, 0.78) - t4; K._path_d = K.L(5) - t4
    K.custom(t4, sh_path, sfx='swoop')
    K.custom(K.L(5), sh_out, sfx='pop')
    K.custom(K.L(6), sh_gum, sfx='pop')
    tg = K.at(6, 0.36); K._third_u = K.at(6, 0.84) - tg
    K.custom(tg, sh_third, sfx='swoop')
    te = K.L(7)
    K.punch(te, 'SONG STUCK?!', sub='9 IN 10 GET IT!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    p0, f2 = K.edl[-1]
    def loop_shot(T, t):
        f2(T, p0 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t)))
        u = t - p0
        poll_chip(T.c, 290, 1500, 'HOLIDAY SONG', '#e0312f', back((u - 0.6)/0.3, 1.6))
        poll_chip(T.c, 290, 1640, 'ANOTHER SONG', '#3a8fd8', back((u - 1.1)/0.3, 1.6))
    K.edl[-1] = (p0, loop_shot)
    K.sfx += [(te + 0.6, 'pop', 0.2), (te + 1.1, 'pop', 0.2), (K.S(3) + (tm - K.S(3)) + K._mute_u, 'nope', 0.18),
              (t4 + K._jump_u, 'whistle_up', 0.14), (tg + K._third_u, 'bubble', 0.3), (tg + K._third_u + 0.12, 'bubble', 0.3), (tg + K._third_u + 0.24, 'bubble', 0.3)]
    last = S.marimba(72, 0.9, 0.9) + 0.5*S.rhodes(72, 0.9, 0.6)
    EXTRA_SFX[:] = [(0.0, S.norm(last, 0.8), 0.5), (t1, tune(9), 0.55), (t2, tune(8), 0.6), (t3, tune(8), 0.6),
                    # cancel the mixer's closing chime: it would sit on top of the unresolved tune
                    (max(0, end - 1.4), -M.chime(1046, 1318, 1568, 2093), 0.18)]
    DROPS[:] = [(0.0, K.S(1) - 0.1), (K.S(2) - 0.05, K.S(3) - 0.05), (K.E(7) - 0.1, end)]

def thumbnail(c, K):
    burst(c, W, H, 480, 1100, '#c9a6ff', '#2a0f5a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    brain(T, 420, 1130, 1.12, 0.3)
    worm(T, 0.3, 350, 1000, 1.45, o=0.9, sway=0.5)
    for (nx, ny, ns, i) in ((95, 860, 1.1, 1), (620, 830, 1.25, 0), (90, 1480, 1.0, 3)): note(T, nx, ny, ns, COLS[i])
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=780, y=1930, s=1.05))
    big_text(c, 'WHY WON\'T IT', 540, 240, 150, max_w=1010)
    big_text(c, 'STOP?!', 540, 440, 220, hl=0, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 890, 720, 165, '9 IN 10', '#ff4fa3', 0.12)
