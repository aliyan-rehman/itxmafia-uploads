# SPINE: Kiko spots a painfully slow shark that may be ~400 years old, so Nova climbs a lifespan ladder (a few years -> 30+ ->
# 194 -> 211 -> ~400 -> 507), showing at each rung HOW scientists worked out the age (old photo, harpoon tips, eye-lens
# chemistry, bomb carbon, shell bands), busts the 'immortal lobster' myth, and ends on a tiny jellyfish that turns back into a baby.
"""LONG18 - Which Animal Lives the LONGEST? (Oldest Animals Ranked) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-23): 'which animal lives the longest' / 'longest living animal' is a question people type (school topic,
'People also ask'); animals family (our search terms: koala, goldfish, animal heartbeat). DAILY_RUN 'funnel first': deep dive on the
Short 'Which Animal Lives the LONGEST?' (QjRSLX8rzbY, 95% viewed, 2nd best % viewed in top28). Fresh angle vs the many ranking
videos: every rung answers 'HOW DO WE KNOW?' (the age-detective methods) + a myth check (lobsters) + the naked mole-rat exception.
Last long was animals/winter (2 days ago) but it covered survival, not lifespan; no lifespan long before.
Research gate: curiosity 5 (400-year-old shark?), relatable 5 (birthdays, pets, everyone wonders), visual 5 (candles on cakes,
slow shark, clam rings, rewinding jelly), certainty 4 (Guinness, PBS, NatGeo, UAF, AMNH; some ages are estimates and said so),
freshness 3 = 22/25.
Facts and sources (2+ each):
- House mouse: about three years -> said 'only a few years' (Discover Wildlife 2022; general zoology). Naked mole-rat: 30+ years,
  longest-lived rodent (Discover Wildlife 2022; Ruby et al. 2018 eLife; Buffenstein lab via Scientific American).
- Oldest person on record: 122 years (Guinness World Records; Encyclopaedia Britannica). Long human life ~80 (as in EP72).
- Jonathan, Seychelles giant tortoise, St Helena: arrived 1882; photo dated 1882-1886 shows him fully grown, so at least 50
  then; hatched c. 1832; ~194 in 2026, oldest living land animal (Guinness via PetaPixel 2022 + Live Science 2022; GWR 2026 via
  Gray News, as in EP72).
- Bowhead whale: harpoon points from before ~1900 (stone points, out of use by the turn of the century; a 2007 bomb-lance
  fragment made in the 1880s) found in living whales (UAF Alaska Science Forum 2001; Anchorage Daily News 2016; NPR 2007);
  eye-lens aspartic acid ageing (Bada, Scripps; UAF); oldest ~211 at death (UAF; Guinness 'oldest mammal').
- Greenland shark: Arctic + North Atlantic, slow-moving (PBS NewsHour 2016; PBS NOVA); grows ~1 cm a year (NOVA) / 'less than
  an inch a year' (NewsHour); lens nucleus forms at birth (NewsHour; NOVA 'as a pup'); only 3 of 28 sharks carried the 1950s
  bomb-test carbon, so the rest were older (NewsHour; Nielsen et al. 2016 Science); largest 392 +/- 120 years, at least 272
  (NewsHour; NOVA; Oxford ORA); sexual maturity ~150 years (NewsHour; NOVA 156; National Geographic).
- Lobsters are NOT immortal: must shed the whole shell to grow, each molt takes more energy than the last, old lobsters run out of
  energy to molt, some die stuck in their shells (Indiana Public Media 'A Moment of Science'; Snopes; McGill OSS 2022).
- Ming, ocean quahog: collected alive 2006 off Iceland; one shell band per year; 2007 count ~405, recount 507 (National Geographic
  2013; Bangor University; Guinness 'oldest animal ever').
- Turritopsis 'immortal jellyfish': ~4.5 mm; life cycle polyp -> medusa; when damaged or starving it turns back into a polyp and
  starts over, again and again; no reported death from ageing, but it can be eaten or get sick (AMNH; Smithsonian Magazine 2024;
  Snopes).
Dropped (one source or disputed): naked mole-rat 'risk of death does not rise with age' detail, 10x figure, glass-sponge
thousands of years, lobster '100 years', Ming's birth year (NatGeo implies two different years).
Original cast only. Animals are generic cartoon animals of our own design. No brands, no real people. Family friendly."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open
 K("Nova, look at that shark. It's swimming so slowly. Is it okay?", 1, "Nova, look at that shark. It's swimming SO slowly. Is it okay?"),
 N("It's fine. It's a Greenland shark. And it might be about four hundred years old!", 1,
   "It's fine. It's a GREENLAND SHARK. And it might be about 400 YEARS old!"),
 K("Four hundred?! That's older than my great, great, great, great... a lot of greats grandma!", 1,
   "400?! That's older than my GREAT, GREAT, GREAT, GREAT... a LOT of greats grandma!"),
 N("And here's the crazy part. It still isn't the oldest animal on Earth.", 1, "And here's the crazy part. It still ISN'T the oldest animal on Earth."),
 N("By the end, you'll know which animal lives the longest, how scientists can even tell, and the tiny creature that can start its life over.", 1,
   "By the end, you'll know who lives the LONGEST, how scientists can even TELL, and the tiny creature that can START ITS LIFE OVER."),
 K("Okay! Let's count some birthday candles!", 1, "Okay! Let's count some BIRTHDAY CANDLES!", gap=0.8),
 # 2 quick answer
 N("First, the quick answer. Lifespans are wildly different.", 2, "First, the quick answer. Lifespans are WILDLY different."),
 N("A house mouse lives only a few years.", 2, "A house MOUSE lives only a FEW YEARS."),
 N("You? A long human life is around eighty years. And the oldest person ever recorded reached one hundred and twenty two.", 2,
   "YOU? A long human life is around 80 years. And the oldest person ever recorded reached 122."),
 K("One hundred and twenty two candles? The fire alarm would go off!", 2, "122 candles? The FIRE ALARM would go off!"),
 N("But some animals beat that by hundreds of years. Here's our ladder, from old, to ridiculously old.", 2,
   "But some animals beat that by HUNDREDS of years. Here's our ladder, from old, to RIDICULOUSLY old."),
 N("Usually, small animals have short lives. But one tiny rodent breaks that rule.", 2,
   "Usually, SMALL animals have SHORT lives. But one tiny rodent BREAKS that rule."),
 K("A rule breaker? I like it already!", 2, "A RULE BREAKER? I like it already!", gap=0.8),
 # 3 naked mole-rat
 N("Meet the naked mole rat. Pink, wrinkly, almost no hair, and huge front teeth. It lives in tunnels underground.", 3,
   "Meet the NAKED MOLE-RAT. Pink, wrinkly, almost no hair, and HUGE front teeth. It lives in tunnels underground."),
 K("It looks like a sausage with teeth!", 3, "It looks like a SAUSAGE with TEETH!"),
 N("It's about the size of a mouse. But while a mouse lives a few years, a naked mole rat can live more than thirty!", 3,
   "It's about the size of a MOUSE. But while a mouse lives a few years, a naked mole-rat can live MORE THAN 30!"),
 K("Thirty?! Mouse, you need to step up your game!", 3, "30?! Mouse, you need to STEP UP your game!"),
 N("So size isn't everything. Now, let's climb the ladder. Rung one. A giant, on land.", 3,
   "So size isn't everything. Now, let's CLIMB THE LADDER. Rung 1: a GIANT, on land.", gap=0.8),
 # 4 Jonathan the tortoise
 N("Meet Jonathan. A giant tortoise who lives on Saint Helena, a tiny island in the Atlantic Ocean.", 4,
   "Meet JONATHAN. A giant tortoise who lives on SAINT HELENA, a tiny island in the Atlantic Ocean."),
 N("He arrived there in eighteen eighty two. And an old photo from those years shows him already fully grown.", 4,
   "He arrived there in 1882. And an OLD PHOTO from those years shows him already FULLY GROWN."),
 K("A photo from the eighteen hundreds?! So how old was he in it?", 4, "A photo from the 1800s?! So how old was he IN it?"),
 N("Being fully grown meant he was at least fifty years old. So he probably hatched around eighteen thirty two.", 4,
   "Being fully grown meant he was AT LEAST 50 years old. So he probably hatched around 1832."),
 N("That makes Jonathan about one hundred and ninety four, in twenty twenty six. The oldest living land animal known.", 4,
   "That makes Jonathan about 194, in 2026. The OLDEST LIVING LAND ANIMAL known."),
 K("One hundred ninety four! Happy birthday, Jonathan!", 4, "194! HAPPY BIRTHDAY, Jonathan!", gap=0.8),
 # 5 bowhead whale
 N("Rung two. The icy Arctic sea. Meet the bowhead whale.", 5, "Rung 2: the icy ARCTIC sea. Meet the BOWHEAD WHALE."),
 N("But how do you find out a whale's age? Nobody wrote down its birthday.", 5, "But how do you find out a whale's AGE? Nobody wrote down its birthday."),
 N("The first clue was a surprise. Old harpoon tips from the eighteen hundreds, found stuck inside whales that were still alive.", 5,
   "The first clue was a SURPRISE. Old HARPOON TIPS from the 1800s, found stuck inside whales that were still ALIVE."),
 K("So those whales carried a hundred year old souvenir?!", 5, "So those whales carried a 100-YEAR-OLD SOUVENIR?!"),
 N("Then scientists checked their eyes. A chemical in the eye lens slowly changes, year after year. Like a clock.", 5,
   "Then scientists checked their EYES. A chemical in the EYE LENS slowly changes, year after year. Like a CLOCK."),
 N("The oldest whale they measured was about two hundred and eleven years old!", 5, "The oldest whale they measured was about 211 YEARS old!"),
 K("Two hundred eleven! That's the oldest mammal!", 5, "211! That's the OLDEST MAMMAL!"),
 N("But the weirdest part is still coming. Because in those same cold seas, something is even older.", 5,
   "But the WEIRDEST part is still coming. Because in those same cold seas, something is even OLDER.", gap=0.8),
 # 6 Greenland shark
 N("Back to our slow shark. The Greenland shark lives in the cold, dark waters of the North Atlantic and the Arctic.", 6,
   "Back to our slow shark. The GREENLAND SHARK lives in the cold, dark waters of the North Atlantic and the Arctic."),
 N("It grows only about one centimeter a year. That's less than half an inch!", 6, "It grows only about 1 CENTIMETER a year. That's less than HALF AN INCH!"),
 K("I grow faster than that!", 6, "I grow FASTER than that!"),
 N("So scientists looked inside its eyes too. The very center of the lens forms when the shark is born, and then it never changes.", 6,
   "So scientists looked inside its EYES too. The very CENTER of the lens forms when the shark is BORN, and then it never changes."),
 N("And here's the clever trick. Bomb tests in the nineteen fifties left a special carbon mark in living things.", 6,
   "And here's the clever trick. Bomb tests in the 1950s left a special CARBON MARK in living things."),
 N("Only three of twenty eight sharks had that mark. So all the others were born before it.", 6,
   "Only 3 of 28 sharks had that mark. So all the others were born BEFORE it."),
 N("With carbon dating, the biggest shark came out at about three hundred and ninety two years. Give or take a hundred and twenty.", 6,
   "With carbon dating, the biggest shark came out at about 392 YEARS. Give or take 120."),
 K("Give or take a hundred and twenty?! That's a big maybe!", 6, "Give or take 120?! That's a BIG MAYBE!"),
 N("Even the lowest guess is over two hundred and seventy. And a female isn't even grown up until she's about one hundred and fifty.", 6,
   "Even the LOWEST guess is over 270. And a female isn't even GROWN UP until she's about 150."),
 K("One hundred and fifty, and still a teenager?!", 6, "150, and still a TEENAGER?!", gap=0.8),
 # 7 lobster myth
 N("Quick myth check. You might have heard that lobsters live forever. True, or false?", 7, "Quick MYTH CHECK. You might have heard that LOBSTERS live FOREVER. True, or false?"),
 K("True! I saw it on the internet!", 7, "TRUE! I saw it on the INTERNET!"),
 N("False! To grow, a lobster has to shed its whole shell, and build a bigger one.", 7, "FALSE! To grow, a lobster has to SHED its whole shell, and build a bigger one."),
 N("And every time, that takes more energy than the time before.", 7, "And every time, that takes MORE ENERGY than the time before."),
 N("Old lobsters run out of energy to shed. Some even get stuck in their old shells. So, no forever lobsters.", 7,
   "Old lobsters RUN OUT of energy to shed. Some even get STUCK in their old shells. So, no forever lobsters."),
 K("Poor lobsters. Myth busted!", 7, "Poor lobsters. MYTH BUSTED!", gap=0.8),
 # 8 Ming the clam
 N("Rung four. The oldest animal ever measured by counting its age. It's a clam!", 8, "Rung 4: the oldest animal ever measured by COUNTING its age. It's a CLAM!"),
 K("A clam? It just sits there!", 8, "A CLAM? It just SITS there!"),
 N("Maybe that's the secret. In two thousand six, scientists collected clams from the seabed, off Iceland.", 8,
   "Maybe that's the secret. In 2006, scientists collected clams from the seabed, off ICELAND."),
 N("A clam's shell grows one new band every year. Just like the rings of a tree.", 8, "A clam's shell grows ONE NEW BAND every year. Just like the RINGS of a TREE."),
 N("They counted the bands on one big clam, and got about four hundred and five.", 8, "They counted the bands on one big clam, and got about 405."),
 N("Later, they counted again, more carefully. Five hundred and seven years!", 8, "Later, they counted AGAIN, more carefully. 507 YEARS!"),
 K("Five hundred and seven?! What's its name?", 8, "507?! What's its NAME?"),
 N("They called it Ming. But is Ming the winner? Not quite.", 8, "They called it MING. But is Ming the WINNER? Not quite.", gap=0.8),
 # 9 immortal jellyfish
 N("The winner is tiny. Smaller than your fingernail. Meet the immortal jellyfish.", 9, "The winner is TINY. Smaller than your FINGERNAIL. Meet the IMMORTAL JELLYFISH."),
 K("Immortal? Like a superhero?", 9, "IMMORTAL? Like a SUPERHERO?"),
 N("Kind of. A jellyfish starts life as a baby stage called a polyp, stuck to a rock. Then it grows into a swimming jellyfish.", 9,
   "Kind of. A jellyfish starts life as a baby stage called a POLYP, stuck to a rock. Then it grows into a SWIMMING jellyfish."),
 N("But when this one gets hurt, or runs out of food, it doesn't die. It sinks down, and turns back into a polyp. A baby again!", 9,
   "But when this one gets HURT, or runs out of FOOD, it doesn't die. It sinks down, and turns back into a POLYP. A BABY AGAIN!"),
 K("Wait. It grows up backwards?!", 9, "Wait. It grows up BACKWARDS?!"),
 N("Then it grows up all over again. And it can do that again, and again, and again.", 9, "Then it grows up ALL OVER AGAIN. And it can do that again, and again, and AGAIN."),
 N("Nobody has seen one die of old age. It can still get eaten, or get sick. But it can hit restart.", 9,
   "Nobody has seen one die of OLD AGE. It can still get EATEN, or get SICK. But it can hit RESTART."),
 K("That's not a birthday cake. That's a rewind button!", 9, "That's not a birthday cake. That's a REWIND BUTTON!", gap=0.8),
 # 10 recap + poll
 N("Quick recap. A mouse, a few years. A naked mole rat, over thirty. Jonathan the tortoise, about one hundred ninety four.", 10,
   "Quick recap. A mouse: a few years. A naked mole-rat: over 30. Jonathan the tortoise: about 194."),
 N("A bowhead whale, about two eleven. A Greenland shark, maybe four hundred. And Ming the clam, five hundred and seven.", 10,
   "A bowhead whale: about 211. A Greenland shark: maybe 400. And Ming the clam: 507."),
 N("And one tiny jellyfish, that can start its life over.", 10, "And one TINY jellyfish, that can START ITS LIFE OVER."),
 N("Now, your turn. Would you rather live five hundred years, like Ming the clam? Or be able to restart, like the jellyfish?", 10,
   "Now, your turn: would YOU rather live 500 YEARS like Ming the clam? Or RESTART like the jellyfish?"),
 K("Restart! I'd redo every birthday party!", 10, "RESTART! I'd redo every BIRTHDAY PARTY!"),
 N("Tell us in the comments. A new parallel world, every day.", 10, gap=1.8),
]
CHAPTERS = {1: 'The 400-year-old shark', 2: 'The quick answer', 3: 'The rule-breaking rodent', 4: 'Jonathan the tortoise (194)',
            5: 'Bowhead whale: harpoons + eyes (211)', 6: 'Greenland shark: the bomb-carbon clue', 7: 'Myth check: immortal lobsters?',
            8: 'Ming the clam (507)', 9: 'The jellyfish that starts over', 10: 'Recap + your pick'}
META = dict(id='long18_longest_living', title="Which Animal Lives the LONGEST? (Oldest Animals Ranked) \U0001F300",
    description=("Which animal lives the longest? Nova and Kiko climb the lifespan ladder, from a few years to more than 500, and show "
                 "HOW scientists know each age.\n"
                 "A mouse lives only a few years, but the naked mole-rat (same size) can live more than 30. Jonathan the giant tortoise "
                 "was already fully grown in a photo from the 1880s, so he is about 194 in 2026, the oldest living land animal. Bowhead "
                 "whales carried old harpoon tips from the 1800s, and their eye lenses show ages up to about 211. The Greenland shark "
                 "grows about 1 cm a year; carbon in its eye lens (plus the 1950s bomb-test carbon mark) put the biggest one at about "
                 "392 years, give or take 120, and females grow up at about 150. Lobsters are NOT immortal. Ming the clam was 507, counted "
                 "from the yearly bands in its shell. And the 'immortal jellyfish', about 4.5 mm wide, can turn back into a baby polyp "
                 "and start again (it can still be eaten or get sick).\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: Guinness World Records; Live Science and PetaPixel (Jonathan); University of Alaska Fairbanks Alaska Science "
                 "Forum, Anchorage Daily News and NPR (bowhead whales); PBS NewsHour, PBS NOVA and Nielsen et al. 2016, Science "
                 "(Greenland shark); Indiana Public Media, Snopes and McGill Office for Science and Society (lobsters); National Geographic "
                 "and Bangor University (Ming); American Museum of Natural History and Smithsonian Magazine (Turritopsis); BBC Discover "
                 "Wildlife and Ruby et al. 2018, eLife (naked mole-rat).\n\n"
                 "#animals #science #oldestanimal #funfacts #swirlverse"),
    tags=['which animal lives the longest', 'longest living animal', 'oldest animal in the world', 'animal lifespan',
          'greenland shark', 'immortal jellyfish', 'jonathan the tortoise', 'bowhead whale', 'ming the clam',
          'naked mole rat', 'are lobsters immortal', 'animal facts', 'science for kids', 'swirlverse'])
THINK = (5, 6)

# ===== SHOTS =====
from longkit import *
_label0 = label
def label(c, txt, x, y, size, *a, **k):
    if 900 < y < 1080: y = 895
    return _label0(c, txt, x, y, size, *a, **k)
import random
import numpy as np

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
ICEC = '#bfe8ff'; INK = '#1b1422'; GOLD_ = GOLD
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
def count(u, d0, n, d=1.0): return int(n*ease((u - d0)/d)) if u >= d0 else 0

# ---------------------------------------------------------------- backgrounds
def sea_bg(T, t, deep=0.0, floor=None):
    cam(T, 960, 540, 1.0); grad(T, mixc('#3fa0e0', '#0d2350', deep), mixc('#0d4f8a', '#040b24', deep))
    rng = random.Random(3)
    for i in range(20):
        x0, v, r = rng.uniform(0, 1920), rng.uniform(40, 110), rng.uniform(5, 13)
        T.dot(x0 + 12*math.sin(t + i), 1080 - ((t*v + rng.uniform(0, 1100)) % 1150), r, '#bfe8ff')
    if floor: T.shape([(-200, floor), (500, floor - 30), (1100, floor + 10), (2200, floor - 20), (2200, 1400), (-200, 1400)], '#d8c28a', shadow='#b9a26c', shade_dir=(0, -1), shade_w=0.1, lw=8)
SEA = lambda T, t: sea_bg(T, t, 0.3)
DEEP = lambda T, t: sea_bg(T, t, 0.75)
BED = lambda T, t: sea_bg(T, t, 0.45, 860)
def arctic(T, t):
    sea_bg(T, t, 0.2)
    T.shape([(-200, -200), (2200, -200), (2200, 120), (1500, 150), (900, 110), (300, 160), (-200, 130)], '#f4faff', shadow='#cfe2f5', shade_dir=(0, 1), shade_w=0.3, lw=8)
def party(T, t, col='#ffe9c9'):
    cam(T, 960, 540, 1.0); T.flat(rect(-600, -600, 3200, 2400), col)
    for i in range(-5, 30): T.flat(rect(i*110, -600, 46, 2400), '#ffdcae')
    pts = [(x, 140 + 40*math.sin(x/170)) for x in range(-60, 2000, 40)]
    T.stroke(pts, lw=6)
    for i, x in enumerate(range(0, 1960, 120)):
        y0 = 140 + 40*math.sin(x/170); T.shape([(x, y0), (x + 90, y0 + 4), (x + 45, y0 + 90)], ('#ff4fa3', '#ffd43b', '#4fb4ff', '#6ee08f')[i % 4], lw=6)
    T.shape(rect(-600, 900, 3200, 600), '#c98a5a', lw=8)
PARTY = lambda T, t: party(T, t)
def island(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#7fd0ff', '#e6f7ff', 700)
    T.shape(rect(-200, 640, 2400, 700), '#3a8fd8', lw=8)
    T.shape([(-300, 940), (200, 700), (620, 760), (1000, 640), (1500, 720), (2200, 900), (2200, 1400), (-300, 1400)], '#6ccf7a', shadow='#4fae5e', shade_dir=(0, 1), shade_w=0.08, lw=8)
def tunnel(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#7fd0ff', '#d6efff', 200); T.shape(rect(-200, 180, 2400, 60), '#6ab84a', lw=7)
    T.shape(rect(-200, 230, 2400, 1000), '#8a5a3a', lw=8)
    T.shape([(-200, 560), (600, 520), (1200, 600), (2200, 540), (2200, 900), (1200, 960), (600, 880), (-200, 920)], '#4a2e1c', lw=8)
    for k in range(14): T.dot((k*163) % 1920, 300 + (k*97) % 200, 10, '#a8784a')
TUNNEL = tunnel

# ---------------------------------------------------------------- props + animals (original designs)
def bcake(T, x, y, n, t, w=None, label_n=True, lit=1.0, lsize=84):
    """birthday cake whose top holds n candles; (x, y) = bottom centre"""
    w = w or min(900, 300 + 1.15*n); h = 150
    T.shape(rect(x - w/2 - 30, y - 24, w + 60, 34), '#ffffff', shadow='#d9d4e8', shade_dir=(0, 1), shade_w=0.4, lw=8)
    T.shape(rect(x - w/2, y - h - 20, w, h), '#ff9ec7', shadow='#e3709f', shade_dir=(0, 1), shade_w=0.3, lw=9)
    drip = [(x - w/2, y - h - 20)] + [(x - w/2 + w*i/16, y - h + (30 if i % 2 else 8)) for i in range(17)] + [(x + w/2, y - h - 20)]
    T.shape([(x - w/2, y - h - 46), (x + w/2, y - h - 46)] + drip[::-1], '#fff4fa', lw=8)
    for i in range(int(w/70)): T.dot(x - w/2 + 40 + i*70, y - 70, 9, ('#ffd43b', '#7fd8ff', '#6ee08f')[i % 3])
    c = T.c; top = y - h - 40
    if n > 0:
        cols = max(1, int((w - 30)/13)); rows = int(math.ceil(n/cols))
        for r in range(rows):
            m = min(cols, n - r*cols); dy = r*13
            for j in range(m):
                cx = x - (m - 1)*6.5 + j*13 + (6 if r % 2 else 0); cy = top - dy
                X0, Y0 = T.xf((cx - 3.5, cy - 38)); X1, Y1 = T.xf((cx + 3.5, cy))
                c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.set_source_rgba(*hexc(('#7fd8ff', '#ffd43b', '#6ee08f', '#ffffff')[(r + j) % 4])); c.fill_preserve()
                c.set_source_rgb(0.1, 0.08, 0.13); c.set_line_width(2*T.z); c.stroke()
                if lit > 0.05:
                    fl = 1 + 0.25*math.sin(t*17 + j*1.7 + r)
                    fx, fy = T.xf((cx, cy - 46)); c.save(); c.translate(fx, fy); c.scale(1, 1.6*fl)
                    c.arc(0, 0, 5*T.z*lit, 0, 2*math.pi); c.restore(); c.set_source_rgba(1, 0.62, 0.15, 0.95*lit); c.fill()
    if label_n: label(c, f'{n}', *T.xf((x, y - 95)), lsize*T.z, '#ffffff', -0.02)

def tortoise(T, x, y, s, t, hat=False, sepia=False):
    nod = 6*math.sin(t*2.5)
    sk, skS, sh, shS, pl = ('#9fae6a', '#7d8c4c', '#a0703c', '#7a5028', '#c99358') if not sepia else ('#c8b088', '#a89068', '#a88a60', '#887048', '#d8c098')
    for lx in (-150, -60, 60, 140): T.shape(rect(x + lx*s, y - 90*s, 70*s, 90*s), sk, shadow=skS, lw=8)
    T.shape(rect(x - 230*s, y - 120*s, 460*s, 50*s), '#c08a4a' if not sepia else '#b89a70', lw=9)
    T.shape(ellipse_pts(x, y - 110*s, 225*s, 215*s, 44, math.pi, 2*math.pi), sh, shadow=shS, shade_dir=(1, 0.3), shade_w=0.25, lw=10)
    for (hx, hy, r) in ((0, -230, 62), (-120, -175, 48), (120, -175, 48), (-60, -300, 40), (60, -300, 40)):
        T.shape([(x + (hx + r*math.cos(a))*s, y + (hy + r*math.sin(a))*s) for a in np.linspace(0, 2*math.pi, 7)[:-1] + math.pi/6], pl, lw=6)
    nk = [(x - 200*s, y - 150*s), (x - 300*s, y - 220*s + nod), (x - 340*s, y - 260*s + nod)]
    T.stroke(nk, lw=86*s + 16); T.stroke(nk, lw=86*s, col=sk)
    hx, hy = x - 360*s, y - 290*s + nod
    T.shape(ellipse_pts(hx, hy, 82*s, 64*s, 28), sk, shadow=skS, lw=9)
    T.shape(ellipse_pts(hx - 22*s, hy - 18*s, 19*s, 21*s, 16), '#ffffff', lw=6); T.dot(hx - 28*s, hy - 16*s, 9*s, '#1b1422')
    T.stroke([(hx - 70*s, hy + 18*s), (hx - 40*s, hy + 30*s), (hx - 12*s, hy + 22*s)], lw=6)
    if hat:
        T.shape([(hx - 50*s, hy - 50*s), (hx + 40*s, hy - 66*s), (hx - 20*s, hy - 200*s)], '#ff4fa3', shadow='#d02f7f', lw=8); T.dot(hx - 20*s, hy - 205*s, 18*s, GOLD)

def whale(T, x, y, s, t, tip=0.0):
    b = 10*math.sin(t*1.6)
    tail = [(x + 330*s, y - 20*s + b), (x + 520*s, y - 30*s - b)]
    T.stroke(tail, lw=110*s + 16); T.stroke(tail, lw=110*s, col='#2b3a55')
    T.shape([(x + 500*s, y - 30*s - b), (x + 640*s, y - 170*s - b), (x + 610*s, y - 40*s - b), (x + 660*s, y + 90*s - b)], '#2b3a55', lw=9)
    T.shape(ellipse_pts(x, y, 380*s, 190*s, 50), '#2b3a55', shadow='#1e2940', shade_dir=(0, 1), shade_w=0.3, lw=10)
    T.shape([(x - 400*s, y - 40*s), (x - 300*s, y - 230*s), (x - 120*s, y - 200*s), (x - 60*s, y + 20*s), (x - 260*s, y + 160*s), (x - 380*s, y + 120*s)], '#2b3a55', lw=9)
    T.shape([(x - 380*s, y + 40*s), (x - 260*s, y + 160*s), (x - 120*s, y + 150*s), (x - 200*s, y + 60*s)], '#f2f2f2', lw=8)
    T.stroke([(x - 395*s, y - 20*s), (x - 300*s, y + 40*s), (x - 140*s, y + 30*s)], lw=8)
    T.shape(ellipse_pts(x - 150*s, y - 40*s, 20*s, 22*s, 14), '#ffffff', lw=6); T.dot(x - 156*s, y - 38*s, 10*s, '#1b1422')
    T.shape([(x + 20*s, y + 120*s), (x + 150*s, y + 250*s + b), (x + 120*s, y + 120*s)], '#1e2940', lw=8)
    if tip > 0:
        tx, ty = x + 120*s, y - 150*s
        T.glow(tx, ty, 90*s*tip, GOLD, ((1.8, 0.18), (1.3, 0.28)))
        T.shape([(tx - 30*s, ty + 10*s), (tx, ty - 70*s), (tx + 30*s, ty + 10*s), (tx, ty + 30*s)], '#8a8a96', shadow='#5a5a66', lw=6)

def shark(T, x, y, s, t):
    b = 8*math.sin(t*1.2)
    body = [(x - 420*s, y + 10*s)] + [(x - 420*s + 840*u*s, y - (120*math.sin(math.pi*min(1, u*1.25)**0.8))*s) for u in np.linspace(0.05, 1, 14)] + \
           [(x + 480*s, y - 120*s + b), (x + 470*s, y + 80*s + b)] + [(x + 420*s - 840*u*s, y + (90*math.sin(math.pi*min(1, (1 - u)*1.25)**0.8))*s) for u in np.linspace(0, 0.95, 14)]
    T.shape(body, '#6b7480', shadow='#4f5762', shade_dir=(0, 1), shade_w=0.3, lw=10)
    T.shape([(x - 60*s, y - 100*s), (x + 10*s, y - 200*s), (x + 60*s, y - 90*s)], '#5b6470', lw=8)
    T.shape([(x - 150*s, y + 60*s), (x - 60*s, y + 190*s + b), (x - 40*s, y + 60*s)], '#5b6470', lw=8)
    for k in range(4): T.stroke([(x - 250*s + k*22*s, y - 40*s), (x - 256*s + k*22*s, y + 30*s)], lw=5, col='#3d444d')
    T.shape(ellipse_pts(x - 330*s, y - 30*s, 16*s, 16*s, 12), '#cfe8ff', lw=5); T.dot(x - 332*s, y - 30*s, 7*s, '#1b1422')
    T.stroke([(x - 415*s, y + 20*s), (x - 340*s, y + 36*s)], lw=6)

def clam(T, x, y, s, t, rings=30, open_=0.15):
    pts = [(x + 260*s*math.cos(a), y - 210*s*abs(math.sin(a))**0.9 + 40*s) for a in np.linspace(0, math.pi, 40)]
    T.shape(pts + [(x - 240*s, y + 60*s), (x + 240*s, y + 60*s)][::-1], '#6b4a36', shadow='#4f3424', shade_dir=(1, 0.5), shade_w=0.25, lw=10)
    for i in range(1, rings + 1):
        q = i/(rings + 1)
        arc = [(x + 255*s*q*math.cos(a), y + 40*s - 205*s*q*abs(math.sin(a))**0.9) for a in np.linspace(0.05, math.pi - 0.05, 22)]
        T.stroke(arc, lw=3 if rings > 20 else 5, col='#9a7258' if i % 2 else '#4a3020')
    T.shape(ellipse_pts(x, y + 62*s + 26*s*open_, 250*s, 30*s + 30*s*open_, 30), '#4f3424', lw=8)
    for sd in (-1, 1): T.shape(ellipse_pts(x + sd*70*s, y + 64*s + 20*s*open_, 18*s, 14*s*(0.4 + open_), 12), '#ffffff', lw=5)

def jelly(T, x, y, s, t, g=1.0, glow=True):
    """immortal jellyfish: g=1 adult bell -> 0 a round blob"""
    if glow: T.glow(x, y, 300*s, '#ffb3e6', rings=((1.6, 0.10), (1.25, 0.16)))
    pul = 1 + 0.06*math.sin(t*4)
    for i in range(10):
        q = (i + 0.5)/10; ox = x + (q - 0.5)*300*s*pul*g
        tl = [(ox + 22*s*math.sin(t*3 + i + k*0.8)*g, y + 50*s + k*45*s*g) for k in range(8)]
        if g > 0.1: T.stroke(tl, lw=7, col='#ffd0ec', alpha=g)
    for k in range(4):
        ox = x + (k - 1.5)*70*s*g; arm = [(ox + 16*s*math.sin(t*2 + k + j)*g, y + 50*s + j*36*s*g) for j in range(5)]
        if g > 0.1: T.stroke(arm, lw=20*s, col='#ff8fc8')
    rx, ry = 180*s*pul*(0.55 + 0.45*g), 150*s*(0.6 + 0.4*g)
    bell = ellipse_pts(x, y + 50*s, rx, ry*(1 + 0.4*(1 - g)), 44, math.pi, 2*math.pi) + ellipse_pts(x, y + 50*s, rx, 30*s + 120*s*(1 - g), 20, 0, math.pi)
    T.shape(bell, '#ffe1f3', shadow='#ffb3dd', shade_dir=(0.6, 0.6), shade_w=0.25, lw=9, alpha=0.95)
    T.shape(ellipse_pts(x, y - 10*s, 70*s*(0.5 + 0.5*g), 60*s, 24), '#ff4d6d', shadow='#d02f4f', lw=7)
    for sd in (-1, 1): T.shape(ellipse_pts(x + sd*50*s, y - 40*s, 18*s, 21*s, 14), '#ffffff', lw=5); T.dot(x + sd*50*s, y - 36*s, 9*s, '#1b1422')
    T.stroke([(x - 24*s, y + 6*s), (x, y + 20*s), (x + 24*s, y + 6*s)], lw=6)

def polyp(T, x, y, s, t, k=1.0):
    T.shape(ellipse_pts(x, y + 30*s, 260*s, 70*s, 30, math.pi, 2*math.pi), '#7a6a8f', shadow='#5c4d70', lw=9)
    if k <= 0.02: return
    for i, (dx, h) in enumerate(((-120, 170), (0, 250), (110, 190))):
        hh = h*k; top = (x + dx*s + 10*math.sin(t*2 + i), y - hh*s)
        T.stroke([(x + dx*s, y - 10*s), top], lw=18*s + 12); T.stroke([(x + dx*s, y - 10*s), top], lw=18*s, col='#ffd0ec')
        T.shape(ellipse_pts(top[0], top[1], 34*s*k + 1, 26*s*k + 1, 16), '#ff8fc8', lw=6)
        for a in np.linspace(-2.6, -0.5, 5):
            T.stroke([top, (top[0] + 60*s*k*math.cos(a + 0.1*math.sin(t*3)), top[1] + 60*s*k*math.sin(a))], lw=5, col='#ffd0ec')

def molerat(T, t, x, y, s, face=1):
    """an original cartoon naked mole-rat: pink wrinkly sausage, tiny eyes, big front teeth"""
    f = face; b = 3*math.sin(t*5)
    P = lambda pts: [(x + f*a*s, y + c_*s + b) for a, c_ in pts]
    T.stroke(P([(-230, -40), (-300, -20), (-330, 10)]), lw=max(4, 12*s), col='#e99aa8')
    T.shape(P(ellipse_pts(-20, -90, 240, 95, 40)), '#f7b8c2', shadow='#e08c9a', shade_dir=(0, 1), shade_w=0.3, lw=8)
    for k in range(5): T.stroke(P([(-160 + k*60, -170), (-150 + k*60, -120), (-160 + k*60, -40)]), lw=max(3, 5*s), col='#d9808f')
    T.shape(P(ellipse_pts(220, -100, 105, 80, 30)), '#f7b8c2', shadow='#e08c9a', lw=8)
    T.shape(P([(300, -70), (318, -70), (318, -20), (300, -20)]), '#fff6d8', lw=4); T.shape(P([(282, -70), (300, -70), (300, -24), (282, -24)]), '#fff6d8', lw=4)
    T.dot(x + f*240*s, y - 135*s + b, 7*s, '#1b1422')
    T.shape(P(ellipse_pts(310, -95, 16, 12, 10)), '#d9667a', lw=4)
    for lx in (-160, -40, 80, 160): T.shape(P(ellipse_pts(lx, 0, 30, 14, 10)), '#f7b8c2', lw=5)

def lobster(T, x, y, s, t, col='#d8432f', sh='#a82a1c', ghost=False, face=1):
    f = face; a = 0.25 if ghost else 1.0; b = 6*math.sin(t*3)
    P = lambda pts: [(x + f*p*s, y + q*s) for p, q in pts]
    for k in range(5): T.shape(P(rect(-300 + k*60, -60, 64, 90)), col, shadow=sh, lw=7, alpha=a)
    T.shape(P([(-310, -50), (-400, -100), (-420, 20), (-400, 120), (-310, 40)]), col, shadow=sh, lw=7, alpha=a)
    T.shape(P(ellipse_pts(80, -20, 160, 90, 36)), col, shadow=sh, shade_dir=(0, 1), lw=8, alpha=a)
    for sd in (-1, 1):
        T.stroke(P([(180, sd*30 - 20), (300, sd*120 - 40 + b), (360, sd*150 - 60 + b)]), lw=max(4, 22*s), col=col, alpha=a)
        T.shape(P([(350, sd*150 - 90 + b), (470, sd*170 - 100 + b), (440, sd*150 - 50 + b), (380, sd*140 - 40 + b)]), col, shadow=sh, lw=7, alpha=a)
        T.stroke(P([(220, -60), (420, -200*sd - 120)]), lw=max(3, 5*s), col=sh, alpha=a)
        for k in range(3): T.stroke(P([(20 + k*50, 50), (0 + k*50, 120)]), lw=max(3, 8*s), col=col, alpha=a)
    if not ghost:
        for sd in (-1, 1): T.shape(P(ellipse_pts(220, -60 + sd*24, 14, 14, 10)), '#ffffff', lw=4); T.dot(x + f*224*s, y + (-60 + sd*24)*s, 6*s, INK)

def eye_lens(T, c, x, y, r, t, rings=6, core=1.0, col=SKYB):
    T.shape(ellipse_pts(x, y, r*1.6, r, 50), '#ffffff', lw=9)
    T.shape(ellipse_pts(x, y, r*0.9, r*0.9, 40), '#7fb8e8', lw=8)
    for i in range(rings, 0, -1):
        q = i/(rings + 1); T.shape(ellipse_pts(x, y, r*0.85*q, r*0.85*q, 30), mixc('#dff4ff', '#a8d8f5', q), lw=4)
    if core > 0: T.glow(x, y, r*0.2*core, col, ((2.0, 0.2), (1.4, 0.3))); T.dot(x, y, r*0.12*core, col)

def ladder(T, c, u, vals, reveal=0, x0=280, y0=900, step=340, hidden_from=None):
    """lifespan ladder: bars of rising height; vals = [(name, value_text, col, height)]"""
    for i, (nm, val, col, h) in enumerate(vals):
        x = x0 + i*step; k = clamp((u - 0.3 - i*0.25)/0.4)
        hh = h*ease(k); T.shape(rect(x - 110, y0 - hh, 220, hh + 2), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(1, 0), lw=8)
        label(c, nm, x, y0 + 70, 52 if len(nm) < 9 else 40, '#ffffff', 0, 1.0 if k > 0.5 else 0.0, FONT, 8)
        if i < reveal: label(c, val, x, y0 - hh - 60, 70, GOLD, -0.03, back((u - 0.6 - i*0.25)/0.3, 1.5))
        else: label(c, '?', x, y0 - hh - 60, 90, '#8a6ab8', 0.08*math.sin(u*3 + i), 1.0 if k > 0.5 else 0.0)

def harpoon_tip(T, x, y, s, glow=1.0):
    if glow > 0: T.glow(x, y, 120*s, GOLD, ((1.8, 0.18), (1.3, 0.28)))
    T.shape([(x - 60*s, y + 40*s), (x, y - 150*s), (x + 60*s, y + 40*s), (x, y + 80*s)], '#9a9aa6', shadow='#5a5a66', shade_dir=(1, 0.3), lw=8)
    T.stroke([(x, y + 80*s), (x, y + 260*s)], lw=max(4, 26*s), col='#7a5a3a')

def boat(T, t, x, y, s=1.0):
    r = 0.03*math.sin(t*1.5)
    T.shape([(x - 300*s, y - 60*s), (x + 320*s, y - 60*s), (x + 240*s, y + 70*s), (x - 240*s, y + 70*s)], '#e8eef5', shadow='#b8c4d0', shade_dir=(0, 1), lw=8)
    T.shape(rect(x - 140*s, y - 200*s, 220*s, 140*s), '#ff8a3d', lw=8); T.shape(rect(x - 100*s, y - 170*s, 60*s, 50*s), '#bfe8ff', lw=5)
    T.stroke([(x + 200*s, y - 60*s), (x + 200*s, y - 300*s), (x + 120*s, y + 220*s)], lw=7, col='#4a4a5a')

def tree_rings(T, x, y, r, n=12, k=1.0):
    T.shape(ellipse_pts(x, y, r, r*0.9, 50), '#c9925a', shadow='#9a6a3a', lw=9)
    for i in range(1, int(n*k) + 1): T.shape(ellipse_pts(x, y, r*i/(n + 1), r*0.9*i/(n + 1), 40), '#d9a86a' if i % 2 else '#b07a44', lw=4)

def rewind_icon(c, x, y, size, col='#ffffff'):
    for k in range(2):
        x0 = x - size*0.1 + k*size*0.55
        c.move_to(x0, y); c.line_to(x0 + size*0.55, y - size*0.45); c.line_to(x0 + size*0.55, y + size*0.45); c.close_path()
        c.set_source_rgba(*hexc(col)); c.fill_preserve(); c.set_source_rgb(0.1, 0.08, 0.13); c.set_line_width(8); c.stroke()

def sausage(T, x, y, s=1.0):
    T.shape(ellipse_pts(x, y, 160*s, 55*s, 30), '#c86a4a', shadow='#a04a30', shade_dir=(0, 1), lw=7)
    for sd in (-1, 1): T.stroke([(x + sd*160*s, y), (x + sd*190*s, y - 10*s)], lw=6)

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
def card3(title, items, step=1.2, bgf=None, tcol=GOLD):
    def f(T, t, t0):
        u = t - t0; c = T.c; (bgf or BLUE)(T, t)
        n = len(items)
        for i, (nm, col, dr) in enumerate(items):
            x = W/2 + (i - (n - 1)/2)*600; k = back((u - 0.5 - i*step)/0.35, 1.4)
            if k <= 0.02:
                T.shape(rect(x - 270, 250, 540, 520), '#2a1f4a', lw=9); label(c, '?', x, 510, 240, '#6a4a9a', 0.05*math.sin(t*3 + i), 1.0); continue
            T.shape(rect(x - 270*k, 510 - 260*k, 540*k, 520*k), '#141a52', lw=9)
            if k > 0.9:
                c.save(); X0, Y0 = T.xf((x - 265, 255)); X1, Y1 = T.xf((x + 265, 765)); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.clip()
                dr(T, t, x, 520); c.restore()
            label(c, nm, x, 850, 60 if len(nm) > 14 else 72, col, -0.02, k)
        tit(c, u, title, 140, 96 if len(title) < 24 else 76, tcol, 0.1)
    return f
def age_card(bgf, draw, n, nd, big, sub, cake_x=1430, cake_w=700, bcol=GOLD, d0=0.8, d=1.4):
    """scene + birthday cake counting to n + big age tag"""
    def f(T, t, t0):
        u = t - t0; c = T.c; bgf(T, t); draw(T, t, u)
        m = count(u, d0, n, d); bcake(T, cake_x, 970, m, t, w=cake_w)
        if u > d0 + d: pop(c, u, big, cake_x, 160, 120 if len(big) < 11 else 96, bcol, d0 + d)
        if sub: pop(c, u, sub, cake_x, 290, 60, '#ffffff', d0 + d + 0.5)
    return f

# ---------------------------------------------------------------- 1 cold open
def _shark_slow(T, t, u, x=760, y=560, s=1.0): shark(T, x - 25*u, y + 10*math.sin(t*0.8), s, t)
sh_o1 = kclose(DEEP, 'SO SLOW...', SKYB, lambda T, t, u: _shark_slow(T, t, u, 640, 520, 0.75), brow=-0.6, sm=-0.3, er=50, look=(-0.8, 0.0), ty=180, tx=640)
sh_o2 = age_card(DEEP, lambda T, t, u: _shark_slow(T, t, u, 640, 480, 0.85), 400, 0, '~400 YEARS?!', 'GREENLAND SHARK', d0=0.6, d=2.2)
def _greats(T, t, u):
    for k in range(min(6, int(u/0.45) + 1)): label(T.c, 'GREAT', 1450 + 40*(k % 2), 200 + k*95, 64, [GOLD, MINT, SKYB, PINK, LILAC, ORNG][k], 0.05*(-1)**k, 1.0)
sh_o3 = kiko_r(_greats, None, PINK, brow=1.0, sm=-0.4, o=0.7, er=52, look=(0.6, -0.4), armF=((-60, -260), 10))
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; DEEP(T, t); _shark_slow(T, t, u, 960, 560, 0.9)
    for i, x in enumerate((300, 1620)): label(c, '?', x, 300 + 60*i, 220, '#8a6ab8', 0.1*math.sin(t*2 + i), back((u - 1.0 - 0.3*i)/0.3, 1.5))
    stamp(c, u, 'STILL NOT #1!', 1.6, 960, 900, 110, RED, -0.05)
sh_o5 = card3("BY THE END, YOU'LL KNOW...", [
    ('WHO LIVES LONGEST', GOLD, lambda T, t, x, y: (T.shape([(x - 90, y - 140), (x + 90, y - 140), (x + 70, y + 10), (x - 70, y + 10)], GOLD, shadow='#d8a820', lw=7),
                                                     T.shape(rect(x - 20, y + 10, 40, 60), GOLD, lw=6), T.shape(rect(x - 70, y + 70, 140, 34), '#8a5a3a', lw=6), label(T.c, '?', *T.xf((x, y - 60)), 110, '#8a5a3a', 0, 1.0))),
    ('HOW WE KNOW', SKYB, lambda T, t, x, y: (clam(T, t, x, y + 80, 0.8, 18), T.shape(ellipse_pts(x + 80, y - 40, 90, 90, 30), '#dff4ff', lw=9, alpha=0.5), T.stroke([(x + 150, y + 30), (x + 230, y + 120)], lw=24, col='#a0703c'))),
    ('START OVER', PINK, lambda T, t, x, y: jelly(T, x, y - 60, 0.75, t))], 1.3, DEEP)
def _cake_prop(T, t, u): bcake(T, 560, 900, 40, t, w=500, label_n=False)
sh_o6 = kclose(PARTY, 'COUNT THE CANDLES!', GOLD, _cake_prop, sm=1.0, brow=0.9, look=(-0.5, 0.2), armF=((-190, -240), 10), ty=330)

# ---------------------------------------------------------------- 2 quick answer
def sh_q1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i, (nm, col, w) in enumerate((('MOUSE', LILAC, 60), ('YOU', MINT, 300), ('TORTOISE', ORNG, 700), ('CLAM', GOLD, 1600))):
        y = 330 + i*170; k = ease((u - 0.4 - i*0.5)/0.8)
        label(c, nm, 230, y, 60, '#ffffff', 0, 1.0, FONT, 8); T.shape(rect(400, y - 40, max(4, w*k), 80), col, lw=7)
        if i == 3 and k > 0.95: label(c, '>>>', 1820, y, 80, GOLD, 0, 1.0)
    tit(c, u, 'LIFESPANS: WILDLY DIFFERENT', 130, 84, GOLD, 0.1)
def _mouse_scene(T, t, u): mouse(T, 600, 860, 1.4, t)
sh_q2 = age_card(PARTY, _mouse_scene, 3, 0, 'A FEW YEARS', 'HOUSE MOUSE', 1400, 420, LILAC, 0.6, 0.6)
def sh_q3(T, t, t0):
    u = t - t0; c = T.c; party(T, t)
    kiko_at(T, t, 480, 1040, 0.95, face=1, look=(0.6, 0.3), sm=0.9, brow=0.8)
    big = u > 3.2; n = count(u, 0.5, 80, 1.5) if not big else 80 + count(u, 3.2, 42, 1.2)
    bcake(T, 1300, 970, n, t, w=760)
    pop(c, u, 'YOU: ~80', 1300, 170, 110, MINT, 1.9)
    if big: stamp(c, u, 'RECORD: 122', 3.6, 1300, 320, 90, RED, -0.05)
def _alarm(T, t, u):
    x, y = 1520, 300; T.shape(ellipse_pts(x, y, 110, 110, 36), RED, lw=9); T.shape(ellipse_pts(x, y, 60, 60, 24), '#ffffff', lw=6)
    for k in range(3): T.stroke([(x + 130 + 25*k, y - 60 + 60*k), (x + 170 + 25*k, y - 80 + 60*k)], lw=8, col=GOLD, alpha=0.5 + 0.5*math.sin(t*20 + k))
    label(T.c, 'BEEP!', x, y + 180, 70, RED, 0.1*math.sin(t*20), 1.0)
sh_q4 = kiko_r(_alarm, 'FIRE ALARM!', RED, brow=1.0, sm=-0.5, o=0.7, er=52, look=(0.6, -0.4), sweat=True)
LAD = [('TORTOISE', '194', ORNG, 260), ('WHALE', '211', SKYB, 320), ('SHARK', '~400', '#8a96a8', 500), ('CLAM', '507', GOLD, 600), ('???', '???', PINK, 640)]
def sh_q5(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); ladder(T, c, u, LAD, 0, 300, 800, 330)
    tit(c, u, 'THE LIFESPAN LADDER', 120, 100, GOLD, 0.1)
def sh_q6(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    mouse(T, 520, 560, 1.0, t); label(c, 'SMALL', 520, 300, 80, LILAC, 0, 1.0); label(c, 'SHORT LIFE', 520, 780, 70, '#ffffff', 0, back((u - 0.6)/0.3, 1.5))
    T.shape(rect(1150, 300, 520, 520), '#2a1f4a', lw=9); label(c, '?', 1410, 560, 260, '#8a6ab8', 0.06*math.sin(t*3), 1.0)
    if u > 2.4: stamp(c, u, 'RULE BREAKER', 2.4, 1410, 900, 80, PINK, -0.05)
    tit(c, u, 'USUALLY...', 130, 100, GOLD, 0.1)
def _rebel(T, t, u):
    T.shape(star(1520, 330, 130, 60, 5, t*0.5), GOLD, lw=8); label(T.c, '!', 1520, 330, 110, RED, 0, 1.0)
sh_q7 = kiko_r(_rebel, 'I LIKE IT!', GOLD, sm=1.0, brow=0.9, look=(0.6, -0.3), armF=((-60, -260), 10))

# ---------------------------------------------------------------- 3 naked mole-rat
def sh_m1(T, t, t0):
    u = t - t0; c = T.c; tunnel(T, t); molerat(T, t, 700 + 40*math.sin(t*0.6), 820, 1.4)
    tit(c, u, 'THE NAKED MOLE-RAT', 120, 100, GOLD, 0.2)
    for i, (nm, x, y) in enumerate((('PINK', 1450, 340), ('WRINKLY', 1650, 430), ('BIG TEETH', 1480, 990))): pop(c, u, nm, x, y, 64, PINK if i < 2 else '#ffffff', 1.2 + i*0.8)
sh_m2 = kiko_r(lambda T, t, u: (sausage(T, 1460, 300, 1.0), T.shape(rect(1590, 270, 22, 40), '#fff6d8', lw=4), T.shape(rect(1612, 270, 22, 40), '#fff6d8', lw=4)), 'SAUSAGE + TEETH!', PINK, sm=1.0, brow=0.9, look=(0.6, -0.3))
def sh_m3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); T.stroke([(960, 120), (960, 1000)], lw=10, col='#ffffff')
    mouse(T, 430, 480, 0.9, t); molerat(T, t, 1430, 520, 0.9, -1)
    bcake(T, 480, 960, count(u, 0.8, 3, 0.5), t, w=380); bcake(T, 1440, 960, count(u, 2.4, 30, 1.0), t, w=520)
    label(c, 'MOUSE', 480, 140, 80, LILAC, 0, 1.0); label(c, 'NAKED MOLE-RAT', 1440, 140, 70, PINK, 0, 1.0)
    pop(c, u, 'A FEW YEARS', 480, 640, 60, '#ffffff', 1.4); pop(c, u, '30+ YEARS!', 1440, 660, 90, GOLD, 3.5)
sh_m4 = kiko_r(lambda T, t, u: mouse(T, 1500, 380, 0.6, t), 'STEP IT UP, MOUSE!', MINT, brow=0.9, sm=0.7, look=(0.7, -0.1), armF=((-260, -160), 0))
def _ladder_icon(T, t, u):
    for sd in (-1, 1): T.stroke([(1500 + sd*90, 140), (1500 + sd*90, 560)], lw=14, col='#c08a4a')
    for k in range(5): T.stroke([(1410, 180 + k*85), (1590, 180 + k*85)], lw=12, col='#c08a4a')
    tortoise(T, 1500, 610, 0.25, t)
sh_m5 = nova_r(_ladder_icon, 'RUNG 1: ON LAND', ORNG, sm=0.9, brow=0.9)

# ---------------------------------------------------------------- 4 Jonathan
def sh_j1(T, t, t0):
    u = t - t0; c = T.c; island(T, t); tortoise(T, 1100, 940, 1.15, t)
    tit(c, u, 'JONATHAN', 130, 130, GOLD, 0.2); pop(c, u, 'SAINT HELENA', 420, 420, 70, '#ffffff', 1.6); pop(c, u, 'ATLANTIC OCEAN', 420, 520, 56, SKYB, 2.4)
def sh_j2(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    T.shape(rect(560, 180, 800, 620), '#f2e6c8', lw=10); T.shape(rect(600, 220, 720, 540), '#d8c49a', lw=6)
    tortoise(T, 1020, 700, 0.85, t*0.0, sepia=True)
    stamp(c, u, '1882', 0.6, 400, 300, 100, ORNG, -0.12)
    pop(c, u, 'ALREADY FULLY GROWN', 960, 880, 74, GOLD, 2.6)
sh_j3 = kiko_r(lambda T, t, u: (T.shape(rect(1400, 200, 260, 200), '#f2e6c8', lw=8), tortoise(T, 1530, 370, 0.22, 0.0, sepia=True)), 'HOW OLD?!', ORNG, brow=1.0, sm=-0.3, o=0.5, er=50, look=(0.6, -0.4))
def sh_j4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(200, 800), (1720, 800)], lw=10, col='#ffffff')
    k = ease((u - 0.4)/2.0)
    for i, sc in enumerate((0.25, 0.45, 0.65, 0.85)):
        if k > i/4: tortoise(T, 360 + i*400, 790, sc, t)
    for i, yr in enumerate(('1832', '', '', '1882')): label(c, yr, 360 + i*400 - 60, 880, 60, '#ffffff', 0, 1.0 if yr and k > i/4 else 0.0)
    pop(c, u, 'FULLY GROWN = 50+ YEARS', 960, 160, 80, GOLD, 2.2)
sh_j5 = age_card(island, lambda T, t, u: tortoise(T, 520, 980, 0.95, t, hat=u > 2.0), 194, 0, '194 IN 2026!', 'OLDEST ON LAND', 1380, 720, ORNG, 0.5, 1.6)
sh_j6 = kclose(PARTY, 'HAPPY BIRTHDAY!', PINK, lambda T, t, u: tortoise(T, 560, 960, 0.6, t, hat=True), sm=1.0, brow=0.9, look=(-0.6, 0.2), armF=((-60, -270), 10), armB=((60, -270), -10), ty=260)

# ---------------------------------------------------------------- 5 bowhead
def sh_w1(T, t, t0):
    u = t - t0; c = T.c; arctic(T, t); whale(T, 900 + 30*math.sin(t*0.5), 600, 1.1, t)
    tit(c, u, 'THE BOWHEAD WHALE', 290, 104, GOLD, 0.3); pop(c, u, 'ARCTIC SEAS', 1550, 960, 70, SKYB, 1.6)
def _nobday(T, t, u):
    T.shape(rect(1380, 160, 280, 300), '#ffffff', lw=8); T.shape(rect(1380, 160, 280, 70), RED, lw=8)
    label(T.c, '?', 1520, 350, 150, '#8a6ab8', 0.05*math.sin(t*3), 1.0)
sh_w2 = nova_r(_nobday, 'NO BIRTHDAY!', SKYB, sm=0.3, brow=0.9, look=(0.8, -0.3))
def sh_w3(T, t, t0):
    u = t - t0; c = T.c; arctic(T, t); z = 1 + 0.6*ease((u - 1.0)/1.5)
    c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 - 120*(z - 1)*1.2, -H/2 + 150*(z - 1)*1.4)
    whale(T, 900, 620, 1.1, t, tip=clamp((u - 1.4)/0.6)); c.restore()
    pop(c, u, 'HARPOON TIP FROM THE 1800s', 960, 160, 76, GOLD, 2.4)
    pop(c, u, 'IN A LIVING WHALE!', 960, 930, 80, '#ffffff', 3.6)
sh_w4 = kiko_r(lambda T, t, u: harpoon_tip(T, 1520, 260, 0.8), 'OLD SOUVENIR!', GOLD, brow=1.0, sm=0.4, o=0.5, er=50, look=(0.6, -0.4))
def sh_w5(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    eye_lens(T, c, 620, 560, 260, t, 6, 0.6)
    x, y = 1400, 520; T.shape(ellipse_pts(x, y, 200, 200, 40), '#ffffff', lw=9)
    a = -math.pi/2 + 2*math.pi*(u/3.0); T.stroke([(x, y), (x + 160*math.cos(a), y + 160*math.sin(a))], lw=12, col=RED); T.dot(x, y, 16)
    pop(c, u, 'EYE LENS', 620, 160, 90, SKYB, 0.4); pop(c, u, '= A SLOW CLOCK', 1400, 860, 80, GOLD, 2.0)
sh_w6 = age_card(arctic, lambda T, t, u: whale(T, 560, 620, 0.75, t), 211, 0, '~211 YEARS!', 'OLDEST WHALE MEASURED', 1400, 720, SKYB, 0.5, 1.4)
def _medal(T, t, u):
    T.stroke([(1480, 200), (1540, 330)], lw=14, col=RED); T.stroke([(1600, 200), (1540, 330)], lw=14, col=SKYB)
    T.shape(ellipse_pts(1540, 400, 80, 80, 30), GOLD, shadow='#d8a820', lw=7); label(T.c, '1', 1540, 400, 80, '#8a5a1a', 0, 1.0)
sh_w7 = kiko_r(_medal, 'OLDEST MAMMAL!', GOLD, sm=1.0, brow=0.9, look=(0.5, -0.4), armF=((-60, -260), 10))
def sh_w8(T, t, t0):
    u = t - t0; c = T.c; sea_bg(T, t, 0.9)
    T.flat(rect(-200, -200, 2400, 1500), '#000000', 0.3)
    k = ease((u - 0.8)/2.0); x = 2000 - 1300*k
    shark(T, x, 620, 1.1, t); T.flat(rect(-200, -200, 2400, 1500), '#040818', 0.55*(1 - 0.6*k))
    tit(c, u, 'THE WEIRDEST PART...', 150, 110, PINK, 0.2)
    pop(c, u, 'EVEN OLDER?!', 960, 920, 90, GOLD, 2.6)

# ---------------------------------------------------------------- 6 Greenland shark
def sh_s1(T, t, t0):
    u = t - t0; c = T.c; DEEP(T, t); _shark_slow(T, t, u, 1000, 600, 1.1)
    tit(c, u, 'THE GREENLAND SHARK', 140, 104, GOLD, 0.2); pop(c, u, 'COLD + DARK', 400, 940, 70, SKYB, 1.6); pop(c, u, 'N. ATLANTIC + ARCTIC', 1420, 940, 60, '#ffffff', 2.6)
def sh_s2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); shark(T, 900, 460, 0.9, t)
    T.shape(rect(300, 760, 1320, 110), '#ffe066', lw=8)
    for i in range(27): T.stroke([(320 + i*48, 760), (320 + i*48, 800 + (25 if i % 2 == 0 else 0))], lw=5)
    g = ease((u - 0.6)/1.5); T.flat(rect(320, 875, 48*g, 40), RED)
    pop(c, u, '1 CM PER YEAR', 960, 160, 110, GOLD, 0.8); pop(c, u, 'UNDER 1/2 INCH!', 960, 990, 80, '#ffffff', 2.4)
def _measure(T, t, u):
    for k in range(5): T.stroke([(1400, 160 + k*90), (1480, 160 + k*90)], lw=8, col='#ffffff'); label(T.c, f'{5 - k}', 1530, 160 + k*90, 50, '#ffffff', 0, 1.0)
    T.stroke([(1440, 520), (1440, 520 - 380*ease(u/1.5))], lw=16, col=MINT)
sh_s3 = kiko_r(_measure, 'I GROW FASTER!', MINT, sm=1.0, brow=0.9, look=(0.6, -0.4), armF=((-60, -260), 10))
def sh_s4(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    eye_lens(T, c, 960, 540, 330, t, 7, 0.4 + 0.6*clamp((u - 1.5)/0.8), PINK)
    pop(c, u, 'LAYERS ADDED FOR LIFE', 960, 110, 74, '#ffffff', 0.5)
    if u > 1.6: T.stroke([(1000, 520), (1400, 300)], lw=8, col=PINK); pop(c, u, 'CENTER: FROM BIRTH', 1520, 260, 64, PINK, 1.8)
    pop(c, u, 'NEVER CHANGES', 960, 980, 80, GOLD, 3.4)
def sh_s5(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    T.stroke([(160, 640), (1760, 640)], lw=12, col='#ffffff')
    for i, yr in enumerate(('1600', '1700', '1800', '1900', '2000')):
        x = 160 + i*400; T.stroke([(x, 610), (x, 670)], lw=8, col='#ffffff'); label(c, yr, x, 730, 56, '#ffffff', 0, 1.0, FONT, 8)
    xb = 160 + 3.5*400; k = clamp((u - 1.0)/0.4)
    if k > 0:
        T.stroke([(xb, 640), (xb, 360)], lw=10, col=GOLD); T.shape([(xb, 360), (xb + 160, 400), (xb, 440)], GOLD, lw=6)
        T.glow(xb, 640, 80*k, MINT, ((1.8, 0.2), (1.3, 0.3))); label(c, '1950s', xb, 300, 80, GOLD, -0.03, back(k, 1.5))
    pop(c, u, 'SPECIAL CARBON MARK', 960, 130, 90, MINT, 2.2)
    pop(c, u, 'A HIDDEN DATE STAMP', 960, 900, 70, '#ffffff', 3.4)
def sh_s6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i in range(28):
        x = 260 + (i % 7)*230; y = 280 + (i//7)*170; mark = i in (3, 11, 22)
        k = clamp((u + 0.3 - i*0.04)/0.3)
        if k <= 0: continue
        T.shape(ellipse_pts(x, y, 90*k, 34*k, 20), MINT if (mark and u > 2.4) else '#6b7480', lw=5)
        T.shape([(x + 80*k, y), (x + 120*k, y - 30*k), (x + 120*k, y + 30*k)], MINT if (mark and u > 2.4) else '#6b7480', lw=4)
    pop(c, u, 'ONLY 3 OF 28', 960, 110, 100, MINT, 2.4); pop(c, u, 'THE REST: OLDER!', 960, 990, 86, GOLD, 4.0)
sh_s7 = age_card(DEEP, lambda T, t, u: _shark_slow(T, t, u, 600, 520, 0.7), 392, 0, '~392 YEARS!', 'GIVE OR TAKE 120', 1400, 760, '#c8d4e2', 0.5, 2.0)
def _pm(T, t, u): label(T.c, '+/- 120', 1520, 330, 110, GOLD, 0.06*math.sin(t*4), 1.0)
sh_s8 = kiko_r(_pm, 'A BIG MAYBE!', GOLD, brow=-0.5, sm=0.2, er=46, lid=0.3, look=(0.6, -0.3))
def sh_s9(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    x0, x1, y = 260, 1660, 420; T.stroke([(x0, y), (x1, y)], lw=14, col='#ffffff')
    k = ease((u - 0.4)/1.2); T.shape(rect(x0 + (x1 - x0)*0.5*(1 - k), y - 40, (x1 - x0)*k, 80), MINT, lw=7, alpha=0.8)
    for v, f, col in ((272, 0.0, SKYB), (392, 0.5, GOLD), (512, 1.0, PINK)):
        label(c, str(v), x0 + (x1 - x0)*f, y - 110, 80, col, 0, back((u - 0.6 - f)/0.3, 1.5))
    pop(c, u, 'LOWEST GUESS: 270+', 600, 200, 60, SKYB, 1.6)
    T.shape(rect(560, 650, 800, 300), '#141a52', lw=9)
    pop(c, u, 'GROWN UP AT', 960, 730, 70, '#ffffff', 3.2); pop(c, u, '~150 YEARS!', 960, 860, 110, GOLD, 3.8)
def _teen(T, t, u):
    T.shape(rect(1400, 200, 260, 160), '#2a2a3a', lw=8); T.shape(rect(1420, 220, 220, 120), SKYB, lw=5); label(T.c, '150', 1530, 280, 70, INK, 0, 1.0)
sh_s10 = kiko_r(_teen, 'STILL A TEEN?!', SKYB, brow=1.0, sm=-0.4, o=0.6, er=52, look=(0.6, -0.4))

# ---------------------------------------------------------------- 7 lobster myth
def sh_l1(T, t, t0):
    u = t - t0; c = T.c; BED(T, t); lobster(T, 860, 760, 1.0, t)
    tit(c, u, 'LOBSTERS LIVE FOREVER?', 140, 100, GOLD, 0.2)
    pop(c, u, 'TRUE?', 500, 380, 90, MINT, 2.4); pop(c, u, 'FALSE?', 1420, 380, 90, RED, 3.0)
def _phone(T, t, u):
    T.shape(rect(1430, 170, 200, 340), '#2a2a3a', lw=8); T.shape(rect(1450, 200, 160, 270), '#ffffff', lw=4)
    lobster(T, 1530, 330, 0.22, t); label(T.c, 'FOREVER', 1530, 430, 40, GOLD, 0, 1.0)
sh_l2 = kiko_r(_phone, 'TRUE!', MINT, sm=1.0, brow=0.9, look=(0.6, -0.3), armF=((-120, -220), 10))
def sh_l3(T, t, t0):
    u = t - t0; c = T.c; BED(T, t); k = ease((u - 1.0)/2.0)
    lobster(T, 860 - 380*k, 720, 1.0, t, ghost=True); lobster(T, 860 + 260*k, 740, 1.0 + 0.15*k, t)
    stamp(c, u, 'FALSE!', 0.4, 960, 180, 120, RED, -0.06)
    pop(c, u, 'SHED THE WHOLE SHELL', 960, 960, 76, '#ffffff', 2.4)
def sh_l4(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); T.stroke([(220, 860), (1700, 860)], lw=10, col='#ffffff')
    for i in range(5):
        x = 380 + i*300; h = 120 + i*140; k = ease((u + 0.4 - i*0.5)/0.4)
        T.shape(rect(x - 90, 860 - h*k, 180, h*k + 2), mixc(MINT, RED, i/4), lw=7); label(c, f'SHED {i + 1}', x, 920, 48, '#ffffff', 0, 1.0 if k > 0.5 else 0, FONT, 6)
    pop(c, u, 'MORE ENERGY EVERY TIME', 960, 150, 84, ORNG, -0.3)
def sh_l5(T, t, t0):
    u = t - t0; c = T.c; BED(T, t); lobster(T, 800, 740, 1.0, t*0.2, col='#b8604a', sh='#8a3a2a')
    T.shape(rect(1300, 300, 420, 130), INK, lw=8); k = 1 - ease((u - 0.4)/2.0); T.flat(rect(1320, 320, 380*k, 90), mixc(RED, MINT, k))
    label(c, 'ENERGY', 1510, 250, 60, '#ffffff', 0, 1.0, FONT, 8)
    pop(c, u, 'STUCK!', 800, 420, 100, ORNG, 2.6)
    stamp(c, u, 'MYTH!', 3.8, 1500, 700, 140, RED, -0.08)
sh_l6 = kiko_r(lambda T, t, u: lobster(T, 1520, 380, 0.4, t), 'MYTH BUSTED!', RED, sm=0.3, brow=0.6, look=(0.6, -0.2))

# ---------------------------------------------------------------- 8 Ming
def sh_c1(T, t, t0):
    u = t - t0; c = T.c; BED(T, t); clam(T, 960, 820, 1.3, t, 24)
    tit(c, u, 'RUNG 4: A CLAM!', 150, 120, GOLD, 0.2); pop(c, u, 'OLDEST AGE EVER COUNTED', 960, 990, 64, '#ffffff', 2.4)
sh_c2 = kiko_r(lambda T, t, u: clam(T, 1520, 420, 0.45, t, 10), 'IT JUST SITS THERE!', PINK, brow=-0.4, sm=-0.2, lid=0.4, er=44, look=(0.6, 0.2))
def sh_c3(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#7fc4ff', '#e8f6ff', 420)
    T.shape(rect(-200, 420, 2400, 900), '#1f5a9a', lw=8); boat(T, t, 960, 420, 1.0)
    T.stroke([(1080, 360), (1080, 360 + 500*ease((u - 1.0)/1.5))], lw=6, col='#ffffff')
    if u > 2.5: clam(T, 1080, 900, 0.35, t, 8)
    T.shape(rect(-200, 960, 2400, 300), '#d8c28a', lw=8)
    pop(c, u, 'ICELAND, 2006', 480, 160, 96, GOLD, 0.4)
def sh_c4(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    clam(T, 560, 640, 1.2, t, max(2, int(30*ease((u - 0.4)/3.0))))
    tree_rings(T, 1400, 520, 260, 12, ease((u - 0.8)/3.0))
    pop(c, u, '1 BAND = 1 YEAR', 960, 130, 100, GOLD, 0.4); label(c, 'LIKE A TREE', 1400, 900, 70, '#ffffff', 0, back((u - 2.0)/0.3, 1.5))
def counter_card(n, d0, d, txt, col, stamp_txt=None):
    def f(T, t, t0):
        u = t - t0; c = T.c; BLUE(T, t); clam(T, 520, 700, 1.1, t, 40)
        T.shape(ellipse_pts(640, 520, 160, 160, 40), '#dff4ff', lw=10, alpha=0.4); T.stroke([(760, 640), (880, 780)], lw=34, col='#a0703c')
        m = count(u, d0, n, d) if stamp_txt is None else 405 + count(u, d0, n - 405, d)
        T.shape(rect(1080, 340, 640, 300), INK, lw=8); label(c, f'{m}', 1400, 490, 170, col, 0, 1.0)
        pop(c, u, txt, 1400, 200, 74, '#ffffff', 0.2)
        if stamp_txt and u > d0 + d: stamp(c, u, stamp_txt, d0 + d, 1400, 820, 110, RED, -0.06)
    return f
sh_c5 = counter_card(405, 0.5, 2.5, 'FIRST COUNT', SKYB)
sh_c6 = counter_card(507, 0.6, 1.8, 'COUNT AGAIN...', GOLD, '507 YEARS!')
sh_c7 = kiko_r(lambda T, t, u: clam(T, 1520, 420, 0.45, t, 20), 'NAME?!', GOLD, brow=1.0, sm=0.4, o=0.6, er=52, look=(0.6, -0.4))
sh_c8 = age_card(BED, lambda T, t, u: (clam(T, 520, 800, 1.0, t, 30), label(T.c, 'MING', 520, 520, 110, GOLD, -0.03, back((u - 0.3)/0.3, 1.5))), 507, 0, 'NOT THE WINNER?!', None, 1400, 800, PINK, 0.6, 1.4)

# ---------------------------------------------------------------- 9 jellyfish
def sh_y1(T, t, t0):
    u = t - t0; c = T.c; SEA(T, t); z = 1.0 - 0.6*ease((u - 1.4)/1.0)
    jelly(T, 960, 520, 1.3*z, t)
    if u > 2.2:
        T.shape(rect(660, 820, 600, 70), '#ffe066', lw=8)
        for i in range(13): T.stroke([(680 + i*45, 820), (680 + i*45, 850 + (15 if i % 2 == 0 else 0))], lw=4)
        pop(c, u, 'ABOUT 4.5 MM', 960, 960, 76, GOLD, 2.4)
    tit(c, u, 'THE IMMORTAL JELLYFISH', 130, 96, PINK, 0.4)
def _cape(T, t, u):
    T.shape([(1440, 200), (1620, 200), (1680, 520 + 20*math.sin(t*4)), (1380, 520 - 20*math.sin(t*4))], RED, lw=8); jelly(T, 1530, 240, 0.35, t, glow=False)
sh_y2 = kiko_r(_cape, 'SUPERHERO?!', RED, brow=1.0, sm=0.5, o=0.5, er=52, look=(0.6, -0.4))
def sh_y3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    polyp(T, 480, 680, 1.0, t, 1.0); label(c, 'BABY: POLYP', 480, 880, 70, LILAC, 0, back((u - 0.4)/0.3, 1.5))
    k = ease((u - 2.0)/1.0); T.stroke([(760, 520), (760 + 400*k, 520)], lw=16, col=GOLD)
    if k > 0.95: T.shape([(1180, 520), (1120, 480), (1120, 560)], GOLD, lw=6)
    if u > 3.0: jelly(T, 1460, 440, 0.8, t); label(c, 'GROWN-UP JELLY', 1460, 880, 70, PINK, 0, back((u - 3.0)/0.3, 1.5))
def sh_y4(T, t, t0):
    u = t - t0; c = T.c; SEA(T, t); T.shape(rect(-200, 900, 2400, 400), '#7a6a8f', lw=8)
    g = 1 - ease((u - 2.4)/1.4); yy = 380 + 360*ease((u - 1.6)/1.6)
    jelly(T, 960, yy, 0.9*(0.5 + 0.5*g), t, g=g)
    if u > 3.6: polyp(T, 960, 900, 1.2, t, ease((u - 3.6)/0.8))
    pop(c, u, 'HURT? HUNGRY?', 960, 140, 90, ORNG, 0.4)
    if u > 4.2: stamp(c, u, 'BABY AGAIN!', 4.2, 1500, 420, 100, PINK, -0.06)
def _rewind_prop(T, t, u): rewind_icon(T.c, 1450, 330, 180, PINK)
sh_y5 = kiko_r(_rewind_prop, 'BACKWARDS?!', PINK, brow=1.0, sm=-0.6, o=0.8, er=54, look=(0.6, -0.4), armF=((-60, -260), 10))
def sh_y6(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    cx, cy, R = 960, 560, 330; a = t*1.4
    pts = [(cx + R*math.cos(q), cy + R*0.8*math.sin(q)) for q in np.linspace(0, 2*math.pi, 60)]
    T.stroke(pts, lw=12, col=GOLD)
    T.shape([(cx + R*math.cos(a), cy + R*0.8*math.sin(a) - 30), (cx + R*math.cos(a) + 40, cy + R*0.8*math.sin(a)), (cx + R*math.cos(a), cy + R*0.8*math.sin(a) + 30)], GOLD, lw=5)
    polyp(T, cx - R, cy + 120, 0.6, t); jelly(T, cx + R, cy - 60, 0.55, t, glow=False)
    n = 1 + int(u/1.2); label(c, f'x{n}', cx, cy, 160, PINK, 0, 1.0)
    pop(c, u, 'AGAIN, AND AGAIN', 960, 110, 90, GOLD, 0.3)
def sh_y7(T, t, t0):
    u = t - t0; c = T.c; SEA(T, t); jelly(T, 760, 480, 1.0, t)
    pop(c, u, 'NEVER SEEN DYING OF OLD AGE', 960, 120, 72, GOLD, 0.3)
    if u > 2.6:
        fx = 2100 - 700*ease((u - 2.6)/1.2); T.shape(ellipse_pts(fx, 520, 120, 60, 24), '#ff8a3d', lw=6); T.shape([(fx + 110, 520), (fx + 190, 470), (fx + 190, 570)], '#ff8a3d', lw=5)
        T.dot(fx - 70, 505, 10, INK); pop(c, u, 'CAN STILL BE EATEN', 1450, 860, 64, '#ffffff', 2.8)
    if u > 4.6: stamp(c, u, 'RESTART!', 4.6, 760, 900, 100, MINT, -0.05)
sh_y8 = kclose(SEA, 'REWIND BUTTON!', PINK, lambda T, t, u: (jelly(T, 560, 560, 0.8, t), rewind_icon(T.c, 420, 900, 150, GOLD)), sm=1.0, brow=0.9, o=0.5, look=(-0.6, 0.1), ty=200)

# ---------------------------------------------------------------- 10 recap + poll
sh_e1 = card3('RECAP', [('MOUSE: A FEW YEARS', LILAC, lambda T, t, x, y: mouse(T, x - 40, y + 60, 0.9, t)),
                        ('MOLE-RAT: 30+', PINK, lambda T, t, x, y: molerat(T, t, x - 20, y + 120, 0.75)),
                        ('JONATHAN: ~194', ORNG, lambda T, t, x, y: tortoise(T, x + 60, y + 200, 0.6, t))], 0.9)
sh_e2 = card3('RECAP', [('WHALE: ~211', SKYB, lambda T, t, x, y: whale(T, x - 30, y, 0.5, t)),
                        ('SHARK: ~400', '#c8d4e2', lambda T, t, x, y: shark(T, x, y, 0.5, t)),
                        ('MING: 507', GOLD, lambda T, t, x, y: clam(T, x, y + 100, 0.85, t, 24))], 0.9, DEEP)
def sh_e3(T, t, t0):
    u = t - t0; c = T.c; SEA(T, t); jelly(T, 960, 480, 1.2, t); rewind_icon(c, 1500, 500, 160, GOLD)
    pop(c, u, 'STARTS ITS LIFE OVER', 960, 940, 90, PINK, 0.4)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#6b4a36'); T.flat(rect(960, -100, 1100, 1300), '#c04a9a')
    clam(T, 480, 700, 1.1, t, 30); bcake(T, 480, 1040, 507, t, w=620, label_n=False)
    jelly(T, 1440, 560, 1.0, t, glow=False)
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 170, 'A: 507 YEARS', '#8a5a3a', k1); poll_chip(c, 1440, 170, 'B: RESTART', '#c04a9a', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 4.0)/0.3, 1.6), back((u - 5.6)/0.3, 1.6)); tit(T.c, u, 'WHICH WOULD YOU PICK?', 380, 84, GOLD, 1.5)
sh_pick = kclose(PARTY, 'RESTART!', PINK, lambda T, t, u: (bcake(T, 560, 960, 12, t, w=500, label_n=False), rewind_icon(T.c, 400, 560, 150, GOLD)), sm=1.0, brow=0.9, ty=260, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 380, 88, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6  q1 q2 q3 q4 q5 q6 q7  m1 m2 m3 m4 m5  j1 j2 j3 j4 j5 j6  w1 w2 w3 w4 w5 w6 w7 w8  '
              's1 s2 s3 s4 s5 s6 s7 s8 s9 s10  l1 l2 l3 l4 l5 l6  c1 c2 c3 c4 c5 c6 c7 c8  y1 y2 y3 y4 y5 y6 y7 y8  '
              'e1 e2 e3 poll pick out').split()
NOPUNCH = {'o2', 'o5', 'q1', 'q3', 'q5', 'm3', 'j4', 'j5', 'w3', 'w6', 'w8', 's2', 's5', 's6', 's7', 's9', 'l3', 'l4', 'l5',
           'c4', 'c5', 'c6', 'c8', 'y1', 'y3', 'y4', 'y6', 'y7', 'e1', 'e2', 'poll', 'out'}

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
        for (nm, d, s_, g) in (('o2', 2.8, 'chime4', 0.25), ('o4', 1.6, 'fwump', 0.35), ('q3', 3.6, 'fwump', 0.3), ('q6', 2.4, 'fwump', 0.3),
                               ('m3', 3.5, 'chime4', 0.25), ('j2', 0.6, 'fwump', 0.3), ('j5', 2.1, 'chime4', 0.25), ('w3', 1.4, 'chime', 0.25),
                               ('w6', 1.9, 'chime4', 0.25), ('s6', 2.4, 'chime', 0.25), ('s7', 2.5, 'chime4', 0.25), ('l3', 0.4, 'fwump', 0.35),
                               ('l5', 3.8, 'fwump', 0.35), ('c6', 2.4, 'fwump', 0.4), ('c8', 2.0, 'chime4', 0.25), ('y4', 4.2, 'bloop', 0.3),
                               ('y7', 4.6, 'boing', 0.3), ('o6', 0.3, 'chime', 0.2), ('j6', 0.3, 'chime4', 0.25)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'w8': DROPS.append((t0 - 0.3, t0 + 0.5))
        if n == 'y1': DROPS.append((t0 - 0.2, t0 + 0.6))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1350, 560, '#ff7ab8', '#3a0f5a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    bcake(T, 1180, 1070, 507, 3.0, w=640, label_n=False); clam(T, 1180, 620, 1.0, 3.0, 30)
    jelly(T, 1450, 230, 0.6, 3.0)
    kiko_at(T, 3.0, 1780, 1380, 1.2, face=-1, er=54, brow=1.0, sm=-0.8, o=0.8, look=(-0.8, -0.3), blink=False, armF=((-60, -270), 10), armB=((60, -270), -10))
    emoji_burst(c, 1690, 160, 110, '?!')
    big_text(c, '507', 430, 260, 260, col='#ffd43b', max_w=800); big_text(c, 'YEARS...', 430, 500, 170, max_w=820)
    big_text(c, 'NOT #1?!', 430, 800, 200, col='#7fe8ff', max_w=820)
