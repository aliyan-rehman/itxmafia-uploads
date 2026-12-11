# SPINE: Kiko shuffles across a carpet in dry winter air, so extra electrons pile up on him with nowhere to leak,
# so his voltage climbs to 20,000 and the charge leaps to the doorknob as a tiny, hot, harmless spark: ZAP.
"""EP52 - Why Do You Get SHOCKED More in Winter? (Short, WHY format, 14th WHY)
Format: WHY (everyday winter mystery). Mandatory K.punch frame-0 hook ('20,000 VOLTS!' / 'FROM YOUR FINGER?!' + a blue
spark jumping from a fingertip to a doorknob + shocked Kiko, all visible at 0.0 s) and a seamless loop. No portal.
Topic family: electricity / everyday winter physics. Yesterday's two Shorts were animals (frozen frog) and food (popcorn),
and today's 02:30 Short was animals / ocean (deepest divers), so this is a different family. US prime-time slot: indoor
heating season in the US makes this an everyday December annoyance.
Experiment (one variable): SPLIT-SCREEN A/B. The same shuffle runs side by side in HUMID SUMMER vs DRY WINTER air: on the
left the electrons drip away into the damp air, on the right they pile up and glow. Compare % viewed and likes/views with
Ears pop (twin visual) / Popcorn (stopwatch) / Frozen frog.
Gate score: curiosity 4 (everyone has been zapped, few know why winter), relatable 5 (doorknobs, car doors, sweaters),
visual 5 (spark, electrons piling up, volt counter), fact certainty 4 (Live Science + McGill OSS + UAF Geophysical Institute
+ Desco ESD table + CBS), freshness 3 (common question; our A/B split + 20,000-volt counter angle) = 21/25.
Facts (checked, 2+ sources each):
- Walking on a carpet builds a high voltage on your body: Live Science (Hubing, Clemson: 'about 20,000 to 25,000 volts');
  Desco Industries ESD table ('Walking across a carpet, 1,500 to 35,000 volts'). We say 'up to 20,000 volts'.
- Dry air lets the charge build; humid air leaks it away (a thin water film on surfaces conducts): McGill Office for
  Science and Society ('The number one factor ... is humidity'; in winter 'the charges simply sit on your skin'; heating
  cold outdoor air drops indoor relative humidity to ~7%); UAF Geophysical Institute / Alaska Science Forum ('Damp air is a
  better conductor than dry air'); Live Science ('Electrons build up more easily in dry places', on humid days 'a thin
  layer of water molecules coats most surfaces'); CBS Minnesota ('more water in the air ... electricity in your body can
  sneak into the ground').
- Near the knob the air breaks down and the charge jumps as a spark; the air in the gap gets very hot (plasma): Live
  Science ('the air between your hand and the knob grows extremely hot and instantly turns to plasma'); UAF ('a spark made
  up of these excess electrons will jump from our fingers to the object'); McGill (electrons 'jump').
- Harmless: the total charge/current is tiny: UAF ('the total amount of current which flows ... is insignificant', 'the
  human body can accumulate a massive charge with no adverse effects').
Sources: Live Science, McGill OSS, UAF Geophysical Institute (Alaska Science Forum), Desco Industries, CBS Minnesota.
No real people, no brands: generic door, carpet and sweater, our own drawings."""
import math
import numpy as np
from shortkit import *
from toonchars import Pose
from thumbkit import burst, big_text, arrow, emoji_burst
import sound as S

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Why do I get zapped way more in winter?", cap="Why do I get ZAPPED way more in WINTER?", gap=0.1),
    dict(who=N, text="Every shuffle on a carpet rubs tiny electrons onto you.",
         cap="Every SHUFFLE on a carpet rubs tiny ELECTRONS onto you!", gap=0.1),
    dict(who=N, text="In humid summer air, a thin film of water leaks them away. In dry winter air, they're trapped!",
         cap="In HUMID summer air, a thin film of WATER leaks them away. In DRY winter air, they're TRAPPED!", gap=0.1),
    dict(who=N, text="Keep shuffling, and you can hit twenty thousand volts!",
         cap="Keep shuffling, and you can hit 20,000 VOLTS!", gap=0.1),
    dict(who=K_, text="Twenty thousand?! Am I in danger?", cap="20,000?! Am I in DANGER?", gap=0.1),
    dict(who=N, text="Nope, the charge is tiny! Near the knob, it leaps through the air as a hot little spark. Zap!",
         cap="NOPE, the charge is TINY! Near the knob, it LEAPS through the air as a hot little SPARK. ZAP!", gap=0.12),
    dict(who=K_, text="Ever zapped a friend? Comment below, and send this to them!",
         cap="Ever ZAPPED a friend? Comment below... and send this to them!", gap=1.3),
]
META = dict(
    id='ep52_static_shock', loop=True, our_set='room', par_set='room', our_palette=OUR, par_palette=PAR,
    title="Why Do You Get SHOCKED More in Winter? \U0001F300 #Swirlverse",
    description=("Why do you get shocked more in winter? ⚡ Every time you shuffle across a carpet, tiny electrons rub "
                 "onto you. In humid air, a thin film of water on surfaces lets that charge leak away. But heated winter "
                 "air indoors is very dry, so the electrons stay trapped on you.\n"
                 "Keep shuffling and your body can reach about 20,000 volts! It's harmless, because the actual charge is "
                 "tiny. When your finger gets close to a metal doorknob, the charge leaps across the gap as a spark that "
                 "heats the air for an instant: ZAP!\n"
                 "Ever zapped a friend? Comment below \U0001F447\n\n"
                 "Sources: Live Science; McGill Office for Science and Society; University of Alaska Fairbanks Geophysical "
                 "Institute; Desco Industries (ESD voltages); CBS Minnesota.\n\n"
                 "#shorts #science #staticelectricity #funfacts #swirlverse"),
    tags=['why do you get shocked more in winter', 'static shock', 'static electricity', 'why do i get shocked',
          'doorknob shock', 'winter static', 'electrons', 'dry air', 'science facts', 'why facts', 'science shorts',
          'fun facts', 'physics', 'swirlverse', 'animation'],
    topic="why do you get shocked more in winter / static shock (carpet shuffle up to ~20,000-25,000 V - Live Science; 1,500-35,000 V - Desco ESD table; dry winter air traps charge, humid air leaks it via a water film - McGill OSS, UAF Geophysical Institute, Live Science, CBS; heated indoor air ~7% RH - McGill; spark heats the air to plasma - Live Science; tiny charge, harmless - UAF)",
    category='electricity / everyday winter physics',
    hook="K.punch 20,000 VOLTS! / FROM YOUR FINGER?! + spark fingertip->doorknob + shocked Kiko at frame 0 -> room: Kiko touches the knob, ZAP, frizz lines -> carpet close-up: feet shuffle, '-' electrons hop onto Kiko -> SPLIT A/B: HUMID SUMMER (electrons drip away into water droplets) vs DRY WINTER (electrons pile up, glow) -> volt counter climbs to 20,000 V while Kiko shuffles -> Kiko close 'DANGER?!' -> slow-mo finger to knob: electrons rush to fingertip, spark leaps, HOT AIR, TINY CHARGE = SAFE -> punch frame rebuilt with ZAPPED ONE / NEVER chips (loop=True)",
)
DROPS = []

