# SPINE: Kiko sees red, green and blue fireworks and asks where the colors come from, so Nova opens a shell, shows heat pushing
# electrons up an "energy staircase" and each metal dropping back with its own color, explains why blue is the hardest, how
# shapes and the late BOOM work, and ends on the same color trick revealing a brand-new element in the Sun.
"""LONG19 - How Do Fireworks Get Their COLORS? (Explained) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-25): 'how do fireworks get their colors' is a question people type every New Year / July 4 (school
chemistry topic, 'People also ask'); New Year's Eve is 6 days away; never covered by Swirlverse (no firework topic in history).
Fresh angle vs the many explainers: an 'energy staircase' every viewer can picture, a 'why blue is the hardest' re-hook, the
see-it-before-you-hear-it count, and a final wow most explainers skip: the same color fingerprints found helium in the Sun
27 years before it was found on Earth.
Research gate: curiosity 4, relatable 5 (everyone watches fireworks), visual 5, certainty 5 (PBS, USGS, NNSA, Smithsonian,
Purdue, The Conversation), freshness 3 = 22/25.
Facts and sources (2+ each):
- Colors come from metals: strontium = red, sodium = yellow, barium = green, copper = blue (The Conversation / Purdue's Paul Smith
  2019 (republished by Live Science); PBS NOVA 2022; USGS 2020 'What minerals produce the colors in fireworks').
- Heat excites the electrons; when they release the energy it comes out as light; each element gives its own wavelengths/colors
  (The Conversation 2019; PBS NOVA 2022).
- Blue is the hardest color to make (The Conversation 2019; PBS NOVA 2022 'rarely blue' + too hot washes blue out to white).
  Needs several chemicals plus copper (The Conversation). Too much heat: 'turning from blue to white' (PBS NOVA).
- Shell parts: lift charge below the shell, fired out of a tube (mortar); a time-delay fuse so it bursts high in the sky; a
  bursting charge in the centre; 'stars' = cubes or spheres holding the color chemicals (NNSA 'Facts about fireworks';
  HowStuffWorks; PBS NOVA anatomy). Shapes: stars laid out in a circle / smiley face burst into that shape (NNSA; HowStuffWorks).
  Several shaped shells are fired at once so the shape is seen from every side (HowStuffWorks).
- Black powder devised by Chinese alchemists around 800 CE (PBS NOVA; The Conversation). Bright colors came much later, in the
  1800s, when Italian makers used hotter mixes (PBS NOVA 1830s; The Conversation 'Italians later added color').
- Sound ~343 m/s, so about 3 s per km / 5 s per mile; light arrives almost instantly (standard physics; US National Weather
  Service lightning-counting rule uses the same 5 s per mile).
- Helium: 18 Aug 1868 eclipse, India; Janssen saw a new bright yellow line in the Sun's spectrum; Lockyer saw it too and named it
  helium after Helios, Greek for Sun; found on Earth in 1895 by William Ramsay, nearly 30 years later (Smithsonian Magazine 2018;
  Purdue Chemistry history). Every element has its own 'fingerprint' spectrum, so spectroscopes tell what stars are made of
  (Smithsonian; The Conversation 'different elements release different wavelengths').
Dropped (one source only): purple recipe, gold sparks from iron/charcoal, 1,000 ft height, exact temperatures, wavelengths.
Safety: fireworks are only made by trained experts; no recipes, amounts or how-to. Original cast only. No brands, no real
people on screen (Janssen/Lockyer/Ramsay are only named as history, not drawn). Family friendly."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open (o1-o6)
 K("Whoa! Red! Green! And... blue! Nova, how does fire even come in blue?", 1, "WHOA! RED! GREEN! And... BLUE! Nova, how does fire come in BLUE?"),
 N("Here's the secret. Every one of those colors is a different metal, glowing in the sky.", 1, "Here's the secret. Every color is a different METAL, glowing in the sky."),
 K("Metal? Like... my spoon?", 1, "METAL? Like... my SPOON?"),
 N("Kind of! And one color is so tricky that fireworks makers still struggle with it today.", 1, "Kind of! And ONE color is so tricky, makers still STRUGGLE with it today."),
 N("By the end, you'll know how fireworks make colors, which color is the hardest, and how the same trick found a brand new element in the Sun.", 1,
   "By the end, you'll know HOW they make colors, the HARDEST color, and how the same trick found a NEW ELEMENT in the SUN."),
 K("The Sun? Okay, now I have to know!", 1, "The SUN? Okay, now I HAVE to know!", gap=0.8),
 # 2 quick answer (q1-q6)
 N("Quick answer first. A firework is a little package of chemicals. When it burns, it gets super hot.", 2, "Quick answer: a firework is a package of chemicals. When it burns, it gets SUPER HOT."),
 N("And when certain metals get hot enough, they glow in one special color.", 2, "And when certain METALS get hot enough, they glow in ONE special color."),
 N("Strontium glows red. Sodium glows yellow. Barium glows green. And copper glows blue.", 2, "STRONTIUM glows RED. SODIUM glows YELLOW. BARIUM glows GREEN. COPPER glows BLUE."),
 K("Wait, sodium? Isn't that in salt?", 2, "Wait, SODIUM? Isn't that in SALT?"),
 N("Yes! Table salt is sodium chloride. That same sodium is what makes yellow fireworks yellow.", 2, "YES! Table salt is SODIUM chloride. Same sodium as YELLOW fireworks!"),
 K("So fireworks are just... fancy salt and spoons?", 2, "So fireworks are just... FANCY SALT and SPOONS?", gap=0.8),
 # 3 inside a shell (s1-s9)
 N("Not quite! Let's look inside a firework shell. And remember, real fireworks are made only by trained experts.", 3,
   "Not quite! Let's look INSIDE a firework shell. Real fireworks are made only by TRAINED EXPERTS."),
 N("The shell sits in a tube called a mortar. Under it is the lift charge.", 3, "The shell sits in a tube called a MORTAR. Under it: the LIFT CHARGE."),
 N("When the lift charge fires, it throws the whole shell high into the sky, like a cannonball.", 3, "When it fires, it throws the whole shell HIGH into the sky, like a CANNONBALL."),
 K("A flying ball of colors! Then what?", 3, "A FLYING BALL of colors! Then what?"),
 N("A time fuse is burning inside, like a tiny countdown. It waits until the shell is way up high.", 3, "A TIME FUSE burns inside, like a tiny COUNTDOWN, until the shell is way up high."),
 N("Then it lights the burst charge in the middle. Boom! The shell breaks open.", 3, "Then it lights the BURST CHARGE in the middle. BOOM! The shell breaks open."),
 N("And packed all around it are the stars. Little balls or cubes that hold the color chemicals.", 3, "And all around it: the STARS. Little balls or cubes that hold the COLOR chemicals."),
 K("Stars? Inside a firework? That's adorable.", 3, "STARS? Inside a firework? That's ADORABLE."),
 N("Each star flies outward and burns, and that's the glowing dot you see. Hundreds of them, all at once.", 3, "Each star flies out and burns. That's the glowing dot you see. HUNDREDS at once!", gap=0.8),
 # 4 why metals glow (a1-a9)
 N("But here's the real question. Why does each metal make its own color? Let's zoom into one atom.", 4, "But WHY does each metal make its OWN color? Let's zoom into ONE ATOM."),
 N("An atom has a center, and tiny electrons around it. Think of the electrons sitting on a staircase.", 4, "An atom has a center, and tiny ELECTRONS around it. Picture them on a STAIRCASE."),
 N("Heat gives an electron a kick of energy, and it jumps up a step.", 4, "HEAT gives an electron a KICK of energy, and it JUMPS UP a step."),
 K("Boing! Like me on a trampoline!", 4, "BOING! Like ME on a TRAMPOLINE!"),
 N("Exactly. But it can't stay up there. It falls back down, and gives the energy away as a flash of light.", 4, "But it can't stay up. It FALLS BACK, and gives the energy away as a FLASH OF LIGHT."),
 N("And here's the key. Every element has its own staircase, with steps of different heights.", 4, "The key: every element has its OWN staircase, with steps of DIFFERENT heights."),
 N("A big drop makes bluish light. A smaller drop makes redder light.", 4, "A BIG drop makes bluish light. A SMALLER drop makes REDDER light."),
 N("So strontium's drop is always red, and barium's drop is always green. The color is like the metal's signature.", 4,
   "Strontium's drop is ALWAYS red. Barium's is ALWAYS green. The color is the metal's SIGNATURE."),
 K("So the sky is full of electrons falling down stairs. Ouch.", 4, "So the sky is full of electrons FALLING DOWN STAIRS. Ouch.", gap=0.8),
 # 5 color ladder + history (c1-c8)
 N("This idea is old. The black powder that launches fireworks was invented in China, around the year eight hundred.", 5,
   "Black powder was invented in CHINA, around the year 800."),
 N("But for most of history, fireworks were mostly orange and gold. Bright reds, greens and blues came much later.", 5,
   "For most of history, fireworks were mostly ORANGE and GOLD. Bright colors came much LATER."),
 N("In the eighteen hundreds, Italian makers used hotter mixtures, and suddenly the metal colors could really shine.", 5,
   "In the 1800s, Italian makers used HOTTER mixtures, and the metal colors could really SHINE."),
 K("So more heat means more color! Easy. Just make it hotter!", 5, "More heat = more color! EASY. Just make it HOTTER!"),
 N("For red, green and yellow, that mostly works. Let's build the color ladder.", 5, "For RED, GREEN and YELLOW, that mostly works. Let's build the COLOR LADDER."),
 N("Red, strontium. Yellow, sodium. Green, barium. Every one of them, easy and bright.", 5, "RED: strontium. YELLOW: sodium. GREEN: barium. All EASY and BRIGHT."),
 N("And then there's the top of the ladder. Blue.", 5, "And then, the TOP of the ladder... BLUE."),
 K("Why is it wobbling? Why is the blue step wobbling?!", 5, "Why is it WOBBLING?! Why is the BLUE step wobbling?!", gap=0.8),
 # 6 why blue is hardest (b1-b8) - mid-video re-hook
 N("This is where it gets weird. Blue is the hardest firework color of all. And the reason will surprise you.", 6,
   "This is where it gets WEIRD. BLUE is the HARDEST firework color. The reason will surprise you."),
 N("Blue comes from copper. But the copper has to be in just the right form, with several chemicals mixed just right.", 6,
   "Blue comes from COPPER. But it needs several chemicals, mixed JUST RIGHT."),
 N("And remember, you said: just make it hotter? For blue, that's the problem.", 6, "And remember 'just make it HOTTER'? For blue, that's the PROBLEM."),
 N("If the star burns too hot, the blue washes out, and turns into plain white.", 6, "Too HOT, and the blue WASHES OUT... into plain WHITE."),
 K("Too cold, it won't glow. Too hot, it turns white. Blue is so picky!", 6, "Too cold: no glow. Too hot: WHITE. Blue is SO PICKY!"),
 N("Exactly. Fireworks experts call blue their hardest color. Some chemists have spent whole careers chasing a better blue.", 6,
   "Experts call blue their HARDEST color. Some chemists chase a better blue for YEARS."),
 N("And there's one more problem. The night sky itself is dark blue, so a weak blue firework almost disappears.", 6,
   "One more problem: the night sky is DARK BLUE. A weak blue firework almost DISAPPEARS."),
 K("Blue fireworks are playing hide and seek!", 6, "Blue fireworks are playing HIDE AND SEEK!", gap=0.8),
 # 7 shapes (h1-h7)
 N("Okay, colors solved. But how do some fireworks make shapes, like rings, hearts, or even smiley faces?", 7,
   "Colors: solved. But how do fireworks make SHAPES? RINGS, HEARTS, even SMILEY FACES?"),
 N("Easy. It depends on how the stars are placed inside the shell.", 7, "It depends on how the STARS are PLACED inside the shell."),
 N("Put the stars in a circle, and they fly out in a ring. Lay them out as a smiley face, and you get a smiley face in the sky.", 7,
   "Stars in a CIRCLE: a RING. Stars in a SMILEY face: a SMILEY in the sky!"),
 K("So I could make a firework of my own face!", 7, "So I could make a firework of MY OWN FACE!"),
 N("In theory! But there's a catch. If you see it from the side, a flat smiley looks like a straight line.", 7, "In theory! But from the SIDE, a flat smiley looks like a STRAIGHT LINE."),
 N("That's why shows often fire several shaped shells together, so everyone in the crowd sees at least one.", 7, "So shows fire SEVERAL shaped shells together, so EVERYONE sees one."),
 K("Smart! Okay, but I have another question. Why is the boom always late?", 7, "SMART! But why is the BOOM always LATE?", gap=0.8),
 # 8 light before sound (d1-d7)
 N("Great question. Watch. Flash! And now count. One, two, three.", 8, "Great question. Watch. FLASH! Now count: ONE... TWO... THREE..."),
 N("Boom! That's because light is incredibly fast. It reaches your eyes almost instantly.", 8, "BOOM! Light is INCREDIBLY fast. It reaches you almost INSTANTLY."),
 N("Sound is much slower. It travels about one kilometer every three seconds. That's about a mile every five seconds.", 8,
   "Sound is SLOWER: about 1 km every 3 SECONDS. About 1 MILE every 5 SECONDS."),
 K("So if I count three seconds, the firework is one kilometer away?", 8, "So 3 SECONDS = 1 KILOMETER away?"),
 N("Exactly! You can measure how far away fireworks are, with just your fingers.", 8, "EXACTLY! You can measure the distance with just your FINGERS."),
 N("It works for thunder and lightning too. Same trick.", 8, "Works for THUNDER and LIGHTNING too!"),
 K("Light wins the race. Every single time.", 8, "LIGHT wins the race. EVERY time.", gap=0.8),
 # 9 biggest wow: helium in the Sun (w1-w11)
 N("And now, the biggest surprise. Remember how every metal has its own color signature?", 9, "Now the BIGGEST surprise. Remember: every metal has its own COLOR SIGNATURE."),
 N("Scientists can split light into a rainbow with a prism. Each element shows its own pattern of bright lines.", 9,
   "Split light with a PRISM, and each element shows its own pattern of BRIGHT LINES."),
 N("It's like a barcode. Or a fingerprint. Sodium always has the same lines. Copper always has its own.", 9, "Like a BARCODE. Or a FINGERPRINT. Every element: its OWN lines."),
 K("A fingerprint made of light! Detective Kiko is on the case!", 9, "A FINGERPRINT made of LIGHT! Detective Kiko is ON THE CASE!"),
 N("In eighteen sixty eight, during a solar eclipse in India, an astronomer pointed one of these tools at the Sun.", 9,
   "In 1868, during a SOLAR ECLIPSE in INDIA, an astronomer pointed one at the SUN."),
 N("He saw a bright yellow line that matched no element anyone had ever found on Earth.", 9, "He saw a bright YELLOW LINE that matched NO element known on Earth."),
 K("A mystery fingerprint! On the Sun!", 9, "A MYSTERY fingerprint! On the SUN!"),
 N("Another astronomer saw it too. They named the new element helium, from Helios, the Greek word for the Sun.", 9,
   "They named the new element HELIUM, from HELIOS, the Greek word for the SUN."),
 N("And here's the crazy part. Nobody found helium on Earth until eighteen ninety five. Almost thirty years later!", 9,
   "The crazy part: helium wasn't found on Earth until 1895. Almost 30 YEARS LATER!"),
 K("Wait. The helium in my party balloon was discovered on the Sun first?!", 9, "WAIT. The helium in my BALLOON was discovered on the SUN first?!"),
 N("Yes! The same light trick that colors fireworks lets us know what stars are made of, without ever going there.", 9,
   "YES! The same trick that colors fireworks tells us what STARS are made of!", gap=0.8),
 # 10 recap + poll (e1-e6)
 N("Let's recap. Fireworks get their colors from metals. Heat kicks electrons up, and they fall back with their own color.", 10,
   "Recap: colors come from METALS. Heat kicks electrons UP, they fall back with their OWN color."),
 N("Blue is the hardest, because copper's blue washes out when it gets too hot. And light always beats the boom.", 10,
   "BLUE is the hardest: too hot, it washes out. And LIGHT always beats the BOOM."),
 N("Now, your turn. Which firework color is your favorite? Easy, bright red? Or rare, tricky blue?", 10,
   "Your turn: which color is YOUR favorite? Easy, bright RED? Or rare, tricky BLUE?"),
 K("Blue! Because it's the hardest, and it still shows up!", 10, "BLUE! It's the HARDEST, and it still SHOWS UP!"),
 N("Tell us in the comments, and happy New Year when it comes. A new parallel world, every day.", 10, "Tell us in the comments! A new parallel world, every day.", gap=1.8),
]
CHAPTERS = {1: 'Red, green... and BLUE?', 2: 'The quick answer: metals', 3: 'Inside a firework shell', 4: 'Why each metal has its own color',
            5: 'The color ladder', 6: 'Why BLUE is the hardest', 7: 'Rings, hearts and smiley faces', 8: 'Why the BOOM comes late',
            9: 'The color trick that found helium in the Sun', 10: 'Recap + your pick'}
META = dict(id='long19_firework_colors', title="How Do Fireworks Get Their COLORS? (Explained) \U0001F300",
    description=("How do fireworks get their colors? Nova and Kiko open a firework shell, zoom into one atom and find out why each "
                 "metal glows its own color, why BLUE is the hardest firework color, and how the same trick found a new element in the Sun.\n"
                 "Strontium glows red, sodium (the same sodium as in table salt) glows yellow, barium glows green and copper glows blue. "
                 "Heat kicks electrons up an 'energy staircase'; when they fall back, they give the energy away as light, and every "
                 "element has its own steps, so its own color. A shell is thrown up by a lift charge, a time fuse lights the burst "
                 "charge high in the sky, and the 'stars' around it hold the color chemicals; the way the stars are laid out makes rings "
                 "and smiley faces. Blue is the hardest: copper's blue washes out to white if the star burns too hot. Sound travels about "
                 "1 km every 3 seconds (1 mile every 5), so the boom comes late. And in 1868, a bright yellow line in the Sun's light "
                 "matched no known element: helium, named after Helios, the Sun, and found on Earth only in 1895.\n"
                 "Fireworks are dangerous: they are made only by trained experts. Enjoy them at a public show.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: The Conversation (Paul E. Smith, Purdue University, 2019); PBS NOVA (fireworks chemistry and anatomy of a "
                 "firework); USGS ('What minerals produce the colors in fireworks?'); US Department of Energy NNSA ('Facts about "
                 "fireworks'); HowStuffWorks; Smithsonian Magazine (how scientists discovered helium); Purdue University Department of "
                 "Chemistry (helium history); US National Weather Service (counting seconds to thunder).\n\n"
                 "#fireworks #science #chemistry #newyear #swirlverse"),
    tags=['how do fireworks get their colors', 'firework colors', 'fireworks science', 'why are blue fireworks rare',
          'how do fireworks work', 'fireworks chemistry', 'flame test colors', 'new year fireworks', 'helium discovered in the sun',
          'science explained', 'chemistry for kids', 'science for kids', 'swirlverse'])
THINK = (4, 6)

# ===== SHOTS =====
from longkit import *
_label0 = label
def label(c, txt, x, y, size, *a, **k):
    if 900 < y < 1080: y = 895
    return _label0(c, txt, x, y, size, *a, **k)
import random
import numpy as np

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
INK = '#1b1422'
FRED = '#ff3b4f'; FYEL = '#ffe14a'; FGRN = '#4dff7a'; FBLU = '#3d7bff'; FWHT = '#f4f6ff'
SFX = []
DROPS = []

def tit(c, u, s, y=150, size=104, col=GOLD, d=0.3, rot_=-0.025, x=W/2): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def pop(c, u, s, x, y, size, col, d, rot_=-0.02): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def grad(T, top, bot, y1=1080):
    for i in range(8): T.flat(rect(-1500, -1500 + (i > 0)*(1500 + i*y1/8), 5000, (1500 + y1/8) if i == 0 else y1/8 + 2), mixc(top, bot, i/7))
    T.flat(rect(-1500, y1, 5000, 1500), bot)
def board_bg(col, gridc):
    return lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, col, gridc))
BLUE = board_bg('#1f2450', '#2c3366'); PURP = board_bg('#3a1f5a', '#4c2e72'); TEAL = board_bg('#14403f', '#1f5554'); WARM = board_bg('#5a2a1f', '#6e3a2c')
DARK = board_bg('#121228', '#1c1c3a')

def kiko_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.7, sm=0.6, er=48); P.update(kw)
    draw_kiko(T, kiko_talk(t, P))
def nova_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=1, look=(0.6, -0.2), brow=0.7, sm=0.6); P.update(kw)
    draw_nova(T, nova_talk(t, P))
def stamp(c, u, s, d, x=W/2, y=520, size=200, col=RED, ro=-0.12):
    if u < d: return
    k = 1 + 1.4*(1 - ease((u - d)/0.16)); c.save(); c.translate(x, y); c.rotate(ro); c.scale(k, k)
    c.select_font_face('Luckiest Guy', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); w = c.text_extents(s).x_advance + size*0.5; h = size*1.18
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(1, 1, 1, 0.94); c.fill_preserve(); c.set_source_rgba(*hexc(col)); c.set_line_width(size*0.1); c.stroke(); c.restore()
    label(c, s, x, y, size*k, col, ro, 1.0)

# ---------------------------------------------------------------- night sky + fireworks
_SR = random.Random(7); STARS = [(_SR.uniform(0, 1920), _SR.uniform(0, 640), _SR.uniform(1.5, 3.5), _SR.uniform(0, 6)) for _ in range(70)]
_CITY = []
_x = -40; _cr = random.Random(11)
while _x < 1980:
    w = _cr.uniform(90, 190); h = _cr.uniform(90, 260); _CITY.append((_x, w, h)); _x += w + _cr.uniform(4, 20)
def night(T, t, city=True, hill=False):
    cam(T, 960, 540, 1.0); grad(T, '#070720', '#2a1856', 1000)
    for (x, y, r, p) in STARS: T.dot(x, y, r*(0.7 + 0.3*math.sin(t*2 + p)), '#dfe4ff')
    if hill:
        T.shape([(-200, 900), (500, 840), (1100, 880), (2200, 820), (2200, 1400), (-200, 1400)], '#1d3a2a', lw=8)
    if city:
        for (x, w, h) in _CITY:
            T.flat(rect(x, 1000 - h, w, h + 200), '#0d0b1e')
            for j in range(int(h/46)):
                for i in range(int(w/42)):
                    if (i*7 + j*13 + int(x)) % 5 == 0: T.flat(rect(x + 14 + i*42, 1000 - h + 20 + j*46, 16, 20), '#ffd98a', 0.7)
        T.flat(rect(-200, 990, 2400, 400), '#0a0816')
NIGHT = lambda T, t: night(T, t)
HILL = lambda T, t: night(T, t, city=False, hill=True)

def _shape_dirs(kind, n):
    if kind == 'heart':
        pts = [(16*math.sin(a)**3, -(13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a))) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
        return [(px/17, py/17) for px, py in pts]
    if kind == 'smile':
        d = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2*math.pi, 28, endpoint=False)]
        d += [(-0.35, -0.3), (-0.35, -0.38), (0.35, -0.3), (0.35, -0.38)]
        d += [(0.5*math.cos(a), 0.12 + 0.45*math.sin(a)) for a in np.linspace(0.35, math.pi - 0.35, 9)]
        return d
    if kind == 'line':
        return [(math.cos(a), 0.06*math.sin(a)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    rng = random.Random(n)
    if kind == 'peony':
        return [(math.cos(a)*f, math.sin(a)*f) for a, f in ((rng.uniform(0, 2*math.pi), rng.uniform(0.45, 1.0)) for _ in range(n))]
    return [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]

def firework(T, x, y, a, col, R=300, n=40, kind='peony', life=2.6, core=True):
    """burst at (x, y), a = seconds since the burst (a < 0: shell still rising from the ground)"""
    if a < -1.0: return
    if a < 0:
        k = ease(a + 1.0); yy = 1000 + (y - 1000)*k
        for j in range(6): T.dot(x + 2*math.sin(j), yy + j*18, 6 - j*0.8, '#ffe7b0')
        T.glow(x, yy, 12, '#fff0c0', ((2.0, 0.25),))
        return
    if a > life: return
    al = clamp(1 - (a - life*0.55)/(life*0.45))
    if a < 0.18: T.glow(x, y, 120*(1 - a/0.18) + 30, '#ffffff', ((1.6, 0.25*al), (1.0, 0.5*al)))
    spread = 1 - math.exp(-3.2*a)
    for (dx, dy) in _shape_dirs(kind, n):
        for tr in (0.0, 0.12, 0.24):
            aa = max(0.0, a - tr); sp = 1 - math.exp(-3.2*aa)
            px = x + dx*R*sp; py = y + dy*R*sp + 55*aa*aa
            fa = al*(1 - tr*2.6)
            if fa <= 0.02: continue
            if tr == 0.0:
                T.glow(px, py, 13, col, ((2.4, 0.2*fa), (1.4, 0.5*fa)))
                if core: T.dot(px, py, 6.5, mixc(col, '#ffffff', 0.7))
            else:
                T.glow(px, py, 7, col, ((1.0, 0.45*fa),))
    if a < 0.6: T.glow(x, y, R*spread*0.5, col, ((1.0, 0.06*al),))

def fw_show(T, t, bursts, period=None):
    """bursts = [(t_start, x, y, col, R, kind)], times relative to shot start already resolved"""
    for (ts, x, y, col, R, kind) in bursts:
        a = t - ts
        if period: a = a % period - 1.0
        firework(T, x, y, a, col, R, 40 if kind != 'smile' else 0, kind)

# ---------------------------------------------------------------- props
def spoon_(T, x, y, s=1.0, rot=0.0):
    c = T.c; c.save(); X, Y = T.xf((x, y)); c.translate(X, Y); c.rotate(rot); c.translate(-X, -Y)
    T.shape(ellipse_pts(x, y - 110*s, 46*s, 64*s, 30), '#d8dde8', shadow='#a8b0c0', lw=7); T.shape(rect(x - 11*s, y - 50*s, 22*s, 190*s), '#c8cfdc', lw=6)
    c.restore()
def saltshaker(T, x, y, s=1.0):
    T.shape([(x - 60*s, y), (x + 60*s, y), (x + 48*s, y - 180*s), (x - 48*s, y - 180*s)], '#f4f6ff', shadow='#cfd6e8', lw=7)
    T.shape(ellipse_pts(x, y - 190*s, 50*s, 26*s, 24), '#b8c0d0', lw=6)
    for i in range(5): T.dot(x - 24*s + 12*s*i, y - 196*s + 4*(i % 2), 4*s, INK)
    label(T.c, 'SALT', *T.xf((x, y - 90*s)), 44*s, '#5a6a8a', 0, 1.0, FONT, 4)
def chip(T, x, y, sym, name, col, k=1.0, w=230):
    if k <= 0.02: return
    c = T.c; h = 320; w = w*1.3
    T.shape(rect(x - w/2*k, y - h/2*k, w*k, h*k), '#141a3a', lw=8)
    T.flat(rect(x - w/2*k + 10, y - h/2*k + 10, w*k - 20, 16*k), col)
    if k > 0.5:
        label(c, sym, x, y - 15*k, 150*k, col, 0, 1.0)
        label(c, name, x, y + 105*k, (46 if len(name) > 8 else 54)*k, '#ffffff', 0, 1.0, FONT, 6)
def flame(T, x, y, s, t, col='#ff9a3d', inner='#ffe14a'):
    f = 1 + 0.06*math.sin(t*17) + 0.04*math.sin(t*29)
    T.shape([(x - 70*s, y), (x - 90*s, y - 90*s*f), (x - 20*s, y - 230*s*f), (x, y - 300*s*f), (x + 30*s, y - 200*s*f), (x + 90*s, y - 100*s*f), (x + 70*s, y)], col, lw=7)
    T.shape([(x - 35*s, y), (x - 40*s, y - 70*s*f), (x, y - 170*s*f), (x + 40*s, y - 80*s*f), (x + 35*s, y)], inner, lw=5)
    T.glow(x, y - 120*s, 160*s, col, ((1.6, 0.10), (1.1, 0.14)))
def mortar_(T, x, y, s=1.0):
    T.shape(rect(x - 80*s, y - 420*s, 160*s, 420*s), '#5a5f6e', shadow='#3e4250', lw=8)
    T.shape(ellipse_pts(x, y - 420*s, 80*s, 22*s, 24), '#2a2d36', lw=7)
    T.shape(rect(x - 120*s, y - 30*s, 240*s, 40*s), '#7a6040', lw=7)
def shell(T, x, y, r, t, stars=True, burst=True, fuse=True, open_=0.0, lift=False, cols=(FRED, FGRN, FBLU, FYEL), labels=None):
    T.shape(ellipse_pts(x, y, r, r, 48), '#d8b07a', shadow='#b88a50', lw=9)
    T.shape(ellipse_pts(x, y, r*0.86, r*0.86, 48), '#2a1f2a', lw=6)
    if stars:
        for ring, m in ((0.68, 16), (0.48, 11)):
            for i in range(m):
                a = 2*math.pi*i/m + ring; px, py = x + r*ring*math.cos(a), y + r*ring*math.sin(a)
                T.shape(ellipse_pts(px, py, r*0.075, r*0.075, 14), cols[i % len(cols)], lw=4)
    if burst:
        T.shape(ellipse_pts(x, y, r*0.26, r*0.26, 28), '#4a4a52', lw=6)
        for i in range(14): T.dot(x + r*0.15*math.cos(i*2.4), y + r*0.15*math.sin(i*2.4), 3, '#9a9aa2')
    if fuse:
        T.stroke([(x, y - r*0.26), (x, y - r - 60)], lw=12, col='#8a6a3a')
        T.glow(x, y - r - 60, 22, '#ffb347', ((1.8, 0.3), (1.0, 0.6))); T.dot(x, y - r - 60, 8, '#fff0c0')
    if lift:
        T.shape(rect(x - r*0.8, y + r + 10, r*1.6, r*0.45), '#6a4a2a', shadow='#4a321c', lw=8)
def callout(T, c, u, txt, x0, y0, x1, y1, col, d, size=56):
    if u < d: return
    k = ease((u - d)/0.3); T.stroke([(x0, y0), (x0 + (x1 - x0)*k, y0 + (y1 - y0)*k)], lw=7, col=col); T.dot(x0, y0, 12, col)
    label(c, txt, x1, y1 - 40 if y1 < y0 else y1 + 40, size, col, 0, back((u - d - 0.15)/0.3, 1.5))

def atom(T, x, y, s, lvl, t, col=FRED, photon=0.0):
    for k in (1, 2, 3): T.stroke(ellipse_pts(x, y, 110*k*s, 110*k*s, 60) + [ellipse_pts(x, y, 110*k*s, 110*k*s, 60)[0]], lw=4, col='#8a8ab8')
    T.shape(ellipse_pts(x, y, 46*s, 46*s, 24), '#ff8a5a', shadow='#d8603a', lw=6)
    for i in range(5): T.dot(x + 20*s*math.cos(i*1.3), y + 20*s*math.sin(i*1.3), 9*s, ('#ffb38a', '#7ab8ff')[i % 2])
    r = 110*s*lvl; a = t*2.2
    T.glow(x + r*math.cos(a), y + r*math.sin(a), 20*s, SKYB, ((1.8, 0.25),)); T.dot(x + r*math.cos(a), y + r*math.sin(a), 16*s, SKYB)
    if photon > 0:
        px0 = x + r*math.cos(a); py0 = y + r*math.sin(a); L_ = 700*photon
        pts = [(px0 + d, py0 + 26*math.sin(d/22 - t*12)) for d in np.linspace(0, L_, 60)]
        T.stroke(pts, lw=9, col=col); T.glow(pts[-1][0], pts[-1][1], 24, col, ((1.8, 0.3), (1.0, 0.6)))

def stairs(T, c, x0, y0, steps, col, ball_step, t, emit=0.0, w=150, label_txt=None, lcol=None):
    """energy staircase: steps = list of heights (cumulative); ball on step index (float allowed)"""
    pts = [(x0, y0)]
    for i, h in enumerate(steps): pts += [(x0 + i*w, y0 - h), (x0 + (i + 1)*w, y0 - h)]
    pts += [(x0 + len(steps)*w, y0)]
    T.shape(pts, '#2c3366', shadow='#1f2450', lw=8)
    i0 = int(clamp(ball_step, 0, len(steps) - 1)); f = ball_step - i0
    h0 = steps[i0]; h1 = steps[min(i0 + 1, len(steps) - 1)]
    bx = x0 + (i0 + 0.5 + f)*w; by = y0 - (h0 + (h1 - h0)*f) - 34 - 60*math.sin(math.pi*f)
    T.glow(bx, by, 34, SKYB, ((1.8, 0.2),)); T.dot(bx, by, 30, SKYB)
    if emit > 0:
        L_ = 500*emit; pts2 = [(bx + d, by + 24*math.sin(d/20 - t*12)) for d in np.linspace(0, L_, 50)]
        T.stroke(pts2, lw=10, col=col); T.glow(pts2[-1][0], pts2[-1][1], 26, col, ((1.8, 0.3), (1.0, 0.6)))
    if label_txt: label(c, label_txt, x0 + len(steps)*w/2, y0 + 60, 56, lcol or col, 0, 1.0)

def thermo(T, c, x, y, h, k, col=RED):
    T.shape(rect(x - 32, y - h, 64, h), '#ffffff', lw=7); T.shape(ellipse_pts(x, y + 20, 58, 58, 30), col, lw=7)
    T.flat(rect(x - 18, y - (h - 20)*k, 36, (h - 20)*k + 20), col)
def sun(T, x, y, r, t, eclipse=0.0):
    T.glow(x, y, r, '#ffcf3a', ((1.9, 0.10), (1.4, 0.18)))
    T.shape(ellipse_pts(x, y, r, r, 48), '#ffcf3a', shadow='#ffa020', lw=8)
    if eclipse > 0:
        mx = x + (1 - eclipse)*2.2*r
        T.shape(ellipse_pts(mx, y, r*1.02, r*1.02, 48), '#141428', lw=8)
        if eclipse > 0.95:
            for i in range(6):
                a = i*1.05 + 0.3; T.shape(ellipse_pts(x + r*1.05*math.cos(a), y + r*1.05*math.sin(a), r*0.09, r*0.05, 16), '#ff5a7a', lw=4)
def spectrum(T, c, x, y, w, h, lines, k=1.0, dark=True, name=None, ncol='#ffffff'):
    T.shape(rect(x, y, w, h), '#05050c' if dark else '#ffffff', lw=7)
    if not dark:
        for i in range(40): T.flat(rect(x + i*w/40, y, w/40 + 1, h), mixc('#8a3dff', '#ff3b3b', i/39) if i < 1 else ('#8a3dff', '#3d7bff', '#3dd8ff', '#4dff7a', '#ffe14a', '#ff9a3d', '#ff3b4f')[int(i/40*7)])
    for (p, col) in lines:
        if p > k: continue
        T.flat(rect(x + p*w - 7, y + 6, 14, h - 12), col); T.glow(x + p*w, y + h/2, 18, col, ((1.6, 0.2),), sy=h/40)
    if name: label(c, name, x - 130, y + h/2, 60, ncol, 0, 1.0)
SPEC = {'SODIUM': [(0.62, FYEL), (0.625, FYEL)], 'STRONTIUM': [(0.78, FRED), (0.84, FRED), (0.70, ORNG), (0.25, '#7a6aff')],
        'COPPER': [(0.30, FBLU), (0.38, '#3dd8ff'), (0.46, FGRN), (0.50, FGRN)], 'BARIUM': [(0.48, FGRN), (0.53, FGRN), (0.40, '#3dd8ff')],
        'HELIUM': [(0.605, FYEL), (0.20, '#7a6aff'), (0.42, '#3dd8ff'), (0.80, FRED)]}
def prism(T, x, y, s, t, k=1.0):
    T.stroke([(x - 600*s, y + 40*s), (x - 60*s, y)], lw=14, col='#ffffff')
    T.shape([(x, y - 170*s), (x + 150*s, y + 110*s), (x - 150*s, y + 110*s)], '#bfe8ff', shadow='#8ac4e8', lw=8, alpha=0.85)
    cols = ('#ff3b4f', '#ff9a3d', '#ffe14a', '#4dff7a', '#3dd8ff', '#3d7bff', '#8a3dff')
    for i, col in enumerate(cols):
        e = (x + 40*s + 600*s*k, y - 60*s + i*40*s*(0.4 + 0.6*k)); T.stroke([(x + 40*s, y + 10*s), e], lw=16, col=col)
def balloon(T, x, y, s, t, col=PINK):
    yy = y + 12*math.sin(t*1.5)
    T.stroke([(x, yy + 130*s), (x + 20*math.sin(t*2), yy + 380*s)], lw=4, col='#ffffff')
    T.shape(ellipse_pts(x, yy, 100*s, 125*s, 36), col, shadow=mixc(col, '#000000', 0.25), lw=7)
    T.shape([(x - 16*s, yy + 140*s), (x + 16*s, yy + 140*s), (x, yy + 120*s)], col, lw=5)
    label(T.c, 'He', *T.xf((x, yy - 10*s)), 70*s, '#ffffff', 0, 1.0)
def magnifier(T, x, y, r):
    T.stroke([(x + r*0.7, y + r*0.7), (x + r*1.5, y + r*1.5)], lw=28, col='#8a5a3a')
    T.shape(ellipse_pts(x, y, r, r, 40), '#dff4ff', lw=10, alpha=0.35)

# ---------------------------------------------------------------- shot builders
def kiko_r(prop=None, txt=None, col=PINK, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.8, sm=0.6, er=46, look=(-0.6, -0.3), armF=((-120, -200), 20)); P.update(kw)
        sh_kcu(T, t, t0, extra=P)
        if prop: prop(T, t, u)
        if txt: label(T.c, txt, 470, 780, 112 if len(txt) < 12 else 88 if len(txt) < 17 else 70, col, -0.04, back((u - 0.3)/0.3, 1.7))
    return f
def nova_r(prop=None, txt=None, col=GOLD, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.7, sm=0.6, armF=((-150, -140), 40), look=(0.8, -0.2)); P.update(kw)
        sh_ncu(T, t, t0, extra=P)
        if prop: prop(T, t, u)
        if txt: kin(T.c, t, txt, t0 + 0.5, 1340, 190, 84 if len(txt) < 16 else 64, col, -0.04)
    return f
def kclose(bgf, txt=None, col=PINK, prop=None, ty=240, tx=560, **kw):
    def f(T, t, t0):
        u = t - t0; bgf(T, t)
        if prop: prop(T, t, u)
        P = dict(brow=0.8, er=50, sm=0.5, look=(-0.5, -0.3)); P.update(kw)
        kiko_at(T, t, 1370, 1330, 1.6, **P)
        if txt: label(T.c, txt, tx, ty, 104 if len(txt) < 13 else 82 if len(txt) < 19 else 64, col, -0.04, back((u - 0.3)/0.3, 1.7))
    return f
def watchers(bursts, txt=None, tcol=GOLD, kpose=None, npose=None, d=0.4):
    """Kiko + Nova from behind-ish on a hill watching a show"""
    def f(T, t, t0):
        u = t - t0; c = T.c; HILL(T, t); fw_show(T, u, bursts)
        P = dict(face=1, look=(0.3, -0.9), brow=0.9, sm=0.8, o=0.5, er=50); P.update(kpose or {})
        kiko_at(T, t, 620, 1060, 0.95, **P)
        Q = dict(face=-1, look=(-0.2, -0.9), sm=0.7); Q.update(npose or {})
        nova_at(T, t, 1300, 1080, 0.9, **Q)
        if txt: tit(c, u, txt, 130, 92 if len(txt) < 26 else 74, tcol, d)
    return f
def card3(title, items, step=1.2, bgf=None, tcol=GOLD):
    def f(T, t, t0):
        u = t - t0; c = T.c; (bgf or BLUE)(T, t)
        n = len(items)
        for i, (nm, col, dr) in enumerate(items):
            x = W/2 + (i - (n - 1)/2)*600; k = back((u - 0.5 - i*step)/0.35, 1.4)
            if k <= 0.02:
                T.shape(rect(x - 270, 250, 540, 520), '#2a1f4a', lw=9); label(c, '?', x, 510, 240, '#6a4a9a', 0.05*math.sin(t*3 + i), 1.0); continue
            T.shape(rect(x - 270*k, 510 - 260*k, 540*k, 520*k), '#0b0b24', lw=9)
            if k > 0.9:
                c.save(); X0, Y0 = T.xf((x - 265, 255)); X1, Y1 = T.xf((x + 265, 765)); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.clip()
                dr(T, t - t0 - 0.5 - i*step, x, 520); c.restore()
            label(c, nm, x, 850, 56 if len(nm) > 14 else 70, col, -0.02, k)
        tit(c, u, title, 140, 96 if len(title) < 24 else 76, tcol, 0.1)
    return f
def mini_fw(col, kind='peony'):
    return lambda T, a, x, y: firework(T, x, y - 20, (a % 2.6) - 0.2, col, 200, 32, kind)

# ---------------------------------------------------------------- 1 cold open
B_OPEN = [(-0.4, 560, 330, FRED, 300, 'peony'), (0.6, 1360, 300, FGRN, 280, 'peony'), (1.6, 960, 250, FBLU, 320, 'ring'), (2.6, 500, 360, FYEL, 240, 'peony'), (3.4, 1450, 340, FRED, 260, 'ring')]
def sh_o1(T, t, t0):
    u = t - t0; c = T.c; HILL(T, t); fw_show(T, u, B_OPEN)
    kiko_at(T, t, 720, 1060, 0.95, face=1, look=(0.3, -0.9), brow=1.0, sm=0.9, o=0.7, er=52)
    nova_at(T, t, 1320, 1080, 0.9, face=-1, look=(-0.3, -0.9), sm=0.7)
    for i, (w_, col, d) in enumerate((('RED!', FRED, 0.3), ('GREEN!', FGRN, 1.2), ('BLUE?!', FBLU, 2.1))): pop(c, u, w_, 300 + i*660, 640, 100, col, d)
def _chips_row(T, t, u, d0=0.6, y=560):
    for i, (sym, nm, col) in enumerate((('Sr', 'STRONTIUM', FRED), ('Ba', 'BARIUM', FGRN), ('Cu', 'COPPER', FBLU))):
        chip(T, 560 + i*400, y, sym, nm, col, back((u - d0 - i*0.5)/0.3, 1.4))
def sh_o2(T, t, t0):
    u = t - t0; c = T.c; night(T, t)
    for i, col in enumerate((FRED, FGRN, FBLU)): firework(T, 560 + i*400, 300, (u + 0.4 - i*0.3) % 2.8 - 0.2, col, 170, 30)
    _chips_row(T, t, u, 1.2, 640)
    tit(c, u, 'EVERY COLOR = A METAL', 130, 96, GOLD, 0.2)
sh_o3 = kiko_r(lambda T, t, u: spoon_(T, 1520, 420, 1.2, 0.3 + 0.1*math.sin(t*3)), 'MY SPOON?', SKYB, brow=0.9, sm=0.2, o=0.4, look=(0.6, -0.4))
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; night(T, t)
    firework(T, 960, 400, (u % 2.4) - 0.2, FBLU if (u % 2.4) < 1.0 else mixc(FBLU, FWHT, clamp((u % 2.4 - 1.0)/0.8)), 330, 40, 'peony')
    label(c, '?', 380, 420, 240, '#8a6ab8', 0.1*math.sin(t*2), back((u - 1.0)/0.3, 1.5)); label(c, '?', 1540, 380, 200, '#8a6ab8', -0.1*math.sin(t*2), back((u - 1.3)/0.3, 1.5))
    stamp(c, u, 'STILL TRICKY!', 2.2, 960, 860, 100, RED, -0.05)
sh_o5 = card3("BY THE END, YOU'LL KNOW...", [
    ('HOW COLORS WORK', GOLD, mini_fw(FRED)),
    ('THE HARDEST COLOR', SKYB, mini_fw(FBLU, 'ring')),
    ('A NEW ELEMENT IN THE SUN', PINK, lambda T, a, x, y: sun(T, x, y, 150, a))], 1.3, DARK)
sh_o6 = kclose(NIGHT, 'I HAVE TO KNOW!', GOLD, lambda T, t, u: (sun(T, 520, 420, 160, t), label(T.c, '?!', 760, 260, 140, PINK, 0.1, 1.0)), sm=1.0, brow=0.9, o=0.5, look=(-0.6, -0.3), ty=760, tx=560)

# ---------------------------------------------------------------- 2 quick answer
def sh_q1(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    shell(T, 620, 560, 260, t, labels=None)
    thermo(T, c, 1380, 780, 520, ease((u - 0.8)/2.0))
    pop(c, u, 'A PACKAGE OF CHEMICALS', 620, 130, 72, '#ffffff', 0.3); pop(c, u, 'SUPER HOT!', 1380, 160, 110, RED, 2.6)
def sh_q2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    k = ease((u - 0.3)/1.5); col = mixc('#6a6a7a', FRED, k)
    T.shape(ellipse_pts(960, 500, 160, 160, 36), col, shadow=mixc(col, '#000000', 0.3), lw=8)
    T.glow(960, 500, 160, FRED, ((2.4, 0.15*k), (1.6, 0.25*k)))
    flame(T, 960, 860, 1.2, t)
    pop(c, u, 'HOT METAL = ONE COLOR', 960, 130, 90, GOLD, 1.6)
def sh_q3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    seg = S(8) - L(8); dt = max(1.0, (seg - 0.6)/4)
    for i, (sym, nm, col) in enumerate((('Sr', 'STRONTIUM', FRED), ('Na', 'SODIUM', FYEL), ('Ba', 'BARIUM', FGRN), ('Cu', 'COPPER', FBLU))):
        x = 330 + i*420; d = 0.3 + i*dt
        chip(T, x, 700, sym, nm, col, back((u - d)/0.3, 1.4))
        if u > d: firework(T, x, 300, (u - d - 0.15) % 3.0, col, 150, 26)
def sh_q4(T, t, t0): kiko_r(lambda T, t, u: saltshaker(T, 1520, 560, 1.3), 'SALT?!', FYEL, brow=1.0, sm=-0.2, o=0.6, er=52, look=(0.6, -0.3))(T, t, t0)
def sh_q5(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); saltshaker(T, 520, 820, 1.8)
    T.stroke([(760, 560), (1100, 560)], lw=14, col=GOLD); T.shape([(1100, 520), (1160, 560), (1100, 600)], GOLD, lw=6)
    firework(T, 1450, 420, (u - 0.8) % 2.8, FYEL, 260, 36)
    pop(c, u, 'SALT = SODIUM CHLORIDE', 960, 130, 80, '#ffffff', 0.3); pop(c, u, 'SAME SODIUM!', 1450, 800, 90, FYEL, 1.6)
sh_q6 = kiko_r(lambda T, t, u: (saltshaker(T, 1440, 560, 0.9), spoon_(T, 1640, 520, 0.9, 0.4)), 'FANCY SALT?', GOLD, sm=0.9, brow=0.9, look=(0.6, -0.3))

# ---------------------------------------------------------------- 3 inside a shell
def sh_s1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); k = ease((u - 0.4)/1.0)
    shell(T, 960, 540, 300, t, stars=k > 0.5, burst=k > 0.5, fuse=True)
    tit(c, u, 'INSIDE A FIREWORK SHELL', 120, 90, GOLD, 0.1)
    pop(c, u, 'EXPERTS ONLY!', 960, 900, 80, RED, 2.0)
def sh_s2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); mortar_(T, 960, 940, 1.6)
    shell(T, 960, 520, 100, t, fuse=False, lift=True)
    callout(T, c, u, 'MORTAR (TUBE)', 1090, 700, 1480, 560, SKYB, 0.4, 60)
    callout(T, c, u, 'LIFT CHARGE', 860, 690, 420, 820, ORNG, 1.8, 60)
def sh_s3(T, t, t0):
    u = t - t0; c = T.c; HILL(T, t); mortar_(T, 960, 1000, 1.0)
    k = ease((u - 0.3)/1.6); y = 600 - 500*k
    if u > 0.3:
        T.glow(960, 600, 120*(1 - k), '#ffcf7a', ((1.6, 0.4), (1.0, 0.6)))
        for j in range(8): T.dot(960 + 6*math.sin(j + t*20), y + 120 + j*40, 10 - j, '#ffd98a')
    shell(T, 960, y, 70, t, stars=False, burst=False, fuse=False)
    pop(c, u, 'LAUNCH!', 1400, 500, 110, ORNG, 0.5)
sh_s4 = kiko_r(lambda T, t, u: shell(T, 1500, 380 + 30*math.sin(t*3), 120, t), 'A FLYING BALL!', ORNG, sm=1.0, brow=0.9, o=0.5, look=(0.6, -0.4))
def sh_s5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); shell(T, 760, 560, 280, t)
    fl = 1 - clamp(u/4.0); T.stroke([(760, 560 - 280*0.26), (760, 560 - 280*0.26 - (280*0.74 + 60)*fl)], lw=14, col=GOLD)
    callout(T, c, u, 'TIME FUSE', 780, 240, 1360, 220, GOLD, 0.4, 70)
    n = max(0, 5 - int(u/0.8)); label(c, str(n) if n > 0 else 'GO!', 1420, 560, 220, MINT, 0, back((u - 0.6)/0.3, 1.5))
    label(c, 'COUNTDOWN', 1420, 760, 60, '#ffffff', 0, 1.0 if u > 0.6 else 0)
def sh_s6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); k = ease((u - 1.2)/0.8)
    if k < 1: shell(T, 960, 520, 280*(1 + 0.1*k), t)
    if u > 1.2:
        T.glow(960, 520, 300*k + 40, '#ffffff', ((1.4, 0.35*(1 - k)), (1.0, 0.6*(1 - k))))
        for i in range(14):
            a = i*2*math.pi/14; T.shape(ellipse_pts(960 + 420*k*math.cos(a), 520 + 420*k*math.sin(a), 24, 24, 12), (FRED, FGRN, FBLU, FYEL)[i % 4], lw=4)
    callout(T, c, u, 'BURST CHARGE', 960, 520, 1500, 220, '#ffffff', 0.3, 64)
    if u > 1.2: stamp(c, u, 'BOOM!', 1.2, 400, 820, 120, ORNG, -0.08)
def sh_s7(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); shell(T, 760, 560, 300, t, fuse=False)
    T.glow(760 + 300*0.68, 560, 50*(0.5 + 0.5*math.sin(t*6)), GOLD, ((1.6, 0.35),))
    callout(T, c, u, 'STARS', 760 + 300*0.68, 560, 1450, 360, GOLD, 0.4, 100)
    pop(c, u, 'HOLD THE COLOR', 1450, 620, 70, '#ffffff', 1.8); pop(c, u, 'CHEMICALS', 1450, 710, 70, '#ffffff', 2.0)
sh_s8 = kiko_r(lambda T, t, u: (T.shape(star(1520, 380, 120, 55, 5, t*0.6), GOLD, lw=8), T.dot(1490, 370, 10, INK), T.dot(1550, 370, 10, INK)), 'ADORABLE!', GOLD, sm=1.0, brow=0.9, look=(0.6, -0.3))
def sh_s9(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t); fw_show(T, u, [(0.3, 960, 380, FRED, 380, 'peony'), (1.2, 500, 330, FGRN, 240, 'peony'), (2.0, 1450, 330, FYEL, 240, 'peony')])
    pop(c, u, '1 STAR = 1 GLOWING DOT', 960, 130, 84, GOLD, 0.6); pop(c, u, 'HUNDREDS AT ONCE!', 960, 830, 84, '#ffffff', 2.6)

# ---------------------------------------------------------------- 4 why metals glow
def sh_a1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); z = 1 + 3*ease((u - 1.0)/2.0)
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
    firework(T, 960, 540, 0.9, FRED, 380, 40, 'peony'); c.restore()
    if u > 2.2: atom(T, 960, 560, 1.0*ease((u - 2.2)/0.6) + 0.01, 3, t)
    tit(c, u, 'ZOOM INTO ONE ATOM', 130, 96, GOLD, 0.3)
def sh_a2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); atom(T, 560, 560, 1.0, 1, t)
    if u > 1.6: stairs(T, c, 1080, 860, [80, 240, 400], FRED, 0.0, t)
    pop(c, u, 'ELECTRONS', 560, 140, 90, SKYB, 0.4); pop(c, u, '= A STAIRCASE', 1310, 300, 80, GOLD, 1.8)
def sh_a3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); flame(T, 520, 900, 1.0, t)
    st = clamp((u - 1.0)/0.6)*1.0 + clamp((u - 2.0)/0.6)
    stairs(T, c, 800, 860, [80, 240, 400], FRED, st, t)
    pop(c, u, 'HEAT = A KICK', 520, 200, 90, ORNG, 0.4); pop(c, u, 'UP A STEP!', 1250, 220, 100, SKYB, 1.4)
def _tramp(T, t, u):
    yy = 380 - 140*abs(math.sin(t*3)); T.stroke([(1400, 560), (1640, 560)], lw=14, col='#2a2a3a')
    for x in (1420, 1620): T.stroke([(x, 560), (x, 660)], lw=10, col='#2a2a3a')
    T.glow(1520, yy, 36, SKYB, ((1.8, 0.25),)); T.dot(1520, yy, 34, SKYB)
sh_a4 = kiko_r(_tramp, 'BOING!', SKYB, sm=1.0, brow=0.9, o=0.5, look=(0.6, -0.4))
def sh_a5(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    st = 2.0 - 2.0*clamp((u - 1.0)/0.5); em = ease((u - 1.4)/0.9) if u > 1.4 else 0
    stairs(T, c, 500, 860, [80, 240, 400], FRED, st, t, em)
    pop(c, u, 'FALLS BACK...', 960, 150, 96, '#ffffff', 0.3)
    if u > 2.2: stamp(c, u, 'FLASH OF LIGHT!', 2.2, 1380, 600, 80, FRED, -0.05)
def sh_a6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    for i, (steps, col, nm) in enumerate((([60, 160, 280], FRED, 'STRONTIUM'), ([80, 260, 420], FGRN, 'BARIUM'), ([100, 320, 520], FBLU, 'COPPER'))):
        if u < 0.4 + i*0.8: continue
        st = 2.0*(1 - clamp(((u - 0.4 - i*0.8) % 2.4 - 1.2)/0.4))
        stairs(T, c, 140 + i*600, 820, steps, col, st, t, 0.0, 170, nm, col)
    tit(c, u, 'EVERY ELEMENT: ITS OWN STAIRS', 140, 80, GOLD, 0.1)
def sh_a7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    big = ease((u - 0.5)/0.8); small = ease((u - 2.6)/0.8)
    T.stroke([(380, 300), (380, 300 + 400*big)], lw=14, col='#ffffff'); T.shape([(350, 300 + 400*big), (410, 300 + 400*big), (380, 340 + 400*big)], '#ffffff', lw=5)
    if big > 0.9: firework(T, 700, 480, (u - 1.3) % 2.6, FBLU, 180, 28)
    T.stroke([(1180, 400), (1180, 400 + 180*small)], lw=14, col='#ffffff'); T.shape([(1150, 400 + 180*small), (1210, 400 + 180*small), (1180, 440 + 180*small)], '#ffffff', lw=5)
    if small > 0.9: firework(T, 1500, 480, (u - 3.4) % 2.6, FRED, 180, 28)
    pop(c, u, 'BIG DROP = BLUISH', 560, 820, 72, FBLU, 0.8); pop(c, u, 'SMALL DROP = REDDER', 1360, 820, 72, FRED, 2.9)
def sh_a8(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    chip(T, 520, 560, 'Sr', 'STRONTIUM', FRED, back((u - 0.3)/0.3, 1.4)); chip(T, 1400, 560, 'Ba', 'BARIUM', FGRN, back((u - 1.8)/0.3, 1.4))
    if u > 0.6: firework(T, 520, 260, (u - 0.6) % 2.6, FRED, 140, 24)
    if u > 2.1: firework(T, 1400, 260, (u - 2.1) % 2.6, FGRN, 140, 24)
    pop(c, u, 'ALWAYS', 960, 560, 80, '#ffffff', 1.0)
    if u > 3.8: stamp(c, u, 'A SIGNATURE!', 3.8, 960, 860, 90, GOLD, -0.04)
def _falling(T, t, u):
    st = 2.0 - (u*1.2 % 2.0); T.c.save(); T.c.translate(1420, 140); T.c.scale(0.5, 0.5); T.c.translate(-1420, -140)
    stairs(T, T.c, 1420, 860, [80, 240, 400], FRED, st, t, 0.0); T.c.restore()
sh_a9 = kiko_r(_falling, 'OUCH!', FRED, brow=-0.6, sm=-0.4, o=0.4, er=46, look=(0.6, -0.2), sweat=True)

# ---------------------------------------------------------------- 5 color ladder + history
def sh_c1(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    T.shape([(560, 860), (1360, 860), (1300, 300), (620, 300)], '#e8d8b0', shadow='#c8b48a', lw=9)
    for i in range(6): T.stroke([(680, 380 + i*80), (1240, 380 + i*80)], lw=5, col='#b89a6a')
    T.shape(ellipse_pts(960, 520, 120, 90, 30), '#2a2a2a', lw=6)
    for i in range(18): T.dot(900 + (i*37) % 120, 480 + (i*23) % 80, 6, '#555555')
    pop(c, u, 'BLACK POWDER', 960, 140, 100, GOLD, 0.3); pop(c, u, 'CHINA, ~800 CE', 960, 960, 80, '#ffffff', 1.6)
def sh_c2(T, t, t0):
    u = t - t0; c = T.c; night(T, t, city=False, hill=True)
    T.c.save(); firework(T, 600, 360, (u % 2.6) - 0.2, '#ffa53d', 260, 36); firework(T, 1320, 330, ((u + 1.2) % 2.6) - 0.2, '#ffcf5a', 240, 36); T.c.restore()
    T.flat(rect(-100, -100, 2200, 1300), '#704a1a', 0.18)
    pop(c, u, 'MOSTLY ORANGE + GOLD', 960, 140, 90, ORNG, 0.3); pop(c, u, 'FOR CENTURIES', 960, 830, 80, '#ffffff', 1.8)
def sh_c3(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t)
    k = ease((u - 0.6)/1.6); thermo(T, c, 260, 820, 560, 0.3 + 0.7*k)
    for i, col in enumerate((FRED, FGRN, FYEL)):
        if k > 0.3 + i*0.25: firework(T, 760 + i*420, 360, (u - 1.0 - i*0.5) % 2.6, col, 220, 34)
    pop(c, u, '1800s: HOTTER MIXES', 1150, 140, 84, GOLD, 0.3)
    pop(c, u, 'COLORS SHINE!', 1150, 820, 96, MINT, 2.4)
sh_c4 = kiko_r(lambda T, t, u: (thermo(T, T.c, 1520, 600, 420, 0.5 + 0.5*abs(math.sin(t*1.5))), flame(T, 1700, 640, 0.5, t)), 'JUST HOTTER!', ORNG, sm=1.0, brow=0.9, look=(0.6, -0.4), armF=((-60, -260), 10))
def ladder_cols(T, c, u, n_show, wob=False, t=0.0):
    rungs = [('RED', 'Sr', FRED), ('YELLOW', 'Na', FYEL), ('GREEN', 'Ba', FGRN), ('BLUE', 'Cu', FBLU)]
    for i, (nm, sym, col) in enumerate(rungs):
        x = 340 + i*415; h = 210 + i*95; y0 = 900
        if i >= n_show:
            T.shape(rect(x - 150, y0 - h, 300, h), '#2a1f4a', lw=8); label(c, '?', x, y0 - h/2, 150, '#6a4a9a', 0, 1.0); continue
        r = 0.05*math.sin(t*9) if (wob and i == 3) else 0.0
        c.save(); X, Y = T.xf((x, y0)); c.translate(X, Y); c.rotate(r); c.translate(-X, -Y)
        T.shape(rect(x - 150, y0 - h, 300, h), col, shadow=mixc(col, '#000000', 0.3), lw=8)
        label(c, sym, x, y0 - h + 70, 100, '#ffffff', 0, 1.0); label(c, nm, x, y0 - 50, 50, '#ffffff', 0, 1.0, FONT, 6)
        c.restore()
        firework(T, x, y0 - h - 200, (u*0.8 + i*0.6) % 2.6, col, 95, 20)
def sh_c5(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); ladder_cols(T, c, u, 0); tit(c, u, 'THE COLOR LADDER', 120, 100, GOLD, 0.2)
def sh_c6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); seg = S(36) - L(36)
    n = 1 + int(clamp(u/max(1.0, seg/3.2))*3); ladder_cols(T, c, u, min(3, n))
    pop(c, u, 'EASY + BRIGHT', 960, 120, 90, MINT, seg*0.7)
def sh_c7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); ladder_cols(T, c, u, 4 if u > 1.2 else 3, wob=u > 1.8, t=t)
    pop(c, u, 'THE TOP...', 960, 120, 96, FBLU, 0.3)
sh_c8 = kiko_r(lambda T, t, u: (T.c.save(), T.c.translate(*T.xf((1520, 520))), T.c.rotate(0.12*math.sin(t*9)), T.c.translate(*[-v for v in T.xf((1520, 520))]),
                                 T.shape(rect(1420, 320, 200, 400), FBLU, lw=8), label(T.c, 'Cu', *T.xf((1520, 420)), 90, '#ffffff', 0, 1.0), T.c.restore()),
               'WOBBLING?!', FBLU, brow=1.0, sm=-0.6, o=0.8, er=54, look=(0.6, -0.4), sweat=True)

# ---------------------------------------------------------------- 6 why blue is hardest
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; sea = night(T, t); k = clamp((u - 0.4)/0.6)
    T.flat(rect(-100, -100, 2200, 1300), '#000000', 0.35*k)
    firework(T, 960, 430, (u % 3.0) - 0.3, FBLU, 330, 40, 'ring')
    tit(c, u, 'THIS IS WHERE IT GETS WEIRD...', 140, 80, PINK, 0.2)
    if u > 2.2: stamp(c, u, 'BLUE = HARDEST', 2.2, 960, 860, 96, FBLU, -0.05)
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); chip(T, 420, 560, 'Cu', 'COPPER', FBLU, back((u - 0.3)/0.3, 1.4))
    for i, col in enumerate(('#c9a7ff', '#7dff9a', '#ff8a3d', '#ffffff')):
        k = back((u - 1.2 - i*0.4)/0.3, 1.4)
        if k > 0.02:
            x = 900 + i*250; T.shape([(x - 60*k, 700), (x + 60*k, 700), (x + 40*k, 480), (x - 40*k, 480)], '#dff4ff', lw=7, alpha=0.7)
            T.flat(rect(x - 50*k, 560, 100*k, 130), col, 0.8)
    pop(c, u, '+ SEVERAL CHEMICALS', 1270, 300, 70, '#ffffff', 1.0); pop(c, u, 'MIXED JUST RIGHT', 1270, 860, 80, GOLD, 2.8)
def sh_b3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); thermo(T, c, 960, 820, 560, 0.4 + 0.6*ease((u - 0.8)/1.5))
    label(c, '"JUST MAKE IT HOTTER"', 960, 140, 76, ORNG, -0.03, back((u - 0.2)/0.3, 1.5))
    if u > 2.4: stamp(c, u, 'THE PROBLEM!', 2.4, 960, 560, 100, RED, -0.06)
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t)
    k = ease((u - 0.8)/1.6); col = mixc(FBLU, FWHT, k)
    firework(T, 760, 420, (u % 3.0) - 0.2, col, 320, 40)
    thermo(T, c, 1550, 800, 560, 0.4 + 0.6*k)
    pop(c, u, 'TOO HOT...', 760, 150, 100, RED, 0.3)
    if k > 0.95: pop(c, u, '= PLAIN WHITE', 760, 820, 90, '#ffffff', 2.4)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    for i, (txt, col, fk, tk) in enumerate((('TOO COLD', '#6a6a7a', None, 0.15), ('JUST RIGHT', FBLU, FBLU, 0.55), ('TOO HOT', FWHT, FWHT, 0.98))):
        x = 360 + i*600; k = back((u - 0.3 - i*0.7)/0.3, 1.4)
        if k <= 0.02: continue
        thermo(T, c, x - 170, 760, 380, tk)
        if fk: firework(T, x + 60, 420, (u - 0.3 - i*0.7) % 2.6, fk, 170, 28)
        else: T.shape(ellipse_pts(x + 60, 420, 40, 40, 20), '#3a3a4a', lw=6)
        label(c, txt, x, 860, 70, col if col != '#6a6a7a' else '#a0a0b0', 0, k)
    tit(c, u, 'BLUE IS PICKY!', 130, 100, GOLD, 2.4)
def sh_b6(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    for i in range(6):
        x = 380 + (i % 3)*580; y = 360 + (i//3)*320; k = back((u - 0.3 - i*0.35)/0.3, 1.4)
        if k <= 0.02: continue
        T.shape([(x - 60*k, y + 110), (x + 60*k, y + 110), (x + 40*k, y - 90), (x - 40*k, y - 90)], '#dff4ff', lw=7, alpha=0.7)
        T.flat(rect(x - 50*k, y, 100*k, 100), mixc('#5a8aff', FBLU, i/5), 0.85)
        label(c, ('TRY ' + str(i + 1)) if i < 5 else 'TRY 99...', x, y - 150, 50, '#ffffff', 0, k, FONT, 6)
    pop(c, u, 'CHASING A BETTER BLUE', 960, 120, 84, SKYB, 2.6)
def sh_b7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#0a1a4a', '#1a2a6a', 1000)
    for (x, y, r, p) in STARS[:30]: T.dot(x, y, r, '#dfe4ff')
    k = ease((u - 1.0)/1.5)
    firework(T, 600, 420, (u % 3.0) - 0.2, mixc(FBLU, '#1a2a6a', 0.55*k), 260, 36)
    firework(T, 1320, 420, ((u + 1.0) % 3.0) - 0.2, FRED, 260, 36)
    pop(c, u, 'THE SKY IS DARK BLUE', 960, 130, 90, '#ffffff', 0.3); pop(c, u, 'WEAK BLUE HIDES!', 600, 830, 80, SKYB, 2.4)
sh_b8 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), grad(T, '#0a1a4a', '#1a2a6a', 1000)), 'HIDE AND SEEK!', SKYB,
               lambda T, t, u: firework(T, 560, 480, (u % 2.6) - 0.2, mixc(FBLU, '#1a2a6a', 0.5 + 0.4*math.sin(t*2)), 220, 32), sm=1.0, brow=0.9, look=(-0.6, -0.3), ty=820)

# ---------------------------------------------------------------- 7 shapes
def sh_h1(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t)
    fw_show(T, u, [(0.3, 420, 380, FGRN, 230, 'ring'), (1.4, 960, 360, PINK, 240, 'heart'), (2.5, 1500, 380, FYEL, 230, 'smile')], period=3.3)
    for i, (nm, col) in enumerate((('RING', FGRN), ('HEART', PINK), ('SMILEY', FYEL))): pop(c, u, nm, 420 + i*540, 760, 80, col, 0.8 + i*1.1)
    tit(c, u, 'HOW DO THEY MAKE SHAPES?', 130, 86, GOLD, 0.1)
def _layout(T, x, y, r, kind, k=1.0, col=FYEL):
    T.shape(ellipse_pts(x, y, r*1.25, r*1.25, 40), '#d8b07a', lw=8); T.shape(ellipse_pts(x, y, r*1.12, r*1.12, 40), '#2a1f2a', lw=5)
    T.shape(ellipse_pts(x, y, r*0.18, r*0.18, 20), '#4a4a52', lw=5)
    d = _shape_dirs(kind, 20)
    for i, (dx, dy) in enumerate(d):
        if i/len(d) > k: break
        T.shape(ellipse_pts(x + dx*r*0.9, y + dy*r*0.9, 15, 15, 12), col, lw=4)
def sh_h2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); _layout(T, 960, 540, 300, 'smile', ease((u - 0.3)/2.0))
    tit(c, u, 'IT DEPENDS WHERE THE STARS SIT', 130, 76, GOLD, 0.1)
def sh_h3(T, t, t0):
    u = t - t0; c = T.c; night(T, t)
    _layout(T, 300, 560, 130, 'ring', 1.0, FGRN)
    firework(T, 760, 420, (u - 0.5) % 3.0, FGRN, 230, 32, 'ring')
    _layout(T, 1160, 560, 130, 'smile', 1.0, FYEL)
    firework(T, 1600, 420, (u - 2.0) % 3.0, FYEL, 230, 0, 'smile')
    for x, x2 in ((440, 520), (1300, 1370)): T.stroke([(x, 560), (x2, 560)], lw=10, col='#ffffff'); T.shape([(x2, 535), (x2 + 30, 560), (x2, 585)], '#ffffff', lw=4)
    pop(c, u, 'CIRCLE = RING', 560, 820, 70, FGRN, 0.6); pop(c, u, 'SMILEY = SMILEY!', 1380, 820, 70, FYEL, 2.2)
sh_h4 = kiko_r(lambda T, t, u: firework(T, 1520, 400, (u % 2.6) - 0.1, PINK, 200, 0, 'smile'), 'MY OWN FACE!', PINK, sm=1.0, brow=0.9, o=0.5, look=(0.6, -0.4), armF=((-60, -260), 10))
def sh_h5(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t)
    k = ease((u - 1.2)/1.5)
    a = (u % 3.2) - 0.2
    if k < 0.5: firework(T, 960, 420, a, FYEL, 280, 0, 'smile')
    else: firework(T, 960, 420, a, FYEL, 280, 40, 'line')
    label(c, 'FRONT VIEW' if k < 0.5 else 'SIDE VIEW', 960, 140, 90, GOLD, -0.02, 1.0)
    if k >= 0.5: stamp(c, u, 'JUST A LINE!', 2.0, 960, 820, 90, RED, -0.05)
def sh_h6(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t)
    fw_show(T, u, [(0.3, 560, 380, FYEL, 230, 'smile'), (0.5, 1000, 340, FYEL, 230, 'line'), (0.7, 1440, 400, FYEL, 230, 'smile')])
    for i in range(9): person_icon(T, 300 + i*170, 900, 0.7, ('#ff4fa3', '#4fd8ff', '#ffd43b')[i % 3])
    pop(c, u, 'SEVERAL AT ONCE', 960, 130, 90, GOLD, 0.6); pop(c, u, 'EVERYONE SEES ONE!', 960, 760, 76, '#ffffff', 2.2)
sh_h7 = kiko_r(lambda T, t, u: (T.shape(ellipse_pts(1520, 380, 120, 120, 30), '#ffffff', lw=8), T.stroke([(1520, 380), (1520 + 90*math.cos(t*4), 380 + 90*math.sin(t*4))], lw=10, col=RED)), 'WHY LATE?', GOLD, brow=1.0, sm=0.1, o=0.4, er=50, look=(0.6, -0.4))

# ---------------------------------------------------------------- 8 light before sound
def sh_d1(T, t, t0):
    u = t - t0; c = T.c; HILL(T, t)
    firework(T, 1500, 330, u - 0.5, FRED, 230, 34)
    kiko_at(T, t, 520, 1060, 0.95, face=1, look=(0.8, -0.7), brow=0.9, sm=0.5, er=50)
    n = int(clamp((u - 0.8)/0.9)*3 + (u > 0.8))
    for i in range(min(3, n)): label(c, str(i + 1), 900 + i*170, 520, 150, '#ffffff', 0, 1.0)
    if u > 0.6: pop(c, u, 'FLASH!', 1500, 640, 90, FRED, 0.6)
def sh_d2(T, t, t0):
    u = t - t0; c = T.c; HILL(T, t)
    firework(T, 1500, 330, u + 1.2, FRED, 230, 34)
    kiko_at(T, t, 520, 1060, 0.95, face=1, look=(0.8, -0.7), brow=1.0, sm=-0.4, o=0.8, er=54, sweat=True)
    stamp(c, u, 'BOOM!', 0.2, 960, 420, 150, ORNG, -0.06)
    k = ease((u - 1.4)/0.25); T.stroke([(1500, 330), (1500 - 900*k, 330 + 520*k)], lw=12, col='#fff6c0')
    if u > 1.6: pop(c, u, 'LIGHT: ALMOST INSTANT', 960, 800, 74, '#fff6c0', 1.6)
def sh_d3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(200, 600), (1720, 600)], lw=10, col='#ffffff')
    for i in range(4):
        x = 200 + i*500; T.stroke([(x, 570), (x, 630)], lw=8, col='#ffffff'); label(c, f'{i} KM' if i else '0', x, 680, 52, '#ffffff', 0, 1.0, FONT, 6)
    k = clamp((u - 0.5)/3.0); xs = 200 + 500*k
    for j in range(3): T.stroke(ellipse_pts(xs - j*40, 600, 30 + j*12, 60 + j*20, 20, -1.0, 1.0), lw=7, col=ORNG, alpha=1 - j*0.3)
    label(c, f'{min(3.0, 3*k):.1f} S', xs, 470, 70, ORNG, 0, 1.0)
    pop(c, u, 'SOUND: 1 KM = 3 SECONDS', 960, 140, 84, ORNG, 0.3); pop(c, u, '1 MILE = 5 SECONDS', 960, 860, 80, GOLD, 3.0)
def _fingers(T, t, u):
    n = min(3, int(u/0.7) + 1)
    for i in range(n): T.shape(rect(1430 + i*70, 260, 50, 200), '#ffc8a0', lw=6)
    T.shape(rect(1410, 440, 250, 140), '#ffc8a0', lw=6); label(T.c, f'{n} S = {n/3:.1f} KM' if n < 3 else '3 S = 1 KM', 1540, 650, 52, GOLD, 0, 1.0)
sh_d4 = kiko_r(_fingers, '3 S = 1 KM?', GOLD, brow=0.9, sm=0.6, look=(0.6, -0.3))
def sh_d5(T, t, t0):
    u = t - t0; c = T.c; HILL(T, t); firework(T, 1500, 330, (u % 4.0) - 0.2, FGRN, 220, 30)
    nova_at(T, t, 560, 1080, 0.9, face=1, look=(0.8, -0.6), sm=0.9, armF=((60, -260), -10))
    pop(c, u, 'MEASURE WITH', 1000, 560, 80, '#ffffff', 0.6); pop(c, u, 'YOUR FINGERS!', 1000, 670, 96, GOLD, 1.2)
def sh_d6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#1a1a2e', '#3a3a5a', 1000); T.flat(rect(-200, 990, 2400, 400), '#141420')
    for i in range(4): T.shape(ellipse_pts(500 + i*260, 220 + 30*(i % 2), 220, 90, 30), '#4a4a66', lw=7)
    if (u % 2.4) < 0.25:
        T.stroke([(1000, 260), (930, 480), (1030, 500), (940, 820)], lw=16, col='#fff6a0'); T.flat(rect(-200, -200, 2400, 1500), '#ffffff', 0.15)
    pop(c, u, 'LIGHTNING + THUNDER', 960, 130, 90, GOLD, 0.2); pop(c, u, 'SAME TRICK!', 960, 860, 96, '#ffffff', 1.2)
def _race(T, t, u):
    k = ease(u/0.8); T.stroke([(1360, 520), (1360 + 300*k, 520)], lw=14, col='#fff6c0'); label(T.c, 'LIGHT', 1500, 460, 50, '#fff6c0', 0, 1.0)
    k2 = clamp(u/4.0); T.stroke([(1360, 620), (1360 + 300*k2, 620)], lw=14, col=ORNG); label(T.c, 'SOUND', 1500, 690, 50, ORNG, 0, 1.0)
    T.shape(rect(1660, 480, 16, 180), '#ffffff', lw=4)
sh_d7 = kiko_r(_race, 'LIGHT WINS!', '#fff6c0', sm=1.0, brow=0.9, look=(0.6, -0.3), armF=((-60, -260), 10))

# ---------------------------------------------------------------- 9 helium in the Sun
def sh_w1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); _chips_row(T, t, u, 0.2, 600)
    for i, col in enumerate((FRED, FGRN, FBLU)): firework(T, 560 + i*400, 280, (u - i*0.3) % 2.6, col, 120, 22)
    tit(c, u, 'THE BIGGEST SURPRISE', 120, 100, PINK, 0.1)
    pop(c, u, 'COLOR SIGNATURES', 960, 860, 84, GOLD, 1.6)
def sh_w2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); prism(T, 800, 430, 1.0, t, ease((u - 0.4)/1.2))
    if u > 2.4:
        spectrum(T, c, 560, 760, 1100, 90, SPEC['SODIUM'], 1.0, True, 'Na', FYEL)
    pop(c, u, 'A PRISM SPLITS LIGHT', 960, 120, 90, GOLD, 0.2)
def sh_w3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    for i, nm in enumerate(('SODIUM', 'STRONTIUM', 'COPPER', 'BARIUM')):
        if u < 0.4 + i*0.6: continue
        spectrum(T, c, 560, 260 + i*160, 1160, 100, SPEC[nm], 1.0, True, nm, '#ffffff')
    pop(c, u, 'LIKE A BARCODE!', 960, 120, 96, GOLD, 0.2)
def _detective(T, t, u):
    T.c.save(); spectrum(T, T.c, 1300, 300, 460, 90, SPEC['STRONTIUM'], 1.0); T.c.restore(); magnifier(T, 1530 + 40*math.sin(t*1.5), 345, 90)
sh_w4 = kiko_r(_detective, 'DETECTIVE KIKO!', GOLD, sm=1.0, brow=0.9, look=(0.6, -0.4), armF=((-60, -260), 10))
def sh_w5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#1a2a6a', '#3a5a9a', 1000)
    T.shape([(-200, 900), (600, 860), (1300, 900), (2200, 860), (2200, 1400), (-200, 1400)], '#3a6a3a', lw=8)
    e = ease((u - 0.4)/2.2); sun(T, 1250, 360, 180, t, e)
    if e > 0.9: T.flat(rect(-200, -200, 2400, 1500), '#000020', 0.35)
    T.stroke([(520, 840), (820, 560)], lw=26, col='#8a6a4a'); T.shape(rect(760, 520, 140, 70), '#6a6a7a', lw=6)
    pop(c, u, '1868: SOLAR ECLIPSE', 600, 140, 90, GOLD, 0.3); pop(c, u, 'INDIA', 600, 260, 80, '#ffffff', 1.2)
def sh_w6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); sun(T, 300, 300, 140, t)
    spectrum(T, c, 560, 400, 1160, 120, [(0.605, FYEL)], 1.0 if u > 1.0 else 0.0, True, 'SUN', GOLD)
    if u > 1.0: T.stroke([(560 + 0.605*1160, 580), (560 + 0.605*1160, 540)], lw=8, col=FYEL); pop(c, u, 'A NEW YELLOW LINE', 1260, 660, 70, FYEL, 1.2)
    if u > 2.4:
        for i, nm in enumerate(('SODIUM', 'COPPER')): spectrum(T, c, 560, 720 + i*0, 1160, 70, SPEC[nm], 1.0, True, None)
        stamp(c, u, 'NO MATCH!', 3.0, 1500, 220, 90, RED, -0.06)
def sh_w7(T, t, t0): kiko_r(lambda T, t, u: (sun(T, 1520, 380, 120, t), label(T.c, '?', 1520, 380, 140, INK, 0, 1.0)), 'MYSTERY!', GOLD, brow=1.0, sm=-0.3, o=0.7, er=52, look=(0.6, -0.4))(T, t, t0)
def sh_w8(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); sun(T, 560, 520, 220, t)
    label(c, 'HELIOS', 560, 860, 90, ORNG, 0, back((u - 1.4)/0.3, 1.5))
    chip(T, 1360, 520, 'He', 'HELIUM', FYEL, back((u - 0.4)/0.3, 1.4), 300)
    pop(c, u, 'GREEK FOR "SUN"', 1360, 860, 70, '#ffffff', 2.2)
def sh_w9(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    T.stroke([(200, 600), (1720, 600)], lw=12, col='#ffffff')
    for x, yr, col, d in ((360, '1868', GOLD, 0.3), (1560, '1895', MINT, 1.8)):
        T.stroke([(x, 560), (x, 640)], lw=10, col='#ffffff'); pop(c, u, yr, x, 720, 100, col, d)
    sun(T, 360, 400, 80, t); k = ease((u - 1.0)/1.4); T.flat(rect(360, 590, 1200*k, 20), GOLD)
    if u > 2.0:
        T.shape(ellipse_pts(1560, 400, 90, 90, 30), '#4fa0e0', shadow='#2f7ab0', lw=7); T.shape(ellipse_pts(1530, 380, 40, 30, 16), '#6ccf7a', lw=4)
    pop(c, u, 'FOUND ON EARTH: ~30 YEARS LATER!', 960, 140, 70, GOLD, 2.6)
def sh_w10(T, t, t0):
    u = t - t0; c = T.c; party_ = cam(T, 960, 540, 1.0); grad(T, '#ffe9c9', '#ffd8a8', 1080)
    balloon(T, 520, 420, 1.3, t); T.stroke([(760, 400), (1000, 400)], lw=12, col=ORNG); T.shape([(1000, 370), (1040, 400), (1000, 430)], ORNG, lw=5)
    sun(T, 1350, 400, 160, t)
    kiko_at(T, t, 1560, 1130, 0.8, face=-1, look=(-0.6, -0.5), brow=1.0, sm=-0.5, o=0.8, er=54)
    pop(c, u, 'FOUND ON THE SUN FIRST!', 960, 860, 80, '#7a3a1a', 1.2)
def sh_w11(T, t, t0):
    u = t - t0; c = T.c; NIGHT(T, t)
    for i, col in enumerate((FRED, FGRN, FBLU)): firework(T, 300 + i*240, 360 + 40*(i % 2), (u - i*0.4) % 2.6, col, 140, 24)
    T.stroke([(1000, 400), (1200, 400)], lw=12, col=GOLD); T.shape([(1200, 370), (1240, 400), (1200, 430)], GOLD, lw=5)
    for i in range(5): T.glow(1350 + i*110, 260 + (i*73) % 260, 26, ('#ffe0a0', '#a0c8ff', '#ffb0b0', '#ffffff', '#c0ffd0')[i], ((2.0, 0.2), (1.0, 0.8)))
    pop(c, u, 'SAME TRICK', 600, 760, 90, GOLD, 0.4); pop(c, u, 'WHAT STARS ARE MADE OF!', 1500, 760, 66, SKYB, 1.6)

# ---------------------------------------------------------------- 10 recap + poll
sh_e1 = card3('RECAP', [('METALS = COLORS', GOLD, lambda T, a, x, y: (firework(T, x, y - 40, (a % 2.6) - 0.2, FRED, 160, 26), chip(T, x, y + 140, 'Sr', 'STRONTIUM', FRED, 0.6))),
                        ('ELECTRON STAIRS', SKYB, lambda T, a, x, y: (T.c.save(), T.c.translate(*T.xf((x, y))), T.c.scale(0.6, 0.6), T.c.translate(*[-v for v in T.xf((x, y))]), stairs(T, T.c, x - 225, y + 200, [80, 240, 400], FRED, 2.0 - (a % 2.0), a + t0_dummy, 0.0), T.c.restore())),
                        ('INSIDE THE SHELL', ORNG, lambda T, a, x, y: shell(T, x, y, 180, a))], 0.9, DARK)
t0_dummy = 0.0
sh_e2 = card3('RECAP', [('BLUE: HARDEST', FBLU, mini_fw(FBLU, 'ring')),
                        ('LIGHT BEATS SOUND', '#fff6c0', lambda T, a, x, y: (T.stroke([(x - 200, y - 60), (x - 200 + 400*ease(a/0.8 % 1.0), y - 60)], lw=14, col='#fff6c0'), T.stroke([(x - 200, y + 60), (x - 200 + 400*clamp((a % 4.0)/4.0), y + 60)], lw=14, col=ORNG))),
                        ('HELIUM IN THE SUN', PINK, lambda T, a, x, y: (sun(T, x - 60, y, 120, a), balloon(T, x + 150, y - 40, 0.6, a)))], 0.9, DARK)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#3a0a14'); T.flat(rect(960, -100, 1100, 1300), '#0a1450')
    firework(T, 480, 520, (u % 2.8) - 0.2, FRED, 280, 40); firework(T, 1440, 520, ((u + 1.4) % 2.8) - 0.2, FBLU, 280, 40, 'ring')
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 170, 'A: EASY RED', '#c0283a', k1); poll_chip(c, 1440, 170, 'B: TRICKY BLUE', '#2a4ac0', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 3.0)/0.3, 1.6), back((u - 4.4)/0.3, 1.6)); tit(T.c, u, 'YOUR FAVORITE?', 860, 96, GOLD, 1.0)
sh_pick = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#0a1450')), 'BLUE!', SKYB,
                 lambda T, t, u: firework(T, 560, 420, (u % 2.6) - 0.2, FBLU, 280, 40, 'ring'), sm=1.0, brow=0.9, ty=820, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 860, 88, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6  q1 q2 q3 q4 q5 q6  s1 s2 s3 s4 s5 s6 s7 s8 s9  a1 a2 a3 a4 a5 a6 a7 a8 a9  '
              'c1 c2 c3 c4 c5 c6 c7 c8  b1 b2 b3 b4 b5 b6 b7 b8  h1 h2 h3 h4 h5 h6 h7  d1 d2 d3 d4 d5 d6 d7  '
              'w1 w2 w3 w4 w5 w6 w7 w8 w9 w10 w11  e1 e2 poll pick out').split()
NOPUNCH = {'o1', 'o2', 'o5', 'q3', 'q5', 's1', 's2', 's3', 's5', 's6', 's7', 'a1', 'a2', 'a3', 'a5', 'a6', 'a7', 'a8', 'c3', 'c5', 'c6', 'c7',
           'b1', 'b2', 'b4', 'b5', 'b6', 'b7', 'h1', 'h2', 'h3', 'h5', 'h6', 'd1', 'd2', 'd3', 'w2', 'w3', 'w5', 'w6', 'w9', 'w11', 'e1', 'e2', 'poll', 'out'}

def drift(fn, a, z0=1.0, u0=0.0):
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
        for (nm, d, s_, g) in (('o1', 0.0, 'fwump', 0.3), ('o1', 1.0, 'fwump', 0.3), ('o1', 2.0, 'fwump', 0.3), ('o4', 2.2, 'fwump', 0.35),
                               ('s3', 0.3, 'whistle_up', 0.3), ('s6', 1.2, 'fwump', 0.4), ('s9', 0.3, 'fwump', 0.3), ('a4', 0.3, 'boing', 0.3),
                               ('a5', 2.2, 'chime', 0.25), ('a8', 3.8, 'chime4', 0.25), ('b1', 2.2, 'fwump', 0.35), ('b3', 2.4, 'fwump', 0.3),
                               ('h5', 2.0, 'boing', 0.3), ('d2', 0.2, 'fwump', 0.5), ('w6', 3.0, 'fwump', 0.3), ('w9', 2.6, 'chime4', 0.25),
                               ('w10', 1.2, 'chime', 0.25), ('c7', 1.8, 'squeak', 0.25)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'b1': DROPS.append((t0 - 0.3, t0 + 0.5))
        if n == 'w1': DROPS.append((t0 - 0.2, t0 + 0.6))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1300, 400, '#4a1f7a', '#070420')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    firework(T, 1010, 250, 0.75, FRED, 190, 40, 'peony'); firework(T, 1360, 250, 0.8, FGRN, 190, 40, 'peony'); firework(T, 1710, 270, 0.7, FBLU, 190, 40, 'ring')
    chip(T, 1010, 560, 'Sr', 'STRONTIUM', FRED, 0.72); chip(T, 1360, 560, 'Ba', 'BARIUM', FGRN, 0.72); chip(T, 1710, 560, 'Cu', 'COPPER', FBLU, 0.72)
    kiko_at(T, 3.0, 1700, 1420, 1.0, face=-1, er=54, brow=1.0, sm=-0.8, o=0.8, look=(-0.8, -0.5), blink=False, armF=((-60, -270), 10), armB=((60, -270), -10))
    emoji_burst(c, 1180, 900, 100, '?!')
    big_text(c, "IT'S", 420, 230, 180, col='#ffffff', max_w=780); big_text(c, 'METAL?!', 430, 470, 230, col='#ffd43b', max_w=820)
    big_text(c, 'BLUE = HARD', 430, 780, 150, col='#7fe8ff', max_w=820)
