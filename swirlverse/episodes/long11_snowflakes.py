"""LONG11 - How Do Snowflakes Form? Why Every One Has 6 Sides (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-09): DAILY_RUN 'funnel first' -> the Short 'Are No Two Snowflakes REALLY Alike?' (wTO8s5SK_K4) has one of
the flattest retention curves (0.59 still watching at 50%) and 'snowflake' + 'snowflakes' are real search terms that bring us views
(audience.json search_terms28: 7 + 6). December / winter seasonal. Competition check: 'how do snowflakes form' / 'why 6 sides' is
covered by big channels, so our angle is the long-tail 'temperature decides the shape' (sky-thermometer ladder: -2 plates, -5
needles, -15 perfect stars) told as a LADDER ride through the cloud (FORMATS 4d), plus 12-sided + triangle flakes as the late wow.
Research gate: curiosity 4 (snowflake = sky thermometer), relatable 5 (everyone has seen snow, December), visual 5 (growing
crystals, falling ride through temperature layers), certainty 4 (Caltech/Libbrecht + NOAA + Britannica + NSIDC + LoC), freshness 3
(crowded topic, our angle = temperature ladder + 12-sided flakes) = 21/25.
Facts and sources (2+ each unless noted):
- Snow crystals form when water vapour turns directly into ice in clouds, usually around a speck of dust or pollen (Libbrecht /
  Caltech primer; NOAA SciJinks; Met Office; Univ. at Buffalo). Cloud droplets stay liquid below 0 C (supercooled) (Libbrecht
  primer; Penn State METEO 101).
- Six-fold symmetry comes from the hexagonal ice lattice: hydrogen bonds link the bent water molecules into six-rings (Libbrecht
  primer; Scientific American; Smithsonian).
- Corners stick out into more humid air and grow faster -> branches ('growth instability'); the six arms grow in synchrony because
  they travel together through the same conditions (Libbrecht in Physics World; Scientific American; NOAA SciJinks).
- Morphology: ~-2 C (28 F) thin plates; ~-5 C (23 F) columns/needles; ~-15 C (5 F) thin plates and stars, branched stellar
  dendrites when humidity is high; ~-30 C (-22 F) mix of plates and columns; low humidity -> simple shapes, high -> branchy
  (Libbrecht snowcrystals.com morphology + Caltech primer + classification page).
- Ukichiro Nakaya grew the first lab-made snow crystal on a rabbit hair in March 1936 and mapped shapes vs temperature + humidity;
  'letters sent from heaven' (Hokkaido University; Asia Research News; Wikipedia). Not drawn, not quoted verbatim.
- Wilson Bentley, Jericho, Vermont: first photo of a single snowflake on 15 Jan 1885, aged 19; photographed 5,000+ crystals
  (Guinness; Old Farmer's Almanac; Smithsonian Archives). Not drawn.
- About 10^24 (a septillion) snow crystals fall each year (Library of Congress; Britannica).
- Fall speed ~1-6 ft/s (roughly 1-4 mph), average ~1.5 mph, often about an hour to reach the ground (Britannica; Fox Weather).
- Snow is white: countless tiny surfaces scatter all colours (Live Science; NSIDC; Fox Weather).
- One crystal holds ~10^18 water molecules (LoC), Knight estimate ~10^19 (National Geographic) -> 'around a quintillion, maybe ten'.
- Fresh snow is 90-95% trapped air (NSIDC 'why snow matters' + NSIDC FAQ; widely repeated by NOAA outlets).
- 12-sided snowflakes (two crystals joined) and triangular crystals exist; no 4-, 5- or 8-sided ones (Libbrecht unusual-crystals
  page; Science News Explores on triangular snowflakes).
- 1887 Montana reports of 15-inch (38 cm) 'snowflakes': no photo, likely clumps, unofficial (Guinness; NWS Aberdeen; NPR 2023).
  Typical single crystal ~2 mm (NPR / Libbrecht).
Original cast only. No brands, no real people drawn. Family friendly."""
LINES = [
 # 1 cold open
 {"who": "KIKO", "text": "Nova, look! A perfect snowflake just landed on my glove!", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "Beautiful. And here's a secret. Its shape tells you the temperature in the cloud where it grew.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "At minus two degrees, you get flat plates. At minus five, tiny needles. And around minus fifteen, perfect stars like this one.", "gap": 0.3, "ch": 1,
  "cap": "At -2°C you get flat plates. At -5°C, tiny needles. And around -15°C (5°F), perfect stars like this one."},
 {"who": "KIKO", "text": "So a snowflake is a thermometer from the sky?!", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "Exactly. By the end, you'll know how snowflakes form, why they have six sides, and the temperature that makes the perfect one.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "Then let's go up into the cloud!", "gap": 0.8, "ch": 1},
 # 2 where it begins
 {"who": "NOVA", "text": "Every snowflake starts high up in a cloud, on a tiny speck of dust or pollen. Too small to see.", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Up here, cloud droplets can stay liquid, even below freezing. Scientists call them supercooled.", "gap": 0.3, "ch": 2},
 {"who": "KIKO", "text": "Liquid water, colder than ice? That's cheating!", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Then water vapour, the invisible gas in the air, freezes straight onto the speck.", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Gas to ice, in one step. No raindrop needed. Molecule by molecule, a tiny ice crystal is born.", "gap": 0.3, "ch": 2},
 {"who": "KIKO", "text": "So a snowflake isn't frozen rain. It grows out of thin air!", "gap": 0.8, "ch": 2},
 # 3 why six sides
 {"who": "KIKO", "text": "But why does every snowflake have six sides? Why not four, or five?", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Zoom way in. A water molecule is one oxygen and two hydrogens, bent like a boomerang.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "When water freezes, those little boomerangs hold hands, with links called hydrogen bonds.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "And the way they lock together is in rings of six. Like a honeycomb.", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "A beehive made of ice!", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "So the baby crystal starts as a tiny six-sided prism. A hexagon. And every snowflake keeps that shape.", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "Six sides, all the way down to the molecules. Wow.", "gap": 0.8, "ch": 3},
 # 4 arms
 {"who": "KIKO", "text": "But a hexagon is plain. Where do the fancy arms come from?", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "The six corners stick out a little further into the damp air. So they catch more water vapour.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "The corners grow faster, so they turn into arms. And the arms sprout little branches of their own.", "gap": 0.3, "ch": 4},
 {"who": "KIKO", "text": "The pointy bits win the race!", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Scientists call it a growth instability. It's why snowflakes look like tiny frozen trees.", "gap": 0.3, "ch": 4},
 {"who": "KIKO", "text": "But how do all six arms end up matching?", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Because they travel together. All six arms feel the same cold and the same dampness, at the same moment.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "So when the air around the flake changes, all six arms change together.", "gap": 0.8, "ch": 4},
 # 5 temperature ladder
 {"who": "NOVA", "text": "Now the coolest part. The temperature picks the shape. Let's ride a snowflake through the cloud.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Stop one. Just below freezing, about minus two degrees Celsius. Thin, flat, six-sided plates.", "gap": 0.3, "ch": 5,
  "cap": "Stop 1. Just below freezing, about -2°C (28°F). Thin, flat, six-sided PLATES."},
 {"who": "KIKO", "text": "Like tiny ice coins!", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Stop two. About minus five degrees. Now the crystals grow long and thin. Columns and needles.", "gap": 0.3, "ch": 5,
  "cap": "Stop 2. About -5°C (23°F). Now the crystals grow long and thin. Columns and NEEDLES."},
 {"who": "KIKO", "text": "Needles? Snow that looks like hair!", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Just a few degrees, and everything flips. Flat, then long, then flat again.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "But wait. The perfect snowflake is still coming. And so is a snowflake with twelve sides.", "gap": 0.8, "ch": 5},
 # 6 the perfect one
 {"who": "NOVA", "text": "Stop three. Around minus fifteen degrees Celsius. That's five degrees Fahrenheit.", "gap": 0.3, "ch": 6,
  "cap": "Stop 3. Around -15°C. That's 5°F."},
 {"who": "NOVA", "text": "Here the crystals grow flat and wide. And when the air is very damp, the arms branch again, and again.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "That's the classic star snowflake. Scientists call it a stellar dendrite. Dendrite means tree-like.", "gap": 0.3, "ch": 6},
 {"who": "KIKO", "text": "Minus fifteen. That's the magic number!", "gap": 0.3, "ch": 6, "cap": "-15°C. That's the magic number!"},
 {"who": "NOVA", "text": "Dampness matters too. Dry air makes simple shapes. Damp air makes fancy, branchy ones.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "And much colder, around minus thirty, you get a mix of small plates and columns.", "gap": 0.3, "ch": 6,
  "cap": "And much colder, around -30°C (-22°F), you get a mix of small plates and columns."},
 {"who": "KIKO", "text": "So every snowflake is a weather diary!", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "Right. As it falls, it passes through different layers. And each layer adds a new chapter to its arms.", "gap": 0.8, "ch": 6},
 # 7 first photo + first lab flake
 {"who": "NOVA", "text": "Nobody could really see this until eighteen eighty five. A young farmer in Vermont took the first photo of a single snowflake.", "gap": 0.3, "ch": 7,
  "cap": "Nobody could really see this until 1885. A young farmer in Vermont took the first photo of a single snowflake."},
 {"who": "NOVA", "text": "He went on to photograph more than five thousand of them.", "gap": 0.3, "ch": 7, "cap": "He went on to photograph more than 5,000 of them."},
 {"who": "KIKO", "text": "Five thousand! Did his fingers ever warm up?", "gap": 0.3, "ch": 7, "cap": "5,000! Did his fingers ever warm up?"},
 {"who": "NOVA", "text": "Then in nineteen thirty six, a scientist in Japan grew the first snow crystal in a lab. On a single rabbit hair!", "gap": 0.3, "ch": 7,
  "cap": "Then in 1936, a scientist in Japan grew the first snow crystal in a lab. On a single rabbit hair!"},
 {"who": "KIKO", "text": "A rabbit hair?! Is the bunny okay?", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "Just one hair. He mapped which temperature makes which shape. And he called snowflakes letters from the sky.", "gap": 0.8, "ch": 7},
 # 8 white, air, speed
 {"who": "KIKO", "text": "Nova, ice is clear. So why is snow white?", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Because snow has countless tiny ice surfaces. They bounce all the colours of light around. And all colours together look white.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "And fresh snow is mostly air. About ninety to ninety five percent.", "gap": 0.3, "ch": 8,
  "cap": "And fresh snow is mostly AIR. About 90 to 95%."},
 {"who": "KIKO", "text": "So a snowman is mostly air. Rude!", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Snowflakes fall slowly, roughly one to four miles an hour. Often, the trip down takes about an hour.", "gap": 0.3, "ch": 8,
  "cap": "Snowflakes fall slowly, roughly 1 to 4 mph (2 to 6 km/h). Often, the trip down takes about an HOUR."},
 {"who": "KIKO", "text": "An hour-long ride? No wonder they look so relaxed.", "gap": 0.8, "ch": 8},
 # 9 biggest wow
 {"who": "NOVA", "text": "Now the giant numbers. One snowflake holds around a quintillion water molecules. Maybe even ten quintillion.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "A quintillion? In one tiny flake?!", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "And every year, about a septillion snow crystals fall on Earth. That's a trillion trillion.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "A trillion trillion?! Who's counting them all?", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "And not every snowflake has six arms. Sometimes two crystals grow joined together, and you get a twelve-sided snowflake!", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "There are even triangle-shaped crystals. But never four, five, or eight sides.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Twelve sides! Now I really want to catch one!", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "And the biggest snowflakes ever? In eighteen eighty seven, people in Montana reported flakes fifteen inches wide.", "gap": 0.3, "ch": 9,
  "cap": "And the biggest snowflakes ever? In 1887, people in Montana reported flakes 15 inches (38 cm) wide."},
 {"who": "NOVA", "text": "But there's no photo. They were probably lots of crystals clumped together. A single crystal is usually just a few millimetres.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Giant snow clumps. Still the best snowball ever.", "gap": 0.8, "ch": 9},
 # 10 recap + poll
 {"who": "NOVA", "text": "Quick recap. A snowflake starts on a speck of dust, and grows from water vapour, straight into ice.", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Six sides come from the water molecules. Arms grow at the corners. And the temperature picks the shape.", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Minus two, plates. Minus five, needles. Minus fifteen, the perfect star.", "gap": 0.3, "ch": 10,
  "cap": "-2°C, plates. -5°C, needles. -15°C, the perfect star."},
 {"who": "KIKO", "text": "Next time it snows, I'm reading the sky from my glove.", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Your turn. Which would you rather catch? A perfect star snowflake, or a rare twelve-sided one?", "gap": 0.3, "ch": 10},
 {"who": "KIKO", "text": "Twelve-sided! It's like finding a four-leaf clover!", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Tell us in the comments. And to find out if two snowflakes can be twins, watch our next video. A new parallel world, every day.", "gap": 1.8, "ch": 10},
]
CHAPTERS = {1: 'How do snowflakes form?', 2: 'It starts on a speck of dust', 3: 'Why 6 sides? (water molecules)',
            4: 'Where the arms come from', 5: 'Temperature picks the shape: plates + needles', 6: 'The PERFECT snowflake (-15°C / 5°F)',
            7: 'The first snowflake photo + lab snowflake', 8: 'Why snow is white (and mostly air)',
            9: '12-sided snowflakes + giant numbers', 10: 'Recap + your pick'}
META = dict(id='long11_snowflakes', title='How Do Snowflakes Form? Why Every One Has 6 Sides \U0001F300',
    description=("How do snowflakes form, and why does every snowflake have 6 sides? Nova and Kiko ride a snowflake down through a "
                 "cloud and find the temperature that makes the PERFECT one.\n"
                 "A snowflake starts on a speck of dust or pollen high in a cloud, where water vapour turns straight into ice. Water "
                 "molecules lock together in rings of six (a hexagonal ice lattice), so every crystal starts as a tiny hexagon. The "
                 "corners stick out into damper air and grow faster, so they become arms, and all six arms match because they travel "
                 "through the same air at the same time. The temperature picks the shape: about -2°C (28°F) makes thin plates, about "
                 "-5°C (23°F) makes needles and columns, and around -15°C (5°F) with damp air makes the classic star (a stellar "
                 "dendrite). Plus: the first snowflake photo (1885), the first lab-grown snow crystal on a rabbit hair (1936), why "
                 "snow is white and 90-95% air, why flakes take about an hour to fall, a septillion crystals a year, 12-sided "
                 "snowflakes and the 15-inch 'snowflakes' of 1887.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: Caltech / Kenneth Libbrecht (snowcrystals.com, snow crystal primer, unusual crystals); NOAA SciJinks; "
                 "Met Office; Scientific American; Smithsonian; Physics World; Hokkaido University; Guinness World Records; "
                 "Smithsonian Archives; Library of Congress; Britannica; Fox Weather; NSIDC; Live Science; National Geographic; "
                 "Science News Explores; National Weather Service; NPR.\n\n"
                 "#snowflakes #science #winter #snow #swirlverse"),
    tags=['how do snowflakes form', 'why do snowflakes have 6 sides', 'snowflakes', 'snowflake', 'how snowflakes are made',
          'perfect snowflake', 'snowflake temperature', 'snow crystals', 'why is snow white', '12 sided snowflake',
          'winter science', 'science explained', 'swirlverse'])
THINK = (5, 6)
# ===== SHOTS =====
from longkit import *
import random

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'
_rng = random.Random(7)
STARS = [(_rng.uniform(-900, 2900), _rng.uniform(-700, 1800), _rng.uniform(1.5, 4.5), _rng.uniform(0, 6.28)) for _ in range(260)]

def space(T, t, col='#0b0a2a', col2='#1a1450', drift=0.0):
    T.flat(rect(-3000, -3000, 9000, 9000), col)
    T.glow(1500, 300, 500, col2, ((1.6, 0.35), (1.1, 0.35)))
    T.glow(300, 800, 400, '#2a1050', ((1.5, 0.3),))
    for (x, y, r, ph) in STARS:
        a = 0.55 + 0.45*math.sin(t*2.2 + ph)
        T.dot(x - drift*t*(r/3), y, r*(0.7 + 0.3*a), mixc('#5a5a8a', '#ffffff', a))

def earth(T, x, y, r, t=0.0):
    T.glow(x, y, r, '#4fa8ff', ((1.25, 0.18),))
    T.shape(ellipse_pts(x, y, r, r, 40), '#3a8fd8', shadow='#2a6bb0', shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, min(8, r*0.06)))
    sp = t*0.15
    for (dx, dy, rx, ry) in ((-0.35, -0.2, 0.35, 0.25), (0.25, 0.25, 0.3, 0.22), (0.4, -0.45, 0.18, 0.12)):
        ox = ((dx + sp + 1) % 2) - 1
        if abs(ox) > 0.6: continue
        T.shape(ellipse_pts(x + ox*r, y + dy*r, rx*r, ry*r, 20), '#5ccf6a', line=False)
    T.shape(ellipse_pts(x, y - r*0.82, r*0.35, r*0.12, 16), '#ffffff', line=False)

def moon(T, x, y, r):
    T.shape(ellipse_pts(x, y, r, r, 32), '#d9d6e6', shadow='#aaa6bd', shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, min(7, r*0.08)))
    for (dx, dy, rr) in ((-0.3, -0.2, 0.2), (0.3, 0.25, 0.15), (0.1, -0.45, 0.1)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, rr*r, rr*r, 12), '#b9b5cc', line=False)

def sun(T, x, y, r, t=0.0):
    T.glow(x, y, r, '#ffb02e', ((1.5, 0.12), (1.22, 0.22)))
    T.shape(ellipse_pts(x, y, r, r, 60), '#ffd43b', shadow='#ff9f1c', shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    for k in range(5):
        a = k*1.3 + t*0.2
        T.shape(ellipse_pts(x + r*0.5*math.cos(a), y + r*0.45*math.sin(a*1.3), r*0.12, r*0.08, 12), '#ffe680', line=False)

PLANETS = [('MERCURY', 4879, '#b5a99a'), ('VENUS', 12104, '#f2c77a'), ('MARS', 6779, '#e0613a'), ('JUPITER', 139820, '#e0b48a'),
           ('SATURN', 116460, '#f0d890'), ('URANUS', 50724, '#9fe3f0'), ('NEPTUNE', 49244, '#4f7bff')]

def planet(T, x, y, r, col, name=''):
    if name == 'SATURN':
        T.stroke([(x - r*1.8, y + r*0.25), (x + r*1.8, y - r*0.25)], lw=max(3, r*0.22), col='#d9c27a')
    T.shape(ellipse_pts(x, y, r, r, 36), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, min(7, r*0.08)))
    if name in ('JUPITER', 'SATURN'):
        for k in (-0.4, 0.0, 0.35):
            T.stroke([(x - r*0.9*math.cos(math.asin(min(0.99, abs(k)))), y + k*r), (x + r*0.9*math.cos(math.asin(min(0.99, abs(k)))), y + k*r)], lw=max(2, r*0.08), col=mixc(col, '#8a5a3a', 0.4))

def galaxy(T, x, y, r, t, col='#c9a7ff', core='#fff2c8', tilt=1.0, spin=0.15, arms=4):
    T.glow(x, y, r*0.55, col, ((1.6, 0.10), (1.2, 0.16)), sy=tilt)
    for arm in range(arms):
        pts = []
        for i in range(40):
            v = i/39; a = arm*2*math.pi/arms + v*3.6 + t*spin
            pts.append((x + r*v*math.cos(a), y + r*v*math.sin(a)*tilt))
        T.stroke(pts, lw=max(2, r*0.09), col=col, alpha=0.85)
    T.glow(x, y, r*0.18, core, ((1.6, 0.4), (1.0, 0.9)), sy=tilt)

def probe(T, x, y, s=1.0, t=0.0):
    T.stroke([(x, y), (x + 140*s, y - 40*s)], lw=6*s)
    T.stroke([(x - 30*s, y + 20*s), (x - 170*s, y + 90*s)], lw=6*s)
    T.shape(rect(x - 50*s, y - 30*s, 100*s, 60*s), '#c9d2de', lw=6)
    T.shape(ellipse_pts(x, y - 80*s, 110*s, 40*s, 30), '#ffffff', shadow='#c9d2de', shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.stroke([(x, y - 80*s), (x, y - 150*s)], lw=6*s)
    if (t*2) % 1 < 0.3: T.glow(x, y - 150*s, 14*s, '#ff4f4f', ((1.5, 0.5), (1.0, 1.0)))

def stat_bg(T, t, u, col='#1f2a4a', grid='#2c3a63'):
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, col, grid)

def space_cam(T, t, u, z0=1.0, dz=0.012):
    cam(T, 960, 540, z0 + dz*u)

# ---------------- generic reaction shots
def kiko_r(prop=None, txt=None, col=PINK, par=False, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.8, sm=0.6, er=46, look=(-0.6, -0.3), armF=((-120, -200), 20)); P.update(kw)
        sh_kcu(T, t, t0, par=par, extra=P)
        if prop: prop(T, t, u)
        if txt: kin(T.c, t, txt, t0 + 0.4, 1500, 170, 76, col, 0.04)
    return f

def nova_r(prop=None, txt=None, col=GOLD, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.7, sm=0.6, armF=((-150, -140), 40), look=(0.8, -0.2)); P.update(kw)
        sh_ncu(T, t, t0, extra=P)
        if prop: prop(T, t, u)
        if txt: kin(T.c, t, txt, t0 + 0.5, 1300, 220, 90, col, -0.04)
    return f

def two_r(extra=None, kp=None, np_=None, par=False):
    def f(T, t, t0):
        sh_twoshot(T, t, t0, par=par, kp=kp or dict(brow=0.7, sm=0.5, er=46), np_=np_ or dict(brow=0.7, sm=0.6, armF=((-200, -150), 30)), extra_draw=extra)
    return f

def window_prop(draw):
    """a round 'space screen' on the wall of the room (top centre) showing a space picture"""
    def prop(T, t, u):
        cx, cy, R = 960, 300, 210
        T.shape(ellipse_pts(cx, cy, R + 22, R + 22, 48), '#ffffff', lw=8)
        c = T.c; pts = ellipse_pts(cx, cy, R, R, 48)
        c.save(); T._path(T.X(pts)); c.clip()
        T.flat(rect(cx - R - 10, cy - R - 10, 2*R + 20, 2*R + 20), '#0b0a2a')
        for (x, y, r, ph) in STARS[:60]:
            T.dot(cx - R + (x % (2*R)), cy - R + (y % (2*R)), r*0.8, '#ffffff')
        draw(T, t, u, cx, cy, R)
        c.restore(); T.shape(pts, None, lw=8)
    return prop


# ================= LONG08 props
ORNG = '#ff8a3d'; RED = '#ff2d55'; COBALT = '#2f5bff'

def star(T, x, y, r, t=0.0, col='#ffd43b', edge='#ff9f1c'):
    T.glow(x, y, r, col, ((1.6, 0.12), (1.25, 0.22)))
    T.shape(ellipse_pts(x, y, r, r, 48), col, shadow=edge, shade_dir=(1, 0.3), shade_w=0.2, lw=max(3, min(8, r*0.06)))

def gas_planet(T, x, y, r, col, band, sx=1.0, t=0.0, lw=None):
    T.shape(ellipse_pts(x, y, r*sx, r, 48), col, shadow=mixc(col, '#000000', 0.3), shade_dir=(1, 0.3), shade_w=0.28, lw=lw or max(3, min(8, r*0.06)))
    for k in (-0.45, -0.1, 0.3):
        w = r*sx*math.sqrt(max(0.0, 1 - k*k))*0.92
        T.stroke([(x - w, y + k*r), (x + w, y + k*r + 4*math.sin(t + k*5))], lw=max(2, r*0.08), col=band, alpha=0.7)

def glass_rain(T, x0, y0, w, h, t, n=40, col='#bff4ff'):
    _r = random.Random(41)
    for i in range(n):
        px = _r.uniform(0, w); py = _r.uniform(0, h); sp = _r.uniform(500, 900)
        x = x0 + ((px + t*sp) % w); y = y0 + ((py + t*sp*0.18) % h)
        T.shape([(x, y), (x + 34, y + 5), (x + 26, y + 13), (x - 4, y + 9)], col, lw=3)

def iron_drops(T, x0, y0, w, h, t, n=30):
    _r = random.Random(43)
    for i in range(n):
        px = _r.uniform(0, w); py = _r.uniform(0, h); sp = _r.uniform(240, 420)
        x = x0 + px + 30*((py + t*sp) % h)/h; y = y0 + ((py + t*sp) % h)
        T.shape(ellipse_pts(x, y, 9, 15, 12), '#ff7a1a', shadow='#c24a00', shade_dir=(1, 0.3), shade_w=0.3, lw=3)
        T.glow(x, y, 8, '#ffb25a', ((1.8, 0.25),))

def lava_planet(T, x, y, r, t):
    T.glow(x, y, r, '#ff5a1f', ((1.3, 0.2),))
    T.shape(ellipse_pts(x, y, r, r, 48), '#3a1a14', shadow='#1e0c08', shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, min(8, r*0.06)))
    _r = random.Random(7)
    for i in range(9):
        a = _r.uniform(0, 6.28); rr = _r.uniform(0.1, 0.75)
        pts = [(x + r*rr*math.cos(a) + j*r*0.08*math.cos(a + 1.4 + j), y + r*rr*math.sin(a) + j*r*0.08*math.sin(a + 1.4 + j)) for j in range(5)]
        T.stroke(pts, lw=max(2, r*0.05), col=mixc('#ff7a1a', '#ffd43b', 0.5 + 0.5*math.sin(t*3 + i)))

def dark_planet(T, x, y, r, t, glow=0.5):
    T.glow(x, y, r, '#ff3a2a', ((1.25, 0.10*glow + 0.05*glow*math.sin(t*2)),))
    T.shape(ellipse_pts(x, y, r, r, 48), '#0d0b10', shadow='#000000', shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, min(8, r*0.06)))
    T.shape(ellipse_pts(x - r*0.35, y - r*0.35, r*0.25, r*0.12, 16), '#2a1418', line=False)

def pulsar(T, x, y, r, t, beam=900):
    a = t*2.6
    for s in (0, math.pi):
        b = a + s
        T.shape([(x, y), (x + beam*math.cos(b - 0.07), y + beam*math.sin(b - 0.07)), (x + beam*math.cos(b + 0.07), y + beam*math.sin(b + 0.07))], '#bfe9ff', lw=0, alpha=0.35, line=False)
    T.glow(x, y, r, '#9fd8ff', ((2.2, 0.2), (1.4, 0.4)))
    T.shape(ellipse_pts(x, y, r, r, 24), '#e8f8ff', lw=5)

def rings(T, x, y, R, t, n=9, tilt=0.32):
    cols = ['#f0d890', '#e7b46a', '#d98f5a', '#f4e2b0', '#c97a4a']
    for i in range(n, 0, -1):
        rr = R*i/n
        T.stroke(ellipse_pts(x, y, rr, rr*tilt, 72) + [ellipse_pts(x, y, rr, rr*tilt, 72)[0]], lw=max(3, R/n*0.55), col=cols[i % 5], alpha=0.75)

def egg_planet(T, x, y, r, t, stretch=1.45):
    T.shape(ellipse_pts(x, y, r*stretch, r, 48), '#3a3550', shadow='#24203a', shade_dir=(1, 0.3), shade_w=0.3, lw=max(3, min(8, r*0.06)))
    for k in (-0.4, 0.0, 0.4):
        w = r*stretch*math.sqrt(max(0.0, 1 - k*k))*0.9
        T.stroke([(x - w, y + k*r), (x + w, y + k*r)], lw=max(2, r*0.07), col='#5a5078', alpha=0.8)

def dip_graph(T, c, x0, y0, w, h, k, col=MINT):
    T.shape(rect(x0, y0, w, h), '#14203a', lw=6)
    pts = []
    for i in range(61):
        v = i/60; xx = x0 + 20 + (w - 40)*v
        d = 0.35*h if 0.42 < v < 0.58 else 0.0
        if v > k: break
        pts.append((xx, y0 + 0.3*h + d))
    if len(pts) > 1: T.stroke(pts, lw=8, col=col)

def stamp(c, txt, x, y, k, col=RED, rot=-0.15, size=110):
    label(c, txt, x, y, size, col, rot, back(k, 1.8))


# ================= LONG09 props
ICE = '#bfefff'; NEPB = '#3f6bff'; URAC = '#9fe3f0'; VENY = '#f2c77a'; MARSR = '#e0613a'; JUPC = '#e0b48a'; SATC = '#f0d890'

def mercury_p(T, x, y, r, t=0.0):
    T.shape(ellipse_pts(x, y, r, r, 48), '#b5a99a', shadow='#8a7f72', shade_dir=(1, 0.3), shade_w=0.28, lw=max(3, min(8, r*0.06)))
    for (dx, dy, rr) in ((-0.35, -0.25, 0.18), (0.3, 0.2, 0.14), (0.05, -0.5, 0.09), (-0.2, 0.45, 0.12), (0.45, -0.3, 0.08)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, rr*r, rr*r, 14), '#9a8e80', line=False)

def venus_p(T, x, y, r, t=0.0):
    T.glow(x, y, r, '#ffe0a0', ((1.25, 0.2),))
    T.shape(ellipse_pts(x, y, r, r, 48), VENY, shadow='#d9a24f', shade_dir=(1, 0.3), shade_w=0.28, lw=max(3, min(8, r*0.06)))
    for k in (-0.5, -0.15, 0.2, 0.5):
        w = r*math.sqrt(max(0.0, 1 - k*k))*0.85
        T.stroke([(x - w, y + k*r + 6*math.sin(t + k*4)), (x + w, y + k*r)], lw=max(2, r*0.07), col='#ffe2a8', alpha=0.8)

def mars_p(T, x, y, r, t=0.0, dust=0.0):
    T.shape(ellipse_pts(x, y, r, r, 48), MARSR, shadow='#b0432a', shade_dir=(1, 0.3), shade_w=0.28, lw=max(3, min(8, r*0.06)))
    for (dx, dy, rx, ry) in ((-0.3, 0.1, 0.3, 0.12), (0.25, -0.2, 0.22, 0.1), (0.1, 0.4, 0.25, 0.08)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, rx*r, ry*r, 16), '#b84a2c', line=False)
    T.shape(ellipse_pts(x, y - r*0.86, r*0.3, r*0.1, 16), '#ffffff', line=False)
    if dust > 0:
        T.shape(ellipse_pts(x, y, r*1.06, r*1.06, 48), '#e8a060', lw=0, alpha=0.75*dust, line=False)

def jupiter_p(T, x, y, r, t=0.0, spot=True):
    T.shape(ellipse_pts(x, y, r, r*0.94, 56), JUPC, shadow='#b8875a', shade_dir=(1, 0.3), shade_w=0.26, lw=max(3, min(8, r*0.05)))
    for k, col in ((-0.6, '#c99a6a'), (-0.3, '#f4e0c0'), (-0.05, '#b97a4a'), (0.25, '#f4e0c0'), (0.5, '#c99a6a')):
        w = r*math.sqrt(max(0.0, 1 - k*k))*0.92
        T.stroke([(x - w, y + k*r), (x - w*0.3, y + k*r + 5*math.sin(t + k*3)), (x + w, y + k*r)], lw=max(2, r*0.1), col=col, alpha=0.85)
    if spot:
        T.shape(ellipse_pts(x + r*0.3, y + r*0.36, r*0.2, r*0.12, 24), '#d9543a', shadow='#a83a2a', shade_dir=(1, 0.3), shade_w=0.3, lw=max(2, r*0.025))

def saturn_p(T, x, y, r, t=0.0):
    pts = ellipse_pts(x, y, r*2.1, r*0.5, 64)
    T.stroke(pts[32:] + [pts[0]], lw=max(3, r*0.16), col='#d9c27a')
    T.shape(ellipse_pts(x, y, r, r*0.92, 56), SATC, shadow='#c9a85a', shade_dir=(1, 0.3), shade_w=0.26, lw=max(3, min(8, r*0.05)))
    for k in (-0.4, 0.0, 0.35):
        w = r*math.sqrt(max(0.0, 1 - k*k))*0.9
        T.stroke([(x - w, y + k*r), (x + w, y + k*r)], lw=max(2, r*0.07), col='#e0bf70', alpha=0.8)
    T.stroke(pts[:33], lw=max(3, r*0.16), col='#d9c27a')

def uranus_p(T, x, y, r, t=0.0):
    T.stroke([(x - 0.12*r, y - 1.9*r), (x + 0.12*r, y + 1.9*r)], lw=max(2, r*0.06), col='#cfeff5', alpha=0.8)
    T.shape(ellipse_pts(x, y, r, r, 48), URAC, shadow='#6fc0d0', shade_dir=(1, 0.3), shade_w=0.26, lw=max(3, min(8, r*0.06)))
    T.stroke([(x - r*1.35, y), (x + r*1.35, y)], lw=max(2, r*0.04), col='#ffffff', alpha=0.9)
    T.dot(x - r*0.95, y, max(3, r*0.08), '#ffffff')

def neptune_p(T, x, y, r, t=0.0):
    T.glow(x, y, r, '#4f7bff', ((1.25, 0.2),))
    T.shape(ellipse_pts(x, y, r, r, 48), NEPB, shadow='#2a3fb0', shade_dir=(1, 0.3), shade_w=0.28, lw=max(3, min(8, r*0.06)))
    for k in (-0.4, 0.15, 0.5):
        w = r*math.sqrt(max(0.0, 1 - k*k))*0.85
        T.stroke([(x - w, y + k*r), (x + w, y + k*r + 5*math.sin(t*2 + k))], lw=max(2, r*0.05), col='#7f9fff', alpha=0.8)
    T.shape(ellipse_pts(x - r*0.25, y - r*0.15, r*0.18, r*0.1, 18), '#1f2a80', line=False)
    T.shape(ellipse_pts(x - r*0.1, y - r*0.3, r*0.14, r*0.04, 12), '#ffffff', line=False)

PDRAW = dict(MERCURY=mercury_p, VENUS=venus_p, EARTH=earth, MARS=mars_p, JUPITER=jupiter_p, SATURN=saturn_p, URANUS=uranus_p, NEPTUNE=neptune_p)
PCOL = dict(MERCURY='#b5a99a', VENUS=VENY, EARTH=MINT, MARS=MARSR, JUPITER=JUPC, SATURN=SATC, URANUS=URAC, NEPTUNE='#7f9fff')

def diamond(T, x, y, s, col='#e8fbff'):
    T.shape([(x, y - 22*s), (x + 18*s, y - 6*s), (x, y + 24*s), (x - 18*s, y - 6*s)], col, shadow='#8fd8ff', shade_dir=(1, 0.2), shade_w=0.35, lw=max(2, 4*s))
    T.stroke([(x - 18*s, y - 6*s), (x + 18*s, y - 6*s)], lw=max(1.5, 3*s), col='#8fd8ff')

def diamond_rain(T, x0, y0, w, h, t, n=24, s=1.0, sp=120):
    _r = random.Random(77)
    for i in range(n):
        px = _r.uniform(0, w); py = _r.uniform(0, h); v = _r.uniform(0.6, 1.2)
        y = y0 + ((py + t*sp*v) % h)
        diamond(T, x0 + px + 6*math.sin(t*2 + i), y, s*_r.uniform(0.6, 1.1))
        if (t*3 + i) % 2 < 0.25: T.glow(x0 + px, y, 10*s, '#ffffff', ((2.0, 0.35),))

def snow(T, x0, y0, w, h, t, n=50, col='#ffffff', sp=90, fade=None):
    _r = random.Random(23)
    for i in range(n):
        px = _r.uniform(0, w); py = _r.uniform(0, h)
        yy = (py + t*sp*_r.uniform(0.7, 1.3)) % h
        if fade and yy > fade*h: continue
        T.dot(x0 + px + 14*math.sin(t*1.5 + i), y0 + yy, _r.uniform(5, 10), col)

def wind_streaks(T, t, n=26, col='#ffffff', sp=1800, y0=0, h=1080, alpha=0.6, lw=6):
    _r = random.Random(5)
    for i in range(n):
        y = y0 + _r.uniform(0, h); L_ = _r.uniform(120, 380); px = _r.uniform(0, 2400)
        x = -300 + ((px + t*sp*_r.uniform(0.8, 1.2)) % 2600)
        T.stroke([(x, y), (x + L_*0.5, y - 6), (x + L_, y)], lw=lw, col=col, alpha=alpha)

def dust(T, t, n=60, a=0.6, col='#e8a060'):
    _r = random.Random(9)
    for i in range(n):
        x = (_r.uniform(0, 2200) + t*_r.uniform(150, 400)) % 2200 - 140; y = _r.uniform(100, 1000) + 20*math.sin(t + i)
        T.shape(ellipse_pts(x, y, _r.uniform(30, 90), _r.uniform(14, 30), 14), col, lw=0, alpha=a*_r.uniform(0.3, 0.8), line=False)

def thermo(T, c, x, y, frac, col, txt, k=1.0):
    T.shape(rect(x - 34, y - 420, 68, 420), '#ffffff', lw=7)
    T.shape(ellipse_pts(x, y + 20, 62, 62, 30), col, lw=7)
    hh = 400*clamp(frac)
    T.flat(rect(x - 20, y - hh, 40, hh + 10), col)
    for i in range(1, 6): T.stroke([(x + 34, y - i*70), (x + 58, y - i*70)], lw=5)
    label(c, txt, x, y - 460, 76, col, 0, back(k, 1.5))

def ground_scene(T, t, top, bot, gnd, gnd2, stars=False, sunr=0, sunx=1600, suny=200, hills=True):
    for i in range(6):
        T.flat(rect(-2000, -2000 + (i > 0)*(2000 + i*150), 6000, (2000 + 150) if i == 0 else 152), mixc(top, bot, i/5))
    T.flat(rect(-2000, 900, 6000, 300), bot)
    if stars:
        for (x, y, r, ph) in STARS[:90]: T.dot(x % 1920, y % 640, r*0.7, '#ffffff')
    if sunr: sun(T, sunx, suny, sunr, t)
    if hills:
        T.shape([(-400, FLOOR + 10), (200, FLOOR - 140), (700, FLOOR - 20), (1200, FLOOR - 170), (1800, FLOOR - 40), (2400, FLOOR + 10), (2400, 1400), (-400, 1400)], gnd2, lw=7)
    T.shape(rect(-2000, FLOOR, 6000, 1200), gnd, lw=8)
    _r = random.Random(3)
    for i in range(10):
        T.shape(ellipse_pts(_r.uniform(-100, 2000), FLOOR + _r.uniform(60, 220), _r.uniform(30, 70), _r.uniform(10, 20), 14), gnd2, line=False)

SURF = dict(MERCURY=('#000008', '#1a1a2a', '#9a8e80', '#7a6f62', True, 230),
            NIGHTM=('#000008', '#0a0a1a', '#5a5560', '#45404a', True, 0),
            VENUS=('#e0a040', '#ffd890', '#c27a3a', '#a0602a', False, 0),
            MARS=('#d89a70', '#f0c8a0', '#c8623a', '#a84a2a', False, 50),
            MARSDUST=('#a05a30', '#c88050', '#b0562e', '#8a3f22', False, 0),
            URANUS=('#6fc0d0', '#cff4f8', '#a8e0ea', '#86c8d6', False, 0),
            NEPTUNE=('#1a2a90', '#4f7bff', '#3a5ad8', '#2a44b0', False, 0))

def surf(T, t, key, **kw):
    a = SURF[key]
    ground_scene(T, t, a[0], a[1], a[2], a[3], stars=a[4], sunr=a[5], **kw)

def suit_kiko(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.7, sm=0.5, er=46); P.update(kw)
    draw_kiko(T, kiko_talk(t, P))
    hx, hy = x, y - 520*s
    T.shape(ellipse_pts(hx, hy, 200*s, 195*s, 40), '#dff6ff', lw=max(3, 6*s), alpha=0.22)
    T.stroke(ellipse_pts(hx - 60*s, hy - 70*s, 80*s, 70*s, 12, math.pi*1.1, math.pi*1.45), lw=max(3, 10*s), col='#ffffff', alpha=0.8)

def go_planet(name, num, sub=None, subcol=GOLD, r=280):
    def f(T, t, t0):
        u = t - t0; c = T.c
        z = 1.0 + 0.9*math.exp(-0.7*u)
        cam(T, 960, 560, z); space(T, t, drift=20)
        PDRAW[name](T, 960, 650, r*0.9, t)
        if num: label(c, f'FORECAST #{num}', W/2, 175, 64, '#ffffff', 0, back((u - 0.1)/0.3, 1.5), FONT, 9)
        label(c, name, W/2, 285, 120, PCOL[name], 0, back((u - 0.3)/0.3, 1.5))
        if sub and u > 1.8: kin(c, t, sub, t0 + 1.8, W/2, 850, 78, subcol, -0.02)
    return f

def board_big(big, sub, col=GOLD, draw=None, sub2=None, bg=('#1f2a4a', '#2c3a63')):
    def f(T, t, t0):
        u = t - t0; c = T.c
        stat_bg(T, t, u, *bg)
        if draw: draw(T, t, u)
        label(c, big, W/2, 470, 190, col, 0, back((u - 0.3)/0.3, 1.6))
        label(c, sub, W/2, 640, 70, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))
        if sub2 and u > 1.8: kin(c, t, sub2, t0 + 1.8, W/2, 160, 70, PINK, 0.02)
    return f

