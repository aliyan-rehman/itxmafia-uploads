"""LONG08 - The WEIRDEST planets in the universe (16:9 DEEP DIVE, search-first title from FORMATS.md 4c 'interesting planets in the universe')
Research gate (2026-12-03): curiosity 5, relatable 3, visual 5, certainty 4, freshness 4 = 21/25 (fresh angle: a ranked tour of
real, NASA-measured exoplanets hosted by Nova and Kiko, with an honest diamond-planet myth check, a parallel-world sky test for
giant rings, and trillions of sunless rogue planets as the final wow).
Facts and sources (2+ each):
- 6,000+ confirmed exoplanets (NASA tally, Sept 2025) (NASA / JPL; Caltech IPAC NASA Exoplanet Archive; Live Science).
- Transit method: a planet crossing its star dims it slightly (NASA Science; ESA).
- HD 189733 b: 63 light-years away; Hubble 2013 measured a deep cobalt-blue colour; dayside nearly 2,000 F; silicate glass
  may rain sideways in ~4,500 mph winds (NASA Hubble release 2013 'true blue planet'; NASA 'Rains of Terror'; Scientific American).
- WASP-76 b: tidally locked; dayside above 2,400 C (4,350 F) vaporises iron; iron condenses and rains on the night side
  (Univ. of Geneva / Ehrenreich et al. 2020, Nature; Space.com 2024; ESO).
- TrES-2 b: reflects less than 1% of light, darker than coal or black acrylic paint, faint red glow, ~750 ly
  (Harvard CfA 2011, Kipping & Spiegel; National Geographic 2011).
- 55 Cancri e: ~1.9 Earth widths, ~41 ly, year < 18 h, likely lava ocean, JWST 2024 signs of an atmosphere (Space.com 2024;
  Eos/AGU 2024; Hu et al. 2024 Nature). 'Diamond planet' idea from 2012, later studies doubt it (Wikipedia 55 Cancri e;
  Space.com).
- First confirmed exoplanets 1992 orbit pulsar PSR B1257+12 (Wolszczan & Frail; Penn State; Scientific American; Space.com).
- WASP-12 b: about twice Jupiter's size, egg-shaped by tides, year about 1 Earth day, orbit shrinking, destroyed in ~3 million
  years (Princeton / Yee et al. 2020; Space.com 2024; NASA 'It's a star-eat-planet world').
- J1407 b: 30+ rings, ~120 million km across, 100-200x Saturn's rings, 'many times larger than the full moon' if Saturn had
  them (Univ. of Rochester 2015; Leiden University 2015; NASA Exoplanets).
- Rogue planets likely outnumber the Milky Way's hundreds of billions of stars, likely trillions; Roman telescope should reveal
  hundreds (NASA Roman mission page 2026; Space.com rogue planets guide).
- Earth: only known world with life (NASA).
Original cast only. No brands. Hedged where science is unsure ('scientists think', 'may')."""
LINES = [
 # 1 cold open + how we find them
 {"who": "KIKO", "text": "Nova, what's the weirdest planet out there?", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "On one planet, it may rain glass. Sideways. On another, it rains melted iron.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "One is blacker than coal. And some planets have no sun at all.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "Okay. I need to see ALL of these.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "By the end, you'll know the weirdest planet of all. But first, how do we even find them?", "gap": 0.6, "ch": 1},
 {"who": "NOVA", "text": "Planets around other stars are called exoplanets. In 2025, NASA's count passed six thousand.", "gap": 0.3, "ch": 1,
  "cap": "Planets around other stars are called exoplanets. In 2025, NASA's count passed 6,000."},
 {"who": "KIKO", "text": "Six thousand? But they're way too far to see!", "gap": 0.3, "ch": 1, "cap": "6,000? But they're way too far to see!"},
 {"who": "NOVA", "text": "Most are found by their shadow. When a planet passes in front of its star, the star dims a tiny bit.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "That little dip tells us the planet is there, and how big it is.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "Like spotting a fly crossing a street light.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "A very, very far away street light. Now, let's visit the weird ones.", "gap": 0.8, "ch": 1},
 # 2 glass rain
 {"who": "NOVA", "text": "Weird planet number one. A giant gas world called HD one eight nine seven three three b. It's sixty three light years away.", "gap": 0.3, "ch": 2,
  "cap": "Weird planet #1: a giant gas world called HD 189733 b. It's 63 light-years away."},
 {"who": "NOVA", "text": "In twenty thirteen, the Hubble telescope measured its colour. It's a deep cobalt blue.", "gap": 0.3, "ch": 2,
  "cap": "In 2013, the Hubble telescope measured its colour. It's a deep cobalt blue."},
 {"who": "KIKO", "text": "Blue like Earth! Oceans? Beaches?", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "No oceans. The blue comes from its hazy air. And the day side is nearly two thousand degrees Fahrenheit.", "gap": 0.3, "ch": 2,
  "cap": "No oceans. The blue comes from its hazy air. And the day side is nearly 2,000°F (about 1,100°C)."},
 {"who": "NOVA", "text": "Scientists think tiny drops of glass may form in that air...", "gap": 0.2, "ch": 2},
 {"who": "NOVA", "text": "and blow sideways, in winds of about four thousand five hundred miles an hour.", "gap": 0.3, "ch": 2,
  "cap": "...and blow sideways, in winds of about 4,500 mph (7,200 km/h)."},
 {"who": "KIKO", "text": "Sideways glass rain? Umbrellas are useless!", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Totally useless. And that's only planet number one.", "gap": 0.8, "ch": 2},
 # 3 iron rain
 {"who": "NOVA", "text": "Weird planet number two. WASP seventy six b.", "gap": 0.3, "ch": 3, "cap": "Weird planet #2: WASP-76b."},
 {"who": "NOVA", "text": "It always shows the same face to its star. One side has endless day. The other side, endless night.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "The day side is hotter than two thousand four hundred degrees Celsius. Hot enough to turn iron into a gas.", "gap": 0.3, "ch": 3,
  "cap": "The day side is hotter than 2,400°C (4,350°F). Hot enough to turn iron into a gas."},
 {"who": "KIKO", "text": "Iron... as a gas?!", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Yep. Strong winds carry that iron gas around to the cooler night side...", "gap": 0.2, "ch": 3},
 {"who": "NOVA", "text": "where it cools down, and falls as rain. Drops of melted iron.", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "So it rains metal every night. Worst weather report ever.", "gap": 0.8, "ch": 3},
 # 4 darkest
 {"who": "NOVA", "text": "Weird planet number three. TrES two b. The darkest planet ever found.", "gap": 0.3, "ch": 4,
  "cap": "Weird planet #3: TrES-2b. The darkest planet ever found."},
 {"who": "NOVA", "text": "It reflects less than one percent of the light that hits it.", "gap": 0.3, "ch": 4, "cap": "It reflects less than 1% of the light that hits it."},
 {"who": "NOVA", "text": "That's darker than coal. Even darker than black paint.", "gap": 0.3, "ch": 4},
 {"who": "KIKO", "text": "So it's basically invisible?", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Almost! But it's so hot, it gives off a faint red glow. Like the last coal in a campfire.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "And scientists still aren't sure what makes it so dark.", "gap": 0.3, "ch": 4},
 {"who": "KIKO", "text": "A mystery planet. Spooky. I like it.", "gap": 0.8, "ch": 4},
 # 5 lava world + diamond myth + re-hook
 {"who": "NOVA", "text": "Weird planet number four. Fifty five Cancri e. A rocky world almost twice as wide as Earth.", "gap": 0.3, "ch": 5,
  "cap": "Weird planet #4: 55 Cancri e. A rocky world almost twice as wide as Earth."},
 {"who": "NOVA", "text": "It orbits so close to its star that one year there lasts less than eighteen hours.", "gap": 0.3, "ch": 5,
  "cap": "It orbits so close to its star that one year there lasts less than 18 hours."},
 {"who": "KIKO", "text": "A birthday every eighteen hours? I'm in!", "gap": 0.3, "ch": 5, "cap": "A birthday every 18 hours? I'm in!"},
 {"who": "NOVA", "text": "Ha! But its surface is probably covered in an ocean of lava.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "In twenty twenty four, the James Webb telescope found signs of an atmosphere. Maybe gas bubbling out of that lava.", "gap": 0.3, "ch": 5,
  "cap": "In 2024, the James Webb telescope found signs of an atmosphere. Maybe gas bubbling out of that lava."},
 {"who": "KIKO", "text": "Wait. I heard it's a planet made of DIAMOND!", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Some scientists suggested that in twenty twelve. But newer studies doubt it. So, probably a myth.", "gap": 0.3, "ch": 5,
  "cap": "Some scientists suggested that in 2012. But newer studies doubt it. So, probably a myth."},
 {"who": "KIKO", "text": "Aww. No diamond birthday.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "But the weirdest part is still coming. One of these planets is being eaten.", "gap": 0.8, "ch": 5},
 # 6 pulsar planets
 {"who": "NOVA", "text": "First, a strange piece of history. The first planets ever confirmed around another star were found in nineteen ninety two.", "gap": 0.3, "ch": 6,
  "cap": "First, a strange piece of history. The first planets ever confirmed around another star were found in 1992."},
 {"who": "NOVA", "text": "And they don't orbit a normal star. They orbit a pulsar. The tiny, spinning leftover of a star that exploded.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "A pulsar sweeps beams of radiation through space, like a lighthouse, many times every second.", "gap": 0.3, "ch": 6},
 {"who": "KIKO", "text": "Planets around a dead star? That's like a party after the lights go out.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "Exactly. Nobody expected the very first ones to be there.", "gap": 0.8, "ch": 6},
 # 7 eaten
 {"who": "NOVA", "text": "Now, the planet being eaten. WASP twelve b.", "gap": 0.3, "ch": 7, "cap": "Now, the planet being eaten: WASP-12b."},
 {"who": "NOVA", "text": "It's a gas giant about twice the size of Jupiter, so close to its star that its whole year is about one Earth day.", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "The star's gravity pulls so hard that the planet is stretched into an egg shape.", "gap": 0.3, "ch": 7},
 {"who": "KIKO", "text": "An egg planet!", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "And its orbit is slowly shrinking. It's spiralling in, closer and closer.", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "Scientists estimate the star will destroy it in about three million years.", "gap": 0.3, "ch": 7,
  "cap": "Scientists estimate the star will destroy it in about 3 million years."},
 {"who": "KIKO", "text": "Three million years? Phew. I have time for lunch.", "gap": 0.8, "ch": 7, "cap": "3 million years? Phew. I have time for lunch."},
 # 8 giant rings + parallel world sky
 {"who": "NOVA", "text": "Weird thing number six: the biggest rings ever found.", "gap": 0.3, "ch": 8, "cap": "Weird thing #6: the biggest rings ever found."},
 {"who": "NOVA", "text": "In twenty fifteen, astronomers studied an object called J fourteen oh seven b. It has more than thirty rings.", "gap": 0.3, "ch": 8,
  "cap": "In 2015, astronomers studied an object called J1407b. It has more than 30 rings."},
 {"who": "NOVA", "text": "Together they're about one hundred twenty million kilometres wide. Way more than a hundred times bigger than Saturn's rings.", "gap": 0.3, "ch": 8,
  "cap": "Together they're about 120 million km wide (75 million miles). Way more than 100 times bigger than Saturn's rings."},
 {"who": "KIKO", "text": "A hundred times?! Show me!", "gap": 0.3, "ch": 8, "cap": "100 times?! Show me!"},
 {"who": "NOVA", "text": "Let's test it. In our world, Saturn's rings are just a tiny dot in the night sky.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "But in this parallel world, Saturn has J fourteen oh seven b's rings. Look up.", "gap": 0.3, "ch": 8,
  "cap": "But in this parallel world, Saturn has J1407b's rings. Look up."},
 {"who": "NOVA", "text": "Astronomers say rings like that would fill our night sky, many times bigger than the full Moon.", "gap": 0.3, "ch": 8},
 {"who": "KIKO", "text": "Whoa. I would never go to sleep.", "gap": 0.8, "ch": 8},
 # 9 rogue planets (biggest wow)
 {"who": "NOVA", "text": "And now, the weirdest of the weird. Planets with no sun at all.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "They're called rogue planets. Many were probably flung out of their home star systems. Now they drift alone, in the dark.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "No sunrise? Ever?", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Never. Just endless night, drifting between the stars.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "And here's the wild part. Scientists think rogue planets may outnumber the stars in our galaxy.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "The Milky Way has hundreds of billions of stars. So there could be trillions of these lonely planets.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Trillions?! So there are planets floating around out there, right now, with no sun?", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Lots of them. NASA's new Roman space telescope is designed to find hundreds.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Spooky. But kind of beautiful.", "gap": 0.8, "ch": 9},
 # 10 recap + weirdest of all + poll
 {"who": "NOVA", "text": "Quick recap. Glass rain. Iron rain. A planet blacker than coal. A lava world with an eighteen hour year.", "gap": 0.3, "ch": 10,
  "cap": "Quick recap. Glass rain. Iron rain. A planet blacker than coal. A lava world with an 18-hour year."},
 {"who": "NOVA", "text": "Planets around a dead star. An egg planet being eaten. Giant rings. And trillions of planets with no sun.", "gap": 0.3, "ch": 10},
 {"who": "KIKO", "text": "So which one is the weirdest?", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Maybe this one. Earth. Out of more than six thousand worlds, it's still the only one where we know there's life.", "gap": 0.3, "ch": 10,
  "cap": "Maybe this one. Earth. Out of more than 6,000 worlds, it's still the only one where we know there's life."},
 {"who": "KIKO", "text": "Us! We're the weird ones!", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Your turn. With a magic spacesuit, which would you visit for one minute? The glass rain planet, or the giant rings?", "gap": 0.3, "ch": 10},
 {"who": "KIKO", "text": "The rings! Easy!", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Tell us in the comments. And to see how big space really is, watch our universe size comparison next. A new parallel world, every day.", "gap": 1.8, "ch": 10},
]
CHAPTERS = {1: 'The weirdest planet? (6,000 found)', 2: 'It rains GLASS sideways', 3: 'It rains IRON', 4: 'Blacker than coal',
            5: 'Lava world: a diamond planet?', 6: 'Planets around a dead star', 7: 'The planet being EATEN', 8: 'Rings 100x Saturn',
            9: 'Trillions of planets with no sun', 10: 'Recap + the weirdest of all'}
META = dict(id='long08_weirdest_planets', title='The WEIRDEST Planets in the Universe (Explained) \U0001F300',
    description=("The weirdest planets in the universe, explained with Nova and Kiko: real worlds that scientists have actually measured.\n"
                 "HD 189733 b, the cobalt-blue planet where glass may rain sideways in 4,500 mph winds. WASP-76b, where it rains melted iron. "
                 "TrES-2b, darker than coal (it reflects less than 1% of light). 55 Cancri e, a lava world with a year shorter than 18 hours "
                 "(is it really a diamond planet?). The first exoplanets ever confirmed (1992), orbiting a dead star. WASP-12b, an egg-shaped "
                 "planet being eaten by its star. J1407b's giant rings, more than 100 times bigger than Saturn's. And rogue planets with no sun "
                 "at all, maybe trillions of them in our galaxy.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NASA Science / Hubble (HD 189733 b, 2013); University of Geneva & Space.com (WASP-76b); Harvard CfA & National "
                 "Geographic (TrES-2b, 2011); Space.com & Eos (55 Cancri e, JWST 2024); Penn State & Scientific American (pulsar planets, 1992); "
                 "Princeton & Space.com (WASP-12b); University of Rochester & Leiden University (J1407b, 2015); NASA Roman mission & Space.com "
                 "(rogue planets); NASA/JPL (6,000 exoplanets).\n\n"
                 "#space #planets #exoplanets #science #swirlverse"),
    tags=['weirdest planets', 'weirdest planets in the universe', 'interesting planets in the universe', 'strange planets',
          'exoplanets', 'planet where it rains glass', 'iron rain planet', 'darkest planet', 'diamond planet', 'rogue planets',
          'space facts', 'science explained', 'swirlverse'])
THINK = (4, 5)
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

# ---------------- chapter 1: cold open + finding planets
def sh_c_glass(T, t, t0):
    u = t - t0; c = T.c
    z = 1.8*math.exp(-0.6*u) + 1.0
    cam(T, 960, 540, z); space(T, t)
    gas_planet(T, 960, 560, 340, COBALT, '#6f9bff', t=t)
    glass_rain(T, 400, 200, 1200, 700, t, 55)
    if u > 0.5: kin(c, t, 'WEIRDEST PLANET?', t0 + 0.5, W/2, 150, 100, GOLD, -0.02)

def sh_c_glass_iron(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.02*u); space(T, t)
    gas_planet(T, 520, 560, 260, COBALT, '#6f9bff', t=t); glass_rain(T, 200, 300, 650, 520, t, 30)
    if u > 2.2:
        gas_planet(T, 1420, 560, 260, '#7a3a2a', '#ff8a3d', t=t); iron_drops(T, 1180, 300, 480, 500, t, 22)
        label(c, 'IRON RAIN', 1420, 880, 76, ORNG, 0.02, back((u - 2.2)/0.3, 1.5))
    label(c, 'GLASS RAIN', 520, 880, 76, SKYB, -0.02, back((u - 0.3)/0.3, 1.5))

def sh_c_dark_rogue(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.02*u); space(T, t, drift=20)
    dark_planet(T, 520, 540, 230, t)
    label(c, 'BLACKER THAN COAL', 520, 880, 64, '#ff6f5a', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.0:
        T.shape(ellipse_pts(1420, 540, 200, 200, 40), '#4a4f7a', shadow='#2a2e4a', shade_dir=(1, 0.3), shade_w=0.4, lw=7)
        label(c, 'NO SUN?!', 1420, 880, 76, LILAC, 0.02, back((u - 2.0)/0.3, 1.5))

def sh_c_need(T, t, t0):
    def prop(T, t, u):
        gas_planet(T, 1360, 280, 70, COBALT, '#6f9bff', t=t); lava_planet(T, 1560, 300, 60, t); dark_planet(T, 1460, 450, 55, t)
    kiko_r(prop, 'ALL OF THEM!', GOLD, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 2))(T, t, t0)

def sh_c_promise(T, t, t0):
    def extra(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: (star(T, cx - 60, cy, 70, t), gas_planet(T, cx + 40 + 80*math.sin(t*0.8), cy + 20, 22, COBALT, '#6f9bff')))(T, t, u)
        kin(T.c, t, 'HOW DO WE FIND THEM?', t0 + 2.6, 960, 620, 64, MINT, 0.02)
    two_r(extra, kp=dict(brow=0.9, sm=0.8, er=48, look=(-0.6, -0.4)), np_=dict(brow=0.8, sm=0.8, armF=((-200, -200), 30)))(T, t, t0)

def sh_6000(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    _r = random.Random(5)
    n = int(clamp((u - 0.8)/3.0)*140)
    for i in range(n):
        x = _r.uniform(120, 1800); y = _r.uniform(330, 980)
        T.shape(ellipse_pts(x, y, 12, 12, 10), ('#4f7bff', '#ff8a3d', '#7dff9a', '#c9a7ff', '#f2c77a')[i % 5], lw=2)
    label(c, 'EXOPLANETS', W/2, 120, 90, LILAC, 0, back((u - 0.2)/0.3, 1.5))
    v = int(clamp((u - 0.8)/3.0)*6000)
    label(c, f'{v:,}+', W/2, 250, 120, GOLD, 0, 1.0 if u > 0.8 else 0)

def sh_too_far(T, t, t0):
    def prop(T, t, u):
        T.shape(ellipse_pts(1450, 320, 90, 90, 30), '#ffffff', lw=7); T.shape(ellipse_pts(1450, 320, 50, 50, 20), '#3a3f6b', lw=5)
        label(T.c, '?', 1450, 470, 90, PINK, 0, back((u - 0.4)/0.3, 1.5))
    kiko_r(prop, 'TOO FAR!', GOLD, brow=0.9, sm=-0.3, o=0.6, er=50, look=(-0.6, -0.4))(T, t, t0)

def sh_transit(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    star(T, 960, 420, 230, t)
    px = 520 + 900*clamp(u/5.5)
    gas_planet(T, px, 440, 48, '#1a1a2a', '#2a2a40')
    k = clamp(u/5.5)
    dim = 0.25 if 760 < px < 1160 else 0.0
    dip_graph(T, c, 560, 740, 800, 240, k)
    label(c, 'BRIGHTNESS', 960, 720, 40, '#ffffff', 0, 1.0, FONT, 8)
    if dim: kin(c, t, 'DIP!', t0 + 2.2, 1500, 300, 110, MINT, -0.04)

def sh_dip_size(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    label(c, 'BIGGER PLANET = BIGGER DIP', W/2, 140, 70, GOLD, 0, back((u - 0.2)/0.3, 1.5))
    for j, (r, d, col) in enumerate(((20, 0.15, MINT), (55, 0.45, PINK))):
        x0 = 260 + j*760
        k = clamp((u - 0.6 - j*1.0)/2.0)
        T.shape(rect(x0, 320, 640, 480), '#14203a', lw=6)
        pts = []
        for i in range(61):
            v = i/60
            if v > k: break
            pts.append((x0 + 20 + 600*v, 420 + (d*340 if 0.4 < v < 0.6 else 0)))
        if len(pts) > 1: T.stroke(pts, lw=8, col=col)
        T.shape(ellipse_pts(x0 + 320, 820, r, r, 20), col, lw=5)

def sh_fly(T, t, t0):
    def prop(T, t, u):
        T.stroke([(1450, 520), (1450, 260)], lw=12, col='#8e8aa8')
        T.glow(1450, 240, 50, '#fff2a8', ((1.8, 0.3), (1.0, 0.9)))
        fx = 1350 + 200*((u*0.5) % 1)
        T.dot(fx, 240, 8, '#222222')
        for s in (-1, 1): T.shape(ellipse_pts(fx + s*8, 230, 8, 5, 10), '#ffffff', lw=2, alpha=0.8)
    kiko_r(prop, 'A FLY?!', MINT, brow=0.6, sm=0.7, er=46, look=(-0.6, -0.4))(T, t, t0)

def sh_lets_go(T, t, t0):
    def extra(T, t, u):
        kin(T.c, t, "LET'S GO!", t0 + 1.8, 960, 300, 100, GOLD, -0.03)
    two_r(extra, kp=dict(brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10)), np_=dict(brow=0.8, sm=0.9, armF=((-200, -220), 30)))(T, t, t0)

# ---------------- chapter 2: glass rain
def planet_card(c, num, name, k):
    label(c, f'WEIRD PLANET #{num}', W/2, 110, 70, PINK, 0, back(k, 1.5))
    label(c, name, W/2, 200, 90, GOLD, 0, back(k - 0.6, 1.5))

def sh_hd_intro(T, t, t0):
    u = t - t0; c = T.c
    z = 0.95 + 1.2*math.exp(-0.6*u)
    cam(T, 960, 560, z); space(T, t)
    star(T, 300, 560, 120, t, '#ffcf7a', '#ff9f1c')
    gas_planet(T, 1150, 600, 240, COBALT, '#6f9bff', t=t)
    planet_card(c, 1, 'HD 189733 b', (u - 0.2)/0.3)
    if u > 3.5: label(c, '63 LIGHT-YEARS AWAY', W/2, 860, 60, '#ffffff', 0, back((u - 3.5)/0.3, 1.5), FONT, 10)

def sh_hubble_blue(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    hx, hy = 520, 560
    T.shape(rect(hx - 220, hy - 70, 380, 140), '#c9d2de', shadow='#9aa8b8', shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.shape(rect(hx + 160, hy - 60, 60, 120), '#3a3f6b', lw=6)
    for s in (-1, 1): T.shape(rect(hx - 120, hy + s*90 - (60 if s < 0 else 0), 220, 60), '#4f7bff', lw=5)
    k = ease((u - 1.0)/1.0)
    gas_planet(T, 1400, 540, 220, mixc('#8a8aa0', COBALT, k), mixc('#a0a0b0', '#6f9bff', k), t=t)
    label(c, 'HUBBLE, 2013', W/2, 130, 90, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if k > 0.9: kin(c, t, 'COBALT BLUE!', t0 + 2.2, 1400, 840, 80, SKYB, -0.03)

def sh_beaches(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1340, 380, 220, 80), '#f2d48a', lw=6)
        T.stroke([(1450, 380), (1450, 220)], lw=8, col='#7a5a3a')
        T.shape([(1350, 240), (1450, 170), (1550, 240)], PINK, lw=6)
    kiko_r(prop, 'BEACHES?', SKYB, brow=0.8, sm=1.0, er=48, look=(-0.6, -0.4), armF=((-60, -260), 10))(T, t, t0)

def sh_hot_blue(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    gas_planet(T, 700, 560, 300, COBALT, '#6f9bff', t=t)
    T.glow(560, 560, 200, '#ff8a3d', ((1.0, 0.22),))
    label(c, 'NO OCEANS', 700, 140, 80, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.8:
        T.shape(rect(1420, 250, 60, 460), '#ffffff', lw=7)
        h = 420*ease((u - 2.8)/1.2)
        T.flat(rect(1428, 702 - h, 44, h), RED)
        T.shape(ellipse_pts(1450, 740, 60, 60, 24), RED, lw=7)
        label(c, '~2,000°F', 1450, 860, 80, GOLD, 0, back((u - 3.4)/0.3, 1.5))

def sh_glass_form(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1a2a5a', '#2a3a73')
    label(c, 'TINY DROPS OF GLASS?', W/2, 130, 84, SKYB, 0, back((u - 0.2)/0.3, 1.5))
    _r = random.Random(3)
    n = int(clamp((u - 0.6)/2.0)*30)
    for i in range(n):
        x = _r.uniform(300, 1620); y = _r.uniform(320, 900)
        s = 1.0 + 0.2*math.sin(t*3 + i)
        T.shape([(x, y - 22*s), (x + 18*s, y), (x, y + 22*s), (x - 18*s, y)], '#dff8ff', lw=4)
        T.glow(x, y, 10, '#ffffff', ((1.5, 0.3),))
    if u > 2.4: label(c, 'SCIENTISTS THINK...', W/2, 860, 52, '#ffffff', 0, back((u - 2.4)/0.3, 1.5), FONT, 10)

def sh_sideways(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.15 + 0.02*u); space(T, t)
    gas_planet(T, 960, 1300, 1000, COBALT, '#6f9bff', t=t)
    glass_rain(T, -200, 100, 2400, 900, t*1.4, 90)
    kin(c, t, '4,500 MPH!', t0 + 0.6, W/2, 180, 130, GOLD, -0.03)
    if u > 2.0: label(c, '(7,200 km/h)', W/2, 300, 56, '#ffffff', 0, back((u - 2.0)/0.3, 1.5), FONT, 10)

def sh_umbrella(T, t, t0):
    def prop(T, t, u):
        a = 0.4 + 0.25*math.sin(t*6)
        cx, cy = 1450, 300
        pts = [(cx + 150*math.cos(math.pi + i*math.pi/10 + a*0.3), cy + 100*math.sin(math.pi + i*math.pi/10)) for i in range(11)]
        T.shape(pts, PINK, lw=6)
        T.stroke([(cx, cy), (cx + 20, cy + 200)], lw=8, col='#3a3f6b')
        glass_rain(T, 1250, 150, 400, 300, t*1.4, 12)
    kiko_r(prop, 'USELESS!', PINK, brow=-0.6, sm=-0.5, er=46, look=(-0.6, -0.4), jit=jitter(t0, 2))(T, t, t0)

def sh_only_one(T, t, t0):
    nova_r(None, '#1 OF 6...', GOLD, brow=0.8, sm=0.9, armF=((-150, -240), 20))(T, t, t0)

# ---------------- chapter 3: iron rain
def daynight(T, x, y, r, t, rain=False):
    T.shape(ellipse_pts(x, y, r, r, 60), '#2a1a3a', shadow='#140c20', shade_dir=(1, 0.3), shade_w=0.25, lw=8)
    c = T.c; c.save(); T._path(T.X(ellipse_pts(x, y, r, r, 60))); c.clip()
    T.flat(rect(x - r - 5, y - r - 5, r + 5, 2*r + 10), '#ff7a2a')
    T.glow(x - r*0.5, y, r*0.6, '#ffd43b', ((1.0, 0.5),))
    if rain: iron_drops(T, x + 20, y - r, r - 40, 2*r, t, 26)
    c.restore(); T.shape(ellipse_pts(x, y, r, r, 60), None, lw=8)

def sh_wasp76_intro(T, t, t0):
    u = t - t0; c = T.c
    z = 0.95 + 1.0*math.exp(-0.6*u)
    cam(T, 960, 560, z); space(T, t)
    star(T, 200, 600, 200, t, '#fff2c8', '#ffd43b')
    gas_planet(T, 1180, 620, 230, '#d96a3a', '#ffb07a', t=t)
    planet_card(c, 2, 'WASP-76b', (u - 0.2)/0.3)

def sh_locked(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    star(T, 160, 540, 140, t)
    daynight(T, 1100, 540, 280, t)
    label(c, 'ENDLESS DAY', 820, 150, 64, GOLD, 0, back((u - 1.2)/0.3, 1.5))
    label(c, 'ENDLESS NIGHT', 1500, 150, 64, LILAC, 0, back((u - 3.0)/0.3, 1.5))

def sh_2400(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#4a1f1f', '#5c2a2a')
    v = int(clamp((u - 0.3)/2.0)*2400)
    label(c, f'{v:,}°C+', W/2, 330, 170, ORNG, 0, 1.0)
    label(c, '(4,350°F)', W/2, 470, 60, '#ffffff', 0, back((u - 1.2)/0.3, 1.5), FONT, 10)
    if u > 3.0:
        T.shape(rect(800, 620, 320, 120), '#9aa0ad', lw=7)
        for k in range(4):
            x0 = 850 + k*70; ph = t*3 + k
            T.stroke([(x0 + 12*math.sin(ph + j), 600 - j*40) for j in range(5)], lw=8, col=ORNG, alpha=0.8)
        label(c, 'IRON -> GAS', W/2, 850, 80, GOLD, 0, back((u - 3.4)/0.3, 1.5))

def sh_iron_gas(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1370, 330, 160, 70), '#9aa0ad', lw=6)
        for k in range(3):
            x0 = 1410 + k*40
            T.stroke([(x0 + 10*math.sin(t*4 + k + j), 320 - j*35) for j in range(5)], lw=7, col=ORNG)
    kiko_r(prop, 'IRON GAS?!', ORNG, brow=0.9, sm=-0.5, o=0.9, er=54, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_winds(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    daynight(T, 960, 560, 340, t)
    for k in range(4):
        y = 360 + k*120; ph = ((t*0.6 + k*0.25) % 1)
        x = 700 + 500*ph
        T.stroke([(x - 120, y), (x, y)], lw=12, col='#ffb07a', alpha=0.9)
        T.shape([(x, y - 16), (x + 30, y), (x, y + 16)], '#ffb07a', lw=4)
    label(c, 'WINDS CARRY IRON ->', W/2, 120, 76, ORNG, 0, back((u - 0.3)/0.3, 1.5))

def sh_iron_rain(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.1 + 0.02*u)
    T.flat(rect(-2000, -2000, 6000, 5000), '#140c20')
    for (x, y, r, ph) in STARS[:80]: T.dot(x % 1920, (y % 600), r*0.7, '#ffffff')
    iron_drops(T, 0, -100, 1920, 1100, t, 70)
    T.shape(rect(-2000, 900, 6000, 600), '#2a1a2a', lw=8)
    kin(c, t, 'IT RAINS IRON!', t0 + 0.5, W/2, 160, 120, ORNG, -0.03)

def sh_weather(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1310, 200, 300, 220), '#14203a', lw=7)
        label(T.c, 'NIGHT:', 1460, 250, 40, '#ffffff', 0, 1.0, FONT, 8)
        T.shape(ellipse_pts(1460, 330, 30, 45, 12), ORNG, lw=5)
    kiko_r(prop, 'WORST FORECAST!', GOLD, brow=-0.6, sm=-0.4, er=46, look=(-0.6, -0.4), armF=((-150, -80), 40))(T, t, t0)

# ---------------- chapter 4: darkest
def sh_tres_intro(T, t, t0):
    u = t - t0; c = T.c
    z = 0.95 + 1.0*math.exp(-0.6*u)
    cam(T, 960, 560, z); space(T, t)
    star(T, 260, 600, 150, t)
    dark_planet(T, 1150, 620, 230, t)
    planet_card(c, 3, 'TrES-2b', (u - 0.2)/0.3)
    if u > 2.6: kin(c, t, 'DARKEST EVER!', t0 + 2.6, W/2, 860, 70, '#ff6f5a', 0.02)

def sh_1pct(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    dark_planet(T, 1250, 540, 220, t)
    for k in range(5):
        y = 380 + k*60; x = 200 + ((u*500 + k*130) % 820)
        T.stroke([(x - 90, y), (x, y)], lw=8, col='#fff2a8')
    if u > 1.0:
        T.stroke([(1000, 600), (700, 760)], lw=4, col='#fff2a8', alpha=0.6)
    label(c, '< 1% OF LIGHT', W/2, 140, 110, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    label(c, 'BOUNCES BACK', W/2, 260, 60, '#ffffff', 0, back((u - 0.8)/0.3, 1.5), FONT, 10)

def sh_coal(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#3a3a4a', '#4a4a5c')
    items = [('COAL', '#3a3a40'), ('BLACK PAINT', '#1e1e24'), ('TrES-2b', '#060508')]
    for i, (name, col) in enumerate(items):
        k = back((u - 0.3 - i*0.9)/0.3, 1.5)
        if k <= 0.01: continue
        x = 400 + i*560
        if i == 2: dark_planet(T, x, 520, 150*k, t)
        elif i == 0: T.shape([(x - 140*k, 600), (x - 100*k, 420), (x + 20*k, 380), (x + 140*k, 470), (x + 120*k, 620)], col, lw=7)
        else: T.shape(rect(x - 110*k, 400, 220*k, 240), col, lw=7)
        label(c, name, x, 800, 60, '#ffffff', 0, k, FONT, 9)
    if u > 3.2: kin(c, t, 'DARKEST!', t0 + 3.2, 1520, 230, 90, RED, -0.04)

def sh_invisible(T, t, t0):
    def prop(T, t, u):
        dark_planet(T, 1450, 320, 100, t, 0.2)
    kiko_r(prop, 'INVISIBLE?', LILAC, brow=0.7, sm=0.2, o=0.5, er=48, look=(-0.6, -0.4))(T, t, t0)

def sh_red_glow(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.02*u); T.flat(rect(-2000, -2000, 6000, 5000), '#05040a')
    dark_planet(T, 960, 560, 320, t, 1.0 + 1.5*ease((u - 0.6)/1.5))
    label(c, 'FAINT RED GLOW', W/2, 140, 90, '#ff6f5a', 0, back((u - 1.0)/0.3, 1.5))
    if u > 3.4:
        T.shape([(1580, 900), (1640, 820), (1720, 830), (1760, 900)], '#3a1a14', lw=5)
        T.glow(1670, 870, 40, '#ff3a2a', ((1.5, 0.3),))

def sh_mystery(T, t, t0):
    u = t - t0
    def prop(T, t, u):
        label(T.c, '???', 1400, 240, 140, LILAC, 0.05, back((u - 0.4)/0.3, 1.5))
    nova_r(prop, None, brow=-0.3, sm=0.2, armF=((-150, -200), 30), look=(0.6, -0.4))(T, t, t0)

def sh_spooky_like(T, t, t0):
    def prop(T, t, u):
        dark_planet(T, 1450, 320, 90, t, 1.2)
    kiko_r(prop, 'I LIKE IT!', MINT, brow=0.6, sm=1.0, er=46, look=(-0.6, -0.4), armF=((-60, -260), 10))(T, t, t0)

# ---------------- chapter 5: lava + diamond myth
def sh_cnc_intro(T, t, t0):
    u = t - t0; c = T.c
    z = 0.95 + 1.0*math.exp(-0.6*u)
    cam(T, 960, 560, z); space(T, t)
    star(T, 200, 600, 200, t, '#ffe28a', '#ffb02e')
    lava_planet(T, 1180, 620, 200, t)
    planet_card(c, 4, '55 CANCRI e', (u - 0.2)/0.3)
    if u > 3.0:
        earth(T, 1560, 860, 105, t)
        label(c, 'EARTH', 1560, 1010, 40, '#ffffff', 0, back((u - 3.0)/0.3, 1.5), FONT, 8)

def sh_18h(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    star(T, 960, 540, 170, t, '#ffe28a', '#ffb02e')
    a = u*1.6
    T.stroke(ellipse_pts(960, 540, 300, 120, 60) + [ellipse_pts(960, 540, 300, 120, 60)[0]], lw=4, col='#ffffff', alpha=0.4)
    lava_planet(T, 960 + 300*math.cos(a), 540 + 120*math.sin(a), 40, t)
    label(c, '1 YEAR < 18 HOURS', W/2, 140, 100, GOLD, 0, back((u - 0.4)/0.3, 1.5))

def sh_birthday(T, t, t0):
    def prop(T, t, u):
        cake(T, 1450, 470, 0.9, t=t)
        label(T.c, '18 H!', 1450, 220, 70, PINK, 0, back((u - 0.4)/0.3, 1.5))
    kiko_r(prop, None, brow=0.8, sm=1.0, er=48, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_lava_ocean(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.05 + 0.02*u)
    for i in range(6): T.flat(rect(-2000, -200 + i*110, 6000, 112), mixc('#1a0a14', '#7a2a14', i/5))
    star(T, 1500, 280, 260, t, '#ffe28a', '#ffb02e')
    T.flat(rect(-2000, 560, 6000, 1200), '#5a1a0a')
    for k in range(9):
        y = 600 + k*55
        T.stroke([(x, y + 10*math.sin(x*0.01 + t*2 + k)) for x in range(-100, 2100, 80)], lw=10, col=mixc('#ff5a1f', '#ffd43b', (k % 3)/2), alpha=0.85)
    label(c, 'AN OCEAN OF LAVA', W/2, 140, 100, ORNG, 0, back((u - 0.3)/0.3, 1.5))
    label(c, '(PROBABLY)', W/2, 250, 50, '#ffffff', 0, back((u - 0.8)/0.3, 1.5), FONT, 10)

def sh_webb(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    cx, cy = 520, 540
    for i in range(18):
        q, r_ = divmod(i, 6)
        hx = cx + (r_ - 2.5)*62 + (q % 2)*31; hy = cy + (q - 1)*54
        T.shape([(hx + 34*math.cos(a), hy + 34*math.sin(a)) for a in [k*math.pi/3 + math.pi/6 for k in range(6)]], '#ffcf5a', shadow='#d9a02a', shade_dir=(1, 0.5), shade_w=0.3, lw=4)
    T.shape([(cx - 300, cy + 140), (cx + 300, cy + 140), (cx + 240, cy + 200), (cx - 240, cy + 200)], '#c9a7ff', lw=5)
    lava_planet(T, 1400, 520, 190, t)
    T.glow(1400, 520, 190, '#c9d2de', ((1.35, 0.2*ease((u - 1.2)/1.5)),))
    label(c, 'JAMES WEBB, 2024', W/2, 130, 90, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 3.0: label(c, 'SIGNS OF AN ATMOSPHERE', 1400, 860, 54, '#ffffff', 0, back((u - 3.0)/0.3, 1.5), FONT, 10)

def diamond(T, x, y, s, col='#bff4ff'):
    T.shape([(x - 90*s, y - 30*s), (x - 50*s, y - 80*s), (x + 50*s, y - 80*s), (x + 90*s, y - 30*s), (x, y + 100*s)], col, shadow='#7fd8f0', shade_dir=(1, 0.2), shade_w=0.3, lw=6)
    T.stroke([(x - 90*s, y - 30*s), (x + 90*s, y - 30*s)], lw=4, col='#ffffff')

def sh_diamond_q(T, t, t0):
    def prop(T, t, u):
        diamond(T, 1450, 300, 1.2 + 0.05*math.sin(t*4))
        T.glow(1450, 280, 60, '#ffffff', ((1.5, 0.3),))
    kiko_r(prop, 'DIAMOND?!', SKYB, brow=0.9, sm=1.0, o=0.6, er=54, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 2))(T, t, t0)

def sh_myth(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a1f4a', '#3a2e63')
    lava_planet(T, 560, 560, 220, t)
    diamond(T, 1300, 520, 1.6)
    label(c, '2012: DIAMOND PLANET?', W/2, 130, 76, SKYB, 0, back((u - 0.3)/0.3, 1.5))
    if u > 3.0: label(c, 'NEWER STUDIES: DOUBT IT', W/2, 850, 64, '#ffffff', 0, back((u - 3.0)/0.3, 1.5))
    if u > 4.4: stamp(c, 'PROBABLY MYTH!', 1300, 520, (u - 4.4)/0.3, RED, -0.15, 96)

def sh_aww(T, t, t0):
    def prop(T, t, u):
        diamond(T, 1450, 330, 0.9, '#9aa0ad')
    kiko_r(prop, 'AWW...', LILAC, brow=-0.7, sm=-0.8, er=40, look=(-0.4, 0.2))(T, t, t0)

def sh_rehook(T, t, t0):
    u = t - t0
    def prop(T, t, u):
        egg_planet(T, 1430, 330, 70, t)
        star(T, 1600, 330, 60, t, '#fff2c8', '#ffd43b')
    nova_r(prop, None, brow=0.9, sm=0.9, armF=((-150, -240), 20), look=(0.9, -0.3))(T, t, t0)
    if u > 1.2:
        kin(T.c, t, 'WEIRDEST PART', t0 + 1.2, 1200, 560, 80, PINK, -0.04)
        kin(T.c, t, 'STILL COMING...', t0 + 1.6, 1200, 660, 64, '#ffffff', 0.03)

# ---------------- chapter 6: pulsar planets
def sh_1992(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f2a4a', '#2c3a63')
    label(c, 'THE FIRST CONFIRMED', W/2, 200, 70, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    label(c, 'EXOPLANETS', W/2, 300, 90, LILAC, 0, back((u - 0.6)/0.3, 1.5))
    v = int(1900 + clamp((u - 1.0)/1.8)*92)
    label(c, f'{v}', W/2, 560, 200, GOLD, 0, 1.0 if u > 1.0 else 0)

def sh_pulsar(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    pulsar(T, 960, 540, 40, t)
    for k, (R, r, col) in enumerate(((180, 12, '#9aa0ad'), (300, 22, '#c9a7ff'), (420, 22, '#7dd8ff'))):
        a = t*(0.6 - k*0.15) + k*2
        T.stroke(ellipse_pts(960, 540, R, R*0.4, 60) + [ellipse_pts(960, 540, R, R*0.4, 60)[0]], lw=3, col='#ffffff', alpha=0.3)
        T.shape(ellipse_pts(960 + R*math.cos(a), 540 + R*0.4*math.sin(a), r, r, 16), col, lw=4)
    label(c, 'A PULSAR', W/2, 130, 100, SKYB, 0, back((u - 0.4)/0.3, 1.5))
    if u > 2.8: label(c, 'LEFTOVER OF AN EXPLODED STAR', W/2, 860, 52, '#ffffff', 0, back((u - 2.8)/0.3, 1.5), FONT, 10)

def sh_lighthouse(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    pulsar(T, 960, 540, 60, t*3.0, 1400)
    label(c, 'LIKE A LIGHTHOUSE', W/2, 130, 90, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.2: kin(c, t, 'MANY TIMES A SECOND!', t0 + 2.2, W/2, 840, 70, GOLD, -0.02)

def sh_party(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1330, 200, 240, 260), '#14102a', lw=7)
        for i in range(5):
            T.shape([(1360 + i*45, 220), (1380 + i*45, 260), (1340 + i*45, 260)], (PINK, GOLD, MINT, SKYB, LILAC)[i], lw=3)
        T.shape(ellipse_pts(1450, 380, 30, 30, 16), '#e8f8ff', lw=5)
    kiko_r(prop, 'LIGHTS OUT PARTY!', LILAC, brow=0.6, sm=0.8, er=46, look=(-0.6, -0.4))(T, t, t0)

def sh_nobody(T, t, t0):
    def extra(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: pulsar(T, cx, cy, 20, t, R))(T, t, u)
        kin(T.c, t, 'SURPRISE!', t0 + 1.2, 960, 620, 72, GOLD, -0.03)
    two_r(extra, kp=dict(brow=0.8, sm=0.8, er=48), np_=dict(brow=0.7, sm=0.8))(T, t, t0)

# ---------------- chapter 7: eaten
def sh_wasp12_intro(T, t, t0):
    u = t - t0; c = T.c
    z = 0.95 + 1.0*math.exp(-0.6*u)
    cam(T, 960, 560, z); space(T, t)
    star(T, 520, 600, 260, t, '#fff2c8', '#ffd43b')
    egg_planet(T, 1260, 600, 120, t, 1.15)
    label(c, 'BEING EATEN?!', W/2, 110, 80, RED, 0, back((u - 0.2)/0.3, 1.5))
    label(c, 'WASP-12b', W/2, 210, 96, GOLD, 0, back((u - 0.8)/0.3, 1.5))

def sh_twice_jupiter(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    planet(T, 520, 560, 120, '#e0b48a', 'JUPITER')
    label(c, 'JUPITER', 520, 760, 50, '#ffffff', 0, back((u - 0.3)/0.3, 1.5), FONT, 9)
    k = back((u - 0.8)/0.4, 1.4)
    if k > 0.01:
        egg_planet(T, 1280, 560, 230*k, t, 1.0)
        label(c, 'WASP-12b: ~2x', 1280, 880, 64, GOLD, 0, k)
    if u > 3.6: kin(c, t, '1 YEAR = ~1 DAY', t0 + 3.6, W/2, 140, 90, PINK, -0.02)

def sh_egg(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    star(T, 420, 540, 280, t, '#fff2c8', '#ffd43b')
    st = 1.0 + 0.5*ease((u - 0.6)/2.0)
    egg_planet(T, 1260, 540, 170, t, st)
    for s in (-1, 1):
        T.stroke([(1260 + s*170*st + s*40, 540), (1260 + s*170*st + s*110, 540)], lw=10, col=GOLD)
        T.shape([(1260 + s*170*st + s*130, 540), (1260 + s*170*st + s*100, 515), (1260 + s*170*st + s*100, 565)], GOLD, lw=4)
    label(c, 'STRETCHED!', 1260, 160, 100, GOLD, 0, back((u - 1.2)/0.3, 1.5))

def sh_egg_kiko(T, t, t0):
    def prop(T, t, u):
        T.shape(ellipse_pts(1450, 320, 85, 110, 30), '#fff6d8', shadow='#e8d8b0', shade_dir=(1, 0.3), shade_w=0.25, lw=7)
    kiko_r(prop, 'EGG PLANET!', GOLD, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10))(T, t, t0)

def sh_spiral(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    star(T, 960, 540, 150, t, '#fff2c8', '#ffd43b')
    pts = []
    for i in range(120):
        a = i*0.18; R = 460 - i*2.4
        pts.append((960 + R*math.cos(a), 540 + R*0.55*math.sin(a)))
    T.stroke(pts, lw=4, col='#ffffff', alpha=0.4)
    j = int(clamp(u/6.0)*80)
    x, y = pts[j]
    egg_planet(T, x, y, 34, t, 1.3)
    T.stroke([(x, y), (960 + (x - 960)*0.4, 540 + (y - 540)*0.4)], lw=8, col='#c9a7ff', alpha=0.5)
    label(c, 'SPIRALLING IN...', W/2, 130, 90, PINK, 0, back((u - 0.3)/0.3, 1.5))

def sh_3m(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#4a1f1f', '#5c2a2a')
    v = clamp((u - 0.4)/2.0)*3
    label(c, f'~{v:.1f} MILLION YEARS', W/2, 420, 120, GOLD, 0, 1.0 if u > 0.4 else 0)
    label(c, 'UNTIL THE STAR DESTROYS IT', W/2, 580, 60, '#ffffff', 0, back((u - 1.4)/0.3, 1.5), FONT, 10)
    label(c, '(SCIENTISTS ESTIMATE)', W/2, 680, 46, '#ffd9a8', 0, back((u - 2.0)/0.3, 1.5), FONT, 10)

def sh_lunch(T, t, t0):
    def prop(T, t, u):
        burger(T, 1450, 380, 0.6)
    kiko_r(prop, 'LUNCH FIRST!', MINT, brow=0.6, sm=1.0, er=46, look=(-0.6, -0.4), armF=((-150, -100), 40))(T, t, t0)

# ---------------- chapter 8: rings
def sh_rings_intro(T, t, t0):
    u = t - t0; c = T.c
    z = 0.9 + 1.0*math.exp(-0.5*u)
    cam(T, 960, 560, z); space(T, t)
    rings(T, 960, 600, 760*ease((u - 0.2)/1.5) + 10, t)
    T.shape(ellipse_pts(960, 600, 30, 30, 20), '#c97a4a', lw=5)
    label(c, 'BIGGEST RINGS EVER', W/2, 130, 96, GOLD, 0, back((u - 0.4)/0.3, 1.5))

def sh_j1407(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    n = 3 + int(clamp((u - 0.6)/3.0)*30)
    rings(T, 960, 560, 720, t, n)
    T.shape(ellipse_pts(960, 560, 26, 26, 20), '#c97a4a', lw=5)
    label(c, 'J1407b (2015)', W/2, 120, 90, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 1.2: label(c, f'{min(n, 30)}+ RINGS', W/2, 860, 80, '#ffffff', 0, 1.0)

def sh_vs_saturn(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    rings(T, 1100, 560, 900, t, 14)
    planet(T, 300, 560, 26, '#f0d890', 'SATURN')
    label(c, 'SATURN', 300, 640, 40, '#ffffff', 0, back((u - 0.3)/0.3, 1.5), FONT, 8)
    label(c, '~120 MILLION KM', W/2, 130, 90, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    if u > 3.0: kin(c, t, '100x+ SATURN!', t0 + 3.0, W/2, 850, 100, PINK, -0.03)

def sh_show_me(T, t, t0):
    kiko_r(None, 'SHOW ME!', GOLD, brow=0.9, sm=0.9, o=0.6, er=52, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def night_street(T, t, par=False):
    for i in range(6): T.flat(rect(-1500, -1500 + (i > 0)*(1500 + i*120), 5000, (1500 + 120) if i == 0 else 122), mixc('#0b0a2a', '#2a2060' if not par else '#4a2a70', i/5))
    for (x, y, r, ph) in STARS[:90]: T.dot(x % 1920, (y % 640), r*0.7, '#ffffff')
    for (x, w, h, col) in ((-60, 300, 480, '#3a4f7a'), (280, 260, 380, '#5a4a6a'), (1300, 320, 520, '#4a3a5a'), (1660, 300, 420, '#3a5a6a')):
        T.shape(rect(x, FLOOR - h, w, h), col, lw=7)
        for wy in range(FLOOR - h + 50, FLOOR - 80, 110):
            for wx in (x + 40, x + w - 100): T.shape(rect(wx, wy, 60, 70), '#ffe9a8', lw=5)
    T.shape(rect(-1500, FLOOR, 5000, 1200), '#4a4660', lw=8)

def sh_our_sky(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); night_street(T, t)
    moon(T, 1500, 220, 50)
    T.dot(700, 260, 6, '#ffe9a8'); T.glow(700, 260, 10, '#ffe9a8', ((1.6, 0.4),))
    draw_kiko(T, kiko_talk(t, dict(x=980, y=FLOOR + 60, s=0.8, face=-1, look=(-0.4, -0.8), brow=0.5, sm=0.4, er=44)))
    label(c, 'OUR WORLD', W/2, 110, 70, MINT, 0, back((u - 0.2)/0.3, 1.5))
    if u > 1.6:
        T.stroke([(760, 330), (712, 272)], lw=6, col=GOLD)
        label(c, 'SATURN', 830, 360, 46, GOLD, 0, back((u - 1.6)/0.3, 1.5), FONT, 8)

def sh_par_sky(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.015*u); night_street(T, t, par=True)
    k = ease((u - 0.6)/2.0)
    rings(T, 900, 300, 1400*k + 20, t, 16, 0.28)
    T.shape(ellipse_pts(900, 300, 60*k + 6, 60*k + 6, 30), '#f0d890', lw=6)
    moon(T, 1600, 150, 40)
    draw_kiko(T, kiko_talk(t, dict(x=980, y=FLOOR + 60, s=0.8, face=-1, look=(-0.2, -0.9), brow=0.9, sm=0.2, o=0.9, er=52, armF=((-60, -260), 10))))
    tag(c, t, 'PARALLEL WORLD', t0 + 0.3, PINK)

def sh_fill_sky(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.05 - 0.02*u); night_street(T, t, par=True)
    rings(T, 900, 300, 1500, t, 16, 0.28)
    T.shape(ellipse_pts(900, 300, 66, 66, 30), '#f0d890', lw=6)
    moon(T, 1600, 150, 40)
    T.stroke([(1600, 230), (1600, 330)], lw=6, col='#ffffff')
    label(c, 'FULL MOON', 1600, 380, 44, '#ffffff', 0, back((u - 1.0)/0.3, 1.5), FONT, 8)
    kin(c, t, 'MANY TIMES BIGGER!', t0 + 2.4, W/2, 150, 84, GOLD, -0.02)

def sh_no_sleep(T, t, t0):
    def prop(T, t, u):
        rings(T, 1450, 300, 200, t, 8)
    kiko_r(prop, 'NO SLEEP!', GOLD, brow=0.9, sm=1.0, o=0.7, er=56, look=(-0.6, -0.5), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

# ---------------- chapter 9: rogue planets
def rogue(T, x, y, r, t):
    T.shape(ellipse_pts(x, y, r, r, 40), '#2a2e4a', shadow='#14162a', shade_dir=(1, 0.3), shade_w=0.45, lw=max(3, min(7, r*0.06)))
    T.shape(ellipse_pts(x - r*0.3, y - r*0.2, r*0.3, r*0.15, 16), '#3a3f6b', line=False)

def sh_no_sun(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 + 0.6*math.exp(-0.5*u)
    cam(T, 960, 540, z); space(T, t, drift=25)
    rogue(T, 960 + 30*math.sin(t*0.3), 560, 240, t)
    label(c, 'NO SUN AT ALL', W/2, 130, 100, LILAC, 0, back((u - 0.4)/0.3, 1.5))

def sh_flung(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    star(T, 360, 540, 90, t)
    for k, R in enumerate((180, 280)):
        a = t*0.8 + k*2
        T.shape(ellipse_pts(360 + R*math.cos(a), 540 + R*0.5*math.sin(a), 18, 18, 14), ('#4f7bff', '#f2c77a')[k], lw=4)
    m = ease((u - 1.0)/3.0)
    x = 600 + 1200*m; y = 420 - 140*m
    rogue(T, x, y, 40, t)
    if m > 0.05: T.stroke([(600, 420), (x - 50, y + 6)], lw=5, col='#ffffff', alpha=0.4)
    label(c, 'ROGUE PLANETS', W/2, 110, 96, LILAC, 0, back((u - 0.2)/0.3, 1.5))
    if u > 2.4: label(c, 'FLUNG OUT!', 1500, 840, 80, PINK, 0, back((u - 2.4)/0.3, 1.5))

def sh_no_sunrise(T, t, t0):
    def prop(T, t, u):
        T.flat(rect(1330, 200, 240, 240), '#0b0a2a')
        T.shape(rect(1330, 200, 240, 240), None, lw=7)
        rogue(T, 1450, 330, 60, t)
        T.stroke([(1340, 210), (1560, 430)], lw=12, col=RED)
    kiko_r(prop, 'NO SUNRISE?', LILAC, brow=0.6, sm=-0.4, o=0.5, er=48, look=(-0.6, -0.4))(T, t, t0)

def sh_drift(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.1 + 0.01*u); space(T, t, drift=60)
    rogue(T, 700 + 40*u, 600, 160, t)
    label(c, 'ENDLESS NIGHT', W/2, 140, 90, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))

def sh_outnumber(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f1a3a', '#2c2650')
    label(c, 'MORE ROGUE PLANETS', W/2, 130, 80, LILAC, 0, back((u - 0.3)/0.3, 1.5))
    label(c, 'THAN STARS?', W/2, 230, 80, GOLD, 0, back((u - 0.8)/0.3, 1.5))
    _r = random.Random(9)
    ns = int(clamp((u - 0.8)/2.0)*20); nr = int(clamp((u - 2.0)/2.0)*90)
    for i in range(ns): star(T, 260 + (i % 5)*90, 400 + (i//5)*100, 22, t)
    for i in range(nr): rogue(T, 840 + (i % 15)*62, 380 + (i//15)*80, 22, t)
    label(c, 'STARS', 440, 880, 50, '#ffffff', 0, back((u - 0.8)/0.3, 1.5), FONT, 8)
    label(c, 'ROGUE PLANETS', 1270, 880, 50, '#ffffff', 0, back((u - 2.0)/0.3, 1.5), FONT, 8)
    label(c, '(SCIENTISTS THINK)', W/2, 320, 42, '#ffd9a8', 0, back((u - 3.0)/0.3, 1.5), FONT, 9)

def sh_trillions(T, t, t0):
    u = t - t0; c = T.c
    z = 1.3*math.exp(-0.25*u) + 0.35
    cam(T, 960, 540, z); space(T, t)
    galaxy(T, 960, 540, 560, t, '#c9a7ff', tilt=0.5, spin=0.03)
    _r = random.Random(13)
    for i in range(200):
        x = _r.uniform(-1600, 3500); y = _r.uniform(-1300, 2400)
        rogue(T, x, y, _r.uniform(8, 22), t)
    label(c, 'HUNDREDS OF BILLIONS OF STARS', W/2, 120, 64, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 3.0: kin(c, t, 'TRILLIONS OF ROGUES?!', t0 + 3.0, W/2, 840, 100, GOLD, -0.03)

def sh_right_now(T, t, t0):
    def prop(T, t, u):
        rogue(T, 1450 + 30*math.sin(t), 320, 80, t)
    kiko_r(prop, 'RIGHT NOW?!', PINK, brow=0.9, sm=-0.5, o=1.0, er=56, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_roman(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    x, y = 620, 560
    T.shape(rect(x - 160, y - 200, 320, 360), '#c9d2de', shadow='#9aa8b8', shade_dir=(1, 0), shade_w=0.3, lw=7)
    T.shape(ellipse_pts(x, y - 200, 160, 50, 30), '#3a3f6b', lw=6)
    T.shape(rect(x - 420, y - 40, 240, 120), '#4f7bff', lw=5); T.shape(rect(x + 180, y - 40, 240, 120), '#4f7bff', lw=5)
    for i in range(int(clamp((u - 1.0)/3.0)*12)):
        rogue(T, 1200 + (i % 4)*150, 360 + (i//4)*150, 30, t)
        T.shape(ellipse_pts(1200 + (i % 4)*150, 360 + (i//4)*150, 48, 48, 20), None, lw=4)
    label(c, "NASA'S ROMAN TELESCOPE", W/2, 120, 76, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.4: label(c, 'TO FIND HUNDREDS', 1420, 860, 60, '#ffffff', 0, back((u - 2.4)/0.3, 1.5), FONT, 10)

def sh_beautiful(T, t, t0):
    def extra(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: rogue(T, cx + 30*math.sin(t*0.5), cy, 70, t))(T, t, u)
    two_r(extra, kp=dict(brow=0.5, sm=0.7, er=46, look=(-0.4, -0.6)), np_=dict(brow=0.5, sm=0.7, look=(0.4, -0.6)))(T, t, t0)

# ---------------- chapter 10: recap + poll
def sh_recap1(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    items = [(lambda x: (gas_planet(T, x, 520, 90, COBALT, '#6f9bff'), glass_rain(T, x - 120, 420, 240, 200, t, 8)), 'GLASS RAIN'),
             (lambda x: daynight(T, x, 520, 90, t, True), 'IRON RAIN'),
             (lambda x: dark_planet(T, x, 520, 90, t), 'BLACKER THAN COAL'),
             (lambda x: lava_planet(T, x, 520, 90, t), '18-HOUR YEAR')]
    for i, (dr, txt) in enumerate(items):
        k = clamp((u - i*1.2)/0.3)
        if k <= 0: continue
        x = 270 + i*460
        dr(x); label(c, txt, x, 700, 40, GOLD, 0, back(k, 1.5), FONT, 8)
    label(c, 'RECAP', W/2, 130, 100, MINT, 0, back(u/0.3, 1.5))

def sh_recap2(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    items = [(lambda x: pulsar(T, x, 520, 26, t, 140), 'DEAD-STAR PLANETS'), (lambda x: egg_planet(T, x, 520, 60, t), 'EGG PLANET'),
             (lambda x: rings(T, x, 520, 180, t, 8), 'GIANT RINGS'), (lambda x: rogue(T, x, 520, 80, t), 'NO SUN')]
    for i, (dr, txt) in enumerate(items):
        k = clamp((u - i*1.3)/0.3)
        if k <= 0: continue
        x = 270 + i*460
        dr(x); label(c, txt, x, 700, 40, GOLD, 0, back(k, 1.5), FONT, 8)

def sh_which(T, t, t0):
    kiko_r(None, 'WHICH ONE?', GOLD, brow=0.7, sm=0.3, er=48, look=(-0.6, -0.4), armF=((-120, -220), 20))(T, t, t0)

def sh_earth_life(T, t, t0):
    u = t - t0; c = T.c
    z = 1.6*math.exp(-0.5*u) + 0.95
    cam(T, 960, 560, z); space(T, t)
    earth(T, 960, 580, 300, t)
    label(c, 'EARTH', W/2, 110, 100, MINT, 0, back((u - 1.0)/0.3, 1.5))
    if u > 3.2: kin(c, t, 'THE ONLY KNOWN WORLD WITH LIFE', t0 + 3.2, W/2, 240, 60, GOLD, -0.01)

def sh_weird_ones(T, t, t0):
    def prop(T, t, u):
        earth(T, 1450, 320, 100, t)
    kiko_r(prop, "WE'RE WEIRD!", MINT, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_poll(T, t, t0):
    sh_end(T, t, t0, poll=('A: GLASS RAIN', 'B: GIANT RINGS'), poll_t=(3.4, 5.6))

def sh_pick_b(T, t, t0):
    kiko_r(None, 'B! RINGS!', '#3a8fd8', par=True, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

# ---------------- assembly
def punch(fn, z=1.12, dx=0.0):
    def g(T, t, t0):
        c = T.c; c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 + dx, -H/2)
        fn(T, t, t0); c.restore()
    return g

SHOT_BY_LINE = [
    sh_c_glass, sh_c_glass_iron, sh_c_dark_rogue, sh_c_need, sh_c_promise, sh_6000, sh_too_far, sh_transit, sh_dip_size, sh_fly, sh_lets_go,
    sh_hd_intro, sh_hubble_blue, sh_beaches, sh_hot_blue, sh_glass_form, sh_sideways, sh_umbrella, sh_only_one,
    sh_wasp76_intro, sh_locked, sh_2400, sh_iron_gas, sh_winds, sh_iron_rain, sh_weather,
    sh_tres_intro, sh_1pct, sh_coal, sh_invisible, sh_red_glow, sh_mystery, sh_spooky_like,
    sh_cnc_intro, sh_18h, sh_birthday, sh_lava_ocean, sh_webb, sh_diamond_q, sh_myth, sh_aww, sh_rehook,
    sh_1992, sh_pulsar, sh_lighthouse, sh_party, sh_nobody,
    sh_wasp12_intro, sh_twice_jupiter, sh_egg, sh_egg_kiko, sh_spiral, sh_3m, sh_lunch,
    sh_rings_intro, sh_j1407, sh_vs_saturn, sh_show_me, sh_our_sky, sh_par_sky, sh_fill_sky, sh_no_sleep,
    sh_no_sun, sh_flung, sh_no_sunrise, sh_drift, sh_outnumber, sh_trillions, sh_right_now, sh_roman, sh_beautiful,
    sh_recap1, sh_recap2, sh_which, sh_earth_life, sh_weird_ones, sh_poll, sh_pick_b, None,
]
NO_PUNCH = {sh_c_glass, sh_6000, sh_transit, sh_dip_size, sh_2400, sh_coal, sh_myth, sh_1992, sh_twice_jupiter, sh_spiral, sh_3m,
            sh_j1407, sh_vs_saturn, sh_our_sky, sh_par_sky, sh_fill_sky, sh_outnumber, sh_trillions, sh_roman, sh_recap1, sh_recap2,
            sh_poll, sh_earth_life, sh_hd_intro, sh_wasp76_intro, sh_tres_intro, sh_cnc_intro, sh_wasp12_intro, sh_rings_intro, sh_flung,
            sh_iron_rain, sh_sideways, sh_c_glass_iron, sh_c_dark_rogue, sh_hot_blue, sh_webb}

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
            g = punch(fn, 1.14, 60) if fn not in NO_PUNCH else punch(fn, 1.08, -40)
            EDL.append((tm, (lambda T, t, f=g, a=t0: f(T, t, a))))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 560, 560, '#1f3a9c', '#0b0a2a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    for (x, y, r, ph) in STARS[:120]: T.dot(x % 1920, y % 1080, r, '#ffffff')
    T.glow(560, 600, 360, '#4f7bff', ((1.2, 0.3),))
    gas_planet(T, 560, 600, 360, COBALT, '#6f9bff', t=0.3, lw=9)
    glass_rain(T, 160, 280, 820, 700, 0.4, 34, '#e8fbff')
    draw_kiko(T, dict(t=3.0, x=1500, y=1560, s=1.35, face=-1, look=(-0.7, -0.5), brow=0.9, sm=-0.9, o=1.0, er=54, armF=((-60, -260), 10), armB=((60, -260), -10)))
    big_text(c, 'IT RAINS GLASS?!', 1300, 190, 150, hl=2, hl_col='#7fe8ff')
    emoji_burst(c, 560, 150, 140, '4,500 MPH!', '#ffd43b', -0.1)
    arrow(c, 1060, 380, 800, 520, '#ff2d55', 26)