ELEC, ELEC2 = '#4fd8ff', '#1a8fc4'
SPARK = '#e9fbff'
BRASS, BRASS2 = '#ffcf4a', '#c7901a'
DOOR, DOOR2 = '#b9733f', '#8a4f26'
CARPET, CARPET2 = '#c0392b', '#962b20'
SKINC, SKINS = '#f7f5ef', '#d9d4c4'
GOLD = '#ffd43b'
WATERC = '#7fc8ff'

# ------------------------------------------------------------------ sounds
def _zap():
    d = 0.22; t = np.arange(int(d*S.SR))/S.SR
    crack = S.filt(S.noise(d, 9), 'highpass', 2500)*np.exp(-t*28)
    buzz = np.sign(np.sin(2*np.pi*120*t))*np.exp(-t*18)*0.25
    return S.norm(crack + buzz, 0.8)
ZAP = _zap()

# ------------------------------------------------------------------ props
def electron(T, x, y, r=22, glow=0.0, alpha=1.0):
    if glow > 0:
        T.shape(ellipse_pts(x, y, r*1.8, r*1.8), ELEC, lw=0, line=False, alpha=0.25*glow*alpha)
    T.shape(ellipse_pts(x, y, r, r), ELEC, shadow=ELEC2, shade_dir=(1, 0.5), shade_w=0.35, lw=5, alpha=alpha)
    T.stroke([(x - 0.5*r, y), (x + 0.5*r, y)], lw=max(3, r*0.28), col='#ffffff', alpha=alpha)