def speed_bars(items, title, stampt=None, stampc=RED, sound=False):
    def f(T, t, t0):
        u = t - t0; c = T.c
        stat_bg(T, t, u)
        label(c, title, W/2, 110, 84, GOLD, 0, back((u - 0.1)/0.3, 1.5))
        x0, y0, mx = 520, 260, 1250
        for i, (name, v, col, txt) in enumerate(items):
            k = ease((u - 0.3 - i*0.7)/0.8)
            y = y0 + i*170
            label(c, name, 260, y + 70, 54, '#ffffff', 0, clamp(k*4), FONT, 9)
            if k > 0.02: T.shape(rect(x0, y + 20, max(10, mx*v/2200*k), 100), col, lw=6)
            if k > 0.6: label(c, txt, min(x0 + mx*v/2200*k + 160, 1800), y + 92, 50, col, 0, back((k - 0.6)/0.4, 1.5), FONT, 9)
        if sound:
            xs = x0 + mx*1235/2200
            T.stroke([(xs, 230), (xs, 260 + len(items)*170)], lw=6, col=RED)
            label(c, 'SPEED OF SOUND', xs, 230 + len(items)*170 + 50, 44, RED, 0, back((u - 1.6)/0.3, 1.5), FONT, 9)
        if stampt and u > 2.6: stamp(c, stampt, 1500, 880, (u - 2.6)/0.3, stampc, -0.12, 120)
    return f

