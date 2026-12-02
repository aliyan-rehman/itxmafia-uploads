"""EP32 - Why does your voice sound weird on recordings? (Short, WHY format with a parallel-world test, built with shortkit)
Format: WHY (everyday mystery) + portal test ("sound only travels through bones" world).
Topic family: senses / sound / everyday tech (today's earlier Shorts were animal eyes and space, so this is a different family).
Gate score: curiosity 5 (almost everyone cringes at their recorded voice), relatable 5 (phones, voice notes, videos),
visual 4 (two sound paths through a head, bass bars, ears-plugged hum test, phone catching only air waves),
fact certainty 4 (university ENT doctor via Scientific American + a peer-reviewed study + encyclopedia),
freshness 3 (common question; our angle: the try-it hum test, the 2013 'you secretly like it' study and a
bones-only parallel world) = 21/25.
Facts (checked):
- Your own voice reaches your inner ear (cochlea) two ways: air conduction (out of the mouth, through the ear canal and
  eardrum) and bone conduction (vibrations straight through the tissues and bones of the head)
  (Timothy E. Hullar, otolaryngologist, Washington University in St. Louis, in Scientific American; Wonderopolis;
  Wikipedia 'Voice confrontation').
- The head boosts the deeper, lower-frequency vibrations, so your voice sounds fuller and deeper to you than it is
  (Scientific American / Hullar; Wonderopolis).
- A recording (microphone) captures only the air-conducted sound, which is what other people hear, so it sounds higher
  and thinner to you (Scientific American; Wonderopolis).
- Blocking the ears (earplugs) leaves you hearing mainly the bone-conducted part (Scientific American / Hullar).
- Hughes & Harrison 2013, 'I Like My Voice Better', Perception (Albright College): 80 men and women rated voice
  recordings; their own voice was secretly included; most did not realise it, and they rated their own recorded voice
  as more attractive than other listeners rated it (ScienceDaily 2013-09-12; Penn State pure; Wikipedia).
- Term 'voice confrontation' from Holzman & Rousey 1966 (J Pers Soc Psychol) - background only, not in the script.
Sources: Scientific American (Hullar, WashU), ScienceDaily / Albright College (Hughes & Harrison 2013, Perception),
Wonderopolis, Wikipedia 'Voice confrontation'.
No real people, no brands (generic phone), no logos.
"""
import math
from shortkit import *
from thumbkit import burst, big_text, arrow, emoji_burst