def bolt_pts(x0, y0, x1, y1, n=7, amp=26, seed=0.0):
    P = []
    for i in range(n + 1):
        f = i/n
        j = 0 if i in (0, n) else amp*math.sin(seed*7.3 + i*2.9)*(1 if i % 2 else -1)
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
        P.append((x0 + dx*f - dy/L*j, y0 + dy*f + dx/L*j))
    return P

def spark(T, x0, y0, x1, y1, t, k=1.0, amp=26):
    if k <= 0.01: return
    sd = math.floor(t*24)
    P = bolt_pts(x0, y0, x1, y1, 7, amp, sd)
    T.stroke(P, lw=44*k, col=ELEC, alpha=0.35)
    T.stroke(P, lw=22*k, col=ELEC)
    T.stroke(P, lw=9*k, col=SPARK)
    for i in range(6):
        a = i*math.pi/3 + sd
        T.stroke([(x1 + 30*math.cos(a), y1 + 30*math.sin(a)), (x1 + 75*k*math.cos(a), y1 + 75*k*math.sin(a))], lw=8, col=SPARK, alpha=0.9)

def knob(T, x, y, s=1.0):
    T.shape(rect(x - 46*s, y - 120*s, 92*s, 240*s), '#e0b04a', shadow=BRASS2, lw=6)
    T.shape(ellipse_pts(x, y, 86*s, 86*s), BRASS, shadow=BRASS2, shade_dir=(1, 0.6), shade_w=0.4, lw=7)
    T.shape(ellipse_pts(x - 26*s, y - 26*s, 22*s, 16*s), '#fff3c0', lw=0, line=False)

def door(T, x, y, w=520, h=1300):
    T.shape(rect(x, y, w, h), DOOR, shadow=DOOR2, shade_dir=(1, 0), shade_w=0.2, lw=8)
    T.shape(rect(x + 60, y + 80, w - 120, h*0.36), '#c98650', lw=6)
    T.shape(rect(x + 60, y + h*0.52, w - 120, h*0.4), '#c98650', lw=6)

def finger(T, tipx, tipy, s=1.0):
    """a pointing hand coming in from the left: palm + finger pointing right, tip at (tipx, tipy)"""
    L = 300*s
    T.shape([(tipx - L - 400*s, tipy - 70*s), (tipx - L, tipy - 70*s), (tipx - L, tipy + 160*s), (tipx - L - 400*s, tipy + 170*s)],
            '#ff8a3d', shadow='#d9661f', lw=8)
    T.shape(ellipse_pts(tipx - L + 10*s, tipy + 60*s, 120*s, 130*s), SKINC, shadow=SKINS, lw=8)
    T.shape([(tipx - L, tipy - 42*s), (tipx - 40*s, tipy - 42*s), (tipx - 40*s, tipy + 42*s), (tipx - L, tipy + 42*s)], SKINC, shadow=SKINS, shade_dir=(0, 1), lw=8)
    T.shape(ellipse_pts(tipx - 40*s, tipy, 42*s, 42*s), SKINC, shadow=SKINS, shade_dir=(0, 1), lw=8)
    T.shape(ellipse_pts(tipx - 55*s, tipy - 8*s, 20*s, 16*s), '#ffe9e0', lw=4)

def carpet(T, y=1350, w=4200):
    T.shape(rect(-1500, y, w, 1200), CARPET, lw=8)
    for i in range(-30, 60):
        for j in range(0, 10):
            x = i*60 + (j % 2)*30
            T.stroke([(x, y + 30 + j*40), (x + 10, y + 12 + j*40)], lw=6, col=CARPET2)

def frizz(T, x, y, t, k=1.0, r=210):
    """static frizz: small zig-zag sparks around the head"""
    if k <= 0.01: return
    sd = math.floor(t*12)
    for i in range(7):
        a = -math.pi*0.95 + i*math.pi*0.15 + 0.08*math.sin(sd + i)
        x0, y0 = x + r*math.cos(a), y + r*math.sin(a)
        x1, y1 = x + (r + 80*k)*math.cos(a), y + (r + 80*k)*math.sin(a)
        T.stroke(bolt_pts(x0, y0, x1, y1, 3, 10, sd + i), lw=8, col=ELEC, alpha=0.95)

def room_bg(T, t):
    SETS['room'](T, OUR, t)

# ------------------------------------------------------------------ shots
PUNCH_BG = ('#3fb7ff', '#0b1446')

def punch_hero(T, t, x, y, k):
    """punch hero: a fingertip and a brass doorknob with a blue spark between them"""
    knob(T, 820, 900, 1.25)
    finger(T, 470, 900, 1.0)
    spark(T, 475, 900, 715, 900, t, 1.6*k, amp=42)

