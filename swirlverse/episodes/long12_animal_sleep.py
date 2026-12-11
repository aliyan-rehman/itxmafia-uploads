"""LONG12 - How Do Animals Sleep? The WEIRDEST Sleepers Ranked (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-11): DAILY_RUN 'funnel first' -> the Short 'Which Animal Sleeps the MOST?' (E_sINTyxx3E) has the FLATTEST
retention curve in audience.json (0.79 still watching at 51%, 0.75 at 71%), and 'koala' is our #2 search term (22 views in 28 days).
Animals are a new family for the deep dives (the last four longs were space / Earth / snow). Competition: 'how do animals sleep' and
'how do dolphins sleep' have big explainer videos, so our angle is a RANKING from normal to weirdest (FORMATS 4d ladder in a deep
dive) with the newest studies (2023 penguin microsleeps, 2023 elephant-seal sleep spiral) and the brainless jellyfish as the last wow.
Research gate: curiosity 5 (asleep while flying? no brain?), relatable 4 (everyone sleeps, pets, families), visual 5 (spiralling seal,
upright whale forest, half-brain dolphin, flying bird), certainty 5 (peer-reviewed studies + university / Max Planck / Caltech
releases + major outlets), freshness 3 (topic covered, our ranking + 2023 studies are fresher) = 22/25.
Facts and sources (2+ each):
- Koalas sleep or rest about 18-22 h a day; eucalyptus leaves give little energy (National Geographic Koalas 101; San Diego Zoo).
- Little brown bats sleep about 19.9 h a day (Guinness World Records; UW Neuroscience for Kids sleep table).
- Wild three-toed sloths ~9.6 h vs ~16 h in captivity (Rattenborg et al. 2008 Biology Letters / Max Planck; National Geographic).
- Wild African elephant matriarchs, Chobe National Park, Botswana: ~2 h a day (2.3 h and 1.8 h), mostly standing, lying down only
  every third or fourth day, on five occasions up to 46 h with no sleep (Gravett et al. 2017 PLOS ONE; Science News 2017).
- Adults need 7+ h (CDC).
- Dolphins: unihemispheric slow-wave sleep, one brain half at a time; the eye on the sleeping side closes, the other watches;
  breathing is voluntary; bottlenose dolphins need about 8 h a day (UT Marine Science Institute; Scientific American).
- Sperm whales rest hanging vertically, heads at or just below the surface, motionless; resting ~7.1% of the time; naps ~10-15 min
  (Miller et al. 2008 Current Biology / Univ. of St Andrews; National Geographic 2017).
- Northern elephant seals at sea for months sleep ~2 h a day; ~10 min naps on deep dives; in REM they turn upside down and spiral
  down 'like a falling leaf' (sleep spiral); ~10 h a day on the beach (Kendall-Bar et al. 2023 Science / UC Santa Cruz; National
  Geographic; NPR).
- Chinstrap penguins (King George Island, Antarctica): 10,000+ microsleeps a day, ~4 s each, adding up to ~11 h, while guarding eggs
  (Libourel et al. 2023 Science; Smithsonian; NPR; Max Planck).
- Great frigatebirds (Galapagos) sleep in flight: under an hour a day (42-45 min), mostly in very short bursts, often one hemisphere;
  >12 h a day on land; EEG on flights of up to 10 days (Rattenborg et al. 2016 Nature Communications / Max Planck; Audubon).
- Upside-down jellyfish Cassiopea, no brain (nerve net), passes the 3 sleep tests: quieter at night (fewer pulses), slower to respond,
  sleepier the next day if kept awake (Nath et al. 2017 Current Biology / Caltech; ScienceDaily; PBS NOVA). Jellyfish lineage is
  hundreds of millions of years old (PBS NOVA: ~700 million) -> sleep may be older than brains.
Original cast only. Animals are generic cartoon animals. No brands, no real people. Family friendly."""
LINES = [
 # 1 cold open
 {"who": "KIKO", "text": "Nova, look! That bird is asleep. While it's flying!", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "Yep. Great frigatebirds really sleep in mid-air, in tiny bursts, high above the ocean.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "Wait. It's flying and sleeping? Who's steering?!", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "And that's not even the weirdest sleeper. One animal sleeps with no brain at all.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "No brain?! How do you sleep without a brain?", "gap": 0.3, "ch": 1},
 {"who": "NOVA", "text": "By the end, you'll know how animals sleep, which one sleeps the most, and the weirdest sleeper on Earth.", "gap": 0.3, "ch": 1},
 {"who": "KIKO", "text": "Then let's rank them. From weird, to weirdest!", "gap": 0.8, "ch": 1},
 # 2 the most
 {"who": "NOVA", "text": "First, the champion sleepers. Koalas sleep or rest up to twenty-two hours a day.", "gap": 0.3, "ch": 2,
  "cap": "First, the champion sleepers. Koalas sleep or rest up to 22 HOURS a day."},
 {"who": "KIKO", "text": "Twenty-two hours? That's my dream job!", "gap": 0.3, "ch": 2, "cap": "22 hours? That's my DREAM JOB!"},
 {"who": "NOVA", "text": "Their eucalyptus leaves give them very little energy. So koalas save it, by snoozing.", "gap": 0.3, "ch": 2},
 {"who": "KIKO", "text": "So koalas are basically in power saving mode.", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Little brown bats sleep about twenty hours a day. Hanging upside down.", "gap": 0.3, "ch": 2,
  "cap": "Little brown bats sleep about 20 hours a day. Hanging UPSIDE DOWN."},
 {"who": "KIKO", "text": "And sloths? They must sleep all day!", "gap": 0.3, "ch": 2},
 {"who": "NOVA", "text": "Nope. Wild sloths sleep only about ten hours. In zoos, it's closer to sixteen.", "gap": 0.3, "ch": 2,
  "cap": "NOPE. Wild sloths sleep only about 10 hours. In zoos, it's closer to 16."},
 {"who": "KIKO", "text": "Sloths have been framed!", "gap": 0.8, "ch": 2},
 # 3 the least
 {"who": "NOVA", "text": "Now the other end. Wild African elephants sleep only about two hours a day.", "gap": 0.3, "ch": 3,
  "cap": "Now the other end. Wild African elephants sleep only about 2 HOURS a day."},
 {"who": "NOVA", "text": "Scientists think their giant size may be why. A huge body needs hours and hours of eating, every day.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "Scientists tracked two elephant grandmothers in Botswana. They mostly slept standing up.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "They lay down only every third or fourth night.", "gap": 0.3, "ch": 3},
 {"who": "KIKO", "text": "Two hours, standing up? I'd be so grumpy.", "gap": 0.3, "ch": 3},
 {"who": "NOVA", "text": "And a few times, they stayed awake for up to forty six hours, walking a long way.", "gap": 0.3, "ch": 3,
  "cap": "And a few times, they stayed awake for up to 46 HOURS, walking a long way."},
 {"who": "KIKO", "text": "Forty six hours? That's almost two whole days!", "gap": 0.3, "ch": 3, "cap": "46 hours? That's almost 2 WHOLE DAYS!"},
 {"who": "NOVA", "text": "You? Adults need seven hours or more.", "gap": 0.3, "ch": 3, "cap": "YOU? Adults need 7 hours or more."},
 {"who": "KIKO", "text": "So I'm somewhere between a koala and an elephant. Good to know.", "gap": 0.8, "ch": 3},
 # 4 dolphins: half a brain
 {"who": "KIKO", "text": "Okay, but how do dolphins sleep? Don't they forget to breathe?", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Great question. Dolphins choose every single breath. So they can't switch off completely.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Instead, one half of the brain sleeps, while the other half stays awake.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "The awake half keeps swimming, comes up for air, and watches for danger.", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "The eye on the sleeping side closes. The other eye stays open, watching.", "gap": 0.3, "ch": 4},
 {"who": "KIKO", "text": "Sleeping with one eye open. For real!", "gap": 0.3, "ch": 4},
 {"who": "NOVA", "text": "Then they swap sides. Bottlenose dolphins get about eight hours a day, half a brain at a time.", "gap": 0.3, "ch": 4,
  "cap": "Then they swap sides. Bottlenose dolphins get about 8 hours a day, HALF A BRAIN at a time."},
 {"who": "KIKO", "text": "Half a nap, twice. Genius.", "gap": 0.8, "ch": 4},
 # 5 sperm whales
 {"who": "NOVA", "text": "Their giant cousins, sperm whales, do something even stranger.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Groups of them hang straight up in the water, heads up, totally still. Like giant tree trunks.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "Scientists filmed a group like this in two thousand eight, floating with their heads near the surface.", "gap": 0.3, "ch": 5, "cap": "Scientists filmed a group like this in 2008, floating with their heads near the surface."},
 {"who": "KIKO", "text": "A whale forest? That's spooky. And kind of cute.", "gap": 0.3, "ch": 5},
 {"who": "NOVA", "text": "They nap like this for about ten to fifteen minutes at a time. Only about seven percent of the day.", "gap": 0.3, "ch": 5,
  "cap": "They nap like this for about 10 to 15 minutes at a time. Only about 7% of the day."},
 {"who": "KIKO", "text": "That's less than two hours!", "gap": 0.3, "ch": 5, "cap": "That's less than 2 HOURS!"},
 {"who": "NOVA", "text": "But the weirdest sleepers are still coming. One sleeps while falling. And one has no brain at all.", "gap": 0.8, "ch": 5},
 # 6 elephant seals
 {"who": "NOVA", "text": "Meet the northern elephant seal. It spends months at sea, and sleeps only about two hours a day.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "Scientists measured it with sensor caps on young seals, recording their brain waves on deep dives.", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "It dives deep, then falls asleep. And while it sleeps, it flips upside down and spirals down, like a falling leaf.", "gap": 0.3, "ch": 6},
 {"who": "KIKO", "text": "Sleep falling?! Like when I dream I'm falling?", "gap": 0.3, "ch": 6},
 {"who": "NOVA", "text": "Kind of. Scientists call it a sleep spiral. Each nap lasts about ten minutes, far below the waves.", "gap": 0.3, "ch": 6,
  "cap": "Kind of. Scientists call it a SLEEP SPIRAL. Each nap lasts about 10 minutes, far below the waves."},
 {"who": "NOVA", "text": "Back on the beach, they sleep about ten hours a day.", "gap": 0.3, "ch": 6,
  "cap": "Back on the beach, they sleep about 10 hours a day."},
 {"who": "KIKO", "text": "Two hours at sea, ten on the beach. Holiday mode!", "gap": 0.8, "ch": 6},
 # 7 penguins
 {"who": "NOVA", "text": "Chinstrap penguins in Antarctica take the tiniest naps of all.", "gap": 0.3, "ch": 7},
 {"who": "NOVA", "text": "Scientists recorded fourteen of them with tiny brain sensors, on an island near Antarctica.", "gap": 0.3, "ch": 7, "cap": "Scientists recorded 14 of them with tiny brain sensors, on an island near Antarctica."},
 {"who": "NOVA", "text": "Each nap lasts about four seconds. But they take more than ten thousand a day!", "gap": 0.3, "ch": 7,
  "cap": "Each nap lasts about 4 SECONDS. But they take more than 10,000 a day!"},
 {"who": "KIKO", "text": "Ten thousand naps?!", "gap": 0.3, "ch": 7, "cap": "10,000 NAPS?!"},
 {"who": "NOVA", "text": "That's more than four hundred naps every hour.", "gap": 0.3, "ch": 7, "cap": "That's more than 400 naps EVERY HOUR."},
 {"who": "NOVA", "text": "It adds up to about eleven hours of sleep. And they never stop guarding their eggs.", "gap": 0.3, "ch": 7,
  "cap": "It adds up to about 11 hours of sleep. And they never stop guarding their eggs."},
 {"who": "KIKO", "text": "Blink, nap. Blink, nap. I'm doing it right now.", "gap": 0.8, "ch": 7},
 # 8 frigatebirds
 {"who": "NOVA", "text": "Now, the bird from the start. Great frigatebirds can fly over the ocean for days without landing.", "gap": 0.3, "ch": 8},
 {"who": "KIKO", "text": "Days without landing? Then when does it sleep?", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Scientists gave them tiny brain sensors in the Galapagos Islands. And found they really do sleep in flight.", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "Short bursts, often with only half the brain. Less than an hour a day.", "gap": 0.3, "ch": 8},
 {"who": "KIKO", "text": "Less than an hour?! And on land?", "gap": 0.3, "ch": 8},
 {"who": "NOVA", "text": "On land, they sleep over twelve hours a day. Catching up, just like you after a long trip.", "gap": 0.8, "ch": 8,
  "cap": "On land, they sleep over 12 hours a day. Catching up, just like you after a long trip."},
 # 9 jellyfish
 {"who": "NOVA", "text": "And the weirdest sleeper of all is the upside-down jellyfish.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "It lies upside down on the sea floor, with its arms waving up, like a little flower.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "It has no brain. Just a simple net of nerves. But scientists at Caltech found that it really sleeps.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "At night, it pulses more slowly. It's slower to react, like a sleepy kid.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "A sleepy jellyfish? That's adorable.", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "And if you keep it awake at night, it's extra sleepy the next day.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "That's exactly me after a sleepover!", "gap": 0.3, "ch": 9},
 {"who": "NOVA", "text": "Jellyfish have been around for hundreds of millions of years. So sleep might be older than brains.", "gap": 0.3, "ch": 9},
 {"who": "KIKO", "text": "Sleep is older than brains?! My brain just exploded.", "gap": 0.8, "ch": 9},
 # 10 recap + poll
 {"who": "NOVA", "text": "Quick recap. Koalas sleep up to twenty-two hours. Wild elephants, about two.", "gap": 0.3, "ch": 10,
  "cap": "Quick recap. Koalas sleep up to 22 hours. Wild elephants, about 2."},
 {"who": "NOVA", "text": "Dolphins and frigatebirds sleep with half a brain. Seals spiral, whales stand, and penguins take ten thousand naps.", "gap": 0.3, "ch": 10,
  "cap": "Dolphins and frigatebirds sleep with half a brain. Seals spiral, whales stand, and penguins take 10,000 naps."},
 {"who": "NOVA", "text": "And a jellyfish with no brain still needs its sleep.", "gap": 0.3, "ch": 10},
 {"who": "KIKO", "text": "So every animal sleeps. Just in really weird ways!", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Your turn. Which would you pick? Koala sleep, twenty-two hours in one go? Or penguin sleep, ten thousand tiny naps?", "gap": 0.3, "ch": 10,
  "cap": "Your turn. Which would you pick? KOALA sleep, 22 hours in one go? Or PENGUIN sleep, 10,000 tiny naps?"},
 {"who": "KIKO", "text": "Koala! Obviously!", "gap": 0.3, "ch": 10},
 {"who": "NOVA", "text": "Tell us in the comments. And to see the whole sleep ladder, watch our short. A new parallel world, every day.", "gap": 1.8, "ch": 10},
]
CHAPTERS = {1: 'How do animals sleep?', 2: 'Which animal sleeps the MOST?', 3: 'Which animal sleeps the LEAST?',
            4: 'Dolphins: half a brain asleep', 5: 'Sperm whales sleep standing up', 6: 'Elephant seals: the sleep spiral',
            7: 'Penguins: 10,000 naps a day', 8: 'Frigatebirds sleep while flying', 9: 'The weirdest: no brain, still sleeps',
            10: 'Recap + your pick'}
META = dict(id='long12_animal_sleep', title='How Do Animals Sleep? The WEIRDEST Sleepers Ranked \U0001F300',
    description=("How do animals sleep? Nova and Kiko rank the animal kingdom's sleepers from weird to WEIRDEST: which animal sleeps "
                 "the most, which sleeps the least, how dolphins sleep with half a brain, and the animal that sleeps with no brain at all.\n"
                 "Koalas sleep or rest up to 22 hours a day and little brown bats about 20, but wild sloths only about 10. Wild African "
                 "elephants sleep about 2 hours a day, mostly standing, and once stayed awake for up to 46 hours. Dolphins rest one brain "
                 "half at a time with one eye open. Sperm whales nap hanging upright like tree trunks. Northern elephant seals sleep about "
                 "2 hours a day at sea and spiral down upside down while they nap. Chinstrap penguins take 10,000+ four-second naps a day. "
                 "Great frigatebirds sleep while flying. And the upside-down jellyfish, with no brain, still sleeps, so sleep may be older "
                 "than brains.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: Gravett et al. 2017 (PLOS ONE); Science News; Rattenborg et al. 2008 (Biology Letters) and 2016 (Nature "
                 "Communications), Max Planck Institute; Miller et al. 2008 (Current Biology), University of St Andrews; Kendall-Bar et al. "
                 "2023 (Science), UC Santa Cruz; Libourel et al. 2023 (Science); Nath et al. 2017 (Current Biology), Caltech; National "
                 "Geographic; San Diego Zoo; Guinness World Records; Scientific American; UT Marine Science Institute; Smithsonian; NPR; "
                 "Audubon; PBS NOVA; ScienceDaily; CDC.\n\n"
                 "#animals #sleep #science #koala #swirlverse"),
    tags=['how do animals sleep', 'which animal sleeps the most', 'which animal sleeps the least', 'how do dolphins sleep',
          'animals that sleep the most', 'weird animal sleep', 'koala sleep 22 hours', 'elephant seal sleep spiral',
          'sperm whales sleep vertically', 'penguin microsleeps', 'birds sleep while flying', 'jellyfish sleep no brain',
          'animal facts', 'science explained', 'swirlverse'])
THINK = (6, 7)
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

def zzz(T, t, x, y, s=1.0, k=1.0):
    if k <= 0.02: return
    for i in range(3):
        ph = (t*0.7 + i/3) % 1
        X, Y = T.xf((x + 34*s*i + 20*ph*s, y - 60*s*i - 40*ph*s))
        label(T.c, 'z', X, Y, (44 + 16*i)*s*T.z*k, '#ffffff', 0.2, 1.0 - 0.6*ph, 'Luckiest Guy', 6*s*T.z)

# ---------------------------------------------------------------- animals (original toon designs)
KG, KG2, KW = '#a7a9b4', '#7f8290', '#f1eee9'
def koala(T, t, x, y, s, asleep=True):
    """koala hugging a branch; (x, y) = head centre"""
    T.shape(ellipse_pts(x + 20*s, y + 150*s, 110*s, 125*s), KG, shadow=KG2, lw=8*s)
    T.shape(ellipse_pts(x + 20*s, y + 170*s, 62*s, 80*s), KW, lw=0, line=False)
    for sx in (-1, 1):
        T.shape(ellipse_pts(x + sx*85*s, y - 45*s, 50*s, 46*s), KG, shadow=KG2, lw=7*s)
        T.shape(ellipse_pts(x + sx*88*s, y - 42*s, 30*s, 27*s), KW, lw=0, line=False)
    T.shape(ellipse_pts(x, y, 88*s, 74*s), KG, shadow=KG2, shade_dir=(1, 0.5), shade_w=0.25, lw=8*s)
    eyes2(T, x, y - 10*s, s, asleep, gap=38, r=9)
    T.shape(ellipse_pts(x, y + 22*s, 26*s, 34*s), '#3b3440', shadow='#25202a', lw=6*s)
    T.shape(ellipse_pts(x + 95*s, y + 110*s, 40*s, 30*s), KG, shadow=KG2, lw=6*s)   # arm on the branch

def branch(T, x0, y0, x1, y1, w=46, leaves=True, t=0.0):
    T.stroke([(x0, y0), (x1, y1)], lw=w, col='#5a3a24'); T.stroke([(x0, y0), (x1, y1)], lw=w - 16, col='#8a5a3a')
    if leaves:
        for i in range(7):
            f = (i + 0.5)/7; lx, ly = x0 + (x1 - x0)*f, y0 + (y1 - y0)*f
            sw = 6*math.sin(t*1.5 + i)
            T.shape(ellipse_pts(lx + 10, ly - 40 + sw, 34, 14, 16), '#7fbf8a' if i % 2 else '#5fa36f', lw=5)

def bat_hang(T, t, x, y, s, asleep=True):
    """bat hanging upside down from a branch at (x, y)"""
    for sx in (-1, 1): T.stroke([(x + sx*16*s, y), (x + sx*16*s, y + 30*s)], lw=8*s, col=INK)
    T.shape([(x - 70*s, y + 40*s), (x + 70*s, y + 40*s), (x + 60*s, y + 200*s), (x, y + 250*s), (x - 60*s, y + 200*s)], '#5a3d6e', shadow='#3e2850', lw=7*s)
    hy = y + 260*s
    T.shape(ellipse_pts(x, hy, 58*s, 52*s), '#7a5a8e', shadow='#5a3d6e', lw=7*s)
    for sx in (-1, 1): T.shape([(x + sx*24*s, hy + 40*s), (x + sx*48*s, hy + 100*s), (x + sx*58*s, hy + 30*s)], '#7a5a8e', lw=6*s)
    eyes2(T, x, hy + 6*s, s, asleep, gap=22, r=8)

def sloth_hang(T, t, x, y, s, asleep=False):
    sw = 8*math.sin(t*1.1)*s
    for sx in (-1, 1): T.stroke([(x + sx*60*s, y), (x + sx*45*s + sw, y + 150*s)], lw=36*s, col='#86643f')
    T.shape(ellipse_pts(x + sw, y + 250*s, 120*s, 130*s), '#a8825c', shadow='#86643f', lw=8*s)
    fx, fy = x + sw, y + 170*s
    T.shape(ellipse_pts(fx, fy, 88*s, 80*s), '#a8825c', shadow='#86643f', lw=8*s)
    T.shape(ellipse_pts(fx, fy + 8*s, 66*s, 56*s), '#f2dfc1', lw=0, line=False)
    for sx in (-1, 1): T.shape(ellipse_pts(fx + sx*30*s, fy - 2*s, 26*s, 16*s), '#4a3324', lw=0, line=False)
    eyes2(T, fx, fy - 2*s, s, asleep, gap=30, r=8)
    T.shape(ellipse_pts(fx, fy + 22*s, 13*s, 9*s), INK, lw=0, line=False)
    T.stroke([(fx - 18*s, fy + 40*s), (fx, fy + 48*s), (fx + 18*s, fy + 40*s)], lw=5*s, col=INK)

EG, EG2 = '#a9b3cc', '#8590b0'
def elephant(T, t, x, y, s, asleep=False, face=1, lying=False):
    """side view, (x, y) = feet on the ground"""
    f = face
    P = lambda px, py: (x + f*px*s, y + py*s)
    if lying:
        T.shape([P(*p) for p in ellipse_pts(0, -120, 240, 115)], EG, shadow=EG2, lw=8*s)
        for lx in (-150, -60, 60, 150): T.shape([P(lx - 20, -40), P(lx + 20, -40), P(lx + 60, -10), P(lx + 20, 0)], EG2, lw=6*s)
        hx, hy = 230, -130
    else:
        for lx in (-150, -70, 60, 140): T.shape([P(lx - 34, -190), P(lx + 34, -190), P(lx + 34, 0), P(lx - 34, 0)], EG2 if lx in (-70, 140) else EG, lw=7*s)
        T.shape([P(*p) for p in ellipse_pts(0, -250, 240, 150)], EG, shadow=EG2, lw=8*s)
        T.stroke([P(-235, -270), P(-280, -190)], lw=8*s, col=INK)
        hx, hy = 230, -330
    T.shape([P(*p) for p in ellipse_pts(hx - 50, hy + 10, 85, 110)], '#97a2c0', shadow='#7a86a6', lw=7*s)   # ear
    T.shape([P(*p) for p in ellipse_pts(hx + 30, hy, 95, 90)], EG, shadow=EG2, lw=8*s)
    sw = 10*math.sin(t*1.6)
    trunk = [P(hx + 100, hy + 20), P(hx + 140, hy + 120), P(hx + 135 + sw, hy + (170 if lying else 260))]
    T.stroke(trunk, lw=48*s, col=INK); T.stroke(trunk, lw=36*s, col=EG)
    T.stroke([P(hx + 80, hy + 60), P(hx + 130, hy + 90)], lw=16*s, col='#fff6e0')
    eye1(T, *P(hx + 55, hy - 20), s, asleep, 10)

def dolphin(T, t, x, y, s, face=1, near_closed=False, far_open=True, a=0.0):
    """side view dolphin; near_closed: the visible eye closed"""
    f = face; bob = 6*math.sin(t*1.4)
    def P(px, py):
        X, Y = x + f*px*s, y + py*s + bob
        return rot([(X, Y)], x, y, a*f)[0]
    body = [(-300, 0), (-200, -50), (-40, -95), (120, -90), (230, -55), (290, -20), (360, -8), (365, 8), (280, 15), (180, 60), (0, 70), (-200, 35)]
    T.shape([P(*p) for p in [(-280, -5), (-380, -70), (-350, 0), (-380, 70)]], '#6f8fb8', lw=7*s)    # tail
    T.shape([P(*p) for p in body], '#7f9fca', shadow='#5f7fa8', shade_dir=(0, -1), shade_w=0.25, lw=8*s)
    T.shape([P(*p) for p in [(-10, 60), (190, 50), (260, 12), (150, 75)]], '#d9e6f5', lw=0, line=False)
    T.shape([P(*p) for p in [(-20, -90), (-90, -190), (60, -92)]], '#6f8fb8', lw=7*s)                # dorsal fin
    T.shape([P(*p) for p in [(60, 50), (20, 130), (120, 60)]], '#6f8fb8', lw=6*s)
    ex, ey = P(200, -25)
    eye1(T, ex, ey, s, near_closed, 11)

def brain_halves(T, c, x, y, s, t, left_asleep=True, k=1.0, labels=True):
    """top view of a brain: two halves, one glowing awake, one dark + zzz"""
    if k <= 0.01: return
    for sx in (-1, 1):
        asleep = (sx < 0) == left_asleep
        col = '#5a5f9a' if asleep else '#ffb3c8'; sh = '#454a80' if asleep else '#f08fae'
        if not asleep: T.glow(x + sx*95*s, y, 120*s, GOLD, ((1.5, 0.12), (1.2, 0.18)))
        pts = ellipse_pts(x + sx*95*s, y, 90*s*k, 150*s*k, 40)
        T.shape(pts, col, shadow=sh, lw=7)
        for j in range(3): T.stroke([(x + sx*(50 + j*28)*s, y - 100*s), (x + sx*(70 + j*28)*s, y - 30*s), (x + sx*(45 + j*28)*s, y + 40*s), (x + sx*(70 + j*28)*s, y + 100*s)], lw=5, col=sh)
        if labels:
            label(c, 'ASLEEP' if asleep else 'AWAKE', x + sx*110*s, y + 205*s, 52, '#c9ccff' if asleep else GOLD, 0, back(k, 1.4))
        if asleep: zzz(T, t, x + sx*120*s, y - 130*s, 0.9*s)

def sperm_whale(T, t, x, y, s, asleep=True):
    """sperm whale hanging VERTICALLY, head up; (x, y) = top of head"""
    sw = 4*math.sin(t*0.6 + x*0.01)
    pts = [(x - 70*s, y + 10*s), (x - 75*s, y + 240*s), (x - 60*s, y + 420*s), (x - 30*s, y + 560*s), (x + sw, y + 620*s),
           (x + 30*s, y + 560*s), (x + 60*s, y + 420*s), (x + 80*s, y + 240*s), (x + 75*s, y + 10*s), (x, y - 15*s)]
    T.shape(pts, '#5d6a84', shadow='#46526b', shade_dir=(1, 0), shade_w=0.3, lw=8*s)
    T.shape([(x + sw, y + 600*s), (x - 90*s + sw, y + 680*s), (x + sw, y + 650*s), (x + 90*s + sw, y + 680*s)], '#4c5872', lw=7*s)
    eye1(T, x + 40*s, y + 200*s, s, asleep, 8)
    T.stroke([(x - 30*s, y + 300*s), (x + 20*s, y + 310*s)], lw=5*s, col='#46526b')

SEAL, SEAL2 = '#8b7a6a', '#6d5d4f'
def seal(T, t, x, y, s, a=0.0, asleep=True):
    """elephant seal, side view, rotated by a (radians) about its centre"""
    body = [(-260, 10), (-200, -60), (-40, -95), (120, -85), (210, -60), (255, -30), (285, -10), (300, 20), (270, 40), (150, 70), (-60, 75), (-220, 50)]
    R = lambda pts: rot([(x + px*s, y + py*s) for px, py in pts], x, y, a)
    T.shape(R([(-250, 10), (-330, -40), (-320, 10), (-330, 60)]), SEAL2, lw=7*s)
    T.shape(R(body), SEAL, shadow=SEAL2, shade_dir=(0, -1), shade_w=0.25, lw=8*s)
    T.shape(R(ellipse_pts(285, 15, 30, 26)), '#9a8878', lw=6*s)                       # the big nose
    T.shape(R([(20, 60), (60, 140), (110, 70)]), SEAL2, lw=6*s)
    ex, ey = R([(215, -35)])[0]
    eye1(T, ex, ey, s, asleep, 9)

def penguin(T, t, x, y, s, asleep=False, blink=None):
    """chinstrap penguin standing; (x, y) = feet"""
    for sx in (-1, 1): T.shape(ellipse_pts(x + sx*30*s, y, 34*s, 12*s), ORNG, lw=5*s)
    T.shape(ellipse_pts(x, y - 150*s, 95*s, 150*s), '#262838', shadow='#15161f', lw=8*s)
    T.shape(ellipse_pts(x, y - 120*s, 70*s, 115*s), '#ffffff', lw=0, line=False)
    T.shape(ellipse_pts(x, y - 255*s, 68*s, 60*s), '#ffffff', lw=6*s)
    T.shape(ellipse_pts(x, y - 290*s, 66*s, 34*s, 30, math.pi, 2*math.pi) + [(x + 66*s, y - 285*s), (x - 66*s, y - 285*s)], '#262838', lw=0, line=False)
    T.stroke([(x - 62*s, y - 250*s), (x, y - 222*s), (x + 62*s, y - 250*s)], lw=5*s, col=INK)        # the chinstrap
    T.shape([(x - 14*s, y - 262*s), (x + 14*s, y - 262*s), (x, y - 240*s)], INK, lw=3*s)
    closed = asleep if blink is None else blink
    eyes2(T, x, y - 272*s, s, closed, gap=26, r=8)
    for sx in (-1, 1): T.shape([(x + sx*88*s, y - 210*s), (x + sx*118*s, y - 90*s), (x + sx*86*s, y - 110*s)], '#262838', lw=6*s)

def egg(T, x, y, s):
    T.shape(ellipse_pts(x, y, 26*s, 32*s), '#f4efe2', shadow='#d9d2bf', lw=5*s)

def frigate(T, t, x, y, s, asleep=True, flap=0.0, half=False):
    """great frigatebird gliding, front-ish view; (x, y) = body centre"""
    fl = flap*math.sin(t*5)
    for sx in (-1, 1):
        w = [(x + sx*40*s, y - 10*s), (x + sx*230*s, y - (90 + 40*fl)*s), (x + sx*420*s, y - (40 + 60*fl)*s), (x + sx*470*s, y - (20 + 70*fl)*s),
             (x + sx*330*s, y + 10*s), (x + sx*200*s, y + 5*s), (x + sx*60*s, y + 40*s)]
        T.shape(w, '#1f2030', shadow='#11121c', shade_dir=(0, 1), shade_w=0.2, lw=7*s)
    T.shape([(x - 30*s, y + 60*s), (x - 70*s, y + 190*s), (x, y + 140*s), (x + 70*s, y + 190*s), (x + 30*s, y + 60*s)], '#1f2030', lw=6*s)  # forked tail
    T.shape(ellipse_pts(x, y + 20*s, 62*s, 72*s), '#262838', lw=7*s)
    T.shape(ellipse_pts(x, y + 60*s, 46*s, 48*s), '#ff3b3b', shadow='#d02020', lw=6*s)               # red throat pouch
    T.shape(ellipse_pts(x, y - 55*s, 48*s, 44*s), '#262838', lw=7*s)
    T.shape([(x - 14*s, y - 40*s), (x + 14*s, y - 40*s), (x + 8*s, y + 30*s), (x, y + 44*s), (x - 8*s, y + 30*s)], '#9aa0b0', lw=5*s)
    if half:
        eye1(T, x - 22*s, y - 62*s, s, True, 8); eye1(T, x + 22*s, y - 62*s, s, False, 8)
    else:
        eyes2(T, x, y - 62*s, s, asleep, gap=22, r=8)

def jelly(T, t, x, y, s, night=False, pulse=None):
    """upside-down jellyfish resting on the sand, bell down, frilly arms up; (x, y) = bell bottom centre"""
    rate = 39/60 if night else 58/60
    p = (0.5 + 0.5*math.sin(2*math.pi*t*rate)) if pulse is None else pulse
    rx = (150 - 14*p)*s
    T.shape(ellipse_pts(x, y - 25*s, rx, 34*s), '#f2e6c8', shadow='#d8c8a0', shade_dir=(0, 1), shade_w=0.3, lw=7*s)
    _r = random.Random(5)
    for i in range(8):
        ax = x + (-105 + 30*i)*s; top = y - (110 + 40*(i % 3))*s - 8*p*s
        sw = 10*math.sin(t*1.3 + i)*s
        T.stroke([(ax, y - 40*s), (ax + sw, (y - 40*s + top)/2), (ax - sw*0.5, top)], lw=20*s, col='#7fbfa0')
        T.shape(ellipse_pts(ax - sw*0.5, top, 24*s, 20*s, 16), '#9fe3c4' if i % 2 else '#7fd0e0', lw=4*s)
    if night: zzz(T, t, x + 150*s, y - 200*s, 0.9*s)

# ---------------------------------------------------------------- sets
def sky_ocean(T, t, top='#2f7fe0', bot='#bfe4ff', sea=True, night=False):
    if night: top, bot = '#0f1640', '#3a3f8f'
    for i in range(7): T.flat(rect(-1000, -1000 + (i > 0)*(1000 + i*120), 4000, (1000 + 120) if i == 0 else 122), mixc(top, bot, i/6))
    T.flat(rect(-1000, 840, 4000, 400), bot)
    if night:
        for (x, y, r, ph) in STARS[:70]: T.dot(x, y*0.7, r*0.7, '#ffffff')
    else:
        for (cx, cy, sc) in ((300 + (t*15) % 2200 - 300, 200, 1.0), (1400 + (t*10) % 2200 - 1100, 330, 0.8)):
            T.shape([(cx - 120*sc, cy + 30*sc), (cx - 80*sc, cy - 20*sc), (cx - 10*sc, cy - 50*sc), (cx + 60*sc, cy - 30*sc), (cx + 120*sc, cy + 30*sc)], '#ffffff', lw=6)
    if sea:
        T.shape(rect(-1000, 880, 4000, 400), '#2a6fc0' if not night else '#1a2a6a', lw=7)
        for i in range(14):
            wx = (i*170 + t*40) % 2200 - 140
            T.stroke([(wx, 905), (wx + 40, 892), (wx + 80, 905)], lw=6, col='#9fd0ff')

def underwater(T, t, d=0.0):
    top = mixc('#3aa0e0', '#0a1a3a', d); bot = mixc('#1a5aa8', '#02060f', d)
    for i in range(8): T.flat(rect(-1000, -1000 + (i > 0)*(1000 + i*135), 4000, (1000 + 135) if i == 0 else 137), mixc(top, bot, i/7))
    T.flat(rect(-1000, 1080, 4000, 600), bot)
    if d < 0.6:
        for i in range(5):
            x0 = 200 + i*380 + 40*math.sin(t*0.4 + i)
            T.flat([(x0, -50), (x0 + 90, -50), (x0 + 260, 1100), (x0 + 120, 1100)], '#ffffff', 0.05*(1 - d))
    for i in range(18):
        bx = (i*113) % 1920; by = 1080 - ((t*60 + i*97) % 1200)
        T.shape(ellipse_pts(bx + 10*math.sin(t + i), by, 8 + i % 3*3, 8 + i % 3*3, 12), '#cfefff', lw=3, alpha=0.6)

def savanna(T, t, night=False):
    top, bot = ('#0f1640', '#4a4f9f') if night else ('#ff9f5a', '#ffe0a0')
    for i in range(6): T.flat(rect(-1000, -1000 + (i > 0)*(1000 + i*140), 4000, (1000 + 140) if i == 0 else 142), mixc(top, bot, i/5))
    T.flat(rect(-1000, 700, 4000, 300), bot)
    if night:
        for (x, y, r, ph) in STARS[:80]: T.dot(x, y*0.6, r*0.7, '#ffffff')
        T.shape(ellipse_pts(1650, 170, 60, 60), '#fff2c8', lw=6)
    else:
        T.shape(ellipse_pts(1600, 260, 90, 90), '#fff2a0', shadow='#ffd46a', lw=6)
    # acacia tree
    T.stroke([(330, FLOOR), (350, 520)], lw=36, col='#5a3a24')
    T.shape([(120, 520), (250, 440), (480, 430), (600, 500), (470, 540), (220, 550)], '#4f7a3a' if not night else '#26402a', lw=7)
    T.shape(rect(-1000, FLOOR, 4000, 400), '#d9b25a' if not night else '#5a5a3a', lw=8)
    for i in range(22):
        gx = i*95 - 30
        T.stroke([(gx, FLOOR + 6), (gx + 10, FLOOR - 30)], lw=5, col='#b08a3a' if not night else '#3e3e2a')

def forest(T, t):
    for i in range(6): T.flat(rect(-1000, -1000 + (i > 0)*(1000 + i*140), 4000, (1000 + 140) if i == 0 else 142), mixc('#2f6a4a', '#a8d8a0', i/5))
    T.flat(rect(-1000, 700, 4000, 600), '#a8d8a0')
    for i, (x, w) in enumerate(((150, 90), (700, 70), (1250, 110), (1750, 80))):
        T.shape(rect(x, -200, w, 1400), '#6b4a2e' if i % 2 else '#5a3a24', lw=6)

def antarctic(T, t, night=False):
    for i in range(6): T.flat(rect(-1000, -1000 + (i > 0)*(1000 + i*140), 4000, (1000 + 140) if i == 0 else 142), mixc('#7fb0e8', '#f2f8ff', i/5))
    T.flat(rect(-1000, 700, 4000, 300), '#f2f8ff')
    T.shape([(-200, 720), (200, 520), (420, 640), (700, 480), (1000, 700)], '#e6f0fa', lw=7)
    T.shape([(900, 720), (1300, 560), (1600, 650), (2100, 520), (2200, 720)], '#dbe8f6', lw=7)
    T.shape(rect(-1000, FLOOR - 60, 4000, 500), '#8a8a96', lw=8)
    _r = random.Random(9)
    for i in range(40):
        T.shape(ellipse_pts(_r.uniform(-50, 1970), _r.uniform(FLOOR - 40, 1080), _r.uniform(10, 26), _r.uniform(7, 14), 10), '#a8a8b4', lw=3)

def beach(T, t):
    sky_ocean(T, t, sea=False)
    T.shape(rect(-1000, 640, 4000, 200), '#2a6fc0', lw=7)
    for i in range(12):
        wx = (i*190 + t*30) % 2200 - 140; T.stroke([(wx, 660), (wx + 40, 648), (wx + 80, 660)], lw=6, col='#9fd0ff')
    T.shape(rect(-1000, 760, 4000, 600), '#f0d08a', lw=8)

def seabed(T, t, d=0.2):
    underwater(T, t, d)
    T.shape([(-100, 900), (300, 870), (700, 905), (1100, 880), (1500, 900), (2000, 875), (2000, 1200), (-100, 1200)], '#e8d29a', shadow='#cdb478', shade_dir=(0, 1), shade_w=0.3, lw=8)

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

def screen_prop(draw, cx=960, cy=300, w=520, h=330):
    """a framed TV on the wall of the room showing a little scene"""
    def prop(T, t, u):
        T.shape(rect(cx - w/2 - 20, cy - h/2 - 20, w + 40, h + 40), '#2a2440', lw=8)
        c = T.c; pts = rect(cx - w/2, cy - h/2, w, h)
        c.save(); T._path(T.X(pts)); c.clip()
        old = (T.cx, T.cy, T.z)
        sc = w/1920
        T.cx, T.cy, T.z = 960 - (cx - 960)/sc, 540 - (cy - 540)/sc, sc*old[2]
        draw(T, t, u)
        T.cx, T.cy, T.z = old
        c.restore(); T.shape(pts, None, lw=8)
    return prop

def hours_bar(T, c, x, y, w, hrs, k, col, name, big=False):
    h = 90 if big else 70
    T.shape(rect(x, y - h/2, w, h), '#241a4a', lw=7)
    for hh in (6, 12, 18):
        xh = x + w*hh/24; T.stroke([(xh, y - h/2 + 6), (xh, y + h/2 - 6)], lw=3, col='#5a4c8a')
    if k > 0.01: T.shape(rect(x, y - h/2, max(6, w*hrs/24*ease(k)), h), col, lw=7)
    label(c, name, x - 30 - (150 if big else 120), y, 52 if not big else 60, '#ffffff', 0, 1.0, FONT, 8)
    if k > 0.01:
        v = hrs*ease(k); txt = ('%d H' % round(v)) if k < 1 else ('%s H' % (('%g' % hrs)))
        label(c, txt, x + w + 110, y, 60 if not big else 70, col, 0, 1.0)

def card(big, sub=None, col=GOLD, draw=None, sub2=None, bgc=('#1f2450', '#2c3366'), by=430):
    def f(T, t, t0):
        u = t - t0; c = T.c
        stat_bg(T, t, u, *bgc)
        if draw: draw(T, t, u)
        label(c, big, W/2, by, 190 if len(big) < 9 else 140, col, -0.03, back((u - 0.15)/0.3, 1.7))
        if sub: label(c, sub, W/2, by + 190, 72, '#ffffff', 0, back((u - 0.6)/0.3, 1.5), FONT, 10)
        if sub2: label(c, sub2, W/2, by + 300, 60, SKYB, 0, back((u - 1.4)/0.3, 1.5), FONT, 9)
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

def rock(T, x, y, w=520):
    T.shape([(x - w/2, y + 40), (x - w/2 + 60, y - 30), (x + w/2 - 80, y - 40), (x + w/2, y + 40)], '#7a6a5a', shadow='#5a4a3a', lw=8)

# ---------------- chapter 1: cold open
def sh_o1(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.008*u); sky_ocean(T, t)
    frigate(T, t, 700, 470 + 10*math.sin(t*1.2), 1.15, asleep=True)
    zzz(T, t, 880, 330, 1.3)
    rock(T, 1560, 930, 560)
    kiko_at(T, t, 1560, 930, 0.62, look=(-0.8, -0.8), brow=0.9, sm=1.0, o=0.8, er=56, armF=((-120, -300), 10))
    label(c, 'ASLEEP...', 560, 110, 120, '#ffffff', -0.03, 1.0)
    label(c, 'WHILE FLYING?!', 700, 235, 120, GOLD, -0.03, 1.0)

def sh_o2(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); sky_ocean(T, t, '#1f5fc0', '#a8d8ff')
    frigate(T, t, 960, 470 + 12*math.sin(t*1.3), 1.0, half=True)
    brain_halves(T, c, 1620, 330, 0.55, t, True, ease((u - 0.8)/0.5), labels=False)
    label(c, 'TINY BURSTS OF SLEEP', W/2, 110, 84, '#ffffff', 0, back((u - 0.3)/0.3, 1.5))
    if u > 1.8: label(c, 'HIGH ABOVE THE OCEAN', W/2, 880, 64, SKYB, 0, back((u - 1.8)/0.3, 1.5), FONT, 9)

def sh_o3(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.02*u); seabed(T, t, 0.15)
    jelly(T, t, 960, 880, 1.6)
    label(c, 'NO BRAIN...', W/2, 130, 120, '#ffffff', -0.02, back((u - 0.4)/0.3, 1.5))
    if u > 2.0: label(c, 'STILL SLEEPS?!', W/2, 270, 120, GOLD, -0.02, back((u - 2.0)/0.3, 1.5))

def sh_o4(T, t, t0):
    kiko_r(lambda T, t, u: jelly(T, t, 1450, 400, 0.6), 'NO BRAIN?!', GOLD, brow=0.9, sm=-0.6, o=0.9, er=56,
           look=(-0.6, -0.6), armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_o5(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    label(c, 'BY THE END', W/2, 140, 84, '#ffffff', 0, back(u/0.3, 1.5), FONT, 9)
    items = [('HOW THEY SLEEP', SKYB, lambda T, x, y: dolphin(T, t, x, y, 0.42, near_closed=True)),
             ('WHO SLEEPS MOST', MINT, lambda T, x, y: koala(T, t, x, y - 60, 0.75)),
             ('THE WEIRDEST', GOLD, lambda T, x, y: jelly(T, t, x, y + 90, 0.75))]
    for i, (w, col, dr) in enumerate(items):
        k = ease((u - 0.5 - i*1.5)/0.4)
        if k > 0.02:
            dr(T, 360 + i*600, 480)
            label(c, w, 360 + i*600, 790, 66, col, 0, back((u - 0.5 - i*1.5)/0.3, 1.5))

LADDER = [('KOALA', 22, '#ff4fa3'), ('BAT', 20, '#c58cff'), ('SLOTH', 10, '#ffb13b'), ('YOU', 8, '#7dff9a'), ('ELEPHANT', 2, '#7fd0ff')]
def sh_o6(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a1f5a', '#3a2e73')
    label(c, 'WEIRD', 520, 140, 110, '#ffffff', -0.03, back((u - 0.2)/0.3, 1.5))
    label(c, '>', 960, 140, 110, GOLD, 0, back((u - 0.5)/0.3, 1.5))
    label(c, 'WEIRDEST!', 1400, 140, 110, PINK, -0.03, back((u - 0.8)/0.3, 1.5))
    for i, (dr) in enumerate((lambda x: dolphin(T, t, x, 520, 0.38, near_closed=True), lambda x: sperm_whale(T, t, x, 340, 0.55),
                              lambda x: seal(T, t, x, 520, 0.5, a=math.pi + 0.3*math.sin(t)), lambda x: penguin(T, t, x, 680, 0.8, blink=(t*2 % 1) < 0.5),
                              lambda x: frigate(T, t, x, 500, 0.38), lambda x: jelly(T, t, x, 640, 0.7))):
        if u > 1.0 + i*0.35:
            dr(200 + i*304)
            label(c, '#%d' % (6 - i) if i < 5 else '#1?', 200 + i*304, 860, 70, GOLD if i == 5 else '#ffffff', 0, back((u - 1.0 - i*0.35)/0.3, 1.5))

# ---------------- chapter 2: most
def sh_koala(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.015*u); forest(T, t)
    branch(T, -100, 620, 2000, 540, 60, t=t)
    koala(T, t, 820, 420, 1.3, True); zzz(T, t, 960, 260, 1.4)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    hours_bar(T, c, 420, 900, 1100, 22, (u - 1.2)/1.2, PINK, 'KOALA', big=True)
    label(c, 'UP TO 22 HOURS!', 1400, 230, 96, GOLD, -0.03, back((u - 2.2)/0.3, 1.6))
    T.cx, T.cy, T.z = old

def sh_dreamjob(T, t, t0):
    kiko_r(lambda T, t, u: (T.shape(ellipse_pts(1450, 300, 130, 60), '#fff6e8', lw=7), koala(T, t, 1450, 270, 0.33, True)), 'DREAM JOB!', PINK,
           closed=True, sm=1.0, brow=0.6, armF=((-80, -230), 10))(T, t, t0)

def sh_leaves(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#1f3a2a', '#2c4f3a')
    for i in range(6):
        a = i*1.05 + 0.2*math.sin(t + i)
        T.shape(ellipse_pts(520 + 150*math.cos(a), 470 + 120*math.sin(a), 70, 26, 18), '#7fbf8a' if i % 2 else '#5fa36f', lw=6)
    label(c, 'EUCALYPTUS LEAVES', 520, 140, 76, MINT, 0, back((u - 0.2)/0.3, 1.5))
    # battery draining -> refilling by sleeping
    bx, by = 1300, 470
    T.shape(rect(bx - 200, by - 110, 400, 220), '#ffffff', lw=8); T.shape(rect(bx + 200, by - 40, 30, 80), '#ffffff', lw=6)
    lvl = 0.15 + 0.12*(0.5 + 0.5*math.sin(t*2))
    T.shape(rect(bx - 185, by - 95, 370*lvl, 190), RED, lw=0, line=False)
    label(c, 'LOW ENERGY', bx, by + 220, 70, RED, 0, back((u - 1.0)/0.3, 1.5))
    if u > 2.6:
        koala(T, t, 980, 720, 0.55, True); zzz(T, t, 1060, 640, 0.9)
        label(c, 'SO: SLEEP!', 1500, 820, 70, GOLD, 0, back((u - 2.6)/0.3, 1.5))

def sh_bat(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.015*u)
    for i in range(6): T.flat(rect(-1000, -1000 + (i > 0)*(1000 + i*140), 4000, (1000 + 140) if i == 0 else 142), mixc('#1a1230', '#3a2a5a', i/5))
    T.flat(rect(-1000, 700, 4000, 600), '#3a2a5a')
    T.shape([(-200, -100), (2100, -100), (2100, 120), (1500, 170), (900, 110), (400, 180), (-200, 120)], '#4a3a6a', lw=8)   # cave roof
    branch(T, 300, 200, 1600, 180, 40, leaves=False)
    bat_hang(T, t, 620, 196, 1.0); bat_hang(T, t, 960, 192, 1.15); bat_hang(T, t, 1300, 186, 0.9)
    zzz(T, t, 1060, 520, 1.0)
    hours_bar(T, c, 420, 900, 1100, 20, (u - 1.0)/1.2, LILAC, 'BAT', big=True)

def sh_sloths(T, t, t0):
    kiko_r(lambda T, t, u: (branch(T, 1250, 160, 1900, 170, 34, leaves=False), sloth_hang(T, t, 1580, 165, 0.6, True), zzz(T, t, 1680, 280, 0.8)),
           'SLOTH = #1?', GOLD, brow=0.8, sm=0.9, armF=((-200, -150), 20), look=(0.6, -0.4))(T, t, t0)

def sh_sloth(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); forest(T, t)
    branch(T, -100, 180, 2000, 150, 50, t=t)
    sloth_hang(T, t, 520, 170, 1.15, u < 1.0)
    if u > 0.3: stamp(c, 'NOPE!', 520, 760, (u - 0.3)/0.3, RED, -0.12, 130)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    T.shape(rect(940, 220, 860, 560), '#1f2450', lw=8)
    hours_bar(T, c, 1180, 380, 460, 10, (u - 0.8)/1.0, '#ffb13b', 'WILD')
    hours_bar(T, c, 1180, 600, 460, 16, (u - 2.6)/1.0, '#c9a7ff', 'ZOO')
    T.cx, T.cy, T.z = old

def stamp(c, txt, x, y, k, col=RED, rot=-0.15, size=110):
    label(c, txt, x, y, size, col, rot, back(k, 1.8))

def sh_framed(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1340, 150, 210, 240), '#c98a4a', lw=7); T.shape(rect(1358, 168, 174, 204), '#fff6e0', lw=5)
        sloth_hang(T, t, 1445, 160, 0.32, False)
        label(T.c, 'INNOCENT!', 1530, 820, 60, MINT, 0.05, 1.0)
    kiko_r(prop, 'FRAMED!', PINK, brow=0.9, sm=0.8, armF=((-150, -210), 10), look=(0.7, -0.3))(T, t, t0)

# ---------------- chapter 3: least
def sh_eleph(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); savanna(T, t, night=True)
    elephant(T, t, 900, FLOOR + 10, 1.05, asleep=u > 1.5)
    if u > 1.5: zzz(T, t, 1220, 330, 1.0)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    hours_bar(T, c, 420, 940, 1100, 2, (u - 1.0)/0.8, SKYB, 'ELEPHANT', big=True)
    label(c, 'ONLY 2 HOURS!', W/2, 210, 110, GOLD, -0.03, back((u - 1.8)/0.3, 1.6))
    T.cx, T.cy, T.z = old

def sh_tracked(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); savanna(T, t)
    elephant(T, t, 650, FLOOR + 10, 0.9, asleep=True); elephant(T, t, 1400, FLOOR + 10, 0.75, asleep=True, face=-1)
    label(c, 'BOTSWANA', 420, 120, 90, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.5))
    label(c, 'ASLEEP STANDING UP!', W/2, 260, 84, GOLD, 0, back((u - 2.4)/0.3, 1.5))
    # tracker on the trunk = little pulsing light
    T.glow(650 + 330*0.9, FLOOR + 10 - 160*0.9, 18, MINT, ((1.8, 0.3*(0.5 + 0.5*math.sin(t*6))),))

def sh_lie(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#3a2a1a', '#4a3a26')
    label(c, 'LYING DOWN?', W/2, 120, 90, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    for i in range(4):
        x = 300 + i*440; k = ease((u - 0.5 - i*0.45)/0.3)
        if k > 0.01:
            T.shape(rect(x - 180, 250, 360, 600), '#2a2140', lw=7)
            label(c, 'NIGHT %d' % (i + 1), x, 310, 56, '#ffffff', 0, 1.0, FONT, 8)
            elephant(T, t, x - 20, 760, 0.42, asleep=True, lying=(i == 3))
            label(c, 'STANDING' if i < 3 else 'LYING!', x, 810, 50 if i < 3 else 60, '#c9ccff' if i < 3 else GOLD, 0, 1.0, FONT, 8)

def sh_grumpy(T, t, t0):
    kiko_r(lambda T, t, u: elephant(T, t, 1430, 420, 0.3, asleep=False, face=-1), 'SO GRUMPY!', RED,
           brow=-0.8, sm=-0.8, er=44, lid=0.4, armF=((-60, -120), 30))(T, t, t0)

def sh_46(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); savanna(T, t, night=True)
    x = 400 + 900*ease(u/5.0)
    elephant(T, t, x, FLOOR + 10, 0.75, asleep=False)
    for i in range(int(u*3)):
        T.shape(ellipse_pts(400 + i*60, FLOOR + 40 + (i % 2)*18, 16, 9, 10), '#3e3e2a', lw=0, line=False)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    hrs = int(46*ease((u - 0.5)/2.5))
    label(c, '%d HOURS' % hrs, W/2, 130, 130, GOLD, -0.02, 1.0 if u > 0.5 else 0)
    label(c, 'NO SLEEP AT ALL', W/2, 270, 70, '#ffffff', 0, back((u - 1.2)/0.3, 1.5), FONT, 9)
    T.cx, T.cy, T.z = old

def sh_you(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    label(c, 'YOU', W/2, 150, 120, MINT, 0, back((u - 0.1)/0.3, 1.5))
    hours_bar(T, c, 520, 480, 900, 8, (u - 0.5)/1.0, MINT, 'ADULTS', big=True)
    label(c, 'NEED 7+ HOURS', W/2, 700, 90, '#ffffff', 0, back((u - 1.3)/0.3, 1.5))

def sh_between(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a1f5a', '#3a2e73')
    for i, (nm, hrs, col) in enumerate(LADDER):
        hours_bar(T, c, 560, 220 + i*140, 900, hrs, (u - 0.2 - i*0.25)/0.6, col, nm)
    kx = 560 + 900*8/24
    if u > 2.0: label(c, 'KIKO: HERE!', kx, 160, 60, GOLD, 0, back((u - 2.0)/0.3, 1.5))

# ---------------- chapter 4: dolphins
def sh_dq(T, t, t0):
    kiko_r(lambda T, t, u: dolphin(T, t, 1420, 300, 0.33, face=-1), 'BREATHE?!', SKYB, brow=0.9, sm=-0.4, o=0.6, er=52)(T, t, t0)

def sh_breath(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); underwater(T, t, 0.05)
    T.flat(rect(-1000, -1000, 4000, 1200), '#bfe4ff'); T.shape(rect(-1000, 200, 4000, 20), '#9fd0ff', lw=6)
    up = ease(((u*0.5) % 1)/0.5) if u > 0.5 else 0
    dolphin(T, t, 960, 560 - 260*math.sin(math.pi*min(1, (u % 2.5)/2.5)), 0.9, a=-0.25)
    label(c, 'EVERY BREATH = A CHOICE', W/2, 120, 84, '#1a2a6a', 0, back((u - 0.4)/0.3, 1.5))
    if u > 2.0: label(c, "CAN'T SWITCH OFF", W/2, 860, 72, GOLD, 0, back((u - 2.0)/0.3, 1.5))

def sh_half(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#14264f', '#1f3566')
    brain_halves(T, c, 960, 470, 1.3, t, True, ease((u - 0.2)/0.6))
    label(c, 'HALF ASLEEP. HALF AWAKE.', W/2, 120, 84, '#ffffff', 0, back((u - 1.2)/0.3, 1.5))

def sh_eye(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); underwater(T, t, 0.15)
    dolphin(T, t, 620, 560, 0.8, face=1, near_closed=True)
    dolphin(T, t, 1400, 560, 0.8, face=-1, near_closed=False)
    label(c, 'LEFT SIDE', 620, 820, 64, '#ffffff', 0, back((u - 0.4)/0.3, 1.5), FONT, 9)
    label(c, 'EYE CLOSED', 620, 900, 64, '#c9ccff', 0, back((u - 0.6)/0.3, 1.5), FONT, 9)
    label(c, 'RIGHT SIDE', 1400, 820, 64, '#ffffff', 0, back((u - 1.6)/0.3, 1.5), FONT, 9)
    label(c, 'EYE OPEN, WATCHING', 1400, 900, 64, GOLD, 0, back((u - 1.8)/0.3, 1.5), FONT, 9)
    label(c, 'SAME DOLPHIN!', W/2, 130, 96, PINK, -0.02, back((u - 2.6)/0.3, 1.5))

def sh_oneeye(T, t, t0):
    kiko_r(lambda T, t, u: dolphin(T, t, 1420, 300, 0.33, face=-1, near_closed=True), 'ONE EYE OPEN!', GOLD,
           brow=0.9, sm=1.0, er=54, lid=0.0, armF=((-60, -250), 10))(T, t, t0)

def sh_swap(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#14264f', '#1f3566')
    left = (int(u/1.6) % 2) == 0
    brain_halves(T, c, 620, 470, 0.95, t, left, 1.0)
    label(c, 'SWAP!', 620, 120, 90, GOLD, -0.05, back(((u % 1.6))/0.3, 1.6))
    hours_bar(T, c, 1250, 470, 420, 8, (u - 1.0)/1.0, SKYB, 'DOLPHIN')
    label(c, 'HALF A BRAIN AT A TIME', 1400, 680, 52, '#ffffff', 0, back((u - 2.0)/0.3, 1.5), FONT, 8)

def sh_halfnap(T, t, t0):
    kiko_r(lambda T, t, u: brain_halves(T, T.c, 1440, 300, 0.4, t, (int(u/1.0) % 2) == 0, 1.0, labels=False), 'GENIUS!', MINT,
           closed=True, sm=1.0, brow=0.7, armF=((-100, -240), 10))(T, t, t0)

# ---------------- chapter 5: sperm whales
def sh_cousins(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); underwater(T, t, 0.3)
    dolphin(T, t, 450, 620, 0.5)
    sx = 2200 - 900*ease(u/2.0)
    T.shape([(sx - 600, 520), (sx - 420, 380), (sx + 300, 360), (sx + 500, 470), (sx + 520, 600), (sx + 200, 680), (sx - 500, 640)], '#5d6a84', shadow='#46526b', lw=8)
    eye1(T, sx - 380, 470, 1.0, False, 12)
    label(c, 'SPERM WHALE', W/2, 210, 96, '#ffffff', -0.02, back((u - 0.6)/0.3, 1.5))

def whale_forest(T, t, u, n=5):
    for i, (x, y, s) in enumerate(((380, 230, 0.75), (720, 160, 0.9), (1080, 200, 0.82), (1420, 150, 0.95), (1720, 240, 0.7))[:n]):
        sperm_whale(T, t, x, y + 6*math.sin(t*0.5 + i), s, True)

def sh_vertical(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); underwater(T, t, 0.25)
    T.flat(rect(-1000, -1000, 4000, 1130), '#bfe4ff'); T.shape(rect(-1000, 125, 4000, 14), '#9fd0ff', lw=5)
    whale_forest(T, t, u)
    zzz(T, t, 760, 330, 0.9); zzz(T, t, 1460, 320, 0.9)
    label(c, 'HEADS UP. TOTALLY STILL.', W/2, 860, 72, GOLD, 0, back((u - 1.0)/0.3, 1.5))

def sh_forest(T, t, t0):
    kiko_r(lambda T, t, u: (T.shape(rect(1300, 140, 300, 230), '#2a5aa8', lw=6), [sperm_whale(T, t, 1340 + i*55, 160, 0.17, True) for i in range(5)]),
           'WHALE FOREST?!', SKYB, brow=0.9, sm=0.4, o=0.6, er=52, look=(0.6, -0.5))(T, t, t0)

def sh_7pct(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#14264f', '#1f3566')
    # a day-pie with a 7% slice
    cx, cy, R = 640, 500, 260
    T.shape(ellipse_pts(cx, cy, R, R, 60), '#2a3a6a', lw=8)
    k = ease((u - 0.8)/0.8)
    if k > 0.01:
        a0 = -math.pi/2; a1 = a0 + 2*math.pi*0.07*k
        T.shape([(cx, cy)] + [(cx + R*math.cos(a0 + (a1 - a0)*i/12), cy + R*math.sin(a0 + (a1 - a0)*i/12)) for i in range(13)], GOLD, lw=7)
    label(c, '7%', cx, cy, 120, GOLD, 0, back((u - 1.6)/0.3, 1.5))
    label(c, 'OF THE DAY', cx, cy + 340, 60, '#ffffff', 0, back((u - 1.8)/0.3, 1.5), FONT, 9)
    label(c, 'NAPS: 10-15 MIN', 1380, 380, 80, SKYB, 0, back((u - 0.3)/0.3, 1.5))
    sperm_whale(T, t, 1380, 470, 0.5, True)

def sh_lt2(T, t, t0):
    kiko_r(None, 'UNDER 2 HOURS!', GOLD, brow=0.9, sm=-0.4, o=0.8, er=54, armF=((-60, -250), 10), armB=((60, -250), -10))(T, t, t0)

def sh_rehook(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a0f3a', '#3a1a52')
    label(c, 'THE WEIRDEST ARE STILL COMING...', W/2, 130, 76, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    k1 = ease((u - 1.6)/0.5); k2 = ease((u - 3.6)/0.5)
    if k1 > 0.01:
        seal(T, t, 600, 520 + 60*math.sin(t), 0.75*k1, a=t*1.2)
        label(c, 'SLEEPS WHILE FALLING', 600, 860, 62, SKYB, 0, back((u - 1.8)/0.3, 1.5))
    if k2 > 0.01:
        T.shape(rect(1160, 270, 560, 480), '#1a0f2a', lw=7)
        label(c, '?', 1440, 510, 260, GOLD, 0.05, back((u - 3.6)/0.3, 1.8))
        label(c, 'NO BRAIN AT ALL', 1440, 860, 62, PINK, 0, back((u - 3.8)/0.3, 1.5))

# ---------------- chapter 6: elephant seals
def sh_seal(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); beach(T, t)
    seal(T, t, 900, 760, 1.2, asleep=False)
    label(c, 'NORTHERN ELEPHANT SEAL', 760, 200, 80, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.5))
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    if u > 2.0:
        T.shape(rect(1320, 300, 520, 200), '#1f2450', lw=7)
        label(c, 'AT SEA: MONTHS', 1580, 360, 54, SKYB, 0, back((u - 2.0)/0.3, 1.5), FONT, 8)
        label(c, 'SLEEP: ~2 H/DAY', 1580, 445, 54, GOLD, 0, back((u - 2.6)/0.3, 1.5), FONT, 8)
    T.cx, T.cy, T.z = old

def sh_spiral(T, t, t0):
    u = t - t0; c = T.c
    d = clamp(0.2 + u/9.0, 0, 0.85)
    cam(T, 960, 540, 1.0); underwater(T, t, d)
    a = u*1.6
    x = 960 + 330*math.sin(a); y = 300 + 40*u
    for j in range(1, 14):   # the path it has spiralled
        aj = (u - j*0.25)*1.6
        if aj > 0: T.dot(960 + 330*math.sin(aj), 300 + 40*(u - j*0.25), 6, '#cfefff')
    seal(T, t, x, min(y, 760), 0.75, a=math.pi*clamp((u - 0.8)/1.0) + 0.4*math.sin(a), asleep=u > 0.8)
    if u > 0.9: zzz(T, t, x + 120, min(y, 760) - 140, 0.9)
    label(c, 'UPSIDE DOWN...', 520, 120, 80, '#ffffff', -0.02, back((u - 1.2)/0.3, 1.5))
    label(c, 'SPIRALLING DOWN!', 1360, 210, 80, GOLD, -0.02, back((u - 2.8)/0.3, 1.5))
    # depth gauge
    T.shape(rect(1800, 300, 40, 560), '#0a1a3a', lw=6); T.shape(rect(1800, 300, 40, 560*d), SKYB, lw=0, line=False)

def sh_falldream(T, t, t0):
    kiko_r(lambda T, t, u: seal(T, t, 1430, 300, 0.3, a=t*1.5), 'SLEEP FALLING?!', SKYB, brow=0.9, sm=-0.5, o=0.8, er=54,
           rot=0.05*math.sin(t*3), armF=((-60, -250), 10), armB=((60, -250), -10))(T, t, t0)

def sh_spiral2(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#0a1a3a', '#12264f')
    for j in range(40):
        aj = j*0.35; T.dot(700 + 220*math.sin(aj + t*0.3), 200 + j*16, 7, '#9fd0ff')
    seal(T, t, 700 + 220*math.sin(t*0.3 + 40*0.35), 860, 0.5, a=math.pi + 0.2*math.sin(t))
    label(c, 'SLEEP SPIRAL', 1360, 300, 110, GOLD, -0.03, back((u - 0.4)/0.3, 1.6))
    label(c, '~10 MIN PER NAP', 1360, 470, 76, '#ffffff', 0, back((u - 2.2)/0.3, 1.5))
    label(c, 'FAR BELOW THE WAVES', 1360, 600, 60, SKYB, 0, back((u - 3.4)/0.3, 1.5), FONT, 9)

def sh_beachnap(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); beach(T, t)
    seal(T, t, 700, 790, 0.9, asleep=True); seal(T, t, 1300, 820, 0.75, a=0.05, asleep=True)
    zzz(T, t, 900, 610, 1.1)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    hours_bar(T, c, 560, 170, 900, 2, (u - 0.2)/0.6, SKYB, 'AT SEA')
    hours_bar(T, c, 560, 300, 900, 10, (u - 1.2)/0.8, GOLD, 'BEACH')
    T.cx, T.cy, T.z = old

def sh_holiday(T, t, t0):
    kiko_r(lambda T, t, u: (T.shape(rect(1320, 380, 250, 50), '#ffb13b', lw=6), seal(T, t, 1445, 355, 0.27, asleep=True)), 'HOLIDAY MODE!', GOLD,
           closed=True, sm=1.0, brow=0.6, armF=((-120, -230), 10))(T, t, t0)

# ---------------- chapter 7: penguins
def colony(T, t, u, blink=True, n=5):
    for i, (x, s) in enumerate(((330, 0.9), (700, 1.05), (1080, 0.95), (1450, 1.1), (1760, 0.85))[:n]):
        ph = (t*1.3 + i*0.37) % 1
        penguin(T, t, x, FLOOR + 20 + (i % 2)*30, s, blink=(ph < 0.45) if blink else False)
        egg(T, x + 10, FLOOR + 10 + (i % 2)*30, s*0.8)

def sh_penguins(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); antarctic(T, t)
    colony(T, t, u)
    label(c, 'CHINSTRAP PENGUINS', W/2, 220, 96, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.5))

def sh_4sec(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); antarctic(T, t)
    blink = (u % 4.0) < 2.0 and u > 0.6
    penguin(T, t, 620, FLOOR + 60, 1.7, blink=blink)
    if blink: zzz(T, t, 760, 260, 1.0)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    T.shape(rect(1080, 200, 700, 560), '#1f2450', lw=8)
    label(c, 'ONE NAP: ~4 SEC', 1430, 300, 70, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    n = int(10000*ease((u - 1.8)/2.2)) if u > 1.8 else 0
    label(c, '{:,}'.format(n), 1430, 500, 150, GOLD, 0, 1.0 if u > 1.8 else 0)
    label(c, 'NAPS A DAY', 1430, 650, 64, SKYB, 0, back((u - 2.0)/0.3, 1.5), FONT, 9)
    T.cx, T.cy, T.z = old

def sh_10k(T, t, t0):
    kiko_r(lambda T, t, u: penguin(T, t, 1440, 420, 0.45, blink=(t*3 % 1) < 0.5), '10,000 NAPS?!', GOLD, brow=0.9, sm=-0.5, o=0.9, er=56,
           armF=((-60, -260), 10), armB=((60, -260), -10))(T, t, t0)

def sh_11h(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); antarctic(T, t)
    colony(T, t, u, n=3)
    # a skua-like generic seabird circling (the reason to stay alert)
    bx = 1500 + 200*math.cos(t*0.8); by = 260 + 60*math.sin(t*0.8)
    for sx in (-1, 1): T.shape([(bx, by), (bx + sx*120, by - 30), (bx + sx*60, by + 10)], '#6a5a4a', lw=5)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    hours_bar(T, c, 560, 150, 900, 11, (u - 0.4)/1.0, MINT, 'TOTAL')
    label(c, 'EYES ON THE EGGS!', W/2, 300, 76, GOLD, 0, back((u - 2.6)/0.3, 1.5))
    T.cx, T.cy, T.z = old

def sh_blinknap(T, t, t0):
    u = t - t0
    cl = (u % 0.9) < 0.45
    kiko_r(None, 'BLINK. NAP.', MINT, closed=cl, sm=0.8, brow=0.5, armF=((-80, -120), 30))(T, t, t0)

# ---------------- chapter 8: frigatebirds
def sh_days(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); sky_ocean(T, t, night=(u % 4.0) > 2.0)
    frigate(T, t, 960 + 200*math.sin(t*0.4), 430 + 20*math.sin(t*1.1), 0.9, asleep=False)
    d = 1 + int(u/2.0)
    label(c, 'DAY %d' % min(d, 10), 300, 130, 96, GOLD, -0.03, 1.0)
    label(c, 'NO LANDING!', 1450, 240, 90, '#ffffff', -0.03, back((u - 0.6)/0.3, 1.5))

def sh_sensors(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.02*u); sky_ocean(T, t, '#2a6ad0', '#c8eaff')
    frigate(T, t, 760, 470, 1.25, asleep=False)
    T.shape(rect(730, 360, 60, 26), MINT, lw=5)   # tiny brain sensor on the head
    T.glow(760, 372, 20, MINT, ((2.0, 0.3*(0.5 + 0.5*math.sin(t*7))),))
    # EEG trace
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    T.shape(rect(1240, 560, 600, 260), '#101830', lw=7)
    pts = []
    for i in range(60):
        xx = 1260 + i*9.5; slow = u > 2.5
        yy = 690 + (60*math.sin(i*0.35 + t*3) if slow else 18*math.sin(i*1.7 + t*20) + 8*math.sin(i*3.1))
        pts.append((xx, yy))
    T.stroke(pts, lw=5, col=GOLD if u > 2.5 else MINT)
    label(c, 'GALAPAGOS', 1540, 470, 70, '#ffffff', 0, back((u - 0.4)/0.3, 1.5))
    if u > 2.5: label(c, 'SLEEP WAVES!', 1540, 880, 70, GOLD, 0, back((u - 2.5)/0.3, 1.5))
    T.cx, T.cy, T.z = old

def sh_bursts(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#14264f', '#1f3566')
    frigate(T, t, 560, 460, 0.8, half=True)
    brain_halves(T, c, 1380, 430, 0.8, t, True, ease((u - 0.4)/0.5))
    hours_bar(T, c, 560, 880, 900, 0.75, (u - 2.0)/0.6, GOLD, 'IN FLIGHT')
    if u > 2.6: label(c, '< 1 HOUR!', 1650, 880, 66, GOLD, 0, back((u - 2.6)/0.3, 1.5))

def sh_onland(T, t, t0):
    kiko_r(lambda T, t, u: frigate(T, t, 1440, 300, 0.26, asleep=False), 'AND ON LAND?', PINK, brow=0.9, sm=0.2, o=0.6, er=52, look=(0.6, -0.4))(T, t, t0)

def sh_12h(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); sky_ocean(T, t, sea=True, night=True)
    rock(T, 960, 880, 1100)
    T.shape(ellipse_pts(960, 760, 160, 60), '#6b4a2e', lw=7)   # nest of twigs
    frigate(T, t, 960, 640, 0.6, asleep=True)
    zzz(T, t, 1120, 520, 1.1)
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    hours_bar(T, c, 560, 150, 900, 12, (u - 0.3)/1.0, MINT, 'ON LAND')
    hours_bar(T, c, 560, 280, 900, 0.75, 1.0 if u > 0.3 else 0, GOLD, 'FLYING')
    T.cx, T.cy, T.z = old

# ---------------- chapter 9: jellyfish
def sh_jelly(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.015*u); seabed(T, t, 0.1)
    jelly(T, t, 960, 900, 1.9)
    label(c, 'UPSIDE-DOWN JELLYFISH', W/2, 210, 92, GOLD, -0.02, back((u - 0.3)/0.3, 1.5))

def sh_nobrain(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#0f2a3a', '#163a4f')
    # nerve net
    _r = random.Random(4); pts = [(_r.uniform(300, 900), _r.uniform(250, 750)) for _ in range(18)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:i + 3]: T.stroke([p, q], lw=4, col='#7fd0e0', alpha=0.8)
        T.dot(p[0], p[1], 8, MINT)
    label(c, 'NERVE NET', 600, 850, 76, MINT, 0, back((u - 0.4)/0.3, 1.5))
    brain(T, 1400, 460, 0.6, t=t)
    if u > 1.2: stamp(c, 'NO BRAIN', 1400, 460, (u - 1.2)/0.3, RED, -0.15, 110)
    if u > 3.4: label(c, 'CALTECH: IT SLEEPS!', W/2, 130, 84, GOLD, 0, back((u - 3.4)/0.3, 1.5))

def sh_test12(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#0f2a3a', '#163a4f')
    label(c, 'TEST 1: QUIETER AT NIGHT', 520, 150, 60, '#ffffff', 0, back((u - 0.2)/0.3, 1.5), FONT, 9)
    T.shape(rect(160, 220, 340, 400), '#8fd0ff', lw=6); T.shape(rect(540, 220, 340, 400), '#14183a', lw=6)
    jelly(T, t, 330, 600, 0.75, night=False); jelly(T, t, 710, 600, 0.75, night=True)
    label(c, 'DAY', 330, 680, 56, GOLD, 0, 1.0, FONT, 8); label(c, 'NIGHT', 710, 680, 56, LILAC, 0, 1.0, FONT, 8)
    label(c, 'TEST 2: SLOW TO REACT', 1400, 150, 60, '#ffffff', 0, back((u - 2.2)/0.3, 1.5), FONT, 9)
    if u > 2.2:
        T.shape(rect(1060, 220, 680, 400), '#14183a', lw=6)
        jelly(T, t, 1400, 600, 0.75, night=True)
        label(c, 'ZZZ... HUH?', 1400, 680, 60, SKYB, 0, back((u - 3.2)/0.3, 1.5), FONT, 9)

def sh_test3(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#0f2a3a', '#163a4f')
    label(c, 'TEST 3: KEPT AWAKE AT NIGHT...', W/2, 140, 70, '#ffffff', 0, back((u - 0.2)/0.3, 1.5))
    T.shape(rect(300, 240, 560, 520), '#14183a', lw=6)
    jelly(T, t, 580, 700, 1.0, pulse=0.5 + 0.5*math.sin(t*9))
    for i in range(3): T.stroke([(380 + i*80, 300 + 20*math.sin(t*9 + i)), (420 + i*80, 330)], lw=6, col=SKYB)
    if u > 1.6:
        T.shape(rect(1060, 240, 560, 520), '#8fd0ff', lw=6)
        jelly(T, t, 1340, 700, 1.0, night=True)
        label(c, '...SLEEPY NEXT DAY!', 1340, 860, 66, GOLD, 0, back((u - 1.6)/0.3, 1.5))

def sh_sleepover(T, t, t0):
    kiko_r(lambda T, t, u: (T.shape(ellipse_pts(1450, 300, 130, 50), '#ff9fd1', lw=7), T.shape(ellipse_pts(1370, 292, 40, 30), '#ffffff', lw=6)),
           'SLEEPOVER ME!', PINK, lid=0.6, sm=0.5, brow=0.0, armF=((-100, -80), 30))(T, t, t0)

def sh_older(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a0f3a', '#3a1a52')
    # timeline: jellyfish far left, brains later
    T.stroke([(200, 600), (1720, 600)], lw=12, col='#ffffff')
    jelly(T, t, 360, 560, 0.55)
    label(c, 'HUNDREDS OF MILLIONS', 420, 760, 56, SKYB, 0, back((u - 0.5)/0.3, 1.5), FONT, 9)
    label(c, 'OF YEARS AGO', 420, 840, 56, SKYB, 0, back((u - 0.7)/0.3, 1.5), FONT, 9)
    if u > 1.8: brain(T, 1450, 470, 0.35, t=t); label(c, 'BRAINS LATER', 1450, 760, 56, '#ffb3c8', 0, back((u - 1.8)/0.3, 1.5), FONT, 9)
    label(c, 'SLEEP > BRAINS?!', W/2, 160, 120, GOLD, -0.03, back((u - 3.4)/0.3, 1.7))

def sh_boom(T, t, t0):
    u = t - t0
    def prop(T, t, u):
        for i in range(10):
            a = i*0.63 + u; r = 60 + 160*ease(u/0.6)
            T.shape(star(1440 + r*0.7*math.cos(a), 300 + r*0.7*math.sin(a), 22, 9, 5, t), GOLD if i % 2 else PINK, lw=4)
    kiko_r(prop, 'MIND = BLOWN', GOLD, brow=1.0, sm=-0.5, o=1.0, er=58, armF=((-60, -270), 10), armB=((60, -270), -10), jit=jitter(t, 3))(T, t, t0)

# ---------------- chapter 10: recap
def sh_r1(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u)
    label(c, 'RECAP', W/2, 130, 100, MINT, 0, back(u/0.3, 1.5))
    hours_bar(T, c, 560, 420, 900, 22, (u - 0.6)/0.6, PINK, 'KOALA', big=True)
    hours_bar(T, c, 560, 640, 900, 2, (u - 2.6)/0.5, SKYB, 'ELEPHANT', big=True)

def sh_r2(T, t, t0):
    u = t - t0; c = T.c
    stat_bg(T, t, u, '#2a1f5a', '#3a2e73')
    items = [('HALF A BRAIN', lambda x, y: dolphin(T, t, x, y, 0.35, near_closed=True)), ('SPIRAL', lambda x, y: seal(T, t, x, y, 0.38, a=t)),
             ('STAND', lambda x, y: sperm_whale(T, t, x, y - 160, 0.4)), ('10,000 NAPS', lambda x, y: penguin(T, t, x, y + 140, 0.55, blink=(t*2 % 1) < 0.5))]
    for i, (w, dr) in enumerate(items):
        if u > 0.3 + i*1.3:
            x = 270 + i*460; dr(x, 470)
            label(c, w, x, 800, 60, GOLD, 0, back((u - 0.3 - i*1.3)/0.3, 1.5))

def sh_r3(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.0 + 0.01*u); seabed(T, t, 0.4)
    jelly(T, t, 960, 900, 1.6, night=True)
    label(c, 'NO BRAIN. STILL SLEEPS.', W/2, 130, 96, GOLD, -0.02, back((u - 0.3)/0.3, 1.5))

def sh_poll(T, t, t0):
    sh_end(T, t, t0, poll=('A: KOALA 22 H', 'B: 10,000 NAPS'), poll_t=(3.0, 5.6),
           prop=lambda T, t, u: (koala(T, t, 150, 330, 0.45, True), penguin(T, t, 1790, 420, 0.42, blink=(t*2 % 1) < 0.5)))

def sh_pick(T, t, t0):
    kiko_r(lambda T, t, u: koala(T, t, 1440, 280, 0.4, True), 'A! KOALA!', PINK, par=True, brow=0.9, sm=1.0, er=50, look=(-0.6, -0.4),
           armF=((-60, -260), 10), armB=((60, -260), -10), jit=jitter(t0, 3))(T, t, t0)

# ---------------- added shots (length pass)
def sh_steer(T, t, t0):
    kiko_r(lambda T, t, u: frigate(T, t, 1440, 300, 0.27, asleep=True), "WHO'S STEERING?!", GOLD, brow=0.9, sm=-0.3, o=0.8, er=54,
           look=(0.6, -0.5), armF=((-60, -250), 10), armB=((60, -250), -10))(T, t, t0)

def sh_power(T, t, t0):
    def prop(T, t, u):
        T.shape(rect(1360, 200, 170, 90), '#ffffff', lw=6); T.shape(rect(1530, 228, 14, 34), '#ffffff', lw=5)
        T.shape(rect(1368, 208, 150*0.2, 74), RED, lw=0, line=False)
        koala(T, t, 1445, 380, 0.3, True)
    kiko_r(prop, 'POWER SAVING!', MINT, closed=True, sm=0.9, brow=0.5, armF=((-120, -220), 10))(T, t, t0)

def sh_eat(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); savanna(T, t)
    elephant(T, t, 900, FLOOR + 10, 1.0, asleep=False)
    for i in range(5): T.stroke([(1300 + i*30, FLOOR + 6), (1310 + i*30, FLOOR - 60 - 20*math.sin(t*2 + i))], lw=8, col='#7a9a3a')
    label(c, 'GIANT BODY', W/2, 120, 96, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.5))
    label(c, '= HOURS OF EATING', W/2, 240, 84, GOLD, -0.02, back((u - 2.0)/0.3, 1.5))

def sh_2days(T, t, t0):
    def prop(T, t, u):
        for i in range(2):
            x = 1360 + i*150
            T.shape(rect(x - 65, 170, 130, 150), '#ffffff', lw=6); T.shape(rect(x - 65, 170, 130, 40), RED, lw=6)
            label(T.c, 'DAY %d' % (i + 1), 960 + (x - 1150)*1.9, 540 + (270 - 470)*1.9, 56, INK, 0, back((u - 0.4 - i*0.4)/0.3, 1.5), FONT, 2)
    kiko_r(prop, '2 WHOLE DAYS?!', GOLD, brow=0.9, sm=-0.5, o=0.9, er=56, armF=((-60, -250), 10), armB=((60, -250), -10))(T, t, t0)

def sh_awakehalf(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0); underwater(T, t, 0.1)
    T.flat(rect(-1000, -1000, 4000, 1180), '#bfe4ff'); T.shape(rect(-1000, 175, 4000, 16), '#9fd0ff', lw=5)
    x = 500 + 260*u
    dolphin(T, t, min(x, 1500), 560 - 120*ease((u - 1.8)/1.2), 0.8, near_closed=True, a=-0.2*ease((u - 1.8)/1.2))
    for i, (w, col) in enumerate((('SWIM', '#ffffff'), ('BREATHE', SKYB), ('WATCH', GOLD))):
        label(c, w, 420 + i*540, 860, 80, col, 0, back((u - 0.4 - i*1.3)/0.3, 1.5))

def sh_film(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.01*u); underwater(T, t, 0.25)
    T.flat(rect(-1000, -1000, 4000, 1130), '#bfe4ff'); T.shape(rect(-1000, 125, 4000, 14), '#9fd0ff', lw=5)
    whale_forest(T, t, u, n=4)
    for (x, y, dx, dy) in ((120, 200, 1, 1), (1800, 200, -1, 1), (120, 860, 1, -1), (1800, 860, -1, -1)):
        T.stroke([(x, y + dy*70), (x, y), (x + dx*70, y)], lw=10, col='#ffffff')
    if (t*2) % 1 < 0.6: T.dot(220, 270, 18, RED)
    label(c, 'REC', 320, 275, 56, '#ffffff', 0, 1.0, FONT, 8)
    label(c, 'FILMED IN 2008', W/2, 850, 76, GOLD, 0, back((u - 0.6)/0.3, 1.5))

def sh_cap(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); beach(T, t)
    seal(T, t, 700, 780, 1.1, asleep=False)
    T.shape(ellipse_pts(700 + 230*1.1, 780 - 60*1.1, 60, 26), MINT, lw=6)
    T.glow(700 + 230*1.1, 780 - 66, 20, MINT, ((2.0, 0.3*(0.5 + 0.5*math.sin(t*7))),))
    old = (T.cx, T.cy, T.z); cam(T, 960, 540, 1.0)
    T.shape(rect(1200, 260, 640, 260), '#101830', lw=7)
    T.stroke([(1220 + i*10, 390 + 40*math.sin(i*0.5 + t*4)*(1 if u > 1.6 else 0.3)) for i in range(60)], lw=5, col=GOLD)
    label(c, 'BRAIN WAVES', 1520, 600, 70, GOLD, 0, back((u - 0.8)/0.3, 1.5))
    label(c, 'SENSOR CAP', 960, 120, 90, MINT, -0.02, back((u - 0.3)/0.3, 1.5))
    T.cx, T.cy, T.z = old

def sh_island(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 540, 1.0 + 0.012*u); antarctic(T, t)
    colony(T, t, u)
    for x in (330, 700, 1080, 1450, 1760): T.dot(x, FLOOR - 300 + 10*math.sin(t*3 + x), 9, MINT)
    label(c, '14 PENGUINS', 520, 150, 90, '#ffffff', -0.02, back((u - 0.4)/0.3, 1.5))
    label(c, 'NEAR ANTARCTICA', 1380, 150, 76, SKYB, -0.02, back((u - 1.6)/0.3, 1.5))

sh_400 = card('400+', 'NAPS EVERY HOUR!', GOLD, lambda T, t, u: penguin(T, t, 1620, 860, 0.8, blink=(t*3 % 1) < 0.5), '10,000 / 24 HOURS', bgc=('#1f3a5a', '#2a4a6e'))

def sh_when(T, t, t0):
    kiko_r(lambda T, t, u: frigate(T, t, 1440, 300 + 20*math.sin(t), 0.26, asleep=False), 'WHEN DOES IT SLEEP?', PINK, brow=0.9, sm=0.2, o=0.6, er=52, look=(0.6, -0.5))(T, t, t0)

def sh_flower(T, t, t0):
    u = t - t0; c = T.c
    cam(T, 960, 560, 1.15 - 0.02*u); seabed(T, t, 0.1)
    jelly(T, t, 700, 900, 1.3); jelly(T, t, 1300, 910, 0.9)
    label(c, 'UPSIDE DOWN', W/2, 120, 96, '#ffffff', -0.02, back((u - 0.3)/0.3, 1.5))
    label(c, 'LIKE A LITTLE FLOWER', W/2, 240, 76, MINT, 0, back((u - 2.4)/0.3, 1.5))

def sh_adorable(T, t, t0):
    kiko_r(lambda T, t, u: (T.shape(rect(1310, 160, 270, 220), '#14183a', lw=6), jelly(T, t, 1445, 370, 0.45, night=True)), 'ADORABLE!', PINK,
           closed=True, sm=1.0, brow=0.6, armF=((-120, -230), 10))(T, t, t0)

def sh_weird(T, t, t0):
    two_r(txt='EVERYONE SLEEPS!', col=MINT, kp=dict(brow=0.8, sm=1.0, er=50, armF=((-60, -250), 10)))(T, t, t0)

# ---------------- assembly
def punch(fn, z=1.12, dx=0.0):
    def g(T, t, t0):
        c = T.c; c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2 + dx, -H/2)
        fn(T, t, t0); c.restore()
    return g

SHOT_BY_LINE = [
    sh_o1, sh_o2, sh_steer, sh_o3, sh_o4, sh_o5, sh_o6, sh_koala, sh_dreamjob, sh_leaves, sh_power, sh_bat, sh_sloths, sh_sloth, sh_framed, sh_eleph, sh_eat, sh_tracked, sh_lie, sh_grumpy, sh_46, sh_2days, sh_you, sh_between, sh_dq, sh_breath, sh_half, sh_awakehalf, sh_eye, sh_oneeye, sh_swap, sh_halfnap, sh_cousins, sh_vertical, sh_film, sh_forest, sh_7pct, sh_lt2, sh_rehook, sh_seal, sh_cap, sh_spiral, sh_falldream, sh_spiral2, sh_beachnap, sh_holiday, sh_penguins, sh_island, sh_4sec, sh_10k, sh_400, sh_11h, sh_blinknap, sh_days, sh_when, sh_sensors, sh_bursts, sh_onland, sh_12h, sh_jelly, sh_flower, sh_nobrain, sh_test12, sh_adorable, sh_test3, sh_sleepover, sh_older, sh_boom, sh_r1, sh_r2, sh_r3, sh_weird, sh_poll, sh_pick, None,
]
REACT = {sh_steer, sh_power, sh_2days, sh_when, sh_adorable, sh_o4, sh_dreamjob, sh_sloths, sh_framed, sh_grumpy, sh_dq, sh_oneeye, sh_halfnap, sh_forest, sh_lt2, sh_falldream, sh_holiday,
         sh_10k, sh_blinknap, sh_onland, sh_sleepover, sh_boom, sh_pick}

def shots(LK):
    assert len(SHOT_BY_LINE) == len(LINES), (len(SHOT_BY_LINE), len(LINES))
    EDL = []
    for i, fn in enumerate(SHOT_BY_LINE):
        if fn is None:
            f0 = lambda T, t, a=L(i - 2): sh_poll(T, t, a)
            EDL.append((L(i), f0)); continue
        t0 = 0.0 if i == 0 else L(i)
        EDL.append((t0, (lambda T, t, f=fn, a=t0: f(T, t, a))))
        dur = (S(i + 1) if i + 1 < len(LINES) else TOTAL) - t0
        if dur > 5.5 and fn not in (sh_spiral, sh_46, sh_4sec, sh_days, sh_swap):
            tm = t0 + dur/2
            g = punch(fn, 1.12, 50) if fn in REACT else punch(fn, 1.06, -30)
            EDL.append((tm, (lambda T, t, f=g, a=t0: f(T, t, a))))
        if i > 0: SFX.append((t0, 'swoop' if i % 3 == 0 else 'pop2', 0.14))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst
    burst(c, 1920, 1080, 620, 560, '#2a7ae0', '#0b1a40')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    for i in range(10):
        wx = i*200; T.stroke([(wx, 980), (wx + 60, 960), (wx + 120, 980)], lw=8, col='#9fd0ff')
    frigate(T, 3.0, 640, 560, 1.35, asleep=True)
    zzz(T, 0.4, 860, 380, 1.8)
    draw_kiko(T, dict(t=3.0, x=1560, y=1560, s=1.3, face=-1, look=(-0.7, -0.6), brow=0.9, sm=-0.9, o=1.0, er=54, armF=((-60, -260), 10), armB=((60, -260), -10)))
    big_text(c, 'ASLEEP', 1440, 170, 170, max_w=880)
    big_text(c, 'WHILE FLYING?!', 1440, 340, 130, hl=1, hl_col='#ffd43b', max_w=880)
    emoji_burst(c, 330, 880, 170, 'HALF BRAIN!', '#ff4fa3', -0.1)
