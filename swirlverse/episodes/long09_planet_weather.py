"""LONG09 - What Is the Weather Like on Other Planets? (16:9 DEEP DIVE, search-first title; FORMATS.md 4c 'what happens on other
planets' / 'planets in our solar system' GAP; 4d LADDER shape: one question asked planet by planet, wildest last)
Research gate (2026-12-05): curiosity 4, relatable 4 (everyone knows weather reports), visual 5, certainty 5 (NASA-measured),
freshness 3 (our angle: Kiko presents a planet-by-planet 'weather report' in a magic spacesuit, with a wind-speed ladder that
grows from a jet plane to Saturn to Neptune) = 21/25.
Facts and sources (2+ each):
- Mercury: almost no atmosphere (thin exosphere); day ~430 C (800 F), night ~-180 C (-290 F) (NASA Science Mercury facts;
  Natural History Museum London; Planetary Society).
- Venus: ~1.9x Mercury's distance yet hottest planet, ~465 C (~900 F, hot enough to melt lead); thick CO2 air traps heat;
  surface pressure 90+ times Earth's; sulfuric-acid clouds; the acid rain evaporates before reaching the ground
  (NASA Science Venus facts; NASA Venus lithograph; National Geographic; Univ. of Arizona LPL; Sky at Night).
- Mars: atmosphere about 1% as thick as Earth's (less than 1%); average about -65 C (-85 F) (NASA Science Mars facts; ESA).
  Dust storms can grow planet-wide; the 2018 storm encircled Mars for months and blocked sunlight (NASA/JPL 2018; Space.com).
  Phoenix lander (2008) saw snow falling from clouds that vaporised before reaching the ground (NASA Astrobiology / JPL 2008
  PIA11200; PBS NewsHour). Carbon-dioxide (dry-ice) snowfall in the south polar region (JPL 2012, MRO; NASA 'winter
  wonderland' 2023).
- Jupiter: no solid surface; Great Red Spot still wider than Earth (~1.3 Earths in 2018 even while shrinking), observed for
  150+ years (since at least 1830) (NASA/JPL 2018 'smaller than ever measured'; NASA Juno 2021; NPR 2021). Juno found
  'mushballs' (ammonia-water slushy hail) and shallow lightning (NASA/JPL 2020; Cornell / Guillot et al. 2020, JGR).
- Saturn: hexagon-shaped jet stream at the north pole, ~32,000 km (20,000 mi) across, each side longer than Earth's diameter
  (NASA Cassini 'hexagon in motion'; JPL; Wikipedia 'Saturn's hexagon'). Equatorial winds ~1,800 km/h (1,100 mph)
  (NASA Science Saturn facts; NASA SVS 'A Mighty Wind'). Airliners cruise ~900 km/h (common reference, e.g. Britannica).
- Uranus: tilted ~98 degrees, a year is 84 Earth years, each pole gets ~42 years of sunlight then ~42 years of darkness;
  coldest planetary atmosphere, down to -224 C (-371 F), likely because it releases little inner heat (NASA Science Uranus
  facts; Natural History Museum London; Sky at Night).
- Neptune: fastest winds in the solar system, more than 2,000 km/h (1,200 mph), supersonic (NASA Science Neptune facts;
  NASA SVS 'Supersonic Wind'). Diamond rain: in 2017 SLAC (California) lasers briefly recreated ice-giant conditions and made
  nanodiamonds; scientists think carbon may form diamonds that sink inside Neptune and Uranus (SLAC 2017 Kraus et al.,
  Nature Astronomy; Eos 2017; Smithsonian 2024). Hedged as 'scientists think / may'.
Original cast only. No brands. Family friendly, no fear: Kiko visits in a 'magic spacesuit'."""
LINES = [
 # 1 cold open
 {"who": "KIKO", "text": "Nova, what's the weather like on other planets?", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "On one planet, the wind blows faster than the speed of sound.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "On another, there's a storm wider than the whole Earth. And deep inside two planets, scientists think it may rain diamonds.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "Diamonds?! Okay. I need this forecast.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "Then let's do it. The weather report for every planet, starting next to the Sun and moving out.", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "By the end, you'll know where the wildest weather in the solar system is.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "I'll be the weather girl! Magic spacesuits on!", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "One quick rule first. Weather needs air. Wind, clouds and rain all happen in a planet's atmosphere.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "No air, no weather. Got it.", "gap": 0.8, "ch": 1},
 # 2 mercury
 {"who": "NOVA", "text": "Forecast number one. Mercury, the closest planet to the Sun.", "gap": 0.3, "ch": 2, "cap": "Forecast #1: Mercury, the closest planet to the Sun."},
 {"who": "NOVA", "text": "Mercury has almost no air at all. Just a super thin layer that scientists call an exosphere.", "gap": 0.3, "ch": 2},
 {"who": "KIKO", "text": "So the forecast is... nothing? No clouds, no rain, no wind?", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Exactly. But the temperature is wild. In the day, it reaches four hundred thirty degrees Celsius.", "gap": 0.3, "ch": 2,
  "cap": "Exactly. But the temperature is wild. In the day, it reaches 430°C (800°F)."},
 {"who": "NOVA", "text": "At night, with no air to hold the heat, it drops to minus one hundred eighty.", "gap": 0.3, "ch": 2,
  "cap": "At night, with no air to hold the heat, it drops to −180°C (−290°F)."},
 {"who": "KIKO", "text": "From oven to freezer! I'm packing oven gloves AND a jacket.", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "So you'd think Mercury is the hottest planet. But it isn't.", "gap": 0.8, "ch": 2},
 # 3 venus
 {"who": "NOVA", "text": "Forecast number two. Venus. It's almost twice as far from the Sun, but it's even hotter.", "gap": 0.3, "ch": 3, "cap": "Forecast #2: Venus. It's almost twice as far from the Sun, but it's even hotter."},
 {"who": "NOVA", "text": "The ground is about four hundred sixty five degrees Celsius. Hot enough to melt lead.", "gap": 0.3, "ch": 3,
  "cap": "The ground is about 465°C (900°F). Hot enough to melt lead."},
 {"who": "KIKO", "text": "But why? It's further away!", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Because its air is super thick, and mostly carbon dioxide. It traps the heat, like a blanket you can never take off.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "And that air is heavy. It presses down more than ninety times harder than the air on Earth.", "gap": 0.3, "ch": 3,
  "cap": "And that air is heavy. It presses down more than 90 times harder than the air on Earth."},
 {"who": "KIKO", "text": "Like an elephant sitting on my helmet!", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "And the clouds? They're made of sulfuric acid.", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "Acid rain?! Umbrella, please!", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Good news. The acid rain evaporates in the hot air, before it ever reaches the ground.", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "Rain that never lands. Weird. But I'll take it.", "gap": 0.8, "ch": 3},
 # 4 mars
 {"who": "NOVA", "text": "Forecast number three. Mars, the red planet.", "gap": 0.3, "ch": 4, "cap": "Forecast #3: Mars, the red planet."},
 {"who": "NOVA", "text": "Mars does have air, but it's really thin. Less than one percent as thick as ours.", "gap": 0.3, "ch": 4,
  "cap": "Mars does have air, but it's really thin. Less than 1% as thick as ours."},
 {"who": "NOVA", "text": "And it's cold. On average, about minus sixty five degrees Celsius.", "gap": 0.3, "ch": 4,
  "cap": "And it's cold. On average, about −65°C (−85°F)."},
 {"who": "KIKO", "text": "Brrr. So what's the weather?", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Dust storms! Most are small. But sometimes the dust spreads until it wraps around the whole planet.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "In twenty eighteen, one giant dust storm covered Mars for months, and blocked out the Sun.", "gap": 0.3, "ch": 4,
  "cap": "In 2018, one giant dust storm covered Mars for months, and blocked out the Sun."},
 {"who": "KIKO", "text": "A planet-sized sandstorm? My hair would never recover.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "And here's a surprise. It snows on Mars.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "In twenty oh eight, NASA's Phoenix lander saw snow falling from Martian clouds. It turned to vapour before it reached the ground.", "gap": 0.3, "ch": 4,
  "cap": "In 2008, NASA's Phoenix lander saw snow falling from Martian clouds. It turned to vapour before it reached the ground."},
 {"who": "NOVA", "text": "Scientists also found signs of an even stranger snow. Snow made of frozen carbon dioxide. Dry ice.", "gap": 0.3, "ch": 4},
 {"who": "KIKO", "text": "Dry ice snow! Best snowball fight ever.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Maybe. But the wildest weather is still coming. Next, the giants.", "gap": 0.8, "ch": 4},
 # 5 jupiter
 {"who": "NOVA", "text": "Forecast number four. Jupiter, the biggest planet. It has no solid ground at all. Just thick layers of swirling clouds and gas.", "gap": 0.3, "ch": 5,
  "cap": "Forecast #4: Jupiter, the biggest planet. It has no solid ground at all. Just thick layers of swirling clouds and gas."},
 {"who": "NOVA", "text": "And this is its most famous storm. The Great Red Spot.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "It's wider than the whole Earth. And people have been watching it for more than one hundred fifty years.", "gap": 0.3, "ch": 5,
  "cap": "It's wider than the whole Earth. And people have been watching it for more than 150 years."},
 {"who": "KIKO", "text": "A storm older than my great great grandpa?!", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Jupiter also has giant lightning storms. And NASA's Juno spacecraft found something called mushballs.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Slushy hailstones made of ammonia and water ice, that fall deep down into the planet.", "gap": 0.3, "ch": 5},
 {"who": "KIKO", "text": "Mushballs! That's the funniest weather word ever.", "gap": 0.8, "ch": 5},
 # 6 saturn
 {"who": "NOVA", "text": "Forecast number five. Saturn. Look at its north pole.", "gap": 0.3, "ch": 6, "cap": "Forecast #5: Saturn. Look at its north pole."},
 {"who": "NOVA", "text": "There's a giant six-sided shape in the clouds. A hexagon. And each side is longer than Earth is wide.", "gap": 0.3, "ch": 6},
 {"who": "KIKO", "text": "A hexagon? Who drew that?!", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "Nobody. It's a jet stream, a river of fast wind, that bends into six sides. Scientists are still studying exactly why.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "And near Saturn's middle, the wind can blow at about one thousand eight hundred kilometres an hour.", "gap": 0.3, "ch": 6,
  "cap": "And near Saturn's middle, the wind can blow at about 1,800 km/h (1,100 mph)."},
 {"who": "KIKO", "text": "That's faster than a jet plane!", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "Twice as fast. A passenger jet cruises at about nine hundred.", "gap": 0.8, "ch": 6,
  "cap": "Twice as fast. A passenger jet cruises at about 900 km/h."},
 # 7 uranus
 {"who": "NOVA", "text": "Forecast number six. Uranus. This planet is lying on its side.", "gap": 0.3, "ch": 7, "cap": "Forecast #6: Uranus. This planet is lying on its side."},
 {"who": "NOVA", "text": "It's tipped over so far that each pole faces the Sun for years, and then faces away for years.", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "One year on Uranus lasts eighty four Earth years. So each pole gets about forty two years of sunlight...", "gap": 0.2, "ch": 7,
  "cap": "One year on Uranus lasts 84 Earth years. So each pole gets about 42 years of sunlight..."},
 {"who": "NOVA", "text": "and then forty two years of darkness.", "gap": 0.3, "ch": 7, "cap": "...and then 42 years of darkness."},
 {"who": "KIKO", "text": "Forty two years of night? I'd sleep through my whole childhood!", "gap": 0.3, "ch": 7, "cap": "42 years of night? I'd sleep through my whole childhood!"},
 {"who": "NOVA", "text": "And Uranus has the coldest air of any planet. Down to minus two hundred twenty four degrees Celsius.", "gap": 0.3, "ch": 7,
  "cap": "And Uranus has the coldest air of any planet. Down to −224°C (−371°F)."},
 {"who": "KIKO", "text": "Wait. Colder than Neptune? But Neptune is farther away!", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "Yes! Scientists think Uranus gives off very little heat from inside. Exactly why is still a mystery.", "gap": 0.8, "ch": 7},
 # 8 neptune (biggest wow)
 {"who": "NOVA", "text": "Last forecast. Neptune. Dark, cold and blue. And home to the wildest weather in the solar system.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Neptune has the fastest winds of any planet. More than two thousand kilometres an hour.", "gap": 0.3, "ch": 8,
  "cap": "Neptune has the fastest winds of any planet. More than 2,000 km/h (1,200 mph)."},
 {"who": "KIKO", "text": "Even faster than Saturn?!", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Faster than the speed of sound here on Earth. Supersonic wind.", "gap": 0.3, "ch": 8},
 {"who": "KIKO", "text": "So one little breeze would blow me to the next planet.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "And now, the biggest surprise. Deep inside Neptune and Uranus, it may rain diamonds.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Down there, the pressure is enormous. Scientists think it can squeeze carbon into tiny diamonds...", "gap": 0.2, "ch": 8},
 {"who": "NOVA", "text": "that slowly sink through the planet, like hail.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "In twenty seventeen, scientists at a lab in California recreated those conditions for a split second. And tiny diamonds really formed.", "gap": 0.3, "ch": 8,
  "cap": "In 2017, scientists at a lab in California recreated those conditions for a split second. And tiny diamonds really formed."},
 {"who": "KIKO", "text": "Real diamond rain?! Forget gold. I'm moving to Neptune.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "You'd need a very, very magic spacesuit.", "gap": 0.8, "ch": 8},
 # 9 recap + poll
 {"who": "NOVA", "text": "Quick recap. Mercury, an oven by day and a freezer by night. Venus, acid clouds, and rain that never lands.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Mars, planet-wide dust storms and dry ice snow. Jupiter, a storm wider than Earth, and mushballs.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Saturn, a giant hexagon. Uranus, forty two years of night. And Neptune, supersonic winds and diamond rain.", "gap": 0.3, "ch": 9,
  "cap": "Saturn, a giant hexagon. Uranus, 42 years of night. And Neptune, supersonic winds and diamond rain."},
 {"who": "KIKO", "text": "And Earth? Our weather is kind of... boring.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Boring is great! Earth is the only planet where you can step outside, breathe the air, and splash in a puddle.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Home sweet home.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Your turn. With a magic spacesuit, which forecast would you visit? Snow on Mars, or diamond rain on Neptune?", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Diamond rain! Obviously!", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Tell us in the comments. And for the weirdest planets beyond our solar system, watch our next video. A new parallel world, every day.", "gap": 1.8, "ch": 9},
]
CHAPTERS = {1: 'Weather on other planets?', 2: 'Mercury: oven by day, freezer by night', 3: 'Venus: acid clouds + rain that never lands',
            4: 'Mars: planet-wide dust storms + snow', 5: 'Jupiter: a storm wider than Earth', 6: 'Saturn: the giant hexagon',
            7: 'Uranus: 42 years of night', 8: 'Neptune: supersonic wind + diamond rain', 9: 'Recap + your pick'}
META = dict(id='long09_planet_weather', title='What Is the Weather Like on Other Planets? (Every Planet) \U0001F300',
    description=("What is the weather like on other planets? Nova and Kiko do the weather report for every planet in our solar system, "
                 "with real NASA measurements.\n"
                 "Mercury swings from 430°C (800°F) by day to −180°C (−290°F) at night. Venus is the hottest planet (about 465°C / 900°F) "
                 "with sulfuric-acid clouds and acid rain that evaporates before it lands. Mars has planet-wide dust storms (2018) and snow, "
                 "even dry-ice snow. Jupiter's Great Red Spot is wider than Earth and has been watched for 150+ years, plus slushy "
                 "'mushball' hail. Saturn has a giant hexagon storm at its north pole and 1,800 km/h winds. Uranus lies on its side: "
                 "42 years of sunlight, then 42 years of darkness, and the coldest air of any planet (−224°C). Neptune has the fastest "
                 "winds in the solar system (2,000+ km/h, supersonic), and scientists think it may rain diamonds deep inside.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NASA Science planet fact pages (Mercury, Venus, Mars, Saturn, Uranus, Neptune); NASA/JPL (Phoenix snow 2008, "
                 "dry-ice snow 2012, Great Red Spot 2018, Juno mushballs 2020, 2018 Mars dust storm); NASA Cassini (Saturn's hexagon); "
                 "NASA SVS; SLAC National Accelerator Laboratory 2017 & Eos (diamond rain); Natural History Museum London; National "
                 "Geographic.\n\n"
                 "#space #planets #solarsystem #science #swirlverse"),
    tags=['weather on other planets', 'what is the weather like on other planets', 'planets in our solar system', 'weather on every planet',
          'solar system', 'diamond rain', 'neptune winds', 'saturn hexagon', 'great red spot', 'snow on mars', 'venus acid rain',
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

# ---------------- chapter 1: cold open
def sh_c1(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.04 + 0.01*u); surf(T, t, 'NEPTUNE', hills=False)
    wind_streaks(T, t, 30, '#ffffff', 2200)
    diamond_rain(T, 100, -40, 1700, 1000, t, 20, 1.1)
    suit_kiko(T, t, 1260 + jitter(t, 6), FLOOR + 40, 0.75, brow=0.9, sm=-0.8, o=1.0, er=56, look=(-0.7, -0.6), armF=((-60, -260), 10), armB=((60, -260), -10), headtilt=0.15)
    label(c, 'WEATHER ON', 560, 230, 120, '#ffffff', -0.03, 1.0)
    label(c, 'OTHER PLANETS?!', 600, 370, 120, GOLD, -0.03, 1.0)
    label(c, 'DIAMOND RAIN', 520, 720, 70, ICE, 0.02, 1.0)

def sh_c_wind(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.2 - 0.03*u); space(T, t)
    neptune_p(T, 960, 560, 300, t)
    wind_streaks(T, t, 26, '#bfd0ff', 2600, 280, 560, 0.8, 7)
    kin(c, t, 'FASTER THAN SOUND!', t0 + 0.6, W/2, 140, 96, GOLD, -0.02)

def sh_c_storm(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    if u < 3.4:
        jupiter_p(T, 700, 560, 520, t)
        earth(T, 1500, 640, 120, t)
        label(c, 'EARTH', 1500, 840, 50, '#ffffff', 0, back((u - 0.8)/0.3, 1.5), FONT, 8)
        kin(c, t, 'A STORM WIDER THAN EARTH', t0 + 0.3, W/2, 110, 70, PINK, -0.01)
    else:
        neptune_p(T, 960, 600, 380, t)
        diamond_rain(T, 700, 360, 520, 480, t, 18, 0.9)
        kin(c, t, 'DIAMOND RAIN?!', t0 + 3.4, W/2, 120, 110, ICE, -0.02)

def sh_diamonds_q(T, t, t0):
    kiko_r(lambda T, t, u: diamond_rain(T, 1320, 300, 300, 380, t, 10, 1.4), 'DIAMONDS?!', ICE, brow=0.9, sm=-0.4, o=1.0, er=56, look=(-0.6, -0.6), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

ORDER = ['MERCURY', 'VENUS', 'EARTH', 'MARS', 'JUPITER', 'SATURN', 'URANUS', 'NEPTUNE']
RAD = dict(MERCURY=28, VENUS=40, EARTH=42, MARS=32, JUPITER=95, SATURN=70, URANUS=55, NEPTUNE=55)
def lineup(T, c, t, u, hl=None, qlast=False):
    sun(T, -120, 560, 330, t)
    x = 300
    for i, n in enumerate(ORDER):
        r = RAD[n]; k = clamp((u - 0.2 - i*0.25)/0.3)
        if k > 0:
            if n == 'EARTH': earth(T, x + r, 560, r*k, t)
            else: PDRAW[n](T, x + r, 560, r*k, t)
            if n != 'EARTH' or not qlast:
                label(c, n, x + r, 560 + 150 + (i % 2)*60, 34, PCOL[n], 0, back(k, 1.3), FONT, 7)
        x += 2*r + (90 if n != 'SATURN' else 140)
    return x

def sh_lineup(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    lineup(T, c, t, u)
    label(c, 'THE WEATHER REPORT', W/2, 110, 84, GOLD, 0, back(u/0.3, 1.5))
    m = ease((u - 2.6)/2.0)
    if m > 0: T.stroke([(300, 380), (300 + 1500*m, 380)], lw=12, col=PINK); T.shape([(300 + 1500*m + 40, 380), (300 + 1500*m, 350), (300 + 1500*m, 410)], PINK, lw=5)

def sh_promise(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.1 - 0.02*u); space(T, t)
    for i, n in enumerate(ORDER):
        x = 160 + i*230; y = 560 + 40*math.sin(i*1.7)
        if n == 'EARTH': earth(T, x, y, 60, t)
        else: PDRAW[n](T, x, y, 60 if n != 'SATURN' else 45, t)
        label(c, '?', x, y - 110, 70, GOLD, 0, back((u - 0.3 - i*0.15)/0.3, 1.5))
    kin(c, t, 'WILDEST WEATHER = ?', t0 + 1.2, W/2, 150, 100, PINK, -0.02)

def sh_weather_girl(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.015*u); board(T, t, '#1a3a6a', '#24508a')
    T.shape(rect(300, 140, 760, 480), '#0b0a2a', lw=9)
    for i, n in enumerate(ORDER):
        x = 360 + (i % 4)*180 + 40; y = 270 + (i//4)*200
        if n == 'EARTH': earth(T, x, y, 40, t)
        else: PDRAW[n](T, x, y, 40 if n != 'SATURN' else 30, t)
    label(c, 'SPACE WEATHER', 680, 110, 60, GOLD, 0, 1.0, FONT, 8)
    T.shape(rect(980, 760, 760, 200), '#ff4fa3', lw=8)
    on = u > 1.4
    if on: suit_kiko(T, t, 1380, FLOOR + 160, 0.95, brow=0.9, sm=1.0, er=52, armF=((-160, -220), 30), armB=((60, -260), -10))
    else: draw_kiko(T, kiko_talk(t, dict(x=1380, y=FLOOR + 160, s=0.95, face=-1, look=(-0.6, -0.2), brow=0.9, sm=1.0, er=52, armF=((-160, -220), 30))))
    if on: kin(c, t, 'SUITS ON!', t0 + 1.4, 1500, 180, 90, MINT, 0.04); flash(c, t, t0 + 1.4)

def sh_air_rule(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    k = ease((u - 0.5)/1.0)
    T.glow(960, 600, 300, '#7fd0ff', ((1.0 + 0.25*k, 0.35*k),))
    earth(T, 960, 600, 300, t)
    for i in range(3):
        a = -2.2 + i*0.7 + t*0.1
        T.shape(ellipse_pts(960 + 330*math.cos(a), 600 + 330*math.sin(a), 70, 30, 14), '#ffffff', lw=4)
    label(c, 'WEATHER NEEDS AIR', W/2, 120, 96, SKYB, 0, back((u - 0.2)/0.3, 1.5))
    for i, w in enumerate(('WIND', 'CLOUDS', 'RAIN')):
        label(c, w, 330 + i*630, 900, 64, '#ffffff', 0, back((u - 2.0 - i*0.6)/0.3, 1.5))

def sh_got_it(T, t, t0):
    kiko_r(win('MERCURY'), 'GOT IT!', MINT, brow=0.6, sm=0.9, er=48, armF=((-160, -260), 40))(T, t, t0)

# ---------------- chapter 2: mercury
def sh_exo(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.15 - 0.02*u); space(T, t)
    mercury_p(T, 960, 600, 330, t)
    _r = random.Random(4)
    for i in range(int(clamp((u - 0.8)/1.5)*40)):
        a = _r.uniform(0, 6.28); d = _r.uniform(345, 420)
        T.dot(960 + d*math.cos(a), 600 + d*math.sin(a), 4, '#ffffff')
    label(c, 'ALMOST NO AIR', W/2, 110, 100, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.2: label(c, '"EXOSPHERE"', 1560, 880, 60, SKYB, 0, back((u - 2.2)/0.3, 1.5), FONT, 8)

def sh_m_board(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.015*u); board(T, t, '#1a3a6a', '#24508a')
    T.shape(rect(240, 160, 900, 620), '#0b0a2a', lw=9)
    label(c, 'MERCURY FORECAST', 690, 230, 56, GOLD, 0, 1.0, FONT, 8)
    for i, w in enumerate(('CLOUDS', 'RAIN', 'WIND')):
        k = clamp((u - 0.5 - i*0.6)/0.3)
        label(c, w, 520, 360 + i*150, 60, '#ffffff', 0, k, FONT, 8)
        if k > 0: label(c, 'NONE', 900, 360 + i*150, 64, RED, -0.05, back(k, 1.6))
    suit_kiko(T, t, 1480, FLOOR + 160, 0.95, brow=-0.2, sm=-0.3, er=46, look=(-0.7, -0.3), armF=((-160, -150), 30))

def sh_m_day(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'MERCURY', sunx=1550, suny=230)
    T.glow(960, 540, 900, '#ff9f1c', ((1.0, 0.12*clamp(u/2)),))
    suit_kiko(T, t, 1050, FLOOR + 80, 0.8, brow=0.8, sm=-0.6, o=0.8, er=52, look=(0.4, -0.6), sweat=True)
    thermo(T, c, 420, 760, ease((u - 0.4)/1.8), '#ff5a1f', '430°C', (u - 1.6)/0.3)
    if u > 2.4: kin(c, t, 'DAY', t0 + 2.4, 1500, 900, 90, GOLD, -0.03)

def sh_m_night(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'NIGHTM')
    suit_kiko(T, t, 1050 + jitter(t, 6), FLOOR + 80, 0.8, brow=0.9, sm=-0.8, o=0.6, er=50, look=(0.3, -0.3), tremble=1.0)
    for i in range(6): T.dot(990 + i*24, FLOOR - 470 + (i % 2)*20, 6, ICE)
    thermo(T, c, 420, 760, 1.0 - ease((u - 0.4)/1.8)*0.95, SKYB, '−180°C', (u - 1.6)/0.3)
    if u > 2.2: kin(c, t, 'NIGHT', t0 + 2.2, 1500, 300, 90, SKYB, -0.03)

def sh_oven(T, t, t0):
    def prop(T, t, u):
        thermo(T, T.c, 1330, 560, 0.95, '#ff5a1f', 'HOT', 1.0)
        thermo(T, T.c, 1560, 560, 0.08, SKYB, 'COLD', 1.0)
    kiko_r(prop, None, brow=0.9, sm=0.8, er=52, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)
    kin(T.c, t, 'OVEN + FREEZER!', t0 + 0.6, 700, 170, 80, GOLD, -0.03)

def sh_not_hottest(T, t, t0):
    nova_r(win('MERCURY'), 'NOT THE HOTTEST?', PINK, brow=0.9, sm=0.6, armF=((-150, -240), 40))(T, t, t0)

# ---------------- chapter 3: venus
def sh_v_far(T, t, t0):
    u = t - t0; c = T.c
    if u < 2.6: return go_planet('VENUS', 2)(T, t, t0)
    cam(T, 960, 540, 1.0); space(T, t)
    sun(T, 120, 560, 260, t)
    mercury_p(T, 560, 560, 40, t); venus_p(T, 1100, 560, 80, t)
    label(c, 'MERCURY', 560, 680, 44, '#ffffff', 0, 1.0, FONT, 8); label(c, 'VENUS', 1100, 720, 54, VENY, 0, 1.0, FONT, 8)
    kin(c, t, '2x FARTHER... EVEN HOTTER!', t0 + 2.8, W/2, 150, 80, GOLD, -0.02)

def sh_v_465(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'VENUS')
    T.glow(960, 700, 800, '#ff7a1a', ((1.0, 0.15),))
    x, y = 1300, FLOOR + 20; m = ease((u - 1.8)/2.0)
    T.shape([(x - 90 - 60*m, y), (x - 90, y - 90*(1 - m) - 10), (x + 90, y - 90*(1 - m) - 10), (x + 90 + 60*m, y)], '#9aa3b5', shadow='#6a7385', shade_dir=(1, 0), shade_w=0.3, lw=6)
    label(c, 'LEAD', x, y - 160, 50, '#ffffff', 0, 1.0, FONT, 8)
    thermo(T, c, 420, 760, ease((u - 0.3)/1.5), '#ff5a1f', '465°C', (u - 1.2)/0.3)
    if m > 0.6: kin(c, t, 'MELTS LEAD!', t0 + 3.0, 1300, 300, 90, GOLD, -0.03)

def sh_v_why(T, t, t0):
    kiko_r(win('VENUS'), 'BUT WHY?!', PINK, brow=0.9, sm=-0.5, o=0.8, er=52, look=(-0.6, -0.5), armF=((-160, -150), 40))(T, t, t0)

def sh_v_blanket(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    sun(T, -60, 200, 220, t)
    T.shape(ellipse_pts(1050, 640, 420, 420, 60), '#ffcf70', lw=6, alpha=0.45)
    venus_p(T, 1050, 640, 300, t)
    for i in range(4):
        ph = (u*0.6 + i*0.25) % 1.0
        x = 200 + 650*ph; y = 260 + 300*ph
        T.stroke([(x, y), (x + 50, y + 25)], lw=10, col=GOLD)
    for i in range(5):
        a = -2.6 + i*0.5 + u*0.8
        T.stroke(ellipse_pts(1050, 640, 360, 360, 10, a, a + 0.6), lw=9, col='#ff5a1f')
    label(c, 'CARBON DIOXIDE BLANKET', W/2, 110, 76, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.4: kin(c, t, 'HEAT TRAPPED!', t0 + 2.4, 420, 900, 80, RED, -0.03)

def sh_v_90(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    label(c, 'AIR PRESSING DOWN', W/2, 110, 84, GOLD, 0, back((u - 0.1)/0.3, 1.5))
    T.shape(rect(420, 780, 160, 40), MINT, lw=6); label(c, 'EARTH', 500, 880, 56, '#ffffff', 0, 1.0, FONT, 8)
    n = int(clamp((u - 0.6)/2.0)*90)
    for i in range(n):
        T.shape(rect(1000 + (i % 9)*70, 780 - (i//9)*58, 64, 50), '#ff9f40', lw=4)
    label(c, 'VENUS', 1310, 880, 56, VENY, 0, 1.0, FONT, 8)
    if n >= 89: stamp(c, '90x!', 1500, 200, (u - 2.6)/0.3, RED, -0.1, 150)

def sh_v_elephant(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); surf(T, t, 'VENUS')
    sq = 0.04*math.sin(u*6)
    suit_kiko(T, t, 960, FLOOR + 80, 0.8, brow=0.9, sm=-0.8, o=0.7, er=48, look=(0, -0.8), armF=((-100, -260), 10), armB=((100, -260), -10))
    y = FLOOR + 80 - 520*0.8 - 200 - 40*(1 - ease(u/0.6))
    T.shape([(780, y - 180), (1140, y - 180), (1180, y), (740, y)], '#6a7385', shadow='#4a5265', shade_dir=(1, 0), shade_w=0.3, lw=8)
    label(c, '90x', 960, y - 60, 100, '#ffffff', 0, 1.0)
    kin(c, t, 'SO HEAVY!', t0 + 0.8, 1500, 220, 90, PINK, 0.04)

def sh_v_acid(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.1 - 0.02*u); surf(T, t, 'VENUS', hills=True)
    for i in range(7):
        x = (i*330 + t*30) % 2300 - 200
        T.shape(ellipse_pts(x, 220 + (i % 3)*40, 230, 80, 20), '#fff0a0', shadow='#e0c060', shade_dir=(0, 1), shade_w=0.3, lw=6)
    label(c, 'SULFURIC ACID', W/2, 460, 110, '#d8ff4f', 0, back((u - 0.5)/0.3, 1.5))
    label(c, 'CLOUDS', W/2, 590, 90, '#ffffff', 0, back((u - 0.9)/0.3, 1.5))

def umbrella(T, x, y, s):
    T.shape(ellipse_pts(x, y, 190*s, 120*s, 30, math.pi, 2*math.pi) + [(x + 190*s, y), (x - 190*s, y)], PINK, lw=7)
    T.stroke([(x, y), (x, y + 260*s), (x - 30*s, y + 290*s)], lw=8)

def sh_v_umbrella(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'VENUS')
    for i in range(30):
        x = (i*67) % 1920; y = (i*113 + t*500) % 500
        T.stroke([(x, y), (x - 6, y + 30)], lw=6, col='#d8ff4f')
    suit_kiko(T, t, 1000, FLOOR + 80, 0.8, brow=0.9, sm=-0.6, o=0.9, er=52, look=(0, -0.7), armF=((-80, -300), 10))
    umbrella(T, 920, FLOOR + 80 - 0.8*840, 1.0)
    kin(c, t, 'UMBRELLA!', t0 + 0.4, 1500, 200, 90, PINK, 0.04)

def sh_v_never(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); surf(T, t, 'VENUS')
    for i in range(5): T.shape(ellipse_pts(200 + i*380, 160, 240, 80, 20), '#fff0a0', lw=6)
    T.flat(rect(-200, 470, 2400, 8), '#ff5a1f', 0.5)
    _r = random.Random(8)
    for i in range(40):
        x = _r.uniform(0, 1920); y = 240 + (_r.uniform(0, 260) + t*260) % 260
        T.stroke([(x, y), (x - 5, y + 26)], lw=6, col='#d8ff4f')
        T.shape(ellipse_pts(_r.uniform(0, 1920), 480 + 10*math.sin(t*3 + i), 30, 14, 10), '#ffffff', lw=0, alpha=0.5, line=False)
    label(c, 'EVAPORATES HERE', W/2, 540, 60, '#ffffff', 0, back((u - 0.6)/0.3, 1.5), FONT, 8)
    kin(c, t, 'NEVER LANDS!', t0 + 2.0, W/2, 760, 110, GOLD, -0.02)

def sh_v_take(T, t, t0):
    two_r(win('VENUS'), kp=dict(brow=0.6, sm=0.8, er=46, look=(-0.4, -0.6)), np_=dict(brow=0.5, sm=0.7, look=(0.4, -0.6)))(T, t, t0)

# ---------------- chapter 4: mars
def sh_ma_thin(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    label(c, 'HOW THICK IS THE AIR?', W/2, 110, 80, GOLD, 0, back((u - 0.1)/0.3, 1.5))
    k1 = ease((u - 0.4)/0.8); k2 = ease((u - 1.4)/0.8)
    earth(T, 560, 760, 70, t); mars_p(T, 1360, 760, 55, t)
    T.shape(rect(440, 660 - 440*k1, 240, max(8, 440*k1)), SKYB, lw=6, alpha=0.8)
    if k2 > 0.02: T.shape(rect(1240, 652, 240, 8), MARSR, lw=4)
    label(c, 'EARTH', 560, 890, 54, '#ffffff', 0, 1.0, FONT, 8); label(c, 'MARS', 1360, 890, 54, MARSR, 0, 1.0, FONT, 8)
    if u > 2.4: stamp(c, 'LESS THAN 1%', 1360, 520, (u - 2.4)/0.3, RED, -0.1, 90)

def sh_ma_cold(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'MARS', sunx=1600, suny=180)
    suit_kiko(T, t, 1080 + jitter(t, 4), FLOOR + 80, 0.8, brow=0.9, sm=-0.7, o=0.5, er=48, look=(0.3, -0.3), tremble=1.0)
    thermo(T, c, 420, 760, 0.6 - 0.45*ease((u - 0.4)/1.5), SKYB, '−65°C', (u - 1.4)/0.3)
    if u > 2.2: kin(c, t, 'BRRR!', t0 + 2.2, 1550, 900, 90, SKYB, -0.03)

def sh_ma_what(T, t, t0):
    kiko_r(win('MARS'), 'THE WEATHER?', MARSR, brow=0.7, sm=0.3, er=48, look=(-0.6, -0.5), armF=((-160, -150), 40))(T, t, t0)

def sh_ma_storm(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    k = ease((u - 0.6)/3.5)
    mars_p(T, 960, 580, 330, t)
    pts = ellipse_pts(960, 580, 345, 345, 60, -0.5, -0.5 + 6.29*k)
    if k > 0.03: T.shape(pts + [(960, 580)], '#e8a060', lw=0, alpha=0.75, line=False)
    label(c, 'DUST STORMS', W/2, 110, 100, '#ffd0a0', 0, back((u - 0.2)/0.3, 1.5))
    if k > 0.95: kin(c, t, 'THE WHOLE PLANET!', t0 + 4.1, W/2, 900, 80, GOLD, -0.02)

def sh_ma_2018(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'MARSDUST')
    sun(T, 1500, 220, 80*(1 - 0.6*ease(u/3)), t)
    T.flat(rect(-200, -200, 2400, 1500), '#c87a40', 0.15 + 0.45*ease(u/3))
    dust(T, t, 70, 0.7)
    label(c, '2018', W/2, 160, 140, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 1.8: kin(c, t, 'SUN BLOCKED FOR MONTHS', t0 + 1.8, W/2, 900, 74, '#ffffff', -0.02)

def sh_ma_hair(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.05 + 0.01*u); surf(T, t, 'MARSDUST')
    dust(T, t, 60, 0.6)
    suit_kiko(T, t, 960 + jitter(t, 5), FLOOR + 80, 0.85, brow=0.9, sm=-0.8, o=0.9, er=54, look=(0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10))
    dust(T, t + 3, 30, 0.6)
    kin(c, t, 'MY HAIR!', t0 + 0.5, 1500, 200, 100, PINK, 0.04)

def sh_ma_snow(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); surf(T, t, 'MARS', sunr=0) if False else ground_scene(T, t, '#8a7a90', '#d0c0c8', '#c8623a', '#a84a2a', hills=True)
    for i in range(5): T.shape(ellipse_pts(150 + i*420, 140, 260, 70, 20), '#e8e0f0', lw=6)
    snow(T, -20, 180, 1960, 700, t, 70)
    suit_kiko(T, t, 1300, FLOOR + 80, 0.8, brow=0.9, sm=1.0, o=0.6, er=52, look=(-0.3, -0.7), armF=((-60, -260), 10))
    kin(c, t, 'IT SNOWS ON MARS!', t0 + 0.5, 700, 330, 96, '#ffffff', -0.03)

def lander(T, x, y, s=1.0, t=0.0):
    for dx in (-1, 1): T.stroke([(x + dx*60*s, y - 40*s), (x + dx*120*s, y + 40*s)], lw=8*s)
    T.shape(ellipse_pts(x, y - 60*s, 110*s, 40*s, 24), '#c9d2de', lw=6)
    for dx in (-1, 1): T.shape(ellipse_pts(x + dx*230*s, y - 70*s, 110*s, 30*s, 20), '#4f7bff', lw=5)
    T.shape(rect(x - 14*s, y - 170*s, 28*s, 100*s), '#ffffff', lw=5)

def sh_ma_phoenix(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); ground_scene(T, t, '#6a6080', '#c8b8c0', '#d8d0d8', '#b0a8b8', hills=True)
    for i in range(5): T.shape(ellipse_pts(150 + i*420, 150, 250, 70, 20), '#ece6f4', lw=6)
    lander(T, 700, FLOOR + 30, 1.1, t)
    if u > 0.8: T.stroke([(700, FLOOR - 160), (700, 210)], lw=8, col='#7dff9a', alpha=0.8)
    snow(T, 0, 200, 1920, 360, t, 60, fade=0.9)
    for i in range(10): T.shape(ellipse_pts(100 + i*200, 560 + 8*math.sin(t*2 + i), 26, 12, 10), '#ffffff', lw=0, alpha=0.4, line=False)
    label(c, 'PHOENIX, 2008', 1400, 380, 76, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.6: kin(c, t, 'GONE BEFORE THE GROUND!', t0 + 2.6, W/2, 860, 64, '#ffffff', -0.01)

def flake(T, x, y, r, col='#ffffff', a=0.0):
    for k in range(6):
        b = a + k*math.pi/3
        T.stroke([(x, y), (x + r*math.cos(b), y + r*math.sin(b))], lw=max(3, r*0.1), col=col)
        T.stroke([(x + 0.6*r*math.cos(b), y + 0.6*r*math.sin(b)), (x + 0.6*r*math.cos(b) + 0.25*r*math.cos(b + 0.8), y + 0.6*r*math.sin(b) + 0.25*r*math.sin(b + 0.8))], lw=max(2, r*0.08), col=col)

def sh_ma_dryice(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1a2a4a', '#24406a')
    flake(T, 960, 480, 220*ease(u/0.6), ICE, t*0.3)
    label(c, 'CO2', 960, 480, 110, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    label(c, 'DRY ICE SNOW', W/2, 860, 120, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))
    label(c, 'FROZEN CARBON DIOXIDE', W/2, 140, 60, SKYB, 0, back((u - 1.8)/0.3, 1.5), FONT, 8)

def sh_ma_snowball(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); ground_scene(T, t, '#8a7a90', '#d0c0c8', '#ece6f4', '#c8c0d4', hills=True)
    snow(T, -20, 0, 1960, 840, t, 50)
    suit_kiko(T, t, 1200, FLOOR + 80, 0.8, brow=0.9, sm=1.0, er=52, look=(-0.6, -0.3), armF=((-200, -200), 30), armB=((60, -260), -10))
    m = clamp((u - 0.8)/1.2)
    if m > 0: T.shape(ellipse_pts(1050 - 900*m, 520 - 200*math.sin(m*math.pi), 34, 34, 16), '#ffffff', lw=5)
    kin(c, t, 'SNOWBALL FIGHT!', t0 + 0.4, 620, 200, 96, ICE, -0.03)

def sh_rehook(T, t, t0):
    nova_r(win('JUPITER'), 'WILDEST STILL COMING!', GOLD, brow=0.9, sm=0.6, armF=((-150, -240), 40))(T, t, t0)

# ---------------- chapter 5: jupiter
def sh_j_intro(T, t, t0):
    u = t - t0; c = T.c
    if u < 3.0: return go_planet('JUPITER', 4, r=330)(T, t, t0)
    cam(T, 960, 540, 1.0 + 0.01*(u - 3)); ground_scene(T, t, '#b97a4a', '#f4e0c0', '#c99a6a', '#b97a4a', hills=False)
    for i in range(6): T.stroke([(-100, 200 + i*130 + 20*math.sin(t + i)), (900, 230 + i*130), (2100, 200 + i*130 + 20*math.sin(t*1.3 + i))], lw=50, col=('#f4e0c0', '#c99a6a')[i % 2], alpha=0.7)
    suit_kiko(T, t, 960, 760 + 30*math.sin(t*1.5), 0.7, brow=0.8, sm=-0.4, o=0.8, er=52, look=(0, 0.8), armF=((-200, -120), 30), armB=((200, -120), -30), legs=True)
    kin(c, t, 'NO GROUND!', t0 + 3.2, W/2, 140, 110, PINK, -0.02)

def grs(T, x, y, r, t):
    T.shape(ellipse_pts(x, y, r, r*0.6, 48), '#d9543a', shadow='#a83a2a', shade_dir=(1, 0.3), shade_w=0.3, lw=7)
    for k in range(4):
        a = t*0.6 + k*1.57
        T.stroke(ellipse_pts(x, y, r*(0.85 - k*0.18), r*0.6*(0.85 - k*0.18), 16, a, a + 2.4), lw=max(3, r*0.05), col='#ff8a6a', alpha=0.8)

def sh_j_spot(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 + 0.6*ease(u/3)
    cam(T, 960 + 180*ease(u/3), 560 + 200*ease(u/3), z); space(T, t)
    jupiter_p(T, 960, 560, 480, t, spot=False)
    grs(T, 960 + 480*0.3, 560 + 480*0.36, 480*0.2, t)
    label(c, 'THE GREAT RED SPOT', W/2, 120, 96, '#ff8a6a', 0, back((u - 0.5)/0.3, 1.5))

def sh_j_wider(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); ground_scene(T, t, '#b97a4a', '#e8c8a0', '#c99a6a', '#b97a4a', hills=False)
    grs(T, 820, 560, 520, t)
    k = ease((u - 0.6)/0.6)
    earth(T, 1600, 560, 190*k + 1, t)
    label(c, 'EARTH', 1600, 820, 56, '#ffffff', 0, k, FONT, 8)
    label(c, 'WIDER THAN EARTH', W/2, 110, 90, GOLD, 0, back((u - 0.8)/0.3, 1.5))
    if u > 3.0: stamp(c, '150+ YEARS', 1500, 900, (u - 3.0)/0.3, RED, -0.1, 90)

def sh_j_grandpa(T, t, t0):
    kiko_r(lambda T, t, u: grs(T, 1450, 330, 120, t), 'OLDER THAN GRANDPA?!', PINK, brow=0.9, sm=-0.4, o=1.0, er=56, look=(-0.6, -0.5), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def bolt(T, x, y, s, col='#fff6a0'):
    T.shape([(x, y), (x - 40*s, y + 120*s), (x - 5*s, y + 120*s), (x - 50*s, y + 260*s), (x + 50*s, y + 90*s), (x + 10*s, y + 90*s), (x + 40*s, y)], col, lw=5)

def sh_j_juno(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); ground_scene(T, t, '#2a1a3a', '#8a5a6a', '#6a4a5a', '#4a3a4a', hills=False)
    for i in range(6): T.shape(ellipse_pts(150 + i*330, 700 + (i % 2)*80, 260, 110, 20), '#a07a8a', lw=6)
    for i in range(3):
        if (t*2.3 + i*0.37) % 1 < 0.22:
            x = 300 + i*600; bolt(T, x, 480, 1.3); T.glow(x, 640, 200, '#fff6a0', ((1.2, 0.3),))
    probe(T, 1400 + 40*math.sin(t*0.5), 260, 0.9, t)
    label(c, 'JUNO', 1400, 120, 70, GOLD, 0, back((u - 1.2)/0.3, 1.5))
    kin(c, t, 'GIANT LIGHTNING!', t0 + 0.3, 600, 200, 86, '#fff6a0', -0.03)

def mushball(T, x, y, r):
    T.shape(ellipse_pts(x, y, r, r*0.9, 18), '#f4f0e0', shadow='#c9c3a8', shade_dir=(1, 0.3), shade_w=0.35, lw=5)
    T.dot(x - r*0.3, y - r*0.2, r*0.15, '#c9c3a8'); T.dot(x + r*0.25, y + r*0.2, r*0.12, '#c9c3a8')

def sh_j_mush(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); ground_scene(T, t, '#f4e0c0', '#6a3a2a', '#4a2a1a', '#3a1a10', hills=False)
    for i in range(4): T.flat(rect(-200, 140 + i*200, 2400, 14), '#ffffff', 0.2)
    _r = random.Random(12)
    for i in range(14):
        x = _r.uniform(100, 1800); y = (_r.uniform(0, 1000) + t*_r.uniform(120, 220)) % 1000
        mushball(T, x, y, _r.uniform(26, 48))
    label(c, 'MUSHBALLS', W/2, 120, 130, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    label(c, 'AMMONIA + WATER-ICE SLUSH', W/2, 880, 60, '#ffffff', 0, back((u - 1.4)/0.3, 1.5), FONT, 8)

def sh_j_funny(T, t, t0):
    kiko_r(lambda T, t, u: mushball(T, 1450, 300 + 30*math.sin(t*3), 90), 'MUSHBALLS!', GOLD, brow=0.9, sm=1.0, er=52, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

# ---------------- chapter 6: saturn
def hexa(T, x, y, R, t, flow=False):
    pts = [(x + R*math.cos(a), y + R*math.sin(a)) for a in [k*math.pi/3 + 0.1 for k in range(6)]]
    T.stroke(pts + [pts[0]], lw=max(4, R*0.05), col='#5a8ab0')
    if flow:
        for k in range(30):
            s_ = (k/30 + t*0.15) % 1.0; e = s_*6; j = int(e) % 6; f = e - int(e)
            a, b = pts[j], pts[(j + 1) % 6]
            T.dot(a[0] + (b[0] - a[0])*f, a[1] + (b[1] - a[1])*f, max(4, R*0.025), '#ffffff')

def pole(T, x, y, R, t):
    T.shape(ellipse_pts(x, y, R*1.4, R*1.4, 60), SATC, shadow='#c9a85a', shade_dir=(1, 0.3), shade_w=0.25, lw=8)
    for k in (1.2, 1.0): T.stroke(ellipse_pts(x, y, R*k, R*k, 60) + [ellipse_pts(x, y, R*k, R*k, 60)[0]], lw=6, col='#e0bf70', alpha=0.7)
    T.shape([(x + R*math.cos(a), y + R*math.sin(a)) for a in [k*math.pi/3 + 0.1 for k in range(6)]], '#7aa0c0', lw=6, alpha=0.9)
    T.shape(ellipse_pts(x, y, R*0.18, R*0.18, 24), '#4a6a8a', lw=5)

def sh_s_intro(T, t, t0):
    u = t - t0; c = T.c
    if u < 2.4: return go_planet('SATURN', 5, r=240)(T, t, t0)
    cam(T, 960, 540, 1.0); space(T, t)
    pole(T, 960, 560, 330*ease((u - 2.4)/0.5) + 10, t)
    kin(c, t, 'NORTH POLE', t0 + 2.6, W/2, 120, 90, SKYB, -0.02)

def sh_s_hex(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    pole(T, 820, 580, 340, t)
    k = ease((u - 1.0)/0.6)
    if k > 0:
        a0 = 0.1 + math.pi/3*0; a1 = a0 + math.pi/3
        p0 = (820 + 340*math.cos(a0), 580 + 340*math.sin(a0)); p1 = (820 + 340*math.cos(a1), 580 + 340*math.sin(a1))
        T.stroke([p0, p1], lw=14, col=PINK)
        earth(T, 1560, 640, 150*k, t)
        T.stroke([(1410, 830), (1710, 830)], lw=8, col=MINT)
        label(c, 'EARTH', 1560, 860, 50, '#ffffff', 0, k, FONT, 8)
    label(c, 'A HEXAGON!', W/2, 110, 110, SKYB, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.6: kin(c, t, 'EACH SIDE > EARTH', t0 + 2.6, 1500, 300, 70, PINK, -0.02)

def sh_s_who(T, t, t0):
    def prop(T, t, u):
        T.shape([(1450 + 120*math.cos(a), 320 + 120*math.sin(a)) for a in [k*math.pi/3 for k in range(6)]], '#7aa0c0', lw=7)
        T.stroke([(1600, 200), (1530, 270)], lw=18, col=GOLD)
    kiko_r(prop, 'WHO DREW THAT?!', SKYB, brow=0.9, sm=-0.4, o=0.9, er=54, look=(-0.6, -0.5), armF=((-160, -220), 40))(T, t, t0)

def sh_s_jet(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.1 - 0.02*u); space(T, t)
    pole(T, 960, 580, 360, t)
    hexa(T, 960, 580, 360, t, flow=True)
    label(c, 'JET STREAM', W/2, 110, 110, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    label(c = c, txt='A RIVER OF WIND', x=W/2, y=890, size=64, col=GOLD, rot=0, k=back((u - 1.2)/0.3, 1.5), font=FONT, lw=8)

def sh_s_wind(T, t, t0):
    return speed_bars([JET, SATB], 'WIND SPEED')(T, t, t0)

def sh_s_jetfast(T, t, t0):
    kiko_r(lambda T, t, u: jet_plane(T, 1450 + 60*math.sin(t), 320, 0.9, t), 'FASTER THAN A JET!', GOLD, brow=0.9, sm=-0.3, o=1.0, er=54, look=(-0.6, -0.5), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_s_twice(T, t, t0):
    return speed_bars([JET, SATB], 'WIND SPEED', '2x!')(T, t, t0)

# ---------------- chapter 7: uranus
def sh_u_intro(T, t, t0):
    u = t - t0; c = T.c
    go_planet('URANUS', 6, 'ON ITS SIDE!', PINK, r=260)(T, t, t0)

def sh_u_orbit(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    sun(T, 960, 560, 110, t)
    T.stroke(ellipse_pts(960, 560, 640, 300, 72) + [ellipse_pts(960, 560, 640, 300, 72)[0]], lw=5, col='#ffffff', alpha=0.4)
    a = 0.5 + u*0.35
    for k in range(4):
        b = k*math.pi/2 + a*0.0 + 0.3
        x = 960 + 640*math.cos(b); y = 560 + 300*math.sin(b)
        uranus_p(T, x, y, 60, t)
        T.stroke([(x - 120, y - 6), (x + 120, y + 6)], lw=6, col=GOLD)
    label(c, 'POLES TAKE TURNS FACING THE SUN', W/2, 110, 64, GOLD, 0, back((u - 0.3)/0.3, 1.5))

def daynight_u(T, c, t, u, night):
    cam(T, 960, 560, 1.0 + 0.01*u)
    ground_scene(T, t, '#050510' if night else '#4fb0c8', '#141430' if night else '#cff4f8', '#4a7a8a' if night else '#a8e0ea', '#3a6070' if night else '#86c8d6', stars=night, sunr=0 if night else 60, sunx=1500, suny=200)

def sh_u_day(T, t, t0):
    u = t - t0; c = T.c
    daynight_u(T, c, t, u, False)
    suit_kiko(T, t, 1150, FLOOR + 80, 0.8, brow=0.6, sm=1.0, er=48, look=(0.4, -0.6))
    n = int(clamp((u - 0.4)/3.0)*42)
    label(c, f'{n} YEARS', 520, 330, 140, GOLD, 0, 1.0)
    label(c, 'OF SUNLIGHT', 520, 470, 80, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    label(c, '1 YEAR = 84 EARTH YEARS', W/2, 880, 56, '#ffffff', 0, back((u - 1.0)/0.3, 1.5), FONT, 8)

def sh_u_night(T, t, t0):
    u = t - t0; c = T.c
    daynight_u(T, c, t, u, True)
    suit_kiko(T, t, 1150, FLOOR + 80, 0.8, brow=0.9, sm=-0.6, o=0.6, er=50, look=(0.4, -0.6))
    label(c, '42 YEARS', 520, 330, 140, '#9fb0ff', 0, back(u/0.3, 1.5))
    label(c, 'OF DARKNESS', 520, 470, 80, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))

def sh_u_sleep(T, t, t0):
    def prop(T, t, u):
        moon(T, 1450, 300, 80)
        for i in range(3): label(T.c, 'Z', 1300 + i*70, 470 - i*60, 50 + i*14, '#ffffff', 0.2, clamp((u - 0.5 - i*0.3)/0.3), FONT, 8)
    kiko_r(prop, 'MY WHOLE CHILDHOOD?!', LILAC, brow=0.9, sm=-0.5, o=0.9, er=54, look=(-0.6, -0.5), armF=((-160, -150), 40))(T, t, t0)

def sh_u_cold(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); surf(T, t, 'URANUS')
    suit_kiko(T, t, 1150 + jitter(t, 5), FLOOR + 80, 0.8, brow=0.9, sm=-0.8, o=0.6, er=50, look=(0.3, -0.3), tremble=1.0)
    for i in range(5): T.shape([(1080 + i*30, FLOOR - 220), (1092 + i*30, FLOOR - 220), (1086 + i*30, FLOOR - 170 - (i % 2)*20)], ICE, lw=3)
    thermo(T, c, 420, 760, 0.05 + 0.5*(1 - ease((u - 0.4)/1.5)), SKYB, '−224°C', (u - 1.4)/0.3)
    if u > 2.2: kin(c, t, 'COLDEST AIR!', t0 + 2.2, 1450, 200, 90, SKYB, -0.03)

def sh_u_vs(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    sun(T, -100, 560, 240, t)
    uranus_p(T, 820, 560, 130, t); neptune_p(T, 1500, 560, 130, t)
    label(c, 'URANUS', 820, 780, 60, URAC, 0, 1.0, FONT, 8); label(c, 'NEPTUNE', 1500, 780, 60, '#7f9fff', 0, 1.0, FONT, 8)
    if u > 0.8: T.stroke([(1000, 300), (1400, 300)], lw=10, col='#ffffff'); label(c, 'FARTHER', 1200, 240, 50, '#ffffff', 0, back((u - 0.8)/0.3, 1.5), FONT, 8)
    if u > 1.8: stamp(c, 'BUT COLDER?!', 820, 900, (u - 1.8)/0.3, SKYB, -0.08, 90)

def sh_u_mystery(T, t, t0):
    def ex(T, t, u, cx, cy, R): label(T.c, '?', cx + 90, cy - 80, 120, GOLD, 0.1, 1.0)
    nova_r(win('URANUS', ex), 'STILL A MYSTERY!', SKYB, brow=0.9, sm=0.5, armF=((-150, -240), 40))(T, t, t0)

# ---------------- chapter 8: neptune
def sh_n_intro(T, t, t0):
    return go_planet('NEPTUNE', None, 'WILDEST WEATHER', GOLD, r=300)(T, t, t0)

def sh_n_wind(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    neptune_p(T, 760, 560, 360, t)
    wind_streaks(T, t, 30, '#ffffff', 3000, 260, 600, 0.75, 8)
    label(c, '2,000+ km/h', 1450, 180, 110, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    label(c, 'FASTEST WINDS', 1450, 880, 80, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))

def sh_n_vs(T, t, t0):
    return speed_bars([JET, SATB, NEPBAR], 'WIND SPEED', 'WINNER!', MINT)(T, t, t0)

def sh_n_sound(T, t, t0):
    return speed_bars([JET, SATB, NEPBAR], 'FASTER THAN SOUND', 'SUPERSONIC!', RED, sound=True)(T, t, t0)

def sh_n_breeze(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); surf(T, t, 'NEPTUNE', hills=False)
    wind_streaks(T, t, 34, '#ffffff', 2600)
    x = 400 + 1800*ease((u - 1.2)/1.8)
    suit_kiko(T, t, x, FLOOR + 80 - 300*ease((u - 1.2)/1.8), 0.75, brow=0.9, sm=-0.8, o=1.0, er=56, look=(-0.7, -0.4), armF=((-200, -150), 40), armB=((200, -150), -40), headtilt=0.2)
    kin(c, t, 'WHOOSH!', t0 + 1.2, W/2, 180, 130, GOLD, -0.04)

def cutaway(T, x, y, R, t):
    for k, col in ((1.0, NEPB), (0.78, '#2a3fb0'), (0.52, '#3a2a8a'), (0.25, '#8a6a4a')):
        T.shape(ellipse_pts(x, y, R*k, R*k, 60, math.pi, 2*math.pi) + [(x + R*k, y), (x - R*k, y)], col, lw=6)

def sh_n_diamonds(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    cutaway(T, 960, 900, 700, t)
    diamond_rain(T, 600, 380, 720, 460, t, 26, 1.0, 80)
    label(c, 'DIAMOND RAIN?!', W/2, 110, 130, ICE, 0, back((u - 0.4)/0.3, 1.5))

def sh_n_squeeze(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1a1a4a', '#2a2a6a')
    k = ease((u - 0.6)/2.0)
    for i in range(12):
        a = i*0.52
        d = 260*(1 - k) + 20
        T.dot(960 + d*math.cos(a), 540 + d*math.sin(a), 22, '#3a3a3a')
    for i in range(4):
        a = i*math.pi/2 + 0.78; r0 = 520 - 120*k
        T.stroke([(960 + r0*math.cos(a), 540 + r0*math.sin(a)), (960 + (r0 - 140)*math.cos(a), 540 + (r0 - 140)*math.sin(a))], lw=18, col=PINK)
    if k > 0.95: diamond(T, 960, 540, 4.0*ease((u - 2.6)/0.4) + 0.01)
    label(c, 'CARBON', W/2, 120, 90, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    label(c, 'HUGE PRESSURE', 300, 880, 56, PINK, 0, back((u - 0.8)/0.3, 1.5), FONT, 8)
    if u > 2.8: label(c, '→ DIAMONDS?', 1560, 880, 70, ICE, 0, back((u - 2.8)/0.3, 1.5))

def sh_n_sink(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 700, 1.4 + 0.02*u); space(T, t)
    cutaway(T, 960, 900, 700, t)
    diamond_rain(T, 700, 460, 520, 420, t, 30, 1.2, 60)
    kin(c, t, 'SINKING LIKE HAIL', t0 + 0.4, W/2, 140, 90, GOLD, -0.02)

def sh_n_lab(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); office(T, t)
    T.shape(rect(160, 520, 460, 200), '#8a9bb5', lw=8); T.shape(rect(620, 590, 200, 60), '#c9d2de', lw=6)
    T.shape(rect(1250, 520, 260, 260), '#ffffff', lw=8)
    if u > 1.0: T.stroke([(820, 620), (1250, 640)], lw=14, col=RED); flash(c, t, t0 + 1.0, 0.15, 0.6)
    if u > 1.3:
        for i in range(6): diamond(T, 1300 + (i % 3)*80, 600 + (i//3)*90, 0.9)
    label(c, 'LAB TEST, 2017', W/2, 110, 96, GOLD, 0, back((u - 0.2)/0.3, 1.5))
    if u > 2.6: stamp(c, 'TINY DIAMONDS!', 1380, 860, (u - 2.6)/0.3, MINT, -0.08, 90)

def sh_n_move(T, t, t0):
    kiko_r(lambda T, t, u: diamond_rain(T, 1320, 220, 300, 420, t, 12, 1.3), 'MOVING TO NEPTUNE!', ICE, brow=0.9, sm=1.0, er=52, look=(-0.6, -0.5), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_n_magic(T, t, t0):
    nova_r(win('NEPTUNE'), 'VERY MAGIC SUIT!', GOLD, brow=0.6, sm=0.9, armF=((-150, -140), 40))(T, t, t0)

# ---------------- chapter 9: recap
def recap(items, title=None):
    def f(T, t, t0):
        u = t - t0; c = T.c
        cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
        n = len(items); gap = 1920/(n + 1)
        for i, (name, txt) in enumerate(items):
            k = clamp((u - i*1.4)/0.3)
            if k <= 0: continue
            x = gap*(i + 1)
            PDRAW[name](T, x, 500, 110*k + 1 if name != 'SATURN' else 80*k + 1, t)
            label(c, name, x, 700, 50, PCOL[name], 0, back(k, 1.5), FONT, 8)
            label(c, txt, x, 780, 40, '#ffffff', 0, back(k, 1.5), FONT, 8)
        if title: label(c, title, W/2, 120, 100, MINT, 0, back(u/0.3, 1.5))
    return f

def sh_r_earth(T, t, t0):
    kiko_r(lambda T, t, u: earth(T, 1450, 320, 100, t), 'BORING?', MINT, brow=0.3, sm=-0.2, er=46, look=(-0.6, -0.4))(T, t, t0)

def sh_r_home(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.012*u); street(T, t, par=False)
    for i in range(8):
        T.shape(ellipse_pts(300 + i*200, FLOOR + 80 + (i % 2)*30, 70, 18, 14), '#7fc8ff', lw=4)
    draw_kiko(T, kiko_talk(t, dict(x=1100, y=FLOOR + 80 - 40*abs(math.sin(t*3)), s=0.8, face=-1, look=(-0.4, -0.3), brow=0.6, sm=1.0, er=48, armF=((-60, -260), 10), armB=((60, -260), -10))))
    label(c, 'BREATHE + SPLASH!', W/2, 110, 96, MINT, 0, back((u - 0.4)/0.3, 1.5))

def sh_r_sweet(T, t, t0):
    two_r(win('EARTH'), kp=dict(brow=0.5, sm=0.9, er=46, look=(-0.4, -0.6)), np_=dict(brow=0.5, sm=0.8, look=(0.4, -0.6)))(T, t, t0)

def sh_poll(T, t, t0):
    sh_end(T, t, t0, poll=('A: SNOW ON MARS', 'B: DIAMOND RAIN'), poll_t=(3.0, 5.4))

def sh_pick_b(T, t, t0):
    kiko_r(lambda T, t, u: diamond_rain(T, 1320, 220, 300, 420, t, 10, 1.2), 'B! DIAMONDS!', '#3a8fd8', par=True, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

# ---------------- assembly
def punch(fn, z=1.12, dx=0.0):
    def g(T, t, t0):
        c = T.c; c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 + dx, -H/2)
        fn(T, t, t0); c.restore()
    return g

sh_merc = go_planet('MERCURY', 1); sh_mars = go_planet('MARS', 3, 'THE RED PLANET', MARSR)
sh_r1 = recap([('MERCURY', 'OVEN + FREEZER'), ('VENUS', 'ACID CLOUDS')], 'RECAP')
sh_r2 = recap([('MARS', 'DUST + DRY ICE SNOW'), ('JUPITER', 'GIANT STORM')])
sh_r3 = recap([('SATURN', 'HEXAGON'), ('URANUS', '42-YEAR NIGHT'), ('NEPTUNE', 'DIAMOND RAIN?')])

SHOT_BY_LINE = [
    sh_c1, sh_c_wind, sh_c_storm, sh_diamonds_q, sh_lineup, sh_promise, sh_weather_girl, sh_air_rule, sh_got_it,
    sh_merc, sh_exo, sh_m_board, sh_m_day, sh_m_night, sh_oven, sh_not_hottest,
    sh_v_far, sh_v_465, sh_v_why, sh_v_blanket, sh_v_90, sh_v_elephant, sh_v_acid, sh_v_umbrella, sh_v_never, sh_v_take,
    sh_mars, sh_ma_thin, sh_ma_cold, sh_ma_what, sh_ma_storm, sh_ma_2018, sh_ma_hair, sh_ma_snow, sh_ma_phoenix, sh_ma_dryice, sh_ma_snowball, sh_rehook,
    sh_j_intro, sh_j_spot, sh_j_wider, sh_j_grandpa, sh_j_juno, sh_j_mush, sh_j_funny,
    sh_s_intro, sh_s_hex, sh_s_who, sh_s_jet, sh_s_wind, sh_s_jetfast, sh_s_twice,
    sh_u_intro, sh_u_orbit, sh_u_day, sh_u_night, sh_u_sleep, sh_u_cold, sh_u_vs, sh_u_mystery,
    sh_n_intro, sh_n_wind, sh_n_vs, sh_n_sound, sh_n_breeze, sh_n_diamonds, sh_n_squeeze, sh_n_sink, sh_n_lab, sh_n_move, sh_n_magic,
    sh_r1, sh_r2, sh_r3, sh_r_earth, sh_r_home, sh_r_sweet, sh_poll, sh_pick_b, None,
]
NO_PUNCH = {sh_c1, sh_lineup, sh_promise, sh_air_rule, sh_m_board, sh_m_day, sh_m_night, sh_v_far, sh_v_465, sh_v_90, sh_v_blanket, sh_v_never,
            sh_ma_thin, sh_ma_cold, sh_ma_storm, sh_ma_2018, sh_ma_phoenix, sh_ma_dryice, sh_j_intro, sh_j_wider, sh_j_mush, sh_j_juno,
            sh_s_intro, sh_s_hex, sh_s_jet, sh_s_wind, sh_s_twice, sh_u_orbit, sh_u_day, sh_u_night, sh_u_cold, sh_u_vs, sh_n_wind,
            sh_n_vs, sh_n_sound, sh_n_diamonds, sh_n_squeeze, sh_n_lab, sh_r1, sh_r2, sh_r3, sh_poll, sh_r_home, sh_merc, sh_mars,
            sh_c_storm, sh_weather_girl}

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
    burst(c, 1920, 1080, 560, 560, '#1f3a9c', '#0b0a2a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    for (x, y, r, ph) in STARS[:120]: T.dot(x % 1920, y % 1080, r, '#ffffff')
    neptune_p(T, 560, 620, 380, 0.3)
    _r = random.Random(3)
    for i in range(16):
        diamond(T, _r.uniform(240, 900), _r.uniform(330, 1000), _r.uniform(1.3, 2.2))
    draw_kiko(T, dict(t=3.0, x=1500, y=1560, s=1.35, face=-1, look=(-0.7, -0.5), brow=0.9, sm=-0.9, o=1.0, er=54, armF=((-60, -260), 10), armB=((60, -260), -10)))
    big_text(c, 'IT RAINS', 1420, 170, 170, max_w=900)
    big_text(c, 'DIAMONDS?!', 1420, 350, 170, hl=0, hl_col='#7fe8ff', max_w=900)
    emoji_burst(c, 300, 930, 130, 'NEPTUNE!', '#ffd43b', -0.1)
    arrow(c, 1080, 470, 820, 560, '#ff2d55', 26)