JET = ('JET PLANE', 900, '#c9d2de', '900 km/h')
SATB = ('SATURN', 1800, SATC, '1,800 km/h')
NEPBAR = ('NEPTUNE', 2100, '#7f9fff', '2,000+ km/h')

def win(name, extra=None):
    def prop(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: (PDRAW[name](T, cx, cy + 10, R*0.55, t), extra and extra(T, t, u, cx, cy, R)))(T, t, u)
    return prop

def jet_plane(T, x, y, s, t):
    T.shape([(x - 150*s, y), (x + 150*s, y - 10*s), (x + 170*s, y + 8*s), (x - 150*s, y + 26*s)], '#ffffff', shadow='#c9d2de', shade_dir=(0, 1), shade_w=0.3, lw=6)
    T.shape([(x - 20*s, y + 4*s), (x - 80*s, y + 90*s), (x - 40*s, y + 90*s), (x + 40*s, y + 8*s)], '#c9d2de', lw=5)
    T.shape([(x - 140*s, y + 4*s), (x - 170*s, y - 60*s), (x - 130*s, y - 60*s), (x - 100*s, y + 2*s)], '#4fd8ff', lw=5)



# ================= LONG10 props (backwards Earth)
SAND = '#f0c56a'; SAND2 = '#d9a24a'; GRASS = '#5ccf6a'; GRASS2 = '#3fa84f'; OCEAN = '#2f7fd0'; WARM = '#ff5a3a'; COLD = '#4fd8ff'
CYAN = '#2fd0a0'