PUNCH_KIKO = pose('shock', 'hands_head', o=0.8, look=(0.4, -0.3), blink=False)

def sh_zap(K, T, t, u):
    """room: Kiko reaches for the door knob - ZAP - frizz sparks around his head"""
    T.cx, T.cy, T.z = 540, 1050, 1.05
    room_bg(T, t)
    door(T, 600, 300, 480, 1050)
    knob(T, 700, 900, 0.7)
    z = u > 0.4
    K.kiko(T, t, **pose('shock' if z else 'neutral', 'point', x=330, y=1650, s=0.9, face=1, look=(0.6, -0.1)))
    if z:
        spark(T, 445, 1000, 640, 905, t, 1.4 if u < 1.4 else 0.0)
        frizz(T, 330, 1050, t, 1.0)
    T.cx, T.cy, T.z = 540, 960, 1.0
    if z and u < 0.6: flash(T.c, t, t - u + 0.4, 0.12, 0.5)
    label(T.c, 'ZAP!', 760, 520, 150, ELEC, 0.08, back((u - 0.4)/0.2, 1.9))
    label(T.c, 'WHY WINTER?!', 540, 270, 110, GOLD, -0.04, 1.0)

def sh_shuffle(K, T, t, u):
    """carpet close-up: socks shuffle, '-' electrons hop off the carpet and up onto Kiko; a counter of electrons grows"""
    T.cx, T.cy, T.z = 540, 1150, 1.0
    room_bg(T, t)
    carpet(T, 1350)
    sx = 380 + 120*math.sin(t*5)
    K.kiko(T, t, **pose('excited', 'arms_up', x=sx, y=1650, s=0.95, face=1, look=(0.3, 0.4)))
    n = int(4 + 22*ease(u/2.6))
    for i in range(n):
        ph = (i*0.37) % 1.0
        hop = (u*1.4 + ph) % 1.0
        if i < 6:     # hopping from carpet up the legs
            ex = sx - 60 + 30*(i % 4) + 20*math.sin(i)
            ey = 1620 - 260*ease(hop)
            electron(T, ex, ey, 20, 0.0, 1.0 - 0.8*hop)
        else:         # stuck on the body
            a = i*2.4; r = 140 + 30*(i % 3)
            electron(T, sx + 0.75*r*math.cos(a), 1450 + 0.55*r*math.sin(a), 18, 0.4)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'ELECTRONS!', 540, 300, 130, ELEC, -0.03, back((u - 0.3)/0.3, 1.6))
    label(T.c, 'SHUFFLE', 830, 1480, 80, '#ffffff', 0.06, back((u - 0.1)/0.3, 1.6))

def half(T, t, u, x0, humid):
    """one half of the A/B split: a little Kiko-free body outline (blob) with electrons; humid side drips them away"""
    cx = x0 + 270
    sky = '#ffd27a' if humid else '#9fd4ff'
    T.flat(rect(x0, -100, 540, 2200), sky)
    if humid:
        for i in range(16):
            wx = x0 + 40 + (i*97) % 460; wy = 380 + (i*173) % 1000 + 30*math.sin(t*2 + i)
            T.shape(ellipse_pts(wx, wy, 14, 18), WATERC, shadow='#4f9fe0', lw=4, alpha=0.85)
    else:
        for i in range(10):
            fx = x0 + 50 + (i*131) % 440; fy = (380 + i*157 + t*90) % 1100 + 350
            T.stroke([(fx - 14, fy), (fx + 14, fy)], lw=5, col='#ffffff'); T.stroke([(fx, fy - 14), (fx, fy + 14)], lw=5, col='#ffffff')
    T.shape(ellipse_pts(cx, 1080, 150, 270), '#ffffff', shadow='#d9d4c4', lw=8)
    T.shape(ellipse_pts(cx, 760, 95, 95), '#ffffff', shadow='#d9d4c4', lw=8)
    gain = ease(u/1.2)
    n = 18
    for i in range(n):
        a = i*2.39996; rr = 40 + 9*(i % 12)
        ex, ey = cx + 0.9*rr*math.cos(a), 1080 + 1.9*rr*math.sin(a)*0.9
        if humid:
            lf = ((u*0.9 + i*0.13) % 1.0)          # each electron drifts off into the damp air
            if i > 4:
                ex += (160 + 60*(i % 3))*lf*(1 if i % 2 else -1); ey += 260*lf
                electron(T, ex, ey, 18, 0.0, max(0.0, 1 - lf))
            else:
                electron(T, ex, ey, 18, 0.0, gain)
        else:
            if i < int(4 + 14*gain): electron(T, ex, ey, 18, 0.5 + 0.5*math.sin(t*6 + i))
    if not humid: frizz(T, cx, 760, t, gain, r=110)

