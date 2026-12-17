# SPINE: Kiko hears that the star he wishes on is already dead, so Nova follows the "star mail" (light) farther and farther out,
# until the answer flips: the stars you see are alive, but one star really was a ghost, and from far away WE are the old picture.
"""LONG15 - Are the Stars You See Already DEAD? (Explained) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-17): DAILY_RUN 'funnel first'. The Short 'How OLD Is the Light You See at Night?' (cmMVejB_if4) has the flattest
retention curve we have ever had (0.99 still watching at 51%, 0.67 at 91%). 'Are the stars we see already dead?' is a classic
typed question (SYFY, BBC Sky at Night, Universe Today, Big Think, EarthSky all answer it). The Short was a ladder of light ages; this
deep dive answers a different question (myth check + the real dead star + who sees dinosaurs).
Competition: mostly articles and generic 'light-years' explainers; our angle is STAR MAIL (postcards) with a myth verdict and a twist.
Research gate: curiosity 5, relatable 5 (everyone has wished on a star), visual 5 (postcards, exploding star, dinosaurs on a screen),
certainty 5 (NASA, BBC Sky at Night, EarthSky, Science News, Scientific American), freshness 3 = 23/25.
Facts and sources (2+ each):
- Light ~300,000 km/s, about 7.5 laps of Earth per second; light-year ~9.46 trillion km / ~5.88 trillion miles; nearest star system
  over 4 light-years (NASA What is a light-year; EarthSky; Space.com).
- Moonlight ~1.3 s (AMNH, PBS, ESA); sunlight ~8 min 20 s (Smithsonian, PBS, ESA). Car at 100 km/h: 9.46e12/100 h = ~10.8 million years
  (our arithmetic).
- Birthday stars: Sirius 8.6 ly, Vega 25.3, Arcturus 36.7, Aldebaran 65.1 (PBS Seeing in the Dark; UCF OpenStax brightest stars).
- Naked-eye stars lie within about 4,000 ly; about one of them dies every 10,000 years or so; 'unlikely, though not impossible' that
  any is already dead (BBC Sky at Night 2025). 'Vast majority within about 1,000 ly', the dead-star claim is 'simply wrong' (SYFY Wire /
  Phil Plait). 'Almost all ... perfectly active' (Universe Today). 'Pretty unlikely' (EarthSky / The Conversation 2025).
- Lifetimes: massive stars a few million years, small ones trillions (NASA Stars); Sun ~10 billion (Universe Today; WorldAtlas).
  1,000 yr / 10 billion yr scaled to an 80-year life = ~4 minutes (our arithmetic) -> 'mailed five minutes ago'.
- Betelgeuse: ~700 ly (NASA; EarthSky 650), would stretch past Jupiter's orbit (NASA), dimmed ~60% in 2019-20 because of a dust cloud
  it threw out (NASA; Scientific American), explosion expected within about 100,000 years (NASA; SciAm 10,000-100,000), could be visible
  in daytime, too far to hurt us (EarthSky; Scientific American).
- Supernova 1987A: seen 23/24 Feb 1987 from Chile; 160,000-170,000 ly, in the Large Magellanic Cloud; naked eye for months from the
  southern half of the world; neutrinos ~3 hours before the light (EarthSky; Science News Explores; Universe Today; PBS).
- Andromeda 2.5 million ly, naked eye (NASA; StarDate). Its biggest stars live only a few million years or less, so some of the stars that
  sent that light are gone by now (NASA lifetimes + distance; Big Think 1-2 million years for the most massive).
- MoM-z14: light left ~13.5 billion years ago, 280 million years after the Big Bang, most distant confirmed galaxy (NASA/Space.com Jan 2026;
  EarthSky Feb 2026). Script says 'one galaxy', no record claim that could age. Sun ~4.5 billion years old (WorldAtlas; NASA).
- Looking back at Earth: 65 ly -> 1961, first human in space; ~2,000 ly -> Roman Empire; ~4,500 ly -> Great Pyramid (c. 2560 BC); 66 million
  ly -> last dinosaurs; the mirror would have to be ~3.4 light-years wide (Scientific American; Futurism 2026).
- Light needs ~3.3 nanoseconds per metre (arithmetic; AMNH Light Speed; AIP Radiations).
Original cast only. No real people named or drawn, no brands. Family friendly."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open
 K("Nova! I wish on that star every night. And now they say it's dead?!", 1, "Nova! I wish on that star every night. And now they say it's DEAD?!"),
 N("Well. This star blew up a hundred and sixty thousand years ago. And nobody on Earth knew, until nineteen eighty seven!", 1,
   "Well... THIS star blew up 160,000 years ago. And nobody on Earth knew, until 1987!"),
 K("So I've been wishing on a ghost?!", 1, "So I've been wishing on a GHOST?!"),
 N("Let's find out. By the end, you'll know which stars are really gone, which one could blow up next, and who could look at Earth and see dinosaurs.", 1,
   "Let's find out. By the end, you'll know which stars are really GONE, which one could blow up NEXT, and who could look at Earth and see DINOSAURS."),
 K("Dinosaurs?! Okay. I'm staying!", 1, gap=0.8),
 # 2 star mail
 N("Start with light. It's the fastest thing there is. In one second, it could circle the Earth more than seven times.", 2,
   "Start with LIGHT. It's the fastest thing there is. In one second, it could circle the Earth more than 7 times."),
 K("So it gets here instantly!", 2),
 N("Almost. But space is huge. So think of light as mail. Every star is sending you postcards.", 2, "Almost. But space is HUGE. So think of light as MAIL. Every star is sending you postcards."),
 N("A postcard from the Moon takes about one second. From the Sun, about eight minutes.", 2, "A postcard from the MOON takes about 1 second. From the SUN, about 8 minutes."),
 N("So if the Sun suddenly vanished, you'd still see it shining, for eight more minutes.", 2, "So if the Sun suddenly vanished, you'd STILL see it shining, for 8 more minutes."),
 K("Enough time for one last ice cream!", 2),
 N("And the next closest star? Its postcards take more than four years.", 2, "And the next closest star? Its postcards take more than 4 YEARS."),
 K("Worst mail service ever.", 2, gap=0.8),
 # 3 light-year
 N("That's what a light year is. It sounds like time. But it's a distance. It's how far light travels in one year.", 3,
   "That's what a LIGHT-YEAR is. It sounds like time. But it's a DISTANCE: how far light travels in one year."),
 K("And how far is that?", 3),
 N("About nine and a half trillion kilometres. In a car, with no stops, that's more than ten million years.", 3,
   "About 9.5 TRILLION km (6 trillion miles). In a car, with no stops, that's more than 10 MILLION years."),
 K("Are we there yet?", 3),
 N("No. But here's the trick. If a star is ten light years away, its light left ten years ago. You see that star as it was back then.", 3,
   "No. But here's the trick. If a star is 10 light-years away, its light left 10 YEARS AGO. You see that star as it was back then.", gap=0.8),
 # 4 birthday star
 N("And that means, you can find your birthday star. The star whose light left around the time you were born.", 4,
   "And that means, you can find your BIRTHDAY STAR: the star whose light left around the time you were born."),
 N("Nine years old? Look at Sirius, the brightest star in the night sky.", 4, "9 years old? Look at SIRIUS, the brightest star in the night sky."),
 K("Hey! That light is as old as me!", 4),
 N("Twenty five? That's Vega. Thirty seven? Arcturus.", 4, "25? That's VEGA. 37? ARCTURUS."),
 N("And Grandpa, who's sixty five, gets Aldebaran. The orange eye of Taurus, the bull.", 4, "And Grandpa, who's 65, gets ALDEBARAN: the orange eye of Taurus, the bull."),
 K("Grandpa's light has been travelling his whole life. And it only just got here!", 4, gap=0.8),
 # 5 myth
 K("But wait. If the light is that old, then all those stars could be dead by now!", 5, "But wait. If the light is THAT old, then all those stars could be DEAD by now!"),
 N("That's a famous claim. Most of the stars you see are already dead. So, is it true?", 5, "That's a famous claim: \"Most of the stars you see are already dead.\" So... is it TRUE?"),
 N("It's a myth!", 5, "It's a MYTH!"),
 N("Because stars live for an incredibly long time. The Sun gets about ten billion years. And small, red stars can shine for trillions.", 5,
   "Because stars live for an incredibly LONG time. The Sun gets about 10 BILLION years. And small, red stars can shine for TRILLIONS."),
 N("Now look at the mail. Nearly every star you can see is less than four thousand light years away. So its postcard is a few thousand years old, at most.", 5,
   "Now look at the mail. Nearly every star you can see is less than 4,000 light-years away. So its postcard is a few thousand years old, at most."),
 N("For a star like the Sun, a thousand years is nothing. It's like a friend mailed you a postcard five minutes ago.", 5,
   "For a star like the Sun, 1,000 years is nothing. It's like a friend mailed you a postcard 5 MINUTES ago."),
 K("And I'm asking, are you a great grandpa yet?", 5, "And I'm asking: \"Are you a great-grandpa yet?\""),
 N("Exactly! One astronomer did the sums. Of all the stars you can see, only about one dies every ten thousand years.", 5,
   "Exactly! One astronomer did the sums: of all the stars you can see, only about ONE dies every 10,000 years."),
 K("So my wishing star is fine?", 5),
 N("Almost certainly. It's still up there, shining.", 5, gap=0.8),
 # 6 betelgeuse
 N("But some stars live fast. The biggest ones burn their fuel so quickly, that they only last a few million years.", 6, "But some stars live FAST. The biggest ones burn their fuel so quickly, that they only last a few MILLION years."),
 N("Meet Betelgeuse. The red shoulder of Orion. You can spot it on a clear winter night.", 6, "Meet BETELGEUSE. The red shoulder of Orion. You can spot it on a clear winter night."),
 N("If you swapped it with our Sun, it would reach past Jupiter.", 6, "If you swapped it with our Sun, it would reach past JUPITER."),
 K("It would swallow the Earth?! Like a snack?!", 6),
 N("Yep. And in twenty nineteen, it suddenly started going dark. People wondered. Is it about to explode?", 6, "Yep. And in 2019, it suddenly started going DARK. People wondered: is it about to EXPLODE?"),
 N("But no. It had just coughed out a giant cloud of dust, and the dust blocked its light.", 6),
 K("A star burp!", 6),
 N("One day, it really will explode. Scientists expect it sometime in the next hundred thousand years.", 6, "One day, it really WILL explode. Scientists expect it sometime in the next 100,000 years."),
 N("You might even see it in the daytime! And don't worry. It's much too far away to hurt us.", 6),
 K("But could it be gone already?", 6),
 N("It's about seven hundred light years away. So if it blew up five hundred years ago, the postcard is still in the mail. We wouldn't know. But it's probably still there.", 6,
   "It's about 700 light-years away. So if it blew up 500 years ago, the postcard is STILL in the mail. We wouldn't know! But it's probably still there."),
 N("But the weirdest part is still coming. Because once, this really happened.", 6, "But the WEIRDEST part is still coming. Because once, this REALLY happened.", gap=0.8),
 # 7 1987
 N("February, nineteen eighty seven. A mountain in Chile. An astronomer is taking a photo of the night sky.", 7, "February 1987. A mountain in Chile. An astronomer is taking a photo of the night sky."),
 N("And in the picture, there's a bright star. That wasn't there the night before.", 7, "And in the picture, there's a BRIGHT STAR. That wasn't there the night before."),
 K("Somebody added a star?!", 7),
 N("Somebody lost one. A giant star had exploded, in a small galaxy next door.", 7, "Somebody LOST one. A giant star had EXPLODED, in a small galaxy next door."),
 N("But its light needed about a hundred and sixty thousand years to get here. When it blew up, people were still making tools out of stone!", 7,
   "But its light needed about 160,000 YEARS to get here. When it blew up, people were still making tools out of stone!"),
 N("And all that time, its old postcards kept arriving. I'm fine! Still shining! But the star was already gone.", 7,
   "And all that time, its old postcards kept arriving. \"I'm fine! Still shining!\" But the star was already GONE."),
 K("That's the spookiest mail ever.", 7),
 N("And the first news wasn't even light. Tiny ghost particles, called neutrinos, got here about three hours earlier.", 7,
   "And the first news wasn't even light. Tiny ghost particles, called NEUTRINOS, got here about 3 hours earlier."),
 K("Spoiler alert!", 7),
 N("For months, people in the southern half of the world could see the explosion with their own eyes. No telescope needed.", 7, gap=0.8),
 # 8 far away
 N("Now let's go even further. On a very dark night, look for this faint smudge. That's a whole galaxy. Andromeda.", 8,
   "Now let's go even FURTHER. On a very dark night, look for this faint smudge. That's a whole galaxy: ANDROMEDA."),
 N("Its light is two and a half million years old. And remember, the biggest stars only live a few million years.", 8, "Its light is 2.5 MILLION years old. And remember: the biggest stars only live a few million years."),
 K("So some of those stars are gone!", 8, "So some of those stars ARE gone!"),
 N("Yes! For them, the myth is true. And with a giant space telescope, you can look back almost to the beginning.", 8, "Yes! For them, the myth is TRUE. And with a giant space telescope, you can look back almost to the BEGINNING."),
 N("This galaxy's light left thirteen and a half billion years ago. There was no Earth. There wasn't even a Sun.", 8,
   "This galaxy's light left 13.5 BILLION years ago. There was no Earth. There wasn't even a Sun."),
 N("The biggest, brightest stars in this picture have been gone for more than thirteen billion years.", 8, "The biggest, brightest stars in this picture have been gone for more than 13 BILLION years."),
 K("It's a baby photo of the universe!", 8, gap=0.8),
 # 9 dinosaurs
 N("And now, turn around. If you see the past when you look out there. What does somebody out there see, when they look at you?", 9,
   "And now, TURN AROUND. If you see the past when you look out there... what does somebody out there see, when they look at YOU?"),
 K("Uh oh.", 9),
 N("Earth sends postcards too! From sixty five light years away, you'd see nineteen sixty one. The first human flying into space.", 9,
   "Earth sends postcards too! From 65 light-years away, you'd see 1961: the first human flying into space."),
 N("From two thousand light years away, the Roman Empire. From four and a half thousand, the Great Pyramid, being built.", 9,
   "From 2,000 light-years away: the ROMAN EMPIRE. From 4,500: the GREAT PYRAMID, being built."),
 N("And from sixty six million light years away? Dinosaurs. Still walking around.", 9, "And from 66 MILLION light-years away? DINOSAURS. Still walking around!", gap=0.4),
 K("So somewhere out there, the dinosaurs are still on TV?!", 9),
 N("In theory, yes! But to see one, your telescope would need a mirror more than three light years wide.", 9, "In theory, yes! But to see one, your telescope would need a mirror more than 3 LIGHT-YEARS wide."),
 K("I'm going to need a bigger backpack.", 9),
 N("And it even works in this room. The light from Kiko's face needs a few billionths of a second to reach you.", 9, "And it even works in this room. The light from Kiko's face needs a few BILLIONTHS of a second to reach you."),
 N("So you have never seen anything exactly as it is right now. Everything you've ever seen, is the past.", 9, "So you have NEVER seen anything exactly as it is right now. Everything you've ever seen is the PAST."),
 K("So I'm a tiny bit older than I look!", 9, gap=0.8),
 # 10 recap + poll
 N("Quick recap. The stars you see at night? Almost all alive. Betelgeuse? Probably still there.", 10, "Quick recap. The stars you see at night? Almost all ALIVE. Betelgeuse? Probably still there."),
 N("The star of nineteen eighty seven? Gone, long before anyone knew. And in the farthest galaxies? The biggest stars are long gone.", 10,
   "The star of 1987? GONE, long before anyone knew. And in the farthest galaxies? The biggest stars are long gone."),
 K("Good night, wishing star. I knew you were okay.", 10),
 N("Your turn. You have a magic telescope, pointed at Earth's past. What do you watch first? The dinosaurs? Or the pyramid being built?", 10,
   "Your turn. You have a magic telescope, pointed at Earth's past. What do you watch first? The DINOSAURS? Or the PYRAMID being built?"),
 K("Dinosaurs! Obviously!", 10),
 N("Tell us in the comments. And to find out how old tonight's starlight is, watch our short. A new parallel world, every day.", 10, gap=1.8),
]
CHAPTERS = {1: 'Is your wishing star dead?', 2: 'Light is star mail', 3: 'What is a light-year?', 4: 'Find your birthday star',
            5: 'Are the stars already dead?', 6: 'Betelgeuse: next to explode?', 7: 'The star that was already gone', 8: 'Seeing 13.5 billion years back',
            9: 'Who can see our dinosaurs?', 10: 'Recap + your pick'}
META = dict(id='long15_dead_stars', title='Are the Stars You See Already DEAD? (Explained) \U0001F300',
    description=("Are the stars you see already dead? Nova and Kiko follow the \"star mail\" to find out. Light needs time to travel, so you always "
                 "see a star as it was when its light left. But are most of the stars in the night sky really gone? (Spoiler: that's a myth!)\n"
                 "You'll find your birthday star, meet Betelgeuse (about 700 light-years away, expected to explode within about 100,000 years), "
                 "see the star that was already gone for about 160,000 years before anyone knew (Supernova 1987A), look back 13.5 billion years, "
                 "and find out who could look at Earth and still see dinosaurs.\n"
                 "Never look straight at the Sun.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NASA (light-years, star lifetimes, Betelgeuse); BBC Sky at Night Magazine 2025 and SYFY Wire (are the stars already "
                 "dead?); Universe Today; EarthSky / The Conversation; PBS Seeing in the Dark (birthday stars); Science News Explores (Supernova "
                 "1987A); Space.com (galaxy MoM-z14); Scientific American (could aliens see dinosaurs?); AMNH; ESA; StarDate. The car trip, the "
                 "'five minutes' postcard and the Roman and pyramid distances are our own arithmetic.\n\n"
                 "#stars #space #betelgeuse #science #swirlverse"),
    tags=['are the stars we see already dead', 'are stars already dead', 'dead stars', 'light year explained', 'what is a light year',
          'betelgeuse', 'betelgeuse supernova', 'supernova 1987a', 'birthday star', 'looking back in time', 'can aliens see dinosaurs',
          'speed of light', 'space facts', 'swirlverse'])
THINK = (7, 8)

# ===== SHOTS =====
from longkit import *
import random

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
INK = '#1b1422'
SFX = []
_rng = random.Random(7)
STARS = [(_rng.uniform(0, 1920), _rng.uniform(0, 1080), _rng.uniform(1.5, 4.0), _rng.uniform(0, 6.28)) for _ in range(160)]

def rot(pts, cx, cy, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx)*ca - (y - cy)*sa, cy + (x - cx)*sa + (y - cy)*ca) for x, y in pts]

def stat_bg(T, t, u, col='#1f2450', grid='#2c3366'):
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, col, grid)

def eyes2(T, x, y, s, closed, gap=30, r=10):
    for sx in (-1, 1):
        ex = x + sx*gap*s
        if closed: T.stroke([(ex - 13*s, y), (ex, y + 8*s), (ex + 13*s, y)], lw=max(4, 6*s), col=INK)
        else: T.dot(ex, y, r*s, INK); T.dot(ex + 3*s, y - 4*s, 3.5*s, '#ffffff')

def eye1(T, x, y, s, closed, r=11):
    if closed: T.stroke([(x - 14*s, y), (x, y + 8*s), (x + 14*s, y)], lw=max(4, 6*s), col=INK)
    else: T.dot(x, y, r*s, INK); T.dot(x + 3*s, y - 4*s, 4*s, '#ffffff')
# ---------------------------------------------------------------- reaction shots + cards
def kiko_r(prop=None, txt=None, col=PINK, par=False, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.8, sm=0.6, er=46, look=(-0.6, -0.3), armF=((-120, -200), 20)); P.update(kw)
        sh_kcu(T, t, t0, par=par, extra=P)
        if prop: prop(T, t, u)
        if txt: label(T.c, txt, 440 if len(txt) < 14 else 480, 800, 120 if len(txt) < 11 else 92 if len(txt) < 16 else 74, col, -0.04, back((t - t0 - 0.3)/0.3, 1.7))
    return f

def nova_r(prop=None, txt=None, col=GOLD, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.7, sm=0.6, armF=((-150, -140), 40), look=(0.8, -0.2)); P.update(kw)
        sh_ncu(T, t, t0, extra=P)
        if prop: prop(T, t, u)
        if txt: kin(T.c, t, txt, t0 + 0.5, 1340, 190, 84 if len(txt) < 16 else 66, col, -0.04)
    return f

def two_r(extra=None, kp=None, np_=None, par=False, txt=None, col=GOLD):
    def f(T, t, t0):
        sh_twoshot(T, t, t0, par=par, kp=kp or dict(brow=0.7, sm=0.5, er=46), np_=np_ or dict(brow=0.7, sm=0.6, armF=((-200, -150), 30)), extra_draw=extra)
        if txt: kin(T.c, t, txt, t0 + 0.5, W/2, 150, 84, col, -0.03)
    return f
def scene(bgf, draw, title=None, tcol=GOLD, sub=None, scol='#ffffff', z=(1.0, 0.012), cxy=(960, 540), ty=120, sy=900, tdel=0.3, sdel=1.2):
    def f(T, t, t0):
        u = t - t0; c = T.c
        cam(T, cxy[0], cxy[1], z[0] + z[1]*u); bgf(T, t)
        draw(T, t, u)
        old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
        if title: label(c, title, W/2, ty, 96 if len(title) < 22 else 76, tcol, -0.02, back((u - tdel)/0.3, 1.5))
        if sub: label(c, sub, W/2, sy, 68, scol, 0, back((u - sdel)/0.3, 1.5), FONT, 10)
        T.cx, T.cy, T.z = old
    return f

def kiko_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.7, sm=0.6, er=48); P.update(kw)
    draw_kiko(T, kiko_talk(t, P))

def nova_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=1, look=(0.6, -0.2), brow=0.7, sm=0.6); P.update(kw)
    draw_nova(T, nova_talk(t, P))
ICE = '#bfe8ff'; DEEP = '#0b1030'
def galaxy(T, x, y, r, t, col='#c9a7ff', core='#fff2c8', tilt=1.0, spin=0.15, arms=4):
    T.glow(x, y, r*0.55, col, ((1.6, 0.10), (1.2, 0.16)), sy=tilt)
    for arm in range(arms):
        pts = []
        for i in range(40):
            v = i/39; a = arm*2*math.pi/arms + v*3.6 + t*spin
            pts.append((x + r*v*math.cos(a), y + r*v*math.sin(a)*tilt))
        T.stroke(pts, lw=max(2, r*0.09), col=col, alpha=0.85)
    T.glow(x, y, r*0.18, core, ((1.6, 0.4), (1.0, 0.9)), sy=tilt)

NIGHT1, NIGHT2 = '#0a1038', '#34509f'
def grad(T, top, bot, y1=900):
    for i in range(10): T.flat(rect(-1500, -1500 + (i > 0)*(1500 + i*y1/10), 5000, (1500 + y1/10) if i == 0 else y1/10 + 2), mixc(top, bot, i/9))
    T.flat(rect(-1500, y1, 5000, 1500), bot)
def stars_bg(T, t, n=150, a=1.0):
    for (x, y, r, ph) in STARS[:n]: T.dot(x, y, r*(0.65 + 0.35*math.sin(t*2 + ph*3)) + 0.6, mixc('#141a44', '#ffffff', a))
def space_bg(T, t, top='#070a28', bot='#231a5a', n=150):
    cam(T, 960, 540, 1.0); grad(T, top, bot, 1080); stars_bg(T, t, n)
def hills(T, t, hy=800, n=140, top=NIGHT1, bot=NIGHT2):
    cam(T, 960, 540, 1.0); grad(T, top, bot, hy); stars_bg(T, t, n)
    T.shape([(-200, hy + 30), (250, hy - 60), (700, hy + 20), (1200, hy - 70), (1650, hy + 10), (2200, hy - 50), (2200, 1500), (-200, 1500)], '#27406f', lw=8)
    T.shape([(-200, hy + 110), (500, hy + 60), (1100, hy + 120), (1700, hy + 70), (2200, hy + 110), (2200, 1500), (-200, 1500)], '#1d3158', lw=8)
def tit(c, u, s, y=190, size=110, col=GOLD, d=0.3, rot_=-0.025, x=W/2): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def sub_(c, u, s, y=890, size=66, col='#ffffff', d=1.0, x=W/2): label(c, s, x, y, size, col, 0, back((u - d)/0.3, 1.5), FONT, 11)

# ---------------------------------------------------------------- original props
def pstar(T, t, x, y, r, col='#ffe27a', mood='happy', look=(0, 0), glow=1.0, talk=False):
    """a star character: spiky glowing ball with a face. moods: happy, worried, sleepy, ghost, shock"""
    a = 0.75 if mood == 'ghost' else 1.0
    if glow > 0: T.glow(x, y, r*1.1, col, ((2.0 + 0.1*math.sin(t*3), 0.10*glow), (1.5, 0.16*glow), (1.22, 0.25*glow)))
    if mood == 'ghost':
        T.shape(star(x, y - r*0.06, r*1.36, r*1.0, 12, math.pi/12 + 0.05*math.sin(t*2)), '#cfdcff', lw=max(4, r*0.05), alpha=0.95)
        T.stroke([(x + r*0.52*math.cos(a_), y - r*1.5 + r*0.13*math.sin(a_)) for a_ in [2*math.pi*i/24 for i in range(25)]], lw=max(5, r*0.09), col=GOLD)
        w = [(x + r*math.cos(-math.pi + i*math.pi/16), y + r*math.sin(-math.pi + i*math.pi/16)) for i in range(17)]
        w += [(x + r - 2*r*i/12, y + r*1.15 + (0.2*r if i % 2 else 0) + 5*math.sin(t*5 + i)) for i in range(13)]
        T.shape(w, '#e4ecff', shadow='#b4c2ee', shade_dir=(1, 0.2), shade_w=0.2, lw=8, alpha=0.92)
    else:
        T.shape(star(x, y, r*1.22, r*0.98, 12, t*0.25), mixc(col, '#ffffff', 0.35), lw=max(4, r*0.05))
        T.shape(ellipse_pts(x, y, r*0.92, r*0.92, 44), col, shadow=mixc(col, '#c03a10', 0.35), shade_dir=(1, 0.5), shade_w=0.2, lw=max(4, r*0.06))
    ey = y - r*0.12; bl = blinkf(t, 3.1, x*0.01)
    for sx in (-1, 1):
        ex = x + sx*r*0.32
        if mood == 'sleepy' or bl: T.stroke([(ex - r*0.14, ey), (ex, ey + r*0.08), (ex + r*0.14, ey)], lw=max(4, r*0.07))
        else:
            er = r*(0.22 if mood == 'shock' else 0.17)
            T.shape(ellipse_pts(ex, ey, er, er*1.15, 22), '#ffffff', lw=max(3, r*0.045)); T.dot(ex + look[0]*er*0.4, ey + look[1]*er*0.4, er*0.5)
        if mood in ('worried', 'ghost'): T.stroke([(ex - sx*r*0.14, ey - r*0.36), (ex + sx*r*0.16, ey - r*0.26)], lw=max(4, r*0.06))
    my = y + r*0.34
    if talk or mood == 'shock':
        o = 0.5 + 0.4*abs(math.sin(t*9)) if talk else 1.0
        T.shape(ellipse_pts(x, my + r*0.04, r*0.17, r*0.17*o, 20), '#5a1630', lw=max(3, r*0.045))
    elif mood in ('happy', 'sleepy'): T.stroke([(x + r*0.26*math.cos(a_), my - r*0.12 + r*0.2*math.sin(a_)) for a_ in [math.pi*i/10 for i in range(11)]], lw=max(4, r*0.06))
    else: T.stroke([(x - r*0.18, my + r*0.06), (x, my - r*0.02), (x + r*0.18, my + r*0.06)], lw=max(4, r*0.06))
    if mood == 'happy':
        for sx in (-1, 1): T.flat(ellipse_pts(x + sx*r*0.56, y + r*0.16, r*0.13, r*0.09, 14), '#ff7a6a', 0.55)

def postcard(T, t, x, y, s=1.0, ro=0.0, col='#ffb84a', txt=None, wings=True, pic='star', tcol='#ffffff'):
    c = T.c; R = lambda p: rot(p, x, y, ro)
    if wings:
        f = math.sin(t*16)*34*s
        for sx in (-1, 1): T.shape(R([(x + sx*120*s, y - 30*s), (x + sx*215*s, y - 80*s - f), (x + sx*235*s, y - 20*s - f), (x + sx*190*s, y + 8*s - f*0.5), (x + sx*120*s, y + 20*s)]), '#ffffff', lw=max(3, 6*s))
    T.shape(R(rect(x - 140*s, y - 92*s, 280*s, 184*s)), '#fffaf0', lw=max(4, 7*s))
    T.shape(R(rect(x - 124*s, y - 76*s, 248*s, 152*s)), '#1c2a6a', lw=max(2, 4*s))
    if pic == 'star': T.shape(R(star(x - 62*s, y, 52*s, 23*s, 5, -math.pi/2 + 0.2*math.sin(t*3))), col, lw=max(3, 5*s))
    elif pic == 'ball': T.shape(R(ellipse_pts(x - 62*s, y, 46*s, 46*s, 26)), col, lw=max(3, 5*s))
    T.shape(R(rect(x + 64*s, y - 66*s, 48*s, 54*s)), '#ff5a8a', lw=max(2, 4*s))
    if txt:
        q = R([(x + 40*s, y + 36*s)])[0]; label(c, txt, q[0], q[1], 46*s, tcol, ro, 1.0, 'Luckiest Guy', 9*s)

def mailbox(T, t, x, y, s=1.0, flag=True, web=False):
    T.shape(rect(x - 18*s, y - 250*s, 36*s, 250*s), '#8a5a3a', lw=7)
    T.shape([(x - 150*s, y - 250*s)] + [(x - 150*s + 0*i, y - 250*s) for i in range(1)] + [(x - 150*s, y - 360*s)] + [(x - 75*s + 75*s*math.cos(math.pi + i*math.pi/12), y - 360*s + 75*s*math.sin(math.pi + i*math.pi/12)) for i in range(13)] + [(x + 160*s, y - 435*s), (x + 190*s, y - 380*s), (x + 190*s, y - 250*s)], '#e8404a', shadow='#b82834', shade_dir=(0, 1), shade_w=0.25, lw=8)
    T.shape([(x - 140*s, y - 262*s), (x - 140*s, y - 358*s)] + [(x - 75*s + 64*s*math.cos(math.pi + i*math.pi/12), y - 360*s + 64*s*math.sin(math.pi + i*math.pi/12)) for i in range(13)] + [(x - 12*s, y - 262*s)], '#4a1420', lw=6)
    if flag: T.stroke([(x + 110*s, y - 330*s), (x + 110*s, y - 480*s)], lw=10*s); T.shape(rect(x + 110*s, y - 490*s, 74*s, 46*s), GOLD, lw=6)
    if web:
        for a in range(5): T.stroke([(x - 138*s, y - 420*s), (x - 138*s + 120*s*math.cos(a*0.38), y - 420*s + 130*s*math.sin(a*0.38))], lw=3, col='#ffffff')
        for q in (45, 85): T.stroke([(x - 138*s + q*s*math.cos(a*0.38), y - 420*s + q*s*math.sin(a*0.38)) for a in range(5)], lw=3, col='#ffffff')

def earth(T, t, x, y, r, spin=0.5, face=False):
    T.glow(x, y, r, '#7fd0ff', ((1.18, 0.18), (1.08, 0.3)))
    T.shape(ellipse_pts(x, y, r, r, 60), '#2f7fe0', shadow='#1f5fb0', shade_dir=(1, 0.4), shade_w=0.25, lw=8)
    c = T.c; c.save(); T._path(T.X(ellipse_pts(x, y, r*0.98, r*0.98, 60))); c.clip()
    for k in range(5):
        ph = (k*0.42 + t*0.06*spin) % 2.1 - 1.05; yy = [-0.35, 0.3, -0.05, 0.55, -0.6][k]
        T.shape([(x + r*(ph*1.2 + (0.26 + 0.07*math.sin(j*2.3 + k))*math.cos(j*math.pi/7)), y + r*(yy + (0.2 + 0.06*math.cos(j*1.7 + k))*math.sin(j*math.pi/7))) for j in range(14)], '#5fc06a', lw=6)
    c.restore()
    if face:
        for sx in (-1, 1): T.shape(ellipse_pts(x + sx*r*0.3, y - r*0.1, r*0.16, r*0.19, 20), '#ffffff', lw=6); T.dot(x + sx*r*0.3, y - r*0.1, r*0.07)
        T.stroke([(x + r*0.26*math.cos(a_), y + r*0.2 + r*0.18*math.sin(a_)) for a_ in [math.pi*i/10 for i in range(11)]], lw=8)

def moon_(T, x, y, r):
    T.glow(x, y, r, '#fff6cf', ((1.6, 0.10), (1.25, 0.2)))
    T.shape(ellipse_pts(x, y, r, r, 44), '#f4f0dc', shadow='#cfc9ae', shade_dir=(1, 0.4), shade_w=0.22, lw=7)
    for (a, b, q) in ((-0.35, -0.25, 0.2), (0.3, 0.2, 0.26), (-0.12, 0.48, 0.14), (0.34, -0.42, 0.12)): T.shape(ellipse_pts(x + a*r, y + b*r, q*r, q*r, 18), '#dcd6bc', lw=4)

def boom(T, t, x, y, r, k, seed=3):
    """an exploding star: rays + shells + sparks, k 0 -> 1 expands"""
    if k <= 0: return
    R = r*ease(k); rr = random.Random(seed)
    T.glow(x, y, R, '#ff9a5a', ((1.6, 0.12), (1.25, 0.2)))
    for (q, col) in ((1.0, '#ff5a6a'), (0.82, '#ff9a3d'), (0.62, '#ffd84d'), (0.38, '#fffbe0')):
        T.shape(star(x, y, R*q*1.12, R*q*0.74, 14, t*0.3 + q*5), col, lw=7 if q == 1.0 else 5)
    for i in range(26):
        a = rr.uniform(0, 6.28); d = R*(1.15 + rr.uniform(0, 0.75)*k); T.dot(x + d*math.cos(a), y + d*math.sin(a), rr.uniform(4, 12), ['#ffd84d', '#ff8ad0', '#ffffff'][i % 3])

def remnant(T, t, x, y, r):
    for j, (q, col) in enumerate(((1.0, '#ff5a8a'), (0.72, '#ffb84a'))):
        T.stroke([(x + r*q*(1 + 0.05*math.sin(5*a + t))*math.cos(a), y + r*q*0.8*(1 + 0.05*math.sin(4*a))*math.sin(a)) for a in [i*2*math.pi/40 for i in range(41)]], lw=16 - 5*j, col=col, alpha=0.75)
    for i in range(16): a = i*0.393 + t*0.1; T.dot(x + r*0.86*math.cos(a), y + r*0.69*math.sin(a), 9, '#fff2b0')

def trex(T, t, x, y, s=1.0, face=1, walk=True, col='#6fbf4a'):
    """an original chubby T. rex; (x, y) = feet centre"""
    f = face; b = 8*math.sin(tq(t)*5)*s if walk else 0; dk = mixc(col, '#10401a', 0.35); P = lambda pts: [(x + f*a*s, y + q*s + b) for a, q in pts]
    T.shape(P([(-70, -250), (-210, -200), (-360, -230), (-420, -300), (-340, -170), (-200, -110), (-60, -130)]), col, shadow=dk, shade_dir=(0, 1), lw=8)
    for sx, ph in ((-50, 0.0), (50, math.pi)):
        l = 26*math.sin(tq(t)*5 + ph) if walk else 0
        T.shape([(x + f*(sx - 38)*s, y - 150*s + b), (x + f*(sx + 46)*s, y - 150*s + b), (x + f*(sx + 30 + l)*s, y - 30*s), (x + f*(sx + 74 + l)*s, y), (x + f*(sx - 30 + l)*s, y)], dk if sx < 0 else col, lw=8)
    T.shape(P(ellipse_pts(0, -230, 140, 125, 36)), col, shadow=dk, shade_dir=(-1*f, 0.4), shade_w=0.2, lw=8)
    T.shape(P(ellipse_pts(45, -205, 78, 84, 26)), '#d9efb0', lw=0, line=False)
    T.shape(P([(20, -300), (40, -450), (150, -440), (140, -290)]), col, lw=0, line=False); T.stroke(P([(10, -330), (30, -430)]), lw=8); T.stroke(P([(134, -360), (138, -280)]), lw=8)
    T.shape(P([(0, -560), (70, -600), (190, -590), (290, -540), (300, -480), (280, -430), (60, -420), (-10, -470)]), col, shadow=dk, shade_dir=(0, 1), shade_w=0.18, lw=8)
    T.stroke(P([(290, -478), (200, -468), (110, -474)]), lw=8)
    for i in range(5): T.shape(P([(270 - i*34, -474), (248 - i*34, -474), (259 - i*34, -446)]), '#ffffff', lw=4)
    T.shape(P(ellipse_pts(120, -540, 28, 32, 20)), '#ffffff', lw=6); T.dot(x + f*128*s, y - 538*s + b, 12*s); T.dot(x + f*270*s, y - 530*s + b, 6*s)
    T.shape(P([(120, -280), (196, -262), (206, -232), (180, -240), (120, -250)]), col, lw=7)
    for i in range(4): T.shape(P([(-110 + i*8 - i*62, -318 + i*38), (-76 - i*62, -322 + i*40), (-104 - i*62, -364 + i*42)]), ORNG, lw=5)

def longneck(T, t, x, y, s=1.0, face=-1, col='#7aa8d8'):
    f = face; dk = mixc(col, '#1a2a5a', 0.35); w = 14*math.sin(t*1.2); P = lambda pts: [(x + f*a*s, y + q*s) for a, q in pts]
    for sx in (-120, -40, 70, 140): T.shape(P(rect(sx - 28, -170, 56, 170)), dk if sx in (-40, 140) else col, lw=8)
    T.shape(P([(-160, -190), (-330, -150), (-470, -60), (-330, -100), (-160, -130)]), col, lw=8)
    T.shape(P([(100, -270), (190, -430), (250 + w, -590), (330 + w, -620), (390 + w, -590), (385 + w, -550), (310 + w, -540), (270, -420), (210, -220)]), col, lw=8)
    T.shape(P(ellipse_pts(0, -220, 210, 115, 40)), col, shadow=dk, shade_dir=(0, 1), shade_w=0.22, lw=8); T.flat(P([(105, -262), (170, -330), (215, -290), (205, -200), (120, -190)]), col)
    T.dot(x + f*(338 + w)*s, y - 588*s, 9*s)

def jungle(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#ff9f6a', '#ffe9b0', 760); T.shape(ellipse_pts(1560, 260, 90, 90, 40), '#fff2c0', lw=7)
    T.shape([(-100, 800), (180, 520), (320, 480), (420, 520), (700, 800)], '#a0705a', lw=8); T.shape([(300, 482), (345, 490), (420, 518), (270, 520)], '#ff5a3a', lw=5)
    for j in range(4): ph = (t*0.2 + j/4) % 1; T.shape(ellipse_pts(340 + 60*ph, 450 - 190*ph, 36 + 50*ph, 28 + 36*ph, 20), '#8a7a8a', lw=0, alpha=0.6*(1 - ph), line=False)
    T.shape([(-200, 790), (600, 750), (1300, 800), (2200, 760), (2200, 1500), (-200, 1500)], '#6aa84a', lw=8)
    for x, s in ((60, 1.2), (1840, 1.35), (1130, 0.7)):
        T.shape([(x - 16*s, 860), (x + 16*s, 860), (x + 26*s, 860 - 330*s), (x + 2*s, 860 - 330*s)], '#8a5a34', lw=7)
        for k in range(6):
            a = -0.3 - k*0.5 + 0.04*math.sin(t*2 + k); hx, hy = x + 14*s, 860 - 330*s
            T.shape([(hx, hy), (hx + 120*s*math.cos(a), hy + 100*s*math.sin(a) - 26*s), (hx + 210*s*math.cos(a), hy + 130*s*math.sin(a) + 30*s), (hx + 110*s*math.cos(a), hy + 80*s*math.sin(a) + 12*s)], '#3f8a3a', lw=6)

def rocket(T, t, x, y, s=1.0, ro=0.0):
    R = lambda p: rot(p, x, y, ro)
    fl = 70 + 24*math.sin(t*30)
    T.shape(R([(x - 34*s, y + 170*s), (x, y + (190 + fl)*s), (x + 34*s, y + 170*s)]), ORNG, lw=6); T.shape(R([(x - 16*s, y + 170*s), (x, y + (170 + fl*0.6)*s), (x + 16*s, y + 170*s)]), GOLD, lw=0, line=False)
    for sx in (-1, 1): T.shape(R([(x + sx*52*s, y + 60*s), (x + sx*112*s, y + 176*s), (x + sx*46*s, y + 160*s)]), '#ff4f6a', lw=7)
    T.shape(R([(x, y - 210*s), (x + 44*s, y - 130*s), (x + 58*s, y), (x + 48*s, y + 170*s), (x - 48*s, y + 170*s), (x - 58*s, y), (x - 44*s, y - 130*s)]), '#f4f6ff', shadow='#c4cce4', shade_dir=(1, 0), shade_w=0.25, lw=8)
    q = R([(x, y - 60*s)])[0]; T.shape(ellipse_pts(q[0], q[1], 30*s, 30*s, 24), '#7fd8ff', lw=7)

def temple(T, x, y, s=1.0):
    T.shape(rect(x - 250*s, y - 40*s, 500*s, 40*s), '#e8dcc0', lw=7)
    for i in range(6): T.shape(rect(x - 220*s + i*84*s, y - 270*s, 40*s, 232*s), '#fff6e0', shadow='#d8c8a0', shade_dir=(1, 0), lw=6)
    T.shape(rect(x - 250*s, y - 312*s, 500*s, 44*s), '#e8dcc0', lw=7); T.shape([(x - 270*s, y - 310*s), (x, y - 430*s), (x + 270*s, y - 310*s)], '#fff6e0', shadow='#d8c8a0', shade_dir=(0, 1), lw=8)
def pyramid(T, t, x, y, s=1.0, done=0.7):
    n = 8
    for i in range(int(n*done) + 1):
        w = (520 - i*62)*s; h = 46*s
        T.shape(rect(x - w/2, y - (i + 1)*h, w, h), '#f0c870' if i % 2 else '#e4b65a', lw=6)
        for j in range(1, int(w/(70*s))): T.stroke([(x - w/2 + j*70*s, y - (i + 1)*h + 5), (x - w/2 + j*70*s, y - i*h - 5)], lw=4, col='#b88a3a')
    k = (t*0.22) % 1; bx = x + (330 - 190*k)*s; by = y - (10 + 220*k)*s
    T.stroke([(x + 360*s, y), (x + 120*s, y - 270*s)], lw=14*s, col='#a8743a'); T.shape(rot(rect(bx - 30*s, by - 52*s, 60*s, 46*s), bx, by, -0.85), '#f7dc98', lw=6)
    person_icon(T, bx + 62*s, by + 6*s, 1.1*s, '#c85a3a')

def scope(T, x, y, s=1.0, a=-0.7, col='#e8ecf8'):
    """backyard telescope pointing along angle a"""
    for q in (-60, 0, 60): T.stroke([(x, y - 150*s), (x + q*s, y)], lw=max(5, 12*s), col='#5a607a')
    R = lambda p: rot(p, x, y - 160*s, a)
    T.shape(R(rect(x - 130*s, y - 196*s, 290*s, 72*s)), col, shadow='#b4bcd8', shade_dir=(0, 1), lw=7); T.shape(R(rect(x + 150*s, y - 208*s, 36*s, 96*s)), '#3a6ae0', lw=6); T.shape(R(rect(x - 168*s, y - 178*s, 42*s, 36*s)), '#3a3f5a', lw=6)

def space_scope(T, t, x, y, s=1.0):
    """generic space telescope: gold hexagon mirror on a layered shade (original simplified design)"""
    for i in range(4): T.shape([(x - 290*s + i*14*s, y + 130*s + i*22*s), (x + 290*s - i*14*s, y + 130*s + i*22*s), (x + 210*s, y + 176*s + i*22*s), (x - 210*s, y + 176*s + i*22*s)], ['#c9b8ff', '#a894ee', '#8a78d4', '#6f60b8'][i], lw=6)
    for (a, b) in [(0, 0)] + [(math.sqrt(3)*math.cos(i*math.pi/3), math.sqrt(3)*math.sin(i*math.pi/3)) for i in range(6)]:
        hx, hy = x + a*62*s, y - 60*s + b*62*s
        T.shape([(hx + 60*s*math.cos(math.pi/6 + j*math.pi/3), hy + 60*s*math.sin(math.pi/6 + j*math.pi/3)) for j in range(6)], '#ffcf4a', shadow='#e0a020', shade_dir=(1, 1), shade_w=0.2, lw=6)
    T.stroke([(x - 130*s, y + 60*s), (x, y - 270*s), (x + 130*s, y + 60*s)], lw=9*s, col='#3a3f5a'); T.shape(ellipse_pts(x, y - 270*s, 26*s, 26*s, 18), '#3a3f5a', lw=5)

def stamp(c, u, s, d, x=W/2, y=520, size=300, col='#ff2d55', ro=-0.12):
    if u < d: return
    k = 1 + 1.4*(1 - ease((u - d)/0.16)); c.save(); c.translate(x, y); c.rotate(ro); c.scale(k, k)
    c.select_font_face('Luckiest Guy', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); w = c.text_extents(s).x_advance + size*0.5; h = size*1.18
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(1, 1, 1, 0.94); c.fill_preserve(); c.set_source_rgba(*hexc(col)); c.set_line_width(size*0.1); c.stroke(); c.restore()
    label(c, s, x, y, size*k, col, ro, 1.0)

def orion(T, t, x, y, s=1.0, red=1.0, pulse=0.0):
    P = {'b': (-150, -230), 'g': (120, -210), '1': (-48, 10), '2': (0, -8), '3': (48, -26), 's': (-110, 240), 'r': (150, 220)}
    Q = {k: (x + a*s, y + b*s) for k, (a, b) in P.items()}
    for a, b in (('b', 'g'), ('b', '1'), ('g', '3'), ('1', '2'), ('2', '3'), ('1', 's'), ('3', 'r')): T.stroke([Q[a], Q[b]], lw=5, col='#8fa6ff', alpha=0.6)
    for k in 'g123sr': X, Y = Q[k]; T.glow(X, Y, 14*s, '#cfe0ff', ((2.4, 0.2), (1.5, 0.4))); T.dot(X, Y, 12*s, '#ffffff')
    X, Y = Q['b']; r = (30 + 5*pulse*math.sin(t*5))*s*red
    T.glow(X, Y, r, '#ff6a3a', ((2.6, 0.18), (1.7, 0.35))); T.dot(X, Y, r, '#ff7a4a'); return X, Y

def ghosts(T, t, n=7, seed=4):
    r_ = random.Random(seed)
    for i, (gx, gy) in enumerate(((150, 260), (430, 400), (190, 600), (1490, 400), (1770, 270), (1740, 610))): pstar(T, t + i, gx, gy + 14*math.sin(t*1.5 + i), r_.uniform(62, 84), mood='ghost', glow=0.6)

def close(bgf, txt=None, col=PINK, prop=None, ty=250, tx=560, **kw):
    """Kiko close-up outside under the stars"""
    def f(T, t, t0):
        u = t - t0; bgf(T, t)
        if prop: prop(T, t, u)
        P = dict(brow=0.8, er=52, sm=0.5, look=(-0.5, -0.3)); P.update(kw); P['er'] = min(P['er'], 54); P['look'] = (max(-0.5, P['look'][0]), P['look'][1])
        kiko_at(T, t, 1370, 1330, 1.6, **P)
        if txt: label(T.c, txt, tx, ty, 104 if len(txt) < 13 else 82 if len(txt) < 19 else 66, col, -0.04, back((u - 0.3)/0.3, 1.7))
    return f
HILL = lambda T, t: hills(T, t, 800)
SPACE = lambda T, t: space_bg(T, t)
BLUE = lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#1f2450', '#2c3366'))
PURP = lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#3a1f5a', '#4c2e72'))

# ---------------------------------------------------------------- chapter 1: cold open
def sh_o1(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 820); pstar(T, t, 560, 380 + 10*math.sin(t*2), 160, mood='ghost', glow=1.0, look=(0.6, 0.5))
    kiko_at(T, t, 1330, 1150, 1.25, brow=-0.7, sm=-0.6, er=52, look=(-0.5, -0.6), armF=((-190, -170), 20))
    label(c, 'DEAD?!', 560, 730, 190, PINK, -0.05, 1.0)
def sh_o2(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t)
    if u < 0.7: pstar(T, t, 960, 480, 130 + 30*u, '#8fc8ff', 'shock')
    else: boom(T, t, 960, 480, 330, (u - 0.7)/0.6); flash(c, t, t0 + 0.7, 0.3, 0.9)
    label(c, '160,000 YEARS AGO', W/2, 190, 130, GOLD, -0.025, back((u - 1.4)/0.3, 1.7))
    if u > 4.6: label(c, 'WE FOUND OUT IN 1987!', W/2, 840, 116, PINK, 0.02, back((u - 4.6)/0.3, 1.7))
sh_o3 = close(HILL, 'A GHOST?!', PINK, lambda T, t, u: pstar(T, t, 560 + 60*math.sin(t*1.2), 560, 150, mood='ghost'), brow=1.0, sm=-0.7, armF=((-60, -250), 10), armB=((60, -250), -10))
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#141a52', '#3a2470')
    for i, (nm, col, d) in enumerate((('GONE?', SKYB, 2.0), ('NEXT?', ORNG, 4.0), ('DINOSAURS?!', GOLD, 5.6))):
        x = 340 + i*620; k = back((u - d + 0.5)/0.35, 1.4)
        if k <= 0.02:
            kk = back((u - 0.5 - i*0.15)/0.3, 1.4); T.shape(rect(x - 270*kk, 500 - 250*kk, 540*kk, 500*kk), '#1a2058', lw=9) if kk > 0.05 else None; label(c, '?', x, 500, 260, '#5a68c8', 0.05*math.sin(t*3 + i), kk); continue
        T.shape(rect(x - 270*k, 500 - 250*k, 540*k, 500*k), ['#22317a', '#5a2440', '#3f7a4a'][i], lw=9)
        if k > 0.9:
            if i == 0: pstar(T, t, x, 480, 120, mood='ghost')
            elif i == 1: pstar(T, t, x, 480, 130 + 8*math.sin(t*12), '#ff6a3a', 'worried')
            else: trex(T, t, x - 30, 730, 0.72)
        label(c, nm, x, 845, 84, col, -0.02, k)
    tit(c, u, 'BY THE END, YOU\'LL KNOW...', 165, 84, d=0.4)
sh_o5 = close(HILL, "I'M STAYING!", MINT, lambda T, t, u: trex(T, t, 520, 960, 1.0), sm=1.0, brow=1.0, o=0.6, armF=((-190, -230), 10))

# ---------------------------------------------------------------- chapter 2: star mail
def sh_m1(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); earth(T, t, 960, 560, 230)
    a = max(0, u - 2.0)*2*math.pi*1.6; n = 26
    for i in range(n):
        b = a - i*0.07; X, Y = 960 + 400*math.cos(b), 560 + 170*math.sin(b)
        if u > 2.0 and not (math.sin(b) < -0.1 and abs(math.cos(b)) < 0.55): T.dot(X, Y, 20*(1 - i/n) + 3, mixc('#fff6b0', '#ff9a3d', i/n))
    if u > 2.0: label(c, 'LAP %d' % min(7, int(a/(2*math.pi)) + 1), 1580, 560, 120, GOLD, 0, 1.0)
    tit(c, u, 'LIGHT: 300,000 KM/S', 190, 110); sub_(c, u, '(186,000 MILES PER SECOND)', 880, 62, d=1.2)
    if u > 6.0: [label(c, q_, 320, 500 + i*110, 96, PINK, -0.02, back((u - 6.0 - i*0.1)/0.3, 1.6)) for i, q_ in enumerate(('7+ LAPS', 'IN 1 SEC!'))]
sh_m2 = kiko_r(None, 'INSTANT!', GOLD, brow=0.9, sm=1.0, er=50)
def sh_m3(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 820); mailbox(T, t, 1560, 930, 1.05)
    for i, (x, y, col) in enumerate(((240, 300, '#ffe27a'), (640, 220, '#ff9a6a'), (1060, 280, '#9fd0ff'))):
        pstar(T, t, x, y, 84, col, 'happy', (0.5, 0.6)); ph = (u*0.32 + i*0.33) % 1
        if u > 2.0: postcard(T, t + i, x + (1440 - x)*ease(ph), y + 60 + (500 - y)*ease(ph) - 160*math.sin(math.pi*ph), 0.85 - 0.25*ph, 0.25*math.sin(t*3 + i), col)
    label(c, 'LIGHT = STAR MAIL', 800, 790, 120, GOLD, -0.025, back((u - 2.4)/0.3, 1.7))
def sh_m4(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); earth(T, t, 1650, 540, 170)
    moon_(T, 420, 330, 105); T.glow(330, 740, 120, '#ffd43b', ((1.7, 0.15), (1.3, 0.25))); T.shape(ellipse_pts(330, 740, 120, 120, 40), '#ffd43b', shadow='#ffab2b', lw=8)
    for (x0, y0, d, dur, col, nm, cc, ly) in ((540, 330, 0.8, 0.9, '#f4f0dc', '1.3 SECONDS', ICE, 215), (480, 740, 3.6, 2.2, '#ffd43b', '8 MINUTES', GOLD, 855)):
        T.stroke([(x0, y0), (1450, y0 + (540 - y0)*0.75)], lw=6, col='#6f7fd0', alpha=0.8); k = clamp((u - d)/dur)
        if u > d: postcard(T, t, x0 + 60 + (1390 - x0 - 60)*ease(k), y0 + (540 - y0)*0.75*ease(k), 0.75, 0.1*math.sin(t*4), col, pic='ball'); label(c, nm, 930, ly, 92, cc, 0, back((u - d - 0.2)/0.3, 1.6))
def sh_m5(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); gone = u > 1.5
    if not gone: T.glow(420, 520, 210, '#ffd43b', ((1.6, 0.15), (1.25, 0.25))); T.shape(ellipse_pts(420, 520, 210, 210, 50), '#ffd43b', shadow='#ffab2b', lw=9); eyes2(T, 420, 490, 2.2, False, 34, 11)
    else:
        for i in range(24): a = i*math.pi/12; T.stroke([(420 + 190*math.cos(a), 520 + 190*math.sin(a)), (420 + 190*math.cos(a + 0.14), 520 + 190*math.sin(a + 0.14))], lw=7, col='#8a94d0')
        if u < 1.9: boom(T, t, 420, 520, 120, 0.6 - (u - 1.5))
        label(c, 'GONE!', 420, 520, 110, '#c4ccff', -0.04, back((u - 1.7)/0.3, 1.6))
    x0 = 660 if not gone else 660 + min(560, (u - 1.5)*95)
    T.flat([(x0, 440), (1420, 400), (1420, 680), (x0, 600)], '#ffe680', 0.5); earth(T, t, 1570, 540, 190, face=True)
    s = max(0, int(480 - max(0, u - 1.9)*60)); label(c, '%d:%02d' % (s//60, s % 60), 1060, 250, 170, GOLD, 0, back((u - 1.9)/0.3, 1.6))
    if u > 3.0: label(c, 'YOU STILL SEE THE SUN!', W/2, 850, 100, '#ffffff', -0.015, back((u - 3.0)/0.3, 1.6))
def cone(T, x, y, s):
    T.shape([(x - 60*s, y - 120*s), (x + 60*s, y - 120*s), (x, y + 90*s)], '#e0a050', lw=7); [T.stroke([(x - 50*s + i*34*s, y - 116*s), (x - 18*s + i*16*s, y + 10*s)], lw=4, col='#a86e2a') for i in range(4)]
    T.shape(ellipse_pts(x, y - 160*s, 74*s, 70*s, 30), '#ff9fc4', shadow='#e87aa6', lw=7); T.shape(ellipse_pts(x + 4*s, y - 250*s, 58*s, 54*s, 30), '#fff2c8', lw=7); T.dot(x + 4*s, y - 312*s, 18*s, '#ff3b5c')
sh_m6 = close(lambda T, t: (cam(T, 960, 540, 1.0), grad(T, '#4fa8f0', '#ffe2b0', 900)), 'LAST ICE CREAM!', PINK, lambda T, t, u: (T.shape(ellipse_pts(300, 560, 120, 120, 40), '#ffd43b', lw=8), cone(T, 780, 720, 1.7)), tx=640, sm=1.0, brow=0.9)
def sh_m7(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); earth(T, t, 1640, 540, 150); pstar(T, t, 260, 540, 110, '#ff8a6a', 'happy', (0.8, 0)); T.stroke([(400, 540), (1460, 540)], lw=6, col='#6f7fd0')
    k = clamp((u - 1.6)/3.6)
    for i in range(1, 5): x = 400 + 960*i/4.25; T.stroke([(x, 510), (x, 570)], lw=8, col=GOLD); label(c, 'YEAR %d' % i, x, 640, 56, GOLD if k*4.25 >= i else '#7a84c0', 0, 1.0, FONT, 8)
    postcard(T, t, 420 + 920*k, 440, 0.9, 0.06*math.sin(t*5), '#ff8a6a'); tit(c, u, 'THE NEXT CLOSEST STAR', 190, 104); label(c, 'MORE THAN 4 YEARS!', W/2, 830, 116, PINK, -0.02, back((u - 3.4)/0.3, 1.7))
sh_m8 = close(HILL, 'STILL WAITING...', SKYB, lambda T, t, u: mailbox(T, t, 560, 960, 1.25, False, True), brow=-0.6, sm=-0.5, look=(-0.5, 0.2), tx=580, ty=240)

# ---------------------------------------------------------------- chapter 3: light-year
def sh_y1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); tit(c, u, 'LIGHT-YEAR', 200, 170, d=0.2)
    T.shape(ellipse_pts(480, 520, 130, 130, 40), '#ffffff', lw=9); T.stroke([(480, 520), (480, 430)], lw=12); T.stroke([(480, 520), (480 + 70*math.cos(t*2), 520 + 70*math.sin(t*2))], lw=9, col=RED); label(c, 'TIME?', 480, 730, 92, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))
    if u > 2.9: T.stroke([(370, 410), (590, 630)], lw=30, col=RED); T.stroke([(590, 410), (370, 630)], lw=30, col=RED)
    k = ease((u - 3.4)/1.6)
    if u > 3.2:
        T.shape(rect(820, 470, 860, 100), GOLD, lw=9); [T.stroke([(820 + i*86, 470), (820 + i*86, 510 if i % 5 else 535)], lw=6) for i in range(11)]
        T.glow(820 + 860*k, 420, 24, '#fff6b0', ((2.4, 0.3), (1.5, 0.6))); T.dot(820 + 860*k, 420, 22, '#ffffff'); T.stroke([(820, 420), (820 + 860*k, 420)], lw=10, col='#fff6b0'); label(c, 'DISTANCE!', 1250, 730, 110, GOLD, -0.02, back((u - 3.4)/0.3, 1.7))
sh_y2 = kiko_r(None, 'HOW FAR?', SKYB, brow=-0.2, sm=0.1, look=(-0.5, -0.5))
def car(T, t, x, y, s=1.0, kiko=True):
    if kiko: c = T.c; c.save(); T._path(T.X(rect(x - 400*s, y - 900*s, 800*s, 790*s))); c.clip(); draw_kiko(T, kiko_talk(t, dict(x=x - 20*s, y=y + 75*s, s=0.62*s, face=1, look=(0.4, 0), brow=-0.4, sm=-0.4, legs=False))); c.restore()
    T.shape([(x - 290*s, y - 40*s), (x - 280*s, y - 130*s), (x - 150*s, y - 140*s), (x - 120*s, y - 148*s), (x + 110*s, y - 148*s), (x + 270*s, y - 120*s), (x + 300*s, y - 40*s)], '#ff5a6a', shadow='#c93a4c', shade_dir=(0, 1), lw=9)
    T.shape([(x + 120*s, y - 146*s), (x + 70*s, y - 240*s), (x + 84*s, y - 244*s), (x + 150*s, y - 142*s)], '#bfe8ff', lw=6)
    for sx in (-170, 180): T.shape(ellipse_pts(x + sx*s, y - 36*s, 62*s, 62*s, 30), '#2a2440', lw=8); a = t*9; T.shape(ellipse_pts(x + sx*s, y - 36*s, 28*s, 28*s, 18), '#d8dce8', lw=5); T.stroke([(x + sx*s, y - 36*s), (x + sx*s + 26*s*math.cos(a), y - 36*s + 26*s*math.sin(a))], lw=5)
def road(T, t, v=900):
    space_bg(T, t); T.shape([(-100, 790), (2020, 790), (2020, 1300), (-100, 1300)], '#4a4468', lw=9); [T.flat(rect((i*260 - t*v) % 2340 - 200, 890, 140, 18), '#ffe98a') for i in range(9)]
def sh_y3(T, t, t0):
    u = t - t0; c = T.c; road(T, t, 1200); car(T, t, 620, 830, 0.95)
    label(c, '9,500,000,000,000 KM', W/2, 220, 134, GOLD, -0.015, back((u - 0.3)/0.3, 1.5)); sub_(c, u, '(6 TRILLION MILES)', 340, 70, d=1.0)
    if u > 3.6: label(c, '%s YEARS' % '{:,}'.format(int(10.8e6*ease((u - 3.6)/2.6))), 1350, 560, 104, PINK, 0, back((u - 3.6)/0.3, 1.5))
def sh_y4(T, t, t0):
    u = t - t0; c = T.c; road(T, t, 700); car(T, t, 960, 930, 1.75); label(c, 'ARE WE THERE YET?', W/2, 190, 120, PINK, -0.03, back((u - 0.2)/0.3, 1.6))
def sh_y5(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 840); pstar(T, t, 360, 360, 130, '#9fd0ff', 'happy', (0.6, 0.5)); nova_at(T, t, 1560, 1180, 1.05, face=-1, look=(-0.7, -0.5), armF=((150, -160), -40))
    T.stroke([(500, 420), (1330, 620)], lw=8, col='#fff3a8', alpha=0.8); k = clamp((u - 2.4)/3.0); postcard(T, t, 620 + 480*k, 450 + 110*k, 1.0, 0.2, '#9fd0ff', '2016')
    label(c, '10 LIGHT-YEARS', 880, 300, 92, GOLD, 0.0, back((u - 1.6)/0.3, 1.6))
    if u > 5.6: label(c, "YOU SEE IT AS IT WAS 10 YEARS AGO", 830, 850, 66, '#ffffff', 0, back((u - 5.6)/0.3, 1.5))

# ---------------------------------------------------------------- chapter 4: birthday star
def partyhat(T, x, y, s, col=PINK): T.shape([(x - 62*s, y), (x + 62*s, y), (x + 10*s, y - 150*s)], col, shadow=mixc(col, '#000000', 0.25), lw=7); T.dot(x + 10*s, y - 152*s, 18*s, GOLD); [T.dot(x - 24*s + i*26*s, y - 30*s - (i % 2)*34*s, 9*s, '#ffffff') for i in range(3)]
def confetti(T, t, n=40):
    r_ = random.Random(12)
    for i in range(n): x = r_.uniform(0, 1920); y = (r_.uniform(0, 1100) + t*170*r_.uniform(0.7, 1.3)) % 1100; T.flat(rot(rect(x, y, 20, 12), x, y, t*3 + i), [PINK, GOLD, MINT, SKYB][i % 4])
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#1c1552', '#5a2a80'); confetti(T, t); pstar(T, t, 960, 540, 190, '#ffe27a', 'happy'); partyhat(T, 960, 360, 1.15)
    cake(T, 380, 800, 1.3, 0, t); cake(T, 1540, 800, 1.3, 0, t); tit(c, u, 'YOUR BIRTHDAY STAR', 880 - 50, 130, GOLD, 1.2)
def agecard(T, t, u, x, age, nm, ly, col, w=620, d=0.0):
    c = T.c; k = back((u - d)/0.3, 1.4)
    if k <= 0.05: return
    T.shape(rect(x - w/2*k, 520 - 340*k, w*k, 680*k), '#18205c', lw=10)
    if k < 0.9: return
    pstar(T, t + x, x, 520, 125, col, 'happy'); label(c, 'AGE %s' % age, x, 275, 120, GOLD, -0.02, 1.0); label(c, nm, x, 735, 92 if len(nm) < 9 else 78, col, 0, 1.0); label(c, ly, x, 818, 54, '#ffffff', 0, 1.0, FONT, 8)
def sh_b2(T, t, t0): u = t - t0; hills(T, t, 860); agecard(T, t, u, 640, 9, 'SIRIUS', '8.6 LIGHT-YEARS', '#bfe0ff'); nova_at(T, t, 1420, 1200, 1.15, face=-1, look=(-0.8, -0.2), armF=((-190, -170), 30)); label(T.c, 'BRIGHTEST STAR OF THE NIGHT!', 1380, 235, 56, PINK, -0.02, back((u - 2.2)/0.3, 1.5))
sh_b3 = close(HILL, 'SAME AGE AS ME!', GOLD, lambda T, t, u: (pstar(T, t, 560, 560, 150, '#bfe0ff', 'happy', (0.6, 0.2)), partyhat(T, 560, 425, 0.9)), tx=600, ty=185, sm=1.0, brow=0.9, armF=((-200, -210), 10))
def sh_b4(T, t, t0): u = t - t0; space_bg(T, t, '#1c1552', '#4a2a80'); agecard(T, t, u, 560, 25, 'VEGA', '25 LIGHT-YEARS', '#cfe4ff', d=0.1); agecard(T, t, u, 1360, 37, 'ARCTURUS', '37 LIGHT-YEARS', '#ffb25a', d=1.7)
def taurus(T, t, x, y, s):
    """an original outline bull head made of stars"""
    P = [(0, 130), (-70, 20), (-110, -60), (-250, -190), (70, 20), (120, -70), (270, -210)]; Q = [(x + a*s, y + b*s) for a, b in P]
    T.shape([(x - 120*s, y - 70*s), (x + 120*s, y - 70*s), (x + 70*s, y + 130*s), (x, y + 170*s), (x - 70*s, y + 130*s)], '#3a3f8a', lw=6, alpha=0.6)
    for sx in (-1, 1): T.stroke([(x + sx*110*s, y - 60*s), (x + sx*200*s, y - 100*s), (x + sx*255*s, y - 210*s)], lw=22*s, col='#5a62b8', alpha=0.8)
    for a, b in ((0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6)): T.stroke([Q[a], Q[b]], lw=5, col='#aab8ff')
    for q in Q: T.glow(q[0], q[1], 12*s, '#cfe0ff', ((2.0, 0.3),)); T.dot(q[0], q[1], 11*s, '#ffffff')
    e = (x + 50*s, y - 10*s); T.glow(e[0], e[1], 34*s, '#ff8a3d', ((2.2 + 0.2*math.sin(t*4), 0.25), (1.5, 0.45))); T.dot(e[0], e[1], 32*s, '#ff9a4a'); return e
def grandpa_at(T, t, x, y, s, **kw): P = dict(t=t, x=x, y=y, s=s, face=1, look=(0.5, -0.6), brow=0.6, sm=0.8, blink=blinkf(t, 3.7)); P.update(kw); draw_adult(T, P, GRANDPA)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 840); e = taurus(T, t, 1280, 440, 1.25); grandpa_at(T, t, 470, 1180, 1.15, armF=((-170, -170), 30)); label(c, 'AGE 65', 480, 270, 120, GOLD, -0.03, back((u - 1.0)/0.3, 1.6)); label(c, 'ALDEBARAN', 1300, 800, 120, ORNG, -0.02, back((u - 2.2)/0.3, 1.6))
    if u > 3.2: T.stroke([(e[0] + 70, e[1] - 10), (e[0] + 330, e[1] - 30)], lw=8, col=GOLD); label(c, "THE BULL'S EYE", 1660, 350, 54, GOLD, 0, back((u - 3.2)/0.3, 1.5))
def sh_b6(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 840); pstar(T, t, 250, 300, 100, '#ff9a4a', 'happy', (0.6, 0.4)); grandpa_at(T, t, 1080, 1170, 1.05, face=-1, look=(-0.6, -0.6)); kiko_at(T, t, 1520, 1170, 1.05, look=(-0.5, -0.1), sm=0.9)
    k = ease(u/4.2); T.stroke([(350, 340), (960, 560)], lw=8, col='#ffcf8a', alpha=0.7); postcard(T, t, 380 + 520*k, 350 + 190*k, 0.9, 0.3, '#ff9a4a'); label(c, '1961' if k < 0.05 else str(int(1961 + 65*k)), 640, 780, 170, GOLD, 0, 1.0); tit(c, u, '65 YEARS IN THE MAIL!', 190, 96, PINK, 0.6, x=1180)

# ---------------------------------------------------------------- chapter 5: myth?
def sh_q1(T, t, t0): u = t - t0; hills(T, t, 820); ghosts(T, t, 7); kiko_at(T, t, 960, 1230, 1.2, brow=-0.6, sm=-0.8, er=52, o=0.6, armF=((-70, -230), 10), armB=((70, -230), -10)); label(T.c, 'ALL DEAD?!', 960, 190, 130, PINK, -0.03, back((u - 2.0)/0.3, 1.7))
def sh_q2(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); T.shape(rect(300, 210, 1320, 330), '#fffaf0', lw=10); T.shape([(480, 530), (600, 530), (500, 620)], '#fffaf0', lw=10); T.flat(rect(470, 500, 140, 36), '#fffaf0')
    label(c, '"MOST OF THE STARS YOU SEE', W/2, 320, 84, '#ffffff', 0, back((u - 0.3)/0.3, 1.4)); label(c, 'ARE ALREADY DEAD"', W/2, 435, 96, PINK, 0, back((u - 1.2)/0.3, 1.4))
    label(c, 'TRUE', 600, 770, 170, MINT, -0.05 + 0.03*math.sin(t*5), back((u - 3.4)/0.3, 1.6)); label(c, 'OR', W/2, 780, 90, '#ffffff', 0, back((u - 3.7)/0.3, 1.6)); label(c, 'MYTH?', 1340, 770, 170, RED, 0.05 + 0.03*math.sin(t*5 + 1), back((u - 4.0)/0.3, 1.6))
def sh_q3(T, t, t0): u = t - t0; space_bg(T, t, '#1a1560', '#5a2a80'); [pstar(T, t + i, 240 + i*480, 280 + 30*math.sin(t*3 + i), 80, ['#ffe27a', '#9fd0ff', '#ff9a6a', '#c9a7ff'][i], 'happy') for i in range(4)]; stamp(T.c, u, 'MYTH!', 0.35, y=640, size=340)
def sh_q4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); tit(c, u, 'HOW LONG DO STARS LIVE?', 180, 100, d=0.2)
    for i, (nm, col, r, wmax, txt, d) in enumerate((('THE SUN', '#ffd43b', 100, 360, '10 BILLION YEARS', 2.6), ('SMALL RED STAR', '#ff6a4a', 62, 1400, 'TRILLIONS OF YEARS!', 5.0))):
        y = 400 + i*310; pstar(T, t, 270, y, r, col, 'happy', (0.7, 0)); label(c, nm, 660 if i else 560, y - 100, 64, col, 0, 1.0, FONT, 9); k = ease((u - d)/1.4); w = max(20, wmax*k)
        T.shape(rect(430, y - 50, w, 100), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), lw=8)
        if u > d: label(c, txt, 1130 if i == 0 else 1100, y + (0 if i == 0 else 4), 92, '#ffffff', 0, back((u - d - 0.4)/0.3, 1.5))
def sh_q5(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#070a28', '#1a1a52', 60); k = ease(u/1.8); R = 360*k
    T.glow(700, 560, R, '#4f7fff', ((1.0, 0.22),)); T.stroke(ellipse_pts(700, 560, R, R, 60), lw=10, col=SKYB); r_ = random.Random(8)
    for i in range(90): a = r_.uniform(0, 6.28); d = 360*math.sqrt(r_.uniform(0.02, 0.92)); (T.dot(700 + d*math.cos(a), 560 + d*math.sin(a), 4 + 3*r_.random() + 2*math.sin(t*3 + i), ['#ffffff', '#ffe9a0', '#bfd8ff'][i % 3]) if d < R else None)
    earth(T, t, 700, 560, 46); label(c, 'YOU', 700, 650, 54, '#ffffff', 0, 1.0); T.stroke([(746, 560), (1060, 560)], lw=8, col=GOLD) if u > 2.2 else None
    label(c, '4,000', 1440, 350, 190, GOLD, -0.02, back((u - 2.4)/0.3, 1.6)); label(c, 'LIGHT-YEARS', 1440, 490, 90, GOLD, 0, back((u - 2.7)/0.3, 1.5))
    if u > 5.4: postcard(T, t, 1440, 680, 1.1, 0.05*math.sin(t*4), '#ffe27a'); label(c, 'A FEW THOUSAND YEARS OLD', 1440, 850, 58, '#ffffff', 0, back((u - 5.8)/0.3, 1.5))
def sh_q6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); k = clamp((u - 2.6)/2.4); person_icon(T, 330, 640, 5.2, MINT); person_icon(T, 1590, 640, 5.2, SKYB); label(c, 'YOUR FRIEND', 330, 820, 64, MINT, 0, 1.0, FONT, 9); label(c, 'YOU', 1590, 820, 64, SKYB, 0, 1.0, FONT, 9)
    label(c, '1,000 YEARS = NOTHING', W/2, 180, 104, GOLD, -0.02, back((u - 0.8)/0.3, 1.5)); postcard(T, t, 560 + 800*ease(k), 560 - 110*math.sin(math.pi*k), 1.25, 0.05*math.sin(t*4), MINT, 'HI!')
    if u > 4.0: label(c, 'MAILED 5 MINUTES AGO', W/2, 310, 92, PINK, -0.015, back((u - 4.0)/0.3, 1.6))
sh_q7 = kiko_r(None, 'GREAT-GRANDPA YET?', PINK, brow=0.8, sm=1.0, er=50)
def sh_q8(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#0a0e34', '#2a2468', 40)
    for i in range(44):
        x = 180 + (i % 11)*156 + 24*math.sin(i*7); y = 350 + (i//11)*118 + 20*math.cos(i*5); dead = i == 27 and u > 5.0
        if dead: (T.glow(x, y, 60, '#ff6a4a', ((1.6, 0.3), (1.0, 0.5))), T.shape(star(x, y, 78 + 8*math.sin(t*14), 34, 9, t), '#ff5a6a', lw=6), T.shape(star(x, y, 40, 20, 8, -t), '#ffe27a', lw=0, line=False))
        else: T.glow(x, y, 20, '#ffe9a0', ((2.0, 0.18), (1.4, 0.3))); T.shape(star(x, y, 26, 12, 5, i + 0.1*math.sin(t*3 + i)), ['#ffe27a', '#bfd8ff', '#ffb08a'][i % 3], lw=4)
    tit(c, u, 'ALL THE STARS YOU CAN SEE', 190, 92, d=2.2); label(c, 'ONLY 1 DIES EVERY 10,000 YEARS', W/2, 850, 92, PINK, -0.01, back((u - 5.2)/0.3, 1.6))
sh_q9 = close(HILL, 'MY STAR IS OK?', SKYB, lambda T, t, u: pstar(T, t, 560, 540, 130, '#ffe27a', 'happy', (0.7, 0.2)), brow=-0.3, sm=0.2, look=(-0.5, -0.5))
def sh_q10(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 840); pstar(T, t, 960, 440 + 16*math.sin(t*3), 190, '#ffe27a', 'happy', talk=False); [T.stroke([(1180, 440), (1300, 330 + 40*math.sin(t*9))], lw=w_, col=q_) for w_, q_ in ((46, INK), (30, '#ffe9a0'))]; label(c, "I'M FINE!", W/2, 790, 160, MINT, -0.03, back((u - 0.4)/0.3, 1.7))

# ---------------------------------------------------------------- chapter 6: Betelgeuse
def sh_g1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); tit(c, u, 'BIG STARS BURN FAST', 180, 110, d=0.3)
    for (x, r, col, rate, nm) in ((560, 200, '#6fb0ff', 0.2, 'GIANT STAR'), (1400, 90, '#ffd43b', 0.012, 'SUN')):
        f = max(0.05, 1 - rate*u); pstar(T, t, x, 520, r + (6*math.sin(t*20) if r > 150 else 0), col, 'worried' if f < 0.3 else 'happy')
        T.shape(rect(x - 210, 790, 420, 64), '#12163f', lw=8); T.flat(rect(x - 202, 798, 404*f, 48), RED if f < 0.35 else MINT); label(c, 'FUEL', x - 290, 822, 54, '#ffffff', 0, 1.0, FONT, 8); label(c, nm, x, 900, 54, col, 0, 1.0, FONT, 8)
    [label(c, q_, 1050, 430 + i*100, 92, PINK, -0.03, back((u - 4.2 - i*0.12)/0.3, 1.6)) for i, q_ in enumerate(('A FEW', 'MILLION', 'YEARS!'))]
def sh_g2(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 880); X, Y = orion(T, t, 1260, 540, 1.3, 1.3, 1.0); label(c, 'BETELGEUSE', 560, 250, 124, ORNG, -0.03, back((u - 0.4)/0.3, 1.7)); label(c, 'ORION', 1260, 905, 70, '#bfd0ff', 0, back((u - 1.6)/0.3, 1.5))
    kiko_at(T, t, 330, 1180, 0.95, face=1, look=(0.5, -0.6))
def sh_g3(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); k = ease((u - 0.8)/2.2); xs = 220
    r = 46 + (1180 - 46)*k; T.glow(xs, 540, r, '#ff7a3a', ((1.1, 0.15),)); T.shape(ellipse_pts(xs, 540, r, r, 80), '#ffd43b' if k < 0.02 else '#ff6a3a', shadow='#d8431f' if k > 0.02 else None, shade_dir=(1, 0.3), shade_w=0.12, lw=9)
    for (nm, d, pr, col) in (('EARTH', 330, 24, '#3f9fff'), ('MARS', 480, 19, '#ff8a5a'), ('JUPITER', 1090, 74, '#e8b88a')):
        T.stroke([(xs + d*math.cos(a), 540 + d*math.sin(a)) for a in [-1.0 + i*0.1 for i in range(21)]], lw=4, col='#ffffff', alpha=0.4); T.shape(ellipse_pts(xs + d, 540, pr, pr, 28), col, lw=6); label(c, nm, xs + d, 540 + pr + 44, 46, '#ffffff', 0, 1.0, FONT, 8)
    label(c, 'PAST JUPITER!', 1590, 250, 78, GOLD, -0.03, back((u - 2.8)/0.3, 1.7)) if u > 2.8 else label(c, 'OUR SUN', 420, 330, 60, GOLD, 0, 1.0, FONT, 8) if u < 0.9 else None
sh_g4 = close(SPACE, 'LIKE A SNACK?!', ORNG, lambda T, t, u: (pstar(T, t, 470, 640, 260, '#ff6a3a', 'shock', (0.8, 0)), earth(T, t, 860 - 60*abs(math.sin(t*2)), 660, 60)), brow=1.0, sm=-0.6, o=0.5, armF=((-60, -250), 10), armB=((60, -250), -10))
def sh_g5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); k = ease((u - 1.0)/2.2); pstar(T, t, 470, 520, 190, mixc('#ff7a3a', '#5a2a2a', k*0.8), 'worried' if k > 0.3 else 'happy', glow=1 - 0.8*k); T.shape(rect(880, 270, 860, 480), '#0f1540', lw=9)
    pts = [(920 + i*26, 350 + 30*math.sin(i*0.7) + (250*ease((i - 12)/12) if i > 12 else 0)) for i in range(31)]; n = max(2, int(31*clamp((u - 0.4)/3.0))); T.stroke(pts[:n], lw=14, col=ORNG); label(c, 'BRIGHTNESS', 1310, 700, 56, '#ffffff', 0, 1.0, FONT, 8)
    tit(c, u, '2019: IT WENT DARK', 170, 104, d=0.8); label(c, 'ABOUT TO EXPLODE?!', W/2, 850, 100, PINK, -0.015, back((u - 4.6)/0.3, 1.7))
def sh_g6(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); pstar(T, t, 560, 520, 230, '#ff7a3a', 'shock' if u < 2.2 else 'happy', (0.8, 0)); r_ = random.Random(3); k = ease((u - 0.6)/2.0)
    for i in range(16): a = r_.uniform(-0.5, 0.5); d = (260 + r_.uniform(60, 620))*k; T.shape(ellipse_pts(620 + d*math.cos(a), 600 + d*math.sin(a) + 8*math.sin(t + i), 70 + 60*r_.random()*k, 56 + 50*r_.random()*k, 22), ['#9a7a6a', '#b8957f', '#7a5f55'][i % 3], lw=6, alpha=0.95) if u > 0.6 else None
    tit(c, u, 'JUST A DUST CLOUD!', 180, 110, d=2.4); sub_(c, u, 'THE DUST BLOCKED ITS LIGHT', 880, 66, d=3.2)
sh_g7 = close(SPACE, 'A STAR BURP!', MINT, lambda T, t, u: (pstar(T, t, 520, 640, 200, '#ff7a3a', 'shock', (0.6, 0)), label(T.c, 'BUUURP', 850, 450 - 30*u, 90, '#e8c8a8', 0.06*math.sin(t*9), 1.0)), sm=1.0, brow=0.9)
def sh_g8(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#14062a', '#4a1a50'); k = clamp((u - 1.2)/0.7)
    if k <= 0: pstar(T, t, 960, 470, 170 + 8*math.sin(t*30), '#ff6a3a', 'worried')
    else: boom(T, t, 960, 470, 300, k); flash(c, t, t0 + 1.2, 0.3, 0.8)
    T.stroke([(300, 800), (1620, 800)], lw=16, col='#ffffff'); T.shape([(300, 760), (330, 840), (270, 840)], MINT, lw=6); label(c, 'TODAY', 300, 880, 56, MINT, 0, 1.0, FONT, 8); label(c, '+100,000 YEARS', 1500, 880, 56, PINK, 0, 1.0, FONT, 8)
    x = 340 + 1260*(0.5 + 0.5*math.sin(u*1.7)); label(c, '?', x, 740, 100, GOLD, 0, 1.0) if u > 2.4 else None; tit(c, u, 'ONE DAY... BOOM!', 160, 100, d=0.6)
def sh_g9(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#3f9ff0', '#d8f0ff', 820); T.shape(ellipse_pts(340, 270, 100, 100, 40), '#ffd43b', lw=8); T.shape([(-200, 820), (700, 770), (1400, 830), (2200, 780), (2200, 1500), (-200, 1500)], '#7ac05a', lw=8)
    for (x, y, s) in ((700, 330, 1.0), (1650, 420, 0.8)): T.shape([(x - 130*s, y + 30*s), (x - 90*s, y - 30*s), (x - 20*s, y - 62*s), (x + 60*s, y - 36*s), (x + 130*s, y + 30*s)], '#ffffff', lw=7)
    b = 1 + 0.12*math.sin(t*8); T.glow(1180, 300, 60*b, '#ffffff', ((2.6, 0.25), (1.6, 0.5))); T.shape(star(1180, 300, 92*b, 30*b, 4, math.pi/4 + 0.1*math.sin(t)), '#ffffff', lw=6)
    nova_at(T, t, 290, 1180, 1.0, look=(0.7, -0.6), armF=((-150, -150), 30)); kiko_at(T, t, 1650, 1180, 1.0, sm=1.0, look=(-0.5, -0.7)); tit(c, u, 'IN THE DAYTIME!', 560, 104, GOLD, 0.8); label(c, 'TOO FAR AWAY TO HURT US', W/2, 710, 70, MINT, 0, back((u - 3.0)/0.3, 1.6))
sh_g10 = close(HILL, 'GONE ALREADY?', SKYB, lambda T, t, u: orion(T, t, 560, 600, 0.95, 1.3, 1.0), brow=-0.5, sm=-0.2, look=(-0.5, -0.5), ty=220)
def sh_g11(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); earth(T, t, 1660, 520, 130); T.stroke([(380, 520), (1500, 520)], lw=7, col='#6f7fd0')
    if u < 2.6: pstar(T, t, 250, 520, 130, '#ff7a3a', 'happy', (0.7, 0))
    else: boom(T, t, 250, 520, 190, (u - 2.6)/0.4) if u < 5 else remnant(T, t, 250, 520, 130)
    tit(c, u, '700 LIGHT-YEARS', 190, 110, d=0.6)
    if u > 2.8: k = ease((u - 2.8)/3.5); postcard(T, t, 420 + 800*k, 520, 1.05, 0.05*math.sin(t*4), '#ff7a3a', 'BOOM!'); label(c, 'SENT 500 YEARS AGO?', 780, 700, 76, GOLD, 0, back((u - 3.2)/0.3, 1.5))
    if u > 5.2: label(c, 'STILL IN THE MAIL!', W/2, 840, 104, PINK, -0.02, back((u - 5.2)/0.3, 1.7))
def sh_rehook(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#1a0a3a', '#6a1f6a'); pstar(T, t, 960, 500, 170, '#9fd0ff', 'happy' if int(u*2) % 3 else 'ghost'); label(c, 'THE WEIRDEST PART...', W/2, 200, 124, GOLD, -0.03, back((u - 0.2)/0.3, 1.7)); label(c, 'THIS REALLY HAPPENED!', W/2, 840, 112, PINK, 0.015, back((u - 2.8)/0.3, 1.7))

# ---------------------------------------------------------------- chapter 7: the star of 1987
def observatory(T, t, x, y, s):
    T.shape(rect(x - 150*s, y - 130*s, 300*s, 130*s), '#e8ecf8', shadow='#b4bcd8', shade_dir=(1, 0), lw=8); T.shape(ellipse_pts(x, y - 130*s, 160*s, 160*s, 30, math.pi, 2*math.pi) + [(x - 160*s, y - 130*s)], '#ffffff', shadow='#c4cce4', shade_dir=(1, 0.2), shade_w=0.2, lw=8)
    T.shape([(x + 10*s, y - 288*s), (x + 70*s, y - 274*s), (x + 80*s, y - 135*s), (x + 10*s, y - 135*s)], '#1a2050', lw=6); T.shape(rot(rect(x + 20*s, y - 330*s, 46*s, 170*s), x + 40*s, y - 160*s, 0.45), '#ff8a3d', lw=6); T.shape(rect(x - 100*s, y - 90*s, 60*s, 90*s), '#ffe08a', lw=6)
def sh_s1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#080c30', '#3a4a9a', 800); stars_bg(T, t, 160); T.shape([(-100, 960), (300, 700), (620, 800), (1000, 590), (1180, 580), (1500, 760), (2020, 920), (2020, 1300), (-100, 1300)], '#5a4a6a', shadow='#42365a', shade_dir=(1, 0.2), shade_w=0.2, lw=9)
    observatory(T, t, 1090, 600, 1.0); label(c, 'FEBRUARY 1987', 520, 230, 120, GOLD, -0.03, back((u - 0.2)/0.3, 1.6)); label(c, 'CHILE', 430, 360, 90, '#ffffff', 0, back((u - 1.8)/0.3, 1.5))
    if u > 4.2 and (u*1.2) % 1 < 0.15: flash(c, t, t, 1, 0.5)
def photo_sky(T, t, x, w, new, s0=9):
    T.shape(rect(x - w/2 - 24, 250, w + 48, 570), '#ffffff', lw=9); T.shape(rect(x - w/2, 274, w, 450), '#0a0e34', lw=6); r_ = random.Random(s0)
    for i in range(34): T.dot(x - w/2 + 20 + r_.uniform(0, w - 40), 294 + r_.uniform(0, 410), r_.uniform(3, 7), '#ffffff')
    T.glow(x - 60, 520, 90, '#c9a7ff', ((1.5, 0.15), (1.0, 0.2)), 0.6)
    if new: T.glow(x + 90, 450, 34*(1 + 0.15*math.sin(t*6)), '#ffd08a', ((2.6, 0.25), (1.6, 0.5))); T.shape(star(x + 90, 450, 70, 22, 4, math.pi/4), '#fffbe0', lw=5)
def sh_s2(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); photo_sky(T, t, 520, 600, False); photo_sky(T, t, 1400, 600, u > 1.4); label(c, 'THE NIGHT BEFORE', 520, 775, 56, '#ffffff', 0, 1.0, FONT, 9); label(c, 'TONIGHT', 1400, 775, 56, GOLD, 0, 1.0, FONT, 9)
    if u > 1.4: T.stroke(ellipse_pts(1490, 450, 120, 120, 40), lw=14, col=RED)
    label(c, 'A NEW STAR?!', W/2, 180, 120, GOLD, -0.02, back((u - 1.5)/0.3, 1.7))
sh_s3 = close(HILL, 'WHO ADDED THAT?', PINK, lambda T, t, u: (T.glow(520, 540, 50, '#ffd08a', ((2.6, 0.25), (1.6, 0.5))), T.shape(star(520, 540, 130 + 12*math.sin(t*6), 40, 4, math.pi/4), '#fffbe0', lw=7)), brow=1.0, sm=0.2, o=0.5, look=(-0.5, -0.3), tx=580)
def lmc(T, t, x, y, s):
    """a small irregular galaxy"""
    r_ = random.Random(6)
    for (dx, dy, rx, ry, a) in ((0, 0, 420, 170, 0.14), (-90, 30, 300, 130, 0.18), (60, -20, 240, 90, 0.25)): T.flat(rot(ellipse_pts(x + dx*s, y + dy*s, rx*s, ry*s, 40), x, y, -0.25), '#c9a7ff', a)
    for i in range(80): a = r_.uniform(0, 6.28); d = r_.uniform(0, 1)**0.7; p = rot([(x + 400*s*d*math.cos(a), y + 165*s*d*math.sin(a))], x, y, -0.25)[0]; T.dot(p[0], p[1], r_.uniform(2, 6), ['#ffffff', '#ffc9e8', '#bfd8ff'][i % 3])
def sh_s4(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); lmc(T, t, 960, 540, 1.5)
    if u < 1.5: pstar(T, t, 1100, 480, 100 + 10*math.sin(t*25), '#8fc8ff', 'shock')
    else: boom(T, t, 1100, 480, 270, (u - 1.5)/0.6); flash(c, t, t0 + 1.5, 0.3, 0.9)
    tit(c, u, 'A GIANT STAR EXPLODED', 180, 110, d=1.8); sub_(c, u, 'IN A SMALL GALAXY NEXT DOOR', 880, 66, d=2.6)
def sh_s5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#1a1440', '#ff9a6a', 800); stars_bg(T, t, 70); T.shape([(-200, 820), (800, 780), (2200, 830), (2200, 1500), (-200, 1500)], '#7a5a3a', lw=9)
    T.shape([(-100, 1000), (-100, 320), (260, 360), (420, 520), (380, 700), (470, 1000)], '#5a4a50', shadow='#443842', shade_dir=(-1, 0), lw=9); T.shape([(-100, 1000), (-100, 520), (130, 540), (230, 700), (240, 1000)], '#1a1424', lw=7)
    for i in range(3): T.shape(rot(rect(900 + i*30, 872, 170, 26), 985, 885, (i - 1)*0.4), '#6a4426', lw=6)
    fl = 12*math.sin(t*17); T.glow(985, 800, 110, '#ff9a3d', ((2.0, 0.15), (1.4, 0.25))); T.shape([(920, 872), (935, 770 + fl), (965, 800), (990, 700 - fl), (1020, 800), (1045, 760 - fl), (1055, 872)], ORNG, lw=7); T.shape([(955, 872), (985, 780 + fl), (1015, 872)], GOLD, lw=0, line=False)
    draw_adult(T, dict(t=t, x=640, y=1010, s=0.85, face=1, look=(0.5, 0.2), brow=0.2, sm=0.4, armF=((90, 30 + 34*abs(math.sin(t*6))), -20), armB=((90, 60), 20)), dict(shirt='#a8744a', shirt_s='#84562f', pants='#a8744a', hair='curly', hair_col='#3a2418', shoe='#6a4a30'))
    T.shape([(760, 730), (800, 660), (850, 690), (840, 760), (790, 780)], '#9aa0b0', shadow='#70768a', lw=6); [T.dot(810 + 40*math.cos(i*2 + t*9), 660 + 30*math.sin(i*3 + t*9), 6, GOLD) for i in range(4)]
    label(c, '160,000 YEARS AGO', 1330, 300, 104, GOLD, -0.02, back((u - 0.8)/0.3, 1.6)); label(c, 'STONE TOOLS', 1400, 560, 100, '#ffffff', 0.02, back((u - 4.4)/0.3, 1.6))
def sh_s6(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); remnant(T, t, 260, 420, 170); label(c, 'GONE', 260, 420, 84, '#c4ccff', -0.06, back((u - 5.0)/0.3, 1.6)) if u > 5 else None; earth(T, t, 1700, 560, 150)
    for i in range(4):
        ph = (u*0.14 + i*0.25) % 1; x = 640 + 850*ph; y = 470 + 90*math.sin(ph*5 + i); postcard(T, t + i, x, y, 0.92, 0.08*math.sin(t*3 + i), '#9fd0ff', "I'M OK!")
    label(c, '"STILL SHINING!"', W/2, 200, 110, SKYB, -0.02, back((u - 2.8)/0.3, 1.6)); label(c, 'BUT THE STAR WAS GONE', W/2, 830, 100, PINK, -0.01, back((u - 5.0)/0.3, 1.6))
sh_s7 = close(HILL, 'SPOOKY MAIL!', SKYB, lambda T, t, u: (mailbox(T, t, 500, 980, 1.2), pstar(T, t, 420, 470 - 24*math.sin(t*2), 96, mood='ghost', look=(0.7, 0.2))), tx=640, ty=220, brow=1.0, sm=-0.6)
def sh_s8(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#0a0a34', '#2a1a5a'); remnant(T, t, 170, 520, 120); earth(T, t, 1720, 520, 140); r_ = random.Random(2); k = ease((u - 1.4)/3.2); kl = ease((u - 2.6)/5.5)
    for (y, nm, col) in ((400, 'NEUTRINOS', MINT), (690, 'LIGHT', GOLD)): T.stroke([(330, y), (1530, y)], lw=5, col='#5a64b0'); label(c, nm, 520, y - 90, 70, col, 0, 1.0)
    for i in range(22): T.shape(ellipse_pts(340 + 1170*k + r_.uniform(-110, 50), 400 + r_.uniform(-44, 44) + 5*math.sin(t*9 + i), 11, 11, 12), MINT, lw=4)
    T.glow(340 + 1000*kl, 690, 40, '#fff6b0', ((2.2, 0.25), (1.5, 0.5))); T.dot(340 + 1000*kl, 690, 36, '#ffffff')
    label(c, '3 HOURS EARLIER!', W/2, 200, 120, PINK, -0.02, back((u - 5.0)/0.3, 1.7)) if u > 5 else tit(c, u, 'GHOST PARTICLES', 200, 110, MINT, 1.6)
sh_s9 = kiko_r(None, 'SPOILER ALERT!', RED, brow=0.9, sm=1.0, er=52)
def sh_s10(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 830, top='#0a0c34', bot='#5a4aa8'); lmc(T, t, 1060, 340, 0.8); b = 1 + 0.12*math.sin(t*6); T.glow(1180, 300, 34*b, '#ffd08a', ((2.8, 0.25), (1.6, 0.5))); T.shape(star(1180, 300, 92*b, 26*b, 4, math.pi/4), '#fffbe0', lw=6)
    for i, (x, col) in enumerate(((240, PINK), (480, SKYB), (720, MINT), (1000, GOLD), (1280, LILAC), (1560, ORNG), (1760, PINK))): person_icon(T, x, 860 + 10*math.sin(t*4 + i), 3.4 + (i % 3)*0.5, col)
    tit(c, u, 'NO TELESCOPE NEEDED!', 560, 104, GOLD, 4.6); label(c, 'VISIBLE FOR MONTHS', 520, 190, 84, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.5))

# ---------------------------------------------------------------- chapter 8: far away
def sh_a1(T, t, t0):
    u = t - t0; c = T.c; k = ease((u - 5.2)/1.2); hills(T, t, 860); r = 70 + 190*k
    if k < 0.05: [T.flat(rot(ellipse_pts(1180, 360, q, q*0.35, 30), 1180, 360, -0.4), '#e8dcff', 0.2) for q in (110, 76, 44)]
    else: c.save(); X, Y = 1180, 400; c.translate(X, Y); c.rotate(-0.4); c.translate(-X, -Y); galaxy(T, X, Y, r*1.3, t, tilt=0.42); c.restore()
    T.stroke(ellipse_pts(1180, 360 + 40*k, 170 + 220*k, 130 + 90*k, 40), lw=10, col=GOLD) if 2.4 < u else None
    kiko_at(T, t, 420, 1190, 1.05, face=1, look=(0.5, -0.7), armF=((170, -190), -20)); label(c, 'ANDROMEDA', 1180, 760, 140, LILAC, -0.02, back((u - 6.4)/0.3, 1.7)) if u > 6.4 else label(c, 'A FAINT SMUDGE', 1180, 620, 90, '#ffffff', 0, back((u - 3.6)/0.3, 1.5))
def sh_a2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); galaxy(T, 330, 390, 190, t, tilt=0.5); pstar(T, t, 330, 700, 92, '#6fb0ff', 'worried')
    for (y, w, col, txt, d) in ((390, 1000, LILAC, '2.5 MILLION YEARS', 0.8), (700, 1000, '#6fb0ff', 'A FEW MILLION YEARS', 3.6)):
        if u > d: T.shape(rect(620, y - 60, max(20, w*ease((u - d)/1.2)), 120), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), lw=8); label(c, txt, 1120, y + 4, 88, '#ffffff', 0, back((u - d - 0.4)/0.3, 1.5))
    label(c, 'AGE OF THE LIGHT', 1120, 285, 62, '#ffffff', 0, 1.0, FONT, 9); label(c, 'LIFE OF THE BIGGEST STARS', 1120, 595, 62, '#ffffff', 0, back((u - 3.4)/0.3, 1.5), FONT, 9)
sh_a3 = close(SPACE, 'SOME ARE GONE!', PINK, lambda T, t, u: (galaxy(T, 560, 600, 330, t, tilt=0.5), pstar(T, t, 420, 520, 60, mood='ghost'), pstar(T, t, 720, 660, 52, mood='ghost')), brow=1.0, sm=0.1, o=0.5, ty=220)
def sh_a4(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#0a0a34', '#3a1f6a')
    if u < 3.4: galaxy(T, 960, 560, 380, t, tilt=0.5); stamp(c, u, 'TRUE!', 1.0, y=520, size=280, col='#1fae5a'); label(c, 'FOR THOSE GIANT STARS', W/2, 840, 84, '#ffffff', 0, back((u - 1.6)/0.3, 1.5))
    else: space_scope(T, t, 640, 560 + 12*math.sin(t), 1.25); T.flat([(760, 420), (1900, 120), (1900, 420)], '#ffe9a0', 0.16); galaxy(T, 1560, 300, 80, t, '#ff9a6a'); label(c, 'LOOK BACK IN TIME', 1330, 720, 100, GOLD, -0.02, back((u - 4.2)/0.3, 1.6))
def sh_a5(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#10062a', '#5a1a3a', 60); T.glow(960, 420, 120*(1 + 0.05*math.sin(t*3)), '#ff6a4a', ((2.2, 0.15), (1.5, 0.3))); galaxy(T, 960, 420, 150, t, '#ff8a6a', '#fff2c8', 0.7)
    label(c, '13.5 BILLION YEARS', W/2, 180, 124, GOLD, -0.02, back((u - 1.2)/0.3, 1.7))
    for (x, nm, d) in ((560, 'NO EARTH', 4.4), (1360, 'NO SUN', 6.0)):
        if u > d: (earth(T, t, x, 700, 88) if x < 900 else pstar(T, t, x, 700, 80, '#ffd43b')); T.stroke([(x - 90, 610), (x + 90, 790)], lw=28, col=RED); T.stroke([(x + 90, 610), (x - 90, 790)], lw=28, col=RED); label(c, nm, x, 870, 76, '#ffffff', 0, back((u - d)/0.3, 1.6))
def sh_a6(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#10062a', '#4a1a4a', 50); T.shape(rect(360, 240, 1200, 500), '#1a0a30', lw=12); T.glow(960, 490, 170, '#ff7a5a', ((1.8, 0.12), (1.2, 0.2)), 0.7)
    for i in range(7): x = 480 + i*160; y = 480 + 90*math.sin(i*2.1); d = 2.0 + i*0.28; pstar(T, t + i, x, y, 56, '#9fc8ff', 'ghost' if u > d else 'happy', glow=0.6)
    label(c, 'GONE FOR', W/2, 170, 84, '#ffffff', 0, back((u - 2.6)/0.3, 1.5)); label(c, '13 BILLION YEARS', W/2, 840, 130, PINK, -0.02, back((u - 3.4)/0.3, 1.7))
def sh_a7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); PURP(T, t); R = lambda p: rot(p, 640, 500, -0.06); T.shape(R(rect(300, 180, 680, 680)), '#ffffff', lw=10); T.shape(R(rect(340, 220, 600, 490)), '#1a0a30', lw=7)
    T.glow(640, 450, 130, '#ff8a5a', ((1.6, 0.15), (1.2, 0.3))); T.shape(ellipse_pts(640, 450, 130, 126, 40), '#ffb08a', shadow='#f08a60', lw=8); eyes2(T, 640, 440, 1.6, False, 34, 14); T.shape(ellipse_pts(640, 510, 34, 22, 18), '#4fd8ff', lw=6); T.stroke([(640, 326), (660, 290), (630, 276)], lw=8)
    label(c, 'BABY UNIVERSE', 650, 790, 66, '#3a2a6a', -0.06, 1.0, FONT, 0.1); kiko_at(T, t, 1430, 1230, 1.35, sm=1.0, brow=0.9, er=52, armF=((-190, -170), 20)); label(c, 'BABY PHOTO!', 1400, 240, 110, PINK, 0.03, back((u - 0.4)/0.3, 1.7))

# ---------------------------------------------------------------- chapter 9: turn around
def alien(T, t, x, y, s=1.0, look=(0.8, 0)):
    """an original friendly blob observer"""
    T.shape([(x - 110*s, y), (x - 120*s, y - 160*s), (x - 70*s, y - 260*s), (x, y - 290*s), (x + 70*s, y - 260*s), (x + 120*s, y - 160*s), (x + 110*s, y)], '#b48aff', shadow='#8a5fe0', shade_dir=(-1, 0.3), shade_w=0.2, lw=9)
    for a in (-1, 0, 1): T.stroke([(x + a*50*s, y - 270*s), (x + a*80*s, y - 350*s - 10*math.sin(t*3 + a))], lw=9, col='#8a5fe0'); T.dot(x + a*80*s, y - 356*s - 10*math.sin(t*3 + a), 15*s, MINT)
    for a in (-1, 0, 1): T.shape(ellipse_pts(x + a*56*s, y - 190*s - (0 if a else 24*s), 26*s, 30*s, 20), '#ffffff', lw=6); T.dot(x + a*56*s + look[0]*10*s, y - 190*s - (0 if a else 24*s) + look[1]*10*s, 11*s)
    T.stroke([(x + 44*s*math.cos(q), y - 120*s + 26*s*math.sin(q)) for q in [math.pi*i/8 for i in range(9)]], lw=8)
def alienbase(T, t, x, y, s):
    T.shape([(x - 420*s, y), (x - 250*s, y - 60*s), (x + 200*s, y - 50*s), (x + 420*s, y + 20*s), (x + 300*s, y + 420*s), (x - 300*s, y + 420*s)], '#4a6a9a', shadow='#34507a', lw=9); [T.shape(ellipse_pts(x + a*s, y + b*s, 46*s, 18*s, 18), '#34507a', lw=5) for a, b in ((-200, 40), (60, 70), (240, 130))]
    alien(T, t, x - 120*s, y - 20*s, s*0.95); scope(T, x + 130*s, y - 20*s, s*0.95, -0.35, '#ffd9a0')
def sh_t1(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t)
    if u < 1.5: label(c, 'TURN AROUND!', W/2, 500, 210, GOLD, -0.04, back(u/0.3, 1.7)); [T.stroke([(960 + 330*math.cos(a), 700 + 120*math.sin(a)) for a in [0.3 + i*0.25 for i in range(11)]], lw=w_, col=q_) for w_, q_ in ((44, INK), (28, PINK))]; T.shape([(660, 640), (590, 750), (720, 760)], PINK, lw=8); return
    alienbase(T, t, 470, 720, 1.1); earth(T, t, 1560, 380, 190, face=True); T.flat([(800, 470), (1400, 250), (1400, 520)], '#fff3a8', 0.18); tit(c, u, 'WHAT DO THEY SEE?', 190, 110, d=4.0, x=760)
def sh_t2(T, t, t0): u = t - t0; sh_kcu(T, t, t0, extra=dict(er=54, brow=1.0, sm=-0.6, look=(0, 0))); label(T.c, 'UH OH.', 430, 790, 170, PINK, -0.04, back((u - 0.15)/0.25, 1.7))
def view(T, t, draw, x=960, y=560, r=350, bg='#14204f'):
    """round telescope view"""
    c = T.c; T.shape(ellipse_pts(x, y, r + 34, r + 34, 60), '#2a2440', lw=10); c.save(); T._path(T.X(ellipse_pts(x, y, r, r, 60))); c.clip(); draw(); c.restore(); T.stroke(ellipse_pts(x, y, r, r, 60), lw=10)
def lychip(c, u, txt, d, x=W/2, y=180, col=GOLD): label(c, txt, x, y, 104, col, -0.015, back((u - d)/0.3, 1.6))
def sh_t3(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t)
    def d(): grad(T, '#1a3a9a', '#8fd0ff', 900); earth(T, t, 960, 1150, 420); rocket(T, t, 960 + 10*math.sin(t*20), 640 - 24*u, 0.8, 0.05)
    view(T, t, d, 960, 555, 285); lychip(c, u, '65 LIGHT-YEARS AWAY', 2.0); label(c, '1961', 1530, 480, 190, PINK, 0.03, back((u - 3.6)/0.3, 1.7)); label(c, 'FIRST HUMAN IN SPACE', W/2, 890, 72, '#ffffff', 0, back((u - 5.0)/0.3, 1.5))
def sh_t4(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t)
    def a(): grad(T, '#5fb8f0', '#ffe9c0', 800); T.shape(rect(-100, 700, 2200, 600), '#c9b070', lw=7); temple(T, 510, 710, 0.95); [person_icon(T, 340 + i*110, 770, 1.6, [RED, '#ffffff', RED, GOLD][i]) for i in range(4)]
    def b(): grad(T, '#5fb8f0', '#ffe2a0', 800); T.shape(rect(-100, 700, 2200, 600), '#f0d08a', lw=7); pyramid(T, t, 1390, 710, 1.0)
    view(T, t, a, 510, 540, 290); label(c, '2,000 LIGHT-YEARS', 510, 165, 80, GOLD, -0.02, back((u - 0.5)/0.3, 1.6)); label(c, 'ROMAN EMPIRE', 510, 890, 74, '#ffffff', 0, back((u - 2.2)/0.3, 1.5))
    if u > 3.6: view(T, t, b, 1410, 540, 290); label(c, '4,500 LIGHT-YEARS', 1410, 165, 80, GOLD, -0.02, back((u - 3.8)/0.3, 1.6)); label(c, 'GREAT PYRAMID', 1410, 890, 74, '#ffffff', 0, back((u - 5.4)/0.3, 1.5))
def sh_t5(T, t, t0):
    u = t - t0; c = T.c
    if u < 2.7: space_bg(T, t); alienbase(T, t, 470, 720, 1.1); earth(T, t, 1560, 540, 130); label(c, '66,000,000', W/2 + 60, 220, 200, GOLD, -0.02, back((u - 0.4)/0.3, 1.7)); label(c, 'LIGHT-YEARS AWAY', 1180, 800, 84, '#ffffff', 0, back((u - 1.4)/0.3, 1.5)); return
    jungle(T, t); longneck(T, t, 1480, 930, 0.95); trex(T, t, 480 + 40*(u - 2.7), 980, 1.08); label(c, 'DINOSAURS!', W/2, 180, 180, GOLD, -0.03, back((u - 2.8)/0.3, 1.9)); flash(c, t, t0 + 2.7, 0.2, 0.7)
def sh_t6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); room(T, t, fridge=False); T.shape(rect(330, 170, 860, 540), '#2a2440', lw=10)
    c.save(); T._path(T.X(rect(370, 210, 780, 450))); c.clip(); o = (T.cx, T.cy, T.z); T.cx, T.cy, T.z = 960 + (960 - 760)/0.5, 540 + (540 - 440)/0.5, 0.5
    for i in range(10): T.flat(rect(0, i*90, 2400, 92), mixc('#ff9f6a', '#ffe9b0', i/9))
    T.shape(rect(-200, 800, 2600, 500), '#6aa84a', lw=6); trex(T, t, 760, 950, 1.1); longneck(T, t, 1420, 940, 0.8); T.cx, T.cy, T.z = o; c.restore(); T.stroke(rect(370, 210, 780, 450) + [(370, 210)], lw=10)
    label(c, 'LIVE?!', 470, 265, 62, RED, 0, 1.0); kiko_at(T, t, 1500, 1120, 1.2, sm=0.9, brow=1.0, er=54, armF=((-200, -160), 20)); label(c, 'DINOSAUR TV!', 760, 830, 120, GOLD, -0.02, back((u - 1.6)/0.3, 1.7))
def sh_t7(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t); k = ease((u - 1.8)/2.4); R = 90 + 270*k; T.glow(900, 520, R, '#bfe0ff', ((1.15, 0.2),)); T.shape(ellipse_pts(900, 520, R, R*0.92, 60), '#cfe6ff', shadow='#8fb4e8', shade_dir=(1, 0.5), shade_w=0.2, lw=12); T.stroke([(900 - R*0.5, 520 - R*0.4), (900 - R*0.15, 520 - R*0.66)], lw=18, col='#ffffff')
    T.stroke([(900 - R, 880), (900 + R, 880)], lw=12, col=GOLD); [T.stroke([(900 + sx*R, 850), (900 + sx*R, 910)], lw=12, col=GOLD) for sx in (-1, 1)]; label(c, '3+ LIGHT-YEARS WIDE', 900, 800, 92, GOLD, 0, back((u - 3.6)/0.3, 1.6))
    alien(T, t, 1600, 880, 1.0, (-0.9, -0.2)); tit(c, u, 'THE MIRROR YOU NEED', 150, 92, '#ffffff', 2.0, x=860)
def backpack(T, x, y, s): T.shape([(x - 150*s, y), (x - 160*s, y - 260*s), (x - 90*s, y - 360*s), (x + 90*s, y - 360*s), (x + 160*s, y - 260*s), (x + 150*s, y)], '#4d7ff0', shadow='#3a63c7', lw=9); T.shape(rect(x - 100*s, y - 160*s, 200*s, 130*s), GOLD, lw=7); T.stroke([(x - 120*s, y - 230*s), (x + 120*s, y - 230*s)], lw=8)
sh_t8 = kiko_r(None, 'BIGGER BACKPACK!', GOLD, brow=-0.1, sm=0.5, er=48)
def sh_t9(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); room(T, t, fridge=False); kiko_at(T, t, 560, 1230, 1.45, face=1, look=(0.5, 0.1), sm=0.8, er=52)
    for j in range(4): ph = (u*0.5 + j*0.25) % 1; x = 800 + 700*ph; T.stroke([(x, 470 - 26*j + 40), (x + 90, 470 - 26*j + 40)], lw=14, col='#ffd43b')
    T.shape(ellipse_pts(1650, 480, 150, 96, 40), '#ffffff', lw=10); T.shape(ellipse_pts(1620, 480, 62, 62, 30), '#3a9fd8', lw=8); T.dot(1610, 480, 30); label(c, 'YOUR EYE', 1650, 640, 66, '#ffffff', 0, 1.0); label(c, 'A FEW BILLIONTHS OF A SECOND', 1290, 790, 66, GOLD, -0.01, back((u - 2.6)/0.3, 1.6))
def sh_t10(T, t, t0):
    u = t - t0; c = T.c; space_bg(T, t, '#1a0a3a', '#6a1f6a')
    its = [lambda x, y: moon_(T, x, y, 70), lambda x, y: pstar(T, t, x, y, 66, '#ffd43b'), lambda x, y: galaxy(T, x, y, 110, t, tilt=0.5), lambda x, y: earth(T, t, x, y, 72), lambda x, y: pstar(T, t, x, y, 60, '#9fd0ff'), lambda x, y: trex(T, t, x - 20, y + 90, 0.3)]
    for i, f in enumerate(its): a = i*math.pi/3 + t*0.35; f(960 + 660*math.cos(a), 540 + 290*math.sin(a))
    label(c, 'EVERYTHING YOU SEE', W/2, 450, 116, '#ffffff', -0.02, back((u - 2.6)/0.3, 1.6)); label(c, 'IS THE PAST', W/2, 620, 190, GOLD, -0.02, back((u - 4.2)/0.35, 1.9))
sh_t11 = kiko_r(None, 'OLDER THAN I LOOK!', MINT, brow=0.9, sm=1.0, er=50)

# ---------------------------------------------------------------- chapter 10
def recap(items, step):
    def f(T, t, t0):
        u = t - t0; c = T.c; BLUE(T, t); label(c, 'RECAP', W/2, 170, 110, GOLD, -0.03, back(u/0.3, 1.5))
        for i, (a, b, col, dr) in enumerate(items):
            k = u - 0.8 - i*step; x = W/2 + (i - (len(items) - 1)/2)*800
            if k <= 0: T.shape(rect(x - 330, 260, 660, 440), '#1a2058', lw=9); label(c, '?', x, 480, 260, '#5a68c8', 0.05*math.sin(t*3), 1.0)
            if k > 0: T.shape(rect(x - 330, 260, 660, 440), '#141a52', lw=9); dr(T, t, x, 480); label(c, a, x, 775, 76, '#ffffff', 0, back(k/0.3, 1.5)); label(c, b, x, 870, 92, col, -0.01, back((k - 0.4)/0.3, 1.6))
    return f
sh_r1 = recap([('STARS YOU SEE', 'ALMOST ALL ALIVE', MINT, lambda T, t, x, y: [pstar(T, t + i, x - 190 + i*190, y + 20*math.sin(t*2 + i), 72, ['#ffe27a', '#9fd0ff', '#ff9a6a'][i]) for i in range(3)]), ('BETELGEUSE', 'PROBABLY ALIVE', ORNG, lambda T, t, x, y: pstar(T, t, x, y, 140, '#ff7a3a'))], 2.6)
sh_r2 = recap([('THE STAR OF 1987', 'GONE', PINK, lambda T, t, x, y: pstar(T, t, x, y - 10, 120, mood='ghost')), ('FARTHEST GALAXIES', 'GIANTS GONE', SKYB, lambda T, t, x, y: (galaxy(T, x, y, 190, t, '#ff8a6a', tilt=0.6), pstar(T, t, x + 170, y - 90, 46, mood='ghost')))], 3.4)
def sh_r3(T, t, t0):
    u = t - t0; c = T.c; hills(T, t, 840); pstar(T, t, 600, 380, 150, '#ffe27a', 'sleepy'); label(c, 'Z', 800, 300 - 20*math.sin(t*2), 80, '#ffffff', 0.1, 1.0); label(c, 'Z', 870, 230 - 20*math.sin(t*2), 56, '#ffffff', 0.1, 1.0); kiko_at(T, t, 1330, 1160, 1.2, sm=1.0, brow=0.5, look=(-0.5, -0.5), armF=((-190, -200), 10)); label(c, 'GOOD NIGHT, STAR!', 640, 720, 100, GOLD, -0.03, back((u - 0.3)/0.3, 1.6))
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#3f7a4a'); T.flat(rect(960, -100, 1100, 1300), '#d89a3a'); trex(T, t, 470, 840, 0.9); pyramid(T, t, 1420, 800, 1.1); T.stroke([(960, -20), (960, 940)], lw=18, col='#ffffff')
    poll_chip(c, 480, 170, 'A: DINOSAURS', '#ff4fa3', k1); poll_chip(c, 1440, 170, 'B: THE PYRAMID', '#3a8fd8', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 4.6)/0.3, 1.6), back((u - 5.8)/0.3, 1.6)); tit(T.c, u, 'WHAT DO YOU WATCH FIRST?', 890, 92, GOLD, 2.4)
sh_pick = close(lambda T, t: jungle(T, t), 'DINOSAURS!', GOLD, lambda T, t, u: trex(T, t, 560, 970, 1.15), sm=1.0, brow=1.0, o=0.5, ty=220, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 890, 92, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5  m1 m2 m3 m4 m5 m6 m7 m8  y1 y2 y3 y4 y5  b1 b2 b3 b4 b5 b6  q1 q2 q3 q4 q5 q6 q7 q8 q9 q10  '
              'g1 g2 g3 g4 g5 g6 g7 g8 g9 g10 g11 rehook  s1 s2 s3 s4 s5 s6 s7 s8 s9 s10  a1 a2 a3 a4 a5 a6 a7  t1 t2 t3 t4 t5 t6 t7 t8 t9 t10 t11  r1 r2 r3 poll pick out').split()
NOPUNCH = {'o4', 't1', 't4', 't5', 'a4', 'r1', 'r2', 'poll', 'out', 'm5', 'g3'}
DROPS = []

def drift(fn, a, z0=1.0, u0=0.0):
    """slow push-in on the whole frame (props, labels); z0 > 1 = the punch-in half of a long line"""
    def g(T, t):
        c = T.c; z = z0 + 0.005*(t - a - u0); c.save(); c.translate(W/2, H/2 - 40); c.scale(z, z); c.translate(-W/2, -H/2 + 40); fn(T, t, a); c.restore()
    return g

def shots(LK):
    assert len(SHOT_NAMES) == len(LINES), (len(SHOT_NAMES), len(LINES))
    EDL = []
    for i, n in enumerate(SHOT_NAMES):
        fn = globals()['sh_' + n]; t0 = 0.0 if i == 0 else L(i); EDL.append((t0, drift(fn, t0)))
        dur = (S(i + 1) if i + 1 < len(LINES) else TOTAL) - t0
        if dur > 5.2 and n not in NOPUNCH: EDL.append((t0 + dur/2, drift(fn, t0, 1.05, dur/2)))
        if i > 0: SFX.append((t0, 'swoop' if i % 3 == 0 else 'pop2', 0.14))
        for (nm, d, s_, g) in (('o2', 0.7, 'fwump', 0.4), ('q3', 0.35, 'fwump', 0.4), ('q3', 0.5, 'chime4', 0.2), ('m5', 1.5, 'bloop', 0.3), ('g6', 0.6, 'bloop', 0.35), ('g8', 1.2, 'fwump', 0.35),
                               ('s4', 1.5, 'fwump', 0.4), ('a4', 1.0, 'fwump', 0.35), ('t5', 2.7, 'chime4', 0.28), ('b1', 1.2, 'chime', 0.2), ('t10', 4.2, 'chime4', 0.2), ('g9', 0.8, 'chime', 0.18)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'q3': DROPS.append((t0 - 0.3, t0 + 0.4))
        if n == 't5': DROPS.append((t0 + 2.2, t0 + 2.75))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1250, 480, '#4a3ad8', '#06061f')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    stars_bg(T, 3.0, 110); pstar(T, 3.0, 1120, 400, 200, mood='ghost', look=(-0.2, 0.5))
    kiko_at(T, 3.0, 1600, 1500, 1.75, er=54, brow=1.0, o=1.0, sm=-0.8, look=(-0.5, -0.5), blink=False, armF=((-90, -250), 10), armB=((90, -250), -10))
    big_text(c, 'THE STARS YOU SEE', 500, 210, 120, hl=1, hl_col='#ffd43b', max_w=860)
    big_text(c, 'ALREADY', 460, 480, 240, max_w=780); big_text(c, 'DEAD?!', 500, 840, 370, col='#ff3b6a', max_w=900)