def globe(T, x, y, r, t, spin=1.0, green=0.0, arrow_k=1.0, dirlabel=True):
    """stylised Earth; continents slide with spin (+1 = east, -1 = west); green 0..1 turns the 'desert' blob green"""
    c = T.c
    T.glow(x, y, r, '#4fa8ff', ((1.22, 0.18),))
    T.shape(ellipse_pts(x, y, r, r, 48), OCEAN, shadow='#2a5fa8', shade_dir=(1, 0.3), shade_w=0.25, lw=max(3, min(8, r*0.05)))
    c.save(); T._path(T.X(ellipse_pts(x, y, r*0.99, r*0.99, 48))); c.clip()
    sp = spin*t*0.12
    for (dx, dy, rx, ry, col) in ((-0.35, -0.15, 0.34, 0.26, None), (0.3, 0.3, 0.26, 0.24, '#5ccf6a'), (0.45, -0.42, 0.2, 0.12, '#5ccf6a'),
                                  (-0.6, 0.45, 0.16, 0.12, '#5ccf6a')):
        ox = ((dx + sp + 1.5) % 3) - 1.5
        if col is None: col = mixc(SAND, GRASS, green)
        T.shape(ellipse_pts(x + ox*r, y + dy*r, rx*r, ry*r, 22), col, lw=max(2, r*0.02))
    T.shape(ellipse_pts(x, y - r*0.9, r*0.42, r*0.14, 18), '#ffffff', line=False)
    c.restore()
    T.shape(ellipse_pts(x, y, r, r, 48), None, lw=max(3, min(8, r*0.05)))
    if arrow_k > 0:
        a0, a1 = 0.35, 2.8
        pts = [(x + r*1.18*math.cos(a), y - r*0.28 + r*0.32*math.sin(a)) for a in [a0 + (a1 - a0)*i/30 for i in range(31)]]
        if spin > 0: pts = pts[::-1]
        col = MINT if spin > 0 else PINK
        n = max(2, int(len(pts)*clamp(arrow_k)))
        T.stroke(pts[:n], lw=max(5, r*0.05), col=col)
        if arrow_k >= 1:
            (xa, ya), (xb, yb) = pts[-2], pts[-1]; ang = math.atan2(yb - ya, xb - xa); s = max(18, r*0.13)
            T.shape([(xb + s*math.cos(ang), yb + s*math.sin(ang)), (xb + s*0.8*math.cos(ang + 2.3), yb + s*0.8*math.sin(ang + 2.3)),
                     (xb + s*0.8*math.cos(ang - 2.3), yb + s*0.8*math.sin(ang - 2.3))], col, lw=4)
        if dirlabel:
            label(c, 'EAST' if spin > 0 else 'WEST', x + (r*1.25 if spin > 0 else -r*1.25), y + r*0.25, max(34, r*0.18), col, 0, clamp(arrow_k), FONT, 8)

def horizon(T, t, sun_side=-1, k=1.0, night=0.0):
    """sunrise scene: W on the left, E on the right; sun climbs on sun_side (-1 west/left, +1 east/right)"""
    top = mixc('#ff9f6a', '#1a1450', night); bot = mixc('#ffd8a0', '#3a2a6a', night)
    ground_scene(T, t, top, bot, '#5aa84f', '#4a9040', hills=True)
    sx = 960 + sun_side*620; sy = FLOOR + 120 - 520*ease(k)
    T.c.save(); T._path(T.X(rect(-2000, -2000, 6000, 2000 + FLOOR))); T.c.clip(); sun(T, sx, sy, 130, t); T.c.restore()
    T.shape(rect(-2000, FLOOR, 6000, 1200), '#5aa84f', lw=8)
    label(T.c, 'W', 140, 980, 90, '#ffffff', 0, 1.0); label(T.c, 'E', 1780, 980, 90, '#ffffff', 0, 1.0)

def sahara(T, t, g=0.0, camel=True):
    top = mixc('#ffb35a', '#7fc8ff', g); bot = mixc('#ffe2a0', '#d8f2ff', g)
    for i in range(6):
        T.flat(rect(-2000, -2000 + (i > 0)*(2000 + i*150), 6000, (2000 + 150) if i == 0 else 152), mixc(top, bot, i/5))
    sun(T, 1600, 200, 110 - 20*g, t)
    for i, (x0, h, w) in enumerate(((-300, 170, 900), (500, 230, 1000), (1300, 160, 900))):
        col = mixc(SAND2 if i % 2 else SAND, GRASS2 if i % 2 else GRASS, g)
        pts = [(x0 + w*v, FLOOR + 40 - h*math.sin(math.pi*v)) for v in [j/24 for j in range(25)]] + [(x0 + w, 1400), (x0, 1400)]
        T.shape(pts, col, lw=7)
    T.shape(rect(-2000, FLOOR + 30, 6000, 1200), mixc(SAND, GRASS, g), lw=8)
    if g > 0.3:
        _r = random.Random(12)
        for i in range(22):
            x = _r.uniform(-50, 1950); y = FLOOR + _r.uniform(50, 230); s = _r.uniform(0.7, 1.3)*clamp((g - 0.3)/0.5)
            for j in (-1, 0, 1): T.stroke([(x + j*8*s, y), (x + j*16*s, y - 36*s)], lw=4, col=GRASS2)
        for (x, y, s) in ((260, FLOOR + 20, 1.0), (1700, FLOOR + 10, 0.8)):
            k = clamp((g - 0.5)/0.4)
            if k > 0:
                T.stroke([(x, y), (x + 8, y - 200*s*k)], lw=18*s, col='#8a5a3a')
                T.shape(ellipse_pts(x + 8, y - 230*s*k, 110*s*k + 1, 70*s*k + 1, 20), GRASS2, lw=5)
    if camel: camel_d(T, 760, FLOOR + 120, 0.9, t)

def camel_d(T, x, y, s, t):
    col = '#c98a4a'; dk = '#a86a30'
    for dx in (-90, -50, 60, 100):
        T.stroke([(x + dx*s, y - 120*s), (x + dx*s + 6*math.sin(t*3 + dx), y)], lw=16*s, col=dk)
    T.shape(ellipse_pts(x, y - 170*s, 150*s, 70*s, 30), col, lw=6)
    T.shape(ellipse_pts(x - 30*s, y - 240*s, 60*s, 50*s, 20), col, lw=6)
    T.shape(ellipse_pts(x + 50*s, y - 240*s, 50*s, 45*s, 20), col, lw=6)
    T.stroke([(x + 140*s, y - 190*s), (x + 190*s, y - 300*s)], lw=34*s, col=col)
    T.shape(ellipse_pts(x + 210*s, y - 310*s, 45*s, 28*s, 16), col, lw=6)
    T.dot(x + 222*s, y - 318*s, 6*s, '#1a1a1a')

def hurricane(T, x, y, R, t, d=1.0, col='#ffffff'):
    """spiral storm; d=+1 counterclockwise (screen), -1 clockwise"""
    T.glow(x, y, R, '#dff4ff', ((1.1, 0.25),))
    for arm in range(3):
        pts = []
        for i in range(40):
            v = i/39; a = arm*2.09 + d*(-v*4.2) + d*t*1.6
            rr = R*(0.12 + 0.88*v)
            pts.append((x + rr*math.cos(a), y + rr*math.sin(a)))
        T.stroke(pts, lw=max(6, R*0.12*(1.0)), col=col, alpha=0.9)
    T.shape(ellipse_pts(x, y, R*0.1, R*0.1, 16), '#2a5fa8', lw=4)

def rot_arrow(T, x, y, R, d, col, t=0.0):
    a0 = t*0.5
    pts = [(x + R*math.cos(a0 - d*a), y + R*math.sin(a0 - d*a)) for a in [i*0.16 for i in range(30)]]
    T.stroke(pts, lw=10, col=col)
    (xa, ya), (xb, yb) = pts[-2], pts[-1]; ang = math.atan2(yb - ya, xb - xa)
    T.shape([(xb + 30*math.cos(ang), yb + 30*math.sin(ang)), (xb + 24*math.cos(ang + 2.3), yb + 24*math.sin(ang + 2.3)), (xb + 24*math.cos(ang - 2.3), yb + 24*math.sin(ang - 2.3))], col, lw=4)

def flowline(T, pts, k, col, lw=16, t=0.0):
    """animated current: drawn up to k, with moving dashes"""
    n = max(2, int(len(pts)*clamp(k)))
    T.stroke(pts[:n], lw=lw, col=col, alpha=0.85)
    for j in range(0, n - 1, 6):
        i = (j + int(t*12)) % max(1, n - 1)
        T.dot(pts[i][0], pts[i][1], lw*0.45, '#ffffff')

def ocean_map(T, t, u, mode='ours'):
    """abstract map: two oceans with land blobs; mode ours = warm belt up the Atlantic, back = belt in the Pacific"""
    c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u)
    T.flat(rect(-3000, -3000, 9000, 9000), '#1f6fc0')
    for (x, y, rx, ry) in ((330, 330, 150, 220), (420, 800, 120, 200), (1060, 300, 160, 170), (1050, 700, 140, 220), (1550, 330, 240, 190), (1640, 800, 120, 90)):
        T.shape(ellipse_pts(x, y, rx, ry, 26), '#7cc46a', shadow='#5aa84f', shade_dir=(1, 0.3), shade_w=0.25, lw=6)
    label(c, 'PACIFIC', 140, 560, 44, '#bfe4ff', -1.57, 1.0, FONT, 8)
    label(c, 'ATLANTIC', 740, 560, 52, '#bfe4ff', 0, 1.0, FONT, 8)
    label(c, 'EUROPE', 1060, 230, 44, '#ffffff', 0, 1.0, FONT, 8)
    k = ease((u - 0.6)/1.8)
    if mode == 'ours':
        pts = [(620, 1000 - 650*v + 60*math.sin(v*5)) for v in [i/40 for i in range(41)]]
        pts += [(620 + 340*v, 350 - 120*v) for v in [i/12 for i in range(1, 13)]]
        flowline(T, pts, k, WARM, 22, t)
    else:
        pts = [(150 + 30*math.sin(v*5), 1000 - 720*v) for v in [i/40 for i in range(41)]]
        flowline(T, pts, k, WARM, 22, t)
        snow(T, 900, 120, 380, 300, t, 26)

def sh_bg_space(T, t, u, z=1.0):
    cam(T, 960, 540, z + 0.01*u); space(T, t)



# ================= LONG11 props (snowflakes)
FROST = '#eefcff'; ICEB = '#9fe3ff'; ICE2 = '#dff6ff'; NAVY = '#0f2350'; HOT = '#ff6b6b'

def hexpts(x, y, R, rot=0.0):
    return [(x + R*math.cos(rot + i*math.pi/3), y + R*math.sin(rot + i*math.pi/3)) for i in range(6)]

def flake(T, x, y, R, t=0.0, kind='star', grow=1.0, rot=0.0, col=FROST, arms=6, br=1.0, glow=True, nb=None):
    """kind: star | dendrite | twelve | plate | needle | column | tri | hex"""
    g = clamp(grow)
    if R*g < 3: return
    lwo = max(3, min(8, R*0.05))
    if glow: T.glow(x, y, R*g*0.75, '#bfefff', ((1.4, 0.10), (1.0, 0.10)))
    if kind in ('plate', 'hex'):
        T.shape(hexpts(x, y, R*g, rot), ICE2, shadow='#9fd8f0', shade_dir=(1, 0.3), shade_w=0.25, lw=lwo)
        if kind == 'plate':
            T.shape(hexpts(x, y, R*g*0.55, rot), None, lw=max(2, lwo*0.6))
            for i in range(6):
                a = rot + i*math.pi/3
                T.stroke([(x + R*g*0.55*math.cos(a), y + R*g*0.55*math.sin(a)), (x + R*g*0.92*math.cos(a), y + R*g*0.92*math.sin(a))], lw=max(2, lwo*0.5), col='#9fd8f0')
        return
    if kind in ('needle', 'column'):
        L = R*g; w = R*(0.11 if kind == 'needle' else 0.30)
        ca, sa = math.cos(rot), math.sin(rot)
        P = lambda u, v: (x + u*ca - v*sa, y + u*sa + v*ca)
        T.shape([P(-L, -w), P(L, -w), P(L, w), P(-L, w)], ICE2, shadow='#9fd8f0', shade_dir=(-sa, ca), shade_w=0.3, lw=lwo)
        T.stroke([P(-L*0.9, 0), P(L*0.9, 0)], lw=max(2, lwo*0.5), col='#9fd8f0')
        if kind == 'column':
            for s in (-1, 1):
                T.stroke([P(s*L, -w), P(s*L*1.0 + s*w*0.35, 0), P(s*L, w)], lw=max(2, lwo*0.6))
        return
    if kind == 'tri':
        V = [(x + R*g*math.cos(rot - math.pi/2 + i*2*math.pi/3), y + R*g*math.sin(rot - math.pi/2 + i*2*math.pi/3)) for i in range(3)]
        pts = []
        for i in range(3):
            a, b, cpt = V[i - 1], V[i], V[(i + 1) % 3]
            pts.append((b[0] + 0.18*(a[0] - b[0]), b[1] + 0.18*(a[1] - b[1])))
            pts.append((b[0] + 0.18*(cpt[0] - b[0]), b[1] + 0.18*(cpt[1] - b[1])))
        T.shape(pts, ICE2, shadow='#9fd8f0', shade_dir=(1, 0.3), shade_w=0.25, lw=lwo)
        T.shape([(x + 0.5*(p[0] - x), y + 0.5*(p[1] - y)) for p in pts], None, lw=max(2, lwo*0.6))
        return
    # branched kinds
    if kind == 'twelve': arms = 12
    n_br = nb if nb is not None else {'star': 2, 'dendrite': 4, 'twelve': 2}.get(kind, 2)
    lw = max(3.0, R*0.075)
    segs = []
    for i in range(arms):
        a = rot + i*2*math.pi/arms
        Ra = R*g*(0.78 if (kind == 'twelve' and i % 2) else 1.0)
        ca, sa = math.cos(a), math.sin(a)
        segs.append(((x, y), (x + Ra*ca, y + Ra*sa), lw))
        bk = clamp(br)
        for j in range(n_br):
            f = 0.32 + 0.5*j/max(1, n_br - 1) if n_br > 1 else 0.55
            bl = Ra*(0.40 - 0.24*j/max(1, n_br - 1))*bk
            if bl < 2: continue
            px, py = x + Ra*f*ca, y + Ra*f*sa
            for s in (-1, 1):
                b = a + s*math.pi/3
                segs.append(((px, py), (px + bl*math.cos(b), py + bl*math.sin(b)), lw*0.7))
    for (p, q, w) in segs: T.stroke([p, q], lw=w + 6)
    for (p, q, w) in segs: T.stroke([p, q], lw=w, col=col)
    T.shape(hexpts(x, y, R*g*0.15, rot), ICE2, lw=max(3, lw*0.6))

