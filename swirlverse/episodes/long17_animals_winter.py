# SPINE: Kiko finds a frog frozen solid, so Nova tours the three winter plans (leave, sleep, tough it out) from the tern that flies
# pole to pole, to a bird that shivers all night, a bear with 8 heartbeats a minute, a squirrel colder than ice, clear-blooded fish,
# and back to the frog, which thaws heart first and hops away.
"""LONG17 - How Do Animals Survive the Winter? (The WEIRDEST Tricks) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-21, winter solstice): 'how do animals survive winter' is a classic question people type every December
(school topic, 'People also ask'); seasonal; animals family (our search terms: koala, goldfish, animal heartbeat). DAILY_RUN 'funnel
first': deep dive on the Short 'How Does This Frog Survive Being FROZEN?' (rXpsQ7EyV1c, 76% viewed, 1,241 views in 28 days, 3rd best
%viewed in top28). Last long was body/psychology (tickle); the animal long (sleep) was 10 days ago and did not cover hibernation.
Competition: kids' explainers exist; our angle is a 3-plan LADDER from normal to weirdest, with numbers (8 heartbeats, -2.9 C,
71,000 km) and the frozen frog as the cold open AND the final wow.
Research gate: curiosity 5 (frozen and alive?), relatable 5 (everyone feels winter, pets, birds at the feeder), visual 5 (frog in ice,
bear den, puffball bird, clear-blooded fish), certainty 5 (NPS, Guinness, National Geographic, AMNH, PBS NOVA), freshness 3 = 23/25.
Facts and sources (2+ each):
- Arctic tern: Greenland <-> Antarctica each year; 2010 study (Egevang et al., PNAS) with 1.4 g geolocators; average ~71,000 km
  (44,000 miles) a year; lives 30+ years; lifetime ~2.4 million km = three trips to the Moon and back (National Geographic 2010;
  Yale E360 2010; phys.org 2010). A US penny weighs 2.5 g (US Mint), so the tracker is 'lighter than a penny'.
- Chickadees: fluff feathers to trap insulating air (NWF 1991 'Little Dynamo'; Cornell All About Birds); shiver all night and burn
  most of their fat reserves (NWF 2008; All About Birds); lower body temperature at night by ~12-20 F (NWF 2008 and NWF 1991) ->
  said 'several degrees'; feet kept near freezing, warm blood going down warms cold blood coming back (All About Birds; CBC).
- Bears: months without eating, drinking, urinating or defecating (NPS Katmai; NPS Species Spotlight; PBS NOVA; PBS NewsHour);
  heart rate ~45 -> 8 bpm (NPS Species Spotlight; NPS Katmai 8-10; NOVA 40-50 -> 8); ~1 breath a minute (NPS Katmai; PBS NewsHour);
  body temperature only ~37.7 C/100 F -> ~31 C/88 F (NPS Katmai; NPS; NOVA); urea recycled into protein (NPS Katmai; NOVA; NPS);
  lose up to ~30-33% of body weight but not muscle or bone (NPS Katmai; NPS; NOVA).
- Arctic ground squirrel: hibernates 7-8 months (NPS; Audubon up to 10; Guinness up to 9); body temperature -2.9 C, the lowest ever
  measured in a mammal, supercooled not frozen (Guinness; NPS; UAF; Audubon -3 C; Brian Barnes, UAF, late 1980s); every 2-3 weeks
  it shivers 12-15 h back up to ~37 C/98 F (NPS; Audubon 'every 20 days or so for about 12 hours').
- Antarctic fish: seawater ~ -1.9 C, salt keeps it liquid (Exploratorium; Open University OpenLearn); ordinary fish blood would freeze
  (OpenLearn -0.6 to -1 C; Exploratorium); antifreeze proteins bind tiny ice crystals and stop them growing (Exploratorium; OpenLearn;
  AMNH); icefish have no red blood cells or hemoglobin, colourless blood (AMNH; PBS 'Why don't Antarctic fish freeze to death').
- Wood frog: freezes for months, heart and breathing stop; liver floods cells with glucose; ice forms outside the cells; thaws heart
  first, then brain, then legs; lives across North America up to Alaska; winters in the leaf litter (NPS Gates of the Arctic;
  National Geographic; Audubon) - same facts as EP49.
Dropped (one source only or conflicting): tern weight (99 vs 113 g), chickadee weight and seed counts, icefish 'only vertebrate',
icefish heart size, frog % frozen.
Original cast only. Animals are generic cartoon animals of our own design. No brands, no real people. Family friendly."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open
 K("Nova, look! This frog is frozen solid. Like an ice cube!", 1, "Nova, look! This frog is FROZEN SOLID. Like an ice cube!"),
 N("Its heart has stopped. It isn't breathing. And in spring, it will wake up, and hop away.", 1,
   "Its heart has STOPPED. It isn't breathing. And in spring, it will WAKE UP, and hop away."),
 K("No way! How?!", 1, "No WAY! How?!"),
 N("Winter is brutally cold. But animals have some amazingly weird tricks to survive it.", 1, "Winter is brutally cold. But animals have some amazingly WEIRD tricks to survive it."),
 N("By the end, you'll know which animal flies the farthest to escape winter, which one gets colder than ice, and how this frog comes back to life.", 1,
   "By the end, you'll know which animal flies the FARTHEST, which one gets COLDER THAN ICE, and how this frog comes BACK TO LIFE."),
 K("Okay! Grab your scarf. Let's go find them!", 1, "Okay! Grab your scarf. Let's go find them!", gap=0.8),
 # 2 three plans
 N("First, the simple answer. Animals have three main winter plans.", 2, "First, the simple answer. Animals have THREE main winter plans."),
 N("Plan one. Leave! Fly, swim or walk somewhere better. That's called migration.", 2, "Plan 1: LEAVE! Fly, swim or walk somewhere better. That's called MIGRATION."),
 N("Plan two. Sleep through it, and save energy. That's hibernation.", 2, "Plan 2: SLEEP through it, and save energy. That's HIBERNATION."),
 N("And plan three. Stay awake, and tough it out. With fur, feathers, fat, and some very clever tricks.", 2,
   "And plan 3: stay awake, and TOUGH IT OUT. With fur, feathers, fat, and some very clever tricks."),
 K("Leave, sleep, or tough it out. I'd pick sleep!", 2, "Leave, sleep, or tough it out. I'd pick SLEEP!"),
 N("Let's see who does each plan best. Starting with the champion traveller.", 2, gap=0.8),
 # 3 migration: the arctic tern
 N("Meet the Arctic tern. A small seabird that spends the northern summer near the top of the world, in places like Greenland.", 3,
   "Meet the ARCTIC TERN. A small seabird that spends the northern summer near the top of the world, in places like GREENLAND."),
 N("When winter comes, it doesn't just fly a little south. It flies all the way to Antarctica!", 3,
   "When winter comes, it doesn't just fly a little south. It flies all the way to ANTARCTICA!"),
 K("That's the other end of the planet!", 3, "That's the OTHER END of the planet!"),
 N("In twenty ten, scientists put tiny trackers on terns. Each tracker weighed just one point four grams. Lighter than a penny.", 3,
   "In 2010, scientists put tiny trackers on terns. Each tracker weighed just 1.4 GRAMS. Lighter than a penny."),
 N("The terns flew about seventy one thousand kilometers in one year. That's forty four thousand miles. There, and back again.", 3,
   "The terns flew about 71,000 KILOMETERS in one year. That's 44,000 miles. There, and back again."),
 K("Seventy one thousand?! I get tired walking to school!", 3, "71,000?! I get tired walking to SCHOOL!"),
 N("And terns can live thirty years or more. In a lifetime, that's like flying to the Moon and back. Three times!", 3,
   "And terns can live 30 years or more. In a lifetime, that's like flying to the MOON and back. THREE TIMES!"),
 K("Frequent flyer of the year!", 3, "Frequent flyer of the YEAR!", gap=0.8),
 # 4 tough it out: the tiny bird
 N("But some tiny birds don't leave at all. Like the chickadee. A bird smaller than your hand.", 4,
   "But some tiny birds don't leave at all. Like the CHICKADEE. A bird smaller than your hand."),
 N("On a freezing night, it fluffs up its feathers, to trap warm air. Like wearing a puffy jacket.", 4,
   "On a freezing night, it FLUFFS UP its feathers, to trap warm air. Like wearing a PUFFY JACKET."),
 K("A puffball bird!", 4, "A PUFFBALL bird!"),
 N("Then it shivers. All night long. Shivering turns the bird's food energy into heat.", 4, "Then it SHIVERS. All night long. Shivering turns the bird's food energy into HEAT."),
 N("It even lets its body cool down by several degrees at night, to save energy.", 4, "It even lets its body COOL DOWN by several degrees at night, to save energy."),
 N("So all day long, it eats, and eats, packing on fat. And by morning, most of that fat is burned up.", 4,
   "So all day long, it EATS and EATS, packing on fat. And by morning, most of that fat is BURNED UP."),
 K("Eat all day. Shiver all night. Every single day?!", 4, "Eat all day. Shiver all night. EVERY SINGLE DAY?!"),
 N("All winter. And its bare little feet stay close to freezing. Warm blood flowing down to the feet, heats up the cold blood coming back. So hardly any heat is lost.", 4,
   "All winter. And its bare feet stay close to FREEZING. Warm blood flowing down heats up the cold blood coming back. So hardly any heat is lost."),
 K("Built in foot warmers!", 4, "Built-in FOOT WARMERS!", gap=0.8),
 # 5 sleep: bears
 N("Now, plan two. Sleep. A bear digs a cozy den, and settles in for the winter.", 5, "Now, plan 2: SLEEP. A bear digs a cozy den, and settles in for the winter."),
 N("For months, a hibernating bear doesn't eat. Doesn't drink. And doesn't pee, or poop!", 5,
   "For MONTHS, a hibernating bear doesn't eat. Doesn't drink. And doesn't PEE, or POOP!"),
 K("Months?! I can't even last one movie!", 5, "MONTHS?! I can't even last ONE MOVIE!"),
 N("Its heart slows down, from about forty five beats a minute, to as few as eight.", 5, "Its heart slows down, from about 45 beats a minute, to as few as 8."),
 N("And it takes about one breath. Every minute.", 5, "And it takes about ONE BREATH. Every minute."),
 K("One breath a minute?! Hold on, let me try.", 5, "ONE breath a minute?! Hold on, let me try..."),
 N("But here's the surprise. A bear's body stays warm. It only cools from about thirty eight degrees Celsius, to about thirty one. That's a hundred to eighty eight Fahrenheit.", 5,
   "But here's the surprise: a bear's body stays WARM. It only cools from about 38°C to about 31°C. That's 100°F to 88°F."),
 N("And the pee it never lets out? Its body recycles it, into protein, to look after its muscles.", 5,
   "And the pee it never lets out? Its body RECYCLES it, into protein, to look after its muscles."),
 K("Recycled pee. Gross. But genius!", 5, "Recycled PEE. Gross. But GENIUS!"),
 N("By spring, a bear can lose up to about a third of its weight. But its muscles and bones stay strong.", 5,
   "By spring, a bear can lose up to about a THIRD of its weight. But its muscles and bones stay STRONG."),
 N("But the weirdest part is still coming. Because some animals get much, much colder than a bear.", 5,
   "But the WEIRDEST part is still coming. Because some animals get much, MUCH colder than a bear.", gap=0.8),
 # 6 colder than ice: arctic ground squirrel
 N("Meet the Arctic ground squirrel. In Alaska, it curls up in its burrow, and hibernates for seven or eight months.", 6,
   "Meet the ARCTIC GROUND SQUIRREL. In Alaska, it curls up in its burrow, and hibernates for 7 or 8 MONTHS."),
 N("And its body doesn't just cool a little. It drops below freezing. Down to minus two point nine degrees Celsius!", 6,
   "And its body doesn't just cool a little. It drops BELOW FREEZING. Down to −2.9°C!"),
 K("Below freezing?! Then it's a squirrel ice cube!", 6, "Below freezing?! Then it's a squirrel ICE CUBE!"),
 N("That's the weird part. It doesn't freeze. Its blood stays liquid, even below zero. Scientists call that supercooled.", 6,
   "That's the weird part. It DOESN'T freeze. Its blood stays LIQUID, even below zero. Scientists call that SUPERCOOLED."),
 N("It's the coldest body temperature ever measured in a mammal.", 6, "It's the COLDEST body temperature ever measured in a MAMMAL."),
 K("Coldest mammal ever. Respect!", 6, "Coldest mammal EVER. Respect!"),
 N("But every two or three weeks, it shivers and shakes for about half a day, until it's warm again. Then it cools right back down.", 6,
   "But every 2 or 3 weeks, it SHIVERS and shakes for about HALF A DAY, until it's warm again. Then it cools right back down."),
 K("Like an alarm clock that keeps going off, all winter!", 6, "Like an ALARM CLOCK that keeps going off, all winter!", gap=0.8),
 # 7 antifreeze fish
 N("Now, let's dive under the ice. Around Antarctica, the sea is about minus two degrees. The salt keeps it from freezing.", 7,
   "Now, let's dive UNDER THE ICE. Around Antarctica, the sea is about −2°C. The salt keeps it from freezing."),
 N("That's colder than ordinary fish blood can handle. A normal fish would freeze.", 7, "That's colder than ordinary fish blood can handle. A normal fish would FREEZE."),
 K("So how do fish live down there?", 7, "So how do fish live down THERE?"),
 N("Many Antarctic fish make their own antifreeze. Special proteins grab onto tiny ice crystals, and stop them from growing.", 7,
   "Many Antarctic fish make their own ANTIFREEZE. Special proteins grab onto tiny ice crystals, and STOP them growing."),
 K("Fish with antifreeze. Like a car!", 7, "Fish with ANTIFREEZE. Like a car!"),
 N("And one family, the icefish, is even stranger. Its blood has no red blood cells at all. So its blood isn't red. It's see through!", 7,
   "And one family, the ICEFISH, is even stranger. Its blood has NO red blood cells. So its blood isn't red. It's SEE-THROUGH!"),
 K("See through blood?! That's the weirdest thing I've ever heard!", 7, "SEE-THROUGH blood?! That's the weirdest thing I've ever heard!"),
 N("Almost. Because our frog is still waiting.", 7, "ALMOST. Because our frog is still waiting...", gap=0.8),
 # 8 the frozen frog
 N("Meet the wood frog. It lives in forests across North America, all the way up to Alaska.", 8,
   "Meet the WOOD FROG. It lives in forests across North America, all the way up to ALASKA."),
 N("In winter, it doesn't dig deep. It just tucks itself under the fallen leaves. And it freezes.", 8,
   "In winter, it doesn't dig deep. It just tucks itself under the fallen leaves. And it FREEZES."),
 K("On purpose?!", 8, "On PURPOSE?!"),
 N("On purpose. Ice spreads through its body. Its heart stops beating. It stops breathing. For months.", 8,
   "On purpose. Ice spreads through its body. Its HEART STOPS. It stops BREATHING. For MONTHS."),
 N("But first, its liver floods every cell with sugar. The sugar works like antifreeze, inside the cells.", 8,
   "But first, its LIVER floods every cell with SUGAR. The sugar works like ANTIFREEZE, inside the cells."),
 N("So the ice grows only outside the cells. Never inside, where it would do the most damage.", 8,
   "So the ice grows only OUTSIDE the cells. NEVER inside, where it would do the most damage."),
 K("A frog popsicle, with a sugar filling!", 8, "A frog POPSICLE, with a SUGAR filling!"),
 N("Then spring comes, and it thaws. First, the heart starts beating. Then the brain wakes up. Then the legs move.", 8,
   "Then spring comes, and it thaws. First, the HEART starts beating. Then the BRAIN wakes up. Then the LEGS move."),
 K("And... hop! It's alive!", 8, "And... HOP! It's ALIVE!"),
 N("Frozen for months, and back to life. Now that's a winter trick.", 8, "Frozen for MONTHS, and back to LIFE. Now THAT's a winter trick.", gap=0.8),
 # 9 recap + poll
 N("Quick recap. Some animals leave, like the Arctic tern, flying about seventy one thousand kilometers a year.", 9,
   "Quick recap. Some animals LEAVE, like the Arctic tern, flying about 71,000 km a year."),
 N("Some sleep, like bears, with just eight heartbeats a minute. And squirrels go below freezing.", 9,
   "Some SLEEP, like bears, with just 8 heartbeats a minute. And squirrels go BELOW FREEZING."),
 N("And some tough it out, with puffy feathers, fish antifreeze, and a frog that freezes solid.", 9,
   "And some TOUGH IT OUT, with puffy feathers, fish antifreeze, and a frog that FREEZES SOLID."),
 N("Now, your turn. If you were an animal, which winter plan would you pick? Fly away, like the tern? Or sleep all winter, like a bear?", 9,
   "Now, your turn: which winter plan would YOU pick? FLY AWAY like the tern? Or SLEEP all winter like a bear?"),
 K("Sleep! Wake me up in spring!", 9, "SLEEP! Wake me up in SPRING!"),
 N("Tell us in the comments. A new parallel world, every day.", 9, gap=1.8),
]
CHAPTERS = {1: 'The frozen frog', 2: 'The 3 winter plans', 3: 'Leave: the Arctic tern', 4: 'Tough it out: tiny birds',
            5: 'Sleep: bears', 6: 'Colder than ice (ground squirrel)', 7: 'Fish with antifreeze', 8: 'The frog that freezes solid',
            9: 'Recap + your pick'}
META = dict(id='long17_animals_winter', title="How Do Animals Survive the Winter? (The WEIRDEST Tricks) \U0001F300",
    description=("How do animals survive the winter? Nova and Kiko explore the three winter plans: leave (migration), sleep (hibernation) "
                 "or tough it out, from normal to the WEIRDEST.\n"
                 "The Arctic tern flies about 71,000 km (44,000 miles) a year between Greenland and Antarctica. Chickadees fluff up and "
                 "shiver all night. A hibernating bear's heart slows from about 45 to as few as 8 beats a minute, and it recycles its pee "
                 "into protein. The Arctic ground squirrel cools to -2.9°C, the coldest body ever measured in a mammal, without freezing. "
                 "Antarctic fish make antifreeze, and icefish have see-through blood. And the wood frog freezes solid for months, then "
                 "thaws heart first and hops away!\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: National Geographic, Yale Environment 360 and phys.org on Egevang et al., PNAS 2010 (Arctic tern tracking); "
                 "National Wildlife Federation and Cornell Lab All About Birds (chickadees); U.S. National Park Service (Katmai, black bear, "
                 "Arctic ground squirrel, Gates of the Arctic wood frog); PBS NOVA and PBS NewsHour (bear hibernation); Guinness World "
                 "Records, University of Alaska Fairbanks and Audubon (Arctic ground squirrel, Brian Barnes); Exploratorium, Open "
                 "University and American Museum of Natural History (Antarctic fish antifreeze, icefish); National Geographic and Audubon "
                 "(wood frog).\n\n"
                 "#animals #winter #hibernation #science #swirlverse"),
    tags=['how do animals survive winter', 'animals in winter', 'hibernation', 'how animals survive the cold', 'migration',
          'arctic tern migration', 'bear hibernation', 'arctic ground squirrel', 'wood frog frozen', 'antifreeze fish', 'icefish',
          'animal facts', 'winter science', 'science for kids', 'swirlverse'])
THINK = (4, 5)

# ===== SHOTS =====
from longkit import *
import random
from toonline import noodle_pts

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
ICEC = '#bfe8ff'; INK = '#1b1422'
SFX = []
DROPS = []

def rot(pts, cx, cy, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx)*ca - (y - cy)*sa, cy + (x - cx)*sa + (y - cy)*ca) for x, y in pts]
def tit(c, u, s, y=150, size=104, col=GOLD, d=0.3, rot_=-0.025, x=W/2): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def sub_(c, u, s, y=900, size=66, col='#ffffff', d=1.0, x=W/2): label(c, s, x, y, size, col, 0, back((u - d)/0.3, 1.5), FONT, 11)
def grad(T, top, bot, y1=1080):
    for i in range(8): T.flat(rect(-1500, -1500 + (i > 0)*(1500 + i*y1/8), 5000, (1500 + y1/8) if i == 0 else y1/8 + 2), mixc(top, bot, i/7))
    T.flat(rect(-1500, y1, 5000, 1500), bot)
def board_bg(col, gridc):
    return lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, col, gridc))
BLUE = board_bg('#1f2450', '#2c3366'); PURP = board_bg('#3a1f5a', '#4c2e72'); TEAL = board_bg('#14403f', '#1f5554'); WARM = board_bg('#5a2a1f', '#6e3a2c')
ROOM = lambda T, t: (cam(T, 960, 540, 1.0), room(T, t, fridge=False))

def flakes(T, t, n=46, sp=70, drift=40, seed=23, col='#ffffff', r0=3, r1=8):
    _r = random.Random(seed)
    for i in range(n):
        v = _r.uniform(0.7, 1.3); px = _r.uniform(0, 2100); py = _r.uniform(0, 1150)
        T.dot((px + t*drift*v) % 2100 - 90, (py + t*sp*v) % 1150 - 40, _r.uniform(r0, r1), col)
def pine(T, x, y, s):
    T.shape(rect(x - 12*s, y - 40*s, 24*s, 40*s), '#5a3a24', lw=5)
    for i in range(3): T.shape([(x - (90 - 22*i)*s, y - (36 + 66*i)*s), (x, y - (150 + 66*i)*s), (x + (90 - 22*i)*s, y - (36 + 66*i)*s)], '#2f6a5a', shadow='#ffffff', shade_dir=(-1, -1), shade_w=0.22, lw=6)
def snowy(T, t, night=False, trees=True, gy=800):
    cam(T, 960, 540, 1.0)
    if night: grad(T, '#0a1238', '#3a4f9a', gy)
    else: grad(T, '#6fb0ec', '#e6f4ff', gy)
    if night:
        for i in range(50): T.dot((i*197) % 1920, (i*113) % 560, 2 + (i % 3), '#ffffff')
    T.shape([(-300, gy + 20), (200, gy - 200), (620, gy - 20), (1000, gy - 240), (1420, gy - 40), (1800, gy - 200), (2300, gy + 20)], '#8fa6cf' if not night else '#4a5f9a', lw=7)
    if trees:
        for x, s in ((150, 1.3), (330, 0.9), (1640, 1.1), (1820, 1.4)): pine(T, x, gy + 10, s)
    T.shape(rect(-1500, gy, 5000, 900), '#eaf2fc' if not night else '#b8c8ec', lw=8)
    flakes(T, t, 30, 60, 30)
SNOW = lambda T, t: snowy(T, t)
SNOWN = lambda T, t: snowy(T, t, True)

def scarf(T, x, y, s, col, t, side=-1):
    T.shape([(x - 74*s, y - 400*s), (x + 74*s, y - 400*s), (x + 80*s, y - 344*s), (x - 80*s, y - 344*s)], col, shadow=mixc(col, '#000000', 0.25), shade_dir=(0, 1), lw=max(3, 7*s))
    w = 14*math.sin(t*5)
    T.shape([(x + side*20*s, y - 350*s), (x + side*70*s, y - 350*s), (x + side*(86*s) + w*s, y - 210*s), (x + side*(34*s) + w*s, y - 206*s)], col, lw=max(3, 7*s))
def kiko_at(T, t, x, y, s, warm=True, **kw):
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.7, sm=0.6, er=48); P.update(kw)
    draw_kiko(T, kiko_talk(t, P))
    if warm: scarf(T, x, y, s, '#ff4f7a', t, 1)
def nova_at(T, t, x, y, s, warm=True, **kw):
    P = dict(x=x, y=y, s=s, face=1, look=(0.6, -0.2), brow=0.7, sm=0.6); P.update(kw)
    draw_nova(T, nova_talk(t, P))
    if warm: scarf(T, x, y, s, '#ffd43b', t, -1)

def stamp(c, u, s, d, x=W/2, y=520, size=200, col=RED, ro=-0.12):
    if u < d: return
    k = 1 + 1.4*(1 - ease((u - d)/0.16)); c.save(); c.translate(x, y); c.rotate(ro); c.scale(k, k)
    c.select_font_face('Luckiest Guy', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); w = c.text_extents(s).x_advance + size*0.5; h = size*1.18
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(1, 1, 1, 0.94); c.fill_preserve(); c.set_source_rgba(*hexc(col)); c.set_line_width(size*0.1); c.stroke(); c.restore()
    label(c, s, x, y, size*k, col, ro, 1.0)
def zzz(c, t, x, y, size=70, col='#ffffff'):
    for k in range(3):
        ph = (t*0.6 + k/3) % 1; label(c, 'Z', x + 60*ph + 20*k, y - 140*ph, size*(0.6 + 0.6*ph), col, 0.2, 1 - ph)

# ---------------------------------------------------------------- animals (original designs)
def heart_pts(cx, cy, s, n=60):
    pts = []
    for i in range(n):
        a = 2*math.pi*i/n; x = 16*math.sin(a)**3; y = -(13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a))
        pts.append((cx + x*s/16, cy + y*s/16))
    return pts
def crystals(T, x, y, r, n=5, seed=1, k=1.0, col='#ffffff', size=1.0):
    if k <= 0: return
    for i in range(n):
        a = i*2.4 + seed; cx, cy = x + r*math.cos(a)*0.8, y + r*math.sin(a)*0.6; s = (12 + 10*((i*37 + seed) % 5)/5.0)*k*size
        for j in range(3):
            b = j*math.pi/3; T.stroke([(cx - s*math.cos(b), cy - s*math.sin(b)), (cx + s*math.cos(b), cy + s*math.sin(b))], lw=4, col=col)
FROG, FROG2, MASK, BELLY, LIVER, SUGAR = '#c98a4f', '#9a6233', '#3e2616', '#f4e3c2', '#a8324a', '#fff3a8'
def frog(T, t, x, y, s=1.0, frost=0.0, hop=0.0, xray=0.0, sugar=0.0, heart_k=0.0, beat=0.0, eye_open=1.0, legs=0.0):
    """generic cartoon wood frog, front view, sitting with feet at (x, y)"""
    yy = y - hop
    bc = mixc(FROG, '#cfe9f5', 0.5*frost); sc = mixc(FROG2, '#8fb8cf', 0.5*frost); be = mixc(BELLY, '#eef9ff', 0.5*frost)
    for sd in (-1, 1):
        T.shape(ellipse_pts(x + sd*175*s, yy - 90*s, 95*s, 85*s), bc, shadow=sc, shade_dir=(sd, 0.6), shade_w=0.35, lw=7)
        k = 1 + 0.5*legs
        T.shape([(x + sd*130*s, yy), (x + sd*200*s, yy - 22*s), (x + sd*290*k*s, yy - 10*s), (x + sd*300*k*s, yy + 6*s), (x + sd*150*s, yy + 12*s)], bc, shadow=sc, lw=6)
    T.shape(ellipse_pts(x, yy - 150*s, 200*s, 150*s), bc, shadow=sc, shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    T.shape(ellipse_pts(x, yy - 110*s, 125*s, 95*s), be, lw=5)
    for (px, py) in ((-150, -200), (150, -190), (-120, -110), (140, -95)): T.dot(x + px*s, yy + py*s, 15*s, sc)
    for sd in (-1, 1):
        T.shape([(x + sd*70*s, yy - 90*s), (x + sd*95*s, yy - 6*s), (x + sd*130*s, yy + 4*s), (x + sd*60*s, yy + 6*s), (x + sd*40*s, yy - 80*s)], bc, shadow=sc, lw=6)
    if xray > 0:
        T.shape(ellipse_pts(x, yy - 130*s, 150*s, 120*s), '#ffe9ee', lw=6, alpha=0.95*xray)
        T.shape(ellipse_pts(x - 10*s, yy - 85*s, 95*s, 42*s), LIVER, shadow='#7d1f33', lw=5, alpha=xray)
        hs = 50*s*(1 + 0.14*beat)
        T.shape(heart_pts(x + 20*s, yy - 185*s, hs), mixc('#bfe6ff', '#ff3d5a', heart_k), shadow=mixc('#7fb8dc', '#c41a3a', heart_k), lw=5, alpha=xray)
        if sugar > 0:
            for i in range(18):
                a = i*2.39996; r = (25 + 115*((i*0.6180339) % 1.0))*sugar*s
                px = x - 10*s + r*math.cos(a); py = yy - 120*s + r*math.sin(a)*0.75
                T.shape(rect(px - 11*s, py - 11*s, 22*s, 22*s), SUGAR, lw=3, alpha=min(1, sugar*1.5)*xray)
    hy = yy - 300*s
    T.shape(ellipse_pts(x, hy, 190*s, 110*s), bc, shadow=sc, shade_dir=(1, 0.5), shade_w=0.3, lw=8)
    T.stroke([(x - 120*s, hy + 30*s), (x - 60*s, hy + 55*s), (x, hy + 62*s), (x + 60*s, hy + 55*s), (x + 120*s, hy + 30*s)], lw=6, col='#1d1420')
    for sd in (-1, 1):
        ex, ey = x + sd*105*s, hy - 85*s
        T.shape([(ex + sd*45*s, ey + 25*s), (x + sd*178*s, hy - 5*s), (x + sd*168*s, hy + 28*s), (ex + sd*25*s, ey + 55*s)], MASK, lw=3)
        T.shape(ellipse_pts(ex, ey, 68*s, 64*s), bc, shadow=sc, lw=7)
        op = eye_open
        T.shape(ellipse_pts(ex, ey, 48*s, max(5, 46*op)*s), '#ffffff' if frost < 0.5 else '#e8f6ff', lw=5)
        if op > 0.3: T.dot(ex + sd*4*s, ey + 4*s, 22*s*op, '#16172a')
        else: T.stroke([(ex - 44*s, ey), (ex + 44*s, ey)], lw=5, col='#1d1420')
    if frost > 0: crystals(T, x, yy - 200*s, 190*s, 7, 3, frost, size=s*1.6)
def ice_block(T, x, y, w, h, k=1.0, melt=0.0):
    if k <= 0: return
    hh = h*(1 - 0.85*melt); ww = w*(1 - 0.2*melt)
    T.shape([(x - ww/2, y), (x - ww/2 + 10, y - hh), (x + ww/2 - 6, y - hh - 8), (x + ww/2, y)], ICEC, shadow='#8fd0f5', shade_dir=(1, 0.4), shade_w=0.25, lw=8, alpha=0.42*k)
    T.stroke([(x - ww/2 + 40, y - hh + 40), (x - ww/2 + 120, y - hh + 40)], lw=10, col='#ffffff', alpha=0.9*k)
    T.stroke([(x - ww/2 + 40, y - hh + 80), (x - ww/2 + 70, y - hh + 80)], lw=10, col='#ffffff', alpha=0.9*k)
def leaves(T, y, x0=-60, n=15, snow=1.0, seed=0):
    cols = ['#b5652b', '#d98a3a', '#8a4b22', '#c97a2e']
    for i in range(n):
        x = x0 + i*140 + 40*math.sin(i*1.7 + seed); a = 0.4*math.sin(i*2.3 + seed)
        T.shape([(x - 70*math.cos(a), y - 70*math.sin(a) + 10*(i % 3)), (x, y - 26 + 10*(i % 3)), (x + 70*math.cos(a), y + 70*math.sin(a) + 10*(i % 3)), (x, y + 26 + 10*(i % 3))],
                mixc(cols[i % 4], '#e8f4ff', 0.35*snow), lw=5)

def tern(T, t, x, y, s=1.0, face=1, flap=1.0, tracker=False):
    """an original cartoon Arctic tern: white body, black cap, red beak and legs, forked tail"""
    f = face; w = math.sin(t*9)*flap
    P = lambda pts: [(x + f*a*s, y + b*s) for a, b in pts]
    T.shape(P([(-60, -10), (-230, -40), (-170, 0), (-240, 30), (-60, 20)]), '#f2f6fa', lw=6)
    T.shape(P([(-20, -10), (-120, -150 - 120*w), (40, -150 - 150*w), (60, -20)]), '#c8d4e2', shadow='#a8b4c8', shade_dir=(0, -1), lw=6)
    T.shape(P(ellipse_pts(0, 0, 120, 48, 30)), '#ffffff', shadow='#d6dfea', shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.shape(P(ellipse_pts(110, -30, 52, 44, 22)), '#ffffff', lw=6)
    T.shape(P([(70, -50), (140, -76), (166, -40), (120, -30), (70, -30)]), '#1b1422', lw=4)
    T.shape(P([(158, -32), (250, -20), (158, -12)]), '#ff3b3b', lw=5); T.dot(x + f*132*s, y - 40*s, 7*s, '#ffffff')
    T.shape(P([(30, -20), (130, -130 + 140*w), (190, -110 + 140*w), (80, -10)]), '#dfe7f0', shadow='#b8c4d4', shade_dir=(0, 1), lw=6)
    for lx in (-10, 20): T.stroke(P([(lx, 40), (lx - 10, 80)]), lw=max(3, 6*s), col='#ff3b3b')
    if tracker: T.shape(P(rect(-30, 60, 40, 22)), '#3a3f5a', lw=4); T.dot(x + f*(-10)*s, y + 71*s, 5*s, MINT)
def chickadee(T, t, x, y, s=1.0, face=1, puff=0.0, shiver=0.0, eye=1.0):
    """an original cartoon chickadee-style bird: black cap and bib, white cheeks, grey back, buff belly"""
    x += 5*s*shiver*math.sin(t*45); f = face; r = 1 + 0.35*puff
    P = lambda pts: [(x + f*a*s, y + b*s) for a, b in pts]
    T.shape(P([(-90, -10), (-230, 10), (-220, 50), (-80, 30)]), '#7a8494', lw=6)
    body = [(130*r*math.cos(a)*(1.05 if i % 2 and puff > 0.2 else 1.0), -110 + 110*r*math.sin(a)*(1.05 if i % 2 and puff > 0.2 else 1.0)) for i, a in enumerate([j*2*math.pi/44 for j in range(44)])]
    T.shape(P(body), '#f2e2c8', shadow='#d8bfa0', shade_dir=(0, 1), shade_w=0.3, lw=7)
    T.shape(P([(-120*r, -120), (-20, -200*r + 40), (40, -120), (-20, -40), (-110*r, -60)]), '#8a94a4', shadow='#6a7484', lw=6)
    hy = -230 - 20*puff
    T.shape(P(ellipse_pts(50, hy, 95, 88, 30)), '#ffffff', lw=7)
    T.shape(P([(-40, hy - 10), (-20, hy - 80), (60, hy - 92), (140, hy - 50), (140, hy - 20), (50, hy - 30)]), '#1b1422', lw=4)
    T.shape(P([(40, hy + 40), (130, hy + 30), (100, hy + 90), (50, hy + 80)]), '#1b1422', lw=4)
    T.shape(P([(138, hy - 20), (185, hy - 8), (138, hy + 6)]), '#2a2a2a', lw=4)
    if eye > 0.3: T.dot(x + f*95*s, y + (hy - 10)*s, 13*s, '#1b1422'); T.dot(x + f*99*s, y + (hy - 15)*s, 4*s, '#ffffff')
    else: T.stroke(P([(80, hy - 10), (112, hy - 10)]), lw=max(3, 6*s))
    for lx in (-30, 30): T.stroke(P([(lx, -5), (lx, 30), (lx + 20, 40)]), lw=max(3, 6*s), col='#4a4a5a')
def bear(T, t, x, y, s, o=0.0, look=(0, 0), brow=0.3, sm=0.5, blink=False, rot_=0.0, arms='rest', er=34, slim=0.0, C='#8a5a3a', CS='#6a4028', B='#c49a72'):
    """original toon brown bear, sitting, feet at y"""
    cr, sr = math.cos(rot_), math.sin(rot_); br = 1 + 0.02*math.sin(t*(0.4 if blink else 2.4) + x); wk = 1 - 0.28*slim
    def Q(pts): return [(x + s*(a*wk*cr - b*br*sr), y + s*(a*wk*sr + b*br*cr)) for a, b in pts]
    def Qh(pts): return [(x + s*(a*cr - b*sr), y + s*(a*sr + b*cr)) for a, b in pts]
    L = dict(lw=9)
    for sg in (-1, 1):
        T.shape(Qh(ellipse_pts(sg*158, -905, 64, 64, 26)), C, shadow=CS, **L); T.shape(Qh(ellipse_pts(sg*156, -897, 32, 32, 18)), B, lw=6)
    body = [(300*(1.035 if i % 2 else 0.985)*math.cos(a), -335 + 335*(1.035 if i % 2 else 0.985)*math.sin(a)) for i, a in enumerate([j*2*math.pi/72 for j in range(72)])]
    T.shape(Q(body), C, shadow=CS, shade_dir=(1, 0.3), shade_w=0.16, **L)
    T.shape(Q(ellipse_pts(0, -290, 185, 215, 36)), B, line=False, amp=0)
    for sg in (-1, 1):
        T.shape(Q(ellipse_pts(sg*205, -52, 128, 78, 32)), C, shadow=CS, shade_dir=(0, 1), **L); T.shape(Q(ellipse_pts(sg*210, -40, 56, 34, 20)), '#5a3a28', lw=6)
    ends = dict(rest=((-265, -250), (265, -250)), up=((-330, -800), (330, -800)), cover=((-70, -330), (70, -330)), shrug=((-390, -430), (390, -430)))[arms]
    for sg, e in zip((-1, 1), ends):
        T.shape(Q(noodle_pts((sg*215, -510), e, (40 if arms != 'cover' else -95)*sg*-1, 135, 118)), C, shadow=CS, shade_dir=(0, 1), shade_w=0.2, **L)
    hd = [(222*(1.03 if i % 2 else 0.99)*math.cos(a), -760 + 188*(1.03 if i % 2 else 0.99)*math.sin(a)) for i, a in enumerate([j*2*math.pi/60 for j in range(60)])]
    T.shape(Qh(hd), C, shadow=CS, shade_dir=(1, 0.3), shade_w=0.16, **L)
    T.shape(Qh(ellipse_pts(0, -690, 112, 84, 32)), B, lw=7)
    T.shape(Qh([(-42, -748), (42, -748), (30, -712), (0, -698), (-30, -712)]), '#1b1422', lw=6)
    if o < 0.07: T.stroke(Qh([(-46, -672 - 12*sm), (0, -672 + 12*sm), (46, -672 - 12*sm)]), lw=8)
    else: T.shape(Qh(ellipse_pts(0, -655 + 14*o, 34, 12 + 34*o, 22)), '#5a1630', lw=7)
    for sg in (-1, 1):
        ex, ey = sg*88, -800
        if blink: T.stroke(Qh([(ex - er, ey), (ex - er*0.3, ey + 10), (ex + er*0.3, ey + 10), (ex + er, ey)]), lw=8)
        else:
            T.shape(Qh(ellipse_pts(ex, ey, er, er*1.12, 24)), '#ffffff', lw=7)
            X, Y = Qh([(ex + look[0]*er*0.45, ey + look[1]*er*0.45)])[0]; T.dot(X, Y, er*0.5*s, '#1b1422')
        T.stroke(Qh([(sg*128, -862 + brow*-10), (sg*56, -866 - 8*abs(brow))]), lw=11)
def squirrel(T, t, x, y, s=1.0, face=1, curl=0.0, frost=0.0, shiver=0.0, eye=1.0):
    """an original cartoon ground squirrel; curl=1 -> curled up ball, asleep"""
    x += 6*s*shiver*math.sin(t*40); f = face
    col = mixc('#c8955a', '#b8dcf0', 0.6*frost); sh = mixc('#9a6a3a', '#7aa8cc', 0.6*frost); bel = mixc('#f2dcb8', '#eaf6ff', 0.6*frost)
    P = lambda pts: [(x + f*a*s, y + b*s) for a, b in pts]
    if curl > 0.5:
        T.shape(P(ellipse_pts(0, -120, 170, 120, 40)), col, shadow=sh, shade_dir=(1, 0.4), shade_w=0.25, lw=8)
        T.shape(P(noodle_pts((-140, -100), (60, -250), -0.6, 70, 40)), mixc('#b07a44', '#a8cce4', 0.6*frost), shadow=sh, lw=7)
        T.shape(P(ellipse_pts(90, -110, 80, 70, 24)), col, shadow=sh, lw=7)
        T.shape(P(ellipse_pts(60, -170, 22, 26, 14)), col, lw=5)
        T.stroke(P([(100, -120), (130, -112)]), lw=max(3, 6*s)); T.dot(x + f*160*s, y - 96*s, 8*s, '#3a2a2a')
        if frost > 0: crystals(T, x, y - 140*s, 150*s, 6, 2, frost, size=s*1.4)
        return
    T.shape(P(noodle_pts((-70, -60), (-180, -330), -0.5, 70, 50)), mixc('#b07a44', '#a8cce4', 0.6*frost), shadow=sh, lw=7)
    T.shape(P(ellipse_pts(0, -150, 110, 150, 36)), col, shadow=sh, shade_dir=(1, 0.4), shade_w=0.25, lw=8)
    T.shape(P(ellipse_pts(15, -130, 65, 105, 26)), bel, lw=5)
    T.shape(P(ellipse_pts(30, -330, 90, 80, 30)), col, shadow=sh, lw=8)
    for ex in (-20, 60): T.shape(P(ellipse_pts(ex, -400, 22, 26, 14)), col, lw=5)
    for ex in (0, 60):
        if eye > 0.3: T.dot(x + f*ex*s, y - 340*s, 13*s, '#1b1422'); T.dot(x + f*(ex + 4)*s, y - 345*s, 4*s, '#ffffff')
        else: T.stroke(P([(ex - 14, -340), (ex + 14, -340)]), lw=max(3, 6*s))
    T.dot(x + f*112*s, y - 308*s, 10*s, '#3a2a2a')
    for ax in (-20, 50): T.shape(P(ellipse_pts(ax, -200, 18, 34, 12)), col, lw=5)
    for lx in (-50, 50): T.shape(P(ellipse_pts(lx, -8, 40, 18, 14)), col, lw=5)
def fish(T, t, x, y, s=1.0, face=1, col='#8fb4cc', ice=False, clear=False, frozen=False):
    f = face; sw = 0 if frozen else 10*math.sin(t*6)
    P = lambda pts: [(x + f*a*s, y + b*s + (sw*s if a < -80 else 0)) for a, b in pts]
    bc = '#e8f6ff' if clear else col
    T.shape(P([(-130, 0), (-230, -70), (-210, 0), (-230, 70)]), bc, lw=6, alpha=0.9 if clear else 1.0)
    T.shape(P(ellipse_pts(0, 0, 160, 70, 36)), bc, shadow=mixc(bc, '#000000', 0.2), shade_dir=(0, 1), shade_w=0.3, lw=7, alpha=0.85 if clear else 1.0)
    if clear:
        T.stroke(P([(-120, 0), (-40, -10), (40, 0), (110, -10)]), lw=6, col='#ffffff'); T.stroke(P([(-60, 20), (20, 26), (80, 16)]), lw=5, col='#ffffff')
        T.shape(P(ellipse_pts(60, 10, 26, 18, 14)), '#ffe0e8', lw=4)
    T.shape(P([(-20, -60), (40, -110), (70, -60)]), bc, lw=6)
    T.dot(x + f*100*s, y - 16*s, 14*s, '#ffffff'); T.dot(x + f*104*s, y - 16*s, 8*s, '#1b1422')
    if frozen: T.stroke(P([(90, -28), (118, -4)]), lw=5); T.stroke(P([(118, -28), (90, -4)]), lw=5)
    if ice: crystals(T, x, y, 120*s, 6, 4, 1.0, size=s*1.5)
def globe(T, t, x, y, r):
    T.shape(ellipse_pts(x, y, r, r, 60), '#3a8fd8', shadow='#2a6fb0', shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    T.shape([(x - 0.55*r, y - 0.45*r), (x - 0.2*r, y - 0.7*r), (x + 0.1*r, y - 0.5*r), (x - 0.05*r, y - 0.1*r), (x - 0.35*r, y + 0.05*r)], '#5ac85a', lw=5)
    T.shape([(x + 0.15*r, y - 0.05*r), (x + 0.55*r, y - 0.2*r), (x + 0.6*r, y + 0.3*r), (x + 0.3*r, y + 0.5*r), (x + 0.1*r, y + 0.25*r)], '#5ac85a', lw=5)
    T.shape(ellipse_pts(x, y - 0.93*r, 0.38*r, 0.1*r, 24), '#ffffff', lw=5)
    T.shape([(x - 0.3*r, y - 0.82*r), (x - 0.1*r, y - 0.9*r), (x - 0.02*r, y - 0.7*r), (x - 0.22*r, y - 0.66*r)], '#ffffff', lw=5)
    T.shape(ellipse_pts(x, y + 0.92*r, 0.5*r, 0.12*r, 24), '#ffffff', lw=5)
def tern_path(x, y, r, k):
    pts = []
    for i in range(41):
        q = i/40*k; pts.append((x - 0.18*r + 0.35*r*math.sin(q*math.pi*2.2), y - 0.75*r + 1.55*r*q))
    return pts
def thermo(T, c, x, y, h, val, lo=-10, hi=40, txt=None, col=RED):
    """vertical thermometer, bottom bulb at (x, y), scale lo..hi C, zero line marked"""
    T.shape(rect(x - 34, y - h, 68, h), '#ffffff', lw=8); T.shape(ellipse_pts(x, y + 20, 56, 56, 30), col, lw=8)
    f = clamp((val - lo)/(hi - lo)); T.flat(rect(x - 18, y - f*h, 36, f*h + 20), col)
    z = y - (0 - lo)/(hi - lo)*h
    if lo < 0 < hi: T.stroke([(x - 70, z), (x + 70, z)], lw=6, col=SKYB); label(c, '0°', x - 120, z, 50, SKYB, 0, 1.0)
    if txt: label(c, txt, x + 190, y - f*h, 74, col, 0, 1.0)
def ecg(T, c, x0, y0, w, bpm, t, col=MINT, flat=False):
    T.shape(rect(x0 - 20, y0 - 160, w + 40, 320), '#0f1a24', lw=8)
    per = 60.0/max(bpm, 1)
    pts = []
    for i in range(121):
        xx = x0 + w*i/120; tt = t - (120 - i)/120*4.0
        ph = (tt % per)/per if not flat else 0.5
        yy = y0 - (110 if 0.0 < ph < 0.04 else (-40 if 0.04 <= ph < 0.07 else 0))
        pts.append((xx, yy))
    T.stroke(pts, lw=7, col=col)
def bar(T, c, x, y, w, k, colA=MINT, colB=RED, txt=None):
    T.shape(rect(x - w/2 - 8, y - 38, w + 16, 76), INK, lw=0); T.flat(rect(x - w/2, y - 30, w, 60), '#3a2e63')
    T.flat(rect(x - w/2, y - 30, w*clamp(k), 60), mixc(colB, colA, clamp(k)))
    if txt: label(c, txt, x, y - 80, 46, '#ffffff', 0, 1.0, FONT, 8)
def den(T, t, x=960, y=900):
    """snowy hill cut open: a den with a sleeping bear"""
    cam(T, 960, 540, 1.0); grad(T, '#1a2a5a', '#6a8ac8', 500); flakes(T, t, 30, 50, 20)
    T.shape([(-200, 560), (500, 300), (960, 260), (1500, 320), (2200, 560), (2200, 1300), (-200, 1300)], '#7a5a3a', lw=8)
    T.shape([(-200, 560), (500, 300), (960, 260), (1500, 320), (2200, 560), (2200, 600), (1500, 380), (960, 330), (500, 360), (-200, 620)], '#f2f8ff', lw=6)
    T.shape(ellipse_pts(x, y - 210, 470, 290, 50), '#3a2818', lw=8)
    T.flat(ellipse_pts(x, y - 20, 420, 70, 30), '#a8884a')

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
    """title + up to 3 boxes revealed one by one: items = (label, col, draw(T, t, x, y))"""
    def f(T, t, t0):
        u = t - t0; c = T.c; (bgf or BLUE)(T, t)
        n = len(items)
        for i, (nm, col, dr) in enumerate(items):
            x = W/2 + (i - (n - 1)/2)*600; k = back((u - 0.5 - i*step)/0.35, 1.4)
            if k <= 0.02:
                T.shape(rect(x - 270, 250, 540, 520), '#2a1f4a', lw=9); label(c, '?', x, 510, 240, '#6a4a9a', 0.05*math.sin(t*3 + i), 1.0); continue
            T.shape(rect(x - 270*k, 510 - 260*k, 540*k, 520*k), '#141a52', lw=9)
            if k > 0.9: dr(T, t, x, 520)
            label(c, nm, x, 850, 60 if len(nm) > 14 else 72, col, -0.02, k)
        tit(c, u, title, 140, 96 if len(title) < 24 else 76, tcol, 0.1)
    return f

# ---------------------------------------------------------------- 1 cold open
def frog_scene(T, t, u, frost=1.0, kx=1450, kiko=True, **kw):
    SNOW(T, t)
    ice_block(T, 760, 900, 640, 560, 1.0); frog(T, t, 760, 860, 0.95, frost=frost, eye_open=0.1, **kw)
    if kiko: kiko_at(T, t, kx, 1000, 1.0, face=-1, brow=1.0, sm=-0.6, o=0.5, er=50, look=(-0.8, 0.3), armF=((-250, -150), 20))
def sh_o1(T, t, t0):
    u = t - t0; c = T.c; frog_scene(T, t, u)
    label(c, 'FROZEN SOLID!', 760, 150, 130, SKYB, -0.03, 1.0)
def sh_o2(T, t, t0):
    u = t - t0; c = T.c; SNOW(T, t)
    ice_block(T, 560, 960, 640, 600, 1.0); frog(T, t, 560, 920, 1.0, frost=1.0, eye_open=0.1, xray=1.0, heart_k=0.0)
    ecg(T, c, 1080, 440, 640, 60, t, RED, flat=True)
    label(c, 'HEART: STOPPED', 1400, 200, 80, RED, -0.02, back((u - 0.4)/0.3, 1.6))
    if u > 2.4: label(c, 'BREATHING: NONE', 1400, 700, 72, SKYB, -0.02, back((u - 2.4)/0.3, 1.6))
    if u > 4.0: stamp(c, u, 'SPRING: HOP!', 4.0, 1400, 880, 80, MINT, -0.06)
sh_o3 = kclose(SNOW, 'NO WAY!', PINK, lambda T, t, u: (ice_block(T, 470, 760, 360, 320), frog(T, t, 470, 740, 0.55, frost=1.0, eye_open=0.1)),
               brow=1.0, sm=-0.7, o=0.8, er=54, look=(-0.7, 0.2), armF=((-60, -270), 10), armB=((60, -270), -10))
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; SNOWN(T, t)
    for i, (x, dr) in enumerate(((380, lambda: tern(T, t, 380, 480, 1.0)), (960, lambda: bear(T, t, 960, 760, 0.55, blink=True, sm=0.4)), (1540, lambda: fish(T, t, 1540, 500, 1.2, -1, clear=True)))):
        k = back((u - 0.8 - i*0.8)/0.35, 1.4)
        if k > 0.5: dr()
    tit(c, u, 'WEIRD WINTER TRICKS', 150, 110, GOLD, 0.2); label(c, 'BRRR!', 960, 860, 120, SKYB, 0.03, back((u - 3.4)/0.3, 1.6))
sh_o5 = card3("BY THE END, YOU'LL KNOW...", [('FARTHEST FLYER', SKYB, lambda T, t, x, y: (globe(T, t, x, y, 180), tern(T, t, x + 60, y - 40 + 300*((t*0.2) % 1) - 150, 0.45))),
              ('COLDER THAN ICE', MINT, lambda T, t, x, y: thermo(T, T.c, x, y + 160, 330, -2.9, -10, 40, None, SKYB)),
              ('BACK TO LIFE', PINK, lambda T, t, x, y: frog(T, t, x, y + 170, 0.6, hop=abs(math.sin(t*4))*90))], 1.4, SNOWN)
sh_o6 = kclose(SNOW, "LET'S GO!", GOLD, None, sm=1.0, brow=0.9, look=(-0.5, -0.2), armF=((-190, -240), 10))

# ---------------------------------------------------------------- 2 three plans
def plan_icons():
    return [('1. LEAVE', SKYB, lambda T, t, x, y: tern(T, t, x, y, 0.95)), ('2. SLEEP', LILAC, lambda T, t, x, y: (bear(T, t, x, y + 230, 0.42, blink=True, sm=0.5), zzz(T.c, t, x + 120, y - 120, 60))),
            ('3. TOUGH IT OUT', ORNG, lambda T, t, x, y: chickadee(T, t, x, y + 140, 0.9, puff=1.0, shiver=1.0))]
sh_p1 = card3('3 WINTER PLANS', plan_icons(), 1.2)
def plan_big(i, word, col, draw):
    def f(T, t, t0):
        u = t - t0; c = T.c; draw(T, t, u)
        label(c, ['PLAN 1', 'PLAN 2', 'PLAN 3'][i], 300, 140, 90, '#ffffff', -0.04, back((u - 0.2)/0.3, 1.6), FONT, 10)
        label(c, word, 960, 840, 130, col, -0.02, back((u - 1.6)/0.3, 1.6))
    return f
def _p2(T, t, u):
    cam(T, 960, 540, 1.0); grad(T, '#4f9fe8', '#dff2ff', 1080)
    for i in range(3): tern(T, t + i*0.3, 300 + ((u*260 + i*400) % 1700), 420 + 120*i, 0.8)
    T.stroke([(200, 760), (1700, 640)], lw=16, col=GOLD); T.shape([(1700, 640), (1620, 600), (1640, 700)], GOLD, lw=6)
    label(T.c, 'WARMER!', 1640, 560, 70, ORNG, 0.03, 1.0)
sh_p2 = plan_big(0, 'MIGRATION', SKYB, _p2)
def _p3(T, t, u): den(T, t); bear(T, t, 960, 880, 0.62, blink=True, sm=0.5, arms='cover'); zzz(T.c, t, 1200, 380, 80)
sh_p3 = plan_big(1, 'HIBERNATION', LILAC, _p3)
def _p4(T, t, u):
    SNOW(T, t); T.shape(rect(-100, 560, 2200, 40), '#6a4a30', lw=7)
    chickadee(T, t, 760, 560, 1.3, puff=1.0, shiver=1.0)
    for k, (nm, cl) in enumerate((('FUR', ORNG), ('FEATHERS', SKYB), ('FAT', GOLD), ('TRICKS', PINK))):
        label(T.c, nm, 1350 + (k % 2)*300, 260 + (k//2)*170, 74, cl, 0.04*(-1)**k, back((u - 2.0 - k*0.6)/0.3, 1.6))
sh_p4 = plan_big(2, 'TOUGH IT OUT', ORNG, _p4)
sh_p5 = kiko_r(lambda T, t, u: zzz(T.c, t, 1500, 380, 80, LILAC), "I'D PICK SLEEP!", LILAC, sm=0.9, brow=0.5, lid=0.5, look=(0.4, -0.3))
def _trophy(T, t, u):
    T.shape([(1440, 260), (1640, 260), (1610, 400), (1470, 400)], GOLD, shadow='#d8a820', lw=7); T.shape(rect(1520, 400, 40, 60), GOLD, lw=6); T.shape(rect(1480, 460, 120, 30), '#8a5a3a', lw=6)
sh_p6 = nova_r(_trophy, 'CHAMPION TRAVELLER', GOLD, sm=0.9, brow=0.9)

# ---------------------------------------------------------------- 3 the arctic tern
def arctic_sea(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#7fc4ff', '#e8f6ff', 700)
    T.shape([(-200, 640), (300, 520), (600, 600), (900, 500), (1200, 620), (2200, 640), (2200, 700), (-200, 700)], '#ffffff', lw=7)
    T.shape(rect(-200, 700, 2400, 600), '#2a6ab0', lw=8)
    for k in range(5): T.shape([(200 + k*380, 760 + 30*(k % 2)), (300 + k*380, 740 + 30*(k % 2)), (360 + k*380, 790 + 30*(k % 2)), (180 + k*380, 800 + 30*(k % 2))], '#f2f8ff', lw=5)
def sh_t1(T, t, t0):
    u = t - t0; c = T.c; arctic_sea(T, t); tern(T, t, 400 + 60*u, 380 + 30*math.sin(t*1.5), 1.3)
    tit(c, u, 'THE ARCTIC TERN', 150, 120, GOLD, 0.3); label(c, 'GREENLAND', 1500, 520, 80, '#3a3f8f', -0.03, back((u - 3.5)/0.3, 1.6), FONT, 8)
def tern_globe(T, t, u, k, txt=None):
    c = T.c; BLUE(T, t); globe(T, t, 960, 560, 380)
    pts = tern_path(960, 560, 380, k); T.stroke(pts, lw=10, col=GOLD)
    tern(T, t, pts[-1][0] + 40, pts[-1][1] - 30, 0.45, face=1)
    label(c, 'GREENLAND', 1520, 200, 64, '#ffffff', 0, 1.0); label(c, 'ANTARCTICA', 1520, 940, 64, '#ffffff', 0, 1.0)
def sh_t2(T, t, t0):
    u = t - t0; tern_globe(T, t, u, ease(u/4.5))
    if u > 4.2: stamp(T.c, u, 'TOP TO BOTTOM!', 4.2, 420, 540, 76, GOLD, -0.06)
sh_t3 = kiko_r(lambda T, t, u: (globe(T, t, 1500, 380, 150), T.stroke([(1500, 230), (1500, 530)], lw=8, col=GOLD)), 'OTHER END!', SKYB, brow=1.0, sm=-0.4, o=0.6, er=52, look=(0.6, -0.4))
def sh_t4(T, t, t0):
    u = t - t0; c = T.c; arctic_sea(T, t); tern(T, t, 620, 430, 1.6, flap=0.3, tracker=True)
    T.stroke([(620 - 10*1.6, 560), (900, 740)], lw=8, col=GOLD)
    T.shape(ellipse_pts(1400, 500, 170, 170, 40), '#d88a4a', shadow='#b86a2a', shade_dir=(1, 0.3), lw=8); label(c, '1¢', 1400, 500, 110, '#8a4a1a', 0, 1.0)
    label(c, 'TRACKER: 1.4 g', 900, 840, 96, GOLD, -0.02, back((u - 1.6)/0.3, 1.6))
    if u > 3.6: label(c, 'PENNY: 2.5 g', 1400, 250, 72, '#ffffff', 0, back((u - 3.6)/0.3, 1.6), FONT, 8)
    tit(c, u, '2010', 120, 100, '#ffffff', 0.2)
def sh_t5(T, t, t0):
    u = t - t0; c = T.c; tern_globe(T, t, u, 1.0)
    n = int(71000*ease(u/4.0)); T.shape(rect(80, 380, 560, 240), INK, lw=8)
    label(c, f'{n:,} km', 360, 470, 96 if n < 10000 else 84, GOLD, 0, 1.0); label(c, 'IN 1 YEAR', 360, 570, 56, '#ffffff', 0, 1.0)
    if u > 4.6: label(c, '= 44,000 MILES', 360, 760, 70, SKYB, -0.02, back((u - 4.6)/0.3, 1.6))
def sh_t6(T, t, t0):
    u = t - t0; c = T.c; SNOW(T, t)
    T.shape(rect(1450, 420, 360, 380), '#e8a05a', lw=8); T.shape([(1430, 430), (1630, 300), (1830, 430)], '#c04a3a', lw=8); label(c, 'SCHOOL', 1630, 500, 54, '#ffffff', 0, 1.0, FONT, 6)
    kiko_at(T, t, 700 + 30*math.sin(t*3), 1000 + 6*abs(math.sin(t*6)), 1.0, face=1, brow=-0.6, sm=-0.5, lid=0.4, look=(0.7, 0.2), sweat=True)
    label(c, 'I GET TIRED!', 700, 220, 104, PINK, -0.03, back((u - 0.4)/0.3, 1.6)); label(c, '71,000 km?!', 1100, 860, 80, GOLD, 0.02, back((u - 1.6)/0.3, 1.6))
def sh_t7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#060a24', '#1a2a6a')
    for i in range(60): T.dot((i*197) % 1920, (i*113) % 1080, 2 + (i % 3), '#ffffff')
    globe(T, t, 300, 560, 150); T.shape(ellipse_pts(1640, 520, 90, 90, 30), '#e8e8f0', shadow='#b8b8c8', shade_dir=(1, 0.3), lw=7)
    for k in range(3):
        kk = clamp((u - 1.2 - k*1.2)/1.0)
        if kk > 0:
            pts = [(300 + 1340*(1 - abs(1 - 2*q)), 560 - (110 + 70*k)*math.sin(2*math.pi*q)) for q in [i/60*kk for i in range(61)]]
            T.stroke(pts, lw=7, col=[GOLD, PINK, MINT][k])
            label(c, f'{k + 1}x', 960, 300 - 90*k if k else 330, 80, [GOLD, PINK, MINT][k], 0, back((u - 1.2 - k*1.2)/0.3, 1.6))
    tit(c, u, '30+ YEARS = MOON AND BACK x3', 120, 80, GOLD, 0.2)
def _medal(T, t, u):
    T.stroke([(1480, 200), (1540, 330)], lw=14, col=RED); T.stroke([(1600, 200), (1540, 330)], lw=14, col=SKYB)
    T.shape(ellipse_pts(1540, 390, 70, 70, 30), GOLD, shadow='#d8a820', lw=7); tern(T, t, 1540, 390, 0.22, flap=0.0)
sh_t8 = kiko_r(_medal, 'FREQUENT FLYER!', GOLD, sm=1.0, brow=0.9, look=(0.5, -0.4), armF=((-60, -260), 10))

# ---------------------------------------------------------------- 4 tiny birds tough it out
def branch_bg(T, t, night=False):
    snowy(T, t, night, trees=True)
    T.shape([(-100, 600), (1300, 560), (1320, 590), (-100, 640)], '#6a4a30', lw=8); T.shape([(-100, 588), (1300, 548), (1310, 562), (-100, 600)], '#ffffff', lw=0, line=False)
def sh_c1(T, t, t0):
    u = t - t0; c = T.c; branch_bg(T, t); chickadee(T, t, 700, 570, 1.1)
    T.shape([(1240, 900), (1240, 560), (1300, 380), (1360, 380), (1360, 520), (1420, 340), (1480, 340), (1480, 520), (1560, 400), (1620, 420), (1600, 900)], '#ffcfa8', lw=7, alpha=0.9)
    tit(c, u, 'THE CHICKADEE', 150, 116, GOLD, 0.3); label(c, 'SMALLER THAN YOUR HAND', 960, 860, 70, '#3a3f8f', 0, back((u - 3.0)/0.3, 1.6), FONT, 8)
def sh_c2(T, t, t0):
    u = t - t0; c = T.c; branch_bg(T, t, True); pf = ease((u - 0.8)/1.2); chickadee(T, t, 700, 570, 1.3, puff=pf)
    for k in range(10):
        a = k*0.63; r = 230 + 20*math.sin(t*3 + k)
        if pf > 0.5: T.dot(700 + r*math.cos(a), 420 + r*0.8*math.sin(a), 12, '#ffd4a0')
    label(c, 'TRAPS WARM AIR', 1400, 300, 80, ORNG, -0.02, back((u - 2.0)/0.3, 1.6))
    if u > 3.8: label(c, '= PUFFY JACKET', 1400, 460, 80, SKYB, -0.02, back((u - 3.8)/0.3, 1.6))
sh_c3 = kiko_r(lambda T, t, u: chickadee(T, t, 1520, 520, 0.7, puff=1.0), 'PUFFBALL!', ORNG, sm=1.0, brow=0.9, look=(0.6, -0.2))
def sh_c4(T, t, t0):
    u = t - t0; c = T.c; branch_bg(T, t, True); chickadee(T, t, 700, 570, 1.3, puff=1.0, shiver=1.0)
    for k in range(4):
        ph = (t*0.8 + k/4) % 1; T.stroke([(560 + 90*k + 20*math.sin(t*4 + k), 300 - 120*ph), (580 + 90*k, 240 - 120*ph)], lw=10, col=ORNG, alpha=1 - ph)
    bar(T, c, 1400, 600, 520, ease(u/3.0), ORNG, SKYB, 'FOOD ENERGY -> HEAT')
    label(c, 'SHIVER ALL NIGHT', 1400, 250, 86, ORNG, -0.02, back((u - 0.4)/0.3, 1.6))
def sh_c5(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); chickadee(T, t, 600, 760, 1.2, puff=1.0, eye=0.0)
    T.shape(ellipse_pts(260, 220, 80, 80, 30), '#fff6c8', lw=6); T.shape(ellipse_pts(300, 200, 70, 70, 30), '#3a1f5a', lw=0, line=False)
    thermo(T, c, 1300, 860, 560, 41 - 7*ease((u - 1.0)/2.0), 0, 45, None, ORNG)
    label(c, 'COOLS DOWN', 1600, 300, 76, SKYB, -0.02, back((u - 1.6)/0.3, 1.6)); label(c, 'SAVES ENERGY', 1600, 420, 66, MINT, -0.02, back((u - 3.0)/0.3, 1.6))
def sh_c6(T, t, t0):
    u = t - t0; c = T.c; day = u < 3.8
    if day: snowy(T, t)
    else: snowy(T, t, True)
    chickadee(T, t, 600, 760, 1.2, puff=0.3 if day else 1.0, shiver=0.0 if day else 1.0)
    if day:
        for k in range(6): T.shape(ellipse_pts(900 + k*60 - 200*clamp(u - k*0.4), 760, 16, 10, 12), '#3a3a3a', lw=3)
        T.shape(ellipse_pts(1700, 180, 90, 90, 30), '#ffd43b', lw=6)
    bar(T, c, 1400, 500, 520, ease(u/3.4) if day else 1 - ease((u - 3.8)/2.4), GOLD, RED, 'FAT')
    label(c, 'DAY: EAT, EAT, EAT' if day else 'NIGHT: BURN IT UP', 1400, 300, 74, GOLD if day else SKYB, -0.02, 1.0)
sh_c7 = kiko_r(None, 'EVERY DAY?!', PINK, brow=1.0, sm=-0.5, er=52, o=0.6, look=(0.3, -0.5))
def sh_c8(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.shape(ellipse_pts(960, 260, 260, 160, 40), '#f2e2c8', lw=8); label(c, 'WARM BODY', 960, 260, 64, ORNG, 0, 1.0)
    T.stroke([(900, 420), (900, 820)], lw=26, col=RED); T.stroke([(1020, 820), (1020, 420)], lw=26, col=SKYB if u < 2.5 else '#b88aff')
    for k in range(5):
        ph = (t*0.7 + k/5) % 1
        T.dot(900, 420 + 400*ph, 12, '#ffd0d0'); T.dot(1020, 820 - 400*ph, 12, '#d0e8ff')
        if u > 2.5: T.stroke([(912, 480 + k*70), (1008, 490 + k*70)], lw=6, col=ORNG, alpha=0.7)
    for k in (-1, 0, 1): T.stroke([(960, 840), (960 + k*140, 940)], lw=16, col='#4a4a5a')
    label(c, 'FEET: NEAR 0°', 1500, 860, 72, SKYB, 0, back((u - 1.0)/0.3, 1.6))
    if u > 2.5: label(c, 'HEAT SWAP!', 1450, 560, 96, ORNG, -0.03, back((u - 2.5)/0.3, 1.6))
def _socks(T, t, u):
    for k, x in enumerate((1440, 1600)): T.shape([(x, 260), (x + 70, 260), (x + 70, 420), (x + 120, 440), (x + 110, 500), (x - 10, 500)], [RED, MINT][k], lw=6)
sh_c9 = kiko_r(_socks, 'FOOT WARMERS!', MINT, sm=1.0, brow=0.8, look=(0.6, -0.3))

# ---------------------------------------------------------------- 5 bears
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; den(T, t); bear(T, t, 960, 880, 0.62, blink=u > 2.6, sm=0.5, arms='cover' if u > 2.6 else 'rest')
    if u > 2.6: zzz(c, t, 1220, 380, 80)
    tit(c, u, 'A COZY DEN', 130, 110, GOLD, 0.3)
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); bear(T, t, 1500, 980, 0.55, blink=True, sm=0.5); zzz(c, t, 1700, 380, 70)
    for i, nm in enumerate(('EAT', 'DRINK', 'PEE', 'POOP')):
        y = 260 + i*170; label(c, nm, 460, y, 96, '#ffffff', 0, 1.0)
        if u > 0.6 + i*0.9: stamp(c, u, 'X', 0.6 + i*0.9, 760, y, 90, RED, 0.0)
    if u > 4.6: label(c, 'FOR MONTHS!', 960, 870, 96, GOLD, -0.02, back((u - 4.6)/0.3, 1.6))
sh_b3 = kiko_r(None, 'ONE MOVIE?!', PINK, brow=1.0, sm=-0.8, er=52, o=0.7, look=(0.2, -0.5), armF=((-60, -260), 10))
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    b = 45 if u < 2.4 else 8; ecg(T, c, 260, 520, 900, b, t, MINT if b > 10 else SKYB)
    label(c, f'{b}', 1500, 470, 260, MINT if b > 10 else SKYB, 0, 1.0); label(c, 'BEATS / MINUTE', 1500, 680, 60, '#ffffff', 0, 1.0)
    T.shape(heart_pts(1500, 220, 70*(1 + 0.15*(((t*b/60) % 1) < 0.15))), RED, lw=6)
    tit(c, u, 'AWAKE' if u < 2.4 else 'HIBERNATING', 860, 90, GOLD, 0.0, 0)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; den(T, t); bear(T, t, 760, 880, 0.62, blink=True, sm=0.4)
    ph = (u % 5.0)/5.0
    if ph < 0.25: T.shape(ellipse_pts(1000 + 160*ph*4, 360, 40 + 80*ph*4, 30 + 50*ph*4, 24), '#ffffff', lw=5, alpha=0.8*(1 - ph*4))
    T.shape(ellipse_pts(1500, 400, 170, 170, 40), '#ffffff', lw=9); a = -math.pi/2 + 2*math.pi*(u/6.0)
    T.stroke([(1500, 400), (1500 + 140*math.cos(a), 400 + 140*math.sin(a))], lw=10, col=RED); T.dot(1500, 400, 14)
    label(c, '1 BREATH / MINUTE', 1500, 680, 76, GOLD, -0.02, back((u - 0.6)/0.3, 1.6))
def _cheeks(T, t, u): label(T.c, '%d s' % int(u), 600, 460, 130, SKYB, 0, 1.0)
sh_b6 = kclose(SNOW, 'HOLD ON...', SKYB, _cheeks, brow=0.9, sm=0.0, o=0.0, er=56, look=(-0.4, -0.5), lid=0.2, armF=((-60, -200), 10), tx=600)
def sh_b7(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); bear(T, t, 520, 980, 0.6, blink=True, sm=0.5)
    v = 38 - 7*ease((u - 1.2)/2.0); thermo(T, c, 1250, 860, 560, v, 0, 45, f'{v:.0f}°C', ORNG)
    label(c, 'STILL WARM!', 1350, 140, 100, GOLD, -0.03, back((u - 0.4)/0.3, 1.6))
    if u > 4.0: label(c, '100°F -> 88°F', 1550, 860, 70, '#ffffff', 0, back((u - 4.0)/0.3, 1.6))
def sh_b8(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    T.shape([(480, 300), (540, 420), (420, 420)], '#ffe066', lw=6); T.shape(ellipse_pts(480, 440, 60, 60, 24), '#ffe066', lw=6); label(c, 'PEE', 480, 580, 70, '#ffe066', 0, 1.0)
    for k in range(3):
        a0 = k*2*math.pi/3 + t*0.8; pts = [(960 + 220*math.cos(a0 + q), 500 + 220*math.sin(a0 + q)) for q in [i*0.08 for i in range(20)]]
        T.stroke(pts, lw=16, col=MINT); T.dot(pts[-1][0], pts[-1][1], 18, MINT)
    label(c, 'RECYCLE', 960, 500, 70, MINT, 0, 1.0)
    if u > 2.0:
        T.shape(ellipse_pts(1460, 460, 150, 90, 30), '#ff8a8a', shadow='#d86a6a', lw=7); T.shape(ellipse_pts(1460, 460, 60, 110, 24), '#ff8a8a', lw=6)
        label(c, 'PROTEIN', 1460, 640, 76, PINK, 0, back((u - 2.0)/0.3, 1.6)); label(c, '-> MUSCLES', 1460, 740, 60, '#ffffff', 0, back((u - 3.0)/0.3, 1.6))
sh_b9 = kiko_r(lambda T, t, u: [T.stroke([(1440 + 90*k, 280), (1480 + 90*k, 340)], lw=10, col=MINT) for k in range(3)], 'GROSS. BUT GENIUS!', MINT, sm=0.3, brow=0.9, lid=0.3, er=46)
def sh_b10(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#8fd8a0', '#e8f8d8', 1080)
    T.shape(rect(-100, 900, 2200, 300), '#6ab84a', lw=8)
    bear(T, t, 560, 960, 0.6, sm=0.4); label(c, 'FALL', 560, 140, 80, ORNG, 0, 1.0)
    if u > 1.2: bear(T, t, 1360, 960, 0.6, slim=1.0, sm=0.8, arms='up'); label(c, 'SPRING', 1360, 140, 80, MINT, 0, 1.0)
    if u > 2.2: stamp(c, u, 'UP TO -1/3', 2.2, 960, 300, 80, RED, -0.06)
    if u > 4.0: label(c, 'MUSCLES + BONES: STRONG', 960, 860, 64, GOLD, 0, back((u - 4.0)/0.3, 1.6))
def sh_b11(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#0a0a2a', '#2a3a7a')
    thermo(T, c, 960, 860, 560, 30 - 40*ease((u - 0.8)/2.2), -10, 40, None, SKYB)
    for i, (x, dr) in enumerate(((420, lambda: squirrel(T, t, 420, 700, 0.9, curl=1.0, frost=1.0)), (1500, lambda: frog(T, t, 1500, 720, 0.6, frost=1.0, eye_open=0.1)))):
        dr(); T.flat(rect(x - 260, 300, 520, 480), '#0a0420', 0.85 if u < 3.2 + i*0.5 else 0.0)
        if u < 3.2 + i*0.5: label(c, '?', x, 540, 200, '#6a4a9a', 0.05*math.sin(t*3 + i), 1.0)
    tit(c, u, 'THE WEIRDEST PART...', 140, 110, PINK, 0.2)

# ---------------------------------------------------------------- 6 arctic ground squirrel
def burrow(T, t, frost=0.0):
    cam(T, 960, 540, 1.0); grad(T, '#2a3a7a', '#8aa8e0', 420); flakes(T, t, 20, 40, 20)
    T.shape(rect(-200, 380, 2400, 900), '#6a4a3a', lw=8); T.shape(rect(-200, 360, 2400, 40), '#ffffff', lw=6)
    T.stroke([(1500, 380), (1400, 500), (1200, 600)], lw=60, col='#3a2818')
    T.shape(ellipse_pts(880, 720, 400, 240, 40), '#3a2818', lw=8); T.flat(ellipse_pts(880, 900, 360, 50, 30), '#a8884a')
    for k in range(10): T.dot(200 + k*190, 450 + (k*137) % 500, 10, '#8a6a4a')
    if frost: [crystals(T, 880, 720, 360, 5, k, frost, '#dff6ff', 1.3) for k in range(2)]
def sh_s1(T, t, t0):
    u = t - t0; c = T.c; burrow(T, t)
    if u < 2.0: squirrel(T, t, 880, 920, 0.95)
    else: squirrel(T, t, 880, 940, 1.1, curl=1.0)
    tit(c, u, 'ARCTIC GROUND SQUIRREL', 120, 86, GOLD, 0.2); label(c, 'ALASKA', 300, 300, 70, '#ffffff', -0.04, back((u - 1.2)/0.3, 1.6), FONT, 8)
    if u > 3.4: label(c, '7-8 MONTHS', 1560, 780, 96, MINT, -0.02, back((u - 3.4)/0.3, 1.6))
def sh_s2(T, t, t0):
    u = t - t0; c = T.c; burrow(T, t, clamp((u - 2.0)/1.5)); fr = clamp((u - 1.5)/2.0)
    squirrel(T, t, 700, 940, 1.1, curl=1.0, frost=fr)
    v = 37 - 39.9*ease((u - 0.6)/3.0); T.shape(rect(1260, 120, 560, 880), '#0f1a3a', lw=8)
    thermo(T, c, 1420, 900, 680, v, -10, 40, None, SKYB if v < 0 else RED)
    label(c, f'{v:.1f}°C', 1660, 300, 76, SKYB if v < 0 else ORNG, 0, 1.0)
    if u > 3.6: label(c, 'BELOW FREEZING!', 700, 200, 96, SKYB, -0.03, back((u - 3.6)/0.3, 1.6))
sh_s3 = kiko_r(lambda T, t, u: (T.shape(rect(1400, 240, 230, 210), ICEC, lw=8, alpha=0.8), squirrel(T, t, 1515, 430, 0.4, curl=1.0, frost=1.0)), 'ICE CUBE?!', SKYB, brow=1.0, sm=-0.6, o=0.6, er=52, look=(0.6, -0.4))
def sh_s4(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    T.shape([(100, 380), (1820, 380), (1820, 700), (100, 700)], '#ff9ab0', lw=9); T.flat(rect(110, 420, 1700, 240), '#c41a3a')
    for k in range(14): T.shape(ellipse_pts(110 + ((k*130 + u*240) % 1700), 540 + 50*math.sin(k*1.7), 34, 22, 16), '#ff4a6a', lw=4)
    label(c, 'STILL LIQUID', 960, 260, 96, RED, -0.02, back((u - 0.6)/0.3, 1.6)); label(c, '-2.9°C', 1600, 260, 76, SKYB, 0, back((u - 1.2)/0.3, 1.6))
    if u > 2.6: stamp(c, u, 'SUPERCOOLED', 2.6, 960, 880, 96, SKYB, -0.04)
def sh_s5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.shape([(760, 260), (1160, 260), (1100, 560), (820, 560)], GOLD, shadow='#d8a820', lw=8); T.shape(rect(920, 560, 80, 120), GOLD, lw=7); T.shape(rect(820, 680, 280, 60), '#8a5a3a', lw=7)
    squirrel(T, t, 960, 520, 0.6, curl=1.0, frost=0.6)
    label(c, 'COLDEST BODY', 960, 120, 100, SKYB, -0.02, back((u - 0.3)/0.3, 1.6)); label(c, 'EVER MEASURED IN A MAMMAL', 960, 880, 72, GOLD, 0, back((u - 1.2)/0.3, 1.6))
sh_s6 = kiko_r(lambda T, t, u: squirrel(T, t, 1520, 520, 0.5, curl=1.0, frost=0.5), 'RESPECT!', GOLD, sm=0.8, brow=0.9, lid=0.2, armF=((-230, -150), 20))
def sh_s7(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(200, 260), (200, 820), (1760, 820)], lw=8, col='#ffffff'); zy = 700
    T.stroke([(200, zy), (1760, zy)], lw=4, col=SKYB); label(c, '0°', 140, zy, 50, SKYB, 0, 1.0); label(c, '37°', 130, 300, 50, ORNG, 0, 1.0)
    k = ease(u/4.0); pts = []
    for i in range(int(200*k) + 2):
        q = i/200; wk = (q*6) % 1; y = 300 if wk > 0.9 else zy + 30
        if wk < 0.08: y = 300 + (zy + 30 - 300)*wk/0.08
        pts.append((200 + 1560*q, y))
    T.stroke(pts, lw=9, col=MINT)
    label(c, 'EVERY 2-3 WEEKS: WARM UP', 960, 160, 80, GOLD, -0.02, back((u - 0.4)/0.3, 1.6)); label(c, '~HALF A DAY OF SHIVERING', 960, 900, 64, '#ffffff', 0, back((u - 2.4)/0.3, 1.6))
def _clock(T, t, u):
    x, y = 500, 560; sh = 8*math.sin(t*40)
    T.shape(ellipse_pts(x + sh, y, 170, 170, 40), RED, lw=9); T.shape(ellipse_pts(x + sh, y, 130, 130, 40), '#ffffff', lw=6)
    for sd in (-1, 1): T.shape(ellipse_pts(x + sd*120 + sh, y - 160, 60, 46, 20), GOLD, lw=7)
    T.stroke([(x + sh, y), (x + sh, y - 90)], lw=10); T.stroke([(x + sh, y), (x + 60 + sh, y)], lw=10)
    label(T.c, 'RIIING!', x, 290, 70, GOLD, 0.1*math.sin(t*20), 1.0)
sh_s8 = kclose(lambda T, t: burrow(T, t), 'ALARM CLOCK!', GOLD, _clock, sm=0.6, brow=0.9, lid=0.3, look=(-0.6, 0.0), ty=180, tx=620)

# ---------------------------------------------------------------- 7 antifreeze fish
def under_ice(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#2a6ab0', '#0a1a4a', 1080)
    T.shape([(-200, -200), (2200, -200), (2200, 150), (1700, 190), (1200, 140), (700, 200), (200, 150), (-200, 190)], '#dff6ff', shadow='#a8d8f5', shade_dir=(0, 1), shade_w=0.3, lw=8)
    for k in range(12): ph = (t*0.2 + k/12) % 1; T.dot(100 + k*160 + 20*math.sin(t + k), 1000 - 800*ph, 6 + (k % 3)*3, '#bfe8ff')
def sh_f1(T, t, t0):
    u = t - t0; c = T.c; under_ice(T, t); fish(T, t, 600 + 40*math.sin(t*0.8), 600, 1.3, col='#8fa0b8')
    T.shape(rect(1300, 380, 460, 220), INK, lw=8); label(c, '-1.9°C', 1530, 490, 110, SKYB, 0, back((u - 0.8)/0.3, 1.6))
    tit(c, u, 'UNDER THE ICE', 290, 104, GOLD, 0.2)
    if u > 3.6: label(c, 'SALT KEEPS IT LIQUID', 960, 860, 70, '#ffffff', 0, back((u - 3.6)/0.3, 1.6), FONT, 8)
def sh_f2(T, t, t0):
    u = t - t0; c = T.c; under_ice(T, t)
    fz = u > 2.0; fish(T, t, 900, 600, 1.6, col='#f2a05a', ice=fz, frozen=fz)
    label(c, 'A NORMAL FISH', 900, 330, 90, ORNG, -0.02, back((u - 0.3)/0.3, 1.6))
    if fz: stamp(c, u, 'FROZEN!', 2.0, 900, 840, 110, SKYB, -0.06)
sh_f3 = kiko_r(lambda T, t, u: fish(T, t, 1520, 400, 0.7, -1, '#8fa0b8'), 'HOW?!', SKYB, brow=0.9, sm=-0.3, er=50, look=(0.6, -0.3))
def sh_f4(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    for i, x in enumerate((560, 1360)):
        grow = 1.0 + (1.6*ease(u/4.0) if i == 0 else 0.0)
        T.shape(star(x, 520, 90*grow, 30*grow, 6, 0.2), '#dff6ff', lw=7)
        if i == 1:
            for k in range(6):
                a = k*math.pi/3 + 0.2; T.shape(ellipse_pts(x + 110*math.cos(a), 520 + 110*math.sin(a), 30, 22, 14), MINT, lw=5)
                T.stroke([(x + 84*math.cos(a), 520 + 84*math.sin(a)), (x + 60*math.cos(a), 520 + 60*math.sin(a))], lw=6, col=MINT)
    label(c, 'NO ANTIFREEZE', 560, 160, 70, '#ffffff', 0, 1.0); label(c, 'ANTIFREEZE PROTEINS', 1360, 160, 70, MINT, 0, back((u - 1.0)/0.3, 1.6))
    label(c, 'GROWS!', 560, 860, 90, RED, -0.03, back((u - 2.0)/0.3, 1.6)); label(c, 'STOPPED!', 1360, 860, 90, MINT, -0.03, back((u - 3.0)/0.3, 1.6))
sh_f5 = kiko_r(lambda T, t, u: (T.shape(rect(1420, 260, 220, 120), SKYB, lw=7), T.shape(ellipse_pts(1470, 390, 34, 34, 16), INK, lw=4), T.shape(ellipse_pts(1590, 390, 34, 34, 16), INK, lw=4)), 'LIKE A CAR!', MINT, sm=1.0, brow=0.8, look=(0.5, -0.3))
def sh_f6(T, t, t0):
    u = t - t0; c = T.c; under_ice(T, t); fish(T, t, 700, 560, 1.8, clear=True)
    for i, (x, col, nm) in enumerate(((1450, '#c41a3a', 'US'), (1700, '#e8f6ff', 'ICEFISH'))):
        k = back((u - 1.6 - i*1.2)/0.3, 1.5)
        if k > 0.05:
            T.shape(rect(x - 50, 420, 100, 300), '#ffffff', lw=7, alpha=0.6); T.flat(rect(x - 40, 520, 80, 190), col, 0.95 if i == 0 else 0.35)
            label(c, nm, x, 800, 56, '#ffffff', 0, k)
    tit(c, u, 'THE ICEFISH', 300, 110, GOLD, 0.2)
    if u > 4.2: stamp(c, u, 'SEE-THROUGH BLOOD!', 4.2, 960, 860, 70, SKYB, -0.04)
sh_f7 = kclose(lambda T, t: under_ice(T, t), 'SEE-THROUGH?!', SKYB, lambda T, t, u: fish(T, t, 520, 600, 1.0, clear=True), brow=1.0, sm=-0.6, o=0.8, er=56, look=(-0.7, 0.1), warm=False, ty=300)
def sh_f8(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#0a0a2a', '#2a3a6a'); flakes(T, t, 30, 40, 20)
    leaves(T, 860, -60, 16, 1.0); frog(T, t, 960, 840, 0.8, frost=1.0, eye_open=0.1)
    T.glow(960, 600, 260, SKYB, ((1.5, 0.15), (1.1, 0.25)))
    label(c, 'ALMOST...', 960, 160, 120, PINK, -0.03, back((u - 0.5)/0.3, 1.6))

# ---------------------------------------------------------------- 8 the frozen frog
def fall_forest(T, t, snow=1.0, spring=0.0):
    cam(T, 960, 540, 1.0); grad(T, mixc('#7fb6e8', '#8fd8ff', spring), mixc('#dff1ff', '#fff3c4', spring), 1080)
    for x, s in ((120, 1.6), (420, 1.1), (1500, 1.2), (1800, 1.7)):
        T.shape(rect(x - 30*s, 200, 60*s, 700), '#7a5a3a', lw=7)
    T.shape(rect(-100, 860, 2200, 400), mixc('#7a5a3a', '#eaf2fc', snow*0.8), lw=8)
    if snow > 0.3 and spring < 0.5: flakes(T, t, 30, 60, 30)
def sh_w1(T, t, t0):
    u = t - t0; c = T.c; fall_forest(T, t, 0.0); leaves(T, 900, -60, 16, 0.0); frog(T, t, 960, 880, 0.9)
    tit(c, u, 'THE WOOD FROG', 150, 116, GOLD, 0.3); label(c, 'NORTH AMERICA -> ALASKA', 960, 300, 64, '#ffffff', 0, back((u - 2.6)/0.3, 1.6), FONT, 10)
def sh_w2(T, t, t0):
    u = t - t0; c = T.c; sn = ease((u - 2.0)/2.0); fall_forest(T, t, sn)
    frog(T, t, 960, 900 + 60*ease(u/1.5), 0.85, frost=sn, eye_open=1 - 0.9*sn)
    leaves(T, 880, -60, 16, sn, 3)
    label(c, 'UNDER THE LEAVES', 960, 160, 96, ORNG, -0.02, back((u - 0.6)/0.3, 1.6))
    if u > 3.4: stamp(c, u, 'FREEZES!', 3.4, 960, 380, 120, SKYB, -0.05)
sh_w3 = kiko_r(None, 'ON PURPOSE?!', PINK, brow=1.0, sm=-0.8, o=0.8, er=54, look=(0.3, -0.5), armF=((-60, -260), 10), armB=((60, -260), -10))
def sh_w4(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); hk = 1 - ease((u - 1.0)/1.0)
    frog(T, t, 560, 940, 1.1, frost=ease(u/2.0), xray=1.0, heart_k=hk, beat=(((t*1.2) % 1) < 0.15)*hk, eye_open=0.1)
    ecg(T, c, 1050, 420, 720, 72, t, RED, flat=u > 2.0)
    label(c, 'HEART: STOPPED' if u > 2.0 else 'HEART: BEATING', 1410, 180, 76, RED, 0, 1.0)
    if u > 3.0: label(c, 'BREATHING: STOPPED', 1410, 700, 70, SKYB, -0.02, back((u - 3.0)/0.3, 1.6))
    if u > 4.4: label(c, 'FOR MONTHS', 1410, 880, 96, GOLD, -0.02, back((u - 4.4)/0.3, 1.6))
def sh_w5(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    frog(T, t, 760, 960, 1.2, frost=0.3, xray=1.0, sugar=ease((u - 1.0)/2.5), eye_open=0.1)
    label(c, 'LIVER -> SUGAR', 1460, 300, 86, SUGAR, -0.02, back((u - 0.5)/0.3, 1.6))
    if u > 3.4: label(c, '= ANTIFREEZE', 1460, 460, 96, MINT, -0.02, back((u - 3.4)/0.3, 1.6))
def sh_w6(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    for i in range(3):
        for j in range(2):
            x, y = 460 + i*500, 360 + j*360
            T.shape(ellipse_pts(x, y, 160, 140, 40), '#ffb3c8', lw=7)
            for k in range(5): T.shape(rect(x - 70 + (k*53) % 140, y - 40 + (k*37) % 80, 22, 22), SUGAR, lw=3)
    gk = ease((u - 0.8)/3.0)
    for i in range(4):
        for j in range(3): crystals(T, 210 + i*500, 180 + j*360, 40, 4, i + j, gk, '#dff6ff', 1.6)
    label(c, 'ICE: OUTSIDE', 960, 880, 90, SKYB, 0, back((u - 1.0)/0.3, 1.6))
    if u > 3.2: stamp(c, u, 'NEVER INSIDE', 3.2, 960, 120, 80, MINT, -0.03)
sh_w7 = kiko_r(lambda T, t, u: (T.shape(rect(1460, 200, 160, 220), '#8fd8ff', lw=7), T.shape(rect(1520, 420, 30, 100), '#e8c08a', lw=5), frog(T, t, 1540, 410, 0.3, frost=1.0, eye_open=0.1)), 'FROG POPSICLE!', SKYB, sm=0.9, brow=0.9, look=(0.6, -0.4))
def sh_w8(T, t, t0):
    u = t - t0; c = T.c; sp = ease(u/2.0); fall_forest(T, t, 1 - sp, sp)
    hk = clamp((u - 1.0)/0.3); bk = clamp((u - 2.8)/0.3); lk = clamp((u - 4.6)/0.3)
    frog(T, t, 760, 960, 1.15, frost=1 - sp, xray=1.0, heart_k=hk, beat=(((t*1.2) % 1) < 0.15)*hk, eye_open=0.1 + 0.9*bk, legs=lk*abs(math.sin(t*6)))
    for i, (nm, k, col) in enumerate((('1. HEART', hk, RED), ('2. BRAIN', bk, LILAC), ('3. LEGS', lk, MINT))):
        label(c, nm, 1520, 300 + i*200, 96, col, -0.02, back(k, 1.6) if k > 0 else 0.0)
def sh_w9(T, t, t0):
    u = t - t0; c = T.c; fall_forest(T, t, 0.0, 1.0)
    T.shape(rect(-100, 860, 2200, 400), '#6ab84a', lw=8)
    hop = max(0, math.sin(min(u, 3.0)*3))*260; frog(T, t, 600 + 120*u, 900 - 0, 0.8, hop=hop, legs=1.0 if hop > 20 else 0.0)
    kiko_at(T, t, 1500, 1000, 1.0, warm=False, face=-1, sm=1.0, brow=1.0, o=0.5, armF=((-60, -270), 10), armB=((60, -270), -10))
    label(c, 'HOP!', 700 + 120*u, 300, 140, MINT, -0.05, back((u - 0.4)/0.3, 1.6))
    if u > 1.6: label(c, "IT'S ALIVE!", 1500, 200, 100, GOLD, -0.03, back((u - 1.6)/0.3, 1.6))
def _spring(T, t, u): frog(T, t, 1540, 520, 0.4, hop=abs(math.sin(t*4))*60)
sh_w10 = nova_r(_spring, 'WINTER TRICK!', MINT, sm=0.9, brow=0.9)

# ---------------------------------------------------------------- 9 recap + poll
sh_e1 = card3('RECAP', [('LEAVE', SKYB, lambda T, t, x, y: (globe(T, t, x, y, 170), tern(T, t, x + 60, y - 60, 0.45))),
                        ('71,000 km / YEAR', GOLD, lambda T, t, x, y: tern(T, t, x, y, 0.95))], 1.2)
sh_e2 = card3('RECAP', [('SLEEP: 8 BEATS/MIN', LILAC, lambda T, t, x, y: (bear(T, t, x, y + 230, 0.42, blink=True, sm=0.5), zzz(T.c, t, x + 120, y - 120, 60))),
                        ('BELOW FREEZING', SKYB, lambda T, t, x, y: squirrel(T, t, x, y + 120, 0.8, curl=1.0, frost=1.0))], 1.2)
sh_e3 = card3('RECAP', [('PUFFY FEATHERS', ORNG, lambda T, t, x, y: chickadee(T, t, x, y + 140, 0.9, puff=1.0)),
                        ('FISH ANTIFREEZE', MINT, lambda T, t, x, y: fish(T, t, x, y, 1.1, clear=True)),
                        ('FROZEN FROG', PINK, lambda T, t, x, y: (ice_block(T, x, y + 200, 300, 280), frog(T, t, x, y + 180, 0.5, frost=1.0, eye_open=0.1)))], 0.9)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#3a8fd8'); T.flat(rect(960, -100, 1100, 1300), '#7a4ab8')
    globe(T, t, 480, 620, 200); tern(T, t, 480 + 140*math.sin(t*1.2), 520, 0.7)
    bear(T, t, 1440, 1000, 0.5, blink=True, sm=0.5, arms='cover'); zzz(c, t, 1620, 440, 70)
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 170, 'A: FLY AWAY', '#3a8fd8', k1); poll_chip(c, 1440, 170, 'B: SLEEP', '#7a4ab8', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 5.2)/0.3, 1.6), back((u - 6.6)/0.3, 1.6)); tit(T.c, u, 'WHICH PLAN WOULD YOU PICK?', 860, 84, GOLD, 2.0)
sh_pick = kclose(lambda T, t: (cam(T, 960, 540, 1.0), den(T, t)), 'SLEEP!', LILAC, lambda T, t, u: zzz(T.c, t, 560, 600, 90, LILAC), sm=1.0, brow=0.8, lid=0.5, ty=220, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 860, 88, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6  p1 p2 p3 p4 p5 p6  t1 t2 t3 t4 t5 t6 t7 t8  c1 c2 c3 c4 c5 c6 c7 c8 c9  '
              'b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11  s1 s2 s3 s4 s5 s6 s7 s8  f1 f2 f3 f4 f5 f6 f7 f8  '
              'w1 w2 w3 w4 w5 w6 w7 w8 w9 w10  e1 e2 e3 poll pick out').split()
NOPUNCH = {'o2', 'o4', 'o5', 'p1', 't2', 't5', 't7', 'c6', 'b2', 'b4', 'b11', 's2', 's7', 'f4', 'f6', 'w2', 'w4', 'w8', 'e1', 'e2', 'e3', 'poll', 'out', 'w9'}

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
        for (nm, d, s_, g) in (('o2', 0.4, 'fwump', 0.35), ('b2', 0.6, 'nope', 0.25), ('b2', 1.5, 'nope', 0.25), ('b2', 2.4, 'nope', 0.25), ('b2', 3.3, 'nope', 0.25),
                               ('b10', 2.2, 'fwump', 0.35), ('s2', 0.6, 'whistle_down', 0.2), ('s4', 2.6, 'fwump', 0.35), ('s5', 0.3, 'chime4', 0.25), ('f2', 2.0, 'fwump', 0.35),
                               ('f6', 4.2, 'fwump', 0.4), ('w2', 3.4, 'fwump', 0.35), ('w6', 3.2, 'fwump', 0.35), ('w8', 1.0, 'bloop', 0.3), ('w8', 2.8, 'bloop', 0.3),
                               ('w8', 4.6, 'boing', 0.3), ('w9', 0.3, 'boing', 0.35), ('t2', 4.2, 'chime', 0.2), ('t8', 0.3, 'chime4', 0.25), ('c9', 0.3, 'chime', 0.2)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'b11': DROPS.append((t0 - 0.3, t0 + 0.4))
        if n == 'w4': DROPS.append((t0 + 2.0, t0 + 3.0))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1350, 560, '#7fd8ff', '#1a3a8a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    ice_block(T, 1380, 1040, 760, 720, 1.0); frog(T, 3.0, 1380, 990, 1.3, frost=1.0, eye_open=0.1)
    kiko_at(T, 3.0, 1820, 1360, 1.2, face=-1, er=54, brow=1.0, sm=-0.8, o=0.8, look=(-0.8, 0.2), blink=False, armF=((-60, -270), 10), armB=((60, -270), -10))
    emoji_burst(c, 1700, 170, 110, '?!')
    big_text(c, 'FROZEN', 470, 230, 210, col='#7fe8ff', max_w=880); big_text(c, 'SOLID...', 470, 480, 170, max_w=880)
    big_text(c, 'ALIVE?!', 470, 800, 240, col='#ffd43b', max_w=900)
