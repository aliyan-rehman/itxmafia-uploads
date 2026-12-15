# SPINE: Nova takes Kiko down a ladder of colder and colder places (freezer -> city -> village -> Greenland -> Antarctica), so
# that when they reach the coldest spot of all, the last surprise (a liquid lake hidden right underneath) lands as a twist.
"""LONG14 - What Is the COLDEST Place on Earth? (And Who Lives There) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-15): DAILY_RUN 'funnel first' + own search data + season. The Short 'Where Is the COLDEST Place in the
Universe?' (eHUqdz2Wx5s) has the flattest retention in audience.json (0.81 still watching at 51%, 0.72 at 71%), and 'coldest place
on earth' is our #3 search term (16 views in 28 days). Mid-December = winter searches. The Short gave Antarctica one line; this
deep dive stays on Earth (cities, villages, penguins, satellites, hidden lake), so it is a deep dive and not a repeat.
Competition: travel vlogs own 'life in Oymyakon' and lists own '10 coldest places'; our angle is a ladder from your freezer to the
-98 C hollows with a twist ending (a liquid lake under the coldest station).
Research gate: curiosity 5, relatable 4 (your freezer, school, cars), visual 5 (gauge, houses on stilts, penguin huddle, drilling
through 4 km of ice), certainty 5 (WMO, Guinness, AGU, NSIDC, NASA, WHOI), freshness 3 = 22/25.
Facts and sources (2+ each):
- Home freezer -18 C / 0 F (FDA / USDA).
- US record low -80 F (-62.2 C), Prospect Creek, Alaska, 23 Jan 1971 (The Weather Channel; FOX Weather; Yahoo / AOL weather).
- Yakutsk: coldest (large) city; 300,000+ people (Smithsonian 300,000+; Live Science 336,200; BBC Science Focus 355,000). January
  average low -42 C, average high -36 C (Science Focus), mean about -41 C (WorldAtlas) -> 'about minus forty'. Outdoor fish market
  with no freezer (Smithsonian; National Geographic). Buildings on stilts because building heat would melt the permafrost and
  buildings sink (Live Science; National Geographic; Smithsonian). -40 C = -40 F (arithmetic).
- Oymyakon: coldest permanently inhabited place, about 500 people, -67.7 C (-90 F) 6 Feb 1933 (Guinness; WMO lists -67.8 C);
  eyelashes freeze, cars kept running (NZ Herald; AP via The Gazette; CBS News); school closes only below -52 C (IBTimes; Oddity
  Central); name often translated 'water that doesn't freeze', warm spring nearby (NZ Herald; The Gazette / AP).
- Klinck, Greenland: -69.6 C (-93.3 F), 22 Dec 1991, automatic weather station at 3,105 m, confirmed by WMO 23 Sep 2020 after
  'climate detectives' found it, beating Verkhoyansk 1892 and Oymyakon 1933 (WMO; Guinness; Univ. of Wisconsin SSEC).
- Winter averages: North Pole -40 C, South Pole -60 C (NASA; Live Science). Arctic sea water about -1.8 C (WHOI). South Pole about
  2,800 m up, colder with height (Science Learning Hub; NASA). Sun below the horizon for months (NASA; WHOI). Snow reflects most
  sunlight (WHOI; Science Learning Hub; Live Science).
- Emperor penguins: below -50 C (Physics World); huddle up to 37.5 C inside (Physics World; Science News 2015); 8-10 birds per
  square metre (Science News); small steps every 30-60 s, taking turns (A-Z Animals / AOL; Science News); dads keep the egg on
  their feet through winter (AOL; Physics World; ScienceDaily 2007).
- Vostok Station: -89.2 C (-128.6 F), 21 July 1983, 3,420 m (WMO; Guinness). 12-13 people winter there (Meduza; CS Monitor; new AARI
  complex holds up to 15); months without sunrise (Russia Beyond; NASA).
- Satellites: snow surface -98 C (-144 F), 2004-2016 winters, hollows 2-3 m deep; cold dense air slides down and pools; about as
  cold as Earth's surface can get (AGU 2018; NSIDC 2014 for the same process). Not the official record (Guinness).
- Lake Vostok: about 4 km of ice on top, ~240 km long, 50 km wide, 'similar in size to Lake Ontario' (Live Science x2; WorldAtlas);
  water about -3 C; liquid because of ice pressure + Earth's heat (Live Science; Discover Wildlife; WorldAtlas); sealed for
  millions of years (Live Science: at least 15 million); reached by drill in Feb 2012 at 3,769 m (WorldAtlas; Live Science); life is
  still debated (Discover Wildlife; Live Science).
Original cast only. No brands, no flags, no real people. Family friendly."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open
 K("Brrr! Nova! Where ARE we?!", 1),
 N("The coldest place on Earth. Here, the snow has dropped to minus ninety eight degrees.", 1, "The COLDEST place on Earth. Here, the snow has dropped to -98°C (-144°F)."),
 K("Minus ninety eight?! My freezer is only minus eighteen!", 1, "-98?! My freezer is only -18!"),
 N("By the end, you'll know the coldest city, the coldest village, and the coldest spot of all. And the strange secret hiding right underneath it.", 1,
   "By the end, you'll know the coldest CITY, the coldest VILLAGE, and the coldest SPOT of all. And the strange SECRET hiding right underneath it."),
 K("A secret? Under the ice? Let's go!", 1, gap=0.8),
 # 2 ladder + city
 N("Let's climb down a cold ladder. Step one. Your freezer at home. Minus eighteen Celsius. Zero Fahrenheit.", 2, "Let's climb down a COLD LADDER. Step one: your freezer. -18°C (0°F)."),
 K("I reach in there for ice cream. Ten seconds, tops!", 2),
 N("Step two. The coldest day ever measured in the United States. Alaska, nineteen seventy one. Minus sixty two.", 2,
   "Step two: the coldest day ever measured in the United States. Alaska, 1971. -62°C (-80°F)."),
 K("That's a freezer for freezers!", 2),
 N("But that was one record day. What if your whole city was a deep freeze, every winter?", 2),
 N("Meet Yakutsk, in Siberia. The coldest big city on Earth. More than three hundred thousand people live here.", 2,
   "Meet YAKUTSK, in Siberia. The coldest big city on Earth. More than 300,000 people live here."),
 N("A normal January day is about minus forty.", 2, "A normal January day is about -40°C."),
 K("Minus forty Celsius? What's that in Fahrenheit?", 2, "-40 Celsius? What's that in Fahrenheit?"),
 N("Also minus forty! It's the one number where both scales agree.", 2, "Also -40! It's the one number where both scales AGREE."),
 K("Whoa. Temperature twins!", 2, gap=0.8),
 # 3 life in the city
 N("At the outdoor market, the fish are frozen solid. Nobody needs a freezer. Outside is the freezer.", 3),
 K("Fish popsicles!", 3),
 N("And look at the buildings. Most of them stand on stilts.", 3, "And look at the buildings. Most of them stand on STILTS."),
 K("Houses in high heels! But why?", 3),
 N("Because the ground below is frozen all year round. It's called permafrost.", 3, "Because the ground below is frozen all year round. It's called PERMAFROST."),
 N("Put a warm building right on top, and its heat melts the ground. Then the building starts to sink.", 3),
 N("So they lift it up, and let the freezing air blow underneath.", 3, gap=0.8),
 # 4 village
 N("Now go further east, to a tiny village of about five hundred people. Oy mya kon.", 4, "Now go further east, to a tiny village of about 500 people. OYMYAKON."),
 N("It's the coldest place on Earth where people live all the time. In nineteen thirty three, it dropped to almost minus sixty eight.", 4,
   "It's the coldest place on Earth where people live ALL THE TIME. In 1933, it dropped to almost -68°C (-90°F)."),
 N("Step outside, and your eyelashes can freeze in moments.", 4, "Step outside, and your EYELASHES can freeze in moments."),
 K("I can't blink! I'm a snow queen!", 4),
 N("People often leave their cars running for hours. If the engine gets too cold, it may not start again.", 4),
 N("And school? It stays open, until it's colder than minus fifty two.", 4, "And school? It stays open, until it's colder than -52°C (-62°F)."),
 K("Minus fifty two?! I stayed home for a drizzle!", 4, "-52?! I stayed home for a DRIZZLE!"),
 N("And here's the funny part. The village's name is often translated as, water that doesn't freeze.", 4, "And here's the funny part. The village's name is often translated as \"WATER THAT DOESN'T FREEZE\"."),
 N("Because there's a warm spring nearby.", 4),
 K("Okay. That's the best joke in Siberia.", 4, gap=0.8),
 # 5 greenland
 N("For more than a hundred years, Siberia held the cold record for the whole northern half of the planet.", 5, "For more than 100 years, Siberia held the cold record for the whole northern half of the planet."),
 N("Then, in twenty twenty, weather detectives found a colder number. Hiding in old data.", 5, "Then, in 2020, weather DETECTIVES found a colder number. Hiding in old data."),
 N("A little robot weather station, high on the ice of Greenland, had measured minus sixty nine point six. Back in nineteen ninety one!", 5,
   "A little robot weather station, high on the ice of Greenland, had measured -69.6°C (-93°F). Back in 1991!"),
 K("They lost a world record for almost thirty years?!", 5, "They lost a WORLD RECORD for almost 30 years?!"),
 N("Yep. By then, the little station was long gone.", 5),
 K("Everybody, check your old homework. You might be famous!", 5),
 N("But the weirdest part is still coming. Because the coldest place of all is hiding something huge. And it isn't frozen.", 5,
   "But the WEIRDEST part is still coming. Because the coldest place of all is hiding something HUGE. And it isn't frozen.", gap=0.8),
 # 6 why antarctica
 K("So is the North Pole the coldest place?", 6),
 N("Not even close! In winter, the North Pole averages about minus forty. The South Pole? About minus sixty.", 6, "Not even close! In winter, the North Pole averages about -40°C. The South Pole? About -60°C (-76°F)."),
 K("But why? They're both poles!", 6),
 N("Reason one. The North Pole is an ocean. Under the floating ice, the sea is only about minus two. It works like a heater.", 6,
   "Reason 1: the North Pole is an OCEAN. Under the floating ice, the sea is only about -2°C. It works like a heater."),
 N("Reason two. The South Pole is land, under a giant pile of ice. You'd be standing two thousand eight hundred metres high.", 6,
   "Reason 2: the South Pole is LAND, under a giant pile of ice. You'd be standing 2,800 m (9,200 ft) high."),
 N("And the higher you go, the colder the air gets. Just like on a mountain.", 6),
 N("Reason three. In winter, the Sun doesn't rise for months. And in summer, the white snow bounces most of its light away.", 6,
   "Reason 3: in winter, the Sun doesn't rise for MONTHS. And in summer, the white snow bounces most of its light away."),
 K("So it's a mountain of ice, with the lights off.", 6, gap=0.8),
 # 7 penguins
 N("And guess who spends the winter there. Emperor penguin dads. Each one is balancing an egg on his feet.", 6, "And guess who spends the winter there. EMPEROR PENGUIN dads. Each one is balancing an egg on his feet."),
 N("Outside, it can fall below minus fifty. So they squeeze together, up to ten penguins in one square metre.", 6, "Outside, it can fall below -50°C. So they squeeze together, up to 10 PENGUINS in one square metre."),
 N("And inside that huddle, it can reach thirty seven degrees. As warm as your own body!", 6, "And inside that huddle, it can reach 37°C (99°F). As warm as YOUR OWN BODY!"),
 K("A penguin sauna!", 6),
 N("They keep taking tiny steps, so the cold ones outside get a turn in the middle.", 6),
 K("Sharing is warming!", 6, gap=0.8),
 # 8 vostok
 N("But even penguins don't go where we're going next. Deep inside Antarctica. Vostok Station.", 7, "But even penguins don't go where we're going next. Deep inside Antarctica. VOSTOK STATION."),
 N("On the twenty first of July, nineteen eighty three, a thermometer here showed minus eighty nine point two.", 7, "On July 21, 1983, a thermometer here showed -89.2°C (-128.6°F)."),
 N("That's still the coldest air ever measured on Earth.", 7, "That's still the COLDEST AIR ever measured on Earth."),
 K("Wait. In July? July is summer!", 7),
 N("Not down here. When it's summer in the north, it's the middle of winter in the south.", 7),
 N("And about a dozen people stay here all winter. For months, the Sun never comes up.", 7, "And about a DOZEN people stay here all winter. For months, the Sun never comes up."),
 K("That is one very long sleepover.", 7, gap=0.8),
 # 9 satellites + lake
 N("But is Vostok really the coldest spot? We can't put a thermometer everywhere. So scientists looked from space.", 8),
 N("Satellites checked the ice, winter after winter. And found places where the snow itself drops to minus ninety eight.", 8,
   "Satellites checked the ice, winter after winter. And found places where the snow itself drops to -98°C (-144°F)."),
 K("That's colder than the record!", 8),
 N("It's not the official record, because satellites measure the snow, not the air. But here's how it happens.", 8),
 N("Super cold air is heavy. On calm, clear nights, it slides downhill, and fills little hollows, two or three metres deep.", 8,
   "Super cold air is HEAVY. On calm, clear nights, it slides downhill, and fills little hollows, 2 or 3 metres deep."),
 K("Like invisible soup, in a frozen bowl!", 8),
 N("Exactly. And scientists think that's about as cold as the surface of our planet can get.", 8),
 N("And now, the secret. Go back to Vostok Station. And drill straight down.", 9, "And now, the SECRET. Go back to Vostok Station. And drill straight DOWN.", gap=0.4),
 N("One kilometre of ice. Two. Three. Almost four kilometres down.", 9, "1 kilometre of ice. 2. 3. Almost 4 KILOMETRES down.", gap=0.5),
 N("And then, water. A giant, hidden, liquid lake!", 9, "And then... WATER. A giant, hidden, LIQUID LAKE!"),
 K("What?! Under the coldest station on Earth?!", 9),
 N("Lake Vostok. About two hundred and forty kilometres long. It's in the same league as Lake Ontario.", 9, "LAKE VOSTOK. About 240 km (150 miles) long. It's in the same league as Lake Ontario."),
 K("But why isn't it frozen?", 9),
 N("The heavy ice presses down so hard, that water can stay liquid below zero. And the Earth gently warms it from below.", 9,
   "The heavy ice PRESSES down so hard, that water can stay liquid below zero. And the Earth gently WARMS it from below."),
 N("The lake is about minus three. That's ninety five degrees warmer than the coldest snow on top of Antarctica!", 9,
   "The lake is about -3°C (27°F). That's 95 DEGREES warmer than the coldest snow on top of Antarctica!"),
 K("The coldest place on Earth has a secret warm basement!", 9),
 N("It's been sealed off for millions of years. Drillers first reached it in twenty twelve. And scientists still argue about what might live down there.", 9,
   "It's been sealed off for MILLIONS of years. Drillers first reached it in 2012. And scientists still argue about what might LIVE down there.", gap=0.8),
 # 10 recap + poll
 N("Quick recap. Coldest big city, Yakutsk. Coldest village, Oy mya kon. Coldest air, Vostok Station.", 10, "Quick recap. Coldest big city: YAKUTSK. Coldest village: OYMYAKON. Coldest air: VOSTOK STATION."),
 N("Coldest snow, the hollows of Antarctica. And deep below the ice, a giant hidden lake.", 10),
 K("I will never complain about my freezer again.", 10),
 N("Your turn. Would you rather spend a winter in the village, with five hundred neighbours? Or at the station, with a dozen?", 10,
   "Your turn. Would you rather spend a winter in the VILLAGE, with 500 neighbours? Or at the STATION, with a dozen?"),
 K("The village! They have a warm spring!", 10),
 N("Tell us in the comments. And to find the coldest place in the whole universe, watch our short. A new parallel world, every day.", 10, gap=1.8),
]
CHAPTERS = {1: 'What is the coldest place on Earth?', 2: 'The coldest city', 3: 'Why houses stand on stilts', 4: 'The coldest village',
            5: 'The lost cold record', 6: 'Why Antarctica is so cold', 7: 'Coldest air ever measured', 8: 'The -98 spots seen from space',
            9: 'The secret under the ice', 10: 'Recap + your pick'}
META = dict(id='long14_coldest_place_earth', title='What Is the COLDEST Place on Earth? (And Who Lives There) \U0001F300',
    description=("What is the coldest place on Earth? Nova and Kiko climb down a cold ladder: from your freezer (-18°C / 0°F) to the coldest "
                 "big city, the coldest village where people live, a lost record in Greenland, Vostok Station in Antarctica (-89.2°C / "
                 "-128.6°F, the coldest air ever measured) and the hollows where the snow itself drops to -98°C (-144°F). And then the "
                 "twist: a giant liquid lake hidden almost 4 km under the ice.\n"
                 "Yakutsk has more than 300,000 people and stands on stilts. Oymyakon (about 500 people) hit about -68°C in 1933, and its "
                 "school stays open until -52°C. Inside an emperor penguin huddle it can reach 37°C. The -98°C spots were measured by "
                 "satellite on the snow surface, so they are not the official air temperature record.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: World Meteorological Organization (Vostok 1983; Klinck, Greenland 1991); Guinness World Records; American "
                 "Geophysical Union 2018 and NSIDC (satellite surface temperatures); NASA; Woods Hole Oceanographic Institution; Science "
                 "Learning Hub; Live Science; Smithsonian; National Geographic; BBC Science Focus; WorldAtlas; The Weather Channel; FOX "
                 "Weather; Physics World; Science News; Discover Wildlife; CS Monitor; NZ Herald; AP.\n\n"
                 "#coldestplaceonearth #antarctica #oymyakon #science #swirlverse"),
    tags=['coldest place on earth', 'what is the coldest place on earth', 'coldest city in the world', 'coldest village on earth', 'oymyakon',
          'yakutsk', 'vostok station', 'lake vostok', 'antarctica', 'coldest temperature ever recorded', 'why is antarctica so cold',
          'emperor penguin huddle', 'winter science', 'swirlverse'])
THINK = (5, 6)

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
        if txt: kin(T.c, t, txt, t0 + 0.4, 520, 170, 80 if len(txt) < 16 else 64, col, -0.04)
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

# ---------------------------------------------------------------- LONG14 sets (original designs)
def flakes(T, t, n=46, sp=70, drift=40, seed=23, col='#ffffff', r0=3, r1=8):
    _r = random.Random(seed)
    for i in range(n):
        v = _r.uniform(0.7, 1.3); px = _r.uniform(0, 2100); py = _r.uniform(0, 1150)
        T.dot((px + t*drift*v) % 2100 - 90, (py + t*sp*v) % 1150 - 40, _r.uniform(r0, r1), col)

def wind(T, t, n=14, sp=1500, alpha=0.5, col='#ffffff'):
    _r = random.Random(5)
    for i in range(n):
        y = _r.uniform(80, 1000); ln = _r.uniform(120, 360); px = _r.uniform(0, 2400)
        x = -300 + ((px + t*sp*_r.uniform(0.8, 1.2)) % 2600)
        T.stroke([(x, y), (x + ln*0.5, y - 6), (x + ln, y)], lw=5, col=col, alpha=alpha)

def grad(T, top, bot, y1=900):
    for i in range(8): T.flat(rect(-1500, -1500 + (i > 0)*(1500 + i*y1/8), 5000, (1500 + y1/8) if i == 0 else y1/8 + 2), mixc(top, bot, i/7))
    T.flat(rect(-1500, y1, 5000, 1500), bot)

def aurora(T, t, k=1.0):
    for (col, y0, a, ph) in (('#5fffc0', 210, 0.20, 0.0), ('#7fb0ff', 290, 0.16, 1.7), ('#c98aff', 150, 0.12, 3.1)):
        up = [(x, y0 + 60*math.sin(x/260 + t*0.5 + ph) + 24*math.sin(x/90 + t*0.9)) for x in range(-100, 2101, 60)]
        dn = [(x, y + 170 + 40*math.sin(x/140 + ph)) for x, y in reversed(up)]
        T.flat(up + dn, col, a*k); T.flat(up + [(x, y - 90) for x, y in dn], col, a*k*0.8)

def plateau(T, t, night=True, hy=700, aur=True):
    if night:
        grad(T, '#060a24', '#2d4a9a')
        for (x, y, r, ph) in STARS[:130]: T.dot(x, y*0.62, r*0.6*(0.6 + 0.4*math.sin(t*2 + ph*3)) + 0.5, '#ffffff')
        if aur: aurora(T, t)
        s1, s2, s3 = '#7f9fe0', '#a9c4f4', '#5f7fc8'
    else:
        grad(T, '#4f9fe8', '#dff2ff'); s1, s2, s3 = '#e4f0fb', '#ffffff', '#b8d2ea'
    T.shape([(-400, hy), (200, hy - 26), (800, hy + 6), (1400, hy - 30), (2400, hy + 4), (2400, 1500), (-400, 1500)], s1, lw=7)
    T.flat([(-400, hy + 110), (500, hy + 70), (1200, hy + 120), (2400, hy + 80), (2400, 1500), (-400, 1500)], s2)
    for i in range(9): T.stroke([(i*240 - 60, hy + 170 + (i % 3)*50), (i*240 + 60, hy + 160 + (i % 3)*50), (i*240 + 130, hy + 174 + (i % 3)*50)], lw=5, col=s3, alpha=0.7)

def station(T, x, y, s=1.0, lit=True):
    """a generic polar hut on legs; (x, y) = ground centre"""
    for dx in (-190, -60, 60, 190): T.stroke([(x + dx*s, y), (x + dx*s, y - 70*s)], lw=max(4, 14*s), col='#3a3f5a')
    T.shape(rect(x - 240*s, y - 220*s, 480*s, 155*s), '#ff8a3d', shadow='#d9641f', shade_dir=(0, 1), shade_w=0.25, lw=max(3, 8*s))
    T.shape([(x - 260*s, y - 218*s), (x - 225*s, y - 262*s), (x + 225*s, y - 262*s), (x + 260*s, y - 218*s)], '#ffffff', lw=max(3, 7*s))
    for dx in (-180, -80, 20): T.shape(rect(x + dx*s, y - 180*s, 62*s, 56*s), '#ffe9a0' if lit else '#5a6a9a', lw=max(2, 6*s))
    T.shape(rect(x + 130*s, y - 186*s, 70*s, 120*s), '#7a3b2e', lw=max(2, 6*s))
    T.stroke([(x + 190*s, y - 262*s), (x + 190*s, y - 440*s)], lw=max(3, 9*s)); T.dot(x + 190*s, y - 446*s, 12*s, '#ff3b5c')
    T.shape(ellipse_pts(x - 150*s, y - 296*s, 46*s, 46*s, 24), '#ffffff', lw=max(2, 6*s))

def scarf(T, x, y, s, col, t, side=-1):
    T.shape([(x - 74*s, y - 400*s), (x + 74*s, y - 400*s), (x + 80*s, y - 344*s), (x - 80*s, y - 344*s)], col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), lw=max(3, 7*s))
    w = 14*math.sin(t*5)
    T.shape([(x + side*20*s, y - 350*s), (x + side*70*s, y - 350*s), (x + side*(86*s) + w*s, y - 210*s), (x + side*(34*s) + w*s, y - 206*s)], col, lw=max(3, 7*s))

def icicles(T, x, y, s, n=7, w=240):
    for i in range(n):
        ix = x - w/2*s + i*w/(n - 1)*s; ln = (26 + 20*((i*37) % 3))*s
        T.shape([(ix - 10*s, y), (ix + 10*s, y), (ix, y + ln)], '#dff6ff', lw=max(2, 4*s))

def breath(T, t, x, y, s=1.0, d=-1):
    for j in range(4):
        ph = (t*0.7 + j*0.25) % 1
        T.shape(ellipse_pts(x + d*(30 + 130*ph)*s, y - 34*ph*s, (16 + 34*ph)*s, (13 + 26*ph)*s, 18), '#ffffff', lw=0, alpha=0.55*(1 - ph), line=False)

def wkiko(T, t, x, y, s, cold=1.0, shiver=True, ice=True, **kw):
    """Kiko in a scarf, shivering, icicles on the cap"""
    if shiver: x += 4*s*cold*math.sin(t*38)
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.5, sm=-0.2, er=48, armF=((40, -20), 40), armB=((-40, -20), -40)); P.update(kw)
    P['er'] = min(P['er'], 52); P['look'] = (max(-0.5, P['look'][0]), P['look'][1])   # keep both pupils visible
    draw_kiko(T, kiko_talk(t, P))
    scarf(T, x, y, s, '#ff4f7a', t, 1)
    if ice: icicles(T, x - 100*s*(1 if P['face'] < 0 else -1), y - 545*s, s, 5, 130)
    breath(T, t, x + P['face']*70*s, y - 430*s, s*1.1, P['face'])

def wnova(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=1, look=(0.6, -0.2), brow=0.7, sm=0.6); P.update(kw)
    draw_nova(T, nova_talk(t, P)); scarf(T, x, y, s, '#ffd43b', t, -1)

def cold_close(bgf, txt=None, col=PINK, prop=None, **kw):
    """Kiko close-up outside, shivering"""
    def f(T, t, t0):
        u = t - t0
        cam(T, 960, 540, 1.0 + 0.01*u); bgf(T, t)
        P = dict(brow=0.8, er=56, sm=-0.3); P.update(kw)
        wkiko(T, t, 1330, 1330, 1.62 + 0.02*u, **P)
        flakes(T, t, 40, 120, 60)
        if prop: prop(T, t, u)
        if txt: kin(T.c, t, txt, t0 + 0.35, 540, 300, 96 if len(txt) < 14 else 74 if len(txt) < 20 else 60, col, -0.04)
    return f

NIGHT = lambda T, t: plateau(T, t, True)
DAY = lambda T, t: plateau(T, t, False)

# the running cold gauge: 0 at the top, -100 at the bottom
GAUGE = [(-18, 'FREEZER'), (-40, 'CITY DAY'), (-62, 'ALASKA'), (-68, 'VILLAGE'), (-70, 'GREENLAND'), (-89, 'VOSTOK'), (-98, 'COLDEST SNOW')]
def gauge(T, c, x, val, prev=0.0, k=1.0, marks=0, y0=200, y1=800):
    v = prev + (val - prev)*ease(k); yy = lambda q: y0 + (y1 - y0)*(-q/100)
    T.shape(rect(x - 34, y0 - 30, 68, y1 - y0 + 60), '#ffffff', lw=8)
    T.shape(ellipse_pts(x, y1 + 46, 56, 56, 30), '#3a8fff', lw=8)
    T.flat(rect(x - 19, yy(v), 38, y1 + 30 - yy(v)), '#3a8fff')
    T.flat(rect(x - 19, y0 - 14, 38, yy(v) - y0 + 14), '#dfe8f6')
    for q in range(0, 101, 20): T.stroke([(x - 34, yy(-q)), (x - 58, yy(-q))], lw=5); label(c, '-%d' % q if q else '0', x - 104, yy(-q), 34, '#ffffff', 0, 1.0, FONT, 6)
    T.shape([(x + 44, yy(v)), (x + 84, yy(v) - 26), (x + 84, yy(v) + 26)], GOLD, lw=6)
    for i in range(marks):
        q, nm = GAUGE[i]; label(c, nm, x + 210, yy(q) + (-16 if nm == 'ALASKA' else 12 if nm == 'GREENLAND' else 0)*1.0, 34, ICE, 0, 1.0, FONT, 6)
    return yy(v)

def rung(big, sub, val, prev, draw, bgf=None, col=GOLD, gx=1520, tx=700, ty=240, size=190):
    """number card: the gauge drops on the right, a small scene on the left"""
    def f(T, t, t0):
        u = t - t0; c = T.c; cam(T, 960, 540, 1.0)
        (bgf or (lambda T, t: board(T, t, '#14264f', '#1f3566')))(T, t)
        draw(T, t, u)
        y = gauge(T, c, gx, val, prev, (u - 0.5)/1.3)
        label(c, (('%.1f°C' % val) if (u > 1.8 and val % 1) else '%d°C' % round(prev + (val - prev)*ease((u - 0.5)/1.3))), gx + 200, y, 62, GOLD, 0, 1.0)
        label(c, big, tx, ty, size, col, -0.03, back((u - 0.9)/0.3, 1.6))
        if sub: label(c, sub, tx, ty + 130, 62, '#ffffff', 0, back((u - 1.5)/0.3, 1.5), FONT, 9)
    return f

def globe_s(T, x, y, r, t, south=True):
    """Earth seen over a pole"""
    T.glow(x, y, r, '#7fd0ff', ((1.16, 0.18), (1.07, 0.3)))
    T.shape(ellipse_pts(x, y, r, r, 60), '#2f7fe0', shadow='#1f5fb0', shade_dir=(1, 0.4), shade_w=0.25, lw=8)
    rr = random.Random(3 if south else 8); a0 = t*0.12
    if south:
        T.shape([(x + r*(0.55 + 0.09*math.sin(3*a + 1) + 0.05*math.sin(7*a))*math.cos(a + a0), y + r*(0.52 + 0.07*math.cos(2*a) + 0.05*math.sin(5*a))*math.sin(a + a0)) for a in [i*2*math.pi/36 for i in range(36)]], '#ffffff', shadow='#cfe0f4', lw=7)
    else:
        for k in range(5):
            a = a0 + k*2*math.pi/5
            T.shape(ellipse_pts(x + r*0.74*math.cos(a), y + r*0.74*math.sin(a), r*0.22, r*0.2, 18), '#5fc06a', lw=6)
        T.shape(ellipse_pts(x, y, r*0.42, r*0.4, 30), '#e8f6ff', lw=6)
        for i in range(6): T.stroke([(x + r*0.3*math.cos(i + a0), y + r*0.3*math.sin(i + a0)), (x + r*0.1*math.cos(i*2.1), y + r*0.1*math.sin(i*2.1))], lw=4, col='#7fb8e8')

def freezer(T, x, y, s=1.0, openk=0.0):
    T.shape(rect(x - 160*s, y - 460*s, 320*s, 460*s), '#eef4fb', shadow='#c8d6e8', lw=8)
    T.shape(rect(x - 136*s, y - 436*s, 272*s, 412*s), '#9fd4ff', lw=6)
    for i in range(2): T.shape(rect(x - 136*s, y - (300 - 130*i)*s, 272*s, 12*s), '#ffffff', lw=4)
    T.shape([(x - 60*s, y - 310*s), (x - 30*s, y - 400*s), (x, y - 310*s)], '#d99a5a', lw=5); T.shape(ellipse_pts(x - 30*s, y - 400*s, 34*s, 30*s, 20), '#ff9fc4', lw=5)
    T.shape(rect(x + 30*s, y - 250*s, 80*s, 74*s), '#ffd43b', lw=5); T.shape(rect(x - 100*s, y - 110*s, 160*s, 80*s), '#7dff9a', lw=5)
    icicles(T, x, y - 436*s, s, 8, 250)

def snowhills(T, t, top='#3a4f8a', bot='#f2c8b8', gnd='#eaf2fc'):
    grad(T, top, bot, 760)
    T.shape([(-300, 800), (200, 560), (620, 760), (1000, 520), (1420, 740), (1800, 560), (2300, 800)], '#8fa6cf', lw=7)
    T.shape(rect(-1500, 780, 5000, 900), gnd, lw=8)

def pine(T, x, y, s):
    T.shape(rect(x - 12*s, y - 40*s, 24*s, 40*s), '#5a3a24', lw=5)
    for i in range(3): T.shape([(x - (90 - 22*i)*s, y - (36 + 66*i)*s), (x, y - (150 + 66*i)*s), (x + (90 - 22*i)*s, y - (36 + 66*i)*s)], '#2f6a5a', shadow='#ffffff', shade_dir=(-1, -1), shade_w=0.22, lw=6)

def block(T, x, y, w, h, col, stilts=70, lean=0.0, win='#ffe9a0'):
    """apartment block on stilts; (x, y) = ground left"""
    if stilts:
        for i in range(5): T.stroke([(x + 20 + i*(w - 40)/4, y), (x + 20 + i*(w - 40)/4, y - stilts)], lw=16, col='#6a6f86')
    b = [(x, y - stilts), (x + w, y - stilts), (x + w, y - stilts - h), (x, y - stilts - h)]
    T.shape(rot(b, x, y, lean), col, shadow=mixc(col, '#000000', 0.2), shade_dir=(1, 0), shade_w=0.15, lw=8)
    for wy in range(int(y - stilts - h + 36), int(y - stilts - 60), 92):
        for wx in range(int(x + 34), int(x + w - 50), 92): T.shape(rot(rect(wx, wy, 48, 54), x, y, lean), win, lw=5)
    T.shape(rot(rect(x - 12, y - stilts - h - 24, w + 24, 30), x, y, lean), '#ffffff', lw=6)

def city_bg(T, t):
    grad(T, '#4a5a9a', '#ffc8a8', 780)
    T.shape(ellipse_pts(1500, 600, 60, 60), '#fff2c8', lw=6)
    T.shape(rect(-1500, 800, 5000, 900), '#e6eefb', lw=8)
def city(T, t):
    city_bg(T, t)
    for (x, w, h, col) in ((60, 320, 420, '#f28a6a'), (450, 300, 300, '#7fb8d8'), (820, 340, 470, '#e8c05a'), (1240, 300, 340, '#9fd0a0'), (1600, 320, 430, '#c99ad8')):
        block(T, x, 830, w, h, col)
        for j in range(3):
            ph = (t*0.25 + j/3) % 1; T.shape(ellipse_pts(x + w*0.7 + 30*ph, 830 - 70 - h - 30 - 130*ph, 22 + 30*ph, 18 + 22*ph, 18), '#ffffff', lw=0, alpha=0.6*(1 - ph), line=False)

def log_house(T, x, y, s=1.0, t=0.0):
    T.shape(rect(x - 180*s, y - 190*s, 360*s, 190*s), '#a86a3a', shadow='#7d4b26', shade_dir=(0, 1), shade_w=0.2, lw=max(3, 8*s))
    for i in range(1, 5): T.stroke([(x - 180*s, y - 38*i*s), (x + 180*s, y - 38*i*s)], lw=max(2, 4*s), col='#6b3f20')
    T.shape([(x - 220*s, y - 186*s), (x, y - 330*s), (x + 220*s, y - 186*s)], '#ffffff', shadow='#cfe0f4', lw=max(3, 8*s))
    T.shape(rect(x - 130*s, y - 140*s, 80*s, 70*s), '#ffe08a', lw=max(2, 6*s)); T.shape(rect(x + 50*s, y - 130*s, 76*s, 130*s), '#3a6ab0', lw=max(2, 6*s))
    T.shape(rect(x + 90*s, y - 340*s, 44*s, 90*s), '#8a5a4a', lw=max(2, 6*s))
    for j in range(4):
        ph = (t*0.3 + j/4) % 1; T.shape(ellipse_pts(x + 112*s + 26*ph*s, y - (350 + 210*ph)*s, (20 + 40*ph)*s, (16 + 30*ph)*s, 18), '#ffffff', lw=0, alpha=0.7*(1 - ph), line=False)

def village(T, t, k=1.0):
    snowhills(T, t, '#2a3f80', '#f0b8c8')
    for (x, y, s) in ((90, 800, 0.9), (1180, 790, 0.8), (1860, 800, 1.0)): pine(T, x, y, s)
    for (x, y, s) in ((330, 860, 0.8), (860, 840, 0.7), (1500, 870, 0.9)): log_house(T, x, y, s, t + x)

def car(T, x, y, s, t, on=True, col='#3fbf9f'):
    j = 3*math.sin(t*40) if on else 0
    T.shape([(x - 230*s, y - 40*s + j), (x - 220*s, y - 120*s + j), (x - 110*s, y - 130*s + j), (x - 60*s, y - 210*s + j), (x + 110*s, y - 210*s + j), (x + 160*s, y - 125*s + j), (x + 235*s, y - 110*s + j), (x + 240*s, y - 40*s + j)], col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), lw=8)
    T.shape([(x - 84*s, y - 128*s + j), (x - 48*s, y - 190*s + j), (x + 14*s, y - 190*s + j), (x + 14*s, y - 128*s + j)], '#dff6ff', lw=6)
    T.shape([(x + 34*s, y - 128*s + j), (x + 34*s, y - 190*s + j), (x + 98*s, y - 190*s + j), (x + 132*s, y - 128*s + j)], '#dff6ff', lw=6)
    T.shape([(x - 66*s, y - 206*s + j), (x - 40*s, y - 236*s + j), (x + 90*s, y - 236*s + j), (x + 118*s, y - 206*s + j)], '#ffffff', lw=6)
    for wx in (-130, 140): T.shape(ellipse_pts(x + wx*s, y - 34*s, 50*s, 50*s, 24), '#2a2440', lw=7); T.dot(x + wx*s, y - 34*s, 20*s, '#c8cce0')
    if on:
        for k in range(5):
            ph = (t*0.9 + k/5) % 1; T.shape(ellipse_pts(x + (250 + 190*ph)*s, y - (46 + 70*ph)*s, (18 + 46*ph)*s, (14 + 36*ph)*s, 18), '#ffffff', lw=0, alpha=0.75*(1 - ph), line=False)

def fish(T, x, y, s, col='#8fb4cc'):
    """a fish standing on its tail, frozen stiff"""
    T.shape([(x, y - 250*s), (x + 46*s, y - 170*s), (x + 40*s, y - 80*s), (x + 14*s, y - 36*s), (x + 44*s, y), (x - 44*s, y), (x - 14*s, y - 36*s), (x - 40*s, y - 80*s), (x - 46*s, y - 170*s)], col, shadow=mixc(col, '#1b1422', 0.25), lw=max(3, 6*s))
    T.dot(x + 14*s, y - 200*s, 11*s, '#ffffff'); T.dot(x + 14*s, y - 200*s, 5*s, INK); T.stroke([(x - 30*s, y - 150*s), (x + 26*s, y - 140*s)], lw=max(2, 4*s))
    for (a, b) in ((-30, -120), (22, -100), (0, -220)): T.stroke([(x + a*s - 8*s, y + b*s), (x + a*s + 8*s, y + b*s)], lw=max(2, 4*s), col='#ffffff')

def epenguin(T, t, x, y, s, egg=False, blink=False, step=0.0):
    """emperor penguin dad, front view; (x, y) = feet"""
    y -= abs(step)*8*s; x += step*6*s
    T.shape(ellipse_pts(x, y - 170*s, 100*s, 172*s), '#262a40', shadow='#151829', lw=max(3, 8*s))
    T.shape(ellipse_pts(x, y - 140*s, 74*s, 132*s), '#fff8ea', lw=0, line=False)
    T.flat(ellipse_pts(x, y - 226*s, 64*s, 34*s, 24), '#ffd98a')
    for sx in (-1, 1):
        T.shape([(x + sx*92*s, y - 250*s), (x + sx*122*s, y - 110*s), (x + sx*86*s, y - 120*s)], '#262a40', lw=max(2, 6*s))
        T.shape(ellipse_pts(x + sx*34*s, y, 36*s, 13*s), '#3a3a4a', lw=max(2, 5*s))
    T.shape(ellipse_pts(x, y - 312*s, 66*s, 60*s), '#262a40', lw=max(3, 7*s))
    for sx in (-1, 1): T.shape(ellipse_pts(x + sx*50*s, y - 296*s, 17*s, 28*s), '#ffab2b', lw=max(2, 4*s))
    eyes2(T, x, y - 322*s, s*1.15, blink, gap=24, r=10)
    for sx in (-1, 1):
        if not blink: T.stroke(ellipse_pts(x + sx*24*1.15*s, y - 322*s, 13*s, 13*s, 14) + [(x + sx*24*1.15*s + 13*s, y - 322*s)], lw=max(2, 3*s), col='#ffffff')
    T.shape([(x - 13*s, y - 304*s), (x + 13*s, y - 304*s), (x, y - 274*s)], '#ff8a3d', lw=max(2, 4*s))
    if egg:
        T.shape(ellipse_pts(x, y - 34*s, 38*s, 46*s), '#f4efe2', shadow='#d9d2bf', lw=max(2, 6*s))
        T.shape([(x - 66*s, y - 92*s), (x + 66*s, y - 92*s), (x + 44*s, y - 48*s), (x, y - 62*s), (x - 44*s, y - 48*s)], '#fff8ea', lw=max(2, 5*s))

def huddle(T, t, u, warm=0.0):
    for row in range(4):
        n = 7 + row % 2
        for i in range(n):
            x = 960 + (i - (n - 1)/2)*(128 + row*8); y = 640 + row*88
            d = 1 - min(1, abs(x - 960)/520)
            if warm: T.glow(x, y - 160, 70, '#ff7a3d', ((1.5, 0.12*warm*d), (1.1, 0.16*warm*d)))
            epenguin(T, t, x, y, 0.62 + row*0.03, blink=((t + i*0.7 + row) % 3.1) < 0.16, step=math.sin(t*3 + row))

def sat(T, x, y, s, a=0.0):
    for sx in (-1, 1):
        T.shape(rot(rect(x + (sx < 0)*(-230*s) + (sx > 0)*70*s, y - 46*s, 160*s, 92*s), x, y, a), '#3a6ab0', lw=max(3, 7*s))
        for j in range(1, 4): T.stroke(rot([(x + sx*(70 + 40*j)*s, y - 46*s), (x + sx*(70 + 40*j)*s, y + 46*s)], x, y, a), lw=max(2, 4*s))
    T.shape(rot(rect(x - 66*s, y - 60*s, 132*s, 120*s), x, y, a), '#e8ecf6', shadow='#b8c2d4', lw=max(3, 7*s))
    T.shape(rot([(x - 30*s, y + 60*s), (x + 30*s, y + 60*s), (x + 48*s, y + 100*s), (x - 48*s, y + 100*s)], x, y, a), '#ffd43b', lw=max(3, 6*s))

def space_bg(T, t):
    T.flat(rect(-1500, -1500, 5000, 4000), '#06081c')
    for (x, y, r, ph) in STARS[:150]: T.dot(x, y, r*0.55 + 0.5*math.sin(t*2 + ph), '#ffffff')

def ice_wall(T, t, top=0, dark=0.0):
    for i in range(10): T.flat(rect(-500, top + i*130, 3000, 132), mixc(mixc('#cfeeff', '#4f8fd8', i/9), '#0a1a44', dark))
    _r = random.Random(31)
    for i in range(16):
        x = _r.uniform(0, 1900); y = top + _r.uniform(40, 1150); T.stroke([(x, y), (x + _r.uniform(40, 120), y + _r.uniform(-16, 16))], lw=4, col='#ffffff', alpha=0.35)
    for i in range(22): T.shape(ellipse_pts(_r.uniform(0, 1900), top + _r.uniform(40, 1150), 8, 8, 12), '#ffffff', lw=2, alpha=0.4)

def lake_section(T, t, k=1.0, press=0.0, heat=0.0):
    """cross-section: hut, ice, hidden lake, rock"""
    plateau(T, t, True, 170, aur=False); station(T, 960, 200, 0.42)
    for i in range(6): T.flat(rect(-500, 205 + i*70, 3000, 72), mixc('#d8f2ff', '#5f9fe0', i/5))
    T.stroke([(-100, 205), (2000, 205)], lw=7)
    T.shape(rect(-500, 620, 3000, 900), '#5a4a52', lw=8)
    lk = [(260, 625), (560, 590), (1000, 606), (1400, 588), (1690, 628), (1560, 800), (1200, 872), (760, 862), (400, 780)]
    T.glow(970, 720, 420, '#4fd8ff', ((1.5, 0.07*k), (1.2, 0.10*k)), sy=0.4)
    T.shape(lk, '#1f7fd8', shadow='#0f4f9a', shade_dir=(0, 1), shade_w=0.3, lw=8)
    for i in range(7):
        wx = 420 + i*170; T.stroke([(wx, 690 + 12*math.sin(t*1.4 + i)), (wx + 50, 680 + 12*math.sin(t*1.4 + i)), (wx + 100, 690 + 12*math.sin(t*1.4 + i))], lw=6, col='#9fe3ff', alpha=0.8)
    T.stroke([(960, 205), (960, 600)], lw=9, col='#ffd43b')
    if press:
        for i in range(5):
            x = 360 + i*300; yy = 300 + 26*math.sin(t*5); T.stroke([(x, yy), (x, yy + 150)], lw=22, col='#ffffff'); T.shape([(x - 42, yy + 140), (x + 42, yy + 140), (x, yy + 206)], '#ffffff', lw=6)
    if heat:
        for i in range(6):
            x = 420 + i*220; ph = (t*0.7 + i*0.3) % 1
            T.stroke([(x + 12*math.sin(j*1.3 + t*3), 980 - ph*40 - j*18) for j in range(6)], lw=12, col='#ff7a3d', alpha=heat*(1 - 0.5*ph))

# ---------------------------------------------------------------- chapter 1
def sh_o1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.012*u); plateau(T, t)
    station(T, 430, 790, 0.62); wkiko(T, t, 1400, 1180, 1.25, er=60, brow=0.9, o=0.5)
    flakes(T, t, 60, 130, 260); wind(T, t)
    label(c, '-98°C?!', 560, 250, 210, ICE, -0.04, 1.0)
def sh_o2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.012*u); plateau(T, t)
    wnova(T, t, 520, 1120, 1.05, brow=0.6); flakes(T, t, 50, 110, 160)
    gauge(T, c, 1500, -98, 0, (u - 0.6)/2.2)
    label(c, 'COLDEST PLACE', 900, 170, 110, '#ffffff', -0.03, back((u - 0.2)/0.3, 1.5))
    label(c, 'ON EARTH', 960, 300, 110, GOLD, -0.03, back((u - 0.5)/0.3, 1.5))
    if u > 2.6: label(c, '-98°C', 1120, 600, 170, ICE, -0.04, back((u - 2.6)/0.3, 1.7)); label(c, '(-144°F)', 1120, 730, 70, '#ffffff', 0, back((u - 2.9)/0.3, 1.5), FONT, 9)
sh_o3 = cold_close(NIGHT, '-98 vs -18?!', GOLD, lambda T, t, u: freezer(T, 520, 900, 0.95), o=0.7, er=62)
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); plateau(T, t, True, 760)
    items = [('COLDEST CITY', ORNG, lambda x: block(T, x - 130, 700, 260, 250, '#f28a6a', 50)), ('COLDEST VILLAGE', GOLD, lambda x: log_house(T, x, 700, 0.85, t)),
             ('COLDEST SPOT', ICE, lambda x: gaugemini(T, x, t)), ('THE SECRET', PINK, lambda x: label(T.c, '?', x, 560, 300, PINK, 0.08*math.sin(t*3), 1.0))]
    for i, (w, col, dr) in enumerate(items):
        k = u - 0.5 - i*1.15
        if k > 0:
            x = 280 + i*455; T.shape(rect(x - 205, 300, 410, 430), '#1a2a6a', lw=8); dr(x); label(c, w, x, 800, 54, col, 0, back(k/0.3, 1.5))
    label(c, 'BY THE END YOU WILL KNOW...', W/2, 180, 76, '#ffffff', 0, back(u/0.3, 1.5))
def gaugemini(T, x, t):
    T.shape(rect(x - 26, 340, 52, 280), '#ffffff', lw=7); T.shape(ellipse_pts(x, 650, 50, 50, 24), '#3a8fff', lw=7); T.flat(rect(x - 13, 570 + 8*math.sin(t*4), 26, 70), '#3a8fff')
sh_o5 = cold_close(NIGHT, "LET'S GO!", MINT, lambda T, t, u: label(T.c, '?', 480, 640, 360, PINK, 0.1*math.sin(t*3), back((u - 0.2)/0.3, 1.6)), sm=0.9, brow=0.9, armF=((-190, -230), 10))

# ---------------------------------------------------------------- chapter 2
sh_a1 = rung('-18°C', 'YOUR FREEZER (0°F)', -18, 0, lambda T, t, u: freezer(T, 720, 900, 1.05), ty=230)
def sh_a2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.01*u); board(T, t, '#2a1f4a', '#3a2e63')
    freezer(T, 560, 930, 1.5); kiko_at(T, t, 1260, 1180, 1.25, armF=((330, -150), -30), sm=0.8, er=52)
    label(c, '%d SEC' % min(10, int(u*4)), 1300, 280, 130, GOLD, -0.03, back((u - 0.2)/0.3, 1.5))
def alaska(T, t, u):
    for x in (180, 420, 1080, 1290): pine(T, x, 900, 1.2)
    log_house(T, 740, 910, 1.1, t); flakes(T, t, 40, 90, 60)
sh_a3 = rung('-62°C', 'ALASKA, 1971 (-80°F)', -62, -18, alaska, lambda T, t: snowhills(T, t, '#1f3a7a', '#a8c8f0'), ty=240)
sh_a4 = cold_close(DAY, 'FREEZER FOR FREEZERS!', GOLD, lambda T, t, u: (freezer(T, 500, 960, 1.1)), sm=0.7, brow=0.8)
def sh_a5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.12 - 0.02*u); city(T, t); flakes(T, t, 50)
    label(c, 'A WHOLE CITY?', W/2, 190, 130, GOLD, -0.03, back((u - 1.6)/0.3, 1.6))
def sh_a6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.012*u); city(T, t); flakes(T, t, 50)
    label(c, 'YAKUTSK', W/2, 170, 170, GOLD, -0.03, back((u - 0.3)/0.3, 1.6))
    n = int(300000*ease((u - 3.0)/1.4))
    if u > 3.0: T.shape(rect(520, 620, 880, 150), '#1a2a6a', lw=8); label(c, '{:,}+ PEOPLE'.format(n), W/2, 696, 92, '#ffffff', 0, 1.0)
def sh_a7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); city_bg(T, t); block(T, 140, 900, 420, 400, '#f28a6a'); block(T, 680, 900, 360, 310, '#7fb8d8'); flakes(T, t, 40)
    gauge(T, c, 1560, -40, -18, (u - 0.2)/1.2); label(c, '-40°C', 620, 190, 170, ICE, -0.03, back((u - 1.0)/0.3, 1.6)); label(c, 'A NORMAL JANUARY DAY', 650, 320, 60, '#ffffff', 0, back((u - 0.3)/0.3, 1.5), FONT, 9)
sh_a8 = cold_close(DAY, '= ??? °F', PINK, None, brow=-0.2, sm=-0.1, look=(-0.4, -0.7))
def sh_a9(T, t, t0):
    u = t - t0; c = T.c; stat_bg(T, t, u, '#14264f', '#1f3566')
    k = ease((u - 0.3)/1.4)
    for (x, nm, col, v0) in ((600, 'CELSIUS', SKYB, 10), (1320, 'FAHRENHEIT', PINK, 50)):
        T.shape(rect(x - 46, 280, 92, 470), '#ffffff', lw=8); T.shape(ellipse_pts(x, 790, 84, 84, 30), col, lw=8)
        T.flat(rect(x - 26, 380 + 280*k, 52, 360 - 280*k), col); label(c, nm, x, 220, 76, col, 0, 1.0)
        label(c, '%d°' % round(v0 + (-40 - v0)*k), x + (-210 if x < 900 else 210), 650, 120, '#ffffff', 0, 1.0)
    if u > 1.9: label(c, '=', W/2, 560, 220, GOLD, 0, back((u - 1.9)/0.3, 1.8))
def sh_a10(T, t, t0):
    u = t - t0; c = T.c; stat_bg(T, t, u, '#2a1f4a', '#3a2e63')
    nova_at(T, t, 520, 1090, 1.0, sm=0.9); wkiko(T, t, 1400, 1100, 1.0, shiver=False, ice=False, sm=1.0, armF=((-190, -230), 10), armB=((190, -230), -10))
    label(c, 'TWINS!', W/2, 240, 170, GOLD, -0.04, back((u - 0.4)/0.3, 1.7)); label(c, '-40 = -40', W/2, 400, 100, '#ffffff', 0, back((u - 0.7)/0.3, 1.5))

# ---------------------------------------------------------------- chapter 3
def market(T, t, u):
    city_bg(T, t); block(T, 60, 800, 300, 330, '#9fd0a0'); block(T, 1500, 800, 330, 420, '#e8c05a')
    T.shape([(330, 330), (1590, 330), (1660, 440), (260, 440)], '#ff5a6a', lw=8)
    for i in range(7): T.flat([(330 + i*180, 334), (420 + i*180, 334), (410 + i*186, 436), (300 + i*186, 436)], '#ffffff', 0.85)
    for x in (310, 1610): T.stroke([(x, 440), (x, 900)], lw=16, col='#8a5a3a')
    for i in range(9): fish(T, 440 + i*130, 790 - 6*(i % 2), 1.05 + 0.08*(i % 3), ('#8fb4cc', '#c9a0a0', '#9fc8b0')[i % 3])
    T.shape(rect(280, 780, 1360, 130), '#a86a3a', shadow='#7d4b26', shade_dir=(0, 1), lw=8)
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.015*u); market(T, t, u); flakes(T, t, 40)
    cam(T, 960, 540, 1.0); label(c, 'FROZEN SOLID', 640, 220, 110, ICE, -0.03, back((u - 0.8)/0.3, 1.6))
    if u > 3.6: label(c, 'NO FREEZER NEEDED!', W/2, 620, 110, GOLD, -0.03, back((u - 3.6)/0.3, 1.6))
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.01*u); market(T, t, u); T.stroke([(600, 900), (600, 720)], lw=22, col='#e8c890'); fish(T, 600, 740, 1.9)
    wkiko(T, t, 1260, 1190, 1.25, sm=1.0, er=56, armF=((380, -190), -20)); label(c, 'FISH POPSICLES!', 900, 190, 120, PINK, -0.03, back((u - 0.2)/0.3, 1.6))
def stilt_scene(T, t, u, zoom=1.0):
    city_bg(T, t); block(T, 420, 880, 520, 400, '#f28a6a', 170); block(T, 1180, 880, 460, 330, '#7fb8d8', 170)
def sh_b3(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560 + 40*ease(u/2), 1.0 + 0.10*ease(u/2)); stilt_scene(T, t, u); flakes(T, t, 36)
    cam(T, 960, 540, 1.0); label(c, 'STILTS', 300, 790, 110, GOLD, -0.05, back((u - 1.5)/0.3, 1.6))
    if u > 1.5:
        for x in (410, 1120): T.stroke([(x, 800), (x + 110, 800)], lw=16, col=GOLD); T.shape([(x + 105, 770), (x + 105, 830), (x + 150, 800)], GOLD, lw=6)
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); city_bg(T, t)
    block(T, 230, 780, 560, 380, '#ff8ab8', 0)
    for x in (300, 700):
        sway = 4*math.sin(t*5)
        T.shape([(x - 60 + sway, 780), (x + 70 + sway, 780), (x + 90, 850), (x + 20, 850), (x - 30, 815), (x - 40, 900), (x - 60, 900)], '#ff2d55', lw=8)
    eyes2(T, 510, 560, 2.2, False, 40, 16); T.stroke([(460, 640), (510, 668), (560, 640)], lw=12, col=INK)
    wkiko(T, t, 1400, 1180, 1.2, shiver=False, sm=0.9, er=54, armF=((230, -160), -20)); label(c, 'HIGH HEELS?!', 900, 190, 130, PINK, -0.04, back((u - 0.3)/0.3, 1.6))
def ground_cut(T, t, melt=0.0):
    city_bg(T, t); T.shape(rect(-500, 620, 3000, 130), '#8a6a4a', lw=8); T.shape(rect(-500, 740, 3000, 800), '#6f8fb8', lw=8)
    _r = random.Random(4)
    for i in range(46): T.shape(ellipse_pts(_r.uniform(0, 1920), _r.uniform(780, 1060), _r.uniform(14, 34), _r.uniform(9, 18), 12), ['#bfe4ff', '#8a7a6a', '#e4f4ff'][i % 3], lw=4)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.01*u); ground_cut(T, t); block(T, 300, 624, 420, 250, '#f28a6a', 80); block(T, 1200, 624, 420, 200, '#e8c05a', 80)
    label(c, 'PERMAFROST', W/2, 870, 150, ICE, -0.02, back((u - 2.4)/0.3, 1.6)); label(c, 'FROZEN ALL YEAR', W/2, 200, 92, '#ffffff', 0, back((u - 0.8)/0.3, 1.5))
def sh_b6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); ground_cut(T, t); k = ease((u - 2.6)/2.2); m = ease((u - 0.8)/2.0)
    T.shape(ellipse_pts(960, 690 + 60*m, 360*m + 10, 130*m + 10, 40), '#6a4a3a', lw=7)
    for i in range(4):
        x = 800 + i*110; T.stroke([(x + 12*math.sin(j*1.4 + t*4), 640 + j*26) for j in range(6)], lw=12, col='#ff5a3d', alpha=m)
    block(T, 730, 626 + 110*k, 440, 320, '#f28a6a', 0, 0.16*k)
    label(c, 'WARM HOUSE', 420, 250, 84, ORNG, -0.03, back((u - 0.2)/0.3, 1.5))
    if u > 3.4: label(c, 'UH-OH...', 1500, 400, 130, PINK, 0.05, back((u - 3.4)/0.3, 1.7))
def sh_b7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); ground_cut(T, t); block(T, 660, 624, 600, 300, '#f28a6a', 150)
    for i in range(8):
        x = ((t*700 + i*330) % 2500) - 300; y = 510 + (i % 3)*38; T.stroke([(x, y), (x + 90, y - 8), (x + 190, y)], lw=10, col='#bfe8ff')
    label(c, 'COLD AIR FLOWS UNDER', W/2, 860, 92, ICE, -0.02, back((u - 1.4)/0.3, 1.5))

# ---------------------------------------------------------------- chapter 4
def sh_c1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.015*u); village(T, t); flakes(T, t, 50)
    cam(T, 960, 540, 1.0); label(c, 'OYMYAKON', W/2, 250, 170, GOLD, -0.03, back((u - 3.6)/0.3, 1.6)); label(c, '~500 PEOPLE', W/2, 400, 76, '#ffffff', 0, back((u - 2.4)/0.3, 1.5), FONT, 9)
sh_c2 = rung('-68°C', '1933  (-90°F)', -68, -40, lambda T, t, u: (log_house(T, 420, 900, 1.2, t), log_house(T, 1010, 880, 0.9, t + 1), flakes(T, t, 40)), lambda T, t: snowhills(T, t, '#1a2a60', '#b8a8e0'), ty=240)
def lashes(T, x, y, s, k):
    for sx in (-1, 1):
        for i in range(5): a = -0.9 + i*0.45; T.stroke([(x + sx*110*s + 72*s*math.sin(a), y - 62*s*math.cos(a)), (x + sx*110*s + (72 + 46*k)*s*math.sin(a), y - (62 + 50*k)*s*math.cos(a))], lw=11*s, col='#ffffff')
def sh_c3(T, t, t0):
    """extreme close-up: an eye icing over"""
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.02*u); T.flat(rect(-500, -500, 3000, 2200), '#ffd8b0')
    k = ease((u - 0.6)/2.0); x, y = 960, 620
    T.shape(ellipse_pts(x, y, 330, 250, 50), '#ffffff', lw=14); T.shape(ellipse_pts(x + 20*math.sin(t), y + 10, 130, 130, 40), '#7a4a2a', lw=9); T.dot(x + 20*math.sin(t), y + 10, 66, INK); T.dot(x + 44, y - 40, 26, '#ffffff')
    T.shape(ellipse_pts(x, y, 336, 256, 40, math.pi*1.02, math.pi*1.98) + [(x + 330, y - 60), (x, y - 170), (x - 330, y - 60)], '#f2b98a', lw=12)
    for i in range(11):
        a = -1.25 + i*0.25; p0 = (x + 336*math.sin(a), y - 256*math.cos(a)); p1 = (x + 440*math.sin(a), y - 370*math.cos(a))
        T.stroke([p0, p1], lw=18, col='#3a2418')
        if k > 0.02:
            T.stroke([p0, (p0[0] + (p1[0] - p0[0])*k, p0[1] + (p1[1] - p0[1])*k)], lw=24, col='#e8f8ff')
            if k > 0.6: T.dot(p1[0], p1[1], 17*k, '#ffffff')
    label(c, 'FROZEN LASHES!', W/2, 150, 120, SKYB, -0.02, back((u - 1.8)/0.3, 1.6)); flakes(T, t, 30, 120, 60)
def sh_c4(T, t, t0):
    cold_close(lambda T, t: village(T, t), "CAN'T BLINK!", SKYB, None, er=66, brow=1.0, o=0.6, sm=0.4)(T, t, t0)
def sh_c5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.012*u); snowhills(T, t, '#2a3f80', '#f0b8c8'); log_house(T, 380, 860, 1.0, t); pine(T, 1750, 830, 1.2); car(T, 1080, 920, 1.35, t); flakes(T, t, 40)
    label(c, 'ENGINE: ALWAYS ON', W/2, 200, 110, GOLD, -0.03, back((u - 0.8)/0.3, 1.6))
    if u > 3.6: label(c, 'OR IT MAY NOT RESTART', W/2, 340, 70, '#ffffff', 0, back((u - 3.6)/0.3, 1.5), FONT, 9)
def school(T, x, y, s):
    T.shape(rect(x - 330*s, y - 260*s, 660*s, 260*s), '#e86a5a', shadow='#b84a3c', shade_dir=(0, 1), shade_w=0.2, lw=8); T.shape([(x - 370*s, y - 256*s), (x, y - 430*s), (x + 370*s, y - 256*s)], '#ffffff', lw=8)
    T.shape(rect(x - 60*s, y - 140*s, 120*s, 140*s), '#7a3b2e', lw=7); T.shape(ellipse_pts(x, y - 320*s, 46*s, 46*s, 24), '#ffd43b', lw=6)
    for dx in (-270, -170, 110, 210): T.shape(rect(x + dx*s, y - 190*s, 70*s, 80*s), '#ffe9a0', lw=6)
def sh_c6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.01*u); snowhills(T, t, '#2a3f80', '#f0b8c8'); school(T, 700, 880, 1.25); flakes(T, t, 40)
    for i in range(3): kx = 1180 + i*170 - 36*u; draw_kiko(T, dict(t=t + i, x=kx, y=930, s=0.36, face=-1, look=(-0.6, 0), brow=0.5, sm=0.6, er=44)) if i == 0 else person_icon(T, kx, 870, 2.0, [PINK, SKYB][i - 1])
    cam(T, 960, 540, 1.0); label(c, 'SCHOOL: OPEN', 620, 190, 110, MINT, -0.03, back((u - 0.4)/0.3, 1.6))
    if u > 2.4: label(c, 'UNTIL -52°C!', 1420, 400, 120, ICE, 0.03, back((u - 2.4)/0.3, 1.7))
def rainwin(T, t, u):
    T.shape(rect(1290, 160, 320, 240), '#8fa6bf', lw=8)
    for i in range(10): yy = 170 + ((t*120 + i*47) % 210); T.stroke([(1310 + i*30, yy), (1306 + i*30, yy + 18)], lw=5, col='#dff6ff')
sh_c7 = kiko_r(rainwin, 'A DRIZZLE!', SKYB, brow=0.9, sm=-0.6, o=0.9, er=58)
def spring(T, t, u):
    snowhills(T, t, '#2a3f80', '#f0b8c8'); log_house(T, 360, 830, 0.8, t); pine(T, 1700, 810, 1.1)
    T.shape(ellipse_pts(1040, 930, 520, 96, 50), '#2f9fd8', shadow='#1f6fb0', shade_dir=(0, 1), lw=8)
    for i in range(6): T.stroke([(700 + i*120, 920 + 8*math.sin(t*2 + i)), (740 + i*120, 912 + 8*math.sin(t*2 + i)), (780 + i*120, 920 + 8*math.sin(t*2 + i))], lw=6, col='#bff0ff')
    for i in range(9):
        ph = (t*0.35 + i/9) % 1; T.shape(ellipse_pts(640 + i*95 + 20*math.sin(t + i), 900 - 260*ph, 30 + 50*ph, 24 + 40*ph, 18), '#ffffff', lw=0, alpha=0.6*(1 - ph), line=False)
def sh_c8(T, t, t0):
    u = t - t0; c = T.c; stat_bg(T, t, u, '#14264f', '#1f3566')
    T.shape(rot(rect(360, 330, 1200, 340), 960, 500, -0.02), '#a86a3a', shadow='#7d4b26', shade_dir=(0, 1), shade_w=0.15, lw=10)
    for x in (560, 1360): T.stroke([(x, 670), (x, 1000)], lw=34, col='#8a5a3a')
    label(c, 'OYMYAKON', W/2, 420, 140, '#ffffff', -0.02, 1.0); icicles(T, 960, 664, 1.4, 11, 780)
    if u > 2.6: label(c, '"WATER THAT DOESN\'T FREEZE"', W/2, 570, 72, SKYB, -0.02, back((u - 2.6)/0.3, 1.5))
def sh_c9(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.015*u); spring(T, t, u); label(c, 'A WARM SPRING!', W/2, 220, 120, GOLD, -0.03, back((u - 0.4)/0.3, 1.6))
def sh_c10(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); spring(T, t, u); wkiko(T, t, 1060, 1130, 1.05, shiver=False, sm=1.0, closed=True, armF=((-200, -230), 10), armB=((200, -230), -10))
    label(c, 'BEST JOKE IN SIBERIA', W/2, 190, 110, PINK, -0.03, back((u - 0.5)/0.3, 1.6))

# ---------------------------------------------------------------- chapter 5
def trophy(T, x, y, s):
    T.shape([(x - 110*s, y - 330*s), (x + 110*s, y - 330*s), (x + 80*s, y - 150*s), (x - 80*s, y - 150*s)], GOLD, shadow='#e0a020', lw=8); T.shape(rect(x - 22*s, y - 150*s, 44*s, 80*s), GOLD, lw=7); T.shape(rect(x - 100*s, y - 70*s, 200*s, 70*s), '#7a3b2e', lw=8)
    for sx in (-1, 1): T.stroke([(x + sx*106*s, y - 300*s), (x + sx*180*s, y - 280*s), (x + sx*150*s, y - 200*s), (x + sx*90*s, y - 190*s)], lw=14*s, col='#e0a020')
def sh_d1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.01*u); snowhills(T, t, '#1f3a7a', '#f0c8d8'); log_house(T, 420, 880, 1.0, t); pine(T, 1620, 850, 1.3); trophy(T, 1000, 900, 1.15)
    icicles(T, 1000, 520, 1.2, 6, 200); label(c, '100+ YEARS', W/2, 250, 150, GOLD, -0.03, back((u - 0.6)/0.3, 1.6)); label(c, 'NORTHERN COLD RECORD: SIBERIA', W/2, 400, 64, '#ffffff', 0, back((u - 2.0)/0.3, 1.5), FONT, 9)
def sh_d2(T, t, t0):
    u = t - t0; c = T.c; stat_bg(T, t, u, '#2a1f4a', '#3a2e63')
    _r = random.Random(6)
    for i in range(5):
        T.shape(rot(rect(260 + i*280, 340 + 40*(i % 2), 260, 400), 400 + i*280, 540, -0.08 + 0.05*i), '#fff8e0', lw=7)
        for j in range(7): label(c, '-%d.%d' % (_r.randint(30, 66), _r.randint(0, 9)), 390 + i*280, 400 + 40*(i % 2) + j*48, 34, '#5a5a7a', -0.08 + 0.05*i, 1.0, FONT, 1)
    k = ease((u - 0.4)/3.0); gx, gy = 380 + 900*k, 470 + 90*math.sin(k*9)
    T.stroke([(gx + 100, gy + 100), (gx + 220, gy + 230)], lw=34, col='#7a3b2e'); T.shape(ellipse_pts(gx, gy, 150, 150, 40), '#dff6ff', lw=16, alpha=0.5)
    label(c, '2020: WEATHER DETECTIVES', W/2, 210, 96, GOLD, -0.02, back((u - 0.4)/0.3, 1.5))
    if u > 3.6: label(c, '-69.6!', gx, gy, 96, PINK, 0, back((u - 3.6)/0.3, 1.8))
def robot_stn(T, x, y, s, t, happy=True):
    for dx in (-110, 110): T.stroke([(x, y - 250*s), (x + dx*s, y)], lw=14*s, col='#5a607a')
    T.stroke([(x, y - 250*s), (x, y - 520*s)], lw=14*s, col='#5a607a'); a = t*5
    for j in range(3): T.stroke([(x, y - 520*s), (x + 80*s*math.cos(a + j*2.1), y - 520*s + 16*s*math.sin(a + j*2.1))], lw=8*s); T.dot(x + 80*s*math.cos(a + j*2.1), y - 520*s + 16*s*math.sin(a + j*2.1), 20*s, '#ff5a6a')
    T.shape(rect(x - 100*s, y - 400*s, 200*s, 170*s), '#f2f5fb', shadow='#c8d2e4', lw=8*s); eyes2(T, x, y - 330*s, 1.6*s, (t % 3) < 0.15, 30, 12); T.stroke([(x - 30*s, y - 286*s), (x, y - 272*s), (x + 30*s, y - 286*s)], lw=8*s, col=INK)
    T.shape(rect(x + 112*s, y - 380*s, 110*s, 80*s), '#3a6ab0', lw=7*s)
sh_d3 = rung('-69.6°C', 'GREENLAND, 1991 (-93°F)', -69.6, -68, lambda T, t, u: (robot_stn(T, 700, 930, 1.05, t), flakes(T, t, 60, 100, 300), wind(T, t, 10)), lambda T, t: plateau(T, t, True, 760), ty=190, size=160)
sh_d4 = kiko_r(lambda T, t, u: trophy(T, 1450, 420, 0.62), 'LOST FOR ~30 YEARS?!', GOLD, brow=0.9, sm=-0.6, o=0.9, er=58, armF=((-60, -260), 10), armB=((60, -260), -10))
def sh_d5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.012*u); plateau(T, t, False, 720); flakes(T, t, 50, 90, 200)
    for x in (900, 1120): T.shape(ellipse_pts(x, 880, 34, 14, 18), '#b8d2ea', lw=5)
    for i in range(10): T.stroke([(1010 + 110*math.cos(i*0.63), 780 - 130 + 150*math.sin(i*0.63)), (1010 + 110*math.cos(i*0.63 + 0.35), 780 - 130 + 150*math.sin(i*0.63 + 0.35))], lw=7, col='#7fa8d8')
    label(c, 'GONE!', 1010, 300, 150, PINK, -0.04, back((u - 0.9)/0.3, 1.7))
def hwprop(T, t, u):
    T.shape(rot(rect(1330, 150, 250, 330), 1455, 315, 0.06), '#fff8e0', lw=7)
    for i in range(5): T.stroke([(1365, 210 + i*44), (1540 - 30*(i % 2), 214 + i*44)], lw=6, col='#3a3f8f')
    label(T.c, 'A+?', *T.xf((1500, 430)), 90, PINK, -0.1, back((u - 0.8)/0.3, 1.6))
sh_d6 = kiko_r(hwprop, 'CHECK YOUR HOMEWORK!', GOLD, brow=0.8, sm=0.9, er=50)
def sh_rehook(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); ice_wall(T, t, 330); plateau_strip(T, t)
    k = ease((u - 2.6)/1.4)
    T.glow(960, 850, 380, '#4fd8ff', ((1.5, 0.12*k), (1.15, 0.2*k)), sy=0.3); T.flat(ellipse_pts(960, 860, 560, 90, 40), '#0a2a5a', 0.75*k)
    label(c, 'THE WEIRDEST PART IS COMING...', 800, 200, 78, GOLD, -0.02, back((u - 0.2)/0.3, 1.5))
    if k > 0.1: label(c, '?', 960, 640, 280, PINK, 0.1*math.sin(t*4), back((u - 3.0)/0.3, 1.7))
    if u > 5.2: label(c, "IT ISN'T FROZEN", W/2, 890, 100, '#ffffff', 0, back((u - 5.2)/0.3, 1.5))
def plateau_strip(T, t):
    grad(T, '#060a24', '#2d4a9a', 330) if False else None
    T.flat(rect(-500, -500, 3000, 830), '#101a4a')
    for (x, y, r, ph) in STARS[:60]: T.dot(x, y*0.28, r*0.6, '#ffffff')
    T.stroke([(-100, 330), (2020, 330)], lw=9); station(T, 1640, 334, 0.42)

# ---------------------------------------------------------------- chapter 6
sh_e1 = cold_close(DAY, 'NORTH POLE?', SKYB, lambda T, t, u: globe_s(T, 500, 660, 230, t, False), brow=0.4, sm=0.1)
def sh_e2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); space_bg(T, t)
    globe_s(T, 520, 540, 270, t, False); globe_s(T, 1400, 540, 270, t, True)
    label(c, 'NORTH POLE', 520, 200, 80, SKYB, 0, back((u - 0.4)/0.3, 1.5)); label(c, 'SOUTH POLE', 1400, 200, 80, PINK, 0, back((u - 0.8)/0.3, 1.5))
    if u > 3.0: label(c, '-40°C', 520, 560, 150, '#ffffff', -0.03, back((u - 3.0)/0.3, 1.7))
    if u > 5.2: label(c, '-60°C', 1400, 560, 180, GOLD, -0.03, back((u - 5.2)/0.3, 1.8))
    label(c, 'WINTER AVERAGE', W/2, 900, 66, '#ffffff', 0, back((u - 2.2)/0.3, 1.5), FONT, 9)
sh_e3 = cold_close(NIGHT, "THEY'RE BOTH POLES!", PINK, None, brow=-0.5, sm=-0.6, armF=((-200, -200), 10), armB=((200, -200), -10))
def sh_e4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#4f7fd0', '#dff2ff', 440)
    T.flat(rect(-500, 470, 3000, 900), '#1f6fc0'); [T.flat(rect(-500, 560 + i*130, 3000, 132), mixc('#1f6fc0', '#0a2a60', i/4)) for i in range(5)]
    for i in range(5): T.shape(rect(-40 + i*410, 420 + 5*math.sin(t + i), 380, 90), '#f2faff', shadow='#bfdcf4', shade_dir=(0, 1), shade_w=0.3, lw=7)
    for i in range(7):
        x = 220 + i*250; ph = (t*0.6 + i*0.21) % 1; T.stroke([(x + 14*math.sin(j*1.3 + t*3), 860 - ph*120 - j*24) for j in range(6)], lw=14, col='#ff8a3d', alpha=ease((u - 3.4)/0.6)*(1 - 0.6*ph))
    label(c, '1. OCEAN UNDER THE ICE', W/2, 250, 96, GOLD, -0.02, back((u - 0.4)/0.3, 1.5))
    if u > 3.2: label(c, 'SEA: ABOUT -2°C', W/2, 660, 100, '#ffffff', 0, back((u - 3.2)/0.3, 1.5))
    if u > 5.4: label(c, 'LIKE A HEATER', W/2, 850, 92, ORNG, -0.02, back((u - 5.4)/0.3, 1.5))
def icemount(T, t, u, kiko=True):
    grad(T, '#3a6fc8', '#dff2ff'); pk = [(120, 960), (420, 560), (760, 340), (1180, 340), (1540, 580), (1820, 960)]
    T.shape(pk, '#f4faff', shadow='#bcd6f0', shade_dir=(1, 0.4), shade_w=0.25, lw=8); T.shape([(120, 960), (500, 900), (960, 860), (1440, 905), (1820, 960), (1820, 1200), (120, 1200)], '#7a6a5a', lw=8); T.shape(rect(-500, 960, 3000, 400), '#2a6fc0', lw=8)
    if kiko: wkiko(T, t, 980, 372, 0.42)
def sh_e5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); icemount(T, t, u)
    k = ease((u - 2.6)/1.6); T.stroke([(1640, 950), (1640, 950 - 540*k)], lw=14, col=GOLD); T.shape([(1605, 955 - 540*k), (1675, 955 - 540*k), (1640, 900 - 540*k)], GOLD, lw=6)
    label(c, '%s M HIGH' % '{:,}'.format(int(2800*k)), 1560, 270, 92, GOLD, 0, back((u - 2.4)/0.3, 1.5))
    label(c, '2. LAND + ICE', 500, 250, 96, '#ffffff', -0.03, back((u - 0.4)/0.3, 1.5)); label(c, 'ROCK', 960, 900, 54, '#ffffff', 0, 1.0, FONT, 8)
def sh_e6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); icemount(T, t, u, False)
    for i, (y, txt, col) in enumerate(((840, 'COLD', '#ffffff'), (660, 'COLDER', ICE), (430, 'COLDEST', SKYB))):
        label(c, txt, 960, y, 80 + 22*i, col, 0, back((u - 0.4 - i*0.9)/0.3, 1.6))
    label(c, 'HIGHER = COLDER', W/2, 190, 110, GOLD, -0.02, back((u - 0.2)/0.3, 1.5))
def sh_e7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); sw = 3.9
    if u < sw:
        plateau(T, t, True, 760); label(c, '3. NO SUN FOR MONTHS', W/2, 230, 100, GOLD, -0.02, back((u - 0.4)/0.3, 1.5)); wkiko(T, t, 960, 1010, 0.62, look=(0, -0.8))
    else:
        plateau(T, t, False, 700); T.glow(330, 230, 100, '#ffd43b', ((1.8, 0.2), (1.3, 0.3))); T.shape(ellipse_pts(330, 230, 100, 100, 40), '#ffd43b', lw=8)
        for i in range(4):
            k = ((t*0.8 + i*0.25) % 1); p0, p1, p2 = (430 + i*30, 300), (900 + i*120, 790), (1420 + i*120, 250)
            T.stroke([p0, p1, p2], lw=12, col='#ffe08a', alpha=0.9); f = k*2; q = (p0[0] + (p1[0] - p0[0])*f, p0[1] + (p1[1] - p0[1])*f) if f < 1 else (p1[0] + (p2[0] - p1[0])*(f - 1), p1[1] + (p2[1] - p1[1])*(f - 1)); T.dot(q[0], q[1], 18, '#ffffff')
        label(c, 'SUNLIGHT BOUNCES OFF', W/2, 870, 92, '#3a8fd8', 0, back((u - sw - 0.4)/0.3, 1.5))
sh_e8 = cold_close(NIGHT, 'LIGHTS OFF!', GOLD, None, sm=0.6, brow=0.7, look=(-0.4, -0.7))
def sh_p1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.015*u); plateau(T, t, True, 700); flakes(T, t, 60, 100, 160)
    for (x, s) in ((330, 1.2), (1590, 1.25)): epenguin(T, t + x, x, 900, s, True, ((t + x) % 3) < 0.16, math.sin(t*2 + x)*0.5)
    epenguin(T, t, 960, 960, 1.75, True, (t % 2.8) < 0.15, math.sin(t*2)*0.4)
    label(c, 'EMPEROR DADS', W/2, 190, 130, GOLD, -0.03, back((u - 1.8)/0.3, 1.6))
def sh_p2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.08 - 0.015*u); plateau(T, t, True, 560); huddle(T, t, u); flakes(T, t, 70, 120, 300); wind(T, t, 12)
    label(c, 'BELOW -50°C', W/2, 190, 130, ICE, -0.03, back((u - 0.8)/0.3, 1.6))
    if u > 3.8: label(c, 'UP TO 10 PER SQUARE METRE', W/2, 320, 70, '#ffffff', 0, back((u - 3.8)/0.3, 1.5), FONT, 9)
def sh_p3(T, t, t0):
    u = t - t0; c = T.c; w = ease((u - 0.6)/1.4); cam(T, 960, 560, 1.0 + 0.05*w); plateau(T, t, True, 560); huddle(T, t, u, w*1.6)
    T.flat(rect(-500, -500, 3000, 2500), '#ff6a2a', 0.13*w); label(c, '37°C INSIDE!', W/2, 210, 150, ORNG, -0.03, back((u - 1.8)/0.3, 1.7))
def sh_p4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-500, -500, 3000, 2500), '#c98a52'); [T.stroke([(-100, i*110), (2100, i*110)], lw=6, col='#a66a38') for i in range(12)]
    for (x, s) in ((420, 1.5), (960, 1.6), (1500, 1.5)):
        epenguin(T, t, x, 1010, s, False, True); T.shape([(x - 78*s, 1010 - 352*s), (x + 78*s, 1010 - 352*s), (x + 58*s, 1010 - 400*s), (x - 58*s, 1010 - 400*s)], '#ffffff', lw=7)
    for i in range(12): ph = (t*0.3 + i/12) % 1; T.shape(ellipse_pts(100 + i*160, 900 - 800*ph, 70 + 60*ph, 50 + 40*ph, 18), '#ffffff', lw=0, alpha=0.35*(1 - ph), line=False)
    label(c, 'PENGUIN SAUNA!', W/2, 200, 150, GOLD, -0.03, back((u - 0.2)/0.3, 1.7))
def sh_p5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); stat_bg(T, t, 0, '#24407a', '#2f5090')
    for r_, n, col in ((90, 1, 0), (230, 7, 0), (380, 13, 0)):
        for i in range(n):
            a = i*2*math.pi/n + t*0.12*(1 if r_ > 300 else -1); x, y = 960 + (r_ if n > 1 else 0)*math.cos(a), 560 + (r_ if n > 1 else 0)*0.82*math.sin(a)
            T.shape(ellipse_pts(x, y, 62, 62, 24), '#262a40', lw=6); T.shape(ellipse_pts(x, y + 12, 34, 30, 20), '#fff8ea', lw=0, line=False); T.shape([(x - 9, y + 26), (x + 9, y + 26), (x, y + 44)], ORNG, lw=3)
    k = (u*0.28) % 1; a = 2.6 + 1.3*k; rr = 520*(1 - ease(k)) + 20; x, y = 960 + rr*math.cos(a), 560 + rr*0.82*math.sin(a)
    T.shape(ellipse_pts(x, y, 70, 70, 24), mixc('#4fb0ff', '#ff7a3d', ease(k)), lw=8); eyes2(T, x, y - 12, 1.4, False, 18, 9)
    label(c, 'EVERYONE GETS A TURN', W/2, 165, 96, GOLD, -0.02, back((u - 1.6)/0.3, 1.5))
sh_p6 = cold_close(NIGHT, 'SHARING IS WARMING!', ORNG, lambda T, t, u: (epenguin(T, t, 420, 960, 1.25), epenguin(T, t, 700, 970, 1.25)), sm=1.0, brow=0.8, shiver=False)

# ---------------------------------------------------------------- chapter 7
def sh_v1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 0.9 + 0.05*ease(u/5)); plateau(T, t, True, 720); station(T, 960, 830, 1.15); flakes(T, t, 50, 80, 160)
    cam(T, 960, 540, 1.0); label(c, 'VOSTOK STATION', W/2, 240, 130, GOLD, -0.03, back((u - 4.0)/0.3, 1.6))
sh_v2 = rung('-89.2°C', 'JULY 21, 1983 (-128.6°F)', -89.2, -69.6, lambda T, t, u: (station(T, 700, 900, 1.0), flakes(T, t, 50, 90, 200)), lambda T, t: plateau(T, t, True, 760), ty=210, size=170)
def sh_v3(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0 + 0.01*u); plateau(T, t, True, 760); trophy(T, 960, 920, 1.3); icicles(T, 960, 498, 1.4, 7, 200); flakes(T, t, 50)
    label(c, 'COLDEST AIR EVER MEASURED', W/2, 240, 100, GOLD, -0.02, back((u - 0.4)/0.3, 1.6)); label(c, 'THE OFFICIAL WORLD RECORD', W/2, 360, 62, '#ffffff', 0, back((u - 1.2)/0.3, 1.5), FONT, 9)
def sh_v4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); sky_b = grad(T, '#4fb0ff', '#fff2c8', 700); T.shape(rect(-500, 760, 3000, 700), '#f0d08a', lw=8); T.glow(340, 260, 110, '#ffd43b', ((1.6, 0.2),)); T.shape(ellipse_pts(340, 260, 110, 110, 40), '#ffd43b', lw=8)
    T.stroke([(620, 900), (620, 430)], lw=18, col='#ffffff'); T.shape([(360, 500), (430, 400), (620, 350), (810, 400), (880, 500)], PINK, lw=8)
    kiko_at(T, t, 1320, 1200, 1.3, brow=0.9, o=0.7, er=60, sm=-0.4); label(c, 'JULY = SUMMER?', 1000, 190, 120, GOLD, -0.03, back((u - 0.5)/0.3, 1.6))
def sh_v5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); space_bg(T, t); T.glow(170, 540, 170, '#ffd43b', ((1.7, 0.2), (1.3, 0.3))); T.shape(ellipse_pts(170, 540, 170, 170, 40), '#ffd43b', lw=8)
    x, y, r = 1120, 560, 300; T.glow(x, y, r, '#7fd0ff', ((1.15, 0.2),)); T.shape(ellipse_pts(x, y, r, r, 60), '#2f7fe0', lw=8)
    ta = 0.41; T.shape(ellipse_pts(x - 60, y - 60, 90, 70, 24), '#5fc06a', lw=6); T.shape(ellipse_pts(x - 30, y + 80, 56, 80, 24), '#5fc06a', lw=6)
    dx, dy = -math.sin(ta), math.cos(ta)
    T.shape(rot(ellipse_pts(x, y + r*0.86, r*0.48, r*0.15, 30), x, y, ta), '#ffffff', lw=6)
    T.flat([(x + r*1.0*math.cos(a), y + r*1.0*math.sin(a)) for a in [-math.pi/2 + i*math.pi/30 for i in range(31)]], '#060a24', 0.6)
    T.stroke(rot([(x, y - r*1.28), (x, y - r)], x, y, ta), lw=14, col='#ffffff'); T.stroke(rot([(x, y + r), (x, y + r*1.28)], x, y, ta), lw=14, col='#ffffff')
    for i in range(5): T.stroke([(370, 340 + i*100), (640, 340 + i*100)], lw=9, col='#ffe08a')
    label(c, 'NORTH: SUMMER', 1500, 220, 80, GOLD, 0, back((u - 1.4)/0.3, 1.5)); label(c, 'SOUTH: WINTER', 1480, 900, 80, ICE, 0, back((u - 3.0)/0.3, 1.5))
def sh_v6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 560, 1.0 + 0.012*u); plateau(T, t, True, 700); station(T, 960, 800, 1.1); flakes(T, t, 40)
    for i in range(12): person_icon(T, 300 + i*120, 890, 1.5, [PINK, SKYB, GOLD, MINT][i % 4]) if u > 0.6 + i*0.12 else None
    cam(T, 960, 540, 1.0); label(c, 'ABOUT 12 PEOPLE', W/2, 180, 120, GOLD, -0.03, back((u - 1.0)/0.3, 1.6))
    if u > 3.4: label(c, 'NO SUNRISE FOR MONTHS', W/2, 310, 72, '#ffffff', 0, back((u - 3.4)/0.3, 1.5), FONT, 9)
def sh_v7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-500, -500, 3000, 2500), '#7a4a3a'); [T.stroke([(-100, i*120), (2100, i*120)], lw=6, col='#5e3628') for i in range(9)]
    T.shape(rect(260, 190, 420, 300), '#0b1440', lw=14); [T.dot(290 + (i*67) % 370, 210 + (i*41) % 260, 5, '#ffffff') for i in range(14)]
    T.shape(rect(-100, 850, 2200, 400), '#4a5a9a', lw=8)
    for (x, col) in ((420, SKYB), (1450, GOLD)): T.shape([(x - 260, 960), (x - 250, 840), (x + 250, 830), (x + 270, 960)], col, shadow=mixc(col, '#000000', 0.25), lw=8)
    kiko_at(T, t, 1080, 1180, 1.15, sm=0.8, brow=0.6); label(c, 'SLEEPOVER: 9 MONTHS!' if False else 'ONE LONG SLEEPOVER!', W/2 + 240, 220, 100, PINK, -0.03, back((u - 0.4)/0.3, 1.6))

# ---------------------------------------------------------------- chapter 8
def sh_w1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); space_bg(T, t); globe_s(T, 960, 1150, 620, t, True); k = u/6; sat(T, 360 + 900*k, 480 - 70*math.sin(k*3), 1.15, 0.1)
    label(c, 'LOOK FROM SPACE', W/2, 180, 120, GOLD, -0.03, back((u - 4.0)/0.3, 1.6))
def sh_w2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); plateau(T, t, True, 640); x = 500 + 60*math.sin(t*0.6); sat(T, x, 240, 0.9, 0.1)
    T.flat([(x - 20, 320), (x + 20, 320), (x + 330, 960), (x - 250, 960)], '#5fffc0', 0.18 + 0.06*math.sin(t*6))
    for i in range(6): T.shape(ellipse_pts(180 + i*150, 860 + (i % 3)*50, 60, 18, 24), '#3a5fd0', lw=5)
    gauge(T, c, 1560, -98, -89.2, (u - 4.0)/1.6)
    if u > 4.6: label(c, '-98°C', 1060, 480, 190, GOLD, -0.04, back((u - 4.6)/0.3, 1.8)); label(c, '(-144°F)', 1060, 610, 72, '#ffffff', 0, back((u - 4.9)/0.3, 1.5), FONT, 9)
sh_w3 = cold_close(NIGHT, 'COLDER THAN THE RECORD?!', PINK, None, o=0.9, er=66, brow=1.0)
def sh_w4(T, t, t0):
    u = t - t0; c = T.c; stat_bg(T, t, u, '#14264f', '#1f3566')
    for (x, nm, col, v) in ((520, 'AIR: -89.2', GOLD, 0), (1400, 'SNOW: -98', ICE, 1)):
        T.shape(rect(x - 330, 300, 660, 460), '#0f1c48', lw=8)
        if v == 0: T.stroke([(x, 740), (x, 470)], lw=14, col='#ffffff'); T.shape(rect(x - 80, 380, 160, 130), '#ffffff', lw=7); [T.stroke([(x - 70, 405 + j*26), (x + 70, 405 + j*26)], lw=5) for j in range(4)]
        else: T.shape([(x - 326, 640), (x - 100, 600), (x + 120, 640), (x + 326, 606), (x + 326, 756), (x - 326, 756)], '#e8f4ff', lw=7); sat(T, x, 400, 0.62, 0.0); T.flat([(x - 10, 460), (x + 10, 460), (x + 120, 640), (x - 120, 640)], '#5fffc0', 0.3)
        label(c, nm, x, 850, 84, col, 0, back((u - 0.5 - 1.6*v)/0.3, 1.5))
    label(c, 'OFFICIAL RECORD', 520, 230, 64, '#ffffff', 0, back((u - 0.3)/0.3, 1.5)); label(c, 'SATELLITE', 1400, 230, 64, '#ffffff', 0, back((u - 1.9)/0.3, 1.5))
def hollow(T, t, u, fill=1.0):
    plateau(T, t, True, 2000, aur=True)
    g = [(-200, 470), (200, 480), (520, 560), (760, 780), (960, 850), (1180, 800), (1400, 620), (1700, 540), (2200, 520), (2200, 1500), (-200, 1500)]
    if fill > 0.02:
        lv = 850 - 230*fill; T.flat([(960 - 400*fill, lv), (960 + 420*fill, lv), (1180, 800), (960, 850), (760, 780)], '#3a6aff', 0.8)
    T.shape(g, '#cfe2fa', lw=9)
    for i in range(12):
        ph = (t*0.35 + i/12) % 1; a = [(60, 450), (520, 530), (760, 750), (930, 820)] if i % 2 else [(1860, 500), (1420, 590), (1190, 770), (990, 820)]
        f = ph*2.999; j = int(f); x = a[j][0] + (a[j + 1][0] - a[j][0])*(f - j); y = a[j][1] + (a[j + 1][1] - a[j][1])*(f - j)
        T.shape(ellipse_pts(x, y - 14, 60, 22, 20), '#7fb0ff', lw=0, alpha=0.75, line=False)
def sh_w5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); hollow(T, t, u, ease((u - 1.2)/4.0))
    label(c, 'COLD AIR IS HEAVY', W/2, 220, 110, ICE, -0.02, back((u - 0.4)/0.3, 1.5))
    if u > 5.4: T.stroke([(1500, 560), (1500, 850)], lw=10, col=GOLD); label(c, '2-3 M DEEP', 1660, 720, 72, GOLD, 0, back((u - 5.4)/0.3, 1.6))
def sh_w6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); stat_bg(T, t, u, '#2a1f4a', '#3a2e63')
    T.shape(ellipse_pts(620, 620, 340, 70, 40), '#3a6aff', lw=9); T.shape([(280, 625)] + [(620 - 340*math.cos(i*math.pi/16), 625 + 260*math.sin(i*math.pi/16)) for i in range(17)], '#e8f6ff', shadow='#b8d4ee', lw=9); T.flat(ellipse_pts(620, 620, 320, 58, 40), '#5f8fff')
    icicles(T, 620, 690, 1.3, 9, 400); [T.shape(ellipse_pts(440 + i*90, 560 - 30*math.sin(t*2 + i) - 20*i % 60, 40, 22, 16), '#bfe0ff', lw=0, alpha=0.6, line=False) for i in range(5)]
    kiko_at(T, t, 1380, 1180, 1.25, sm=0.9, brow=0.8, armF=((220, -60), -20)); T.stroke([(1110, 1090), (820, 600)], lw=20, col='#c8cce0')
    label(c, 'INVISIBLE SOUP!', 900, 250, 130, PINK, -0.03, back((u - 0.2)/0.3, 1.6))
def sh_w7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); plateau(T, t, True, 760); flakes(T, t, 40); gauge(T, c, 960, -98, -98, 1.0, 0)
    for i, (q, nm) in enumerate(GAUGE):
        y = 200 + 600*(-q/100) + {'ALASKA': -22, 'GREENLAND': 24}.get(nm, 0); sd = 1 if i % 2 else -1
        if u > 0.2 + i*0.22: label(c, '%s  %d°' % (nm, q), 960 + sd*(390 if sd > 0 else 430), y, 58, [ICE, GOLD][i == 6], 0, back((u - 0.2 - i*0.22)/0.25, 1.5))
    if u > 2.6: label(c, 'THE BOTTOM!', 1440, 860, 104, PINK, -0.04, back((u - 2.6)/0.3, 1.7))

# ---------------------------------------------------------------- chapter 9: the secret
def drillrig(T, x, y, s, t):
    for sx in (-1, 1): T.stroke([(x + sx*110*s, y), (x, y - 420*s)], lw=16*s, col='#5a607a')
    T.stroke([(x - 62*s, y - 180*s), (x + 62*s, y - 180*s)], lw=12*s, col='#5a607a'); T.stroke([(x, y - 420*s), (x, y + 20*s)], lw=14*s, col=GOLD); T.dot(x, y - 424*s, 20*s, '#ff3b5c')
def sh_l1(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540 + 120*ease((u - 3.2)/1.4), 1.0 + 0.1*ease((u - 3)/1.5)); plateau(T, t, True, 700); station(T, 520, 830, 1.0); drillrig(T, 1300, 850, 1.1, t); flakes(T, t, 40)
    for i in range(6): a = t*14 + i; T.dot(1300 + 60*math.cos(a), 850 - abs(50*math.sin(a*1.3)), 10, '#ffffff')
    cam(T, 960, 540, 1.0); label(c, 'THE SECRET', W/2, 230, 150, PINK, -0.03, back((u - 0.4)/0.3, 1.7))
    if u > 3.6: yy = 560 + 40*math.sin(t*6); T.stroke([(960, yy - 120), (960, yy + 60)], lw=34, col=GOLD); T.shape([(890, yy + 50), (1030, yy + 50), (960, yy + 150)], GOLD, lw=8)
def depth(T, t, t0, d):
    """camera falls along the drill hole; d = km"""
    c = T.c; cam(T, 960, 540, 1.0); off = (d*1400) % 260; dk = min(0.85, d*0.2)
    for i in range(-1, 6): T.flat(rect(-500, i*260 - off, 3000, 262), mixc(mixc('#cfeeff', '#9fd0f4', (i + int(d*1400/260)) % 2), '#0a2050', dk))
    _r = random.Random(17)
    for i in range(50): T.shape(ellipse_pts(_r.uniform(0, 1920), (_r.uniform(0, 1200) - d*1400) % 1200 - 60, _r.uniform(6, 16), _r.uniform(6, 14), 12), '#ffffff', lw=2, alpha=0.4)
    T.shape(rect(890, -100, 140, 1400), '#0a1a3a', lw=8); T.stroke([(960, -100), (960, 640)], lw=24, col='#c8cce0')
    for i in range(14): yy = i*60 - (t*300) % 60; T.stroke([(946, yy), (974, yy + 22)], lw=7, col='#7a80a0') if yy < 630 else None
    T.shape([(905, 630), (1015, 630), (1000, 720), (960, 760), (920, 720)], GOLD, lw=8)
    for i in range(7): a = t*20 + i; T.dot(960 + 70*math.cos(a), 740 + 24*math.sin(a*1.7), 9, '#ffffff')
    label(c, '%s M' % '{:,}'.format(int(d*1000)), 470, 540, 170, GOLD, -0.02, 1.0); label(c, 'DOWN', 470, 680, 80, '#ffffff', 0, 1.0)
    for i, (nm, col) in enumerate((('1 KM', 1), ('2 KM', 2), ('3 KM', 3), ('ALMOST 4!', 3.7))):
        if d >= col: label(c, nm, 1470, 260 + i*170, 96, ICE if i < 3 else PINK, 0, 1.0)
import numpy as np
DEPTH_T = [0.0, 1.15, 2.1, 2.8, 4.3]
def sh_l2(T, t, t0):
    i = IDX['sh_l2']; u = t - t0; dur = E(i) - S(i) + 0.4
    depth(T, t, t0, float(np.interp(u, [x + 0.12 for x in DEPTH_T], [0, 1, 2, 3, 3.75])))
def sh_l3(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0)
    if u < 0.75: T.flat(rect(-500, -500, 3000, 2500), '#0c1a4a'); label(c, 'AND THEN...', W/2, 540, 100, '#ffffff', 0, 1.0); return
    v = u - 0.75
    for i in range(8): T.flat(rect(-500, 330 + i*95, 3000, 97), mixc('#2fa8e8', '#04204a', i/7))
    ice_wall_top(T, t)
    for i in range(5): x0 = 560 + i*200; T.flat([(930 + i*15, 330), (945 + i*15, 330), (x0 + 120, 1100), (x0, 1100)], '#ffffff', 0.07)
    for i in range(26): bx = (i*113) % 1920; by = 1080 - ((t*70 + i*97) % 730); T.shape(ellipse_pts(bx + 10*math.sin(t + i), by, 8 + i % 3*4, 8 + i % 3*4, 12), '#cfefff', lw=3, alpha=0.6)
    for i in range(11): T.stroke([(i*190 - 40, 372 + 10*math.sin(t*2 + i)), (i*190 + 40, 358 + 10*math.sin(t*2 + i)), (i*190 + 120, 372 + 10*math.sin(t*2 + i))], lw=8, col='#bff0ff')
    T.shape([(905, 200), (1015, 200), (1000, 330), (960, 380), (920, 330)], GOLD, lw=8)
    label(c, 'WATER!', W/2, 600, 260, '#ffffff', -0.03, back(v/0.35, 1.9)); label(c, 'A HIDDEN LIQUID LAKE', W/2, 800, 90, GOLD, 0, back((v - 1.0)/0.3, 1.6)); flash(c, t, t0 + 0.75, 0.3, 0.7)
def ice_wall_top(T, t):
    for i in range(4): T.flat(rect(-500, -60 + i*98, 3000, 100), mixc('#8fc8f4', '#4f8fd8', i/3))
    T.stroke([(-100, 332), (2020, 332)], lw=10); T.shape(rect(890, -100, 140, 432), '#0a1a3a', lw=8); T.stroke([(960, -100), (960, 210)], lw=24, col='#c8cce0')
sh_l4 = cold_close(NIGHT, 'WHAT?!', PINK, None, o=1.0, er=70, brow=1.0, armF=((-60, -260), 10), armB=((60, -260), -10))
def sh_l5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); lake_section(T, t); label(c, 'LAKE VOSTOK', W/2, 740, 130, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.6))
    if u > 1.8: T.stroke([(270, 910), (1680, 910)], lw=10, col=GOLD); [T.stroke([(x, 880), (x, 940)], lw=10, col=GOLD) for x in (270, 1680)]; label(c, '~240 KM (150 MILES)', W/2, 910, 74, GOLD, 0, back((u - 1.8)/0.3, 1.5))
    label(c, 'ALMOST 4 KM OF ICE', 520, 400, 64, '#1a3a7a', 0, back((u - 1.0)/0.3, 1.5), FONT, 0.1)
sh_l6 = cold_close(NIGHT, 'WHY NOT FROZEN?', SKYB, None, brow=-0.3, sm=-0.2, look=(-0.4, 0.5))
def sh_l7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); lake_section(T, t, 1.0, 1.0, ease((u - 5.0)/0.6))
    label(c, '1. HEAVY ICE', 500, 270, 90, GOLD, -0.02, back((u - 0.4)/0.3, 1.5))
    if u > 5.0: label(c, '2. WARMTH FROM THE EARTH', W/2, 912, 70, ORNG, 0, back((u - 5.0)/0.3, 1.5))
def sh_l8(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); lake_section(T, t)
    label(c, '-98°C', 430, 110, 110, ICE, 0, back((u - 2.4)/0.3, 1.6)); label(c, '-3°C', W/2, 735, 150, '#ffffff', 0, back((u - 0.6)/0.3, 1.6))
    if u > 3.4: T.stroke([(430, 190), (430, 640)], lw=14, col=GOLD); T.shape([(395, 220), (465, 220), (430, 165)], GOLD, lw=6); T.shape([(395, 620), (465, 620), (430, 675)], GOLD, lw=6); label(c, '95° WARMER!', 780, 420, 120, PINK, -0.03, back((u - 3.4)/0.3, 1.8))
sh_l9 = cold_close(NIGHT, 'SECRET WARM BASEMENT!', ORNG, None, sm=1.0, brow=0.9, er=60, shiver=False, armF=((-190, -230), 10))
def sh_l10(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0)
    for i in range(9): T.flat(rect(-500, -20 + i*130, 3000, 132), mixc('#1a5aa8', '#020816', i/8))
    T.shape([(-100, 930), (400, 890), (900, 940), (1500, 895), (2020, 930), (2020, 1300), (-100, 1300)], '#3a3440', lw=8)
    T.flat([(900, -20), (1020, -20), (1340, 1000), (580, 1000)], '#fff8c8', 0.14 + 0.02*math.sin(t*3))
    for i in range(9):
        x = 420 + (i*211) % 1150 + 20*math.sin(t*0.8 + i); y = 380 + (i*137) % 450 + 16*math.cos(t + i); r = 16 + i % 3*9
        T.glow(x, y, r, '#7dffb0', ((1.8, 0.2),)); T.shape(ellipse_pts(x, y, r*1.5, r, 20), '#3fbf8a', lw=5); [T.stroke([(x + (j - 1)*r, y + r), (x + (j - 1)*r + 6*math.sin(t*5 + j), y + r*1.9)], lw=4, col='#7dffb0') for j in range(3)]
        label(c, '?', x, y - r*2.1, 54, '#ffffff', 0, 1.0)
    label(c, 'SEALED FOR MILLIONS OF YEARS', W/2, 200, 88, GOLD, -0.02, back((u - 0.5)/0.3, 1.5))
    if u > 3.2 and u < 5.6: label(c, 'REACHED: 2012', W/2, 330, 80, '#ffffff', 0, back((u - 3.2)/0.3, 1.5))
    if u > 5.6: label(c, 'WHAT LIVES HERE?', W/2, 340, 110, MINT, -0.02, back((u - 5.6)/0.3, 1.7))

# ---------------------------------------------------------------- chapter 10
def recap_cards(items, step):
    def f(T, t, t0):
        u = t - t0; c = T.c; stat_bg(T, t, u, '#121a48', '#1f2a66'); n = len(items)
        label(c, 'RECAP', 420, 160, 110, GOLD, -0.03, back(u/0.3, 1.5))
        for i, (a, b, col, dr) in enumerate(items):
            k = u - 0.6 - i*step; x = W/2 + (i - (n - 1)/2)*590
            if k > 0: T.shape(rect(x - 265, 260, 530, 480), '#2a4a8a', lw=8); dr(T, t, x, 730); label(c, a, x, 810, 64, col, 0, back(k/0.3, 1.5)); label(c, b, x, 890, 62, '#ffffff', 0, back((k - 0.2)/0.3, 1.5))
    return f
sh_r1 = recap_cards([('YAKUTSK', 'ABOUT -40°C', ORNG, lambda T, t, x, y: block(T, x - 150, y, 300, 290, '#f28a6a', 70)), ('OYMYAKON', '-68°C', GOLD, lambda T, t, x, y: log_house(T, x, y, 1.0, t)),
                     ('VOSTOK', '-89.2°C', ICE, lambda T, t, x, y: station(T, x, y, 0.85))], 2.0)
def mini_hollow(T, t, x, y):
    T.shape([(x - 260, 480), (x - 130, 520), (x, 640), (x + 130, 530), (x + 260, 480), (x + 260, y), (x - 260, y)], '#cfe2fa', lw=7); T.flat(ellipse_pts(x, 590, 80, 24, 20), '#3a6aff', 0.8); flk = [T.dot(x - 220 + (i*71) % 440, 290 + (i*53 + t*50) % 180, 6, '#ffffff') for i in range(12)]
def mini_lake(T, t, x, y):
    T.shape(rect(x - 262, 300, 524, 250), '#9fd0f4', lw=6); T.shape(rect(x - 262, 550, 524, y - 550), '#5a4a52', lw=6); T.shape(ellipse_pts(x, 600, 220, 70, 30), '#1f7fd8', lw=7); T.stroke([(x, 300), (x, 540)], lw=8, col=GOLD)
sh_r2 = recap_cards([('COLDEST SNOW', '-98°C', ICE, mini_hollow), ('HIDDEN LAKE', '-3°C', SKYB, mini_lake)], 2.2)
sh_r3 = kiko_r(lambda T, t, u: freezer(T, 1450, 480, 0.75), 'I LOVE YOU, FREEZER', MINT, brow=0.5, sm=0.9, er=48)
def sh_poll(T, t, t0): sh_end(T, t, t0, poll=('VILLAGE -50°', 'STATION -89°'), poll_t=(2.2, 4.4))
def sh_pick(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); spring(T, t, u); wkiko(T, t, 1060, 1130, 1.05, shiver=False, sm=1.0, er=56, armF=((-200, -230), 10)); label(c, 'WARM SPRING!', W/2, 200, 140, ORNG, -0.03, back((u - 0.3)/0.3, 1.6))

# ---------------- assembly
def punch(fn, z=1.12, dx=0.0):
    def g(T, t, t0):
        c = T.c; c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 + dx, -H/2)
        fn(T, t, t0); c.restore()
    return g

SHOT_NAMES = ('o1 o2 o3 o4 o5  a1 a2 a3 a4 a5 a6 a7 a8 a9 a10  b1 b2 b3 b4 b5 b6 b7  c1 c2 c3 c4 c5 c6 c7 c8 c9 c10  d1 d2 d3 d4 d5 d6 rehook  '
              'e1 e2 e3 e4 e5 e6 e7 e8  p1 p2 p3 p4 p5 p6  v1 v2 v3 v4 v5 v6 v7  w1 w2 w3 w4 w5 w6 w7  l1 l2 l3 l4 l5 l6 l7 l8 l9 l10  r1 r2 r3 poll pick').split()
IDX = {'sh_' + n: i for i, n in enumerate(SHOT_NAMES)}
NOPUNCH = {'o4', 'a9', 'b6', 'e2', 'e7', 'w4', 'w7', 'l2', 'l3', 'l5', 'l7', 'l8', 'rehook', 'r1', 'r2', 'v5'}
DROPS = []

def shots(LK):
    assert len(SHOT_NAMES) + 1 == len(LINES), (len(SHOT_NAMES), len(LINES))
    EDL = []
    for i in range(len(LINES)):
        if i == len(SHOT_NAMES):
            EDL.append((L(i), lambda T, t, a=L(i) - 6: sh_poll(T, t, a))); continue
        n = SHOT_NAMES[i]; fn = globals()['sh_' + n]; t0 = 0.0 if i == 0 else L(i)
        EDL.append((t0, (lambda T, t, f=fn, a=t0: f(T, t, a))))
        dur = (S(i + 1) if i + 1 < len(LINES) else TOTAL) - t0
        if dur > 5.2 and n not in NOPUNCH:
            EDL.append((t0 + dur/2, (lambda T, t, f=punch(fn, 1.07, 0), a=t0: f(T, t, a))))
        if i > 0: SFX.append((t0, 'swoop' if i % 3 == 0 else 'pop2', 0.14))
        if n in ('a3', 'c2', 'd3', 'v2'): SFX.append((t0 + 0.5, 'whistle_down', 0.16))
        if n == 'l3': SFX.append((t0 + 0.8, 'chime4', 0.3)); SFX.append((t0 + 0.8, 'bloop', 0.35)); DROPS.append((t0 - 0.35, t0 + 0.8))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1300, 500, '#3a7ad8', '#050a2a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    for k in range(7): T.flat(rect(-100, 640 + k*70, 2200, 72), mixc('#e8f8ff', '#4f8fd8', k/6))      # cross-section of the ice sheet
    T.stroke([(-50, 640), (1970, 640)], lw=12)
    T.shape([(-100, 1010), (2020, 1000), (2020, 1200), (-100, 1200)], '#4a3a44', lw=10)
    T.glow(540, 930, 440, '#4fd8ff', ((1.25, 0.25), (1.1, 0.3)), sy=0.28)
    T.shape([(70, 900), (330, 862), (760, 866), (1010, 905), (900, 1010), (560, 1046), (190, 1010)], '#0f7fe0', shadow='#0a4a9a', shade_dir=(0, 1), lw=11)
    for k in range(5): T.stroke([(210 + k*140, 945), (250 + k*140, 932), (290 + k*140, 945)], lw=10, col='#bff0ff')
    wkiko(T, 3.0, 1450, 1500, 1.75, shiver=False, er=66, brow=1.0, o=1.0, sm=-0.8, look=(-0.7, 0.4))
    flakes(T, 3.0, 40, 0, 0, r0=6, r1=14)
    big_text(c, '-98°C?!', 560, 330, 290, col='#bfe8ff', max_w=1000)
    big_text(c, 'COLDEST PLACE', 560, 540, 150, hl=0, hl_col='#ffd43b', max_w=980)
    big_text(c, 'LIQUID WATER?!', 520, 800, 115, hl=0, hl_col='#ff6fb0', max_w=820)
    arrow(c, 1010, 760, 930, 880, '#ff2d55', 26)