def sky(T, top='#2a4f9a', bot='#bcd8ff'):
    T.flat(rect(-3000, -3000, 9000, 9000), top)
    for i in range(9):
        T.flat(rect(-3000, -300 + i*190, 9000, 192), mixc(top, bot, i/8))
    T.flat(rect(-3000, 1410, 9000, 3000), bot)

def puff(T, x, y, s, col='#ffffff', alpha=1.0):
    for (dx, dy, r) in ((-120, 10, 70), (-40, -30, 95), (60, -10, 80), (130, 20, 60), (0, 30, 80)):
        T.shape(ellipse_pts(x + dx*s, y + dy*s, r*s, r*s*0.85, 24), col, shadow=mixc(col, '#9fb8d8', 0.5), shade_dir=(0, 1), shade_w=0.3, lw=max(3, 6*s), alpha=alpha)

def cloud_scene(T, t, top='#3a5aa8', bot='#cfe2ff', drift=1.0):
    sky(T, top, bot)
    for i, (x, y, s) in enumerate(((150, 160, 1.3), (900, 90, 1.1), (1700, 200, 1.4), (500, 950, 1.5), (1500, 980, 1.3))):
        xx = ((x + t*12*drift*(1 + i % 2)) % 2400) - 240
        puff(T, xx, y, s, '#ffffff', 0.9)

def falling(T, t, kind='star', n=14, sp=70, R=(18, 34), seed=3, x0=-60, w=2040, y0=-80, h=1260, col=FROST):
    _r = random.Random(seed)
    for i in range(n):
        px = _r.uniform(0, w); py = _r.uniform(0, h); r = _r.uniform(*R); v = _r.uniform(0.7, 1.3); ph = _r.uniform(0, 6.3)
        y = y0 + ((py + t*sp*v) % h); x = x0 + px + 20*math.sin(t*0.9 + ph)
        k = kind if kind != 'mix' else ('plate' if i % 2 else 'column')
        flake(T, x, y, r, t, k, 1.0, t*0.4*(1 if i % 2 else -1) + ph, glow=False)

def snow_ground(T, t, top='#7fa8e8', bot='#dbeaff'):
    ground_scene(T, t, top, bot, '#f4fbff', '#dceefa', hills=True)

def molecule(T, x, y, s, rot=0.0, k=1.0):
    if k <= 0.01: return
    s = s*k
    for sgn in (-1, 1):
        a = rot + math.pi/2 + sgn*0.91
        hx, hy = x + 62*s*math.cos(a), y + 62*s*math.sin(a)
        T.stroke([(x, y), (hx, hy)], lw=max(3, 10*s))
        T.shape(ellipse_pts(hx, hy, 24*s, 24*s, 20), '#ffffff', shadow='#c9d2de', shade_dir=(1, 0.3), shade_w=0.3, lw=max(3, 6*s))
    T.shape(ellipse_pts(x, y, 40*s, 40*s, 24), '#ff5a5a', shadow='#d03a3a', shade_dir=(1, 0.3), shade_w=0.3, lw=max(3, 7*s))

def lattice(T, x, y, a, rows, cols, t, k=1.0, links=1.0, col=ICEB):
    pts = []
    for r_ in range(rows):
        for c_ in range(cols):
            cx = x + c_*a*1.5; cy = y + r_*a*math.sqrt(3) + (c_ % 2)*a*math.sqrt(3)/2
            pts.append((cx, cy))
    for (cx, cy) in pts:
        hp = hexpts(cx, cy, a)
        if links > 0.01:
            T.stroke(hp + [hp[0]], lw=6, col=col, alpha=0.9*clamp(links))
    for (cx, cy) in pts:
        for i, (hx, hy) in enumerate(hexpts(cx, cy, a)):
            T.dot(hx, hy, 15*k, '#ff5a5a' if i % 2 == 0 else '#ffffff')

def stat_bg2(T, t, u):
    cam(T, 960, 540, 1.0 + 0.012*u); board(T, t, '#14264f', '#1f3566')

def snowy_window(draw=None):
    def prop(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: (T.flat(rect(cx - R, cy - R, 2*R, 2*R), '#3a5aa8'), falling(T, t, 'star', 6, 40, (10, 16), 5, cx - R, 2*R, cy - R, 2*R),
                                                 draw and draw(T, t, u, cx, cy, R)))(T, t, u)
    return prop

def ladder_temp(T, c, x, u, active, kmax=4):
    """vertical temperature ladder on the left: rungs revealed up to kmax"""
    rungs = [('-2°C', '28°F', 'plate', MINT), ('-5°C', '23°F', 'needle', SKYB), ('-15°C', '5°F', 'star', GOLD), ('-30°C', '-22°F', 'mix', LILAC)]
    T.shape(rect(x - 14, 110, 28, 860), '#ffffff', lw=6, alpha=0.9)
    for i, (tc, tf, kind, col) in enumerate(rungs[:kmax]):
        y = 220 + i*220
        on = i == active
        T.shape(ellipse_pts(x, y, 46 if on else 32, 46 if on else 32, 24), col if on or i < active else '#5a6a90', lw=6)
        label(c, tc, x + 140, y, 54 if on else 40, col if on else '#c9d6ee', 0, 1.0)

def wisps(T, x, y, t, n=10, R=380, col='#cfefff', k=1.0):
    for i in range(n):
        a = i*2*math.pi/n + 0.3
        ph = ((t*0.6 + i*0.13) % 1)
        r0 = R*(1 - ph)
        pts = [(x + (r0 + 60 - j*20)*math.cos(a + 0.15*math.sin(j + t)), y + (r0 + 60 - j*20)*math.sin(a + 0.15*math.sin(j + t))) for j in range(4)]
        T.stroke(pts, lw=6, col=col, alpha=0.7*k)

def speck(T, x, y, s):
    T.shape([(x - 30*s, y - 10*s), (x - 10*s, y - 32*s), (x + 26*s, y - 22*s), (x + 34*s, y + 8*s), (x + 8*s, y + 30*s), (x - 26*s, y + 22*s)], '#a07850', shadow='#7a5a3a', shade_dir=(1, 0.3), shade_w=0.3, lw=max(3, 6*s))

def droplet(T, x, y, r):
    T.shape(ellipse_pts(x, y, r, r, 24), '#7fd0ff', shadow='#4aa8e8', shade_dir=(1, 0.3), shade_w=0.3, lw=max(3, r*0.12))
    T.dot(x - r*0.35, y - r*0.35, r*0.2, '#ffffff')

def old_camera(T, x, y, s, t, flash_k=0.0):
    for lx in (-80, 0, 80):
        T.stroke([(x, y + 80*s), (x + lx*s*1.6, y + 330*s)], lw=max(3, 9*s), col='#7a4a2a')
    T.shape(rect(x - 130*s, y - 110*s, 200*s, 190*s), '#7a4a2a', shadow='#5a3418', shade_dir=(1, 0), shade_w=0.25, lw=7)
    T.shape([(x + 70*s, y - 90*s), (x + 200*s, y - 60*s), (x + 200*s, y + 40*s), (x + 70*s, y + 60*s)], '#3a2a2a', lw=7)
    T.shape(ellipse_pts(x + 215*s, y - 10*s, 36*s, 48*s, 20), '#2a3a5a', shadow='#1a2440', shade_dir=(1, 0), shade_w=0.3, lw=6)
    if flash_k > 0: T.glow(x + 215*s, y - 10*s, 60*s, '#ffffff', ((2.4, 0.3*flash_k), (1.4, 0.6*flash_k)))

def bunny(T, x, y, s, t):
    for dx in (-26, 26):
        T.shape(ellipse_pts(x + dx*s, y - 150*s, 22*s, 70*s, 20), '#ffffff', shadow='#e6dff0', shade_dir=(1, 0), shade_w=0.3, lw=6)
        T.shape(ellipse_pts(x + dx*s, y - 150*s, 9*s, 45*s, 14), '#ffb3c8', line=False)
    T.shape(ellipse_pts(x, y, 95*s, 80*s, 30), '#ffffff', shadow='#e6dff0', shade_dir=(1, 0.3), shade_w=0.3, lw=7)
    T.shape(ellipse_pts(x, y - 80*s, 60*s, 55*s, 26), '#ffffff', shadow='#e6dff0', shade_dir=(1, 0.3), shade_w=0.3, lw=7)
    for dx in (-22, 22): T.dot(x + dx*s, y - 88*s, 7*s, None)
    T.dot(x, y - 70*s, 7*s, '#ff7aa8')

def snowman(T, x, y, s, t):
    for (dy, r) in ((0, 150), (-210, 110), (-370, 80)):
        T.shape(ellipse_pts(x, y + dy*s, r*s, r*s*0.95, 32), '#ffffff', shadow='#d8e8f6', shade_dir=(1, 0.3), shade_w=0.3, lw=7)
    for dx in (-26, 26): T.dot(x + dx*s, y - 385*s, 9*s, None)
    T.shape([(x, y - 365*s), (x + 70*s, y - 355*s), (x, y - 345*s)], '#ff8a1f', lw=5)
    for dy in (-240, -190): T.dot(x, y + dy*s, 9*s, None)

def envelope(T, x, y, s, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    P = lambda u, v: (x + u*s*ca - v*s*sa, y + u*s*sa + v*s*ca)
    T.shape([P(-150, -95), P(150, -95), P(150, 95), P(-150, 95)], '#fff6d8', lw=7)
    T.stroke([P(-150, -95), P(0, 15), P(150, -95)], lw=6)
    flake(T, *P(95, 45), 34*s, 0, 'star', glow=False)

def tick_meter(T, c, x, y, R, k, col, txt):
    T.shape(ellipse_pts(x, y, R, R, 40, math.pi, 2*math.pi) + [(x + R, y), (x - R, y)], '#ffffff', lw=7)
    a = math.pi + math.pi*clamp(k)
    T.stroke([(x, y), (x + R*0.85*math.cos(a), y + R*0.85*math.sin(a))], lw=10, col=col)
    label(c, txt, x, y + 70, 56, col, 0, 1.0)

def clock(T, c, x, y, R, hours, k, col):
    T.shape(ellipse_pts(x, y, R, R, 48), '#ffffff', lw=8)
    for h in range(int(hours)):
        a = -math.pi/2 + 2*math.pi*h/hours
        T.stroke([(x + R*0.85*math.cos(a), y + R*0.85*math.sin(a)), (x + R*0.95*math.cos(a), y + R*0.95*math.sin(a))], lw=5, col='#1a1450')
    a = -math.pi/2 + 2*math.pi*k
    T.stroke([(x, y), (x + R*0.7*math.cos(a), y + R*0.7*math.sin(a))], lw=10, col=col)

def kiko_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.7, sm=0.6, er=48); P.update(kw)
    draw_kiko(T, kiko_talk(t, P))

def flake_prop(kind='star', x=1500, y=300, R=110, col=FROST):
    return lambda T, t, u: flake(T, x, y, R, t, kind, ease(u/0.5), t*0.3, col)

def kiko_r(prop=None, txt=None, col=PINK, par=False, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.8, sm=0.6, er=46, look=(-0.6, -0.3), armF=((-120, -200), 20)); P.update(kw)
        sh_kcu(T, t, t0, par=par, extra=P)
        if prop: prop(T, t, u)
        if txt: kin(T.c, t, txt, t0 + 0.4, 400, 200, 76 if len(txt) < 15 else 64, col, -0.04)
    return f

# ---------------- chapter 1: cold open
def sh_o1(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.03 + 0.01*u); snow_ground(T, t)
    falling(T, t, 'star', 16, 60, (10, 22), 2)
    kiko_at(T, t, 1450, FLOOR + 230, 0.85, look=(-0.8, -0.3), brow=0.9, sm=1.0, o=0.8, er=56, armF=((-200, -140), 20))
    T.shape(ellipse_pts(1255, 640, 70, 52, 24), '#ff4fa3', lw=7)
    flake(T, 620, 610, 270, t, 'dendrite', 1.0, 0.05*math.sin(t))
    label(c, 'PERFECT', 560, 110, 120, '#ffffff', -0.03, 1.0)
    label(c, 'SNOWFLAKE?!', 640, 240, 120, GOLD, -0.03, 1.0)

def sh_o2(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); cloud_scene(T, t)
    flake(T, 760, 560, 290, t, 'dendrite', 1.0, 0.04*t)
    thermo(T, c, 1560, 820, 0.25, SKYB, '-15°C', back((u - 0.3)/0.3, 1.5))
    label(c, 'SHAPE = CLOUD TEMPERATURE', W/2, 110, 76, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))