def sh_split(K, T, t, u):
    """SPLIT A/B: HUMID SUMMER (left) leaks the electrons away; DRY WINTER (right) traps them"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    half(T, t, u, 0, True)
    half(T, t, u, 540, False)
    T.flat(rect(528, -100, 24, 2200), '#1d1420')
    label(T.c, 'HUMID', 270, 260, 100, GOLD, -0.03, 1.0)
    label(T.c, 'DRY', 810, 260, 110, '#ffffff', 0.03, 1.0)
    label(T.c, 'LEAKS AWAY', 270, 1480, 66, '#ffffff', 0.0, back((u - 1.0)/0.3, 1.6))
    label(T.c, 'TRAPPED!', 810, 1480, 92, ELEC, 0.03, back((u - 2.6)/0.3, 1.8))
    label(T.c, 'SUMMER', 270, 380, 62, '#ffffff', 0.0, 1.0)
    label(T.c, 'WINTER', 810, 380, 62, '#ffffff', 0.0, 1.0)

def sh_volts(K, T, t, u, dur):
    """volt counter climbs 0 -> 20,000 V while Kiko keeps shuffling; frizz grows"""
    T.cx, T.cy, T.z = 540, 1150, 1.0
    room_bg(T, t)
    carpet(T, 1350)
    v = ease(u/max(0.5, 0.85*dur))
    sx = 400 + 100*math.sin(t*6)
    K.kiko(T, t, **pose('excited' if v < 0.7 else 'shock', 'arms_up', x=sx, y=1650, s=0.9, face=1, look=(0.4, -0.3)))
    for i in range(int(6 + 20*v)):
        a = i*2.4; r = 150 + 35*(i % 3)
        electron(T, sx + 0.75*r*math.cos(a), 1450 + 0.55*r*math.sin(a), 17, 0.6)
    frizz(T, sx, 1080, t, v)
    T.cx, T.cy, T.z = 540, 960, 1.0
    # meter panel
    c = T.c
    c.save(); c.set_source_rgba(0.04, 0.06, 0.18, 0.85); c.rectangle(120, 380, 840, 230); c.fill(); c.restore()
    val = int(round(20000*v/100.0))*100
    label(c, '{:,} V'.format(val), 540, 500, 150, ELEC if v < 1 else GOLD, 0.0, 1.0)
    label(c, 'VOLTS', 540, 290, 100, '#ffffff', -0.03, 1.0)
    if v >= 0.999: label(c, 'WOW!', 850, 700, 100, GOLD, 0.12, back((u - 0.85*dur)/0.25, 1.8))

def sh_danger(K, T, t, u):
    """Kiko close-up, worried, frizz crackling"""
    T.cx, T.cy, T.z = 520, 1180, 1.6
    room_bg(T, t)
    K.kiko(T, t, **pose('worried', 'hands_head', x=540, y=1720, s=0.95, face=1, look=(-0.3, -0.4)))
    frizz(T, 540, 1150, t, 1.0, r=170)
    T.cx, T.cy, T.z = 540, 960, 1.0
    label(T.c, 'DANGER?!', 540, 320, 140, '#ff4f5a', -0.04, back(u/0.25, 1.7))

def sh_leap(K, T, t, u, dur):
    """slow-mo: NOPE + TINY CHARGE, finger glides to the knob, electrons crowd the fingertip, spark leaps, HOT AIR"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    board(T, t, '#0b1446', '#16235e')
    f = clamp(u/max(0.1, dur))
    zap_f = 0.62
    gap = 380 - 190*ease(min(1, f/zap_f))
    kx = 860
    tipx = kx - 110 - gap
    knob(T, kx, 960, 1.3)
    finger(T, tipx, 960, 1.0)
    n = 10
    for i in range(n):
        crowd = ease(min(1, f/zap_f))
        ex = tipx - 260 + 200*crowd + 30*(i % 3)
        ey = 960 + (i - n/2)*22*(1 - 0.6*crowd)
        if f < zap_f + 0.02: electron(T, ex, ey, 16, 0.6)
    if f >= zap_f:
        hot = ease((f - zap_f)/0.1)
        T.shape(ellipse_pts((tipx + kx - 100)/2, 960, 120*hot, 80*hot), '#ff9a3d', lw=0, line=False, alpha=0.3)
        spark(T, tipx + 4, 960, kx - 105, 960, t, 1.6 if f < zap_f + 0.25 else 1.1, amp=34)
    label(T.c, 'NOPE!', 540, 280, 140, '#3ddc84', -0.04, back(u/0.2, 1.8) if f < 0.35 else 0)
    label(T.c, 'TINY CHARGE', 540, 430, 92, '#ffffff', 0.02, back((u - 0.5)/0.3, 1.6) if f < 0.35 else 0)
    if f >= 0.35 and f < zap_f:
        label(T.c, 'SLOW-MO', 540, 300, 110, GOLD, -0.03, 1.0)
    if f >= zap_f:
        label(T.c, 'ZAP!', 540, 290, 170, ELEC, -0.06, back((f - zap_f)*dur/0.2, 1.9))
        label(T.c, 'HOT AIR!', 640, 1260, 100, '#ff9a3d', 0.04, back((f - zap_f - 0.12)*dur/0.3, 1.6))
        label(T.c, 'SAFE', 300, 1380, 80, '#3ddc84', -0.05, back((f - zap_f - 0.25)*dur/0.3, 1.6))

