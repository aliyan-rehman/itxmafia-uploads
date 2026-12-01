"""LONG07 - How BIG is the universe, really? (16:9 DEEP DIVE, size comparison, search-first title from FORMATS.md 4c GAP)
Research gate (2026-12-01): curiosity 5, relatable 4, visual 5, certainty 4, freshness 3 = 21/25 (fresh angle: a zoom-out
ladder hosted by Nova and Kiko, with Voyager 1's brand-new one-light-day record from November 2026 as a timely step, and
the 'bigger than it is old' paradox as the final wow).
Facts and sources (2+ each):
- Earth ~12,742 km wide (~7,900 mi); circumference ~40,075 km -> ~17 days nonstop at 100 km/h (NASA Earth facts; Britannica).
- Moon average distance ~384,400 km (~30 Earth widths) (NASA; Live Science). All other planets' diameters add up to
  ~380,000 km, so they fit in the gap when the Moon is far (apogee ~405,500 km) (Universe Today; BBC Sky at Night).
- Sun ~109 Earths wide; ~1.3 million Earths by volume (NASA / Caltech IPAC Cool Cosmos; Space.com).
- Sun ~150 million km away; light 300,000 km/s takes ~8 min 20 s (NASA; Britannica).
- Voyager 1 (launched 1977) reached one light-day (~25.9 billion km) from Earth around 17-18 Nov 2026 (NASA SVS 'One
  Light-Day, Explained'; EarthSky; BBC Sky at Night; Tom's Hardware).
- Light-year ~9.46 trillion km (NASA; Britannica). Proxima Centauri ~4.24 ly (NASA; ESO). Voyager ~17 km/s -> ~75,000 yr.
- Milky Way ~100,000 ly across, 100-400 billion stars, Sun in a spiral arm (Orion Arm) (NASA Science; Space.com).
- Hubble Deep Field (Dec 1995, ~10 days of exposure) ~3,000 galaxies in a tiny patch (NASA/STScI; ESA Hubble).
- Andromeda ~2.5 million ly (NASA; ESA). Galaxies: hundreds of billions, up to ~2 trillion estimated (Conselice et al.
  2016 via Science News / NPR; Caltech IPAC).
- Universe age 13.8 billion yr; observable universe radius ~46 billion ly, diameter ~93 billion ly, because space expanded
  while light travelled (Britannica 'observable universe'; Discover; Astronomy.com). Whole universe size unknown, maybe
  infinite (Britannica; Astronomy.com).
Original cast only. No brands. Never look at the Sun line included for safety."""
LINES = [
 # 1 cold open (result first)
 {"who": "KIKO", "text": "Nova, how big is the universe? Like, really?", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "The part we can see is about ninety three billion light years across. But it's only thirteen point eight billion years old.", "gap": 0.3, "ch": 1,
  "cap": "The part we can see is about 93 billion light-years across. But it's only 13.8 billion years old."},
 {"who": "KIKO", "text": "Wait. How is it bigger than it is old?!", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "By the end, you'll know. Let's zoom out, one step at a time.", "gap": 0.8, "ch": 1},
 # 2 you and earth
 {"who": "NOVA", "text": "Step one: you. Most people are under two metres tall. That's about six and a half feet.", "gap": 0.3, "ch": 2,
  "cap": "Step one: you. Most people are under 2 metres tall. That's about 6.5 feet."},
 {"who": "KIKO", "text": "I'm a very respectable one point two metres, thank you.", "gap": 0.3, "ch": 2, "cap": "I'm a very respectable 1.2 metres, thank you."},
 {"who": "NOVA", "text": "Now zoom out. Planet Earth is about twelve thousand seven hundred kilometres wide. Almost eight thousand miles.", "gap": 0.3, "ch": 2,
  "cap": "Now zoom out. Planet Earth is about 12,700 km wide. Almost 8,000 miles."},
 {"who": "NOVA", "text": "You'd need about seven and a half million people, head to toe, just to reach across it.", "gap": 0.3, "ch": 2,
  "cap": "You'd need about 7.5 million people, head to toe, just to reach across it."},
 {"who": "KIKO", "text": "That's a lot of shoulders to stand on.", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "And if you drove all the way around it, nonstop, at a hundred kilometres an hour, it would take about seventeen days.", "gap": 0.3, "ch": 2,
  "cap": "And driving all the way around it, nonstop at 100 km/h (62 mph), would take about 17 days."},
 {"who": "KIKO", "text": "Seventeen days with no bathroom breaks? No thanks.", "gap": 0.8, "ch": 2, "cap": "17 days with no bathroom breaks? No thanks."},
 # 3 earth to moon
 {"who": "NOVA", "text": "Next stop: the Moon. It looks close. But it's about three hundred eighty four thousand kilometres away.", "gap": 0.3, "ch": 3,
  "cap": "Next stop: the Moon. It looks close. But it's about 384,000 km away (239,000 miles)."},
 {"who": "NOVA", "text": "That's about thirty Earths, lined up in a row.", "gap": 0.3, "ch": 3, "cap": "That's about 30 Earths, lined up in a row."},
 {"who": "KIKO", "text": "Thirty?! In pictures they're always side by side!", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Pictures squeeze space a lot. And here's the crazy part.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Take every other planet. Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Line them all up in that gap. When the Moon is at its farthest, they all fit!", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "Even Jupiter? The giant one?", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Even Jupiter. Space is mostly... space.", "gap": 0.8, "ch": 3},
 # 4 the sun
 {"who": "NOVA", "text": "Now, the Sun. It's about one hundred and nine Earths wide.", "gap": 0.3, "ch": 4, "cap": "Now, the Sun. It's about 109 Earths wide."},
 {"who": "NOVA", "text": "If the Sun were a hollow ball, you could squeeze about one point three million Earths inside.", "gap": 0.3, "ch": 4,
  "cap": "If the Sun were a hollow ball, you could squeeze about 1.3 million Earths inside."},
 {"who": "KIKO", "text": "One point three million! Like gumballs in a giant jar!", "gap": 0.3, "ch": 4, "cap": "1.3 million! Like gumballs in a giant jar!"},
 {"who": "NOVA", "text": "And the Sun is about one hundred and fifty million kilometres away.", "gap": 0.3, "ch": 4,
  "cap": "And the Sun is about 150 million km away (93 million miles)."},
 {"who": "NOVA", "text": "Light is the fastest thing there is. Three hundred thousand kilometres every second.", "gap": 0.3, "ch": 4,
  "cap": "Light is the fastest thing there is. 300,000 km every second."},
 {"who": "NOVA", "text": "Even so, sunlight takes about eight minutes to reach us.", "gap": 0.3, "ch": 4, "cap": "Even so, sunlight takes about 8 minutes to reach us."},
 {"who": "KIKO", "text": "So the Sun I see is eight minutes old?", "gap": 0.3, "ch": 4, "cap": "So the Sun I see is 8 minutes old?"},
 {"who": "NOVA", "text": "Its light is. But never look straight at the Sun! Not even for science.", "gap": 0.8, "ch": 4},
 # 5 voyager and light-years
 {"who": "NOVA", "text": "That's why space uses light as a ruler. A light minute. A light day. A light year.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Our farthest spacecraft is a probe called Voyager One. It launched in nineteen seventy seven.", "gap": 0.3, "ch": 5,
  "cap": "Our farthest spacecraft is a probe called Voyager 1. It launched in 1977."},
 {"who": "NOVA", "text": "And this November, it became the first spacecraft ever to reach one full light day from Earth.", "gap": 0.3, "ch": 5,
  "cap": "And this November (2026), it became the first spacecraft ever to reach one full light-day from Earth."},
 {"who": "NOVA", "text": "That's almost twenty six billion kilometres. A message from us takes a whole day to reach it.", "gap": 0.3, "ch": 5,
  "cap": "That's almost 26 billion km. A message from us takes a whole day to reach it."},
 {"who": "KIKO", "text": "Forty nine years of flying... and it's one light day away?", "gap": 0.3, "ch": 5, "cap": "49 years of flying... and it's one light-day away?"},
 {"who": "NOVA", "text": "Yep. And one light year is three hundred and sixty five times farther. About nine and a half trillion kilometres.", "gap": 0.3, "ch": 5,
  "cap": "Yep. And one light-year is 365 times farther. About 9.5 trillion km."},
 {"who": "KIKO", "text": "Hold on. My brain is buffering.", "gap": 0.8, "ch": 5},
 # 6 the nearest star
 {"who": "NOVA", "text": "So how far is the nearest star after the Sun? It's called Proxima Centauri.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "It's about four point two light years away.", "gap": 0.3, "ch": 6, "cap": "It's about 4.2 light-years away."},
 {"who": "NOVA", "text": "At Voyager's speed, the trip would take about seventy five thousand years.", "gap": 0.3, "ch": 6,
  "cap": "At Voyager's speed, the trip would take about 75,000 years."},
 {"who": "KIKO", "text": "Snacks. We would need so many snacks.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "And that's just our next door neighbour. But the weirdest part is still coming.", "gap": 0.8, "ch": 6},
 # 7 the milky way
 {"who": "NOVA", "text": "Zoom out again. Our Sun is just one star in a galaxy called the Milky Way.", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "The Milky Way holds somewhere between one hundred and four hundred billion stars.", "gap": 0.3, "ch": 7,
  "cap": "The Milky Way holds somewhere between 100 and 400 billion stars."},
 {"who": "NOVA", "text": "It's about one hundred thousand light years across. Light needs a hundred thousand years just to cross it.", "gap": 0.3, "ch": 7,
  "cap": "It's about 100,000 light-years across. Light needs 100,000 years just to cross it."},
 {"who": "KIKO", "text": "Okay, and where are we on the map?", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "Out in one of the spiral arms. Not the middle. Kind of the suburbs.", "gap": 0.3, "ch": 7},
 {"who": "KIKO", "text": "I love the suburbs. Quiet. Good parking.", "gap": 0.8, "ch": 7},
 # 8 galaxies everywhere
 {"who": "NOVA", "text": "In nineteen ninety five, the Hubble space telescope stared at one tiny, dark patch of sky for ten days.", "gap": 0.3, "ch": 8,
  "cap": "In 1995, the Hubble Space Telescope stared at one tiny, dark patch of sky for 10 days."},
 {"who": "NOVA", "text": "That empty looking patch was full of about three thousand galaxies.", "gap": 0.3, "ch": 8,
  "cap": "That empty-looking patch was full of about 3,000 galaxies."},
 {"who": "KIKO", "text": "In the EMPTY bit?!", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Each one with millions or billions of stars. Our big neighbour, Andromeda, is two and a half million light years away.", "gap": 0.3, "ch": 8,
  "cap": "Each one with millions or billions of stars. Our big neighbour, Andromeda, is 2.5 million light-years away."},
 {"who": "NOVA", "text": "Scientists estimate the universe we can see holds hundreds of billions of galaxies. Maybe even two trillion.", "gap": 0.3, "ch": 8,
  "cap": "Scientists estimate the universe we can see holds hundreds of billions of galaxies. Maybe even 2 trillion."},
 {"who": "KIKO", "text": "I can't even count my socks.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Nobody counts them one by one. Scientists count a small patch, then multiply.", "gap": 0.8, "ch": 8},
 # 9 the edge (biggest wow)
 {"who": "NOVA", "text": "Now, the big question from the start. The universe is thirteen point eight billion years old.", "gap": 0.3, "ch": 9,
  "cap": "Now, the big question from the start. The universe is 13.8 billion years old."},
 {"who": "NOVA", "text": "So you'd think we could only see thirteen point eight billion light years in every direction.", "gap": 0.3, "ch": 9,
  "cap": "So you'd think we could only see 13.8 billion light-years in every direction."},
 {"who": "KIKO", "text": "Makes sense. That's as far as light could travel.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "But space itself has been stretching the whole time. Like a balloon being blown up.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "While old light was on its way to us, space stretched, and carried those far galaxies even farther away.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Today, the edge of what we can see is about forty six billion light years away, in every direction.", "gap": 0.3, "ch": 9,
  "cap": "Today, the edge of what we can see is about 46 billion light-years away, in every direction."},
 {"who": "NOVA", "text": "Double it, and the observable universe is about ninety three billion light years across.", "gap": 0.3, "ch": 9,
  "cap": "Double it, and the observable universe is about 93 billion light-years across."},
 {"who": "KIKO", "text": "So it's bigger than it is old... because space stretches!", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Exactly. And here's the wildest part. That's only the part we can see.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "The whole universe could be much bigger. It might even go on forever. Scientists don't know yet.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Forever?! Like, no edge at all?", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "No edge that we know of. Just more space, and more galaxies.", "gap": 0.8, "ch": 9},
 # 10 recap + poll
 {"who": "NOVA", "text": "Quick recap. You. Earth. The Moon, thirty Earths away. The Sun, a million Earths big.", "gap": 0.3, "ch": 10,
  "cap": "Quick recap. You. Earth. The Moon, 30 Earths away. The Sun, a million Earths big."},
 {"who": "NOVA", "text": "Voyager, one light day. Proxima, four light years. The Milky Way, a hundred thousand. And the universe we see, ninety three billion.", "gap": 0.3, "ch": 10,
  "cap": "Voyager: 1 light-day. Proxima: 4 light-years. Milky Way: 100,000. The universe we see: 93 billion."},
 {"who": "KIKO", "text": "And me. One point two metres. Still very important.", "gap": 0.3, "ch": 10, "cap": "And me. 1.2 metres. Still very important."},
 {"who": "NOVA", "text": "Very important. So which fact blew your mind more? All the planets fit between Earth and the Moon? Or the universe is bigger than it is old?", "gap": 0.3, "ch": 10},
 {"who": "KIKO", "text": "Bigger than it is old! Easy!", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Tell us in the comments. And for more space, find out why a day on Venus is longer than its year. A new parallel world, every day.", "gap": 1.8, "ch": 10},
]
CHAPTERS = {1: 'How big is the universe?', 2: 'You vs planet Earth', 3: 'All planets fit to the Moon?', 4: 'The Sun: 1.3 million Earths',
            5: 'Voyager 1: one light-day', 6: 'The nearest star', 7: 'The Milky Way', 8: 'Trillions of galaxies?',
            9: 'Bigger than it is old?!', 10: 'Recap + your turn'}
META = dict(id='long07_universe_size', title='How BIG Is the Universe, Really? (Size Comparison) \U0001F300',
    description=("How big is the universe, really? A size comparison from you to the edge of everything we can see, with Nova and Kiko.\n"
                 "We zoom out step by step: Earth (about 12,700 km wide), the Moon (30 Earths away, and every other planet fits in that gap "
                 "when the Moon is farthest), the Sun (109 Earths wide, about 1.3 million Earths inside), Voyager 1 (first spacecraft to "
                 "reach one light-day from Earth, in November 2026), Proxima Centauri (4.2 light-years), the Milky Way (100,000 "
                 "light-years, 100-400 billion stars), the Hubble Deep Field (about 3,000 galaxies in one tiny patch) and the observable "
                 "universe: about 93 billion light-years across, even though it is only 13.8 billion years old. We explain why.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NASA Science; NASA Goddard SVS (Voyager 1 one light-day, 2026); Caltech IPAC Cool Cosmos; ESA/Hubble; "
                 "Britannica (observable universe); Space.com; Universe Today; Astronomy.com; Conselice et al. 2016 (galaxy count).\n\n"
                 "#universe #sizecomparison #space #science #swirlverse"),
    tags=['how big is the universe', 'universe size comparison', 'size of the universe', 'observable universe',
          'how big is space', 'voyager 1 light day', 'milky way size', 'space facts', 'science explained', 'swirlverse'])
THINK = (6, 7)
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

# ---------------- chapter 1: cold open
def sh_cold_universe(T, t, t0):
    u = t - t0; c = T.c
    z = 2.6*math.exp(-0.35*u) + 0.9
    cam(T, 960, 540, z); space(T, t)
    for i in range(70):
        a = i*2.399; rr = 60 + 700*math.sqrt(i/70)
        galaxy(T, 960 + rr*math.cos(a), 540 + rr*0.6*math.sin(a), 18 + (i % 5)*6, t, ('#c9a7ff', '#4fd8ff', '#ff8fb8', '#ffd43b')[i % 4], tilt=0.6, arms=3)
    if u > 0.6: kin(c, t, 'HOW BIG?!', t0 + 0.6, W/2, 200, 120, GOLD, -0.03)

def sh_cold_93(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.02*u); space(T, t)
    R = 380
    T.glow(960, 560, R, '#7b5cff', ((1.1, 0.25),))
    T.shape(ellipse_pts(960, 560, R, R, 64), None, lw=8)
    for i in range(50):
        a = i*2.399; rr = R*0.95*math.sqrt(i/50)
        galaxy(T, 960 + rr*math.cos(a), 560 + rr*math.sin(a), 14, t, ('#c9a7ff', '#4fd8ff', '#ff8fb8')[i % 3], tilt=0.6, arms=3)
    label(c, '93 BILLION', W/2, 140, 110, GOLD, -0.02, back((u - 0.4)/0.3, 1.5))
    label(c, 'LIGHT-YEARS ACROSS', W/2, 245, 54, '#ffffff', 0, back((u - 0.8)/0.3, 1.5), FONT, 10)
    if u > 3.6:
        label(c, 'AGE: 13.8 BILLION YEARS', W/2, 900, 64, PINK, 0.02, back((u - 3.6)/0.3, 1.5))

def sh_cold_wait(T, t, t0):
    def prop(T, t, u):
        label(T.c, '93 > 13.8 ?!', 1450, 330, 90, GOLD, 0.05, back((u - 0.3)/0.3, 1.6))
    kiko_r(prop, None, brow=0.9, sm=-0.5, o=0.8, er=52, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 2))(T, t, t0)

def sh_zoom_promise(T, t, t0):
    def extra(T, t, u):
        for i in range(5):
            k = back((u - 0.5 - i*0.3)/0.3, 1.5)
            if k <= 0.01: continue
            x = 640 + i*160; y = 150
            T.shape(ellipse_pts(x, y, 48*k, 48*k, 30), ('#3a8fd8', '#d9d6e6', '#ffd43b', '#c9a7ff', '#7b5cff')[i], lw=6)
            if i < 4: T.stroke([(x + 58, y), (x + 100, y)], lw=8, col='#ffffff')
        kin(T.c, t, 'ZOOM OUT!', t0 + 2.2, 960, 330, 80, MINT, 0.03)
    two_r(extra, kp=dict(brow=0.9, sm=0.9, er=48, look=(-0.6, -0.4)), np_=dict(brow=0.8, sm=0.8, armF=((-200, -200), 30)))(T, t, t0)

# ---------------- chapter 2: you and earth
def sh_you(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f3a2a', '#2c5040')
    label(c, 'STEP 1: YOU', W/2, 130, 90, MINT, 0, back(u/0.3, 1.4))
    draw_nova(T, nova_talk(t, dict(x=760, y=FLOOR + 60, s=0.9, face=1, look=(0.6, -0.2), brow=0.6, sm=0.6)))
    T.stroke([(1060, FLOOR + 60), (1060, FLOOR + 60 - 560)], lw=10, col=GOLD)
    for k in range(5): T.stroke([(1040, FLOOR + 60 - k*140), (1080, FLOOR + 60 - k*140)], lw=8, col=GOLD)
    label(c, '< 2 m', 1270, 380, 80, GOLD, 0, back((u - 0.8)/0.3, 1.5))
    label(c, '(6.5 ft)', 1270, 480, 50, '#ffffff', 0, back((u - 1.2)/0.3, 1.5), FONT, 9)

def sh_kiko_height(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f3a2a', '#2c5040')
    draw_kiko(T, kiko_talk(t, dict(x=860, y=FLOOR + 60, s=0.9, face=1, look=(0.6, -0.3), brow=0.8, sm=0.9, er=46, armF=((-60, -240), 10))))
    T.stroke([(1120, FLOOR + 60), (1120, FLOOR + 60 - 470)], lw=10, col=PINK)
    kin(c, t, '1.2 m', t0 + 0.5, 1340, 400, 90, PINK, 0.03)
    if u > 2.0: kin(c, t, 'RESPECT.', t0 + 2.0, 1340, 540, 60, '#ffffff', -0.03)

def sh_earth_zoom(T, t, t0):
    u = t - t0; c = T.c
    z = 4.0*math.exp(-0.9*u) + 1.0
    cam(T, 960, 560, z); space(T, t)
    earth(T, 960, 560, 300, t)
    person_icon(T, 960, 252 - 6/z, 0.35, PINK)
    if u > 1.5:
        T.stroke([(640, 920), (1280, 920)], lw=10, col=GOLD)
        label(c, '12,700 KM WIDE', W/2, 130, 90, GOLD, 0, back((u - 1.5)/0.3, 1.5))
    if u > 3.0: label(c, '(~7,900 miles)', W/2, 230, 50, '#ffffff', 0, back((u - 3.0)/0.3, 1.5), FONT, 9)

def sh_people_line(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    earth(T, 960, 640, 260, t)
    n = int(clamp((u - 0.3)/2.5)*24)
    for i in range(n):
        x = 640 + i*(640/23)
        person_icon(T, x, 340, 0.9, (GOLD, PINK, MINT, SKYB)[i % 4])
    label(c, '7.5 MILLION PEOPLE', W/2, 140, 90, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    if u > 3.0: label(c, 'HEAD TO TOE', W/2, 240, 56, '#ffffff', 0, back((u - 3.0)/0.3, 1.5), FONT, 10)

def sh_shoulders(T, t, t0):
    def prop(T, t, u):
        for i in range(6): person_icon(T, 1450, 640 - i*70, 1.1, (GOLD, PINK, MINT, SKYB)[i % 4])
    kiko_r(prop, 'WOBBLY!', GOLD, brow=0.9, sm=0.4, er=48, look=(-0.6, -0.5))(T, t, t0)

def sh_drive(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); space(T, t)
    earth(T, 960, 600, 300, t)
    a = -math.pi/2 + u*0.5
    cx, cy = 960 + 340*math.cos(a), 600 + 340*math.sin(a)
    T.shape(rect(cx - 40, cy - 22, 80, 44), PINK, lw=6)
    T.stroke([(960 + 340*math.cos(-math.pi/2 + v*u*0.5/20), 600 + 340*math.sin(-math.pi/2 + v*u*0.5/20)) for v in range(21)], lw=8, col=GOLD)
    label(c, '100 KM/H NONSTOP', W/2, 120, 76, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 3.2: kin(c, t, '= 17 DAYS!', t0 + 3.2, 1550, 900, 96, GOLD, -0.04)

def sh_no_breaks(T, t, t0):
    kiko_r(None, 'NO THANKS!', PINK, brow=-0.6, sm=-0.6, er=46, look=(-0.6, 0.1), armF=((-150, -80), 40))(T, t, t0)

# ---------------- chapter 3: moon
def sh_moon_far(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    k = ease((u - 0.8)/2.0)
    ex = 760 - 560*k; mx = 1160 + 600*k
    earth(T, ex, 540, 70, t); moon(T, mx, 540, 19)
    if k > 0.6:
        T.stroke([(ex + 90, 680), (mx - 30, 680)], lw=8, col=GOLD)
        label(c, '384,000 KM', W/2, 760, 90, GOLD, 0, back((u - 2.2)/0.3, 1.5))
        label(c, '(239,000 miles)', W/2, 860, 50, '#ffffff', 0, back((u - 2.6)/0.3, 1.5), FONT, 9)
    label(c, 'EARTH TO MOON', W/2, 140, 80, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))

def sh_30_earths(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    earth(T, 140, 540, 26, t); moon(T, 1820, 540, 7)
    n = int(clamp((u - 0.2)/2.2)*30)
    for i in range(n):
        x = 140 + (i + 1)*(1780 - 140)/31
        T.shape(ellipse_pts(x, 540, 25, 25, 18), '#3a8fd8', lw=4)
    label(c, f'{n} EARTHS', W/2, 380, 100, GOLD, 0, 1.0 if n else 0)

def sh_side_by_side(T, t, t0):
    def prop(T, t, u):
        earth(T, 1390, 330, 80, t); moon(T, 1520, 300, 26)
        T.stroke([(1340, 200), (1580, 450)], lw=14, col=PINK); T.stroke([(1580, 200), (1340, 450)], lw=14, col=PINK)
    kiko_r(prop, 'FAKE NEWS?!', GOLD, brow=0.9, sm=-0.4, o=0.7, er=50, armF=((-60, -260), 10))(T, t, t0)

def sh_crazy(T, t, t0):
    nova_r(None, 'CRAZY PART...', PINK, brow=0.9, sm=0.8)(T, t, t0)

def sh_planet_parade(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    xs = [180, 420, 640, 960, 1330, 1640, 1810]
    rs = [20, 38, 26, 150, 125, 62, 60]
    order = [0, 1, 2, 3, 4, 5, 6]
    for j, i in enumerate(order):
        name, d, col = PLANETS[i]
        k = back((u - 0.3 - j*0.55)/0.35, 1.5)
        if k <= 0.01: continue
        planet(T, xs[j], 520, rs[j]*k, col, name)
        label(c, name, xs[j], 760 + (j % 2)*60, 40, '#ffffff', 0, k, FONT, 8)

def sh_planets_fit(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    ex, mx = 80, 1860
    earth(T, ex, 540, 32, t); moon(T, mx, 540, 9)
    scale = (mx - ex - 50)/405500.0
    x = ex + 34
    m = ease((u - 0.3)/2.5)
    for i, (name, d, col) in enumerate(PLANETS[::-1][:0] + [PLANETS[k] for k in (3, 4, 5, 6, 1, 2, 0)]):
        r = d*scale/2
        tx = x + r
        sx = tx + (1 - m)*(-800 + i*300) if m < 1 else tx
        sy = 540 + (1 - m)*(-300 + 120*(i % 3))
        planet(T, sx, sy, max(r, 3), col, name)
        x += 2*r
    if m > 0.98:
        kin(c, t, 'THEY ALL FIT!', t0 + 2.9, W/2, 220, 100, MINT, -0.03)
        label(c, '(Moon at its farthest)', W/2, 860, 46, '#ffffff', 0, back((u - 3.2)/0.3, 1.5), FONT, 9)

def sh_even_jupiter(T, t, t0):
    def prop(T, t, u):
        planet(T, 1450, 340, 110, '#e0b48a', 'JUPITER')
    kiko_r(prop, 'EVEN ME?', GOLD, brow=0.9, sm=0.2, o=0.6, er=50)(T, t, t0)

def sh_mostly_space(T, t, t0):
    def extra(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: (earth(T, cx - 150, cy, 30, t), moon(T, cx + 160, cy, 9)))(T, t, u)
        kin(T.c, t, 'MOSTLY... SPACE', t0 + 1.2, 960, 600, 70, SKYB, 0.03)
    two_r(extra, kp=dict(brow=0.8, sm=0.8, er=46), np_=dict(brow=0.6, sm=0.8, armF=((-200, -120), 30)))(T, t, t0)

# ---------------- chapter 4: sun
def sh_sun_109(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    sun(T, 2900, 540, 2200, t)
    n = int(clamp((u - 0.4)/2.0)*12)
    for i in range(n): earth(T, 300 + i*30, 540, 12, t)
    earth(T, 240, 540, 12, t)
    label(c, 'SUN = 109 EARTHS WIDE', 640, 160, 74, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.0: label(c, '<- 1 EARTH', 330, 640, 44, '#ffffff', 0, back((u - 2.0)/0.3, 1.5), FONT, 8)

def sh_gumball(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    sun(T, 960, 560, 360, t)
    c.save(); pts = ellipse_pts(960, 560, 345, 345, 60); T._path(T.X(pts)); c.clip()
    n = int(clamp((u - 0.6)/3.0)*260)
    _r = random.Random(3)
    for i in range(n):
        a = _r.uniform(0, 6.28); rr = 330*math.sqrt(_r.uniform(0, 1))
        T.shape(ellipse_pts(960 + rr*math.cos(a), 560 + rr*math.sin(a), 13, 13, 10), '#3a8fd8', lw=2, amp=0)
    c.restore()
    label(c, '1.3 MILLION EARTHS', W/2, 120, 90, GOLD, 0, back((u - 0.3)/0.3, 1.5))

def sh_gumball_kiko(T, t, t0):
    def prop(T, t, u):
        T.shape(ellipse_pts(1450, 330, 140, 150, 40), '#e8f4ff', lw=7, alpha=0.6)
        _r = random.Random(5)
        for i in range(30):
            T.shape(ellipse_pts(1450 + _r.uniform(-100, 100), 380 + _r.uniform(-90, 60), 18, 18, 10), ('#3a8fd8', '#5ccf6a')[i % 2], lw=3)
        T.shape(rect(1380, 470, 140, 50), PINK, lw=6)
    kiko_r(prop, 'GUMBALLS!', MINT, brow=0.9, sm=1.0, er=48, look=(-0.6, -0.4), armF=((-60, -260), 10))(T, t, t0)

def sh_sun_dist(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    sun(T, 150, 560, 110, t); earth(T, 1780, 560, 10, t)
    T.stroke([(300, 680), (1760, 680)], lw=8, col=GOLD)
    label(c, '150 MILLION KM', W/2, 780, 90, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    label(c, '(93 million miles)', W/2, 880, 50, '#ffffff', 0, back((u - 1.0)/0.3, 1.5), FONT, 9)
    if u > 0.3: label(c, 'YOU ARE HERE', 1700, 470, 40, MINT, 0, back((u - 0.3)/0.3, 1.5), FONT, 8)

def sh_light_speed(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a1f4a', '#3a2e63')
    label(c, 'LIGHT SPEED', W/2, 140, 100, GOLD, 0, back(u/0.3, 1.4))
    for k in range(3):
        x = ((u*900 + k*640) % 2200) - 140
        T.stroke([(x - 300, 520 + k*90), (x, 520 + k*90)], lw=14, col='#fff2a8', alpha=0.9)
        T.dot(x, 520 + k*90, 16, '#ffffff')
    label(c, '300,000 KM EVERY SECOND', W/2, 860, 66, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))

def sh_8min(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    sun(T, 150, 520, 110, t); earth(T, 1780, 520, 14, t)
    x = 270 + (1750 - 270)*clamp(u/4.0)
    T.stroke([(max(270, x - 300), 520), (x, 520)], lw=12, col='#fff2a8')
    T.dot(x, 520, 14, '#ffffff')
    secs = int(clamp(u/4.0)*500)
    label(c, f'{secs//60}:{secs % 60:02d}', W/2, 300, 140, GOLD, 0, 1.0)
    label(c, 'SUNLIGHT TRAVEL TIME', W/2, 160, 60, '#ffffff', 0, back(u/0.3, 1.5), FONT, 10)

def sh_8min_kiko(T, t, t0):
    def prop(T, t, u):
        T.shape(ellipse_pts(1450, 300, 90, 90, 30), '#ffd43b', lw=7)
        label(T.c, '8 MIN', 1450, 470, 60, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    kiko_r(prop, 'OLD SUN?!', GOLD, brow=0.9, sm=0.1, o=0.6, er=50, look=(-0.6, -0.4))(T, t, t0)

def sh_never_look(T, t, t0):
    def prop(T, t, u):
        T.shape(ellipse_pts(1420, 320, 100, 100, 30), '#ffffff', lw=7)
        T.shape(ellipse_pts(1420, 320, 60, 40, 20), '#3a3f6b', lw=5)
        T.stroke([(1340, 240), (1500, 400)], lw=16, col='#ff2d55')
    nova_r(prop, None, brow=-0.3, sm=0.3, armF=((-150, -240), 20))(T, t, t0)
    kin(T.c, t, 'NEVER LOOK AT THE SUN!', t0 + 1.0, 1150, 600, 60, '#ff2d55', -0.02)

# ---------------- chapter 5: voyager
def sh_light_ruler(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f2a4a', '#2c3a63')
    label(c, 'LIGHT = SPACE RULER', W/2, 140, 84, GOLD, 0, back(u/0.3, 1.4))
    items = [('LIGHT MINUTE', 300, MINT), ('LIGHT DAY', 700, SKYB), ('LIGHT YEAR', 1600, PINK)]
    for i, (txt, L_, col) in enumerate(items):
        k = ease((u - 0.8 - i*1.2)/0.8)
        if k <= 0: continue
        y = 400 + i*190
        T.stroke([(160, y), (160 + L_*k, y)], lw=22, col=col)
        label(c, txt, 160 + L_*k + (-0 if L_ > 1000 else 230), y - 70 if L_ > 1000 else y, 50, '#ffffff', 0, k, FONT, 9)

def sh_voyager(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.05 + 0.015*u); space(T, t, drift=30)
    probe(T, 960 + 20*math.sin(t*0.5), 560, 1.6, t)
    label(c, 'VOYAGER 1', W/2, 150, 110, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.2: label(c, 'LAUNCHED 1977', W/2, 880, 64, '#ffffff', 0, back((u - 2.2)/0.3, 1.5))

def sh_light_day(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    earth(T, 140, 560, 22, t); sun(T, 175, 560, 8, t)
    probe(T, 1760, 540, 0.45, t)
    k = ease((u - 0.6)/2.5)
    T.stroke([(190, 700), (190 + (1560)*k, 700)], lw=10, col=MINT)
    label(c, 'NOV 2026', W/2, 150, 100, PINK, 0, back((u - 0.3)/0.3, 1.5))
    if k > 0.9: kin(c, t, '1 LIGHT-DAY!', t0 + 3.0, W/2, 820, 100, MINT, -0.03)
    if u > 1.0: label(c, 'FIRST SPACECRAFT EVER', W/2, 260, 54, '#ffffff', 0, back((u - 1.0)/0.3, 1.5), FONT, 10)

def sh_message(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    earth(T, 180, 560, 60, t); probe(T, 1720, 560, 0.6, t)
    x = 260 + 1380*((u/6.0) % 1)
    for k in range(3): T.stroke([(x - 30 - k*30, 520 + k*40), (x - k*30, 560), (x - 30 - k*30, 600 - k*40)], lw=7, col=SKYB)
    label(c, '~26 BILLION KM', W/2, 150, 100, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.6: label(c, 'MESSAGE: 24 HOURS', W/2, 860, 70, '#ffffff', 0, back((u - 2.6)/0.3, 1.5))

def sh_49_years(T, t, t0):
    def prop(T, t, u):
        probe(T, 1450, 380, 0.7, t)
    kiko_r(prop, '49 YEARS?!', PINK, brow=0.9, sm=-0.4, o=0.7, er=50, look=(-0.6, -0.4))(T, t, t0)

def sh_light_year(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#3a1f2e', '#4c2a3c')
    label(c, '1 LIGHT-YEAR', W/2, 140, 100, PINK, 0, back(u/0.3, 1.4))
    n = int(clamp((u - 0.5)/2.5)*365)
    for i in range(n):
        r, q = divmod(i, 31)
        T.flat(rect(330 + q*41, 300 + r*40, 32, 30), MINT if i else GOLD)
    label(c, f'= {max(n,1)} LIGHT-DAYS', W/2, 830, 64, '#ffffff', 0, back((u - 0.5)/0.3, 1.5))
    if u > 3.4: kin(c, t, '9.5 TRILLION KM', t0 + 3.4, W/2, 930, 76, GOLD, -0.02)

def sh_buffering(T, t, t0):
    def prop(T, t, u):
        cx, cy = 1450, 320
        for k in range(8):
            a = k*math.pi/4 + t*5
            T.dot(cx + 80*math.cos(a), cy + 80*math.sin(a), 10 + 6*((k + int(t*10)) % 8 == 0), '#ffffff')
    kiko_r(prop, 'BUFFERING...', SKYB, brow=-0.3, sm=-0.2, er=40, look=(0.0, -0.6))(T, t, t0)

# ---------------- chapter 6: proxima
def sh_proxima(T, t, t0):
    u = t - t0; c = T.c
    z = 0.8 + 1.8*math.exp(-0.7*u)
    cam(T, 960, 540, z); space(T, t)
    sun(T, 300, 540, 30, t)
    T.glow(1650, 540, 30, '#ff6f5a', ((2.0, 0.2), (1.4, 0.3)))
    T.shape(ellipse_pts(1650, 540, 24, 24, 20), '#ff6f5a', lw=5)
    label(c, 'PROXIMA CENTAURI', W/2, 140, 84, '#ff8f7a', 0, back((u - 0.6)/0.3, 1.5))
    label(c, 'NEAREST STAR AFTER THE SUN', W/2, 240, 50, '#ffffff', 0, back((u - 1.0)/0.3, 1.5), FONT, 9)

def sh_4ly(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    sun(T, 200, 540, 26, t)
    T.shape(ellipse_pts(1720, 540, 20, 20, 20), '#ff6f5a', lw=5)
    k = ease((u - 0.3)/1.8)
    T.stroke([(240, 640), (240 + 1440*k, 640)], lw=10, col=GOLD)
    label(c, '4.2 LIGHT-YEARS', W/2, 780, 100, GOLD, 0, back((u - 1.0)/0.3, 1.5))

def sh_75000(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t, drift=40)
    sun(T, 120, 540, 20, t); T.shape(ellipse_pts(1800, 540, 18, 18, 18), '#ff6f5a', lw=5)
    probe(T, 160 + 60*u, 520, 0.4, t)
    yrs = int(clamp((u - 0.5)/2.5)*75000)
    label(c, f'{yrs:,} YEARS', W/2, 220, 120, PINK, 0, 1.0 if u > 0.5 else 0)
    label(c, "AT VOYAGER'S SPEED", W/2, 860, 60, '#ffffff', 0, back((u - 0.3)/0.3, 1.5), FONT, 10)

def sh_snacks(T, t, t0):
    def prop(T, t, u):
        for i in range(6):
            x = 1340 + (i % 3)*110; y = 260 + (i//3)*150
            T.shape(rect(x - 45, y - 60, 90, 120), (GOLD, PINK, MINT)[i % 3], lw=6)
    kiko_r(prop, 'SNACKS!', GOLD, brow=0.7, sm=0.8, er=46, look=(-0.6, -0.4))(T, t, t0)

def sh_rehook(T, t, t0):
    u = t - t0
    nova_r(None, None, brow=0.9, sm=0.9, armF=((-150, -240), 20), look=(0.9, -0.3))(T, t, t0)
    if u > 1.6:
        kin(T.c, t, 'WEIRDEST PART', t0 + 1.6, 1300, 220, 90, PINK, -0.04)
        kin(T.c, t, 'STILL COMING...', t0 + 2.0, 1300, 330, 70, '#ffffff', 0.03)

# ---------------- chapter 7: milky way
def sh_milkyway(T, t, t0):
    u = t - t0; c = T.c
    z = 0.95 + 3.0*math.exp(-0.8*u)
    cam(T, 960 + 230*(z - 0.95)/3.0, 540, z); space(T, t)
    galaxy(T, 960, 540, 430, t, '#c9a7ff', tilt=0.55, spin=0.03, arms=4)
    T.dot(1190, 560, 6, GOLD)
    label(c, 'THE MILKY WAY', W/2, 130, 100, LILAC, 0, back((u - 0.8)/0.3, 1.5))

def sh_stars_count(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    galaxy(T, 960, 600, 360, t, '#c9a7ff', tilt=0.5, spin=0.03)
    label(c, '100 - 400', W/2, 140, 130, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    label(c, 'BILLION STARS', W/2, 270, 80, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))

def sh_100k(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    galaxy(T, 960, 520, 520, t, '#c9a7ff', tilt=0.35, spin=0.03)
    T.stroke([(440, 820), (1480, 820)], lw=10, col=GOLD)
    for x in (440, 1480): T.stroke([(x, 790), (x, 850)], lw=10, col=GOLD)
    label(c, '100,000 LIGHT-YEARS', W/2, 140, 90, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    x = 440 + 1040*clamp((u - 1.0)/4.0)
    T.dot(x, 820, 14, '#ffffff')

def sh_where(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1320, 200, 260, 220), '#fff6d8', lw=7)
        T.stroke([(1360, 260), (1540, 260)], lw=6, col='#8e8aa8'); T.stroke([(1360, 320), (1500, 320)], lw=6, col='#8e8aa8')
        label(T.c, '?', 1450, 330, 120, PINK, 0, back((u - 0.3)/0.3, 1.5))
    kiko_r(prop, None, brow=0.6, sm=0.3, er=46, look=(-0.6, -0.4), armF=((-120, -220), 20))(T, t, t0)

def sh_suburbs(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    galaxy(T, 960, 540, 430, t, '#c9a7ff', tilt=0.55, spin=0.03)
    p = 0.5 + 0.5*math.sin(t*6)
    T.glow(1230, 600, 20 + 10*p, GOLD, ((1.6, 0.3), (1.0, 0.8)))
    T.stroke([(1500, 860), (1260, 630)], lw=10, col=GOLD)
    label(c, 'WE ARE HERE', 1560, 900, 64, GOLD, 0, back((u - 0.6)/0.3, 1.5))
    if u > 2.2: label(c, 'NOT THE MIDDLE', 600, 160, 70, '#ffffff', 0, back((u - 2.2)/0.3, 1.5))

def sh_parking(T, t, t0):
    def extra(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: galaxy(T, cx, cy, R*0.8, t, '#c9a7ff', tilt=0.5, spin=0.03))(T, t, u)
        kin(T.c, t, 'GOOD PARKING', t0 + 1.4, 960, 600, 66, MINT, -0.03)
    two_r(extra, kp=dict(brow=0.8, sm=1.0, er=48), np_=dict(brow=0.5, sm=0.9))(T, t, t0)

# ---------------- chapter 8: galaxies
def sh_hubble(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); space(T, t)
    hx, hy = 620, 560
    T.shape(rect(hx - 220, hy - 70, 380, 140), '#c9d2de', shadow='#9aa8b8', shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.shape(rect(hx + 160, hy - 60, 60, 120), '#3a3f6b', lw=6)
    for s in (-1, 1): T.shape(rect(hx - 120, hy + s*90 - (60 if s < 0 else 0), 220, 60), '#4f7bff', lw=5)
    T.shape([(hx + 220, hy - 60), (1500, 300), (1560, 420), (hx + 220, hy + 60)], '#fff6a8', lw=0, alpha=0.15, line=False)
    T.shape(rect(1500, 290, 90, 90), None, lw=6)
    label(c, 'HUBBLE, 1995', W/2, 140, 100, GOLD, 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.4: label(c, '10 DAYS. ONE TINY DARK PATCH.', W/2, 880, 56, '#ffffff', 0, back((u - 2.4)/0.3, 1.5), FONT, 10)

def sh_deep_field(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.015*u); T.flat(rect(-2000, -2000, 6000, 5000), '#05040f')
    k = ease((u - 0.4)/1.6)
    _r = random.Random(11)
    for i in range(int(180*k)):
        x = _r.uniform(60, 1860); y = _r.uniform(60, 900); r = _r.uniform(6, 26)
        col = ('#ffd9a8', '#c9a7ff', '#9fd8ff', '#ff9f8a', '#ffffff')[i % 5]
        if i % 3 == 0: galaxy(T, x, y, r*1.3, t, col, tilt=_r.uniform(0.3, 0.9), spin=0.0, arms=2)
        else: T.glow(x, y, r*0.5, col, ((1.5, 0.35), (0.8, 0.9)), sy=_r.uniform(0.4, 1.0))
    if u > 1.8: kin(c, t, '~3,000 GALAXIES', t0 + 1.8, W/2, 160, 110, GOLD, -0.02)

def sh_empty_bit(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1340, 220, 220, 220), '#05040f', lw=7)
        for i in range(12):
            T.glow(1360 + (i*53) % 200, 240 + (i*37) % 190, 8, ('#ffd9a8', '#c9a7ff', '#9fd8ff')[i % 3], ((1.5, 0.4), (0.8, 1.0)))
    kiko_r(prop, 'EMPTY?!', PINK, brow=0.9, sm=-0.4, o=0.9, er=54, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_andromeda(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    galaxy(T, 330, 560, 200, t, '#c9a7ff', tilt=0.5, spin=0.03)
    galaxy(T, 1580, 520, 260, t, '#9fd8ff', tilt=0.35, spin=0.02)
    label(c, 'MILKY WAY', 330, 800, 50, LILAC, 0, back((u - 0.3)/0.3, 1.5), FONT, 9)
    label(c, 'ANDROMEDA', 1580, 800, 50, SKYB, 0, back((u - 0.6)/0.3, 1.5), FONT, 9)
    if u > 2.5:
        T.stroke([(560, 660), (1300, 660)], lw=10, col=GOLD)
        label(c, '2.5 MILLION LIGHT-YEARS', W/2, 160, 80, GOLD, 0, back((u - 2.5)/0.3, 1.5))

def sh_2trillion(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 - 0.05*u
    cam(T, 960, 540, max(0.6, z)); space(T, t)
    _r = random.Random(17)
    for i in range(160):
        x = _r.uniform(-500, 2400); y = _r.uniform(-300, 1400)
        galaxy(T, x, y, _r.uniform(14, 40), t, ('#c9a7ff', '#9fd8ff', '#ff9f8a', '#ffd9a8')[i % 4], tilt=_r.uniform(0.3, 0.9), spin=0.0, arms=3)
    label(c, 'HUNDREDS OF BILLIONS', W/2, 140, 84, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 3.6: kin(c, t, 'MAYBE 2 TRILLION!', t0 + 3.6, W/2, 880, 96, GOLD, -0.03)

def sh_socks(T, t, t0):
    def prop(T, t, u):
        for i in range(4):
            x = 1360 + i*80; y = 300 + 40*math.sin(t*3 + i)
            T.shape([(x, y - 80), (x + 30, y - 80), (x + 30, y + 10), (x + 70, y + 40), (x + 50, y + 70), (x, y + 40)], (PINK, MINT, SKYB, GOLD)[i], lw=5)
    kiko_r(prop, '1, 2... 3?', GOLD, brow=-0.4, sm=-0.2, er=44, look=(-0.6, -0.4))(T, t, t0)

def sh_estimate(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f3a3a', '#2c5050')
    T.shape(rect(260, 300, 500, 500), '#05040f', lw=7)
    _r = random.Random(21)
    for i in range(int(clamp((u - 0.3)/1.5)*25)):
        T.glow(290 + _r.uniform(0, 440), 330 + _r.uniform(0, 440), 10, ('#ffd9a8', '#c9a7ff', '#9fd8ff')[i % 3], ((1.5, 0.4), (0.8, 1.0)))
    label(c, 'COUNT A PATCH', 510, 210, 60, MINT, 0, back((u - 0.2)/0.3, 1.5))
    if u > 2.0:
        label(c, 'x', 900, 560, 140, '#ffffff', 0, back((u - 2.0)/0.3, 1.5))
        label(c, 'WHOLE SKY', 1400, 560, 90, GOLD, 0, back((u - 2.4)/0.3, 1.5))

# ---------------- chapter 9: the edge
def sh_age(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a1f4a', '#3a2e63')
    label(c, 'AGE OF THE UNIVERSE', W/2, 180, 70, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    v = clamp((u - 0.5)/2.0)*13.8
    label(c, f'{v:.1f} BILLION YEARS', W/2, 520, 130, GOLD, 0, 1.0 if u > 0.5 else 0)

def sh_naive(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    earth(T, 960, 540, 30, t)
    R = 380*ease((u - 0.3)/2.0)
    if R > 5:
        T.shape(ellipse_pts(960, 540, R, R, 64), None, lw=8)
        for k in range(8):
            a = k*math.pi/4
            T.stroke([(960 + 40*math.cos(a), 540 + 40*math.sin(a)), (960 + R*math.cos(a), 540 + R*math.sin(a))], lw=6, col='#fff2a8')
    label(c, '13.8 BILLION LIGHT-YEARS?', W/2, 120, 76, '#ffffff', 0, back((u - 1.6)/0.3, 1.5))

def sh_makes_sense(T, t, t0):
    def prop(T, t, u):
        T.shape(ellipse_pts(1450, 330, 120, 120, 40), None, lw=7)
        earth(T, 1450, 330, 18, t)
    kiko_r(prop, 'MAKES SENSE!', MINT, brow=0.6, sm=0.8, er=46, look=(-0.6, -0.4))(T, t, t0)

def balloon(T, x, y, r, t, n=14):
    T.shape(ellipse_pts(x, y, r, r*1.1, 48), '#ff6f9a', shadow='#e0507c', shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    T.shape([(x - 18, y + r*1.1 - 4), (x + 18, y + r*1.1 - 4), (x, y + r*1.1 + 24)], '#ff6f9a', lw=6)
    for i in range(n):
        a = i*2.399; rr = 0.8*math.sqrt((i + 0.5)/n)
        galaxy(T, x + r*rr*math.cos(a), y + r*1.1*rr*math.sin(a), 10 + r*0.03, t, '#ffffff', tilt=0.6, spin=0.0, arms=2)

def sh_balloon(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f2a4a', '#2c3a63')
    r = 120 + 230*ease((u - 0.3)/3.5)
    balloon(T, 960, 520, r, t)
    label(c, 'SPACE STRETCHES', W/2, 120, 90, PINK, 0, back((u - 0.2)/0.3, 1.5))

def sh_carried(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    m = ease(u/6.0)
    gx = 1100 + 650*m
    earth(T, 200, 560, 30, t)
    galaxy(T, gx, 560, 60, t, '#ff9f8a', tilt=0.6, spin=0.05)
    lx = 1100 - 860*clamp(u/6.0)
    T.stroke([(lx, 560), (lx + 120, 560)], lw=12, col='#fff2a8'); T.dot(lx, 560, 12, '#ffffff')
    label(c, 'OLD LIGHT', lx + 60, 470, 46, '#fff2a8', 0, 1.0, FONT, 9)
    for k in range(6):
        x = 300 + k*260 + 40*m*k
        T.stroke([(x, 760), (x + 120 + 30*m, 760)], lw=6, col=LILAC, alpha=0.7)
    label(c, 'SPACE KEEPS STRETCHING', W/2, 140, 74, LILAC, 0, back((u - 0.3)/0.3, 1.5))
    if u > 3.0: label(c, 'GALAXY: EVEN FARTHER ->', 1400, 880, 54, '#ff9f8a', 0, back((u - 3.0)/0.3, 1.5), FONT, 9)

def sh_46(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    earth(T, 960, 540, 26, t)
    R = 420*ease((u - 0.3)/1.5)
    T.glow(960, 540, max(R, 1), '#7b5cff', ((1.0, 0.2),))
    if R > 5: T.shape(ellipse_pts(960, 540, R, R, 64), None, lw=8)
    for k in range(8):
        a = k*math.pi/4 + 0.3
        if R > 60: label(c, '46', 960 + R*0.8*math.cos(a), 540 + R*0.8*math.sin(a), 40, GOLD, 0, back((u - 1.6)/0.3, 1.5))
    label(c, '46 BILLION LIGHT-YEARS', W/2, 90, 74, GOLD, 0, back((u - 1.0)/0.3, 1.5))
    label(c, 'IN EVERY DIRECTION', W/2, 1000 - 70, 54, '#ffffff', 0, back((u - 1.6)/0.3, 1.5), FONT, 9)

def sh_93(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 + 0.03*u
    cam(T, 960, 560, z); space(T, t)
    R = 360
    T.glow(960, 560, R, '#7b5cff', ((1.15, 0.3),))
    T.shape(ellipse_pts(960, 560, R, R, 64), None, lw=9)
    for i in range(60):
        a = i*2.399; rr = R*0.95*math.sqrt(i/60)
        galaxy(T, 960 + rr*math.cos(a), 560 + rr*math.sin(a), 12, t, ('#c9a7ff', '#4fd8ff', '#ff8fb8')[i % 3], tilt=0.6, spin=0.0, arms=2)
    k = ease((u - 0.5)/1.0)
    T.stroke([(960 - R*k, 560), (960 + R*k, 560)], lw=10, col=GOLD)
    kin(c, t, '93 BILLION LIGHT-YEARS', t0 + 1.4, W/2, 120, 92, GOLD, -0.02)
    if u > 2.6: label(c, 'THE OBSERVABLE UNIVERSE', W/2, 960 - 40, 56, '#ffffff', 0, back((u - 2.6)/0.3, 1.5), FONT, 9)

def sh_bigger_old(T, t, t0):
    def prop(T, t, u):
        balloon(T, 1450, 320, 110 + 20*math.sin(t*2), t, 8)
    kiko_r(prop, 'IT STRETCHES!', GOLD, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_only_see(T, t, t0):
    u = t - t0; c = T.c
    z = 1.0 - 0.06*u
    cam(T, 960, 540, max(0.55, z)); space(T, t)
    _r = random.Random(29)
    for i in range(120):
        x = _r.uniform(-900, 2800); y = _r.uniform(-600, 1700)
        galaxy(T, x, y, _r.uniform(12, 30), t, ('#c9a7ff', '#9fd8ff', '#ff9f8a')[i % 3], tilt=0.6, spin=0.0, arms=2)
    T.glow(960, 540, 260, '#7b5cff', ((1.0, 0.25),))
    T.shape(ellipse_pts(960, 540, 260, 260, 64), None, lw=8)
    label(c, 'WHAT WE CAN SEE', W/2, 540, 60, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 2.0: kin(c, t, 'AND OUT THERE?', t0 + 2.0, W/2, 140, 90, PINK, -0.03)

def sh_forever(T, t, t0):
    u = t - t0; c = T.c
    z = 1.2*math.exp(-0.25*u) + 0.25
    cam(T, 960, 540, z); space(T, t)
    _r = random.Random(31)
    for i in range(220):
        x = _r.uniform(-3000, 4900); y = _r.uniform(-2500, 3600)
        galaxy(T, x, y, _r.uniform(30, 70), t, ('#c9a7ff', '#9fd8ff', '#ff9f8a', '#ffd9a8')[i % 4], tilt=0.6, spin=0.0, arms=2)
    T.shape(ellipse_pts(960, 540, 260, 260, 64), None, lw=6)
    label(c, 'MAYBE... FOREVER?', W/2, 150, 110, GOLD, -0.02, back((u - 0.8)/0.3, 1.5))
    if u > 3.0: label(c, "SCIENTISTS DON'T KNOW YET", W/2, 900, 60, '#ffffff', 0, back((u - 3.0)/0.3, 1.5), FONT, 10)

def sh_no_edge(T, t, t0):
    kiko_r(None, 'NO EDGE?!', PINK, brow=0.9, sm=-0.5, o=1.0, er=54, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

def sh_more_space(T, t, t0):
    def extra(T, t, u):
        window_prop(lambda T, t, u, cx, cy, R: [galaxy(T, cx + 120*math.cos(i*2.1 + t*0.2), cy + 120*math.sin(i*2.1 + t*0.2), 40, t, ('#c9a7ff', '#9fd8ff', '#ff9f8a')[i % 3], tilt=0.6, arms=2) for i in range(3)])(T, t, u)
    two_r(extra, kp=dict(brow=0.9, sm=0.7, er=48, look=(-0.4, -0.5)), np_=dict(brow=0.6, sm=0.7, armF=((-200, -150), 30)))(T, t, t0)

# ---------------- chapter 10: recap + poll
def sh_recap1(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    items = [(lambda x: person_icon(T, x, 560, 1.6, PINK), 'YOU'), (lambda x: earth(T, x, 540, 60, t), 'EARTH'),
             (lambda x: moon(T, x, 540, 40), '30 EARTHS'), (lambda x: sun(T, x, 540, 80, t), '1.3M EARTHS')]
    for i, (dr, txt) in enumerate(items):
        k = clamp((u - i*1.0)/0.3)
        if k <= 0: continue
        x = 300 + i*440
        dr(x); label(c, txt, x, 720, 50, GOLD, 0, back(k, 1.5), FONT, 9)
        if i: T.stroke([(x - 300, 540), (x - 160, 540)], lw=8, col='#ffffff')
    label(c, 'RECAP', W/2, 140, 100, MINT, 0, back(u/0.3, 1.5))

def sh_recap2(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); space(T, t)
    items = [(lambda x: probe(T, x, 560, 0.4, t), '1 LIGHT-DAY'), (lambda x: T.shape(ellipse_pts(x, 540, 30, 30, 20), '#ff6f5a', lw=5), '4.2 LY'),
             (lambda x: galaxy(T, x, 540, 90, t, '#c9a7ff', tilt=0.5), '100,000 LY'),
             (lambda x: (T.glow(x, 540, 100, '#7b5cff', ((1.0, 0.3),)), T.shape(ellipse_pts(x, 540, 100, 100, 40), None, lw=7)), '93 BILLION LY')]
    for i, (dr, txt) in enumerate(items):
        k = clamp((u - i*1.4)/0.3)
        if k <= 0: continue
        x = 280 + i*450
        dr(x); label(c, txt, x, 720, 46, GOLD, 0, back(k, 1.5), FONT, 9)
        if i: T.stroke([(x - 300, 540), (x - 170, 540)], lw=8, col='#ffffff')

def sh_important(T, t, t0):
    kiko_r(None, 'VIP!', GOLD, brow=0.8, sm=0.9, er=46, look=(-0.6, -0.3), armF=((-150, -100), 40))(T, t, t0)

def sh_poll(T, t, t0):
    sh_end(T, t, t0, poll=('A: PLANETS FIT', 'B: BIGGER THAN OLD'), poll_t=(3.0, 5.5))

def sh_pick_b(T, t, t0):
    kiko_r(None, 'B! B! B!', '#3a8fd8', par=True, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4), armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)


# ---------------- assembly
def punch(fn, z=1.12, dx=0.0):
    def g(T, t, t0):
        c = T.c; c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 + dx, -H/2)
        fn(T, t, t0); c.restore()
    return g

SHOT_BY_LINE = [
    sh_cold_universe, sh_cold_93, sh_cold_wait, sh_zoom_promise,
    sh_you, sh_kiko_height, sh_earth_zoom, sh_people_line, sh_shoulders, sh_drive, sh_no_breaks,
    sh_moon_far, sh_30_earths, sh_side_by_side, sh_crazy, sh_planet_parade, sh_planets_fit, sh_even_jupiter, sh_mostly_space,
    sh_sun_109, sh_gumball, sh_gumball_kiko, sh_sun_dist, sh_light_speed, sh_8min, sh_8min_kiko, sh_never_look,
    sh_light_ruler, sh_voyager, sh_light_day, sh_message, sh_49_years, sh_light_year, sh_buffering,
    sh_proxima, sh_4ly, sh_75000, sh_snacks, sh_rehook,
    sh_milkyway, sh_stars_count, sh_100k, sh_where, sh_suburbs, sh_parking,
    sh_hubble, sh_deep_field, sh_empty_bit, sh_andromeda, sh_2trillion, sh_socks, sh_estimate,
    sh_age, sh_naive, sh_makes_sense, sh_balloon, sh_carried, sh_46, sh_93, sh_bigger_old, sh_only_see, sh_forever, sh_no_edge, sh_more_space,
    sh_recap1, sh_recap2, sh_important, sh_poll, sh_pick_b, None,
]
NO_PUNCH = {sh_cold_universe, sh_8min, sh_light_year, sh_age, sh_carried, sh_forever, sh_recap1, sh_recap2, sh_2trillion, sh_only_see, sh_deep_field, sh_light_ruler, sh_planets_fit, sh_planet_parade, sh_30_earths, sh_drive, sh_people_line, sh_75000, sh_balloon, sh_46, sh_93, sh_poll, sh_naive, sh_estimate, sh_sun_109, sh_gumball, sh_cold_93}

def shots(LK):
    assert len(SHOT_BY_LINE) == len(LINES), (len(SHOT_BY_LINE), len(LINES))
    EDL = []
    for i, fn in enumerate(SHOT_BY_LINE):
        if fn is None:   # final line: hold the poll
            t0p = EDL[-2][0] if False else None
            f0 = lambda T, t, a=S(i - 2): sh_poll(T, t, a - 0.12)
            EDL.append((L(i), f0)); continue
        t0 = 0.0 if i == 0 else L(i)
        EDL.append((t0, (lambda T, t, f=fn, a=t0: f(T, t, a))))
        dur = (S(i + 1) if i + 1 < len(LINES) else TOTAL) - t0
        if dur > 6.0 and fn not in NO_PUNCH:
            tm = t0 + dur/2
            EDL.append((tm, (lambda T, t, f=punch(fn, 1.14, 60), a=t0: f(T, t, a))))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 600, 540, '#3b2a8c', '#0b0a2a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    for (x, y, r, ph) in STARS[:120]: T.dot(x % 1920, y % 1080, r, '#ffffff')
    T.glow(560, 560, 330, '#7b5cff', ((1.2, 0.35),))
    T.shape(ellipse_pts(560, 560, 330, 330, 64), None, lw=9)
    for i in range(45):
        a = i*2.399; rr = 310*math.sqrt(i/45)
        galaxy(T, 560 + rr*math.cos(a), 560 + rr*math.sin(a), 16, 0.5, ('#c9a7ff', '#4fd8ff', '#ff8fb8')[i % 3], tilt=0.6, arms=2)
    earth(T, 560, 560, 34, 0.0)
    draw_kiko(T, dict(t=3.0, x=1500, y=1560, s=1.35, face=-1, look=(-0.7, -0.5), brow=0.9, sm=-0.9, o=1.0, er=54, armF=((-60, -260), 10), armB=((60, -260), -10)))
    big_text(c, 'HOW BIG?!', 1380, 200, 190, hl=1, hl_col='#ffd43b')
    emoji_burst(c, 560, 140, 150, '93 BILLION LY', '#ffd43b', -0.1)
    arrow(c, 1080, 360, 760, 520, '#ff2d55', 26)
