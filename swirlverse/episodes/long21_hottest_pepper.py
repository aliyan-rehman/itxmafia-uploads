# SPINE: Kiko bites into the idea of the world's hottest pepper, so Nova climbs the heat ladder (Scoville's sugar-water test ->
# the HPLC machine -> bell to Pepper X to pure capsaicin), reveals spicy is a fake fire alarm on a heat sensor, shows why birds
# eat chilies and mice don't, puts out the fire with milk, and ends on a cactus-like plant rated 16 BILLION that may help stop pain.
"""LONG21 - What's the HOTTEST Pepper in the World? (Scoville Explained) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-29): 'pepper x' (20 views) and 'peppers' (5) are in our 28-day search terms (audience.json), and our
'Which Pepper Is the SPICIEST?' Short (6SK1CRTs5wQ) is the channel's #1 video of the last 28 days (1,292 views, 79% viewed),
so this is the funnel deep dive for it. 'What is the hottest pepper in the world' / 'how is the Scoville scale measured' /
'why is spicy food hot' are 'People also ask' questions. New family for longs (food chemistry + biology). Never covered as a
long; the Short only did the 5-rung ladder, this adds the 1912 test, HPLC, TRPV1, birds vs mice, milk, and resiniferatoxin.
Research gate: curiosity 5, relatable 5 (everyone has eaten something spicy), visual 4, certainty 5, freshness 3 = 22/25.
Facts and sources (2+ each):
- Scoville scale invented 1912 by Wilbur Scoville, pharmacist/pharmacologist at the drug company Parke-Davis (NIST 'How do you
  measure the heat of a pepper?'; MCPHS 2025; Smithsonian Magazine 2023). He is named only; no real person is drawn.
- Method: pepper extract diluted with sugar water until a panel of trained tasters can no longer detect heat; SHU = how many
  times it must be diluted (NIST; MCPHS; Smithsonian; The Conversation 2016, Univ. of Bath).
- Tasters are subjective; today HPLC (high-performance liquid chromatography) measures capsaicinoids, converted to SHU (NIST;
  Smithsonian; The Conversation).
- Pure capsaicin ~16 million SHU (Smithsonian 2023; The Conversation 2016; Wikipedia 'Capsaicin' table 16,000,000).
- Pepper X: Guinness record 2023, average 2.693 million SHU (NPR 2023-10-17; Smithsonian 2023-10-18; MCPHS 2.69 M). Same grower
  bred the Carolina Reaper (NPR; Smithsonian). NIST quotes 3.2 M (a peak, not the average) - we say 'about 2.69 million on average'.
- Carolina Reaper average ~1.64 million SHU (NPR; Smithsonian). (Other pages give up to 2.2 M peak; we say 'about 1.64 million'.)
- Bell pepper 0 SHU (NIST; MCPHS; Smithsonian). Jalapeno 2,000-8,000 (NIST; NPR). Habanero 100,000-350,000 (UMN Extension; Penn
  State Extension; used in our ep 'spiciest pepper' Short).
- Spicy is not a taste: capsaicin switches on TRPV1, a heat/pain sensor (Wikipedia 'Capsaicin'; Popular Science, Scientific
  American, UC Davis Health as logged for the Short); TRPV1 work was part of the 2021 Nobel Prize in Physiology or Medicine (Live
  Science; UCSF, as logged for our mint Short).
- Birds vs mammals: Tewksbury & Nabhan 2001 (Nature), wild chilies near Tucson, Arizona: cactus mice and packrats avoid them,
  seeds eaten by rodents fail to germinate; curve-billed thrashers eat them and pass whole seeds that germinate (Scientific
  American; UF News 2001). Bird TRPV1 does not respond (much) to capsaicin (Wikipedia 'Capsaicin'; Audubon 2025 'far less
  sensitive'; SciAm 'toxic to mammals but not birds'). We say 'barely react'.
- Seeds make no capsaicin; most is in the placenta / white pith where seeds attach (Wikipedia 'Capsaicin'; Tasting Table 2023).
- Water doesn't help: capsaicin is hydrophobic (The Conversation 2024; Wikipedia 'plain water is ineffective'). Milk's casein
  binds capsaicin (The Conversation 2024; Wikipedia; Cleveland Clinic). Penn State 2024 (Food Quality and Preference): fat-free
  milk as effective as full-fat; protein matters.
- Resiniferatoxin: ~16 billion SHU (Wikipedia 'Resiniferatoxin'; Discover Magazine 2026; NIST 'about 15 billion'), from resin
  spurge Euphorbia resinifera, a cactus-like plant of Morocco (Wikipedia; Discover). 500-1,000x pure capsaicin (Wikipedia);
  16 B / 2.69 M = ~6,000x Pepper X (our arithmetic). Studied for long-lasting pain relief: it overloads TRPV1 nerve endings so
  they stop signalling (Wikipedia; Discover).
Dropped (single source or unsure): ghost pepper value, pepper/bear-spray SHU, the Audubon unpublished 'birds refuse ghost level'
study, number of Scoville's tasters, TRPV1 activation temperature, sweating/red-face physiology.
Safety: no eating challenges; 'handle super-hots with gloves, never rub your eyes'; RTX described as 'not food'.
Original cast only; no real people drawn; no logos or brands (pepper variety names only). Family friendly."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open (o1-o6)
 N("This wrinkly little pepper is the hottest pepper ever measured. About two point seven million Scoville heat units.", 1,
   "This little pepper is the HOTTEST ever measured: about 2.7 MILLION Scoville heat units."),
 K("Two point seven MILLION? What does that even mean?!", 1, "2.7 MILLION?! What does that even MEAN?!"),
 N("And there's something out there that's thousands of times hotter. And it isn't even a pepper.", 1,
   "And something out there is THOUSANDS of times hotter. And it isn't even a PEPPER."),
 N("By the end, you'll know how heat is measured, why spicy food burns, and why birds don't care at all.", 1,
   "By the end: how heat is MEASURED, why spicy BURNS, and why BIRDS don't care."),
 N("Plus the one drink that really puts out the fire.", 1, "Plus the ONE drink that really puts out the FIRE."),
 K("Okay. Milk is ready. Let's go!", 1, "Okay. MILK is ready. Let's GO!", gap=0.8),
 # 2 quick answer (q1-q7)
 N("Quick answer first. The hottest pepper in the world right now is called Pepper X.", 2, "Quick answer: the hottest pepper in the world is called PEPPER X."),
 N("In twenty twenty three, it set the world record, at an average of about two point six nine million Scoville heat units.", 2,
   "In 2023 it set the WORLD RECORD: about 2.69 MILLION Scoville heat units on average."),
 N("That beat the old champion, the Carolina Reaper, at about one point six four million.", 2, "It beat the old champ, the CAROLINA REAPER: about 1.64 MILLION."),
 K("So Pepper X is way hotter than the Reaper!", 2, "So Pepper X is WAY hotter than the Reaper!"),
 N("On average, yes. And both were bred by the same pepper grower, in South Carolina.", 2, "On average, YES. Both were bred by the SAME grower, in SOUTH CAROLINA."),
 N("For comparison, a jalapeno, the kind on nachos, is only about two thousand to eight thousand.", 2,
   "For comparison: a JALAPENO is only about 2,000 to 8,000."),
 K("Wait. So what is a Scoville heat unit, anyway?", 2, "WAIT. So what IS a Scoville heat unit?", gap=0.8),
 # 3 Scoville's test (s1-s9)
 N("It all started in nineteen twelve, with an American pharmacist named Wilbur Scoville.", 3, "It started in 1912, with an American pharmacist named WILBUR SCOVILLE."),
 N("He worked at a medicine company, and he needed a way to measure how hot a pepper was.", 3, "He worked at a MEDICINE company and needed to MEASURE pepper heat."),
 N("His idea was simple. Mix pepper extract with sugar water. Then let a team of tasters try it.", 3,
   "His idea: mix pepper extract with SUGAR WATER. Then let TASTERS try it."),
 N("Still hot? Add more sugar water. Taste again. And again. And again.", 3, "Still hot? Add MORE sugar water. Taste again. And AGAIN."),
 K("That sounds like the spiciest job in the world!", 3, "That sounds like the SPICIEST job in the world!"),
 N("When the tasters couldn't feel any heat at all, he wrote down how many times it had been diluted.", 3,
   "When tasters felt NO heat, he wrote down how many times it was DILUTED."),
 N("That number is the score. A pepper rated one thousand had to be diluted about a thousand times.", 3,
   "That number is the SCORE. 1,000 heat units = diluted about 1,000 TIMES."),
 N("So two point six nine million means you could dilute it millions of times, and still feel the burn.", 3,
   "So 2.69 MILLION = dilute it MILLIONS of times, and still feel the BURN."),
 K("Millions of times! That pepper is not playing around.", 3, "MILLIONS of times! That pepper is NOT playing around.", gap=0.8),
 # 4 HPLC (h1-h7)
 N("But there was a problem. Every tongue is different. One taster's mild is another taster's fire.", 4,
   "The problem: every TONGUE is different. One taster's MILD is another's FIRE."),
 N("So today, labs use a machine instead. It's called high performance liquid chromatography. Or H P L C.", 4,
   "So today, labs use a MACHINE: high performance liquid chromatography. HPLC."),
 K("High performance liquid... chroma-what?", 4, "High performance liquid... CHROMA-WHAT?"),
 N("Ha! It separates the chemicals in a pepper, and measures exactly how much capsaicin is inside.", 4,
   "It SEPARATES a pepper's chemicals and measures exactly how much CAPSAICIN is inside."),
 N("Capsaicin is the molecule that makes peppers hot. The amount is then turned back into Scoville units.", 4,
   "CAPSAICIN is the molecule that makes peppers hot. Then it's turned into Scoville units."),
 N("And pure capsaicin, with nothing else, scores about sixteen million.", 4, "And PURE capsaicin scores about 16 MILLION."),
 K("Sixteen million! That's almost six Pepper X's!", 4, "16 MILLION! That's almost SIX Pepper X's!", gap=0.8),
 # 5 ladder (l1-l8)
 N("Let's climb the heat ladder, from zero to the top.", 5, "Let's climb the HEAT LADDER, from ZERO to the TOP."),
 N("Bell pepper. Zero. No capsaicin at all.", 5, "BELL PEPPER: ZERO. No capsaicin at all."),
 N("Jalapeno. Two thousand to eight thousand.", 5, "JALAPENO: 2,000 to 8,000."),
 N("Habanero. One hundred thousand to three hundred fifty thousand.", 5, "HABANERO: 100,000 to 350,000."),
 K("My mouth is sweating just looking at it!", 5, "My mouth is SWEATING just LOOKING at it!"),
 N("Carolina Reaper. About one point six four million.", 5, "CAROLINA REAPER: about 1.64 MILLION."),
 N("Pepper X. About two point six nine million.", 5, "PEPPER X: about 2.69 MILLION."),
 N("And at the very top, pure capsaicin. About sixteen million.", 5, "And at the TOP: PURE CAPSAICIN. About 16 MILLION.", gap=0.8),
 # 6 not a taste (p1-p9) - mid re-hook
 N("But the weirdest part is still coming. Spicy is not a taste at all.", 6, "But the WEIRDEST part is still coming: SPICY is NOT a TASTE."),
 N("Sweet, salty, sour, bitter and umami are tastes. Spicy is something completely different.", 6,
   "SWEET, SALTY, SOUR, BITTER, UMAMI are tastes. SPICY is something ELSE."),
 N("Your mouth has tiny sensors that warn you about heat. The kind of heat that could burn you.", 6,
   "Your mouth has tiny SENSORS that warn you about HEAT. Burning heat."),
 N("Capsaicin fits into those heat sensors like a key in a lock, and switches them on.", 6, "Capsaicin fits those sensors like a KEY in a LOCK, and switches them ON."),
 N("So your brain gets the message: fire! Even if the pepper came straight out of the fridge.", 6,
   "Your brain gets the message: FIRE! Even if the pepper is FRIDGE-COLD."),
 K("So my mouth is being tricked? Rude!", 6, "So my mouth is being TRICKED? RUDE!"),
 N("Exactly. That sensor is called T R P V one. Finding sensors like it was part of a Nobel Prize in twenty twenty one.", 6,
   "The sensor is called TRPV1. Finding sensors like it was part of a 2021 NOBEL PRIZE."),
 N("So the burn is real to your nerves. But there's no real fire.", 6, "The burn is REAL to your nerves. But there's NO real FIRE."),
 K("A fake fire alarm, in my mouth!", 6, "A FAKE FIRE ALARM, in my MOUTH!", gap=0.8),
 # 7 birds (b1-b10)
 K("But why would a plant want to burn us?", 7, "But WHY would a plant want to BURN us?"),
 N("Scientists tested this in the desert of Arizona, with wild chili peppers.", 7, "Scientists tested it in the ARIZONA desert, with WILD chili peppers."),
 N("The mice and pack rats there stayed away from the hot peppers.", 7, "MICE and PACK RATS stayed AWAY from the hot peppers."),
 N("And when rodents do eat chili seeds, they chew them up. Those seeds can't grow.", 7, "Rodents CHEW UP chili seeds. Those seeds CAN'T GROW."),
 N("But the birds ate the peppers happily.", 7, "But the BIRDS ate them HAPPILY."),
 N("A bird's heat sensor barely reacts to capsaicin. So birds don't feel the burn.", 7, "A bird's heat sensor BARELY reacts. Birds DON'T feel the burn."),
 N("And birds swallow the seeds whole, and drop them far away, ready to grow into new plants.", 7,
   "Birds swallow seeds WHOLE and drop them FAR away, ready to GROW."),
 K("So the pepper is saying: birds welcome, mice keep out!", 7, "So the pepper says: BIRDS WELCOME, MICE KEEP OUT!"),
 N("Exactly! And a bonus fact. The seeds are not the hottest part.", 7, "EXACTLY! Bonus fact: the SEEDS are NOT the hottest part."),
 N("Most of the capsaicin is in the white, spongy part inside, where the seeds are attached.", 7,
   "Most capsaicin is in the WHITE spongy part inside, where seeds ATTACH.", gap=0.8),
 # 8 cooling (c1-c8)
 K("Okay, my mouth is on fire. Quick, water!", 8, "My mouth is on FIRE! Quick, WATER!"),
 N("Wait! Water doesn't help much. Capsaicin doesn't mix with water.", 8, "WAIT! Water doesn't help much. Capsaicin doesn't MIX with water."),
 N("It's like trying to wash a greasy pan with only water. The grease just slides around.", 8, "Like washing a GREASY pan with only water. It just SLIDES around."),
 N("Milk works much better. A milk protein called casein grabs the capsaicin and helps wash it away.", 8,
   "MILK works much better. A milk protein, CASEIN, GRABS capsaicin and washes it away."),
 N("A twenty twenty four study even found fat-free milk worked as well as full-fat milk. The protein matters.", 8,
   "A 2024 study: FAT-FREE milk worked as well as FULL-FAT. The PROTEIN matters."),
 K("So milk is a fire truck for my tongue!", 8, "MILK = a FIRE TRUCK for my TONGUE!"),
 N("And one safety tip. Super-hot peppers are no joke. Use gloves, and never rub your eyes.", 8,
   "Safety tip: super-hots are NO JOKE. Use GLOVES. Never rub your EYES."),
 K("Gloves on. Got it!", 8, "GLOVES ON. Got it!", gap=0.8),
 # 9 biggest wow (x1-x10)
 N("Now, remember that thing that's thousands of times hotter than Pepper X?", 9, "Remember the thing THOUSANDS of times hotter than Pepper X?"),
 N("It comes from this plant. The resin spurge. It looks like a cactus, and it grows in Morocco.", 9,
   "It comes from this plant: the RESIN SPURGE. It looks like a CACTUS, and grows in MOROCCO."),
 N("Its sap holds a chemical called resiniferatoxin.", 9, "Its sap holds a chemical called RESINIFERATOXIN."),
 N("On the Scoville scale, it's rated about sixteen billion.", 9, "On the Scoville scale: about 16 BILLION."),
 K("Billion? With a B?!", 9, "BILLION? With a B?!"),
 N("That's up to a thousand times hotter than pure capsaicin. And about six thousand times hotter than Pepper X.", 9,
   "Up to 1,000x hotter than PURE capsaicin. About 6,000x hotter than PEPPER X."),
 N("It is not food. It's far too strong to ever eat.", 9, "It is NOT food. It's far too strong to EVER eat."),
 N("But here's the twist. Scientists are studying it to help stop pain.", 9, "But the TWIST: scientists are studying it to help STOP PAIN."),
 N("It switches on those heat sensors so hard that the pain nerves it touches go quiet, for a long time.", 9,
   "It switches those sensors on SO hard that the pain nerves go QUIET, for a long time."),
 K("The hottest stuff in the world could stop pain? That's wild!", 9, "The HOTTEST stuff in the world could STOP PAIN? WILD!", gap=0.8),
 # 10 recap + poll (r1-r6)
 N("Recap. Scoville measured heat with sugar water and tasters. Today, machines measure the capsaicin.", 10,
   "RECAP: Scoville used SUGAR WATER and tasters. Today, MACHINES measure capsaicin."),
 N("Pepper X leads the peppers at about two point six nine million. And spicy is a fake fire alarm, not a taste.", 10,
   "PEPPER X leads at about 2.69 MILLION. Spicy = a FAKE FIRE ALARM, not a taste."),
 N("Birds don't feel it, milk beats water, and a cactus-like plant scores sixteen billion.", 10, "BIRDS don't feel it, MILK beats water, and a cactus-like plant scores 16 BILLION."),
 N("Your turn. Which fact surprised you more? A, birds can't feel the burn? Or B, the sixteen billion plant?", 10,
   "Your turn: which surprised you MORE? A: BIRDS can't feel the burn? B: the 16 BILLION plant?"),
 K("B! A cactus beat every pepper on Earth!", 10, "B! A CACTUS beat every PEPPER on Earth!"),
 N("Tell us in the comments. A new parallel world, every day.", 10, "Tell us in the comments! A new parallel world, every day.", gap=1.8),
]
CHAPTERS = {1: 'Hotter than ANY pepper?', 2: 'The quick answer: Pepper X', 3: "Scoville's sugar-water test", 4: 'How labs measure heat today',
            5: 'The heat ladder: 0 to 16 million', 6: 'Spicy is NOT a taste', 7: "Why birds don't feel the burn", 8: 'What really stops the burn',
            9: 'The 16 BILLION plant', 10: 'Recap + your pick'}
META = dict(id='long21_hottest_pepper', title="What's the HOTTEST Pepper in the World? (Scoville Explained) \U0001F300",
    description=("What's the hottest pepper in the world? Pepper X: about 2.69 million Scoville heat units on average (world record, "
                 "2023), ahead of the Carolina Reaper at about 1.64 million. Nova and Kiko find out how the Scoville scale works, "
                 "why spicy food burns, why birds don't feel it, what really stops the burn, and the cactus-like plant rated about "
                 "16 BILLION.\n"
                 "In 1912 pharmacist Wilbur Scoville diluted pepper extract in sugar water until trained tasters felt no heat: the "
                 "number of dilutions is the score. Today labs use HPLC (high-performance liquid chromatography) to measure "
                 "capsaicin; pure capsaicin is about 16 million. Ladder: bell pepper 0, jalapeno 2,000-8,000, habanero "
                 "100,000-350,000, Carolina Reaper ~1.64 million, Pepper X ~2.69 million. Spicy is not a taste: capsaicin switches "
                 "on the TRPV1 heat sensor (part of the 2021 Nobel Prize story). In the Arizona desert, mice and packrats avoid "
                 "wild chilies and destroy the seeds, while birds, whose sensor barely reacts, eat them and spread whole seeds "
                 "(Tewksbury & Nabhan, Nature 2001). Seeds make no capsaicin: the white pith holds most of it. Water doesn't mix "
                 "with capsaicin; milk's casein grabs it, and fat-free milk worked as well as full-fat (Penn State 2024). "
                 "Resiniferatoxin, from the resin spurge of Morocco, is rated about 16 billion and is studied for pain relief. "
                 "'About 6,000x Pepper X' is our own arithmetic (16 billion / 2.69 million). Super-hot peppers are no joke: use "
                 "gloves and never rub your eyes.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NIST ('How do you measure the heat of a pepper?'); MCPHS ('The spicy legacy of alum Wilbur Scoville'); "
                 "NPR (2023-10-17, Pepper X record); Smithsonian Magazine (2023-10-18); The Conversation (2016, Univ. of Bath; "
                 "2024, Swinburne Univ.); Scientific American and University of Florida (Tewksbury & Nabhan 2001); Audubon (2025); "
                 "Penn State (2024, Food Quality and Preference); Discover Magazine; Wikipedia (Capsaicin; Resiniferatoxin); "
                 "University of Minnesota Extension; Penn State Extension.\n\n"
                 "#pepper #spicy #science #scoville #swirlverse"),
    tags=['hottest pepper in the world', 'pepper x', 'scoville scale explained', 'what is the hottest pepper', 'carolina reaper',
          'scoville heat units', 'why is spicy food hot', 'capsaicin', 'why birds cant taste spicy', 'does milk help spicy food',
          'resiniferatoxin', 'hottest thing in the world', 'food science', 'science for kids', 'swirlverse'])
THINK = (5, 7)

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

# ---------------------------------------------------------------- pepper props
HOT = '#ff3b1f'; FIRE = '#ff7a1a'; YEL = '#ffd43b'; LEAF = '#3fae4a'; LEAFD = '#2a8a38'; SAND = '#f2c27a'
PK = {  # kind: (length, width, fill, shade, bumps, tail, profile)
    'bell': (175, 165, '#ff4a3a', '#d8302a', 0.10, 0.0, 'bell'),
    'jal': (300, 86, '#3f9e3c', '#2c7a2c', 0.0, 0.0, 'long'),
    'hab': (175, 140, '#ff8a1d', '#e06a0a', 0.12, 0.0, 'lantern'),
    'reaper': (230, 125, '#e0202a', '#b0141c', 0.16, 0.6, 'lantern'),
    'x': (235, 125, '#c8d43a', '#9aa82a', 0.2, 0.35, 'lantern'),
    'cut': (300, 230, '#3f9e3c', '#2c7a2c', 0.0, 0.0, 'long'),
    'chili': (200, 52, '#ff2d2d', '#c81c1c', 0.0, 0.0, 'long'),
}
def pepper(T, x, y, s=1.0, kind='jal', ang=0.0, t=0.0, face=False, cut=False, glowpith=0.0):
    Lp, Wd, col, sh, bump, tail, prof = PK[kind]; Lp *= s; Wd *= s
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    def wid(v):
        if prof == 'bell': w = math.sin(math.pi*(0.08 + 0.9*v))**0.35*(1 - 0.25*v)
        elif prof == 'long': w = (1 - v**1.8)*math.sin(math.pi/2*min(1, v*3 + 0.2))**0.5
        else: w = math.sin(math.pi*(0.06 + 0.94*v))**0.7*(1.08 - 0.5*v)
        return Wd/2*max(0.04, w)*(1 + bump*math.sin(v*math.pi*7))
    n = 26; right = []; left = []
    for i in range(n + 1):
        v = i/n; yy = Lp*v; xx = tail*Wd*0.6*(v**4)
        right.append(P(xx + wid(v), yy)); left.append(P(xx - wid(v)*(1 + 0.6*bump*math.sin(v*11)), yy))
    tipx = tail*Wd*0.6 + tail*Wd*0.5; pts = right + ([P(tipx, Lp*1.06)] if tail > 0 else [P(0, Lp*1.02)]) + left[::-1]
    T.shape(pts, col, shadow=sh, lw=max(4, 7*s))
    if cut:   # cutaway: inner walls + white pith + seeds
        inner = [P(wid(v)*0.72, Lp*v) for v in [i/20 for i in range(2, 19)]] + [P(-wid(v)*0.72, Lp*v) for v in [i/20 for i in range(18, 1, -1)]]
        T.shape(inner, '#fff2d0', lw=4)
        pith = [P(wid(v)*0.22, Lp*v) for v in [i/20 for i in range(1, 12)]] + [P(-wid(v)*0.22, Lp*v) for v in [i/20 for i in range(11, 0, -1)]]
        if glowpith > 0: X, Y = P(0, Lp*0.3); T.glow(X, Y, 60*s, '#ff3b1f', ((2.0, 0.25*glowpith), (1.3, 0.45*glowpith)))
        T.shape(pith, '#ffffff', lw=4)
        for j in range(7):
            sx, sy = P((-1)**j*wid(0.15 + j*0.07)*0.3, Lp*(0.15 + j*0.07)); T.shape(ellipse_pts(sx, sy, 11*s, 7*s, 10), '#f4dc8a', lw=3)
    elif face:
        ex, ey = P(0, Lp*0.32); bl = blinkf(t, 3.3)
        for dx in (-0.22, 0.22):
            X, Y = P(dx*Wd, Lp*0.3)
            if bl: T.stroke([(X - 10*s, Y), (X + 10*s, Y)], lw=6*s, col=INK)
            else: T.shape(ellipse_pts(X, Y, 15*s, 17*s, 12), '#ffffff', lw=4); T.dot(X + 3*s, Y + 2*s, 8*s, INK)
        a0 = P(-0.15*Wd, Lp*0.46); a1 = P(0, Lp*0.5); a2 = P(0.15*Wd, Lp*0.46); T.stroke([a0, a1, a2], lw=6*s, col=INK)
    # stem
    s0 = P(0, 0); s1 = P(-12*s, -28*s); s2 = P(10*s, -60*s)
    T.shape([P(-Wd*0.32, 8*s), P(0, -14*s), P(Wd*0.32, 8*s), P(0, 18*s)], LEAF, lw=5)
    T.stroke([s0, s1, s2], lw=14*s, col=LEAFD)
def flames(T, x, y, s=1.0, t=0.0, k=1.0, n=5):
    if k <= 0.02: return
    T.glow(x, y - 40*s*k, 90*s*k, '#ff7a1a', ((1.6, 0.12), (1.2, 0.2)))
    for i in range(n):
        dx = (i - (n - 1)/2)*42*s; h = (120 + 60*math.sin(t*9 + i*1.7))*s*k*(1 - abs(i - (n - 1)/2)/(n*0.9)); w = 30*s*k
        base = ellipse_pts(x + dx, y, w, w*0.9, 14, 0, math.pi)
        T.shape(base + [(x + dx + 6*math.sin(t*7 + i), y - h)], FIRE, lw=5)
        T.shape(ellipse_pts(x + dx, y, w*0.55, w*0.5, 10, 0, math.pi) + [(x + dx, y - h*0.55)], YEL, lw=3, line=False)
def drop(T, x, y, r, col='#6ec8ff'):
    T.shape(ellipse_pts(x, y, r, r, 16, 0, math.pi) + [(x - r*0.95, y - r*0.3), (x, y - r*2.2), (x + r*0.95, y - r*0.3)][::-1][::-1], col, lw=4)
def beaker(T, x, y, s=1.0, lvl=0.6, liq='#ffb3a0', lab=None, c=None):
    w = 120*s; h = 170*s
    T.shape([(x - w/2, y - h), (x + w/2, y - h), (x + w/2, y), (x - w/2, y)], '#e8f6ff', lw=6, alpha=0.55)
    if lvl > 0: T.shape([(x - w/2 + 6*s, y - h*lvl), (x + w/2 - 6*s, y - h*lvl), (x + w/2 - 6*s, y - 6*s), (x - w/2 + 6*s, y - 6*s)], liq, lw=4)
    T.stroke([(x - w/2, y - h), (x - w/2, y), (x + w/2, y), (x + w/2, y - h)], lw=7, col=INK)
    if lab and c: label(c, lab, x, y + 60*s, 50, '#ffffff', 0, 1.0)
def tongue(T, x, y, s=1.0, hot=0.0, t=0.0):
    col = mixc('#ff9fb0', '#ff3b3b', hot); my = y - 50*s
    T.shape(ellipse_pts(x, my, 200*s, 120*s, 36), '#5a1020', lw=8)
    T.shape(rect(x - 120*s, my - 112*s, 240*s, 40*s), '#ffffff', lw=4)
    T.shape(ellipse_pts(x, y + 50*s, 135*s, 130*s, 30), col, shadow=mixc('#f07a90', '#c81c1c', hot), lw=8)
    T.stroke([(x, y - 30*s), (x, y + 120*s)], lw=6*s, col=mixc('#e06a80', '#a01010', hot))
    T.stroke(ellipse_pts(x, my, 200*s, 120*s, 24, math.pi, 2*math.pi), lw=26*s, col='#ff6f8a')
    T.stroke(ellipse_pts(x, my, 200*s, 120*s, 24, 0.0, 0.45) , lw=26*s, col='#ff6f8a'); T.stroke(ellipse_pts(x, my, 200*s, 120*s, 24, math.pi - 0.45, math.pi), lw=26*s, col='#ff6f8a')
    if hot > 0.3: flames(T, x, y - 190*s, 0.9*s, t, (hot - 0.3)/0.7)
def machine(T, c, x, y, s, u):
    T.shape(rect(x - 380*s, y - 260*s, 760*s, 480*s), '#dfe6f2', shadow='#b8c2d4', lw=9)
    T.shape(rect(x - 300*s, y - 200*s, 440*s, 300*s), '#0d1a2a', lw=7)
    T.stroke([(x - 280*s, y + 70*s), (x + 120*s, y + 70*s)], lw=3, col='#3a5a7a')
    k = clamp(u/3.0); pts = []
    for i in range(int(80*k) + 2):
        v = i/80; px = x - 280*s + 400*s*v
        hgt = 230*s*math.exp(-((v - 0.62)/0.035)**2) + 70*s*math.exp(-((v - 0.3)/0.03)**2) + 30*s*math.exp(-((v - 0.82)/0.03)**2)
        pts.append((px, y + 70*s - hgt))
    if len(pts) > 1: T.stroke(pts, lw=5, col='#3dff6a')
    for i in range(4): T.dot(x + 250*s, y - 160*s + i*70*s, 20*s, ('#ff4a3a', '#ffd43b', '#3dff6a', '#4fd8ff')[i])
    T.stroke([(x - 380*s, y + 120*s), (x - 520*s, y + 120*s), (x - 520*s, y - 60*s)], lw=14*s, col='#8a94a8')
    beaker(T, x - 520*s, y - 60*s, 0.7*s, 0.5, '#ffb070')
    if k > 0.7: label(c, 'CAPSAICIN', x - 280*s + 400*s*0.62, y - 180*s, 40, '#3dff6a', 0, back((u - 2.2)/0.3, 1.4))
def molecule(T, x, y, s=1.0, t=0.0, col='#ff5a3a'):
    hexp = [(x - 120*s + 60*s*math.cos(a), y + 60*s*math.sin(a)) for a in [i*math.pi/3 + 0.5 for i in range(6)]]
    T.stroke(hexp + [hexp[0]], lw=10*s, col='#ffffff')
    chain = [(x - 60*s, y), (x + 10*s, y - 40*s), (x + 80*s, y), (x + 150*s, y - 40*s), (x + 220*s, y), (x + 290*s, y - 40*s)]
    T.stroke(chain, lw=10*s, col='#ffffff')
    for i, (px, py) in enumerate(hexp + chain[1:]):
        T.dot(px, py + 3*math.sin(t*4 + i), 20*s, (col, '#ffd43b', '#4fd8ff', '#ffffff')[i % 4])
def sensor(T, x, y, s=1.0, on=0.0, t=0.0):
    T.flat(rect(x - 520*s, y - 40*s, 1040*s, 80*s), '#ffcf9a', 0.9)
    for i in range(14): T.dot(x - 500*s + i*77*s, y - 40*s, 18*s, '#ffb070'); T.dot(x - 500*s + i*77*s, y + 40*s, 18*s, '#ffb070')
    col = mixc('#8a6ad8', '#ff3b1f', on)
    if on > 0: T.glow(x, y, 120*s, '#ff5a1a', ((2.0, 0.2*on), (1.3, 0.35*on)))
    T.shape([(x - 110*s, y - 150*s), (x - 25*s, y - 150*s), (x - 25*s, y - 40*s), (x - 55*s, y + 150*s), (x - 110*s, y + 150*s)], col, shadow=mixc('#6a4ab8', '#c81c1c', on), lw=7)
    T.shape([(x + 110*s, y - 150*s), (x + 25*s, y - 150*s), (x + 25*s, y - 40*s), (x + 55*s, y + 150*s), (x + 110*s, y + 150*s)], col, shadow=mixc('#6a4ab8', '#c81c1c', on), lw=7)
def key(T, x, y, s=1.0, col='#ff5a3a'):
    T.shape(ellipse_pts(x, y - 70*s, 42*s, 42*s, 20), col, lw=6); T.dot(x, y - 70*s, 14*s, '#ffffff')
    T.shape(rect(x - 12*s, y - 32*s, 24*s, 120*s), col, lw=5); T.shape(rect(x + 8*s, y + 50*s, 30*s, 16*s), col, lw=4)
def bird(T, x, y, s=1.0, t=0.0, flap=True, face=1, peck=0.0):
    f = face; wa = math.sin(t*14)*0.9 if flap else 0.15
    T.shape([(x - f*70*s, y), (x - f*170*s, y - 30*s), (x - f*165*s, y + 20*s)], '#7a5a40', lw=5)
    T.shape(ellipse_pts(x, y, 95*s, 60*s, 28), '#a8805a', shadow='#86603e', lw=7)
    T.shape(ellipse_pts(x + f*10*s, y + 20*s, 60*s, 32*s, 20), '#e8c9a0', lw=4)
    hx, hy = x + f*85*s, y - 50*s + 20*s*peck
    T.shape(ellipse_pts(hx, hy, 48*s, 44*s, 22), '#a8805a', lw=6)
    T.shape([(hx + f*38*s, hy - 6*s), (hx + f*100*s, hy + 22*s), (hx + f*36*s, hy + 12*s)], '#3a2a20', lw=4)
    T.shape(ellipse_pts(hx + f*12*s, hy - 10*s, 13*s, 13*s, 10), '#ffcf3a', lw=3); T.dot(hx + f*14*s, hy - 10*s, 6*s, INK)
    T.shape([(x - f*10*s, y - 20*s), (x - f*80*s, y - 20*s - 90*s*wa), (x + f*40*s, y - 10*s)], '#86603e', lw=6)
    if not flap:
        for lx in (-15, 20): T.stroke([(x + lx*s, y + 55*s), (x + lx*s, y + 95*s)], lw=5, col='#3a2a20')
def bush(T, x, y, s=1.0, t=0.0, n=9):
    for (dx, dy, r) in ((-120, -40, 110), (90, -50, 120), (0, -130, 120), (-30, 0, 120), (140, 20, 90), (-160, 30, 80)):
        T.shape(ellipse_pts(x + dx*s, y + dy*s, r*s, r*0.8*s, 22), '#4a9a3a', shadow='#357a2a', lw=6)
    R = random.Random(3)
    for i in range(n):
        px, py = x + R.uniform(-200, 200)*s, y + R.uniform(-180, 40)*s
        T.shape(ellipse_pts(px, py, 13*s, 18*s, 12), '#ff2d2d', shadow='#c81c1c', lw=4)
def desert(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#6ab8ff', '#ffd9a0', 1080)
    T.glow(1650, 200, 90, '#fff2b0', ((1.8, 0.18), (1.3, 0.3))); T.dot(1650, 200, 90, '#fff2b0')
    T.shape([(-100, 760), (500, 720), (1100, 770), (1600, 730), (2100, 760), (2100, 1300), (-100, 1300)], SAND, shadow='#d8a45a', lw=8)
    for (cx, cy, sc) in ((170, 720, 0.8), (1780, 720, 0.6)):
        T.shape(rect(cx - 30*sc, cy - 300*sc, 60*sc, 300*sc), '#5aa84c', lw=6); T.shape(rect(cx - 110*sc, cy - 200*sc, 40*sc, 100*sc), '#5aa84c', lw=5)
        T.shape(rect(cx - 110*sc, cy - 120*sc, 90*sc, 30*sc), '#5aa84c', lw=5)
DESERT = lambda T, t: desert(T, t)
def seed(T, x, y, r=16, broken=False):
    if broken:
        T.shape(ellipse_pts(x - r*0.6, y, r*0.7, r*0.5, 10, 0.3, math.pi + 0.3), '#e8d08a', lw=4); T.shape(ellipse_pts(x + r*0.6, y + 4, r*0.7, r*0.5, 10, math.pi, 2*math.pi), '#e8d08a', lw=4)
    else: T.shape(ellipse_pts(x, y, r, r*0.7, 14), '#f4dc8a', lw=4)
def sprout(T, x, y, k, s=1.0):
    if k <= 0.02: return
    h = 120*s*k; T.stroke([(x, y), (x, y - h)], lw=8*s, col=LEAFD)
    T.shape(ellipse_pts(x - 34*s*k, y - h, 34*s*k, 16*s*k, 12), LEAF, lw=4); T.shape(ellipse_pts(x + 34*s*k, y - h + 6, 34*s*k, 16*s*k, 12), LEAF, lw=4)
def glass(T, x, y, s=1.0, kind='water', lvl=0.75):
    w0, w1, h = 90*s, 70*s, 260*s
    col = '#ffffff' if kind == 'milk' else '#8ad8ff'
    T.shape([(x - w0, y - h), (x + w0, y - h), (x + w1, y), (x - w1, y)], '#e8f6ff', lw=6, alpha=0.5)
    yl = y - h*lvl; wl = w1 + (w0 - w1)*lvl
    T.shape([(x - wl + 6, yl), (x + wl - 6, yl), (x + w1 - 6, y - 6), (x - w1 + 6, y - 6)], col, shadow='#e0e4ec' if kind == 'milk' else '#5ab8e8', lw=5)
    T.stroke([(x - w0, y - h), (x - w1, y), (x + w1, y), (x + w0, y - h)], lw=7, col=INK)
def blob(T, x, y, r, col='#ffd43b'): T.shape(ellipse_pts(x, y, r, r*0.75, 14), col, shadow='#e0a820', lw=4)
def casein(T, x, y, s=1.0, t=0.0, grab=0.0):
    for i in range(8):
        a = i*math.pi/4 + 0.2*math.sin(t*3 + i); L_ = 110*s
        T.stroke([(x, y), (x + L_*math.cos(a), y + L_*math.sin(a))], lw=12*s, col='#f0f0ff')
        if grab > 0 and i % 2 == 0: blob(T, x + L_*math.cos(a), y + L_*math.sin(a), 22*s*grab, '#ff5a3a')
    T.shape(ellipse_pts(x, y, 70*s, 70*s, 26), '#ffffff', shadow='#dfe0f0', lw=7)
    T.dot(x - 22*s, y - 10*s, 9*s, INK); T.dot(x + 22*s, y - 10*s, 9*s, INK); T.stroke([(x - 20*s, y + 18*s), (x, y + 28*s), (x + 20*s, y + 18*s)], lw=5*s, col=INK)
def spurge(T, x, y, s=1.0, t=0.0, glow_=0.0):
    if glow_ > 0: T.glow(x, y - 200*s, 260*s, '#ff3b1f', ((1.7, 0.15*glow_), (1.2, 0.25*glow_)))
    T.shape(ellipse_pts(x, y + 20*s, 330*s, 60*s, 30), '#b8865a', lw=6)
    for i, (dx, hh) in enumerate(((-230, 230), (-150, 330), (-70, 280), (10, 380), (90, 300), (170, 350), (250, 240))):
        cx = x + dx*s; top = y - hh*s
        T.shape([(cx - 34*s, y), (cx - 34*s, top + 30*s), (cx, top), (cx + 34*s, top + 30*s), (cx + 34*s, y)], '#6fb070', shadow='#4f8a50', lw=6)
        T.stroke([(cx, top + 20*s), (cx, y - 10*s)], lw=4, col='#4f8a50')
        for j in range(int(hh/55)): T.dot(cx - 34*s, top + 50*s + j*55*s, 5*s, '#7a4a2a'); T.dot(cx + 34*s, top + 70*s + j*55*s, 5*s, '#7a4a2a')
        if i % 2 == 0: T.dot(cx, top - 6*s, 12*s, '#ffd43b')
def glove(T, x, y, s=1.0, col='#4fa8ff'):
    T.shape([(x - 80*s, y + 120*s), (x - 90*s, y - 40*s), (x + 90*s, y - 40*s), (x + 80*s, y + 120*s)], col, shadow='#2a7ad8', lw=7)
    for i in range(4): T.shape(rect(x - 85*s + i*44*s, y - 160*s + abs(i - 1.5)*18*s, 38*s, 130*s), col, lw=6)
    T.shape([(x + 85*s, y + 10*s), (x + 150*s, y - 70*s), (x + 175*s, y - 45*s), (x + 100*s, y + 60*s)], col, lw=6)
def lab(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#ffe9c8', '#f2cfa0', 1080)
    T.shape(rect(-100, 700, 2200, 600), '#a8744a', shadow='#86583a', lw=8); T.flat(rect(-100, 700, 2200, 24), '#c8946a')
LAB = lambda T, t: lab(T, t)
def kitchen(T, t): room(T, t)
def heat_ladder(T, c, t, u, n, d=0.25, hl=None):
    rows = (('BELL PEPPER', 0, '0', 'bell'), ('JALAPENO', 8000, '2,000-8,000', 'jal'), ('HABANERO', 350000, '100,000-350,000', 'hab'),
            ('CAROLINA REAPER', 1.64e6, '~1.64 MILLION', 'reaper'), ('PEPPER X', 2.69e6, '~2.69 MILLION', 'x'), ('PURE CAPSAICIN', 16e6, '~16 MILLION', None))
    for i, (nm, v, txt, kind) in enumerate(rows):
        yy = 880 - i*128; k = 1.0 if i < n - 1 else (back((u - d)/0.3, 1.4) if i == n - 1 else 0.0)
        col = mixc('#7dff9a', '#ff2d2d', i/5)
        T.shape(rect(560, yy - 46, 1200, 92), '#1a1638', lw=5)
        if k <= 0.02:
            label(c, '?', 300, yy, 70, '#6a4a9a', 0, 1.0); continue
        L_ = 60 + 1140*(math.log10(v + 1)/math.log10(16e6 + 1))*ease((u - d)/0.7 if i == n - 1 else 1.0)
        T.shape(rect(560, yy - 40, max(10, L_), 80), col, lw=5)
        if kind:
            pepper(T, 150, yy - 38, 0.42, kind, 0.0) if kind != 'jal' else pepper(T, 70, yy, 0.42, kind, -1.45)
        else:
            T.shape(ellipse_pts(150, yy, 40, 40, 16), '#ffffff', lw=5); T.shape(ellipse_pts(150, yy, 22, 22, 12), '#ff5a3a', lw=3)
        label(c, nm, 380, yy - 4, 46 if len(nm) > 12 else 52, '#ffffff', 0, k)
        label(c, txt, 560 + max(10, L_) - (0 if L_ < 700 else 0) + (150 if L_ < 700 else -10) - (0 if L_ < 700 else len(txt)*13), yy, 46, '#ffffff', 0, k)
    label(c, 'SCOVILLE HEAT UNITS (LOG SCALE)', 1160, 140, 52, GOLD, 0, 1.0)
    if hl is not None: T.stroke(rect(552, 880 - hl*128 - 54, 1216, 108) + [(552, 880 - hl*128 - 54)], lw=8, col=GOLD, alpha=0.6 + 0.4*math.sin(t*8))

# ---------------------------------------------------------------- 1 cold open
def sh_o1(T, t, t0):
    u = t - t0 + 1.2; c = T.c; WARM(T, t)
    flames(T, 960, 820, 1.6, t, 1.0, 7); pepper(T, 960, 300, 1.45, 'x', 0.18, t, face=True)
    label(c, '2,700,000', 960, 150, 150, YEL, -0.02, 1.0); label(c, 'HEAT UNITS!', 960, 960, 90, '#ffffff', 0.02, 1.0)
sh_o2 = lambda T, t, t0: kiko_r(lambda T, t, u: (flames(T, 1520, 560, 0.7, t), pepper(T, 1520, 330, 0.7, 'x', 0.2, t, face=True)), '2.7 MILLION?!', YEL, brow=1.0, sm=-0.6, o=0.8, er=54, sweat=1, look=(0.6, -0.3))(T, t, t0)
def sh_o3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    T.glow(1300, 520, 300, '#ff3b1f', ((1.6, 0.12 + 0.05*math.sin(t*4)), (1.2, 0.2)))
    T.flat([(1300 - 260, 800), (1300 + 260, 800), (1300 + 200, 300), (1300 - 200, 300)], '#000000', 0.0)
    for dx, hh in ((-150, 330), (-60, 430), (30, 380), (120, 460), (200, 300)): T.shape(rect(1300 + dx - 34, 800 - hh, 68, hh), '#141020', lw=6)
    label(c, '?', 1300, 470, 220, '#ff5a3a', 0.05*math.sin(t*3), 1.0)
    pepper(T, 420, 360, 0.9, 'x', 0.15, t); label(c, 'PEPPER X', 420, 820, 64, YEL, 0, 1.0)
    pop(c, u, 'THOUSANDS OF TIMES HOTTER', 960, 130, 84, '#ffffff', 0.4); stamp(c, u, 'NOT A PEPPER', 2.6, 1300, 900, 70, RED, -0.05)
sh_o4 = card3("BY THE END, YOU'LL KNOW...", [
    ('HOW IT\'S MEASURED', GOLD, lambda T, a, x, y: (beaker(T, x - 90, y + 150, 1.0, 0.55, '#ffb3a0'), beaker(T, x + 90, y + 150, 1.0, 0.85, '#ffe0d8'), drop(T, x, y - 120, 30, '#ff5a3a'))),
    ('WHY SPICY BURNS', HOT, lambda T, a, x, y: tongue(T, x, y + 60, 1.1, 0.9, a)),
    ('BIRDS DON\'T CARE', SKYB, lambda T, a, x, y: (bird(T, x - 40, y + 60, 1.2, a, False, 1, max(0, math.sin(a*4))), pepper(T, x + 140, y + 110, 0.3, 'chili', 1.2)))], 1.3, DARK)
def sh_o5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    glass(T, 640, 800, 1.3, 'water'); glass(T, 1280, 800, 1.3, 'milk')
    label(c, '?', 640, 330, 150, SKYB, 0.05*math.sin(t*3), 1.0); label(c, '?', 1280, 330, 150, '#ffffff', -0.05*math.sin(t*3), 1.0)
    pop(c, u, 'THE DRINK THAT PUTS OUT THE FIRE', 960, 140, 78, GOLD, 0.3)
sh_o6 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), room(T, t)), "LET'S GO!", GOLD, lambda T, t, u: glass(T, 560, 860, 1.3, 'milk'), ty=230, tx=560, sm=0.9, brow=0.8, armF=((-260, -160), 0), look=(-0.8, -0.2))

# ---------------------------------------------------------------- 2 quick answer
def sh_q1(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    flames(T, 960, 900, 1.3, t, ease(u/0.8), 7); pepper(T, 960, 300 + 20*math.sin(t*2), 1.4, 'x', 0.1, t, face=True)
    pop(c, u, 'PEPPER X', 960, 150, 150, YEL, 0.3); stamp(c, u, '#1 HOTTEST', 1.4, 1550, 560, 90, RED, -0.1)
def sh_q2(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    v = int(2693000*ease((u - 0.3)/3.0)); label(c, f'{v:,}', 960, 470, 190, YEL, 0, 1.0)
    pop(c, u, 'WORLD RECORD  \u2022  2023', 960, 160, 96, '#ffffff', 0.2); pop(c, u, 'SCOVILLE HEAT UNITS (AVERAGE)', 960, 700, 68, GOLD, 1.0)
    pepper(T, 300, 760, 0.6, 'x', -0.3, t); pepper(T, 1620, 760, 0.6, 'x', 0.3, t)
def sh_q3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    k1 = ease((u - 0.4)/1.0); k2 = ease((u - 1.6)/1.0)
    T.shape(rect(560, 860 - 600*k1*(1.64/2.69), 300, max(4, 600*k1*(1.64/2.69))), '#e0202a', lw=7); T.shape(rect(1060, 860 - 600*k2, 300, max(4, 600*k2)), '#c8d43a', lw=7)
    pepper(T, 710, 140 + 600*(1 - 1.64/2.69) - 10, 0.45, 'reaper', 0.0) if k1 > 0.95 else None
    pepper(T, 1210, 60, 0.45, 'x', 0.0) if k2 > 0.95 else None
    label(c, 'REAPER', 710, 930, 64, '#ff8a8a', 0, 1.0); label(c, 'PEPPER X', 1210, 930, 64, YEL, 0, 1.0)
    pop(c, u, '~1.64 M', 710, 860 - 600*(1.64/2.69) - 40 if False else 520, 70, '#ffffff', 1.2); pop(c, u, '~2.69 M', 1210, 420, 70, '#ffffff', 2.4)
    pop(c, u, 'THE OLD CHAMP', 300, 300, 64, '#ffffff', 0.4)
sh_q4 = lambda T, t, t0: kiko_r(lambda T, t, u: (pepper(T, 1440, 330, 0.5, 'reaper', -0.1), pepper(T, 1620, 300, 0.6, 'x', 0.1, t, face=True)), 'WAY HOTTER!', YEL, brow=0.9, sm=0.7, o=0.5, look=(0.6, -0.3))(T, t, t0)
def sh_q5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#7fd8ff', '#d8f4ff', 1080)
    T.shape([(-100, 760), (2100, 740), (2100, 1300), (-100, 1300)], '#8a5a3a', lw=8)
    for i in range(5): bush(T, 220 + i*370, 700, 0.55, t, 6)
    pepper(T, 700, 300, 0.7, 'reaper', -0.2); pepper(T, 1220, 300, 0.7, 'x', 0.2)
    T.stroke([(800, 400), (1120, 400)], lw=8, col=INK); pop(c, u, 'SAME GROWER', 960, 130, 100, GOLD, 0.4); pop(c, u, 'SOUTH CAROLINA, USA', 960, 880, 70, '#ffffff', 1.2)
def sh_q6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.shape(rect(1000, 860 - 600, 260, 600), '#c8d43a', lw=7); label(c, '~2,690,000', 1130, 210, 60, YEL, 0, 1.0)
    k = ease((u - 0.6)/0.6); T.shape(rect(620, 860 - max(6, 600*8000/2.69e6)*k - 2, 260, max(6, 600*8000/2.69e6)*k + 2), '#3f9e3c', lw=7)
    pepper(T, 750, 560, 0.75, 'jal', 1.3, t, face=True)
    label(c, 'JALAPENO', 750, 930, 64, MINT, 0, 1.0); label(c, 'PEPPER X', 1130, 930, 64, YEL, 0, 1.0)
    pop(c, u, '2,000 - 8,000', 750, 330, 72, '#ffffff', 1.0); pop(c, u, 'TINY!', 450, 760, 90, PINK, 1.8)
sh_q7 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, 'SHU = ?', 1520, 380, 100, GOLD, 0.05*math.sin(t*3), 1.0), 'WHAT IS IT?', GOLD, brow=1.0, sm=-0.2, o=0.5, look=(0.6, -0.5))(T, t, t0)

# ---------------------------------------------------------------- 3 Scoville
def sh_s1(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    T.shape(rect(260, 180, 420, 440), '#fff8ec', lw=8); T.flat(rect(260, 180, 420, 100), '#ff4a3a')
    label(c, '1912', 470, 450, 170, RED, 0, back((u - 0.2)/0.3, 1.5))
    beaker(T, 1100, 690, 1.1, 0.5, '#ffb070'); pepper(T, 1350, 600, 0.45, 'chili', 1.4)
    pop(c, u, 'WILBUR SCOVILLE', 1160, 260, 80, '#ffffff', 0.8); pop(c, u, 'PHARMACIST', 1160, 360, 60, '#ffe8c8', 1.2)
def sh_s2(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    for i, kind in enumerate(('bell', 'jal', 'hab', 'chili')): pepper(T, 360 + i*250, 520 - (60 if kind in ('jal', 'chili') else 0), 0.6, kind, 1.3 if kind in ('jal', 'chili') else 0.0)
    label(c, '?', 1600, 520, 200, '#ffffff', 0.05*math.sin(t*3), 1.0)
    pop(c, u, 'HOW HOT IS A PEPPER?', 960, 140, 100, '#ffffff', 0.3)
def sh_s3(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    beaker(T, 600, 690, 1.4, 0.4, '#ff8a6a'); k = ease((u - 0.6)/1.2)
    beaker(T, 1000, 690, 1.4, 0.4 + 0.4*k, mixc('#ff8a6a', '#ffd8cc', k))
    for i in range(3): drop(T, 1000, 280 + ((u*300 + i*120) % 360), 18, '#ffffff')
    label(c, 'PEPPER EXTRACT', 600, 790, 52, '#ffe8c8', 0, 1.0); label(c, '+ SUGAR WATER', 1000, 790, 52, '#ffe8c8', 0, 1.0)
    kiko_at(T, t, 1480, 1120, 0.5, face=-1, look=(-0.6, -0.2)); nova_at(T, t, 1720, 1130, 0.5, face=-1, look=(-0.6, -0.2))
    pop(c, u, 'TASTERS!', 1620, 400, 80, PINK, 1.6)
    pop(c, u, 'THE SUGAR-WATER TEST', 960, 130, 96, '#ffffff', 0.2)
def sh_s4(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    n = 1 + int(clamp(u/3.6)*5)
    for i in range(n): beaker(T, 260 + i*280, 690, 0.95, 0.6, mixc('#ff6a4a', '#fff0ea', i/5))
    lbl = ('x1', 'x10', 'x100', 'x1,000', 'x10,000', 'x100,000')[n - 1]
    label(c, lbl, 960, 330, 160, RED, 0, 1.0)
    pop(c, u, 'STILL HOT? DILUTE AGAIN!', 960, 130, 96, '#ffffff', 0.2)
sh_s5 = lambda T, t, t0: kiko_r(lambda T, t, u: (tongue(T, 1520, 420, 0.6, 1.0, t)), 'SPICIEST JOB!', RED, brow=1.0, sm=-0.8, o=0.9, er=56, sweat=1, look=(0.6, -0.3))(T, t, t0)
def sh_s6(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    beaker(T, 700, 720, 1.6, 0.85, '#fff4f0'); tongue(T, 1300, 520, 0.9, max(0, 0.8 - u*0.4), t)
    pop(c, u, 'NO HEAT LEFT?', 960, 130, 100, '#ffffff', 0.2); stamp(c, u, 'COUNT THE DILUTIONS', 2.0, 960, 900, 66, RED, -0.03)
def sh_s7(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    drop(T, 360, 560, 50, '#ff3b1f'); label(c, '1 DROP', 360, 720, 64, '#ff8a6a', 0, 1.0)
    k = int(1000*ease((u - 0.5)/2.0))
    for i in range(k): T.dot(700 + (i % 50)*22, 300 + (i // 50)*24, 8, '#6ec8ff')
    label(c, '= 1,000 HEAT UNITS', 1250, 860, 80, GOLD, 0, back((u - 2.6)/0.3, 1.4))
    pop(c, u, '1 DROP + 1,000 DROPS OF WATER', 960, 130, 80, '#ffffff', 0.2)
def sh_s8(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    n = int(240*ease((u - 0.3)/3.0))
    for i in range(n): beaker(T, 120 + (i % 40)*43, 900 - (i // 40)*62, 0.25, 0.7, '#6ec8ff')
    pepper(T, 960, 300, 0.75, 'x', 0.0, t, face=True); flames(T, 960, 300, 0.6, t)
    pop(c, u, 'MILLIONS OF DILUTIONS...', 960, 110, 90, '#ffffff', 0.2); pop(c, u, '...STILL BURNS!', 960, 620, 90, RED, 2.6)
sh_s9 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#5a2a1f', '#6e3a2c')), 'NOT PLAYING AROUND', RED, lambda T, t, u: (flames(T, 600, 760, 1.0, t), pepper(T, 600, 380, 0.9, 'x', 0.1, t, face=True)), ty=180, tx=620, sm=-0.4, brow=1.0, o=0.6, sweat=1)

# ---------------------------------------------------------------- 4 HPLC
def sh_h1(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    tongue(T, 560, 520, 1.1, 0.15, t); tongue(T, 1360, 520, 1.1, 1.0, t)
    pop(c, u, 'MILD', 560, 830, 90, MINT, 0.5); pop(c, u, 'FIRE!', 1360, 830, 90, RED, 1.2)
    pop(c, u, 'EVERY TONGUE IS DIFFERENT', 960, 130, 90, '#ffffff', 0.2)
def sh_h2(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t); machine(T, c, 1050, 560, 1.0, u)
    pop(c, u, 'H P L C', 1050, 140, 130, GOLD, 0.4)
sh_h3 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, 'CHROMA-?', 1500, 380, 80, GOLD, 0.05*math.sin(t*3), 1.0), 'CHROMA-WHAT?', SKYB, brow=1.0, sm=-0.3, o=0.6, look=(0.6, -0.4))(T, t, t0)
def sh_h4(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t); machine(T, c, 960, 600, 1.25, u)
    pop(c, u, 'IT MEASURES THE CAPSAICIN', 960, 120, 90, '#ffffff', 0.3)
def sh_h5(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    molecule(T, 820, 470, 1.6*back((u - 0.2)/0.4, 1.3) + 0.01, t)
    pop(c, u, 'CAPSAICIN', 960, 140, 130, HOT, 0.3); pop(c, u, 'THE MOLECULE THAT MAKES PEPPERS HOT', 960, 830, 64, '#ffffff', 1.0)
def sh_h6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    T.glow(960, 520, 160, '#ffffff', ((1.8, 0.12), (1.3, 0.2)))
    for i in range(6):
        a = i*1.05 + 0.2*math.sin(t); T.shape(star(960 + 120*math.cos(a), 540 + 90*math.sin(a), 60, 26, 6, a), '#f8f4ff', lw=5)
    T.shape(star(960, 520, 110, 46, 6, t*0.2), '#ffffff', lw=6)
    v = int(16000000*ease((u - 0.5)/2.0)); label(c, f'{v:,}', 960, 830, 140, YEL, 0, 1.0)
    pop(c, u, 'PURE CAPSAICIN', 960, 140, 110, '#ffffff', 0.2)
sh_h7 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#121228', '#1c1c3a')), 'ALMOST 6x PEPPER X!', YEL,
               lambda T, t, u: [pepper(T, 200 + (i % 3)*210, 300 + (i // 3)*330, 0.5, 'x', 0.0) for i in range(min(6, int(u*3) + 1))], ty=900, tx=560, sm=0.6, brow=1.0, o=0.6, er=54)

# ---------------------------------------------------------------- 5 ladder
def sh_l1(T, t, t0): u = t - t0; heat_ladder(T, T.c, t, u, 0); pop(T.c, u, 'THE HEAT LADDER', 960, 60, 90, '#ffffff', 0.1)
def mkl(n, hl=None):
    def f(T, t, t0): u = t - t0; BLUE(T, t); heat_ladder(T, T.c, t, u, n, 0.25, hl)
    return f
def sh_l1(T, t, t0): u = t - t0; BLUE(T, t); heat_ladder(T, T.c, t, u, 0)
sh_l2 = mkl(1); sh_l3 = mkl(2); sh_l4 = mkl(3)
sh_l5 = lambda T, t, t0: kiko_r(lambda T, t, u: (flames(T, 1520, 560, 0.6, t), pepper(T, 1520, 360, 0.7, 'hab', 0.1, t, face=True)), 'SWEATING!', FIRE, brow=1.0, sm=-0.6, o=0.7, er=54, sweat=1, look=(0.6, -0.3))(T, t, t0)
sh_l6 = mkl(4); sh_l7 = mkl(5); sh_l8 = mkl(6, 5)

# ---------------------------------------------------------------- 6 not a taste
def sh_p1(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); tongue(T, 960, 520, 1.4, 0.7 + 0.3*math.sin(t*3), t)
    pop(c, u, 'THE WEIRDEST PART...', 960, 130, 100, GOLD, 0.2); stamp(c, u, 'SPICY IS NOT A TASTE', 1.8, 960, 900, 80, RED, -0.04)
def sh_p2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i, (nm, col) in enumerate((('SWEET', PINK), ('SALTY', '#ffffff'), ('SOUR', MINT), ('BITTER', ORNG), ('UMAMI', LILAC))):
        k = back((u - 0.2 - i*0.45)/0.3, 1.4)
        if k > 0.02: poll_chip(c, 360 + (i % 3)*600, 330 + (i // 3)*190, nm, '#2a2a5a', k); T.dot(220 + (i % 3)*600, 330 + (i // 3)*190, 0)
    k = back((u - 2.6)/0.3, 1.4)
    if k > 0.02: poll_chip(c, 1260, 520, 'SPICY', '#c81c1c', k)
    stamp(c, u, 'NOT A TASTE!', 3.2, 1260, 800, 80, RED, -0.06)
    pop(c, u, 'THE 5 TASTES', 960, 130, 100, GOLD, 0.1)
def sh_p3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); sensor(T, 960, 600, 1.0, 0.0, t)
    flames(T, 960, 380, 0.8, t, 0.5 + 0.5*math.sin(t*2)**2)
    pop(c, u, 'HEAT SENSORS IN YOUR MOUTH', 960, 130, 90, '#ffffff', 0.2); pop(c, u, 'WARN YOU ABOUT BURNS', 960, 900, 72, GOLD, 1.4)
def sh_p4(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); k = ease((u - 0.3)/1.6); on = ease((u - 1.9)/0.4)
    sensor(T, 960, 600, 1.0, on, t); key(T, 960, 160 + 390*k, 1.0)
    label(c, 'CAPSAICIN', 1250, 170 + 390*k, 56, HOT, 0, 1.0)
    pop(c, u, 'KEY  +  LOCK', 960, 110, 100, GOLD, 0.2); stamp(c, u, 'SWITCHED ON!', 2.1, 960, 940, 74, RED, -0.04)
def sh_p5(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    brain(T, 700, 520, 1.3, 0.0, t); flash_k = (math.sin(t*12) > 0)
    T.glow(700, 520, 200, '#ff2d2d', ((1.6, 0.2 if flash_k else 0.05), (1.2, 0.3 if flash_k else 0.1)))
    label(c, 'FIRE!', 700, 230, 140, RED, 0.04*math.sin(t*9), back((u - 0.3)/0.3, 1.5))
    T.shape(rect(1280, 380, 360, 420), '#dfe8f2', shadow='#b8c2d4', lw=8); pepper(T, 1460, 470, 0.55, 'chili', 1.4)
    for i in range(5): T.dot(1320 + i*70, 360, 10, '#bfeaff')
    pop(c, u, 'FRIDGE-COLD PEPPER', 1460, 870, 60, SKYB, 1.4)
sh_p6 = lambda T, t, t0: kiko_r(lambda T, t, u: (brain(T, 1520, 400, 0.45, 0.0, t), label(T.c, '!', 1640, 300, 110, RED, 0, 1.0)), 'TRICKED?! RUDE!', RED, brow=-0.8, sm=-0.4, look=(0.6, -0.3))(T, t, t0)
def sh_p7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); sensor(T, 960, 640, 0.9, 0.7 + 0.3*math.sin(t*4), t); key(T, 960, 560, 0.9)
    pop(c, u, 'TRPV1', 960, 170, 150, HOT, 0.2)
    k = back((u - 2.2)/0.3, 1.4)
    if k > 0.02:
        T.shape(ellipse_pts(1560, 330, 120*k, 120*k, 30), '#ffd43b', shadow='#e0a820', lw=8); label(c, '2021', 1560, 330, 70*k, INK, 0, 1.0, 'Luckiest Guy', 4)
        pop(c, u, 'NOBEL PRIZE', 1560, 500, 64, GOLD, 2.4)
def sh_p8(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    tongue(T, 560, 540, 1.0, 1.0, t); label(c, 'NERVES: BURN!', 560, 880, 70, RED, 0, 1.0)
    thermo_k = 1.0
    T.shape(rect(1330, 250, 90, 520), '#ffffff', lw=8); T.shape(ellipse_pts(1375, 800, 80, 80, 26), '#4fd8ff', lw=8); T.flat(rect(1350, 560, 50, 230), '#4fd8ff')
    label(c, 'REAL TEMP: NORMAL', 1375, 940, 60, SKYB, 0, 1.0)
    stamp(c, u, 'NO REAL FIRE', 1.6, 960, 160, 90, MINT, -0.04)
sh_p9 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#3a1f5a', '#4c2e72')), 'FAKE FIRE ALARM!', RED,
               lambda T, t, u: (T.shape(ellipse_pts(560, 520, 170, 170, 30), '#ff2d2d', shadow='#c81c1c', lw=9), T.glow(560, 520, 170, '#ff2d2d', ((1.6, 0.25 if math.sin(t*10) > 0 else 0.05), (1.2, 0.3))),
                                label(T.c, 'ALARM', 560, 520, 70, '#ffffff', 0, 1.0)), ty=860, tx=560, sm=0.8, brow=0.9, o=0.5)

# ---------------------------------------------------------------- 7 birds
sh_b1 = lambda T, t, t0: kiko_r(lambda T, t, u: bush(T, 1520, 450, 0.45, t), 'WHY BURN US?', GOLD, brow=-0.5, sm=-0.3, look=(0.6, -0.3))(T, t, t0)
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; DESERT(T, t); bush(T, 960, 640, 1.2, t, 14)
    pop(c, u, 'ARIZONA DESERT', 960, 130, 110, '#ffffff', 0.2); pop(c, u, 'WILD CHILI PEPPERS', 960, 900, 76, '#ffe8c8', 1.0)
def sh_b3(T, t, t0):
    u = t - t0; c = T.c; DESERT(T, t); bush(T, 1250, 640, 0.9, t)
    mx = 700 - 260*ease((u - 1.0)/1.2); mouse(T, mx, 800, 0.7, t); mouse(T, mx - 330, 830, 0.55, t + 1)
    stamp(c, u, 'NO THANKS!', 1.2, 520, 520, 80, RED, -0.08)
    pop(c, u, 'MICE + PACK RATS STAY AWAY', 960, 130, 84, '#ffffff', 0.2)
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    mouse(T, 560, 640, 1.0, t)
    for i in range(6): seed(T, 1100 + i*120, 640, 26, broken=u > 1.0 + i*0.15)
    k = back((u - 2.0)/0.3, 1.4)
    if k > 0.02: T.stroke([(1060, 520), (1780, 760)], lw=14, col=RED); T.stroke([(1060, 760), (1780, 520)], lw=14, col=RED)
    pop(c, u, 'CHEWED SEEDS CAN\'T GROW', 960, 130, 90, '#ffffff', 0.2)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; DESERT(T, t); bush(T, 1150, 640, 1.0, t)
    bird(T, 760, 520, 1.3, t, False, 1, max(0, math.sin(t*6))); bird(T, 1500, 380, 0.9, t, True, -1)
    pop(c, u, 'BIRDS: YUM!', 960, 130, 110, GOLD, 0.2)
def sh_b6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); sensor(T, 1120, 640, 0.85, 0.0, t); key(T, 1120, 300 + 120*ease(u/1.0), 0.85)
    bird(T, 380, 520, 1.2, t, False, 1)
    label(c, 'BARELY REACTS', 1120, 950, 70, SKYB, 0, 1.0)
    pop(c, u, "BIRDS DON'T FEEL THE BURN", 960, 120, 90, '#ffffff', 0.2)
def sh_b7(T, t, t0):
    u = t - t0; c = T.c; DESERT(T, t); bx = 200 + 1400*clamp(u/4.0); bird(T, bx, 300 + 30*math.sin(u*3), 0.9, t, True, 1)
    for i in range(4):
        sx = 450 + i*330
        if bx > sx:
            dy = clamp((bx - sx)/200); seed(T, sx, 330 + 420*dy, 14)
            sprout(T, sx, 760, ease((bx - sx - 250)/300), 1.0)
    pop(c, u, 'WHOLE SEEDS, FAR AWAY', 960, 130, 96, '#ffffff', 0.2)
sh_b8 = kclose(DESERT, 'BIRDS WELCOME!', MINT, lambda T, t, u: (T.shape(rect(320, 360, 520, 300), '#fff2d8', lw=8), T.stroke([(580, 660), (580, 840)], lw=18, col='#8a5a3a'),
                                                              label(T.c, 'BIRDS: YES', 580, 450, 70, '#2a8a38', 0, 1.0), label(T.c, 'MICE: NO', 580, 570, 70, '#c81c1c', 0, 1.0)), ty=180, tx=580, sm=1.0, brow=0.8)
def sh_b9(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); pepper(T, 960, 250, 1.9, 'cut', 0.0, t, cut=ease((u - 0.6)/0.3) > 0.5)
    pop(c, u, 'BONUS FACT', 960, 120, 100, GOLD, 0.2); stamp(c, u, 'NOT THE SEEDS!', 1.8, 1450, 600, 80, RED, -0.08)
def sh_b10(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); pepper(T, 960, 250, 1.9, 'cut', 0.0, t, cut=True, glowpith=ease((u - 0.4)/0.8))
    arrowh(T, 1450, 420, 1060, 420, GOLD, 12, ease((u - 0.8)/0.5))
    pop(c, u, 'THE WHITE PITH', 1550, 500, 80, '#ffffff', 1.0); pop(c, u, 'MOST OF THE HEAT', 960, 120, 100, GOLD, 0.2)

# ---------------------------------------------------------------- 8 cooling
sh_c1 = lambda T, t, t0: kiko_r(lambda T, t, u: glass(T, 1520, 560, 0.8, 'water'), 'QUICK, WATER!', SKYB, brow=1.0, sm=-0.8, o=0.9, er=56, sweat=1, look=(0.6, -0.3))(T, t, t0)
def sh_c2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); glass(T, 960, 880, 2.2, 'water', 0.85)
    for i in range(9):
        x = 820 + (i % 3)*140 + 30*math.sin(t*2 + i); y = 420 + (i // 3)*120 + 20*math.cos(t*2 + i); blob(T, x, y, 34, '#ff5a3a')
    stamp(c, u, "DOESN'T MIX!", 1.0, 1300, 560, 66, RED, -0.08)
    pop(c, u, 'WATER + CAPSAICIN', 960, 110, 96, '#ffffff', 0.2)
def sh_c3(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    T.shape(ellipse_pts(860, 560, 330, 240, 40), '#6a7080', shadow='#4a5060', lw=9); T.shape(rect(1180, 520, 460, 80), '#3a3a4a', lw=8)
    for i in range(6): blob(T, 760 + (i % 3)*110 + 60*math.sin(t*3 + i), 500 + (i // 3)*110, 34)
    for i in range(4): drop(T, 700 + i*120, 200 + ((u*400 + i*90) % 300), 18, '#6ec8ff')
    pop(c, u, 'LIKE A GREASY PAN', 960, 110, 100, GOLD, 0.2); pop(c, u, 'IT JUST SLIDES AROUND', 960, 900, 72, '#ffffff', 1.4)
def sh_c4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t); glass(T, 360, 900, 1.4, 'milk')
    casein(T, 1150, 520, 1.6, t, ease((u - 1.2)/0.8))
    pop(c, u, 'CASEIN', 1150, 160, 130, '#ffffff', 0.4); pop(c, u, 'GRABS THE CAPSAICIN!', 1150, 880, 76, GOLD, 1.6)
def sh_c5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    glass(T, 640, 840, 1.5, 'milk', 0.75); glass(T, 1280, 840, 1.5, 'milk', 0.75)
    label(c, 'FAT-FREE', 640, 940, 64, SKYB, 0, 1.0); label(c, 'FULL-FAT', 1280, 940, 64, GOLD, 0, 1.0)
    pop(c, u, '=', 960, 640, 180, '#ffffff', 1.4); pop(c, u, '2024 STUDY', 960, 120, 100, GOLD, 0.2); pop(c, u, 'THE PROTEIN MATTERS', 960, 280, 72, MINT, 2.4)
sh_c6 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), room(T, t)), 'FIRE TRUCK!', RED, lambda T, t, u: (glass(T, 560, 860, 1.3, 'milk'), tongue(T, 560, 330, 0.5, max(0, 0.9 - u*0.4), t)), ty=180, tx=560, sm=1.0, brow=0.8)
def sh_c7(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); glove(T, 600, 600, 1.4); pepper(T, 1250, 330, 0.9, 'reaper', 0.3)
    k = back((u - 1.6)/0.3, 1.3)
    if k > 0.02:
        T.shape(ellipse_pts(1550, 760, 110*k, 60*k, 24), '#ffffff', lw=7); T.dot(1550, 760, 34*k, INK); T.stroke([(1420, 680), (1680, 840)], lw=14, col=RED)
    pop(c, u, 'SAFETY TIP', 960, 120, 110, GOLD, 0.2); pop(c, u, 'USE GLOVES', 600, 920, 72, '#ffffff', 0.8); pop(c, u, "DON'T RUB YOUR EYES", 1420, 920, 64, '#ffffff', 1.8)
sh_c8 = lambda T, t, t0: kiko_r(lambda T, t, u: glove(T, 1520, 450, 0.55), 'GLOVES ON!', SKYB, brow=0.6, sm=0.8, look=(0.6, -0.3))(T, t, t0)

# ---------------------------------------------------------------- 9 the 16 billion plant
def sh_x1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    for dx, hh in ((-150, 330), (-60, 430), (30, 380), (120, 460), (200, 300)): T.shape(rect(960 + dx - 34, 860 - hh, 68, hh), '#141020', lw=6)
    T.glow(960, 600, 300, '#ff3b1f', ((1.6, 0.1 + 0.08*math.sin(t*4)), (1.2, 0.18)))
    label(c, '?', 960, 560, 220, '#ff5a3a', 0.05*math.sin(t*3), 1.0)
    pop(c, u, 'REMEMBER THIS?', 960, 130, 110, '#ffffff', 0.2)
def sh_x2(T, t, t0):
    u = t - t0; c = T.c; DESERT(T, t); spurge(T, 900, 820, 1.25*back((u - 0.1)/0.5, 1.2) + 0.01, t)
    pop(c, u, 'RESIN SPURGE', 960, 120, 120, '#ffffff', 0.4); pop(c, u, 'MOROCCO', 1560, 420, 90, '#ffe8c8', 1.6)
def sh_x3(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t); spurge(T, 480, 900, 0.9, t)
    for i in range(3): drop(T, 560, 330 + ((u*160 + i*90) % 260), 22, '#ffffff')
    molecule(T, 1300, 560, 1.1, t, '#ff2d2d')
    pop(c, u, 'RESINIFERATOXIN', 1250, 140, 96, HOT, 0.6); pop(c, u, 'IN ITS SAP', 1300, 860, 70, '#ffffff', 1.2)
def sh_x4(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#3a0510', '#120208', 1080)
    T.glow(960, 520, 300, '#ff2d2d', ((1.8, 0.15), (1.3, 0.25)))
    v = int(16e9*ease((u - 0.3)/2.4)**3); label(c, f'{v:,}', 960, 520, 160, YEL, 0.01*math.sin(t*20), 1.0)
    pop(c, u, 'SCOVILLE HEAT UNITS', 960, 760, 80, '#ffffff', 0.4); pop(c, u, 'ABOUT 16 BILLION', 960, 160, 110, RED, 2.6)
sh_x5 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, 'B!', 1520, 380, 220, RED, 0.08*math.sin(t*5), 1.0), 'WITH A B?!', RED, brow=1.0, sm=-0.9, o=1.0, er=58, look=(0.6, -0.3))(T, t, t0)
def sh_x6(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    k1 = ease((u - 0.3)/0.6); k2 = ease((u - 2.6)/1.2)
    T.shape(rect(260, 860 - 30, 260, 30), '#c8d43a', lw=6); label(c, 'PEPPER X', 390, 930, 56, YEL, 0, 1.0)
    T.shape(rect(700, 860 - 90*k1 - 2, 260, 90*k1 + 2), '#ffffff', lw=6); label(c, 'PURE CAPSAICIN', 830, 930, 56, '#ffffff', 0, 1.0)
    T.shape(rect(1200, 860 - 700*k2 - 2, 420, 700*k2 + 2), '#ff2d2d', shadow='#c81c1c', lw=7); label(c, 'RESINIFERATOXIN', 1410, 930, 56, RED, 0, 1.0)
    pop(c, u, 'UP TO 1,000x CAPSAICIN', 960, 110, 84, '#ffffff', 0.4); pop(c, u, '~6,000x PEPPER X', 1410, 220, 72, GOLD, 4.0); pop(c, u, '(NOT TO SCALE)', 520, 600, 50, '#9aa0c8', 1.0)
def sh_x7(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t); spurge(T, 960, 860, 1.0, t)
    stamp(c, u, 'NOT FOOD!', 0.6, 960, 260, 140, RED, -0.08)
def sh_x8(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t); spurge(T, 420, 700, 0.6, t)
    beaker(T, 900, 690, 1.1, 0.5, '#ffb3a0'); beaker(T, 1150, 690, 1.1, 0.3, '#b3e0ff')
    nova_at(T, t, 1550, 1150, 0.75, look=(-0.6, -0.2), face=-1)
    pop(c, u, 'THE TWIST', 960, 120, 120, GOLD, 0.2); stamp(c, u, 'STUDIED FOR PAIN RELIEF', 1.4, 960, 900, 66, MINT, -0.03)
def sh_x9(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); k = ease((u - 0.4)/1.0); on = clamp((u - 1.4)/0.3) * (1 - ease((u - 3.0)/1.0))
    sensor(T, 960, 600, 1.0, on, t); key(T, 960, 200 + 350*k, 1.0, '#ff2d2d')
    if on > 0.3:
        for i in range(10): T.stroke([(960 + 140*math.cos(i*0.63), 600 + 140*math.sin(i*0.63)), (960 + 230*math.cos(i*0.63), 600 + 230*math.sin(i*0.63))], lw=8, col=YEL, alpha=on)
    pop(c, u, 'SO HARD...', 960, 120, 100, RED, 0.6); pop(c, u, '...THE PAIN NERVES GO QUIET', 960, 920, 76, MINT, 3.0)
sh_x10 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#14403f', '#1f5554')), 'WILD!', GOLD, lambda T, t, u: spurge(T, 560, 900, 0.9, t, 0.5 + 0.5*math.sin(t*3)), ty=200, tx=560, sm=1.0, brow=1.0, o=0.6, er=54)

# ---------------------------------------------------------------- 10 recap + poll
sh_r1 = card3('RECAP', [('SUGAR WATER', GOLD, lambda T, a, x, y: (beaker(T, x - 70, y + 150, 0.9, 0.55, '#ffb3a0'), beaker(T, x + 80, y + 150, 0.9, 0.85, '#ffe8e0'))),
                        ('TASTERS', PINK, lambda T, a, x, y: tongue(T, x, y + 40, 1.0, 0.6, a)),
                        ('HPLC MACHINE', MINT, lambda T, a, x, y: machine(T, T.c, x + 60, y + 30, 0.55, a))], 0.9, DARK)
sh_r2 = card3('RECAP', [('PEPPER X ~2.69 M', YEL, lambda T, a, x, y: pepper(T, x, y - 170, 1.0, 'x', 0.1, a, face=True)),
                        ('NOT A TASTE', HOT, lambda T, a, x, y: (sensor(T, x, y + 40, 0.45, 0.8, a), key(T, x, y - 40, 0.6))),
                        ('FAKE FIRE ALARM', RED, lambda T, a, x, y: (T.shape(ellipse_pts(x, y, 130, 130, 30), '#ff2d2d', lw=8), label(T.c, 'ALARM', x, y, 54, '#ffffff', 0, 1.0)))], 0.9, DARK)
sh_r3 = card3('RECAP', [("BIRDS DON'T FEEL IT", SKYB, lambda T, a, x, y: bird(T, x, y + 40, 1.3, a, False, 1)),
                        ('MILK BEATS WATER', '#ffffff', lambda T, a, x, y: glass(T, x, y + 220, 1.3, 'milk')),
                        ('16 BILLION PLANT', RED, lambda T, a, x, y: spurge(T, x, y + 230, 0.6, a))], 0.9, DARK)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#14406a'); T.flat(rect(960, -100, 1100, 1300), '#5a1020')
    bird(T, 430, 560, 1.4, t, False, 1, max(0, math.sin(t*5))); pepper(T, 680, 640, 0.4, 'chili', 1.2)
    spurge(T, 1440, 900, 0.85, t, 0.4)
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 200, "A: BIRDS CAN'T FEEL IT", '#2a6ac0', k1); poll_chip(c, 1440, 200, 'B: THE 16 BILLION PLANT', '#c02a3a', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 2.0)/0.3, 1.6), back((u - 3.6)/0.3, 1.6)); tit(T.c, u, 'WHICH SURPRISED YOU MORE?', 900, 80, GOLD, 0.6)
sh_pick = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#5a1020')), 'B! A CACTUS WINS!', RED,
                 lambda T, t, u: spurge(T, 560, 900, 0.9, t, 0.6), sm=1.0, brow=0.9, ty=180, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 900, 80, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6  q1 q2 q3 q4 q5 q6 q7  s1 s2 s3 s4 s5 s6 s7 s8 s9  h1 h2 h3 h4 h5 h6 h7  l1 l2 l3 l4 l5 l6 l7 l8  '
              'p1 p2 p3 p4 p5 p6 p7 p8 p9  b1 b2 b3 b4 b5 b6 b7 b8 b9 b10  c1 c2 c3 c4 c5 c6 c7 c8  x1 x2 x3 x4 x5 x6 x7 x8 x9 x10  '
              'r1 r2 r3 poll pick out').split()
NOPUNCH = {'o1', 'o4', 'q2', 'q3', 'q6', 's4', 's7', 's8', 'h2', 'h4', 'h6', 'l1', 'l2', 'l3', 'l4', 'l6', 'l7', 'l8', 'p2', 'p4', 'b7', 'b9', 'b10',
           'c4', 'c5', 'x4', 'x6', 'x9', 'r1', 'r2', 'r3', 'poll', 'out'}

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
        for (nm, d, s_, g) in (('q1', 1.4, 'fwump', 0.3), ('q2', 3.0, 'chime4', 0.25), ('o3', 2.6, 'fwump', 0.3), ('s4', 0.8, 'pop2', 0.2), ('s4', 1.6, 'pop2', 0.2),
                               ('s7', 2.6, 'chime', 0.25), ('h6', 2.4, 'chime4', 0.25), ('l2', 0.3, 'pop2', 0.25), ('l3', 0.3, 'pop2', 0.25), ('l4', 0.3, 'pop2', 0.25),
                               ('l6', 0.3, 'chime', 0.25), ('l7', 0.3, 'chime', 0.25), ('l8', 0.3, 'chime4', 0.3), ('p1', 1.8, 'fwump', 0.35), ('p4', 2.1, 'chime', 0.25),
                               ('b3', 1.2, 'fwump', 0.3), ('b9', 1.8, 'fwump', 0.3), ('c2', 1.0, 'fwump', 0.3), ('c5', 1.4, 'chime', 0.25), ('x4', 2.6, 'fwump', 0.4),
                               ('x7', 0.6, 'fwump', 0.35), ('x8', 1.4, 'chime4', 0.25), ('o1', 0.0, 'whistle_up', 0.2)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'p1': DROPS.append((t0 - 0.3, t0 + 0.5))
        if n == 'x4': DROPS.append((t0 - 0.2, t0 + 0.6))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1350, 500, '#ff5a1a', '#5a0a10')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    flames(T, 1480, 900, 1.8, 0.7, 1.0, 7)
    pepper(T, 1480, 260, 1.7, 'x', 0.2, 0.5, face=True)
    kiko_at(T, 3.0, 1000, 1400, 1.15, face=1, er=56, brow=1.0, sm=-0.9, o=0.9, look=(0.8, -0.5), blink=False, sweat=1, armF=((180, -300), 10), armB=((120, -280), -10))
    emoji_burst(c, 1800, 200, 90, '?!')
    big_text(c, 'HOTTEST', 450, 260, 190, col='#ffffff', max_w=820); big_text(c, 'PEPPER?', 450, 490, 170, col='#ffd43b', max_w=820)
    big_text(c, '2.69 MILLION', 450, 760, 110, col='#ffffff', max_w=820); big_text(c, 'HEAT UNITS', 450, 900, 80, col='#ffd43b', max_w=820)