N, K_ = 'NOVA', 'KIKO'
LINES = [
    dict(who=K_, text="Ew! Why does my voice sound so weird on recordings?",
         cap="Ew! Why does my voice sound so WEIRD on recordings?", gap=0.2),
    dict(who=N, text="Because the voice in your head is not the one everyone else hears!",
         cap="Because the voice in YOUR head is NOT the one everyone else hears!", gap=0.2),
    dict(who=N, text="Your voice reaches your ears two ways: through the air, and through your skull.",
         cap="Your voice reaches your ears two ways: through the AIR... and through your SKULL.", gap=0.2),
    dict(who=N, text="Your head boosts the deep sounds, so you sound richer to you.",
         cap="Your head BOOSTS the deep sounds, so you sound richer to YOU.", gap=0.2),
    dict(who=N, text="Try it: plug your ears and hum. That buzz? Your skull voice!",
         cap="Try it: plug your ears and HUM. That buzz? Your SKULL voice!", gap=0.2),
    dict(who=N, text="A recording only catches the air part: the voice everyone else hears.",
         cap="A recording only catches the AIR part: the voice everyone else hears.", gap=0.2),
    dict(who=K_, text="So my friends hear this voice every day?!", cap="So my friends hear THIS voice every day?!", gap=0.25),
    dict(who=N, text="Good news: in one study, people rated their own voice more attractive, when they didn't know it was theirs.",
         cap="Good news: in one study, people rated their own voice MORE attractive... when they didn't know it was theirs!", gap=0.3),
    dict(who=N, text="But in this parallel world, sound only travels through bones.",
         cap="But in this parallel world, sound only travels through BONES.", gap=0.25),
    dict(who=K_, text="So to chat, we have to bonk heads?!", cap="So to chat, we have to BONK heads?!", gap=0.35),
    dict(who=N, text="Do you like your recorded voice? Comment below. A new parallel world, every day.", gap=1.6),
]
META = dict(
    id='ep32_recorded_voice', our_set='room', par_set='room',
    title="Why Does Your Voice Sound WEIRD on Recordings? \U0001F300 #Swirlverse",
    description=("Why does your voice sound weird on recordings? Because the voice you hear in your head is not the one "
                 "everyone else hears! When you talk, the sound reaches your ears two ways: through the air AND through the "
                 "bones of your skull. Your head boosts the deep, low sounds, so you sound richer to yourself. A microphone "
                 "only catches the air part, which is what everyone else hears. Try it: plug your ears and hum! "
                 "Good news: in a 2013 study of 80 people, they rated their own recorded voice as MORE attractive when they "
                 "didn't know it was theirs. But in this parallel world, sound only travels through bones... \U0001F3A4\n"
                 "Do you like your recorded voice? Yes or cringe? Comment below \U0001F447\n\n"
                 "Real science: Scientific American (Dr. Timothy Hullar, Washington University in St. Louis), "
                 "Hughes & Harrison 2013 (Perception, Albright College). Also: Wonderopolis.\n\n"
                 "#shorts #science #voice #sound #funfacts #swirlverse"),
    tags=['why does my voice sound weird on recordings', 'recorded voice', 'why do i hate my voice', 'voice on recording',
          'bone conduction', 'own voice', 'voice confrontation', 'sound science', 'how hearing works', 'body facts',
          'science shorts', 'parallel world', 'swirlverse'],
    topic='why your voice sounds weird on recordings / voice confrontation (own voice reaches cochlea by air + bone conduction, head boosts low frequencies so you sound deeper to yourself, mic records only air = what others hear; plug ears and hum test; Hughes & Harrison 2013: 80 people rated own unrecognised voice more attractive; bones-only sound world, bonk heads to chat)',
    category='senses / sound',
    hook='Kiko cringes at a phone voice note with the question on screen at 0 s -> YOU HEAR deep wave vs THEY HEAR thin wave by s3 -> two paths (AIR + BONE) head board -> bass bars -> plug-ears hum test -> phone catches air only -> Kiko shock -> 5-star secret rating -> portal (bones-only world, BONK heads)',
)
DROPS = []

DEEP, THIN, BONE = '#ff4fa3', '#4fd8ff', '#ffd43b'

def phone(T, x, y, s, t, wave=None, wave_col=THIN, rec=True):
    """generic smartphone (no brand), screen shows a voice-note waveform"""
    T.shape(rect(x - 110*s, y - 200*s, 220*s, 400*s), '#2a2338', shadow='#18131f', shade_dir=(1, 0), shade_w=0.15, lw=max(3, 8*s))
    T.flat(rect(x - 92*s, y - 175*s, 184*s, 340*s), '#eaf6ff')
    if rec:
        T.dot(x, y + 115*s, 26*s, '#ff2d55'); T.dot(x, y + 115*s, 10*s, '#ffffff')
    amp = 1.0 if wave is None else wave
    pts = []
    for i in range(41):
        xx = x - 80*s + i*4*s
        pts.append((xx, y - 40*s + amp*45*s*math.sin(i*1.3 + tq(t)*14)*math.sin(i/40*math.pi)))
    T.stroke(pts, lw=max(3, 7*s), col=wave_col)

def wave_line(T, x0, x1, y, amp, freq, col, t, lw=14):
    pts = [(x, y + amp*math.sin((x - x0)/freq + tq(t)*9)) for x in np.linspace(x0, x1, 60)]
    T.stroke(pts, lw=lw, col=col)

def head_profile(T, cx, cy, s, skin='#ffd2a8', face=1):
    """simple side-view head facing right (face=1): skull outline, ear dot, inner ear spiral"""
    T.shape(ellipse_pts(cx, cy, 190*s, 220*s, 40), skin, shadow='#e8b48a', shade_dir=(-1, 0.3), shade_w=0.25, lw=9)
    T.shape([(cx + face*150*s, cy - 40*s), (cx + face*230*s, cy + 30*s), (cx + face*165*s, cy + 60*s)], skin, lw=8)
    T.dot(cx + face*120*s, cy - 70*s, 14*s, '#1d1a2e')
    T.stroke([(cx + face*150*s, cy + 110*s), (cx + face*195*s, cy + 105*s)], lw=9, col='#c0392b')
    T.shape(ellipse_pts(cx - face*40*s, cy + 10*s, 40*s, 55*s, 18), '#f3b98c', lw=7)
    sp = [(cx - face*40*s + 16*s*a/6*math.cos(a), cy + 10*s + 16*s*a/6*math.sin(a)) for a in np.linspace(0, 12, 30)]
    T.stroke(sp, lw=6, col='#c0392b')

