# SPINE: Kiko hears the day will turn to night for 6 minutes in 2027, so Nova builds an eclipse from scratch: the shadow
# (what it is) -> the 400x match (why it fits) -> the 5-degree tilt (why not every month) -> ring vs total -> the three reasons
# 2027 lasts so long -> the path from Spain to Somalia -> what totality feels like -> and the biggest wow: scientists who flew
# a supersonic jet inside the Moon's shadow and stayed in totality for 74 minutes.
"""LONG23 - Solar Eclipse 2027: Why Will It Last 6 MINUTES? (Explained) (16:9 DEEP DIVE, search-first title).
Why this topic (2027-01-02): trends.json niche_last7d 'space universe facts' is led by 2027 eclipse Shorts ('The Sun Goes Black
for 6 Minutes in 2027' 4.3M, '5 Rare Space Events in 2027' 2.6M, a Hindi one 2.2M), so people are searching for it right now at
the start of 2027; it is a question people type ('solar eclipse 2027', 'longest solar eclipse', 'how long will the 2027 eclipse
last'); Swirlverse never made an eclipse video (the Moon long 12-27 only touched the 400x match and the last total eclipse, so
those stay brief here and the video links to it). Family friendly, with a safety chapter. Competition: many 30-60 s Shorts and
news clips; few cartoon deep dives that explain WHY it is long.
Research gate: curiosity 5, relatable 4, visual 5, certainty 5, freshness 3 = 22/25.
Facts and sources (2+ each):
- Total solar eclipse on 2 Aug 2027; maximum totality 6 min 23 s, just southeast of Luxor, Egypt (Space.com guide; Space.com
  'eclipse of the century'; Wikipedia 'Solar eclipse of August 2, 2027'; The Week). Saros 136 (Wikipedia; Space.com).
- Path about 258 km (160 mi) wide (Wikipedia; Space.com). About 89 million people live in the path (Wikipedia citing Carter;
  Space.com 88.9 million via timeanddate).
- Path: southern Spain, Gibraltar, northern Morocco, Algeria, Tunisia, Libya, Egypt, Saudi Arabia, Yemen, tip of Somalia
  (Space.com; Wikipedia). Sudan left out (only one source).
- Longest total eclipse visible from land since 1991 and until 2114 (Space.com guide; Space.com 'eclipse of the century':
  until 3 June 2114; Wikipedia). 22 July 2009 was 6 min 39 s, mostly over the Pacific (Space.com; Wikipedia).
- Longer because: Moon near perigee (eclipse ~2.5 h before perigee: Wikipedia; The Week quoting Forbes), Earth near aphelion
  (early July: The Week; Scientific American; Wikipedia 'Solar eclipse'), path near the equator where Earth's surface spins
  fastest, ~1,600 km/h / 1,000 mph, moving the same way as the shadow (Scientific American; Astronomy.com; Wikipedia).
- Theoretical maximum about 7.5 minutes (Wikipedia 'Solar eclipse' 7 min 32 s; Astronomy.com 'about 7 1/2 minutes').
- The umbra moves at over 1,700 km/h (1,100 mph) (Wikipedia 'Solar eclipse'; Scientific American 'about 1 km/s'; Planetary
  Society ~3,700 km/h before Earth's spin).
- Sun ~400x wider than the Moon and ~400x farther away (NASA Space Place; NASA Science 2024).
- Moon's orbit tilted ~5 degrees, so most months the shadow misses (NASA Science; EarthSky).
- Annular 'ring of fire' when the Moon is farther away (NASA Science; Space.com).
- During totality: temperature drops (about 5 C / 10 F: Planetary Society; Space.com '10 or more degrees', 8 C measured in
  2015), bright stars and planets appear (NASA; JPL; Space.com), the corona is visible only then (Space.com; Planetary
  Society), a 360-degree sunset glow (NASA; Planetary Society), animals act like evening: birds stop singing, crickets start
  (JPL; Space.com; Planetary Society), diamond ring + Baily's beads (NASA; Planetary Society).
- Safety: only safe to look without protection during totality; use eclipse glasses (ISO 12312-2), never regular sunglasses
  (NASA safety page; NASA what-to-expect; Planetary Society).
- 30 June 1973: scientists on a supersonic jet (Concorde 001) flew inside the Moon's shadow over Africa at about Mach 2
  (~2,200 km/h) and saw 74 minutes of totality; ground maximum that day was about 7 min 4 s; seven scientists (Live Science;
  Wikipedia '1973 Concorde eclipse flight'; Scientific American; Astronomy.com).
- Moon recedes ~3.8 cm a year; total eclipses end in ~600 million years (NASA Space Place; our LONG20 sources).
Dropped (one source or unconfirmed): 2024 eclipse duration, 'Earth is the only planet with perfect eclipses', Sudan, exact
temperature for 2027. Aircraft named only in the description. Original cast only; no real people drawn; no logos or brands."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
SCRIPT = [
 # 1 cold open
 ('o1', N("On August second, twenty twenty seven, the Sun will go black in the middle of the day. For six minutes and twenty three seconds.", 1,
          "On AUGUST 2, 2027, the Sun will go BLACK in the middle of the day. For 6 MINUTES 23 SECONDS.")),
 ('o2', K("Six minutes of night? At lunchtime?!", 1, "6 MINUTES of NIGHT? At LUNCHTIME?!")),
 ('o3', N("Stars come out. The air gets colder. Birds go quiet. And a glowing crown appears around the black Sun.", 1,
          "STARS come out. The air gets COLDER. Birds go QUIET. And a glowing CROWN appears around the black Sun.")),
 ('o4', N("It's the longest total eclipse on land in our lifetime. Nothing longer until the year twenty one fourteen.", 1,
          "The LONGEST total eclipse on land in our lifetime. Nothing longer until 2114.")),
 ('o5', N("By the end, you'll know how an eclipse works, why this one lasts so long, and how some scientists made one last seventy four minutes.", 1,
          "By the end: how an eclipse WORKS, why this one lasts SO LONG, and how scientists made one last 74 MINUTES.")),
 ('o6', K("Seventy four?! Okay, I'm staying!", 1, "74?! Okay, I'm STAYING!", gap=0.8)),
 # 2 what is a solar eclipse
 ('q1', N("Quick answer first. A solar eclipse happens when the Moon passes right between the Sun and the Earth.", 2,
          "Quick answer: a SOLAR ECLIPSE is when the MOON passes right between the SUN and the EARTH.")),
 ('q2', N("The Moon blocks the sunlight, and its shadow lands on the Earth.", 2, "The Moon BLOCKS the sunlight, and its SHADOW lands on Earth.")),
 ('q3', N("The shadow has two parts. A huge, soft outer shadow, where you see a partial eclipse, with a bite taken out of the Sun.", 2,
          "Two parts: a HUGE soft OUTER shadow, where you see a PARTIAL eclipse: a BITE out of the Sun.")),
 ('q4', N("And a small, dark inner shadow. Only inside that one does the Sun disappear completely. That's totality.", 2,
          "And a small DARK INNER shadow. Only there does the Sun vanish COMPLETELY: TOTALITY.")),
 ('q5', K("So it's like the Moon is playing shadow puppets with the whole planet!", 2, "The Moon plays SHADOW PUPPETS with the whole PLANET!")),
 ('q6', N("Exactly. And that dark spot is small. In twenty twenty seven it's only about two hundred fifty eight kilometers wide. About a hundred sixty miles.", 2,
          "And the dark spot is SMALL: in 2027 only about 258 KM wide (160 MILES).", gap=0.8)),
 # 3 the 400x match
 ('c1', K("Wait. The Sun is gigantic. How can our little Moon cover it?", 3, "Wait. The Sun is GIGANTIC. How can our little MOON cover it?")),
 ('c2', N("Here's the trick. The Sun is about four hundred times wider than the Moon.", 3, "The trick: the SUN is about 400 TIMES WIDER than the Moon.")),
 ('c3', N("But it's also about four hundred times farther away.", 3, "But it's also about 400 TIMES FARTHER away.")),
 ('c4', N("So from Earth, they look almost exactly the same size in the sky.", 3, "So from Earth they look almost EXACTLY THE SAME SIZE.")),
 ('c5', N("Try it with your thumb. Hold it up, and you can hide a whole building that's far away.", 3, "Try it: your THUMB can hide a whole far-away BUILDING.")),
 ('c6', K("My thumb is an eclipse machine!", 3, "My THUMB is an ECLIPSE MACHINE!", gap=0.8)),
 # 4 why not every month
 ('t1', K("But the Moon goes around us every month. Why don't we get an eclipse every month?", 4,
          "But the Moon goes around us EVERY MONTH. Why no eclipse EVERY MONTH?")),
 ('t2', N("Because the Moon's path is tilted. By about five degrees, compared with Earth's path around the Sun.", 4,
          "Because the Moon's path is TILTED: about 5 DEGREES.")),
 ('t3', N("Most months, the Moon passes a little above the Sun, or a little below it. And the shadow misses Earth completely.", 4,
          "Most months it passes a little ABOVE or BELOW the Sun, and the shadow MISSES Earth.")),
 ('t4', N("Only when the Moon crosses Earth's path at the right moment do all three line up.", 4, "Only when the Moon CROSSES our path at the right moment do all THREE line up.")),
 ('t5', N("That happens during an eclipse season, about twice a year.", 4, "That's an ECLIPSE SEASON: about TWICE A YEAR.")),
 ('t6', N("And even then, the dark shadow touches only a thin strip of the planet.", 4, "And even then, the dark shadow touches only a THIN STRIP.")),
 ('t7', K("So most people wait years to see one at home!", 4, "So most people wait YEARS to see one at HOME!", gap=0.8)),
 # 5 ring of fire
 ('a1', N("There's one more twist. The Moon's orbit isn't a perfect circle.", 5, "One more twist: the Moon's orbit isn't a perfect CIRCLE.")),
 ('a2', N("Sometimes it's closer to Earth and looks a bit bigger. Sometimes it's farther and looks a bit smaller.", 5,
          "Sometimes it's CLOSER and looks BIGGER. Sometimes FARTHER and looks SMALLER.")),
 ('a3', N("When the Moon is far away, it can't cover the whole Sun. You get a ring of fire. An annular eclipse.", 5,
          "Far away, it can't cover the whole Sun: a RING OF FIRE. An ANNULAR eclipse.")),
 ('a4', N("When the Moon is close, it covers everything. A total eclipse.", 5, "Close, it covers EVERYTHING: a TOTAL eclipse.")),
 ('a5', K("And the closer the Moon, the bigger its shadow?", 5, "And the CLOSER the Moon, the BIGGER its shadow?")),
 ('a6', N("Yes! A bigger Moon in the sky covers the Sun for longer. Remember that. It's the first secret of twenty twenty seven.", 5,
          "YES! A bigger Moon covers the Sun for LONGER. Secret #1 of 2027.", gap=0.8)),
 # 6 why 2027 is so long (re-hook)
 ('w1', N("Now the big question. Why is this eclipse so long?", 6, "Now the BIG question: why is this one SO LONG?")),
 ('w2', N("Most total eclipses last two or three minutes in one place. Some less than one.", 6, "Most total eclipses: 2 or 3 MINUTES in one place. Some less than ONE.")),
 ('w3', N("Twenty twenty seven gets six minutes twenty three, because three lucky things happen at once.", 6, "2027 gets 6:23, because THREE lucky things happen AT ONCE.")),
 ('w4', N("Number one. The Moon is very close to Earth, just hours before its closest point. So it looks extra big.", 6,
          "#1: the MOON is very CLOSE, just hours before its closest point. It looks EXTRA BIG.")),
 ('w5', N("Number two. It's early August, when Earth is near its farthest point from the Sun. So the Sun looks a little smaller.", 6,
          "#2: early AUGUST, Earth is near its FARTHEST from the Sun. The Sun looks a little SMALLER.")),
 ('w6', K("Big Moon, small Sun. The Moon wins!", 6, "BIG Moon, SMALL Sun. The MOON WINS!")),
 ('w7', N("Number three. The shadow crosses near the equator. That's where Earth's surface spins the fastest, about sixteen hundred kilometers per hour.", 6,
          "#3: near the EQUATOR, where Earth's surface spins FASTEST: about 1,600 KM/H (1,000 MPH).")),
 ('w8', N("The shadow races at more than seventeen hundred kilometers per hour. But the ground is running after it, in the same direction.", 6,
          "The shadow races at over 1,700 KM/H (1,100 MPH). But the GROUND is running after it, the SAME WAY.")),
 ('w9', K("Like running on a moving walkway! The shadow seems slower, so it stays longer!", 6, "Like a MOVING WALKWAY! The shadow seems SLOWER, so it STAYS LONGER!", gap=0.8)),
 # 7 where to see it
 ('p1', N("And the weirdest part is still coming. But first, where can you see it? The shadow starts in the Atlantic, then crosses southern Spain.", 7,
          "The WEIRDEST part is still coming. But first, WHERE? The shadow starts in the ATLANTIC, then southern SPAIN.")),
 ('p2', N("Then Morocco, Algeria, Tunisia, and Libya.", 7, "Then MOROCCO, ALGERIA, TUNISIA and LIBYA.")),
 ('p3', N("The longest darkness is in Egypt, just southeast of the city of Luxor. Six minutes and twenty three seconds.", 7,
          "The LONGEST darkness: EGYPT, just southeast of LUXOR. 6 MIN 23 S.")),
 ('p4', N("Then it crosses the Red Sea to Saudi Arabia, Yemen, and the tip of Somalia, before it leaves over the Indian Ocean.", 7,
          "Then SAUDI ARABIA, YEMEN and the tip of SOMALIA, out over the INDIAN OCEAN.")),
 ('p5', N("About eighty nine million people live inside that path.", 7, "About 89 MILLION people live inside the path.")),
 ('p6', K("And if I live in America?", 7, "And if I live in AMERICA?")),
 ('p7', N("Then not this time. Only a few places in the far northeast might see a tiny bite out of the Sun.", 7,
          "Not this time. Only a few places in the far NORTHEAST might see a tiny BITE.")),
 ('p8', N("But people are already planning trips. Because an eclipse this long won't happen on land again until twenty one fourteen.", 7,
          "People are already PLANNING TRIPS: nothing this long on land until 2114.", gap=0.8)),
 # 8 what totality feels like
 ('f1', N("So what does it feel like? First, the Sun turns into a thinner and thinner crescent.", 8, "What does it FEEL like? First, the Sun becomes a thinner and thinner CRESCENT.")),
 ('f2', N("At the very last moment, sunlight shines through the valleys on the Moon's edge, like beads. Then one bright flash. The diamond ring.", 8,
          "Last moment: light through the Moon's VALLEYS, like BEADS. Then one flash: the DIAMOND RING.")),
 ('f3', N("And then, darkness. You can see the Sun's corona, its glowing outer atmosphere. You can only see it with your eyes during totality.", 8,
          "Then DARKNESS. The Sun's CORONA appears. You can only see it during TOTALITY.")),
 ('f4', N("Bright planets and stars appear in the daytime sky.", 8, "Bright PLANETS and STARS appear in the DAYTIME sky.")),
 ('f5', N("All around the horizon, the sky glows orange, like a sunset in every direction.", 8, "All around the horizon: a SUNSET in EVERY DIRECTION.")),
 ('f6', N("The temperature can drop by about five degrees Celsius. That's about ten degrees Fahrenheit.", 8, "The temperature can DROP about 5°C (10°F).")),
 ('f7', N("And animals get confused. Birds stop singing, and crickets start chirping, like it's evening.", 8, "ANIMALS get confused: BIRDS stop singing, CRICKETS start chirping.")),
 ('f8', K("The crickets think it's bedtime!", 8, "The CRICKETS think it's BEDTIME!", gap=0.8)),
 # 9 chase the shadow (biggest wow)
 ('x1', N("Now, six minutes sounds long. But what if you could chase the shadow?", 9, "Six minutes sounds long. But what if you could CHASE the shadow?")),
 ('x2', N("In nineteen seventy three, a team of scientists tried it. On a supersonic passenger jet.", 9, "In 1973, scientists TRIED IT. On a SUPERSONIC passenger JET.")),
 ('x3', N("On the thirtieth of June, there was a total eclipse over Africa, with up to seven minutes of totality on the ground.", 9,
          "30 JUNE 1973: a total eclipse over AFRICA, up to 7 MINUTES on the ground.")),
 ('x4', N("The jet took off, flew up high above the clouds, and caught the Moon's shadow.", 9, "The jet took off, flew HIGH above the clouds, and CAUGHT the Moon's shadow.")),
 ('x5', N("Then it raced along inside the shadow, at about twice the speed of sound. About twenty two hundred kilometers per hour.", 9,
          "Then it raced INSIDE the shadow at about MACH 2: about 2,200 KM/H.")),
 ('x6', N("Special windows were cut into the roof, so seven scientists could point their instruments up at the black Sun.", 9,
          "Special WINDOWS in the ROOF, so 7 SCIENTISTS could point instruments at the black Sun.")),
 ('x7', N("The shadow was faster, so it slowly pulled ahead. But they stayed inside totality for seventy four minutes.", 9,
          "The shadow slowly pulled AHEAD. But they stayed in totality for 74 MINUTES.")),
 ('x8', K("Seventy four minutes?! That's more than ten times longer than twenty twenty seven!", 9, "74 MINUTES?! More than 10 TIMES longer than 2027!")),
 ('x9', N("It's still the longest total eclipse anyone has ever seen. From the ground, the most you can ever get is about seven and a half minutes.", 9,
          "Still the LONGEST total eclipse anyone has seen. From the ground, the max is about 7½ MINUTES.")),
 ('x10', N("And enjoy them while we can. The Moon drifts about three point eight centimeters farther away every year. In about six hundred million years, it'll be too small to cover the Sun.", 9,
           "Enjoy them: the Moon drifts 3.8 CM farther EVERY YEAR. In ~600 MILLION years, it's too small to cover the Sun.")),
 ('x11', K("So we live in the lucky time for eclipses!", 9, "We live in the LUCKY TIME for eclipses!", gap=0.8)),
 # 10 safety, recap, poll
 ('e1', N("One important rule. Never look at the Sun without proper eclipse glasses. Regular sunglasses are not safe.", 10,
          "IMPORTANT: never look at the Sun without proper ECLIPSE GLASSES. SUNGLASSES are NOT safe.")),
 ('e2', N("The only safe moment to look without them is during totality, when the Sun is completely covered. As soon as it comes back, glasses on.", 10,
          "Only during TOTALITY, when the Sun is COMPLETELY covered. When it comes back: GLASSES ON.")),
 ('e3', N("Recap. A solar eclipse is the Moon's shadow on Earth. The Sun is four hundred times bigger, and four hundred times farther away.", 10,
          "RECAP: an eclipse is the MOON'S SHADOW. The Sun: 400x BIGGER and 400x FARTHER.")),
 ('e4', N("August second, twenty twenty seven lasts six minutes twenty three, thanks to a close Moon, a far Sun, and the spinning equator.", 10,
          "2 AUG 2027 lasts 6:23: a CLOSE Moon, a FAR Sun, and the spinning EQUATOR.")),
 ('e5', N("Your turn. Would you travel to see it? A, fly to Egypt for six minutes of night? Or B, watch the livestream from your couch?", 10,
          "Your turn: A: fly to EGYPT for 6 minutes of night? B: watch the LIVESTREAM from your couch?")),
 ('e6', K("A! I'm packing my eclipse glasses!", 10, "A! I'm packing my ECLIPSE GLASSES!")),
 ('e7', N("Tell us in the comments. And check out our video on the Moon drifting away. A new parallel world, every day.", 10,
          "Tell us in the comments! A new parallel world, every day.", gap=1.8)),
]
LINES = [l for _, l in SCRIPT]
SHOT_NAMES = [n for n, _ in SCRIPT]
CHAPTERS = {1: '6 minutes of darkness in 2027', 2: 'What is a solar eclipse?', 3: 'The 400x coincidence', 4: "Why there's no eclipse every month",
            5: 'Ring of fire vs total eclipse', 6: 'Why 2027 lasts SO long', 7: 'Where to see it (the path)', 8: 'What totality feels like',
            9: '74 minutes: chasing the shadow', 10: 'Safety + recap + your pick'}
META = dict(id='long23_eclipse_2027', title="Solar Eclipse 2027: Why Will It Last 6 MINUTES? (Explained) \U0001F300",
    description=("Solar eclipse 2027: on August 2, 2027, a total solar eclipse will turn day into night for up to 6 minutes and 23 seconds, "
                 "just southeast of Luxor, Egypt. It is the longest total eclipse visible from land until 2114. Nova and Kiko explain how a "
                 "solar eclipse works, why the Moon can cover the much bigger Sun, why we don't get one every month, ring of fire vs total "
                 "eclipses, the 3 reasons the 2027 eclipse lasts so long, where to see it, what totality feels like, and how scientists "
                 "stayed in totality for 74 minutes.\n"
                 "Key facts: the path of totality is about 258 km (160 mi) wide and crosses southern Spain, Gibraltar, Morocco, Algeria, "
                 "Tunisia, Libya, Egypt, Saudi Arabia, Yemen and the tip of Somalia; about 89 million people live in it. The Sun is about "
                 "400 times wider than the Moon and about 400 times farther away. The Moon's orbit is tilted about 5 degrees. 2027 is long "
                 "because the Moon is near perigee, Earth is near aphelion and the path is near the equator. The longest total eclipse of "
                 "the century was 22 July 2009 (6 min 39 s, mostly over the Pacific). On 30 June 1973, scientists aboard the Concorde 001 "
                 "prototype flew inside the Moon's shadow at about Mach 2 and saw 74 minutes of totality. The theoretical maximum from the "
                 "ground is about 7.5 minutes. Safety: only look at the Sun without protection during totality; use eclipse glasses that "
                 "meet ISO 12312-2, never regular sunglasses.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NASA Science (eclipse guide, what to expect, safety); NASA Space Place; NASA JPL; Space.com (2027 guides); "
                 "Wikipedia (Solar eclipse of August 2, 2027; Solar eclipse; 1973 Concorde eclipse flight); Scientific American; "
                 "Astronomy.com; Live Science; The Planetary Society; EarthSky; The Week.\n\n"
                 "#solareclipse #eclipse2027 #space #science #swirlverse"),
    tags=['solar eclipse 2027', 'eclipse 2027', 'august 2 2027 eclipse', 'longest solar eclipse', 'total solar eclipse explained',
          'how does a solar eclipse work', 'eclipse of the century', '6 minutes of darkness', 'why the 2027 eclipse is so long',
          'solar eclipse egypt luxor', 'annular vs total eclipse', 'concorde eclipse 74 minutes', 'space facts', 'science for kids', 'swirlverse'])
THINK = (6, 7)


# ===== SHOTS =====
from longkit import *
_label0 = label
def label(c, txt, x, y, size, *a, **k):
    if 900 < y < 1080: y = 895
    return _label0(c, txt, x, y, size, *a, **k)
import random
import numpy as np

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
INK = '#1b1422'; LASER = '#3dff6a'; SEA = '#2f86e0'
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
def arrowh(T, x0, y0, x1, y1, col, lw=12, k=1.0):
    if k <= 0.02: return
    x1 = x0 + (x1 - x0)*k; y1 = y0 + (y1 - y0)*k
    T.stroke([(x0, y0), (x1, y1)], lw=lw, col=col); a = math.atan2(y1 - y0, x1 - x0); s = lw*3
    T.shape([(x1 + s*math.cos(a), y1 + s*math.sin(a)), (x1 + s*math.cos(a + 2.3), y1 + s*math.sin(a + 2.3)), (x1 + s*math.cos(a - 2.3), y1 + s*math.sin(a - 2.3))], col, lw=5)

# ---------------------------------------------------------------- space props
_SR = random.Random(5); STARS = [(_SR.uniform(-100, 2020), _SR.uniform(-100, 1180), _SR.uniform(1.4, 3.6), _SR.uniform(0, 6)) for _ in range(110)]
def space(T, t, top='#05061a', bot='#1a1240'):
    cam(T, 960, 540, 1.0); grad(T, top, bot, 1080)
    for (x, y, r, p) in STARS: T.dot(x, y, r*(0.7 + 0.3*math.sin(t*2 + p)), '#dfe4ff')
SPACE = lambda T, t: space(T, t)
def earth(T, x, y, r, t, spin=0.25, bulge=0.0, bulge_ang=0.0):
    T.glow(x, y, r, '#6ab8ff', ((1.25, 0.18), (1.1, 0.25)))
    T.shape(ellipse_pts(x, y, r, r, 56), SEA, shadow='#1d5fb0', lw=8)
    c = T.c; c.save(); X, Y = T.xf((x, y)); c.new_path(); c.arc(X, Y, r*T.z*0.99, 0, 2*math.pi); c.clip()
    off = (t*spin*r) % (4*r)
    for k in (-1, 0, 1):
        bx = x - 2*r + off + k*4*r
        T.shape([(bx - 0.5*r, y - 0.55*r), (bx + 0.1*r, y - 0.7*r), (bx + 0.45*r, y - 0.3*r), (bx + 0.2*r, y + 0.1*r), (bx - 0.3*r, y + 0.05*r)], '#5fcf6a', shadow='#3ea84f', lw=5)
        T.shape([(bx + 0.9*r, y + 0.1*r), (bx + 1.4*r, y + 0.2*r), (bx + 1.3*r, y + 0.7*r), (bx + 0.95*r, y + 0.6*r)], '#5fcf6a', shadow='#3ea84f', lw=5)
        T.shape([(bx + 1.8*r, y - 0.6*r), (bx + 2.4*r, y - 0.5*r), (bx + 2.2*r, y - 0.1*r)], '#5fcf6a', shadow='#3ea84f', lw=5)
    T.shape(ellipse_pts(x, y - 0.92*r, 0.5*r, 0.12*r, 20), '#ffffff', lw=4)
    c.restore(); T.stroke(ellipse_pts(x, y, r, r, 56) + [ellipse_pts(x, y, r, r, 56)[0]], lw=8, col=INK)
    if bulge > 0:
        ca, sa = math.cos(bulge_ang), math.sin(bulge_ang); rx = r*(1 + 0.75*bulge); ry = r*0.96; pts = []
        for i in range(60):
            a = 2*math.pi*i/60; px, py = rx*math.cos(a), ry*math.sin(a); pts.append((x + px*ca - py*sa, y + px*sa + py*ca))
        T.shape(pts, '#6ec8ff', lw=6, alpha=0.55)
        T.stroke(pts + [pts[0]], lw=6, col='#bfeaff', alpha=0.9)
def moon(T, x, y, r, face=False, glow=True, t=0.0):
    if glow: T.glow(x, y, r, '#fff6d8', ((1.3, 0.12), (1.12, 0.2)))
    T.shape(ellipse_pts(x, y, r, r, 48), '#e9e6dc', shadow='#c4beb0', lw=7)
    for (dx, dy, cr) in ((-0.35, -0.25, 0.22), (0.3, 0.1, 0.16), (-0.05, 0.45, 0.13), (0.4, -0.4, 0.1), (-0.5, 0.25, 0.09)):
        T.shape(ellipse_pts(x + dx*r, y + dy*r, cr*r, cr*r, 18), '#cfc9ba', lw=3)
    if face:
        bl = blinkf(t, 3.7)
        for ex in (-0.28, 0.28):
            if bl: T.stroke([(x + ex*r - 0.08*r, y - 0.05*r), (x + ex*r + 0.08*r, y - 0.05*r)], lw=6, col=INK)
            else: T.dot(x + ex*r, y - 0.05*r, 0.07*r, INK)
        T.stroke([(x - 0.18*r, y + 0.25*r), (x, y + 0.33*r), (x + 0.18*r, y + 0.25*r)], lw=6, col=INK)
def sun(T, x, y, r, t, col='#ffcf3a', sh='#ffa020'):
    T.glow(x, y, r, col, ((1.9, 0.10), (1.4, 0.18)))
    T.shape(ellipse_pts(x, y, r, r, 48), col, shadow=sh, lw=8)
def disc(T, x, y, r): T.shape(ellipse_pts(x, y, r, r, 48), '#0b0b1a', lw=8)
def corona(T, x, y, r, t, k=1.0):
    for i in range(18):
        a = i*2*math.pi/18 + 0.1*math.sin(t + i); L_ = r*(1.5 + 0.35*math.sin(i*1.7 + t*1.3))
        T.stroke([(x + r*math.cos(a), y + r*math.sin(a)), (x + L_*math.cos(a), y + L_*math.sin(a))], lw=10, col='#fff6d0', alpha=0.55*k)
    T.glow(x, y, r, '#fffbe8', ((1.7, 0.18*k), (1.3, 0.3*k)))
def tape(T, c, x0, x1, y, k, txt=None, col=GOLD):
    if k <= 0.01: return
    xe = x0 + (x1 - x0)*k
    T.shape(rect(x0, y - 22, xe - x0, 44), '#ffd43b', lw=6)
    for i in range(int((xe - x0)/40)): T.stroke([(x0 + 20 + i*40, y - 22), (x0 + 20 + i*40, y - (2 if i % 5 else -8))], lw=4, col=INK)
    if txt: label(c, txt, (x0 + xe)/2, y - 70, 64, col, 0, 1.0)
def kiko_r(prop=None, txt=None, col=PINK, **kw):
    def f(T, t, t0):
        u = t - t0
        P = dict(brow=0.8, sm=0.6, er=46, look=(-0.6, -0.3), armF=((-120, -200), 20)); P.update(kw)
        sh_kcu(T, t, t0, extra=P)
        if prop: prop(T, t, u)
        if txt: label(T.c, txt, 470, 780, 112 if len(txt) < 12 else 88 if len(txt) < 17 else 70, col, -0.04, back((u - 0.3)/0.3, 1.7))
    return f
def kclose(bgf, txt=None, col=PINK, prop=None, ty=240, tx=560, **kw):
    def f(T, t, t0):
        u = t - t0; bgf(T, t)
        if prop: prop(T, t, u)
        P = dict(brow=0.8, er=50, sm=0.5, look=(-0.5, -0.3)); P.update(kw)
        kiko_at(T, t, 1370, 1330, 1.6, **P)
        if txt: label(T.c, txt, tx, ty, 104 if len(txt) < 13 else 82 if len(txt) < 19 else 64, col, -0.04, back((u - 0.3)/0.3, 1.7))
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
def nova_side(bgf, draw, title=None, tcol=GOLD, nx=230, **kw):
    """board / space scene with a small Nova presenting at the bottom left"""
    def f(T, t, t0):
        u = t - t0; bgf(T, t); draw(T, T.c, t, u)
        cam(T, 960, 540, 1.0); nova_at(T, t, nx, 1150, 0.62, **kw)
        if title: tit(T.c, u, title, 130, 92 if len(title) < 22 else 72, tcol, 0.2)
    return f

# ---------------------------------------------------------------- distance scene (drift)
def bars(T, c, x0, y0, vals, labs, w=120, gap=40, h=420, cols=None, k=1.0, lsize=40):
    for i, (v, lb) in enumerate(zip(vals, labs)):
        x = x0 + i*(w + gap); hh = max(6, h*v*ease(k*1.3 - i*0.05))
        T.shape(rect(x, y0 - hh, w, hh), (cols[i] if cols else SKYB), lw=6)
        label(c, lb, x + w/2, y0 + 40, lsize, '#ffffff', 0, 1.0)
def people(T, x, y, cols, rows, gap, s, n, col=SKYB, k=1.0):
    m = int(cols*rows*k)
    for i in range(min(m, n)):
        px = x + (i % cols)*gap; py = y + (i//cols)*gap
        T.shape(ellipse_pts(px, py - 26*s, 14*s, 14*s, 10), col, lw=3); T.shape(ellipse_pts(px, py + 10*s, 20*s, 18*s, 10, math.pi, 2*math.pi), col, lw=3)
def note(T, c, x, y, w, h, lines_, col='#fff6a8', rot_=0.0, size=60, tcol='#2a5ab0'):
    T.shape(rect(x - w/2, y - h/2, w, h), col, lw=7)
    for i, (txt, tc) in enumerate(lines_):
        label(c, txt, x, y - (len(lines_) - 1)*size*0.6 + i*size*1.2, size, tcol if tc in (None, INK) else tc, rot_, 1.0)

_tit0 = tit
def tit(c, u, s_, y=150, *a, **k): return _tit0(c, u, s_, max(y, 175), *a, **k)
_corona0 = corona
def corona(T, x, y, r, t, k=1.0):
    T.glow(x, y, r, '#ffffff', ((1.55, 0.22*k), (1.25, 0.45*k), (1.08, 0.75*k)))
    for i in range(24):
        a = i*2*math.pi/24 + 0.08*math.sin(t*0.7 + i); L_ = r*(1.35 + 0.45*abs(math.sin(i*2.3 + t*0.5)))
        T.stroke([(x + r*math.cos(a), y + r*math.sin(a)), (x + L_*math.cos(a), y + L_*math.sin(a))], lw=7, col='#fffbe8', alpha=0.7*k)
# ---------------------------------------------------------------- eclipse props
DAY_T, DAY_B = '#3a8ae0', '#bfe4ff'
NIGHT_T, NIGHT_B = '#05071e', '#2a1838'
def sky(T, c, t, cov, sx=960, sy=360, R=150, ground=True, stars=True, ring=False):
    """ground view: the Moon slides over the Sun; cov 0..1 (1 = totality). ring=True: annular (Moon smaller)"""
    cam(T, 960, 540, 1.0)
    d = 0.0 if ring else clamp((cov - 0.8)/0.2)**1.5
    grad(T, mixc(DAY_T, NIGHT_T, d), mixc(DAY_B, NIGHT_B, d), 1080)
    if stars and d > 0.7:
        for (x, y, r, p) in STARS[:60]:
            if y < 700: T.dot(x, y, r*0.9, '#e8ecff')
    mr = R*(0.86 if ring else 1.03); mx = sx + (1 - cov)*(R + mr + 10)
    if cov >= 0.998 and not ring:
        corona(T, sx, sy, R, t, 1.0); disc(T, sx, sy, mr)
    else:
        sun(T, sx, sy, R, t)
        cx = c; cx.save(); X, Y = T.xf((sx, sy)); cx.new_path(); cx.arc(X, Y, R*T.z*1.02, 0, 2*math.pi); cx.clip()
        T.flat(ellipse_pts(mx, sy, mr, mr, 48), '#0b0b1a', 1.0); cx.restore()
        if 0.975 < cov < 0.998 and not ring:
            a = 0.2; T.glow(sx + R*math.cos(a), sy - R*math.sin(a), 30, '#ffffff', ((3.5, 0.35), (1.6, 0.9)))
    if ground:
        if d > 0.2: T.flat(rect(-100, 700, 2200, 140), ORNG, 0.55*d)
        T.shape([(-100, 1100), (-100, 800), (300, 760), (700, 810), (1100, 750), (1500, 800), (2100, 770), (2100, 1100)],
                mixc('#e8b878', '#3a2a36', d), shadow=mixc('#c8985a', '#2a1e2a', d), lw=8)
    return d
def geo(T, c, t, my=540, er=230, ex=1560, ey=540, mx=800, pen=True, sr=300):
    """side view: Sun (left), Moon, Earth with the two shadows"""
    space(T, t); sun(T, -120, 540, sr, t)
    mr = 44; tipx = ex - er*0.9
    if pen: T.flat([(mx, my - mr), (tipx, my - 150), (tipx, my + 150), (mx, my + mr)], '#000008', 0.35)
    T.flat([(mx, my - mr), (tipx + 30, my), (mx, my + mr)], '#000000', 0.85)
    earth(T, ex, ey, er, t)
    if abs(my - ey) < er*0.7:
        T.flat(ellipse_pts(ex - er*0.93, my, 20, 30, 16), '#000000', 0.9)
        T.flat(ellipse_pts(ex - er*0.9, my, 45, 120, 24), '#000010', 0.35)
    moon(T, mx, my, mr, glow=False)
def globe_shadow(T, t, x, y, r, k, path=True):
    earth(T, x, y, r, t, spin=0.0)
    px = x - r*0.8 + 1.6*r*k; py = y - 0.25*r + 0.35*r*k
    if path: T.stroke([(x - r*0.8, y - 0.25*r), (px, py)], lw=8, col='#1a1030', alpha=0.5)
    T.flat(ellipse_pts(px, py, r*0.32, r*0.24, 28), '#000010', 0.35); T.flat(ellipse_pts(px, py, r*0.07, r*0.06, 18), '#000000', 0.9)
STOPS = [('SPAIN', 0), ('MOROCCO', 1), ('ALGERIA', 2), ('TUNISIA', 3), ('LIBYA', 4), ('EGYPT', 5), ('SAUDI ARABIA', 6), ('YEMEN', 7), ('SOMALIA', 8)]
def route(T, c, u, k, d=0.2, upto=9, hi=None):
    x0, x1 = 150, 1770; xs = lambda i: x0 + (x1 - x0)*i/8; ys = lambda i: 560 + 90*math.sin(i*0.9)
    pts = [(xs(i/4), ys(i/4)) for i in range(33)]
    T.stroke(pts, lw=90, col='#2a2050', alpha=0.9); T.stroke(pts, lw=22, col=LILAC, alpha=0.8)
    for nm, i in STOPS[:upto]:
        kk = back((u - d - i*0.18)/0.3, 1.4)
        if kk <= 0.02: continue
        col = GOLD if nm == hi else '#ffffff'
        T.shape(ellipse_pts(xs(i), ys(i), 26*kk, 26*kk, 18), col, lw=6)
        label(c, nm, xs(i), ys(i) + (-100 if i % 2 == 0 else 110), (54 if len(nm) < 9 else 46)*kk, col, 0, 1.0)
    sx = x0 + (x1 - x0)*k; sy = 560 + 90*math.sin(8*k*0.9)
    T.flat(ellipse_pts(sx, sy, 80, 60, 24), '#000000', 0.75)
def jet(T, x, y, s=1.0, t=0.0, windows=True):
    """generic supersonic delta-wing jet, no markings"""
    T.shape([(x - 330*s, y + 10*s), (x + 300*s, y - 10*s), (x + 420*s, y + 12*s), (x + 300*s, y + 32*s), (x - 330*s, y + 40*s)], '#f4f6fb', shadow='#c8cedc', lw=7)
    T.shape([(x - 250*s, y + 30*s), (x + 120*s, y + 30*s), (x - 300*s, y + 150*s)], '#e3e7f0', shadow='#b8c0d0', lw=7)
    T.shape([(x - 300*s, y + 10*s), (x - 250*s, y - 110*s), (x - 200*s, y - 110*s), (x - 190*s, y + 10*s)], '#e3e7f0', lw=6)
    for i in range(9): T.dot(x - 180*s + i*48*s, y + 12*s, 7*s, '#3a5a8a')
    if windows:
        for i in range(4): T.shape(ellipse_pts(x - 90*s + i*55*s, y - 6*s, 14*s, 8*s, 12), '#1b2a4a', lw=3)
def glasses(T, x, y, s=1.0, col='#ffd43b'):
    for dx in (-110, 110): T.shape(rect(x + dx*s - 95*s, y - 55*s, 190*s, 110*s), '#141418', lw=7)
    T.shape(rect(x - 300*s, y - 60*s, 600*s, 24*s), col, lw=6); T.stroke([(x - 15*s, y - 20*s), (x + 15*s, y - 20*s)], lw=10*s, col=col)
def thermo(T, c, x, y, lvl, s=1.0):
    T.shape(rect(x - 40*s, y - 300*s, 80*s, 320*s), '#ffffff', lw=7); T.shape(ellipse_pts(x, y + 40*s, 70*s, 70*s, 24), '#ff3a4a', lw=7)
    T.flat(rect(x - 20*s, y - 280*s*lvl, 40*s, 280*s*lvl + 30*s), '#ff3a4a', 1.0)
def bird(T, x, y, s=1.0, t=0.0, sing=True):
    T.shape(ellipse_pts(x, y, 60*s, 44*s, 20), '#ff9a3d', lw=6); T.shape(ellipse_pts(x + 50*s, y - 30*s, 32*s, 30*s, 16), '#ff9a3d', lw=6)
    T.dot(x + 60*s, y - 36*s, 6*s, INK); T.shape([(x + 80*s, y - 30*s), (x + 112*s, y - 22*s), (x + 80*s, y - 16*s)], GOLD, lw=4)
    if sing:
        for i in range(2): T.stroke([(x + 130*s + i*40*s, y - 60*s - 20*math.sin(t*6 + i)), (x + 150*s + i*40*s, y - 80*s - 20*math.sin(t*6 + i))], lw=6, col='#ffffff')
def cricket(T, x, y, s=1.0, t=0.0):
    T.shape(ellipse_pts(x, y, 90*s, 36*s, 20), '#5cc35a', shadow='#3a9a40', lw=6); T.shape(ellipse_pts(x + 90*s, y - 10*s, 30*s, 28*s, 14), '#5cc35a', lw=6)
    T.dot(x + 100*s, y - 16*s, 6*s, INK); T.stroke([(x + 110*s, y - 30*s), (x + 190*s, y - 110*s)], lw=4, col=INK)
    T.stroke([(x - 20*s, y + 20*s), (x - 80*s, y - 50*s + 10*math.sin(t*20)), (x - 120*s, y + 40*s)], lw=6, col='#3a9a40')
def thumb_hand(T, x, y, s=1.0):
    T.shape(rect(x - 45*s, y - 40*s, 90*s, 260*s), '#ffd2b0', shadow='#e8b890', lw=7); T.shape(ellipse_pts(x, y - 40*s, 45*s, 50*s, 20), '#ffd2b0', lw=7)
def tower(T, x, y, s=1.0):
    T.shape(rect(x - 40*s, y - 300*s, 80*s, 300*s), '#8a9ab8', lw=5)
    for j in range(6): T.flat(rect(x - 25*s, y - 280*s + j*45*s, 50*s, 20*s), '#ffe88a', 0.9)
def timer(c, x, y, secs, size=200, col=GOLD):
    m = int(secs)//60; s_ = int(secs) % 60; label(c, f'{m}:{s_:02d}', x, y, size, col, 0, 1.0)
def SKY(cov, **kw): return lambda T, t: sky(T, T.c, t, cov, **kw)

# ---------------------------------------------------------------- 1 cold open
def sh_o1(T, t, t0):
    u = t - t0 + 0.0; c = T.c
    sky(T, c, t, 1.0, sx=960, sy=360, R=125)
    label(c, '6 MIN 23 SEC', 960, 640, 150, GOLD, -0.02, 1.0); label(c, 'OF NIGHT AT NOON', 960, 780, 76, '#ffffff', 0, 1.0)
    label(c, '2 AUG', 330, 300, 110, '#ffffff', -0.04, 1.0); label(c, '2027', 1590, 300, 120, '#ffffff', 0.04, 1.0)
sh_o2 = kclose(SKY(0.6, ground=False, sx=560, sy=560, R=170), 'AT LUNCHTIME?!', GOLD, ty=180, tx=560, brow=1.0, sm=-0.6, o=0.9, er=56, look=(-0.7, -0.4))
def sh_o3(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 1.0, sx=960, sy=330, R=130)
    bird(T, 380, 650, 0.8, t, sing=False); thermo(T, c, 1620, 640, 1 - 0.3*ease((u - 1.0)/2.0), 0.8)
    pop(c, u, 'STARS', 420, 160, 80, '#ffffff', 0.3); pop(c, u, 'COLDER', 1620, 160, 80, SKYB, 1.2); pop(c, u, 'BIRDS GO QUIET', 380, 520, 60, ORNG, 2.2)
    pop(c, u, 'THE CORONA', 960, 580, 76, GOLD, 3.4)
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    x0, x1 = 160, 1760; sx = lambda y: x0 + (x1 - x0)*(y - 1990)/(2120 - 1990)
    T.stroke([(x0, 560), (x1, 560)], lw=10, col='#ffffff')
    for y, col, lab, dl in ((1991, '#8a7ab0', '1991', 0.3), (2027, GOLD, '2027', 1.0), (2114, RED, '2114', 2.0)):
        kk = back((u - dl)/0.3, 1.5)
        if kk > 0.02: T.stroke([(sx(y), 500), (sx(y), 620)], lw=12, col=col); label(c, lab, sx(y), 420, 100*kk, col, 0, 1.0)
    k = ease((u - 1.4)/1.2); T.flat(rect(sx(2027), 540, (sx(2114) - sx(2027))*k, 40), RED, 0.4)
    pop(c, u, 'NOTHING LONGER ON LAND', 1300, 720, 66, '#ffffff', 2.2); tit(c, u, 'THE LONGEST IN OUR LIFETIME', 160, 90, GOLD, 0.1)
sh_o5 = card3("BY THE END, YOU'LL KNOW...", [
    ('HOW IT WORKS', GOLD, lambda T, a, x, y: (sun(T, x - 150, y, 80, a), moon(T, x + 10, y, 30, glow=False), earth(T, x + 170, y, 70, a))),
    ('WHY SO LONG', PINK, lambda T, a, x, y: timer(T.c, x, y, min(383, 60 + a*80), 150, PINK)),
    ('74 MINUTES?!', SKYB, lambda T, a, x, y: jet(T, x + 20, y, 0.6, a))], 1.3, DARK)
sh_o6 = kclose(SKY(1.0, ground=False, sx=560, sy=520, R=150), "I'M STAYING!", GOLD, ty=830, tx=560, sm=0.9, brow=0.8, armF=((-220, -240), 10), armB=((200, -240), -10))

# ---------------------------------------------------------------- 2 what is it
def sh_q1(T, t, t0):
    u = t - t0; c = T.c; mx = 1240 - 440*ease((u - 0.3)/2.5); geo(T, c, t, mx=mx, pen=mx < 900)
    pop(c, u, 'SUN', 160, 880, 80, GOLD, 0.2); pop(c, u, 'MOON', mx, 440, 60, '#ffffff', 0.6); pop(c, u, 'EARTH', 1560, 860, 70, SKYB, 0.4)
    tit(c, u, 'THE MOON GETS IN THE WAY', 120, 84, GOLD, 0.1)
def sh_q2(T, t, t0):
    u = t - t0; c = T.c; space(T, t); globe_shadow(T, t, 960, 560, 330, clamp((u - 0.2)/4.0)); tit(c, u, 'ITS SHADOW LANDS ON EARTH', 120, 84, GOLD, 0.2)
def sh_q3(T, t, t0):
    u = t - t0; c = T.c; geo(T, c, t); T.stroke(ellipse_pts(1350, 540, 60, 160, 30), lw=8, col=GOLD, alpha=0.8 + 0.2*math.sin(t*6))
    pop(c, u, 'OUTER SHADOW = PARTIAL', 1000, 130, 80, GOLD, 0.3)
    sun(T, 1700, 860, 80, t); T.flat(ellipse_pts(1660, 850, 70, 70, 30), '#0b0b1a', 1.0)
def sh_q4(T, t, t0):
    u = t - t0; c = T.c; geo(T, c, t); T.stroke(ellipse_pts(1355, 540, 28, 36, 20), lw=8, col=RED, alpha=0.8 + 0.2*math.sin(t*6))
    pop(c, u, 'INNER SHADOW = TOTAL', 1000, 130, 80, RED, 0.3)
    corona(T, 1700, 860, 70, t, ease((u - 1.5)/0.6)); disc(T, 1700, 860, 72)
sh_q5 = kiko_r(lambda T, t, u: (T.shape(ellipse_pts(1520, 400, 90, 90, 30), '#0b0b1a', lw=6), T.stroke([(1440, 330), (1400, 250)], lw=14, col='#ffd2b0'), T.stroke([(1600, 330), (1640, 250)], lw=14, col='#ffd2b0')),
               'SHADOW PUPPETS!', PINK, brow=0.9, sm=0.9, o=0.6, look=(0.6, -0.3))
def sh_q6(T, t, t0):
    u = t - t0; c = T.c; space(T, t); globe_shadow(T, t, 700, 560, 330, 0.45)
    k = ease((u - 0.6)/0.8); T.stroke([(700 - 330*0.8 + 1.6*330*0.45, 560 - 82 + 0.35*330*0.45), (1350, 450)], lw=5, col='#ffffff', alpha=k)
    T.shape(ellipse_pts(1500, 470, 220*k + 1, 160*k + 1, 30), '#1a1030', lw=7); T.flat(ellipse_pts(1500, 470, 120*k + 1, 90*k + 1, 24), '#000000', 0.9)
    pop(c, u, '258 KM', 1500, 700, 110, GOLD, 1.2); pop(c, u, '(160 MILES)', 1500, 810, 66, '#ffffff', 1.6); tit(c, u, 'THE DARK SPOT IS SMALL', 130, 90, GOLD, 0.1)
def sh_q7(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 0.96, sx=960, sy=330, R=140)
    kiko_at(T, t, 620, 900, 0.7, face=1, look=(0.5, -0.8)); nova_at(T, t, 1300, 900, 0.7, face=-1, look=(-0.4, -0.8))
    pop(c, u, 'RIGHT PLACE, RIGHT TIME', 960, 600, 80, GOLD, 0.3)

# ---------------------------------------------------------------- 3 the 400x match
sh_c1 = kiko_r(lambda T, t, u: (sun(T, 1540, 360, 150, t), moon(T, 1300, 520, 26, glow=False)), 'HOW?!', GOLD, brow=1.0, sm=-0.4, o=0.8, er=54, look=(0.6, -0.4))
def sh_c2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); k = ease((u - 0.3)/1.5)
    sun(T, 1250, 560, 60 + 340*k, t); moon(T, 380, 560, 30, glow=False)
    pop(c, u, 'MOON', 380, 660, 60, '#ffffff', 0.3); pop(c, u, '400x WIDER', 1250, 560, 130, RED, 1.8); tit(c, u, 'THE SUN', 140, 110, GOLD, 0.1)
def sh_c3(T, t, t0):
    u = t - t0; c = T.c; space(T, t); k = ease((u - 0.3)/2.0)
    earth(T, 160, 560, 70, t); moon(T, 300, 560, 18, glow=False); sun(T, 300 + 1400*k + 60, 560, 80, t)
    tape(T, c, 160, 300 + 1400*k, 700, 1.0, None); pop(c, u, '400x FARTHER', 960, 800, 110, GOLD, 2.0); tit(c, u, 'BUT ALSO...', 140, 100, '#ffffff', 0.1)
def sh_c4(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 0.0, sx=600, sy=420, R=170, ground=True)
    moon(T, 1320, 420, 170 - 2, glow=False); arrowh(T, 820, 420, 1120, 420, '#ffffff', 10, ease((u - 0.6)/0.4))
    pop(c, u, 'SAME SIZE IN THE SKY!', 960, 150, 96, GOLD, 0.2)
def sh_c5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, DAY_T, DAY_B, 1080)
    T.shape(rect(-100, 760, 2200, 400), '#8ad070', lw=6); tower(T, 1100, 760, 1.0)
    k = ease((u - 0.6)/1.2); thumb_hand(T, 1500 - 400*k, 700, 2.2)
    pop(c, u, 'YOUR THUMB HIDES A BUILDING!', 960, 140, 84, GOLD, 0.2)
sh_c6 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), grad(T, DAY_T, DAY_B, 1080)), 'ECLIPSE MACHINE!', PINK, lambda T, t, u: (sun(T, 560, 460, 90, t), thumb_hand(T, 560 + 60*math.sin(t*2), 560, 1.6)),
               ty=830, tx=560, sm=1.0, brow=0.9, armF=((-220, -240), 10))

# ---------------------------------------------------------------- 4 why not every month
sh_t1 = kiko_r(lambda T, t, u: (moon(T, 1520 + 110*math.cos(t*1.5), 400 + 40*math.sin(t*1.5), 40, glow=False), earth(T, 1520, 400, 60, t)), 'EVERY MONTH?', SKYB, brow=1.0, sm=-0.2, o=0.5, look=(0.6, -0.4))
def tilt_scene(T, c, t, u, mpos, tilt=0.2):
    space(T, t); sun(T, -120, 540, 300, t)
    ex, ey = 1400, 540; T.stroke([(250, 540), (1800, 540)], lw=4, col='#8a8ac0', alpha=0.6)
    a = tilt; pts = [(ex + 380*math.cos(v)*math.cos(a) - 0, ey - 380*math.cos(v)*math.sin(a) + 40*math.sin(v)) for v in [i*2*math.pi/60 for i in range(61)]]
    T.stroke(pts, lw=5, col=LILAC, alpha=0.8)
    v = mpos; mx = ex + 380*math.cos(v)*math.cos(a); my = ey - 380*math.cos(v)*math.sin(a)
    if mx < ex:
        T.flat([(mx, my - 30), (ex + 60, my - 6 + (my - ey)*0.2), (mx, my + 30)], '#000000', 0.7)
    earth(T, ex, ey, 150, t); moon(T, mx, my, 34, glow=False)
    return my
def sh_t2(T, t, t0):
    u = t - t0; c = T.c; tilt_scene(T, c, t, u, math.pi*1.0, 0.13 + 0.07*ease((u - 0.2)/1.0))
    label(c, '5°', 900, 420, 110, GOLD, 0, back((u - 1.0)/0.3, 1.5)); tit(c, u, "THE MOON'S PATH IS TILTED", 130, 88, GOLD, 0.1)
def sh_t3(T, t, t0):
    u = t - t0; c = T.c; my = tilt_scene(T, c, t, u, math.pi, 0.25 if (u % 3.0) < 1.5 else -0.25)
    stamp(c, u, 'MISS!', 0.8, 1400, 860, 100, RED, -0.08); tit(c, u, 'ABOVE... OR BELOW', 130, 96, GOLD, 0.1)
def sh_t4(T, t, t0):
    u = t - t0; c = T.c; tilt_scene(T, c, t, u, math.pi*0.55 + math.pi*0.45*ease((u - 0.2)/2.0), 0.0)
    stamp(c, u, 'LINED UP!', 2.4, 1400, 860, 100, '#2a9a40', -0.08); tit(c, u, 'SUN, MOON, EARTH IN A LINE', 130, 86, GOLD, 0.1)
def sh_t5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i, m in enumerate('JFMAMJJASOND'):
        hot = i in (1, 7); x = 200 + i*138; kk = back((u - 0.2 - i*0.08)/0.3, 1.3)
        T.shape(rect(x - 55, 420, 110, 160), GOLD if hot else '#2a2a60', lw=6); label(c, m, x, 500, 70*kk + 1, INK if hot else '#ffffff', 0, 1.0)
    pop(c, u, 'ECLIPSE SEASON', 476, 690, 56, GOLD, 1.4); pop(c, u, 'ECLIPSE SEASON', 1304, 690, 56, GOLD, 1.6)
    tit(c, u, 'ABOUT TWICE A YEAR', 160, 100, GOLD, 0.1); label(c, '(example)', 960, 800, 44, '#a0a0d0', 0, 1.0)
def sh_t6(T, t, t0):
    u = t - t0; c = T.c; space(T, t); globe_shadow(T, t, 960, 560, 360, clamp((u - 0.2)/3.5)); tit(c, u, 'ONLY A THIN STRIP', 120, 96, GOLD, 0.1)
sh_t7 = kclose(lambda T, t: ROOM(T, t) if False else (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#1f2450')), 'YEARS?!', PINK,
               lambda T, t, u: (label(T.c, 'WAITING...', 560, 480, 100, '#ffffff', -0.04, 1.0), timer(T.c, 560, 650, (u*40) % 3600, 120, GOLD)), ty=250, brow=1.0, sm=-0.5, o=0.8, er=54)

# ---------------------------------------------------------------- 5 ring of fire
def orbit_scene(T, c, t, v, lab=True):
    space(T, t); ex, ey = 960, 560
    pts = [(ex + 200 + 560*math.cos(a), ey + 300*math.sin(a)) for a in [i*2*math.pi/70 for i in range(71)]]
    T.stroke(pts, lw=5, col=LILAC, alpha=0.8); earth(T, ex, ey, 110, t)
    mx = ex + 200 + 560*math.cos(v); my = ey + 300*math.sin(v); moon(T, mx, my, 40, glow=False)
    if lab: label(c, 'CLOSE', 540, 560, 60, MINT, 0, 1.0); label(c, 'FAR', 1830, 560, 60, RED, 0, 1.0)
def sh_a1(T, t, t0):
    u = t - t0; orbit_scene(T, T.c, t, u*0.9); tit(T.c, u, 'NOT A PERFECT CIRCLE', 130, 100, GOLD, 0.1)
def sh_a2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    moon(T, 560, 540, 230, glow=False); moon(T, 1360, 540, 200, glow=False)
    pop(c, u, 'CLOSE = BIGGER', 560, 860, 80, MINT, 0.4); pop(c, u, 'FAR = SMALLER', 1360, 860, 80, RED, 1.6); tit(c, u, 'SAME MOON, TWO SIZES', 130, 96, GOLD, 0.1)
def sh_a3(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, clamp((u - 0.2)/2.5), sx=960, sy=380, R=180, ring=True)
    if u > 2.7: T.glow(960, 380, 180, '#ffb020', ((1.15, 0.5),))
    stamp(c, u, 'RING OF FIRE!', 2.8, 960, 720, 100, ORNG, -0.06); tit(c, u, 'MOON FAR AWAY', 120, 90, '#ffffff', 0.1)
def sh_a4(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, clamp((u - 0.2)/2.2), sx=960, sy=380, R=180)
    stamp(c, u, 'TOTAL!', 2.6, 960, 720, 110, '#2a9a40', -0.06); tit(c, u, 'MOON CLOSE', 120, 90, '#ffffff', 0.1)
sh_a5 = kiko_r(lambda T, t, u: (moon(T, 1520, 400, 60 + 40*(0.5 + 0.5*math.sin(t*2)), glow=False)), 'BIGGER SHADOW?', SKYB, brow=0.9, sm=0.1, o=0.5, look=(0.6, -0.4))
def sh_a6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); moon(T, 600, 540, 240, glow=False)
    timer(c, 1380, 520, 120 + 263*ease((u - 0.5)/2.5), 220, GOLD); stamp(c, u, 'SECRET #1', 2.8, 1380, 800, 90, PINK, -0.08)
    tit(c, u, 'BIGGER MOON = LONGER DARKNESS', 130, 80, GOLD, 0.1)

# ---------------------------------------------------------------- 6 why 2027 is so long (re-hook)
def sh_w1(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 1.0, sx=960, sy=480, R=200, ground=False)
    pop(c, u, 'THE BIG QUESTION', 960, 170, 110, GOLD, 0.2); pop(c, u, 'WHY SO LONG?', 960, 850, 96, '#ffffff', 1.4)
def sh_w2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    bars(T, c, 500, 820, [0.3, 0.45, 0.12, 0.38], ['ECLIPSE A', 'ECLIPSE B', 'ECLIPSE C', 'ECLIPSE D'], 180, 80, 560, [SKYB, SKYB, SKYB, SKYB], ease((u - 0.3)/2.0), 38)
    pop(c, u, '2-3 MIN', 1700, 500, 90, '#ffffff', 1.6); pop(c, u, 'OR LESS!', 1700, 620, 70, RED, 2.4)
    tit(c, u, 'MOST TOTAL ECLIPSES', 140, 96, GOLD, 0.1); label(c, '(examples)', 960, 250, 44, '#a0a0d0', 0, 1.0)
def sh_w3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    bars(T, c, 380, 820, [0.3, 0.45, 0.12, 0.38, 1.0], ['A', 'B', 'C', 'D', '2027'], 180, 80, 560, [SKYB, SKYB, SKYB, SKYB, GOLD], 1.0, 50)
    pop(c, u, '6:23', 1440 + 90, 190, 120, GOLD, 0.3)
    for i in range(3): pop(c, u, '★', 1760, 360 + i*150, 110, PINK, 1.2 + i*0.5)
    tit(c, u, '3 LUCKY THINGS AT ONCE', 110, 80, '#ffffff', 0.1, x=760)
def sh_w4(T, t, t0):
    u = t - t0; c = T.c; space(T, t); k = ease((u - 0.3)/2.0)
    earth(T, 360, 560, 160, t); moon(T, 1500 - 600*k, 560, 60 + 50*k, glow=False, face=True, t=t)
    arrowh(T, 1500 - 600*k + 130, 560, 1500 - 600*k + 280, 560, GOLD, 10, 1.0 - k) if k < 0.95 else None
    stamp(c, u, '#1', 0.2, 180, 160, 100, PINK, -0.1); pop(c, u, 'MOON CLOSE = LOOKS BIGGER', 1060, 830, 76, GOLD, 1.4)
def sh_w5(T, t, t0):
    u = t - t0; c = T.c; space(T, t); k = ease((u - 0.3)/2.0)
    sun(T, 400 - 200*k, 560, 200 - 40*k, t); earth(T, 1500 + 200*k, 560, 80, t)
    stamp(c, u, '#2', 0.2, 180, 160, 100, PINK, -0.1); pop(c, u, 'EARTH FAR = SUN LOOKS SMALLER', 1060, 830, 70, GOLD, 1.4)
    pop(c, u, 'EARLY AUGUST', 1500, 330, 70, '#ffffff', 0.9)
def sh_w6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    sun(T, 560, 540, 170, t); moon(T, 1360, 540, 220, glow=False, face=True, t=t)
    pop(c, u, 'SMALL SUN', 560, 860, 76, GOLD, 0.2); pop(c, u, 'BIG MOON', 1360, 860, 76, '#ffffff', 0.6)
    nova_at(T, t, 210, 1150, 0.5); stamp(c, u, 'MOON WINS!', 1.2, 960, 200, 110, '#2a9a40', -0.06)
def sh_w7(T, t, t0):
    u = t - t0; c = T.c; space(T, t); earth(T, 960, 560, 330, t, spin=0.6)
    T.stroke([(630, 560), (1290, 560)], lw=10, col=GOLD, alpha=0.9); arrowh(T, 700, 640, 1220, 640, '#ffffff', 12, ease((u - 0.5)/0.8))
    stamp(c, u, '#3', 0.2, 180, 160, 100, PINK, -0.1); pop(c, u, 'EQUATOR', 960, 500, 70, GOLD, 0.6)
    pop(c, u, '~1,600 KM/H (1,000 MPH)', 960, 940 - 80, 76, '#ffffff', 1.6)
def sh_w8(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#3a1f5a', '#1a1040', 1080)
    T.shape(rect(-100, 700, 2200, 400), '#e8b878', lw=6)
    gx = (u*260) % 300
    for i in range(9): T.stroke([(i*300 - gx, 760), (i*300 - gx + 120, 760)], lw=10, col='#c8985a')
    sx = 300 + 220*u; T.flat(ellipse_pts(sx, 730, 240, 40, 30), '#000000', 0.8)
    pop(c, u, 'SHADOW: 1,700+ KM/H', 960, 200, 90, GOLD, 0.2); pop(c, u, 'GROUND: CHASING IT!', 960, 360, 76, MINT, 1.6)
    arrowh(T, 200, 560, 700, 560, MINT, 12, ease((u - 1.8)/0.5)); arrowh(T, 900, 480, 1500, 480, GOLD, 12, ease((u - 0.5)/0.5))
def sh_w9(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 2200, 1300), '#14403f')
    T.shape(rect(-100, 800, 2200, 90), '#8a9ab8', lw=6)
    for i in range(12): T.stroke([((i*200 - u*160) % 2200 - 100, 845), ((i*200 - u*160) % 2200 - 20, 845)], lw=8, col='#5a6a88')
    kiko_at(T, t, 900, 800, 0.7, face=1, look=(0.6, -0.2), legL=(12*math.sin(t*10), 0), legR=(-12*math.sin(t*10), 0))
    pop(c, u, 'MOVING WALKWAY!', 960, 160, 100, GOLD, 0.3); pop(c, u, 'SHADOW STAYS LONGER', 960, 330, 76, '#ffffff', 1.6)

# ---------------------------------------------------------------- 7 where to see it
def sh_p1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); k0 = ease((u - 3.2)/0.5)
    if u < 3.2:
        pop(c, u, 'THE WEIRDEST PART', 960, 380, 120, GOLD, 0.2); pop(c, u, 'IS STILL COMING...', 960, 540, 100, '#ffffff', 0.9); jet(T, 960 + 200*u, 780, 0.6, t)
    else:
        route(T, c, u - 3.2, 0.02 + 0.06*ease((u - 3.2)/3.0), upto=1); pop(c, u, 'ATLANTIC', 150, 820, 60, SKYB, 3.4); tit(c, u, 'THE PATH OF TOTALITY', 140, 100, GOLD, 3.3)
def sh_p2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); route(T, c, u, 0.1 + 0.4*ease(u/3.0), d=-0.6, upto=5); tit(c, u, 'ACROSS NORTH AFRICA', 140, 100, GOLD, 0.1)
def sh_p3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); route(T, c, u, 0.55 + 0.08*ease(u/2.0), d=-3, upto=6, hi='EGYPT')
    stamp(c, u, 'LUXOR: 6:23', 1.0, 1160, 860, 80, GOLD, -0.05); tit(c, u, 'THE LONGEST DARKNESS', 140, 100, GOLD, 0.1)
def sh_p4(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); route(T, c, u, 0.63 + 0.37*ease(u/4.0), d=-3, upto=9, hi='EGYPT'); pop(c, u, 'INDIAN OCEAN', 1700, 860, 56, SKYB, 3.0)
    tit(c, u, 'ALL THE WAY TO SOMALIA', 140, 100, GOLD, 0.1)
def sh_p5(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); people(T, 180, 380, 26, 6, 60, 0.9, 156, SKYB, ease((u - 0.2)/2.0))
    pop(c, u, '~89 MILLION PEOPLE', 960, 180, 110, GOLD, 0.3); pop(c, u, 'LIVE IN THE PATH', 960, 860, 80, '#ffffff', 1.6)
sh_p6 = kiko_r(lambda T, t, u: label(T.c, 'USA?', 1520, 380, 150, SKYB, 0.05*math.sin(t*3), 1.0), 'AND AMERICA?', SKYB, brow=1.0, sm=-0.2, o=0.5, look=(0.6, -0.4))
def sh_p7(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 0.15, sx=1100, sy=420, R=190, ground=False)
    T.shape(rect(-100, 760, 2200, 400), '#6ab86a', lw=6); nova_at(T, t, 320, 1150, 0.62)
    pop(c, u, 'JUST A TINY BITE', 1100, 760, 90, GOLD, 0.6); pop(c, u, '(FAR NORTHEAST ONLY)', 1100, 870 - 20, 56, '#ffffff', 1.4)
def sh_p8(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); jet(T, 700 + 80*u, 420 - 20*u, 0.9, t, windows=False)
    note(T, c, 1450, 600, 520, 360, [('TRIP PLAN:', INK), ('2 AUG 2027', '#e0203a'), ('ECLIPSE!', INK)], '#fff6a8', 0.04, 64)
    pop(c, u, 'NEXT THIS LONG: 2114', 760, 820, 76, GOLD, 1.6)

# ---------------------------------------------------------------- 8 totality
def sh_f1(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 0.75 + 0.2*ease(u/3.5), sx=960, sy=380, R=200); tit(c, u, 'A THINNER AND THINNER CRESCENT', 120, 80, '#ffffff', 0.1)
def sh_f2(T, t, t0):
    u = t - t0; c = T.c; cov = 0.98 + 0.017*ease(u/3.0); sky(T, c, t, cov, sx=960, sy=420, R=240, ground=False)
    if u < 2.4:
        for i in range(5): a = 0.05 + i*0.12; T.glow(960 + 240*math.cos(a), 420 - 240*math.sin(a), 12, '#ffffff', ((2.4, 0.5), (1.2, 0.9)))
    pop(c, u, "BAILY'S BEADS", 480, 170, 80, GOLD, 0.3); pop(c, u, 'THE DIAMOND RING!', 960, 850, 96, '#ffffff', 2.4)
def sh_f3(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 1.0, sx=960, sy=430, R=220, ground=False)
    pop(c, u, 'THE CORONA', 960, 110, 110, GOLD, 0.6); pop(c, u, 'ONLY DURING TOTALITY', 960, 860, 76, '#ffffff', 2.0)
def sh_f4(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 1.0, sx=960, sy=380, R=130)
    for (x, y, dl) in ((500, 260, 0.4), (1400, 200, 1.0), (1650, 450, 1.6)):
        k = ease((u - dl)/0.6); T.glow(x, y, 14, '#ffffff', ((3.0, 0.4*k), (1.2, 0.9*k)))
    pop(c, u, 'A PLANET!', 500, 340, 56, '#ffffff', 0.8); tit(c, u, 'STARS IN THE DAYTIME', 110, 96, GOLD, 0.1)
def sh_f5(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 1.0, sx=960, sy=300, R=110)
    T.glow(960, 800, 900, ORNG, ((1.0, 0.25 + 0.1*math.sin(t*2)),)); kiko_at(T, t, 700, 950, 0.6, face=1, look=(0.8, -0.3)); nova_at(T, t, 1250, 950, 0.6, face=-1, look=(-0.8, -0.3))
    pop(c, u, 'A 360° SUNSET', 960, 560, 96, GOLD, 0.4)
def sh_f6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); thermo(T, c, 960, 640, 0.75 - 0.25*ease((u - 0.4)/2.0), 1.3)
    pop(c, u, '-5°C', 1400, 460, 150, SKYB, 1.6); pop(c, u, '(-10°F)', 1400, 620, 90, '#ffffff', 2.0); tit(c, u, 'IT GETS COLDER', 130, 100, GOLD, 0.1)
def sh_f7(T, t, t0):
    u = t - t0; c = T.c; sky(T, c, t, 1.0, sx=960, sy=240, R=100)
    bird(T, 540, 640, 1.1, t, sing=False); cricket(T, 1380, 780, 1.2, t)
    pop(c, u, 'SHHH...', 540, 480, 76, ORNG, 0.6); pop(c, u, 'CHIRP! CHIRP!', 1380, 600, 76, MINT, 2.0); tit(c, u, 'ANIMALS THINK IT IS EVENING', 110, 76, GOLD, 0.1)
sh_f8 = kclose(SKY(1.0, ground=False, sx=560, sy=260, R=110), 'BEDTIME?!', MINT, lambda T, t, u: cricket(T, 560, 640, 1.4, t), ty=830, tx=560, sm=0.9, brow=0.9, o=0.6)

# ---------------------------------------------------------------- 9 chase the shadow (biggest wow)
def sh_x1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); timer(c, 960, 520, 383, 260, GOLD)
    pop(c, u, 'WHAT IF YOU CHASED THE SHADOW?', 960, 160, 80, '#ffffff', 0.6); label(c, '?', 1560, 460, 200, PINK, 0.05*math.sin(t*3), back((u - 1.6)/0.3, 1.5))
def sh_x2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#2f7fe0', '#bfe4ff', 1080)
    jet(T, 960 + 30*math.sin(t), 520, 1.5, t); stamp(c, u, '1973', 0.8, 1500, 220, 110, RED, 0.08); tit(c, u, 'A SUPERSONIC JET', 160, 100, GOLD, 0.1)
def sh_x3(T, t, t0):
    u = t - t0; c = T.c; space(T, t); globe_shadow(T, t, 960, 560, 330, 0.25 + 0.3*ease(u/4.0))
    pop(c, u, '30 JUNE 1973', 960, 130, 100, GOLD, 0.2); pop(c, u, 'OVER AFRICA: UP TO 7 MIN', 960, 960 - 100, 76, '#ffffff', 1.6)
def sh_x4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, mixc('#2f7fe0', '#101432', ease((u - 1.0)/2.0)), '#8ab0e0', 1080)
    for i in range(5): T.shape(ellipse_pts((i*460 - u*80) % 2300 - 200, 900, 260, 70, 24), '#ffffff', lw=5, alpha=0.9)
    jet(T, 500 + 150*u, 700 - 90*u, 0.9, t); pop(c, u, 'ABOVE THE CLOUDS', 1200, 200, 90, GOLD, 0.4)
    T.flat(ellipse_pts(1900 - 80*u, 400, 500, 300, 30), '#000010', 0.5*ease((u - 1.5)/1.5))
def shadow_chase(T, c, t, u, lag=0.0):
    cam(T, 960, 540, 1.0); grad(T, '#070a22', '#2a1838', 1080)
    corona(T, 1500, 220, 90, t, 1.0); disc(T, 1500, 220, 93)
    for i in range(6): T.shape(ellipse_pts((i*420 - u*600) % 2500 - 300, 930, 260, 60, 24), '#3a3a5a', lw=4)
    for i in range(8): T.stroke([((i*300 - u*900) % 2400 - 200, 600 + i*30), ((i*300 - u*900) % 2400 - 20, 600 + i*30)], lw=5, col='#8a8ac0', alpha=0.5)
    jet(T, 800 - lag, 560, 1.0, t)
def sh_x5(T, t, t0):
    u = t - t0; c = T.c; shadow_chase(T, c, t, u); pop(c, u, 'MACH 2', 560, 180, 130, GOLD, 0.3); pop(c, u, '~2,200 KM/H', 560, 330, 80, '#ffffff', 1.2)
def sh_x6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); jet(T, 960, 620, 2.2, t)
    for i in range(4): T.glow(960 - 198 + i*121, 606, 16, GOLD, ((2.0, 0.3 + 0.2*math.sin(t*4 + i)),))
    arrowh(T, 900, 380, 900, 540, GOLD, 10, ease((u - 0.6)/0.4)); pop(c, u, 'WINDOWS IN THE ROOF', 960, 150, 96, GOLD, 0.2); pop(c, u, '7 SCIENTISTS', 960, 290, 76, '#ffffff', 1.4)
def sh_x7(T, t, t0):
    u = t - t0; c = T.c; shadow_chase(T, c, t, u, lag=60*u); timer(c, 480, 230, min(74*60, 60 + u*900), 150, GOLD)
    pop(c, u, 'THE SHADOW PULLS AHEAD...', 1100, 850, 70, '#ffffff', 1.0)
def sh_x8(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    bars(T, c, 520, 820, [383/4440, 1.0], ['2027 (GROUND)', '1973 (JET)'], 360, 240, 600, [SKYB, GOLD], ease((u - 0.2)/1.6), 48)
    pop(c, u, '6:23', 700, 700, 80, '#ffffff', 0.8); pop(c, u, '74 MIN!', 1300, 180, 110, GOLD, 1.6); stamp(c, u, '10x+', 2.4, 1650, 480, 90, RED, 0.1)
def sh_x9(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); label(c, '~7½ MIN', 600, 500, 190, GOLD, 0, 1.0)
    pop(c, u, 'MAX FROM THE GROUND', 600, 760, 70, '#ffffff', 0.6); jet(T, 1400, 480, 0.8, t); pop(c, u, 'RECORD: 74 MIN', 1400, 760, 70, PINK, 1.6)
    tit(c, u, 'THE LONGEST EVER SEEN', 140, 96, GOLD, 0.1)
def sh_x10(T, t, t0):
    u = t - t0; c = T.c; space(T, t); k = ease((u - 0.3)/5.0)
    earth(T, 300, 560, 150, t); moon(T, 900 + 500*k, 560, 60 - 20*k, glow=False, face=True, t=t)
    arrowh(T, 1000 + 500*k, 560, 1150 + 500*k, 560, GOLD, 10, 1.0)
    pop(c, u, '+3.8 CM A YEAR', 960, 160, 96, GOLD, 0.4); pop(c, u, '~600 MILLION YEARS: NO MORE TOTAL ECLIPSES', 960, 860, 56, '#ffffff', 3.5)
sh_x11 = kclose(SKY(1.0, ground=False, sx=560, sy=480, R=170), 'LUCKY US!', GOLD, ty=830, tx=560, sm=1.0, brow=0.8, armF=((-200, -230), 10), armB=((200, -230), -10))

# ---------------------------------------------------------------- 10 safety + recap + poll
def sh_e1(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); glasses(T, 560, 520, 1.2)
    T.shape(rect(1180, 440, 520, 160), '#141418', lw=7); stamp(c, u, 'NOT SAFE', 1.6, 1440, 520, 90, RED, -0.1)
    pop(c, u, 'ECLIPSE GLASSES', 560, 760, 70, MINT, 0.6); pop(c, u, 'SUNGLASSES', 1440, 760, 70, '#ffffff', 1.2); tit(c, u, 'SAFETY FIRST', 140, 110, GOLD, 0.1)
def sh_e2(T, t, t0):
    u = t - t0; c = T.c; cov = 1.0 if u < 2.6 else 0.97; sky(T, c, t, cov, sx=960, sy=380, R=160)
    pop(c, u, 'TOTALITY ONLY', 960, 130, 100, GOLD, 0.3)
    if u > 2.6: glasses(T, 960, 720, 1.0); stamp(c, u, 'GLASSES ON!', 2.8, 960, 560, 90, RED, -0.06)
sh_e3 = card3('RECAP', [('MOON\'S SHADOW', GOLD, lambda T, a, x, y: (sun(T, x - 150, y, 80, a), moon(T, x + 10, y, 30, glow=False), earth(T, x + 170, y, 70, a))),
                        ('400x BIGGER', RED, lambda T, a, x, y: label(T.c, '400x', x, y, 180, RED, 0, 1.0)),
                        ('400x FARTHER', SKYB, lambda T, a, x, y: label(T.c, '400x', x, y, 180, SKYB, 0, 1.0))], 0.9, DARK)
sh_e4 = card3('2 AUG 2027 = 6:23', [('CLOSE MOON', MINT, lambda T, a, x, y: moon(T, x, y, 170, glow=False, face=True, t=a)),
                                  ('FAR SUN', GOLD, lambda T, a, x, y: sun(T, x, y, 110, a)),
                                  ('SPINNING EQUATOR', PINK, lambda T, a, x, y: (earth(T, x, y, 170, a, spin=0.6), T.stroke([(x - 170, y), (x + 170, y)], lw=8, col=GOLD)))], 0.9, DARK)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#1a1040'); T.flat(rect(960, -100, 1100, 1300), '#14406a')
    corona(T, 480, 520, 150, t, 1.0); disc(T, 480, 520, 152)
    T.shape(rect(1160, 380, 560, 340), '#2a2a40', lw=9); T.flat(rect(1185, 405, 510, 290), '#0a0a18', 1.0); corona(T, 1440, 550, 70, t, 0.8); disc(T, 1440, 550, 72)
    T.shape(rect(1120, 740, 640, 90), '#c0506a', lw=7)
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 200, 'A: FLY TO EGYPT', '#c0701a', k1); poll_chip(c, 1440, 200, 'B: LIVESTREAM', '#2a6ac0', k2)
def sh_e5(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 2.6)/0.3, 1.6), back((u - 4.6)/0.3, 1.6)); tit(T.c, u, 'WOULD YOU TRAVEL TO SEE IT?', 900, 76, GOLD, 0.6)
sh_e6 = kclose(SKY(0.4, ground=False, sx=560, sy=440, R=140), 'A! EGYPT!', GOLD, lambda T, t, u: glasses(T, 560, 760, 0.9), sm=1.0, brow=0.9, ty=180, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_e7(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 900, 80, '#ffffff', 0.2)

# ---------------- assembly
NOPUNCH = {'o1', 'o4', 'o5', 'q2', 'q6', 'c2', 'c3', 'c5', 't2', 't3', 't4', 't5', 't6', 'a3', 'a4', 'w2', 'w3', 'w8', 'p1', 'p2', 'p3', 'p4', 'p5',
           'f1', 'f2', 'x3', 'x4', 'x5', 'x7', 'x8', 'x10', 'e3', 'e4', 'e5', 'e7'}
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
        for (nm, d, s_, g) in (('o1', 0.0, 'whistle_up', 0.2), ('o4', 2.0, 'fwump', 0.3), ('q4', 1.5, 'chime4', 0.25), ('c2', 1.8, 'fwump', 0.3),
                               ('t3', 0.8, 'boing', 0.3), ('t4', 2.4, 'chime', 0.25), ('a3', 2.8, 'fwump', 0.3), ('a4', 2.6, 'chime4', 0.25),
                               ('a6', 2.8, 'chime', 0.25), ('w4', 0.2, 'pop2', 0.3), ('w5', 0.2, 'pop2', 0.3), ('w6', 1.2, 'fwump', 0.3), ('w7', 0.2, 'pop2', 0.3),
                               ('p3', 1.0, 'chime4', 0.25), ('f2', 2.4, 'chime', 0.3), ('x2', 0.8, 'fwump', 0.3), ('x5', 0.3, 'whistle_up', 0.25),
                               ('x8', 1.6, 'chime4', 0.3), ('x8', 2.4, 'fwump', 0.35), ('e1', 1.6, 'fwump', 0.3), ('e2', 2.8, 'fwump', 0.3)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'w1': DROPS.append((t0 - 0.3, t0 + 0.5))
        if n == 'x7': DROPS.append((t0 - 0.2, t0 + 0.6))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst
    burst(c, 1920, 1080, 1380, 470, '#ff7a1a', '#120418')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    corona(T, 1380, 420, 230, 0.7, 1.0); disc(T, 1380, 420, 234)
    kiko_at(T, 3.0, 1600, 1470, 1.15, face=-1, er=58, brow=1.0, sm=-0.9, o=0.9, look=(-0.6, -0.8), blink=False, armF=((-180, -300), 10), armB=((150, -280), -10))
    emoji_burst(c, 1820, 130, 80, '?!')
    big_text(c, '6 MINUTES', 480, 230, 190, col='#ffffff', max_w=880); big_text(c, 'OF NIGHT', 480, 450, 190, col='#ffd43b', max_w=880)
    big_text(c, 'AUG 2, 2027', 480, 700, 110, col='#ffffff', max_w=860)