def shots(K):
    K.punch(0.0, '20,000 VOLTS!', sub='FROM YOUR FINGER?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    K.sfx += [(0.05, ZAP, 0.35)]
    t1 = 1.05
    K.custom(t1, sh_zap, sfx='swoop')
    K.sfx += [(t1 + 0.4, ZAP, 0.45)]
    K.custom(K.L(1), sh_shuffle, sfx='swoop')
    K.sfx += [(K.L(1) + 0.4 + 0.45*i, 'tick', 0.18) for i in range(5)]
    K.custom(K.L(2), sh_split, sfx='swoop')
    d3 = K.L(4) - K.L(3)
    K.custom(K.L(3), lambda KK, T, t, u: sh_volts(KK, T, t, u, d3), sfx='whistle_up')
    K.custom(K.L(4), sh_danger, sfx='pop2')
    d5 = K.L(6) - K.L(5)
    K.custom(K.L(5), lambda KK, T, t, u: sh_leap(KK, T, t, u, d5), sfx='nope')
    K.sfx += [(K.L(5) + 0.62*d5, ZAP, 0.5)]
    # LOOP ending: rebuild the punch frame, poll chips on the left, eases back to the exact frame-0 state
    t_end = K.L(6)
    K.punch(t_end, '20,000 VOLTS!', sub='FROM YOUR FINGER?!', hero=punch_hero, bg=PUNCH_BG, kiko_pose=PUNCH_KIKO)
    t2, f2 = K.edl[-1]
    def loop_shot(T, t):
        back_t = t2 + min(1.5, max(0.0, K.TOTAL - 1.0/24 - t))
        f2(T, back_t)
        u = t - t2
        poll_chip(T.c, 250, 1300, 'ZAPPED ONE', '#3a8fd8', back((u - 0.5)/0.3, 1.6))
        poll_chip(T.c, 250, 1440, 'NEVER', '#ff4f3a', back((u - 1.0)/0.3, 1.6))
    K.edl[-1] = (t2, loop_shot)
    K.sfx += [(t_end + 0.5, 'pop', 0.22), (t_end + 1.0, 'pop', 0.22)]

def thumbnail(c, K):
    """'20,000 VOLTS?!' + finger-to-knob spark (shown in the video) + shocked Kiko with frizz"""
    burst(c, W, H, 540, 1100, '#bfefff', '#0b4a8a', spin=0.12)
    T = Toon(c, 0.3, cam=(540, 960, 1.0))
    knob(T, 840, 1050, 1.25)
    finger(T, 480, 1050, 1.0)
    spark(T, 485, 1050, 735, 1050, 0.3, 1.6, amp=42)
    K.kiko(T, 0.3, **dict(PUNCH_KIKO, x=330, y=1950, s=1.0, face=1))
    frizz(T, 330, 1380, 0.3, 1.0, r=200)
    big_text(c, 'WINTER', 540, 240, 170, max_w=1010)
    big_text(c, 'SHOCKS?!', 540, 430, 170, hl=0, hl_col='#4fd8ff', max_w=1010)
    emoji_burst(c, 820, 760, 130, '20,000 V', '#ffb21a', 0.12)