def sh_cold(K, T, t, u):
    """room: Kiko cringes at a phone playing her voice note; question on screen at 0 s"""
    T.cx, T.cy, T.z = 540, 1080, 1.18 - 0.08*ease(u/2.5)
    K.world(T, t, False)
    K.kiko(T, t, **pose('shock', 'hands_head', x=300, look=(0.8, 0.1)))
    phone(T, 760, 1250, 1.15, t, wave=1.0)
    for i in range(3):
        r = 60 + ((tq(t)*180 + i*60) % 180)
        T.stroke([(760 + r*math.cos(a), 1000 + r*math.sin(a)*0.6) for a in np.linspace(-2.4, -0.7, 12)], lw=8, col=THIN, alpha=0.8)
    label(T.c, 'WHY DOES MY VOICE', 540, 330, 100, '#ffffff', -0.04, back((u - 0.05)/0.3, 1.6))
    label(T.c, 'SOUND SO WEIRD?!', 540, 480, 120, BONE, 0.03, back((u - 0.2)/0.3, 1.6))

def sh_split(K, T, t, u):
    """answer card: YOU HEAR (deep, big wave) vs THEY HEAR (thin wave)"""
    T.cx, T.cy, T.z = 540, 960, 1.0
    T.flat(rect(-500, -500, 1040, 3000), '#4a1f4a'); T.flat(rect(540, -500, 1100, 3000), '#163a5a')
    sl = ease(u/0.35)
    off = 400*(1 - sl)
    head_profile(T, 270 - off, 1100, 0.85)
    head_profile(T, 810 + off, 1100, 0.85, face=-1)
    if u > 0.4:
        wave_line(T, 60, 480, 1500, 55, 38, DEEP, t, lw=18)
        wave_line(T, 600, 1020, 1500, 22, 12, THIN, t, lw=10)
    T.stroke([(540, 0), (540, 1920)], lw=10, col='#1d1a2e')
    label(T.c, 'YOU HEAR', 270, 380, 95, DEEP, -0.04, back((u - 0.15)/0.3, 1.5))
    label(T.c, 'THEY HEAR', 810, 380, 95, THIN, 0.04, back((u - 0.35)/0.3, 1.5))
    label(T.c, 'DEEP', 270, 1370, 120, '#ffffff', -0.03, back((u - 0.7)/0.3, 1.6))
    label(T.c, 'THIN', 810, 1370, 120, '#ffffff', 0.03, back((u - 1.0)/0.3, 1.6))

def sh_paths(K, T, t, u):
    """board: side head. Path 1 = waves out of the mouth curling back to the ear (AIR). Path 2 = vibrations through the skull (BONE)."""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.012*u
    board(T, t, '#1f2a4a', '#2c3a63')
    cx, cy, s = 470, 1060, 1.35
    head_profile(T, cx, cy, s)
    ex, ey = cx - 40*s, cy + 10*s
    mx, my = cx + 210*s, cy + 110*s
    ka = ease((u - 0.2)/1.1)
    if ka > 0:
        a0, a1 = 0.55, -math.pi
        n = int(3 + 30*ka); R = 300*s
        arc = [(cx + R*math.cos(a), cy + R*0.95*math.sin(a)) for a in np.linspace(a0, a0 + (a1 - a0)*ka, n)]
        if ka >= 1: arc.append((ex - 45*s, ey))
        T.stroke(arc, lw=12, col=THIN)
        hx, hy = arc[-1]; T.dot(hx, hy, 16, THIN)
    for i in range(3):
        r = 30 + i*35 + (tq(t)*60 % 35)
        T.stroke([(mx + 20 + r*math.cos(a), my + r*math.sin(a)) for a in np.linspace(-0.9, 0.9, 10)], lw=8, col=THIN)
    kb = ease((u - 1.4)/0.8)
    if kb > 0:
        for i in range(4):
            r = 60 + i*45 + (tq(t)*90 % 45)
            T.stroke([(ex + r*math.cos(a), ey + r*math.sin(a)) for a in np.linspace(-0.6, 0.9, 14)], lw=9, col=BONE, alpha=0.9*kb)
        T.glow(ex, ey, 90*kb, BONE)
    label(T.c, 'AIR', 540, 560, 130, THIN, 0.04, back((u - 0.5)/0.3, 1.5))
    label(T.c, '+ BONE', 540, 1560, 140, BONE, -0.03, back((u - 1.5)/0.3, 1.6))
    label(T.c, '2 WAYS IN', 540, 330, 110, '#ffffff', -0.02, back((u - 0.05)/0.3, 1.5))