def sh_o3(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    items = [(-2, 'plate', '-2°C', 'PLATES', MINT), (-5, 'needle', '-5°C', 'NEEDLES', SKYB), (-15, 'dendrite', '-15°C (5°F)', 'STARS', GOLD)]
    for i, (_, kind, tc, nm, col) in enumerate(items):
        k = ease((u - 0.2 - i*1.7)/0.6)
        x = 360 + i*600
        flake(T, x, 470, 190, t, kind, k, 0.3*t if kind == 'needle' else 0.1*t)
        if k > 0.1:
            label(c, tc, x, 780, 70, col, 0, back((u - 0.4 - i*1.7)/0.3, 1.5))
            label(c, nm, x, 890, 64, '#ffffff', 0, back((u - 0.6 - i*1.7)/0.3, 1.5), FONT, 9)

def sh_o4(T, t, t0):
    kiko_r(lambda T, t, u: (flake(T, 1520, 260, 110, t, 'dendrite', 1.0, t*0.3), thermo(T, T.c, 1760, 470, 0.25, SKYB, '', 0)),
           'SKY THERMOMETER?!', GOLD, brow=0.9, sm=1.0, o=0.7, er=54, look=(-0.6, -0.6), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_o5(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    label(c, 'BY THE END', W/2, 150, 80, '#ffffff', 0, back(u/0.3, 1.5), FONT, 9)
    for i, (w, col, kind) in enumerate((('HOW IT FORMS', SKYB, 'hex'), ('WHY 6 SIDES', MINT, 'plate'), ('PERFECT TEMP', GOLD, 'dendrite'))):
        k = back((u - 0.5 - i*1.4)/0.3, 1.5)
        flake(T, 360 + i*600, 520, 130, t, kind, ease((u - 0.5 - i*1.4)/0.4), 0.2*t)
        label(c, w, 360 + i*600, 790, 72, col, 0, k)

def sh_o6(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); cloud_scene(T, t, '#4a6ac0', '#e0ecff')
    falling(T, -t, 'star', 12, 160, (10, 18), 11)
    kiko_at(T, t, 960, FLOOR + 260 - 120*u, 0.75, face=1, look=(0.2, -0.8), brow=0.8, sm=1.0, er=50, armF=((-40, -300), 10), armB=((40, -300), -10))
    kin(c, t, 'UP INTO THE CLOUD!', t0 + 0.3, W/2, 140, 100, PINK, -0.02)

# ---------------- chapter 2: where it begins
def sh_speck(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 + 2.0*ease(u/2.5)
    cam(T, 960, 560, z); cloud_scene(T, t)
    speck(T, 960, 560, 0.6)
    T.glow(960, 560, 40, '#ffd43b', ((1.8, 0.25),))
    label(c, 'A SPECK OF DUST OR POLLEN', W/2, 120, 72, '#ffffff', 0, back((u - 0.5)/0.3, 1.5))
    if u > 2.4: label(c, 'TOO SMALL TO SEE', W/2, 870, 64, GOLD, 0, back((u - 2.4)/0.3, 1.5), FONT, 9)

def sh_supercool(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); cloud_scene(T, t, '#3a4f98', '#bcd2f8')
    _r = random.Random(12)
    for i in range(14):
        droplet(T, _r.uniform(200, 1300), _r.uniform(250, 900) + 10*math.sin(t*2 + i), _r.uniform(22, 44))
    thermo(T, c, 1620, 860, 0.22, SKYB, 'BELOW 0°C', back((u - 0.4)/0.3, 1.5))
    label(c, 'STILL LIQUID!', 760, 140, 110, SKYB, -0.02, back((u - 1.0)/0.3, 1.5))
    if u > 2.6: label(c, 'SUPERCOOLED', 760, 870, 80, '#ffffff', 0, back((u - 2.6)/0.3, 1.5))

def sh_cheat(T, t, t0):
    kiko_r(lambda T, t, u: droplet(T, 1520, 280, 70), 'CHEATING!', RED, brow=-0.6, sm=-0.6, er=48, look=(-0.6, -0.5), armF=((-160, -220), 30), jit=jitter(t0, 3))(T, t, t0)

def sh_vapour(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 2.2 + 0.02*u); cloud_scene(T, t)
    wisps(T, 960, 560, t, 12, 260, '#ffffff', 1.0)
    flake(T, 960, 560, 70, t, 'hex', ease((u - 1.0)/2.5), 0.0)
    speck(T, 960, 560, 0.35*(1 - 0.6*ease((u - 1.0)/2.5)))
    label(c, 'WATER VAPOUR (INVISIBLE GAS)', W/2, 120, 70, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 1.6: label(c, 'FREEZES ON!', W/2, 870, 90, SKYB, 0, back((u - 1.6)/0.3, 1.5))

def sh_gas_ice(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    wisps(T, 560, 520, t, 10, 180, '#cfefff')
    label(c, 'GAS', 560, 520, 120, '#cfefff', 0, back((u - 0.2)/0.3, 1.5))
    label(c, '>', 960, 520, 140, GOLD, 0, back((u - 0.8)/0.3, 1.5))
    flake(T, 1360, 520, 140, t, 'hex', ease((u - 1.0)/0.8), 0.2*t)
    label(c, 'ICE', 1360, 520, 110, NAVY, 0, back((u - 1.4)/0.3, 1.5))
    label(c, 'IN ONE STEP', W/2, 160, 96, GOLD, 0, back((u - 0.4)/0.3, 1.5))
    if u > 2.2: label(c, 'NO RAINDROP NEEDED', W/2, 870, 74, '#ffffff', 0, back((u - 2.2)/0.3, 1.5), FONT, 9)

def sh_thin_air(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 100, t, 'hex', ease(u/2), 0.2*t), 'OUT OF THIN AIR!', SKYB,
           brow=0.9, sm=1.0, er=52, armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

# ---------------- chapter 3: six sides
def sh_why6(T, t, t0):
    kiko_r(lambda T, t, u: (flake(T, 1440, 260, 110, t, 'plate', 1.0, 0.1*t), label(T.c, '6?', 1830, 220, 110, GOLD, 0.1, 1.0)),
           'WHY NOT 4 OR 5?', GOLD, brow=-0.4, sm=-0.2, er=46, look=(-0.6, -0.5), armF=((-160, -220), 30))(T, t, t0)

def sh_molecule(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    molecule(T, 960, 470, 4.0, 0.06*math.sin(t*2), back((u - 0.2)/0.4, 1.4))
    label(c, 'O', 960, 470, 110, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))
    label(c, 'H', 960 - 4*62*math.cos(0.66), 470 + 4*62*math.sin(0.66) + 130, 70, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))
    label(c, 'H', 960 + 4*62*math.cos(0.66), 470 + 4*62*math.sin(0.66) + 130, 70, '#ffffff', 0, back((u - 1.4)/0.3, 1.5))
    label(c, 'WATER MOLECULE', W/2, 120, 96, SKYB, 0, back((u - 0.1)/0.3, 1.5))
    if u > 2.4: label(c, 'BENT LIKE A BOOMERANG', W/2, 230, 74, GOLD, 0, back((u - 2.4)/0.3, 1.5))

def sh_bonds(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    P = [(560, 420), (960, 330), (1360, 420), (760, 720), (1160, 720)]
    k = ease((u - 0.8)/1.5)
    for i, (x, y) in enumerate(P):
        for (x2, y2) in P[i + 1:]:
            if math.hypot(x2 - x, y2 - y) < 520:
                mx, my = x + (x2 - x)*k, y + (y2 - y)*k
                for j in range(8):
                    f = j/8
                    if f < k: T.dot(x + (x2 - x)*f, y + (y2 - y)*f, 7, GOLD)
    for i, (x, y) in enumerate(P): molecule(T, x, y, 1.3, i*1.2 + 0.1*math.sin(t*3 + i), 1.0)
    label(c, 'HOLDING HANDS', W/2, 120, 96, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    if u > 1.8: label(c, 'HYDROGEN BONDS', W/2, 870, 80, GOLD, 0, back((u - 1.8)/0.3, 1.5))

def sh_honey(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    lattice(T, 560, 260, 95, 3, 6, t, 1.0, ease((u - 0.6)/1.5))
    label(c, 'RINGS OF 6', W/2, 120, 110, GOLD, 0, back((u - 1.0)/0.3, 1.5))
    if u > 2.4: label(c, 'LIKE A HONEYCOMB', W/2, 870, 80, '#ffffff', 0, back((u - 2.4)/0.3, 1.5))

def sh_beehive(T, t, t0):
    kiko_r(lambda T, t, u: lattice(T, 1380, 160, 50, 2, 4, t, 0.6, 1.0), 'ICE BEEHIVE!', GOLD, brow=0.9, sm=1.0, er=52, look=(-0.6, -0.5),
           armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_prism(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); cloud_scene(T, t)
    k = ease((u - 0.3)/2.0)
    flake(T, 960, 560, 260, t, 'hex', 0.2 + 0.8*k, 0.1*t)
    for i in range(6):
        a = 0.1*t + i*math.pi/3
        if k > 0.7: label(c, str(i + 1), 960 + 330*math.cos(a + math.pi/6), 560 + 330*math.sin(a + math.pi/6), 64, GOLD, 0, back((u - 1.8 - i*0.15)/0.25, 1.5))
    label(c, 'A TINY HEXAGON', W/2, 110, 96, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))

def sh_alldown(T, t, t0):
    u = t - t0; c = T.c
    k = ease(u/3.0)
    cam(T, 960, 540, 1.0); board(T, t, '#14264f', '#1f3566')
    if k < 0.5:
        lattice(T, 560, 260, 95*(1 - k), 3, 6, t, 1.0, 1.0)
    flake(T, 960, 540, 330, t, 'plate', ease((k - 0.4)/0.6), 0.1*t)
    label(c, '6 SIDES ALL THE WAY DOWN', W/2, 120, 84, MINT, 0, back((u - 0.4)/0.3, 1.5))

# ---------------- chapter 4: arms
def sh_plain(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 100, t, 'hex', 1.0, 0.1*t), 'WHERE ARE THE ARMS?', PINK, brow=-0.4, sm=-0.3, er=46, look=(-0.6, -0.5), armF=((-160, -220), 30))(T, t, t0)

def sh_corners(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); cloud_scene(T, t)
    flake(T, 960, 560, 230, t, 'hex', 1.0, 0.0)
    for i in range(6):
        a = i*math.pi/3
        cx, cy = 960 + 230*math.cos(a), 560 + 230*math.sin(a)
        ph = ((t*0.8 + i*0.17) % 1)
        d = 260*(1 - ph) + 40
        T.stroke([(cx + d*math.cos(a), cy + d*math.sin(a)), (cx + (d + 90)*math.cos(a), cy + (d + 90)*math.sin(a))], lw=10, col=GOLD, alpha=0.9)
        T.glow(cx, cy, 30, GOLD, ((1.8, 0.25*ease((u - 1.0)/0.5)),))
    label(c, 'CORNERS CATCH MORE VAPOUR', W/2, 110, 78, GOLD, 0, back((u - 0.5)/0.3, 1.5))

def sh_branch(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); cloud_scene(T, t)
    k1 = ease((u - 0.2)/2.0); k2 = ease((u - 2.0)/2.0)
    flake(T, 960, 560, 90 + 300*k1, t, 'dendrite', 1.0, 0.0, br=k2)
    T.shape(hexpts(960, 560, 90, 0), ICE2, lw=6, alpha=1 - k1)
    label(c, 'CORNERS > ARMS', W/2, 110, 90, '#ffffff', 0, back((u - 0.5)/0.3, 1.5))
    if u > 2.2: label(c, '> BRANCHES', W/2, 870, 90, MINT, 0, back((u - 2.2)/0.3, 1.5))

def sh_pointy(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 110, t, 'star', 1.0, 0.2*t, br=ease(u/1.5)), 'POINTY BITS WIN!', MINT, brow=0.9, sm=1.0, er=52,
           armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_trees(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    flake(T, 640, 540, 300, t, 'dendrite', 1.0, 0.05*t)
    # tiny tree
    T.shape([(1400, 340), (1260, 620), (1540, 620)], '#5ccf6a', lw=7); T.shape([(1400, 460), (1230, 760), (1570, 760)], '#5ccf6a', lw=7)
    T.shape(rect(1380, 760, 40, 80), '#8a5a3a', lw=6)
    label(c, '=', 1030, 540, 140, GOLD, 0, back((u - 1.0)/0.3, 1.5))
    label(c, 'GROWTH INSTABILITY', W/2, 110, 84, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.0: label(c, 'TINY FROZEN TREES', W/2, 870, 80, MINT, 0, back((u - 2.0)/0.3, 1.5))

def sh_match(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 110, t, 'dendrite', 1.0, 0.2*t), 'ALL MATCHING?!', GOLD, brow=-0.4, sm=-0.2, er=48, look=(-0.6, -0.5), headtilt=0.1)(T, t, t0)

def sh_travel(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); cloud_scene(T, t, '#3a5aa8', '#cfe2ff', 3.0)
    falling(T, t*1.5, 'star', 10, 120, (10, 18), 9)
    flake(T, 960, 520 + 20*math.sin(t*1.2), 250, t, 'dendrite', 1.0, 0.15*t)
    for i in range(6):
        a = 0.15*t + i*math.pi/3
        T.glow(960 + 180*math.cos(a), 520 + 20*math.sin(t*1.2) + 180*math.sin(a), 30, GOLD, ((1.6, 0.35),))
    label(c, 'SAME COLD + SAME DAMP', W/2, 110, 84, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.0: label(c, 'AT THE SAME MOMENT', W/2, 870, 76, '#ffffff', 0, back((u - 2.0)/0.3, 1.5), FONT, 9)

def sh_change(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0)
    band = 520 - 400*ease(u/3.0)
    T.flat(rect(-500, -500, 3000, 3000), '#3a5aa8')
    T.flat(rect(-500, band, 3000, 3000), '#7a5ad8')
    label(c, 'NEW LAYER OF AIR', W/2, max(80, band + 70), 60, '#ffffff', 0, 1.0, FONT, 9)
    k = ease((u - 1.6)/1.0)
    flake(T, 960, 560, 260, t, 'star', 1.0, 0.1*t, br=0.3 + 0.7*k, nb=2 + int(2*k))
    label(c, 'ALL 6 CHANGE TOGETHER', W/2, 870, 84, GOLD, 0, back((u - 1.8)/0.3, 1.5))

# ---------------- chapter 5: the ladder ride
def ride(T, t, u, top, bot, kind, rung, flake_kind='star'):
    cam(T, 960, 540, 1.0); cloud_scene(T, t, top, bot, 4.0)
    falling(T, t, kind, 16, 110, (16, 30), 4)
    flake(T, 1050, 760, 230, t, flake_kind, 1.0, 0.03*math.sin(t), glow=True)
    kiko_at(T, t, 1050, 760 + 30, 0.55, face=-1, look=(-0.6, 0.3), brow=0.8, sm=1.0, er=50, armF=((-200, -200), 20), armB=((120, -230), -10))
    ladder_temp(T, T.c, 150, u, rung)

def sh_ride(T, t, t0):
    u = t - t0; c = T.c
    ride(T, t, u, '#4a6ac0', '#d0e2ff', 'star', -1)
    label(c, 'RIDE A SNOWFLAKE!', 1050, 130, 100, PINK, -0.02, back((u - 0.4)/0.3, 1.5))
    if u > 1.8: label(c, 'TEMPERATURE PICKS THE SHAPE', 1050, 260, 60, '#ffffff', 0, back((u - 1.8)/0.3, 1.5), FONT, 9)

def stop_shot(rung, kind, top, bot, big, sub, col):
    def f(T, t, t0):
        u = t - t0; c = T.c
        cam(T, 960, 540, 1.0 + 0.01*u); cloud_scene(T, t, top, bot, 2.0)
        falling(T, t, kind, 20, 70, (22, 42), 6 + rung)
        flake(T, 1100, 560, 260, t, 'dendrite' if kind == 'star' else kind, ease((u - 0.4)/1.2), (0.3 if kind == 'needle' else 0.05)*t)
        ladder_temp(T, c, 150, u, rung)
        label(c, f'STOP {rung + 1}', 1100, 110, 70, '#ffffff', 0, back((u - 0.1)/0.3, 1.5), FONT, 9)
        label(c, big, 1100, 220, 120, col, -0.02, back((u - 0.3)/0.3, 1.5))
        if u > 1.8: label(c, sub, 1100, 870, 96, '#ffffff', 0, back((u - 1.8)/0.3, 1.5))
    return f

sh_stop1 = stop_shot(0, 'plate', '#5a7ad0', '#dceaff', '-2°C (28°F)', 'FLAT PLATES', MINT)
sh_stop2 = stop_shot(1, 'needle', '#4a64b8', '#c8dcfa', '-5°C (23°F)', 'NEEDLES + COLUMNS', SKYB)
sh_stop3 = stop_shot(2, 'star', '#2f4a9a', '#b8d0f6', '-15°C (5°F)', 'STARS!', GOLD)
sh_stop4 = stop_shot(3, 'mix', '#1f2f6a', '#8aa8e0', '-30°C (-22°F)', 'A MIX', LILAC)

def sh_coins(T, t, t0):
    kiko_r(lambda T, t, u: [flake(T, 1380 + i*150, 270 + 30*math.sin(t*2 + i), 60, t, 'plate', 1.0, 0.3*t) for i in range(3)], 'ICE COINS!', MINT,
           brow=0.9, sm=1.0, er=52, armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_hair(T, t, t0):
    kiko_r(lambda T, t, u: [flake(T, 1400 + i*120, 260 + 40*math.sin(t*2 + i), 80, t, 'needle', 1.0, 0.7 + 0.2*i) for i in range(3)], 'SNOW HAIR?!', SKYB,
           brow=0.9, sm=-0.5, o=0.8, er=56, look=(-0.6, -0.6), jit=jitter(t0, 3))(T, t, t0)

def sh_flips(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    for i, (kind, tc, col) in enumerate((('plate', '-2°C', MINT), ('needle', '-5°C', SKYB), ('plate', '-10°C?', GOLD))):
        k = ease((u - 0.3 - i*0.9)/0.5)
        flake(T, 400 + i*560, 520, 170 if kind == 'plate' else 200, t, kind, k, 0.2*t if kind != 'needle' else 0.6)
        label(c, ('FLAT', 'LONG', 'FLAT AGAIN')[i], 400 + i*560, 800, 80, col, 0, back((u - 0.5 - i*0.9)/0.3, 1.5))
        if i < 2: label(c, '>', 680 + i*560, 520, 100, '#ffffff', 0, back((u - 0.8 - i*0.9)/0.3, 1.5))
    label(c, 'A FEW DEGREES = A NEW SHAPE', W/2, 120, 76, '#ffffff', 0, back((u - 0.1)/0.3, 1.5))

def sh_rehook(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    flake(T, 600, 560, 260, t, 'dendrite', 1.0, 0.1*t, col='#5a6a90')
    label(c, '?', 600, 560, 220, GOLD, 0, back((u - 0.5)/0.3, 1.5))
    flake(T, 1350, 560, 230, t, 'twelve', ease((u - 2.4)/0.6), -0.1*t, col='#5a6a90')
    if u > 2.4: label(c, '12 SIDES?!', 1350, 860, 100, PINK, -0.04, back((u - 2.6)/0.3, 1.5))
    label(c, 'THE PERFECT ONE IS STILL COMING', W/2, 120, 70, GOLD, 0, back((u - 0.2)/0.3, 1.5))

# ---------------- chapter 6: perfect
def sh_damp(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); cloud_scene(T, t, '#2f4a9a', '#b8d0f6')
    k = ease((u - 0.5)/3.5)
    flake(T, 900, 560, 300, t, 'dendrite', 1.0, 0.04*t, br=0.2 + 0.8*k, nb=1 + int(4*k))
    tick_meter(T, c, 1640, 640, 150, 0.15 + 0.8*k, SKYB, 'DAMPNESS')
    label(c, 'BRANCH AGAIN AND AGAIN', W/2, 110, 80, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))

def sh_dendrite(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    flake(T, 960, 520, 330, t, 'dendrite', ease(u/0.8), 0.05*t)
    label(c, 'STELLAR DENDRITE', W/2, 110, 110, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    if u > 2.6: label(c, 'DENDRITE = TREE-LIKE', W/2, 870, 80, MINT, 0, back((u - 2.6)/0.3, 1.5))

def sh_magic(T, t, t0):
    kiko_r(lambda T, t, u: (flake(T, 1440, 260, 110, t, 'dendrite', 1.0, 0.2*t), thermo(T, T.c, 1760, 470, 0.25, SKYB, '', 0)), '-15°C = MAGIC!', GOLD,
           brow=0.9, sm=1.0, er=54, armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_drydamp(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    T.flat(rect(960, 200, 6, 760), '#ffffff')
    flake(T, 520, 520, 190, t, 'hex', ease((u - 0.3)/0.5), 0.1*t)
    flake(T, 1400, 520, 260, t, 'dendrite', ease((u - 1.6)/0.6), 0.1*t)
    label(c, 'DRY AIR', 520, 160, 90, SAND, 0, back((u - 0.2)/0.3, 1.5))
    label(c, 'DAMP AIR', 1400, 160, 90, SKYB, 0, back((u - 1.5)/0.3, 1.5))
    label(c, 'SIMPLE', 520, 850, 80, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))
    label(c, 'FANCY', 1400, 850, 80, '#ffffff', 0, back((u - 2.2)/0.3, 1.5))

def sh_diaryk(T, t, t0):
    kiko_r(lambda T, t, u: envelope(T, 1500, 300, 0.6, 0.1*math.sin(t)), 'WEATHER DIARY!', MINT, brow=0.9, sm=1.0, er=52, look=(-0.6, -0.5))(T, t, t0)

def sh_diary(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0)
    bands = (('-2°C', '#5a7ad0'), ('-15°C', '#2f4a9a'), ('-5°C', '#4a64b8'), ('-15°C', '#2f4a9a'))
    for i, (tc, col) in enumerate(bands):
        T.flat(rect(-300, i*270, 2600, 272), col)
        label(c, tc, 160, i*270 + 135, 56, '#ffffff', 0, 1.0)
    p = clamp(u/5.0)
    y = 120 + 840*p; layer = min(3, int(y/270))
    k = [ease((y - 60)/180), ease((y - 300)/200), ease((y - 600)/200), ease((y - 860)/150)]
    flake(T, 1000, y, 170 + 110*k[1], t, 'star' if k[1] > 0.05 else 'hex', 0.4 + 0.6*k[0], 0.1*t, br=k[3], nb=2 + int(2*k[3]))
    label(c, 'EVERY LAYER = A NEW CHAPTER', 1150, 80, 60, GOLD, 0, back((u - 0.3)/0.3, 1.5), FONT, 9)

# ---------------- chapter 7: photo + lab
def sh_1885(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); snow_ground(T, t, '#6a8ad0', '#d6e6ff')
    falling(T, t, 'star', 14, 50, (10, 18), 7)
    T.shape(rect(-200, FLOOR - 120, 900, 24), '#8a5a3a', lw=6)
    for x in (0, 300, 600): T.shape(rect(x, FLOOR - 180, 30, 200), '#8a5a3a', lw=6)
    old_camera(T, 1100, 520, 1.3, t, ease(1 - abs(u - 2.0)/0.3) if 1.7 < u < 2.3 else 0.0)
    label(c, '1885', 560, 140, 150, GOLD, -0.03, back((u - 0.2)/0.3, 1.5))
    label(c, 'FIRST SNOWFLAKE PHOTO', W/2, 870, 80, '#ffffff', 0, back((u - 0.9)/0.3, 1.5))

def sh_5000(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    kinds = ['dendrite', 'star', 'plate', 'star', 'dendrite', 'plate']
    n = int(40*ease((u - 0.2)/2.0))
    for i in range(n):
        x = 220 + (i % 10)*165; y = 260 + (i//10)*165
        T.shape(rect(x - 70, y - 70, 140, 140), '#0b1430', lw=5)
        flake(T, x, y, 55, t, kinds[i % 6], 1.0, i*0.4, glow=False)
    label(c, '5,000+ PHOTOS', W/2, 120, 110, GOLD, 0, back((u - 0.4)/0.3, 1.5))

def sh_fingers(T, t, t0):
    kiko_r(lambda T, t, u: old_camera(T, 1450, 300, 0.5, t), 'COLD FINGERS!', SKYB, brow=0.6, sm=-0.4, er=48, tremble=1.0, look=(-0.4, -0.3))(T, t, t0)

def sh_lab(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); office(T, t)
    T.shape(rect(560, 220, 800, 620), '#cfe8ff', shadow='#9fc4e8', shade_dir=(1, 0), shade_w=0.15, lw=8)
    T.shape(rect(620, 280, 680, 500), '#0f2350', lw=6)
    T.stroke([(960, 300), (960, 500)], lw=4, col='#ffffff')
    flake(T, 960, 520, 130, t, 'dendrite', ease((u - 0.8)/2.5), 0.0)
    label(c, '1936: FIRST LAB SNOWFLAKE', W/2, 110, 80, GOLD, 0, back((u - 0.2)/0.3, 1.5))
    if u > 2.2: label(c, 'ON ONE RABBIT HAIR!', W/2, 870, 84, PINK, 0, back((u - 2.2)/0.3, 1.5))

def sh_bunny(T, t, t0):
    kiko_r(lambda T, t, u: bunny(T, 1500, 360, 0.9, t), 'THE BUNNY?!', PINK, brow=0.9, sm=-0.6, o=0.9, er=56, look=(-0.6, -0.4), jit=jitter(t0, 3))(T, t, t0)

def sh_letters(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); cloud_scene(T, t, '#4a6ac0', '#d6e6ff')
    for i in range(4):
        y = ((t*60 + i*300) % 1300) - 150
        envelope(T, 300 + i*450, y, 0.9, 0.2*math.sin(t + i))
    label(c, 'TEMPERATURE + SHAPE MAP', W/2, 110, 70, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.6: label(c, 'LETTERS FROM THE SKY', W/2, 870, 90, GOLD, 0, back((u - 2.6)/0.3, 1.5))

# ---------------- chapter 8: white, air, speed
def sh_whywhite(T, t, t0):
    def prop(T, t, u):
        T.shape([(1360, 330), (1480, 260), (1560, 320), (1440, 390)], '#e8fbff', lw=6, alpha=0.45)
        T.shape(ellipse_pts(1700, 340, 110, 60, 24), '#ffffff', shadow='#d8e8f6', shade_dir=(0, 1), shade_w=0.3, lw=6)
        label(T.c, 'CLEAR', 1300, 120, 50, SKYB, 0, 1.0); label(T.c, 'WHITE?', 1720, 120, 50, '#ffffff', 0, 1.0)
    kiko_r(prop, None, brow=-0.4, sm=-0.2, er=46, look=(-0.6, -0.5), armF=((-160, -220), 30))(T, t, t0)

def sh_white(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    cols = ['#ff4f4f', '#ff9f1c', '#ffd43b', '#5ccf6a', '#4fd8ff', '#7a5aff']
    for i, col in enumerate(cols):
        y0 = 200 + i*28
        T.stroke([(-50, y0), (760, 500)], lw=10, col=col)
    for (x, y, r, a) in ((820, 520, 70, 0.3), (980, 430, 50, 1.0), (1000, 640, 60, 2.0), (1150, 540, 55, 0.6)):
        flake(T, x, y, r, t, 'plate', 1.0, a + 0.2*t, glow=False)
    k = ease((u - 1.0)/1.0)
    for i in range(7):
        a = -0.9 + i*0.3
        T.stroke([(1000, 540), (1000 + 900*k*math.cos(a), 540 + 900*k*math.sin(a))], lw=14, col='#ffffff', alpha=0.85)
    label(c, 'ALL COLOURS BOUNCE', W/2, 110, 84, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.2: label(c, '= WHITE', 1500, 870, 110, GOLD, 0, back((u - 2.2)/0.3, 1.5))

def sh_air(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    T.shape(ellipse_pts(1500, 860, 360, 200, 40, math.pi, 2*math.pi) + [(1860, 860), (1140, 860)], '#ffffff', shadow='#d8e8f6', shade_dir=(0, 1), shade_w=0.3, lw=7)
    _r = random.Random(4)
    for i in range(30):
        T.dot(1500 + _r.uniform(-280, 280), 860 - _r.uniform(20, 170), 12, '#9fd8ff')
    label(c, '90–95%', 720, 470, 210, SKYB, 0, back((u - 0.3)/0.3, 1.6))
    label(c, 'AIR!', 720, 680, 120, '#ffffff', 0, back((u - 0.9)/0.3, 1.5))
    label(c, 'FRESH SNOW IS MOSTLY...', W/2, 110, 74, '#ffffff', 0, back((u - 0.1)/0.3, 1.5), FONT, 9)

def sh_snowman(T, t, t0):
    kiko_r(lambda T, t, u: snowman(T, 1500, 560, 0.7, t), 'RUDE!', RED, brow=-0.7, sm=-0.6, er=46, look=(-0.6, -0.3), armF=((-160, -120), 40))(T, t, t0)

def sh_fall(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); cloud_scene(T, t, '#5a7ad0', '#e0ecff', 0.5)
    y = 200 + 90*u
    flake(T, 760, y, 140, t, 'dendrite', 1.0, 0.2*t + 0.2*math.sin(t*1.5))
    tick_meter(T, c, 1500, 420, 170, 0.25, MINT, '1–4 MPH')
    clock(T, c, 1500, 690, 100, 12, (u*0.08) % 1, GOLD)
    label(c, '~1 HOUR DOWN', 1500, 870, 64, GOLD, 0, back((u - 2.4)/0.3, 1.5))
    label(c, 'SLOW!', 560, 110, 110, '#ffffff', -0.03, back((u - 0.3)/0.3, 1.5))

def sh_relax(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); cloud_scene(T, t, '#5a7ad0', '#e0ecff', 2.0)
    flake(T, 960, 720 + 15*math.sin(t*1.2), 300, t, 'dendrite', 1.0, 0.0)
    kiko_at(T, t, 960, 720 + 15*math.sin(t*1.2) + 20, 0.6, face=1, look=(0.2, -0.5), brow=0.3, sm=1.0, er=40, lid=0.4, armF=((-120, -380), 40), armB=((120, -380), -40))
    kin(c, t, 'AN HOUR-LONG RIDE', t0 + 0.6, W/2, 140, 96, MINT, -0.02)

# ---------------- chapter 9: biggest wow
def sh_quint(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    flake(T, 1600, 820, 150, t, 'dendrite', 1.0, 0.1*t)
    label(c, '1,000,000,000,000,000,000', W/2, 420, 96, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    label(c, 'WATER MOLECULES IN ONE FLAKE', W/2, 580, 62, '#ffffff', 0, back((u - 1.0)/0.3, 1.5), FONT, 9)
    label(c, 'A QUINTILLION', W/2, 160, 120, SKYB, 0, back((u - 0.1)/0.3, 1.5))
    if u > 3.8: label(c, 'MAYBE 10x MORE!', 560, 860, 80, PINK, -0.05, back((u - 3.8)/0.3, 1.5))

def sh_onetiny(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 60 + 20*math.sin(t*3), t, 'dendrite', 1.0, 0.3*t), 'IN ONE FLAKE?!', GOLD, brow=0.9, sm=-0.5, o=1.0, er=56,
           look=(-0.6, -0.6), jit=jitter(t0, 3))(T, t, t0)

def sh_septillion(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 - 0.3*ease(u/4.0)
    cam(T, 960, 540, z); space(T, t)
    earth(T, 960, 640, 300, t)
    _r = random.Random(17)
    for i in range(80):
        a = _r.uniform(0, 6.28); d = _r.uniform(320, 520) - ((t*60 + i*13) % 160)
        T.dot(960 + d*math.cos(a), 640 + d*math.sin(a), 6, '#ffffff')
    cam(T, 960, 540, 1.0)
    label(c, '1,000,000,000,000,000,000,000,000', W/2, 150, 74, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    label(c, 'SNOW CRYSTALS EVERY YEAR', W/2, 260, 60, '#ffffff', 0, back((u - 0.9)/0.3, 1.5), FONT, 9)
    if u > 2.8: label(c, 'A TRILLION TRILLION', W/2, 870, 90, SKYB, 0, back((u - 2.8)/0.3, 1.5))

def sh_counting(T, t, t0):
    kiko_r(lambda T, t, u: falling(T, t, 'star', 10, 90, (14, 24), 21, 1300, 600, 60, 520), "WHO'S COUNTING?!", PINK, brow=0.6, sm=0.6, er=50, look=(-0.6, -0.6),
           armF=((-160, -220), 30))(T, t, t0)

def sh_twelve(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); cloud_scene(T, t, '#2f4a9a', '#b8d0f6')
    k = ease((u - 0.3)/2.0)
    if k < 0.98:
        flake(T, 960 - 380*(1 - k), 560, 220, t, 'star', 1.0, 0.0)
        flake(T, 960 + 380*(1 - k), 560, 220, t, 'star', 1.0, math.pi/6)
    else:
        flash(c, t, t0 + 2.3)
        flake(T, 960, 560, 260, t, 'twelve', 1.0, 0.1*(t - t0))
    label(c, '2 CRYSTALS JOINED', W/2, 110, 84, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.4: label(c, '12-SIDED SNOWFLAKE!', W/2, 870, 100, GOLD, 0, back((u - 2.4)/0.3, 1.5))

def sh_tri(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    flake(T, 520, 500, 230, t, 'tri', ease((u - 0.2)/0.6), 0.1*math.sin(t))
    label(c, 'TRIANGLE CRYSTALS: REAL', 520, 860, 62, MINT, 0, back((u - 0.6)/0.3, 1.5))
    for i, n in enumerate(('4', '5', '8')):
        x = 1180 + i*240
        label(c, n, x, 500, 170, '#ffffff', 0, back((u - 1.6 - i*0.3)/0.3, 1.5))
        kk = ease((u - 2.8 - i*0.2)/0.25)
        if kk > 0: T.stroke([(x - 90, 410), (x - 90 + 180*kk, 410 + 180*kk)], lw=22, col=RED)
    label(c, 'NEVER 4, 5 OR 8 SIDES', 1420, 860, 62, RED, 0, back((u - 3.0)/0.3, 1.5))

def sh_wantone(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 110, t, 'twelve', 1.0, 0.2*t), 'I WANT ONE!', GOLD, brow=0.9, sm=1.0, er=54,
           armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_1887(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); snow_ground(T, t, '#6a8ad0', '#d6e6ff')
    k = ease((u - 0.3)/1.5)
    flake(T, 760, 360 + 60*math.sin(t*0.8), 120 + 250*k, t, 'dendrite', 1.0, 0.1*t)
    T.shape(rect(1300, 300, 80, 560), GOLD, lw=6)
    for i in range(16): T.stroke([(1300, 300 + i*35), (1330 + (i % 4 == 0)*20, 300 + i*35)], lw=4)
    label(c, '15 IN (38 cm)?!', 1340, 230, 80, GOLD, 0, back((u - 1.2)/0.3, 1.5))
    label(c, 'MONTANA, 1887', 560, 870, 86, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))

def sh_clump(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    _r = random.Random(8)
    for i in range(26):
        flake(T, 600 + _r.uniform(-230, 230), 520 + _r.uniform(-200, 200), _r.uniform(40, 70), t, _r.choice(['star', 'plate', 'dendrite']), 1.0, _r.uniform(0, 6), glow=False)
    if u > 0.6: stamp(c, 'NO PHOTO', 600, 520, (u - 0.6)/0.3, RED, -0.15, 110)
    label(c, 'PROBABLY A CLUMP', 600, 900, 70, '#ffffff', 0, back((u - 1.4)/0.3, 1.5))
    flake(T, 1450, 500, 110, t, 'dendrite', ease((u - 2.6)/0.5), 0.1*t)
    if u > 2.8:
        label(c, 'ONE CRYSTAL:', 1450, 760, 64, '#ffffff', 0, back((u - 2.8)/0.3, 1.5), FONT, 9)
        label(c, 'A FEW mm', 1450, 880, 90, SKYB, 0, back((u - 3.0)/0.3, 1.5))

def sh_snowball(T, t, t0):
    kiko_r(lambda T, t, u: T.shape(ellipse_pts(1500, 300, 120, 115, 30), '#ffffff', shadow='#d8e8f6', shade_dir=(1, 0.3), shade_w=0.3, lw=7),
           'BEST SNOWBALL!', SKYB, brow=0.9, sm=1.0, er=52, armF=((-120, -260), 10))(T, t, t0)

# ---------------- chapter 10: recap
def recap2(items, title=None, kinds=None):
    def f(T, t, t0):
        u = t - t0; c = T.c
        stat_bg2(T, t, u)
        for i, (txt, col) in enumerate(items):
            label(c, txt, W/2, 330 + i*170, 76, col, 0, back((u - 0.3 - i*1.2)/0.3, 1.5))
        if title: label(c, title, W/2, 130, 100, MINT, 0, back(u/0.3, 1.5))
    return f

sh_r1 = recap2([('DUST SPECK', '#ffffff'), ('VAPOUR > ICE', SKYB)], 'RECAP')
sh_r2 = recap2([('6 SIDES = MOLECULES', MINT), ('ARMS GROW AT CORNERS', '#ffffff'), ('TEMPERATURE PICKS THE SHAPE', GOLD)])

def sh_r3(T, t, t0):
    u = t - t0; c = T.c
    stat_bg2(T, t, u)
    for i, (kind, tc, col) in enumerate((('plate', '-2°C', MINT), ('needle', '-5°C', SKYB), ('dendrite', '-15°C', GOLD))):
        k = ease((u - 0.2 - i*1.1)/0.4)
        flake(T, 400 + i*560, 500, 170, t, kind, k, 0.2*t if kind != 'needle' else 0.6)
        label(c, tc, 400 + i*560, 800, 86, col, 0, back((u - 0.3 - i*1.1)/0.3, 1.5))

def sh_glove(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.04 + 0.01*u); snow_ground(T, t)
    falling(T, t, 'star', 16, 60, (10, 22), 2)
    kiko_at(T, t, 1250, FLOOR + 230, 0.85, look=(-0.8, -0.3), brow=0.6, sm=1.0, er=48, armF=((-200, -140), 20))
    T.shape(ellipse_pts(1055, 640, 70, 52, 24), '#ff4fa3', lw=7)
    flake(T, 1055, 560, 70, t, 'dendrite', 1.0, 0.2*t)
    label(c, 'READ THE SKY!', 560, 160, 110, GOLD, -0.03, back((u - 0.5)/0.3, 1.5))

def sh_poll(T, t, t0):
    sh_end(T, t, t0, poll=('A: PERFECT STAR', 'B: 12-SIDED'), poll_t=(2.4, 4.4),
           prop=lambda T, t, u: (flake(T, 160, 170, 60, t, 'dendrite', 1.0, 0.2*t), flake(T, 1770, 170, 60, t, 'twelve', 1.0, -0.2*t)))

def sh_pick_b(T, t, t0):
    kiko_r(lambda T, t, u: flake(T, 1500, 280, 110, t, 'twelve', 1.0, 0.2*t), 'B! 12-SIDED!', SKYB, par=True, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4),
           armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

# ---------------- assembly
def punch(fn, z=1.12, dx=0.0):
    def g(T, t, t0):
        c = T.c; c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 + dx, -H/2)
        fn(T, t, t0); c.restore()
    return g

SHOT_BY_LINE = [
    sh_o1, sh_o2, sh_o3, sh_o4, sh_o5, sh_o6,
    sh_speck, sh_supercool, sh_cheat, sh_vapour, sh_gas_ice, sh_thin_air,
    sh_why6, sh_molecule, sh_bonds, sh_honey, sh_beehive, sh_prism, sh_alldown,
    sh_plain, sh_corners, sh_branch, sh_pointy, sh_trees, sh_match, sh_travel, sh_change,
    sh_ride, sh_stop1, sh_coins, sh_stop2, sh_hair, sh_flips, sh_rehook,
    sh_stop3, sh_damp, sh_dendrite, sh_magic, sh_drydamp, sh_stop4, sh_diaryk, sh_diary,
    sh_1885, sh_5000, sh_fingers, sh_lab, sh_bunny, sh_letters,
    sh_whywhite, sh_white, sh_air, sh_snowman, sh_fall, sh_relax,
    sh_quint, sh_onetiny, sh_septillion, sh_counting, sh_twelve, sh_tri, sh_wantone, sh_1887, sh_clump, sh_snowball,
    sh_r1, sh_r2, sh_r3, sh_glove, sh_poll, sh_pick_b, None,
]
NO_PUNCH = {sh_o1, sh_o3, sh_o5, sh_o6, sh_speck, sh_gas_ice, sh_molecule, sh_bonds, sh_honey, sh_prism, sh_alldown, sh_corners, sh_branch,
            sh_trees, sh_travel, sh_change, sh_ride, sh_stop1, sh_stop2, sh_stop3, sh_stop4, sh_flips, sh_rehook, sh_damp, sh_dendrite,
            sh_drydamp, sh_diary, sh_1885, sh_5000, sh_lab, sh_letters, sh_white, sh_air, sh_fall, sh_relax, sh_quint, sh_septillion,
            sh_twelve, sh_tri, sh_1887, sh_clump, sh_r1, sh_r2, sh_r3, sh_glove, sh_poll, sh_o2, sh_supercool, sh_vapour}

def shots(LK):
    assert len(SHOT_BY_LINE) == len(LINES), (len(SHOT_BY_LINE), len(LINES))
    EDL = []
    for i, fn in enumerate(SHOT_BY_LINE):
        if fn is None:
            f0 = lambda T, t, a=S(i - 2): sh_poll(T, t, a - 0.12)
            EDL.append((L(i), f0)); continue
        t0 = 0.0 if i == 0 else L(i)
        EDL.append((t0, (lambda T, t, f=fn, a=t0: f(T, t, a))))
        dur = (S(i + 1) if i + 1 < len(LINES) else TOTAL) - t0
        if dur > 5.5:
            tm = t0 + dur/2
            g = punch(fn, 1.14, 60) if fn not in NO_PUNCH else punch(fn, 1.06, -30)
            EDL.append((tm, (lambda T, t, f=g, a=t0: f(T, t, a))))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 560, 560, '#2a5ac0', '#0b1430')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    for (x, y, r, ph) in STARS[:60]: T.dot(x % 1920, y % 1080, r*1.5, '#ffffff')
    flake(T, 560, 600, 400, 0.0, 'dendrite', 1.0, 0.05)
    draw_kiko(T, dict(t=3.0, x=1520, y=1560, s=1.35, face=-1, look=(-0.7, -0.5), brow=0.9, sm=-0.9, o=1.0, er=54, armF=((-60, -260), 10), armB=((60, -260), -10)))
    big_text(c, 'PERFECT', 1420, 160, 160, max_w=900)
    big_text(c, 'SNOWFLAKE?!', 1420, 330, 150, hl=0, hl_col='#4fd8ff', max_w=900)
    emoji_burst(c, 1000, 880, 170, '-15°C!', '#ffd43b', -0.1)