def sh_bass(K, T, t, u):
    """board: equalizer bars. Low (bass) bars grow tall = bones boost the deep sounds"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.012*u
    board(T, t)
    k = ease((u - 0.3)/1.0)
    for i in range(8):
        base = 220 + 40*math.sin(i*1.7 + tq(t)*8)
        boost = (1 - i/7)**1.5*620*k
        h = base + boost
        col = mixc(DEEP, THIN, i/7)
        T.shape(rect(150 + i*100 - 38, 1450 - h, 76, h), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.15, lw=7)
    label(T.c, 'LOW', 220, 1540, 70, DEEP, 0, 1)
    label(T.c, 'HIGH', 860, 1540, 70, THIN, 0, 1)
    label(T.c, 'BONES BOOST', 540, 330, 115, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'THE BASS!', 540, 480, 130, DEEP, 0.03, back((u - 0.3)/0.3, 1.5))

def sh_hum(K, T, t, u):
    """room: Kiko plugs her ears and hums; yellow buzz rings around her head"""
    T.cx, T.cy, T.z = 470, 1150, 1.55 + 0.05*ease(u/2.5)
    K.world(T, t, False)
    K.kiko(T, t, **pose('happy', 'hands_head', x=470, closed=True, o=0.0))
    for i in range(4):
        r = 140 + i*55 + (tq(t)*110 % 55)
        T.stroke([(470 + r*math.cos(a), 1130 + r*math.sin(a)) for a in np.linspace(0, 2*math.pi, 30)], lw=8, col=BONE, alpha=0.6)
    for i in range(3):
        kin(T.c, t, 'MMMM', K.S(4) + 0.6 + i*0.35, 230 + i*300, 1550 + 40*(i % 2), 70, BONE, (-0.1, 0.05, -0.05)[i])
    label(T.c, 'TRY IT!', 540, 330, 140, BONE, -0.04, back(u/0.3, 1.6))
    label(T.c, 'PLUG EARS + HUM', 540, 490, 95, '#ffffff', 0.03, back((u - 0.3)/0.3, 1.5))

def sh_record(K, T, t, u):
    """room: Nova talks into a phone; blue air waves go in, yellow bone waves stay in her head and get an X"""
    T.cx, T.cy, T.z = 640, 1060, 1.25
    K.world(T, t, False)
    K.nova(T, t, **pose('excited', 'present', x=420, face=1, look=(0.7, 0)))
    phone(T, 860, 1150, 0.9, t, wave=0.6)
    for i in range(3):
        r = 40 + i*45 + (tq(t)*80 % 45)
        T.stroke([(560 + r*math.cos(a), 990 + r*math.sin(a)) for a in np.linspace(-0.7, 0.7, 10)], lw=9, col=THIN)
    k = ease((u - 0.9)/0.4)
    if k > 0:
        T.stroke([(330, 760), (470, 900)], lw=16*k, col='#ff2d55'); T.stroke([(470, 760), (330, 900)], lw=16*k, col='#ff2d55')
    label(T.c, 'RECORDING =', 640, 400, 105, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, 'AIR ONLY', 640, 550, 130, THIN, 0.03, back((u - 0.3)/0.3, 1.6))

def star(T, x, y, r):
    pts = [(x + (r if j % 2 == 0 else r*0.45)*math.cos(-math.pi/2 + j*math.pi/5), y + (r if j % 2 == 0 else r*0.45)*math.sin(-math.pi/2 + j*math.pi/5)) for j in range(10)]
    T.shape(pts, BONE, shadow='#e0a800', shade_dir=(1, 0.5), shade_w=0.2, lw=7)

def sh_stars(K, T, t, u):
    """board: secret voice test. A 'mystery voice' card gets 5 stars, then flips to 'IT WAS YOU!'"""
    T.cx, T.cy, T.z = 540, 960, 1.0 + 0.012*u
    board(T, t, '#2a1f4a', '#3a2e63')
    T.shape(rect(190, 780, 700, 420), '#ffffff', shadow='#d8d0f0', shade_dir=(1, 0.5), shade_w=0.15, lw=9)
    wave_line(T, 260, 820, 900, 30, 16, THIN, t, lw=10)
    label(T.c, 'MYSTERY VOICE #7', 540, 1110, 60, '#2a1f4a', 0, 1, FONT, 0)
    for i in range(5):
        k = back((u - 0.5 - i*0.25)/0.25, 1.8)
        if k > 0: star(T, 260 + i*140, 1380, 62*k)
    label(T.c, 'SECRET TEST:', 540, 330, 110, '#ffffff', -0.03, back(u/0.3, 1.5))
    label(T.c, '80 PEOPLE', 540, 480, 120, BONE, 0.03, back((u - 0.25)/0.3, 1.5))
    if u > 2.4:
        label(T.c, 'IT WAS YOU!', 540, 1620, 130, DEEP, -0.05, back((u - 2.4)/0.3, 1.8))

def sh_bonk(K, T, t, u):
    """parallel world: Nova and Kiko lean together and bonk heads to talk; buzz rings at the contact point"""
    T.cx, T.cy, T.z = 540, 1150, 1.25 + 0.03*ease(u/2)
    K.world(T, t, True)
    k = ease(u/0.6)
    nx = 860 - 190*k
    kx = 220 + 160*k
    K.nova(T, t, **pose('happy', 'rest', x=nx, face=-1, look=(-0.8, 0)))
    K.kiko(T, t, **pose('excited', 'arms_up', x=kx, face=1, look=(0.8, 0)))
    if u > 0.6:
        cx, cy = (nx + kx)/2, 960
        for i in range(3):
            a = tq(t)*4 + i*2.1
            T.dot(cx + 70*math.cos(a), cy - 120 + 25*math.sin(a), 13, '#ffe066')
        for i in range(3):
            r = 50 + i*45 + (tq(t)*90 % 45)
            T.stroke([(cx + r*math.cos(a), cy + r*math.sin(a)) for a in np.linspace(0, 2*math.pi, 26)], lw=8, col=BONE, alpha=0.6)
        label(T.c, 'BONK!', 540, 700, 140, '#ffe066', 0.1, back((u - 0.6)/0.3, 1.6))
    label(T.c, 'SOUND ONLY', 540, 330, 120, '#ffffff', -0.03, back((u - 0.1)/0.3, 1.5))
    label(T.c, 'IN BONES!', 540, 480, 130, BONE, 0.03, back((u - 0.3)/0.3, 1.5))

def shots(K):
    K.custom(0.0, sh_cold, sfx='pop')
    K.custom(K.L(1), sh_split, sfx='swoop')
    K.custom(K.L(2), sh_paths, sfx='blip')
    K.custom(K.L(3), sh_bass, sfx='blip')
    K.custom(K.L(4), sh_hum, sfx='swoop')
    K.custom(K.L(5), sh_record, sfx='blip')
    K.kcu(K.L(6), par=False, emo='shock', gest='hands_head')
    K.custom(K.L(7), sh_stars, sfx='blip')
    K.hook(K.L(8), portal_line=8, portal_f=0.45)
    K.arrive(tag_text='WORLD #32 · SOUND ONLY IN BONES', hold=1.0)
    K.custom(K.S(9) + 0.9, sh_bonk, sfx='boing')
    K.end(K.L(10), poll=('I LIKE IT', 'I CRINGE'))

def thumbnail(c, K):
    """'YOUR VOICE' + 'SOUNDS WEIRD?!', huge cringing Kiko, phone voice note, 'IT'S YOUR SKULL!' sticker (all in the video)"""
    burst(c, W, H, 560, 1150, '#ffd6ec', '#4a1f4a', spin=0.15)
    T = Toon(c, 1.0, cam=(540, 960, 1.0))
    P = pose('shock', 'hands_head'); P.update(x=330, y=2330, s=2.0, face=1, look=(0.8, 0.1), jit=0)
    K.kiko(T, 1.0, **P)
    phone(T, 820, 1120, 1.55, 0.3, wave=1.0)
    big_text(c, 'YOUR VOICE', 540, 240, 150, max_w=1000)
    big_text(c, 'SOUNDS WEIRD?!', 540, 450, 150, hl=1, hl_col='#ffd43b', max_w=1010)
    emoji_burst(c, 800, 1620, 175, 'SKULL VOICE!', '#ff2d55', -0.12)
    arrow(c, 300, 700, 600, 980, '#ffd43b', 30)
