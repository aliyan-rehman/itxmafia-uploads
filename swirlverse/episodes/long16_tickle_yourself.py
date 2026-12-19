# SPINE: Kiko's feather does nothing on his own foot but makes him howl in Nova's hand, so Nova follows the brain's "it's just you"
# message from the cerebellum to a tickle robot, laughing rats and apes, and finally to why every fight gets harder: your own push feels weaker.
"""LONG16 - Why Can't You TICKLE Yourself? (The Science of Tickling) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-19): 'tickle' is the #1 YouTube search term that brings viewers to the channel (43 views in 28 days, plus 'tickling'
6 and 'tickle animation' 5, ops/audience.json). DAILY_RUN 'funnel first': deep dive on the Short 'Why Can't You TICKLE Yourself?'
(XT-0LoOVxo8, 2026-11-25). The Short covered only the 0.2 s prediction idea; this long adds two kinds of tickle, the robot, the
blindfold machine test, laughing rats and apes, crickets and force escalation. Last body/psychology long was 2026-11-29.
Competition: generic 'why can't you tickle yourself' explainers; our angle ends on the force-escalation twist (why fights get worse).
Research gate: curiosity 5, relatable 5 (everyone has tried it), visual 4 (robot, giggling rats, finger lever), certainty 5, freshness 3 = 22/25.
Facts and sources (2+ each):
- Knismesis (light, feather-like, itchy, little laughter) vs gargalesis (harder, laughter-inducing); named by G. Stanley Hall and Arthur
  Allin, 1897, American Journal of Psychology; you can trigger knismesis in yourself but usually not gargalesis (Wikipedia 'Knismesis and
  gargalesis' citing Hall & Allin 1897; SAGE Encyclopedia of Humor Studies 'Tickling').
- The cerebellum predicts sensations caused by your own movement; somatosensory cortex and anterior cingulate are less active during
  self-tickling (Blakemore, Scientific American 2003; UCL News 2016; EU Horizon Magazine 2020; Blakemore, Wolpert & Frith NeuroImage 1999).
- Robot study: Blakemore, Frith & Wolpert, J Cogn Neurosci 11:551 (1999), 16 subjects, foam on a robot over the right palm moved by the left
  hand; delays of 100, 200, 300 ms and rotations of 30, 60, 90 degrees; tickliness rose from 0 to 200 ms; at 200-300 ms no significant
  difference from external touch; 90 degrees also raised ratings (paper PDF; NeuroImage 1999 citing it; Scientific American 2003).
- Harris 'Mechanical Meg': blindfolded subjects believed a machine tickled them, an assistant hid under the table; they giggled and squirmed
  anyway; Harris thought ticklish laughter is more like a reflex (Psychology Today 1996; American Scientist 1999 'The Mystery of Ticklish
  Laughter'). Caveat noted: maybe the robot idea itself was funny, so the script says 'she thought'.
- Rats: Ishiyama & Brecht, Science 354:756 (2016), Berlin (Humboldt University / Bernstein Center); ultrasonic ~50 kHz giggles humans can't
  hear; belly most ticklish; 'joy jumps' and chasing the hand; anxious rats (raised platform, bright light) laughed less; stimulating the
  somatosensory cortex made untouched rats giggle (Science News; NPR; National Geographic; EurekAlert/AAAS). Panksepp & Burgdorf showed rats are
  ticklish (National Geographic; EU Horizon).
- Apes: Davila Ross, Owren & Zimmermann, Current Biology 2009: 21 infant and juvenile orangutans, gorillas, chimpanzees and bonobos plus 3 human
  babies; laughter traced back at least 10-16 million years to the last common ancestor of humans and great apes; apes can laugh on both the
  in- and out-breath, humans on the out-breath (NPR; National Geographic; EurekAlert).
- Crickets perceive their own chirps as quieter / a corollary discharge keeps hearing sensitive while singing (EU Horizon Magazine 2020 citing
  J Neurosci 2003; Poulet & Hedwig, Nature 2002).
- Force escalation: Shergill, Bays, Frith & Wolpert, Science 301:187 (2003), six pairs, start 0.25 N, told to match the force they felt;
  38% mean escalation on each turn over eight turns; self-generated force perceived as about half as strong; explains why children in a
  tit-for-tat fight each say the other hit harder; also why you can't tickle yourself (paper PDF; UCL News July 2003).
Original cast only. No real people named or drawn, no brands. Family friendly (tickling only when everyone is laughing)."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open
 K("Watch this. I'm going to tickle myself. Feather, go!", 1, "Watch this. I'm going to TICKLE MYSELF. Feather, go!"),
 K("Nothing. Not even a tiny giggle.", 1, "Nothing. Not even a tiny giggle."),
 N("Now, let me try.", 1),
 K("Ha ha ha! Stop! Stop! Same feather! Why does it work when you do it?!", 1, "Ha ha ha! STOP! Same feather! Why does it work when YOU do it?!"),
 N("Because your brain has a secret. And scientists once built a robot, just to trick it.", 1, "Because your brain has a SECRET. And scientists once built a ROBOT, just to trick it."),
 N("By the end, you'll know how to almost tickle yourself, why rats laugh, and why kids in a fight always say: you hit me harder!", 1,
   "By the end, you'll know how to ALMOST tickle yourself, why RATS laugh, and why kids in a fight always say: \"You hit me HARDER!\""),
 K("Okay, I'm staying. But keep that feather away from me!", 1, gap=0.8),
 # 2 two kinds of tickle
 N("First, there isn't just one kind of tickle. There are two.", 2, "First, there isn't just ONE kind of tickle. There are TWO."),
 N("The light one, like a feather, or a bug crawling on your arm, feels itchy. It even has a name. Knismesis.", 2,
   "The LIGHT one, like a feather, or a bug crawling on your arm, feels ITCHY. It even has a name: KNISMESIS."),
 K("Knis what?!", 2, "Knis-WHAT?!"),
 N("And the strong one, fingers poking your ribs, makes you laugh out loud. That one is called gargalesis.", 2,
   "And the STRONG one, fingers poking your ribs, makes you LAUGH out loud. That one is called GARGALESIS."),
 K("Sounds like gargling!", 2),
 N("Two scientists named them back in eighteen ninety seven. And here's the clue. You can give yourself the itchy kind. But almost nobody can give themselves the laughing kind.", 2,
   "Two scientists named them back in 1897. And here's the clue: you CAN give yourself the itchy kind. But almost nobody can give themselves the LAUGHING kind."),
 K("So my feather failed at the laughing kind.", 2),
 N("Exactly. So what's stopping you?", 2, gap=0.8),
 # 3 the brain predicts
 N("Your brain is always predicting. Every time you move, it guesses what you're about to feel.", 3, "Your brain is always PREDICTING. Every time you move, it guesses what you're about to feel."),
 N("Down at the back of your brain is the cerebellum. Think of it as a fortune teller for your body.", 3,
   "Down at the back of your brain is the CEREBELLUM. Think of it as a FORTUNE TELLER for your body."),
 K("A tiny fortune teller in my head?!", 3),
 N("When your own hand moves, it sends a message. Heads up! This touch is just you.", 3, "When your own hand moves, it sends a message: \"Heads up! This touch is just YOU.\""),
 N("And the parts of the brain that feel touch, turn the volume down.", 3, "And the parts of the brain that feel touch... turn the VOLUME DOWN."),
 K("So my brain spoils its own surprise!", 3),
 N("Right! But when someone else tickles you, there's no warning. Your brain can't predict where the next poke is coming from. So you feel all of it.", 3,
   "Right! But when someone ELSE tickles you, there's no warning. Your brain can't predict the next poke. So you feel ALL of it."),
 K("That's why Grandpa's sneak attacks are the worst!", 3, gap=0.8),
 # 4 the tickle robot
 N("So scientists in London put it to the test. With a tickle robot.", 4, "So scientists in London put it to the test. With a TICKLE ROBOT."),
 N("You hold a handle in one hand. When you move it, a robot moves a soft piece of foam across your other palm.", 4,
   "You hold a handle in one hand. When you move it, a robot moves a soft piece of FOAM across your other palm."),
 K("So I'm tickling myself, but with a robot!", 4),
 N("Yes. And it still didn't tickle much. The brain knew. Then, they added a tiny delay.", 4, "Yes. And it still didn't tickle much. The brain KNEW. Then, they added a tiny DELAY."),
 N("A tenth of a second. Then two tenths. Then three.", 4, "0.1 seconds. Then 0.2. Then 0.3."),
 K("That's about as quick as a blink!", 4),
 N("And as the delay grew, people said it felt more tickly. At a fifth of a second, it felt just like being tickled by someone else!", 4,
   "And as the delay grew, people said it felt MORE tickly. At 0.2 seconds, it felt just like being tickled by SOMEONE ELSE!"),
 K("So a slow robot can beat my brain?!", 4),
 N("Even twisting the foam's direction worked. Turn it far enough, and the brain's guess is wrong. And wrong means tickly.", 4,
   "Even twisting the foam's DIRECTION worked. Turn it far enough, and the brain's guess is WRONG. And wrong means TICKLY."),
 K("Brain, you've been hacked!", 4, gap=0.8),
 # 5 blindfold machine
 K("But wait. Maybe I only laugh because it's a person. Like a game.", 5, "But wait. Maybe I only laugh because it's a PERSON. Like a game."),
 N("Great question! A scientist tested that too. People were blindfolded, and told that a tickle machine would tickle them.", 5,
   "Great question! A scientist tested that too. People were BLINDFOLDED, and told that a TICKLE MACHINE would tickle them."),
 N("But secretly, it was a person, hiding under the table!", 5, "But secretly, it was a PERSON, hiding under the table!"),
 K("Sneaky!", 5),
 N("And the people giggled and squirmed anyway. Even though they thought it was just a machine.", 5, "And the people GIGGLED and SQUIRMED anyway. Even though they thought it was just a machine."),
 N("So she thought ticklish laughter works a bit like a reflex. It doesn't need a joke.", 5, "So she thought ticklish laughter works a bit like a REFLEX. It doesn't need a joke."),
 K("So it's not funny. It's just tickly!", 5),
 N("But the weirdest part is still coming. Because we are not the only ones who laugh when we're tickled.", 5,
   "But the WEIRDEST part is still coming. Because we are NOT the only ones who laugh when we're tickled.", gap=0.8),
 # 6 rats
 N("Meet a rat. Scientists in Berlin gently tickled rats, on the back, and on the belly.", 6, "Meet a RAT. Scientists in Berlin gently tickled rats, on the back, and on the belly."),
 K("And they laughed?!", 6),
 N("They did! Tiny squeaky giggles. But so high pitched, that human ears can't hear them. You need a special microphone.", 6,
   "They did! Tiny squeaky giggles. But so HIGH-PITCHED, that human ears can't hear them. You need a special microphone."),
 K("Secret rat laughter!", 6),
 N("The belly was the most ticklish spot. And the rats jumped for joy, and chased the scientist's hand around the cage, to get more tickles.", 6,
   "The BELLY was the most ticklish spot. And the rats JUMPED FOR JOY, and chased the scientist's hand around the cage, to get MORE tickles."),
 N("But when a rat felt nervous, up on a high platform, or under bright lights, it laughed much less.", 6,
   "But when a rat felt NERVOUS, up on a high platform, or under bright lights, it laughed much LESS."),
 K("Same! You can't tickle me when I'm scared.", 6),
 N("And when the scientists gently switched on the touch part of the brain, with no tickling at all, the rats giggled anyway!", 6,
   "And when the scientists gently switched on the TOUCH part of the brain, with no tickling at all, the rats giggled ANYWAY!"),
 K("A laugh button?!", 6, gap=0.8),
 # 7 apes
 N("And our closest cousins? Scientists recorded young apes being tickled. Orangutans, gorillas, chimpanzees and bonobos. And human babies too.", 7,
   "And our closest cousins? Scientists recorded young APES being tickled: orangutans, gorillas, chimps and bonobos. And human BABIES too."),
 K("Who laughed the best?", 7),
 N("They all laughed! But apes can laugh while breathing in, and out. Hah, hah, hah, hah.", 7, "They ALL laughed! But apes can laugh while breathing IN, and OUT. Hah-hah-hah-hah."),
 K("Hah hah hah! I'm a chimp!", 7),
 N("By comparing all those laughs, scientists think tickle laughter goes back at least ten million years. To an ancestor we share with the great apes.", 7,
   "By comparing all those laughs, scientists think tickle laughter goes back at least 10 MILLION YEARS. To an ancestor we share with the great apes."),
 K("So tickling is older than jokes!", 7, "So tickling is OLDER than jokes!"),
 N("Much older. Laughing came first. Jokes came later.", 7, gap=0.8),
 # 8 crickets
 N("And this brain trick isn't just for tickles. Meet a cricket.", 8, "And this brain trick isn't just for tickles. Meet a CRICKET."),
 N("A cricket chirps really loudly. But while it sings, its brain turns down the sound of its own chirps.", 8,
   "A cricket chirps really LOUDLY. But while it sings, its brain turns DOWN the sound of its own chirps."),
 K("So it doesn't deafen itself!", 8),
 N("Exactly. Your own touch, its own chirp. The brain turns you down, so it can notice everything else.", 8,
   "Exactly. Your own touch, its own chirp. The brain turns YOU down, so it can notice EVERYTHING ELSE."),
 K("So my brain thinks I'm boring?!", 8),
 N("Kind of! But that has one surprising side effect. And you've probably seen it happen.", 8, "Kind of! But that has one SURPRISING side effect. And you've probably seen it happen.", gap=0.8),
 # 9 force escalation
 N("Scientists in London sat people in pairs. Each one rested a finger under a little lever.", 9, "Scientists in London sat people in PAIRS. Each one rested a finger under a little lever."),
 N("First, a small push on one person's finger. Then they took turns pushing back, with exactly the same force they had felt.", 9,
   "First, a small push on one person's finger. Then they took turns pushing back, with EXACTLY the same force they had felt."),
 K("Easy. Fair is fair.", 9),
 N("But nobody pushed back the same. Every turn, the push got almost forty percent harder.", 9, "But nobody pushed back the same. Every turn, the push got almost 40% HARDER."),
 K("What?!", 9),
 N("In just eight turns, a gentle tap became a big squish. And both people thought they were being fair.", 9,
   "In just 8 turns, a gentle tap became a BIG SQUISH. And both people thought they were being FAIR."),
 N("Because your own push feels weaker to you. About half as strong. So to feel fair, you push harder.", 9,
   "Because your OWN push feels weaker to you. About HALF as strong. So to feel fair, you push HARDER."),
 K("So when two kids yell, you hit me harder! They both really feel it?!", 9, "So when two kids yell \"You hit me HARDER!\"... they BOTH really feel it?!"),
 N("Yes! Both of them are telling the truth. That's how little pokes turn into big fights.", 9, "Yes! BOTH of them are telling the truth. That's how little pokes turn into BIG fights."),
 K("Mind. Blown.", 9, "Mind. BLOWN."),
 N("So next time, before you push back, remember. Your brain is turning you down.", 9, "So next time, before you push back, remember: your brain is turning YOU down.", gap=0.8),
 # 10 recap + poll
 N("Quick recap. You can't tickle yourself, because your cerebellum predicts the touch, and turns it down.", 10,
   "Quick recap. You can't tickle yourself, because your CEREBELLUM predicts the touch, and turns it down."),
 N("A delay of a fifth of a second can fool it. Rats laugh. Apes laugh. And your own push always feels weaker.", 10,
   "A delay of 0.2 seconds can fool it. Rats laugh. Apes laugh. And your own push always feels WEAKER."),
 K("And always stop tickling when someone says stop!", 10, "And always STOP tickling when someone says stop!"),
 N("Exactly. Tickling is only fun when everyone's laughing. Now, your turn. Where are you most ticklish? Your feet? Or your armpits?", 10,
   "Exactly. Tickling is only fun when everyone's laughing. Now, your turn: where are YOU most ticklish? Your FEET? Or your ARMPITS?"),
 K("Feet! Definitely feet!", 10, "FEET! Definitely feet!"),
 N("Tell us in the comments. A new parallel world, every day.", 10, gap=1.8),
]
CHAPTERS = {1: 'Can you tickle yourself?', 2: 'The two kinds of tickle', 3: 'Your brain predicts your touch', 4: 'The tickle robot',
            5: 'Does tickling need a person?', 6: 'Rats laugh too', 7: 'Apes laugh like us', 8: 'The cricket trick',
            9: 'Why fights get worse', 10: 'Recap + your pick'}
META = dict(id='long16_tickle_yourself', title="Why Can't You TICKLE Yourself? (The Science of Tickling) \U0001F300",
    description=("Why can't you tickle yourself? Nova and Kiko find out. Your cerebellum predicts the touch from your own hand and turns it down, "
                 "so self-tickling barely tickles. But a tickle robot with a 0.2-second delay can fool it!\n"
                 "You'll also learn the two kinds of tickle (knismesis and gargalesis), the blindfold 'tickle machine' test, why rats giggle "
                 "too high for us to hear and jump for joy, how apes laugh while breathing in and out (tickle laughter is at least 10 million "
                 "years old), the cricket that turns down its own chirps, and the experiment that shows why kids in a fight both say "
                 "'you hit me harder!'\n"
                 "Tickling is only fun when everyone is laughing: always stop when someone says stop.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: Blakemore, Frith & Wolpert, Journal of Cognitive Neuroscience 1999 (tickle robot) and NeuroImage 1999; Scientific "
                 "American (Blakemore, 2003); UCL News; EU Horizon Magazine 2020; Hall & Allin, American Journal of Psychology 1897; "
                 "Psychology Today 1996 and American Scientist 1999 (Harris); Ishiyama & Brecht, Science 2016, via Science News, NPR, National "
                 "Geographic and EurekAlert; Davila Ross et al., Current Biology 2009, via NPR and National Geographic; Poulet & Hedwig, Nature "
                 "2002; Shergill et al., Science 2003 (force escalation).\n\n"
                 "#tickle #brain #science #psychology #swirlverse"),
    tags=["why can't you tickle yourself", 'tickle', 'tickling', 'can you tickle yourself', 'why are we ticklish', 'science of tickling',
          'tickle robot', 'rats laugh when tickled', 'do animals laugh', 'cerebellum', 'knismesis gargalesis', 'brain facts',
          'tickle animation', 'psychology facts', 'swirlverse'])
THINK = (3, 4)

# ===== SHOTS =====
from longkit import *
import random
from toonline import noodle_pts
from toonchars import draw_baby

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
INK = '#1b1422'
SFX = []
DROPS = []

def rot(pts, cx, cy, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx)*ca - (y - cy)*sa, cy + (x - cx)*sa + (y - cy)*ca) for x, y in pts]
def tit(c, u, s, y=170, size=104, col=GOLD, d=0.3, rot_=-0.025, x=W/2): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def sub_(c, u, s, y=860, size=66, col='#ffffff', d=1.0, x=W/2): label(c, s, x, y, size, col, 0, back((u - d)/0.3, 1.5), FONT, 11)
def grad(T, top, bot, y1=1080):
    for i in range(10): T.flat(rect(-1500, -1500 + (i > 0)*(1500 + i*y1/10), 5000, (1500 + y1/10) if i == 0 else y1/10 + 2), mixc(top, bot, i/9))
    T.flat(rect(-1500, y1, 5000, 1500), bot)
BLUE = lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#1f2450', '#2c3366'))
PURP = lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#3a1f5a', '#4c2e72'))
TEAL = lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#14403f', '#1f5554'))
WARM = lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, '#5a2a1f', '#6e3a2c'))
ROOM = lambda T, t: (cam(T, 960, 540, 1.0), room(T, t, fridge=False))
def LAB(T, t):
    cam(T, 960, 540, 1.0); T.flat(rect(-500, -500, 3000, 2000), '#e4ecf6')
    for i in range(-2, 22): T.flat(rect(i*110, -500, 6, 1400), '#d2dceb')
    T.shape(rect(-200, 760, 2400, 600), '#9aa8c4', lw=8); T.shape(rect(-200, 760, 2400, 26), '#c4cee2', lw=6)

def kiko_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=-1, look=(-0.6, -0.2), brow=0.7, sm=0.6, er=48); P.update(kw)
    draw_kiko(T, kiko_talk(t, P))
def nova_at(T, t, x, y, s, **kw):
    P = dict(x=x, y=y, s=s, face=1, look=(0.6, -0.2), brow=0.7, sm=0.6); P.update(kw)
    draw_nova(T, nova_talk(t, P))
def hand_xy(who, x, y, s, face, armF):
    sh = (-72, -385) if who == 'N' else (-66, -355)
    return x + face*(sh[0] + armF[0][0])*s, y + (sh[1] + armF[0][1])*s

# ---------------------------------------------------------------- props
def feather(T, t, x, y, s=1.0, ro=0.0, wig=True):
    """an original pink feather, quill end at (x, y), pointing up-right by ro"""
    a = ro + (0.18*math.sin(t*14) if wig else 0.0); R = lambda p: rot(p, x, y, a)
    T.stroke(R([(x, y), (x + 260*s, y - 10*s)]), lw=max(4, 7*s), col='#fff6e0')
    vane = [(x + 60*s, y - 4*s)] + [(x + (60 + 200*i/8)*s, y - (40 + 18*math.sin(i*0.9))*s*math.sin(math.pi*i/8) - 4*s) for i in range(9)] + \
           [(x + 290*s, y - 10*s)] + [(x + (260 - 200*i/8)*s, y + (36 + 16*math.cos(i*1.1))*s*math.sin(math.pi*(8 - i)/8) - 8*s) for i in range(9)]
    T.shape(R(vane), '#ff8ad0', shadow='#e060a8', shade_dir=(0, 1), shade_w=0.3, lw=max(3, 6*s))
    T.stroke(R([(x + 40*s, y), (x + 285*s, y - 10*s)]), lw=max(3, 5*s), col='#ffffff')
    for k in range(5): T.stroke(R([(x + (90 + k*40)*s, y - 6*s), (x + (110 + k*40)*s, y - 34*s)]), lw=max(2, 3*s), col='#ffd0ea')

def foot(T, x, y, s=1.0, wig=0.0, t=0.0):
    """bare sole of a foot, seen from below (heel at the bottom)"""
    w = 6*math.sin(t*30)*wig
    T.shape([(x + 110*s*math.cos(a), y + 170*s*math.sin(a) - (30*s if math.sin(a) < 0 else 0)) for a in [i*2*math.pi/40 for i in range(40)]], '#ffcfa8', shadow='#eaa982', shade_dir=(1, 0.2), shade_w=0.2, lw=8)
    T.shape(ellipse_pts(x - 10*s, y + 20*s, 60*s, 90*s, 24), '#ffc2a0', line=False)
    for i, (dx, r) in enumerate(((-62, 34), (-18, 26), (20, 23), (54, 20), (82, 17))):
        T.shape(ellipse_pts(x + dx*s + (w if i % 2 else -w), y - 225*s + abs(dx)*0.35*s, r*s, r*1.2*s, 16), '#ffcfa8', lw=6)

def palm(T, x, y, s=1.0, up=True):
    """open hand, palm up, fingers pointing up"""
    T.shape(rect(x - 60*s, y + 70*s, 120*s, 150*s), '#ff8a1f', lw=7)
    for i, (dx, ln) in enumerate(((-66, 120), (-22, 150), (22, 145), (64, 118))):
        T.shape([(x + (dx - 18)*s, y - 40*s), (x + (dx - 18)*s, y - (40 + ln)*s), (x + (dx + 18)*s, y - (40 + ln)*s), (x + (dx + 18)*s, y - 40*s)], '#ffcfa8', lw=6)
    T.shape([(x - 90*s, y + 20*s), (x - 170*s, y - 50*s), (x - 150*s, y - 80*s), (x - 70*s, y - 30*s)], '#ffcfa8', lw=6)
    T.shape(ellipse_pts(x, y + 10*s, 95*s, 90*s, 30), '#ffcfa8', shadow='#eaa982', shade_dir=(1, 0.3), shade_w=0.2, lw=7)
    T.stroke([(x - 50*s, y), (x + 40*s, y - 20*s)], lw=4, col='#d98a66'); T.stroke([(x - 40*s, y + 30*s), (x + 50*s, y + 20*s)], lw=4, col='#d98a66')

def foam(T, x, y, s=1.0):
    T.shape([(x + 70*s*math.cos(a)*(1 + 0.08*math.sin(5*a)), y + 34*s*math.sin(a)) for a in [i*2*math.pi/30 for i in range(30)]], '#ffe66b', shadow='#e8c23a', shade_dir=(0, 1), shade_w=0.3, lw=6)
    for k in range(6): T.dot(x - 40*s + k*16*s, y - 6*s + (k % 2)*10*s, 4*s, '#d8b030')

def robot_arm(T, t, x, y, tipx, tipy, col='#8fa0c8'):
    """a simple lab robot arm from a base at (x, y) to a tip"""
    T.shape(rect(x - 90, y - 40, 180, 60), '#5a6688', lw=7)
    ex, ey = (x + tipx)/2 - 40, min(y, tipy) - 160
    T.shape(noodle_pts((x, y - 30), (ex, ey), 0, 40, 36), col, lw=7); T.shape(ellipse_pts(ex, ey, 36, 36, 20), '#5a6688', lw=6)
    T.shape(noodle_pts((ex, ey), (tipx, tipy - 50), 0, 32, 26), col, lw=7)
    T.dot(x - 50, y - 10, 9, '#7dff9a' if (t*2) % 1 < 0.5 else '#2a6a3a')

def handle_box(T, t, x, y, mv):
    T.shape(rect(x - 140, y - 40, 280, 70), '#5a6688', lw=7)
    T.stroke([(x, y - 40), (x + mv, y - 170)], lw=22, col='#3a3f5a'); T.shape(ellipse_pts(x + mv, y - 190, 40, 40, 20), RED, lw=7)

def dial(T, c, t, x, y, r, frac, txt, col=GOLD):
    """stopwatch-like delay meter"""
    T.shape(ellipse_pts(x, y, r, r, 48), '#ffffff', shadow='#d6d3e6', shade_dir=(1, 0.4), shade_w=0.18, lw=9)
    T.shape(rect(x - 22, y - r - 44, 44, 40), '#5a6688', lw=6)
    a0 = -math.pi/2; a1 = a0 + 2*math.pi*frac
    if frac > 0.01: T.shape([(x, y)] + [(x + r*0.82*math.cos(a0 + (a1 - a0)*i/30), y + r*0.82*math.sin(a0 + (a1 - a0)*i/30)) for i in range(31)], col, lw=0, line=False, alpha=0.8)
    T.stroke([(x, y), (x + r*0.8*math.cos(a1), y + r*0.8*math.sin(a1))], lw=10, col=RED); T.dot(x, y, 14)
    label(c, txt, x, y + r + 70, 80, col, 0, 1.0)

def tickle_meter(c, x, y, k, w=560, txt='TICKLE-O-METER'):
    c.save(); c.set_source_rgb(*LINE); c.rectangle(x - w/2 - 8, y - 38, w + 16, 76); c.fill()
    c.set_source_rgba(*hexc('#3a2e63')); c.rectangle(x - w/2, y - 30, w, 60); c.fill()
    g = cairo.LinearGradient(x - w/2, 0, x + w/2, 0); g.add_color_stop_rgb(0, *hexc('#7dff9a')[:3]); g.add_color_stop_rgb(0.6, *hexc('#ffd43b')[:3]); g.add_color_stop_rgb(1, *hexc('#ff2d55')[:3])
    c.set_source(g); c.rectangle(x - w/2, y - 30, w*clamp(k), 60); c.fill(); c.restore()
    label(c, txt, x, y - 76, 46, '#ffffff', 0, 1.0, FONT, 8)

def rat(T, t, x, y, s=1.0, face=1, laugh=0.0, jump=0.0, belly=False):
    """an original pet rat (brown-grey, long pink tail)"""
    f = face; j = -abs(math.sin(t*6))*90*s*jump; Y = y + j; b = 3*math.sin(t*20)*laugh
    P = lambda pts: [(x + f*a*s, Y + q*s + b) for a, q in pts]
    T.stroke(P([(-130, 20), (-240, 60), (-330, 20), (-400, 70)]), lw=max(5, 11*s), col='#ffa8b8')
    if belly:
        T.shape(P(ellipse_pts(0, 0, 150, 80, 36)), '#b9a8a0', shadow='#978278', shade_dir=(0, -1), shade_w=0.2, lw=8)
        T.shape(P(ellipse_pts(0, 10, 110, 50, 30)), '#f4e6dc', lw=5)
        for sx in (-70, 60): T.stroke(P([(sx, -40), (sx + 10, -110)]), lw=max(5, 12*s), col='#ffb3c0')
    else: T.shape(P(ellipse_pts(0, 0, 160, 90, 36)), '#b9a8a0', shadow='#978278', shade_dir=(1, 0.3), shade_w=0.22, lw=8)
    for sx in (-80, 70): T.shape(P(ellipse_pts(sx, 80, 26, 14, 12)), '#ffb3c0', lw=5)
    T.shape(P([(110, -60), (220, -70), (300, -20), (240, 30), (130, 40)]), '#c4b4ac', lw=8)
    T.shape(P(ellipse_pts(150, -95, 42, 46, 20)), '#c4b4ac', lw=7); T.shape(P(ellipse_pts(150, -95, 24, 28, 14)), '#ffb3c0', lw=4)
    T.dot(x + f*305*s, Y - 22*s + b, 12*s, '#ff6f9a')
    ex, ey = x + f*215*s, Y - 40*s + b
    if laugh > 0.3: T.stroke([(ex - 16*s, ey), (ex, ey - 12*s), (ex + 16*s, ey)], lw=max(4, 7*s))
    else: T.dot(ex, ey, 11*s); T.dot(ex + 3*s, ey - 4*s, 4*s, '#ffffff')
    if laugh > 0.3: T.shape(P([(230, 0), (280, -2), (262, 24)]), '#5a1630', lw=4)
    for k in range(3): T.stroke(P([(290, -20 + k*12), (360, -40 + k*25)]), lw=3, col='#5a4a44')

def waves(T, t, x, y, n=3, col=SKYB, sc=1.0):
    for k in range(n):
        ph = ((t*1.6 + k/n) % 1); r = (40 + 160*ph)*sc
        T.stroke([(x + r*math.cos(a), y + r*math.sin(a)) for a in [-0.7 + 1.4*i/14 for i in range(15)]], lw=8, col=col, alpha=1 - ph)

def ape(T, t, x, y, s=1.0, laugh=0.0, col='#6a4a3a', facecol='#e8c4a0', hair=None):
    """an original young ape face + shoulders (generic, not a specific animal character)"""
    o = 0.4 + 0.6*abs(math.sin(t*10)) if laugh else 0.0
    T.shape(ellipse_pts(x, y + 260*s, 230*s, 150*s, 36), col, lw=8)
    for sx in (-1, 1): T.shape(ellipse_pts(x + sx*170*s, y - 10*s, 56*s, 64*s, 20), col, lw=7); T.shape(ellipse_pts(x + sx*170*s, y - 10*s, 30*s, 36*s, 14), facecol, lw=5)
    T.shape(ellipse_pts(x, y - 20*s, 175*s, 185*s, 44), col, shadow=mixc(col, '#000000', 0.25), shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    if hair: T.shape([(x - 120*s, y - 150*s), (x - 60*s, y - 260*s), (x, y - 190*s), (x + 70*s, y - 270*s), (x + 120*s, y - 150*s)], hair, lw=7)
    T.shape(ellipse_pts(x - 52*s, y - 50*s, 62*s, 66*s, 22) [::-1], facecol, lw=0, line=False); T.shape(ellipse_pts(x + 52*s, y - 50*s, 62*s, 66*s, 22), facecol, lw=0, line=False)
    T.shape(ellipse_pts(x, y + 60*s, 120*s, 90*s, 30), facecol, lw=7)
    for sx in (-1, 1):
        if laugh: T.stroke([(x + sx*52*s - 22*s, y - 46*s), (x + sx*52*s, y - 62*s), (x + sx*52*s + 22*s, y - 46*s)], lw=max(4, 8*s))
        else: T.dot(x + sx*52*s, y - 50*s, 14*s); T.dot(x + sx*52*s + 4*s, y - 55*s, 5*s, '#ffffff')
    T.dot(x - 16*s, y + 20*s, 7*s); T.dot(x + 16*s, y + 20*s, 7*s)
    if laugh: T.shape(ellipse_pts(x, y + 80*s, 70*s, 40*s*o + 6*s, 24), '#5a1630', lw=6); T.shape(rect(x - 44*s, y + 52*s, 88*s, 16*s), '#ffffff', lw=3)
    else: T.stroke([(x - 50*s, y + 80*s), (x, y + 92*s), (x + 50*s, y + 80*s)], lw=max(4, 7*s))

def baby(T, t, x, y, s=1.0, laugh=True):
    T.shape(ellipse_pts(x, y + 230*s, 190*s, 130*s, 30), '#9fd8ff', lw=8)
    T.shape(ellipse_pts(x, y, 170*s, 165*s, 40), '#ffd7b5', shadow='#f0b890', shade_dir=(1, 0.3), shade_w=0.2, lw=8)
    T.stroke([(x - 10*s, y - 165*s), (x + 20*s, y - 200*s), (x + 40*s, y - 180*s)], lw=8, col='#7a3b2e')
    for sx in (-1, 1): T.stroke([(x + sx*55*s - 22*s, y - 10*s), (x + sx*55*s, y - 28*s), (x + sx*55*s + 22*s, y - 10*s)], lw=8)
    o = 0.5 + 0.5*abs(math.sin(t*9)); T.shape(ellipse_pts(x, y + 70*s, 46*s, 30*s*o + 6*s, 20), '#5a1630', lw=6)
    for sx in (-1, 1): T.flat(ellipse_pts(x + sx*100*s, y + 40*s, 26*s, 16*s, 14), '#ff9a8a', 0.6)

def cricket(T, t, x, y, s=1.0, sing=0.0):
    """an original cartoon cricket, side view facing right"""
    rub = 10*math.sin(t*40)*sing
    for k, (a, b) in enumerate(((-60, 70), (20, 70), (90, 60))): T.stroke([(x + a*s, y + 20*s), (x + (a - 30)*s, y + b*s), (x + (a - 50)*s, y + (b + 30)*s)], lw=max(4, 8*s))
    T.stroke([(x - 80*s, y), (x - 170*s, y - 120*s), (x - 230*s, y + 90*s)], lw=max(6, 14*s), col='#4a7a2a')
    T.shape(ellipse_pts(x - 10*s, y, 170*s, 60*s, 30), '#5a8f34', shadow='#3f6a22', shade_dir=(0, 1), shade_w=0.3, lw=8)
    T.shape([(x - 160*s, y - 30*s), (x + 90*s, y - 60*s - rub*s), (x + 100*s, y - 20*s - rub*s), (x - 150*s, y + 10*s)], '#7ab84a', lw=6)
    T.shape(ellipse_pts(x + 170*s, y - 10*s, 60*s, 55*s, 22), '#5a8f34', lw=7)
    T.shape(ellipse_pts(x + 190*s, y - 26*s, 18*s, 20*s, 12), '#ffffff', lw=4); T.dot(x + 195*s, y - 24*s, 8*s)
    for sx in (0, 20): T.stroke([(x + (200 + sx)*s, y - 60*s), (x + (300 + sx*3)*s, y - (200 - sx)*s), (x + (400 + sx)*s, y - (180 + sx*2)*s)], lw=max(3, 5*s))

def lever(T, t, x, y, push, col='#ffcfa8', flip=1):
    """a finger resting under a lever; push 0..1 presses down"""
    T.shape(rect(x - 160, y, 320, 50), '#5a6688', lw=7)
    T.shape([(x - 150*flip, y - 10), (x + 40*flip, y - 10), (x + 70*flip, y - 50), (x - 150*flip, y - 50)], col, lw=6)
    T.shape(ellipse_pts(x + 50*flip, y - 30, 30, 22, 14), col, lw=6)
    T.shape(rect(x - 100, y - 74 - 20*(1 - push), 200, 22), '#c4cee2', lw=6)
    T.shape(rect(x - 14, y - 190 - 20*(1 - push), 28, 120), '#3a3f5a', lw=5)

def forcebar(T, c, x, y, h, col, txt=None):
    T.shape(rect(x - 50, y - h, 100, h), col, lw=7)
    if txt: label(c, txt, x, y - h - 50, 56, '#ffffff', 0, 1.0)

def brainview(T, t, x, y, s=1.0, cereb=0.0, touch=0.0):
    brain(T, x, y, s, 0.0, t)
    if cereb > 0:
        T.glow(x + 190*s, y + 150*s, 110*s, GOLD, ((1.7, 0.16*cereb), (1.3, 0.3*cereb)))
    T.shape(ellipse_pts(x + 190*s, y + 150*s, 120*s, 70*s, 30), mixc('#f08fae', '#ffd84d', cereb), lw=7)
    for k in range(4): T.stroke([(x + 90*s, y + 115*s + k*22*s), (x + 290*s, y + 115*s + k*22*s)], lw=4, col='#c06a8a')
    if touch > 0:
        T.glow(x - 20*s, y - 140*s, 90*s, PINK, ((1.6, 0.2*touch), (1.2, 0.4*touch)))
        T.shape(ellipse_pts(x - 20*s, y - 140*s, 60*s, 40*s, 20), mixc('#ffb3c8', '#ff4fa3', touch), lw=6)

def speaker(T, c, x, y, s, vol):
    """volume knob card: vol 0..1"""
    T.shape(rect(x - 160*s, y - 120*s, 320*s, 240*s), '#2a1f4a', lw=8)
    T.shape([(x - 110*s, y - 30*s), (x - 60*s, y - 30*s), (x, y - 90*s), (x, y + 90*s), (x - 60*s, y + 30*s), (x - 110*s, y + 30*s)], '#ffffff', lw=6)
    for k in range(3):
        if vol > k/3: T.stroke([(x + (40 + k*36)*s*math.cos(a)*1.0 + 0, y + (40 + k*36)*s*math.sin(a)) for a in [-0.8 + 1.6*i/10 for i in range(11)]], lw=8, col=GOLD)

def stamp(c, u, s, d, x=W/2, y=520, size=240, col='#ff2d55', ro=-0.12):
    if u < d: return
    k = 1 + 1.4*(1 - ease((u - d)/0.16)); c.save(); c.translate(x, y); c.rotate(ro); c.scale(k, k)
    c.select_font_face('Luckiest Guy', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); w = c.text_extents(s).x_advance + size*0.5; h = size*1.18
    c.rectangle(-w/2, -h/2, w, h); c.set_source_rgba(1, 1, 1, 0.94); c.fill_preserve(); c.set_source_rgba(*hexc(col)); c.set_line_width(size*0.1); c.stroke(); c.restore()
    label(c, s, x, y, size*k, col, ro, 1.0)

def hahas(c, t, x, y, n=4, col=GOLD, size=70):
    for k in range(n):
        ph = (t*1.3 + k/n) % 1
        label(c, 'HA!', x + 120*math.sin(k*2.1 + t), y - 260*ph, size*(0.7 + 0.5*ph), col, 0.2*math.sin(k + t*3), 1 - ph*0.5)

# ---------------------------------------------------------------- shot builders
def scene(bgf, draw, title=None, tcol=GOLD, sub=None, scol='#ffffff', ty=150, sy=860, tdel=0.3, sdel=1.2, tsize=None):
    def f(T, t, t0):
        u = t - t0; c = T.c; bgf(T, t); draw(T, t, u)
        if title: label(c, title, W/2, ty, tsize or (100 if len(title) < 22 else 78), tcol, -0.02, back((u - tdel)/0.3, 1.5))
        if sub: label(c, sub, W/2, sy, 64, scol, 0, back((u - sdel)/0.3, 1.5), FONT, 10)
    return f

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
    """big Kiko on the right over any background"""
    def f(T, t, t0):
        u = t - t0; bgf(T, t)
        if prop: prop(T, t, u)
        P = dict(brow=0.8, er=50, sm=0.5, look=(-0.5, -0.3)); P.update(kw)
        kiko_at(T, t, 1370, 1330, 1.6, **P)
        if txt: label(T.c, txt, tx, ty, 104 if len(txt) < 13 else 82 if len(txt) < 19 else 64, col, -0.04, back((u - 0.3)/0.3, 1.7))
    return f

# ---------------------------------------------------------------- 1 cold open
def sh_o1(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    A = ((-134, 115), 20)
    kiko_at(T, t, 1150, 1000, 1.0, face=-1, brow=-0.2, sm=0.2, look=(0.3, 0.6), armF=A)
    hx, hy = hand_xy('K', 1150, 1000, 1.0, -1, A); feather(T, t, hx, hy, 0.8, math.pi + 0.62)
    tit(c, u, 'CAN YOU TICKLE YOURSELF?', 150, 96, GOLD, 0.0)
    tickle_meter(c, 960, 900, 0.04 + 0.02*math.sin(t*5), 600)
def sh_o2(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    A = ((-134, 115), 20)
    kiko_at(T, t, 1150, 1000, 1.0, face=-1, brow=-0.9, sm=-0.6, look=(-0.6, 0.0), armF=A, lid=0.4)
    hx, hy = hand_xy('K', 1150, 1000, 1.0, -1, A); feather(T, t, hx, hy, 0.8, math.pi + 0.62)
    stamp(c, u, 'NOTHING.', 0.6, 520, 280, 150, '#5a68c8', -0.08); tickle_meter(c, 960, 900, 0.03, 600)
def sh_o3(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    A = ((262, 25), 20)
    nova_at(T, t, 860, 1000, 1.0, face=1, look=(0.8, 0.4), sm=0.9, brow=0.9, armF=A)
    kiko_at(T, t, 1400, 1000, 1.0, face=-1, brow=-0.6, sm=-0.4, look=(-0.7, 0.3))
    hx, hy = hand_xy('N', 860, 1000, 1.0, 1, A); feather(T, t, hx, hy, 1.1, -0.06, wig=u > 1.0)
    tickle_meter(c, 960, 160, 0.04, 600, 'NOVA TRIES')
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    A = ((262, 25), 20)
    nova_at(T, t, 860, 1000, 1.0, face=1, look=(0.8, 0.4), sm=0.9, brow=0.9, armF=A)
    kiko_at(T, t, 1400 + 10*math.sin(t*30), 1000, 1.0, face=-1, brow=1.0, sm=1.0, o=0.7, closed=True, armF=((-60, -260), 10), armB=((60, -260), -10), rot=0.05*math.sin(t*12))
    hx, hy = hand_xy('N', 860, 1000, 1.0, 1, A); feather(T, t, hx, hy, 1.1, -0.06)
    tickle_meter(c, 960, 160, ease(u/1.2)*0.97, 600, 'TICKLE-O-METER'); hahas(c, t, 1500, 420)
def sh_o5(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    mv = 90*math.sin(t*3)
    handle_box(T, t, 520, 760, mv); palm(T, 1300, 700, 1.1)
    k = clamp((u - 2.0)/0.4); robot_arm(T, t, 1650, 760, 1300 + 0.9*90*math.sin((t - 0.3*k)*3), 620)
    foam(T, 1300 + 0.9*90*math.sin((t - 0.3*k)*3), 600, 1.1)
    tit(c, u, 'THE TICKLE ROBOT', 150, 110, GOLD, 1.6); sub_(c, u, 'IT CAN FOOL YOUR BRAIN', 900, 70, '#ffffff', 3.0)
def sh_o6(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    for i, (nm, col, d) in enumerate((('ALMOST TICKLE YOURSELF', SKYB, 1.0), ('LAUGHING RATS', MINT, 3.0), ('"YOU HIT ME HARDER!"', ORNG, 4.8))):
        x = 340 + i*620; k = back((u - d)/0.35, 1.4)
        if k <= 0.02:
            T.shape(rect(x - 270, 250, 540, 500), '#2a1f4a', lw=9); label(c, '?', x, 500, 260, '#6a4a9a', 0.05*math.sin(t*3 + i), 1.0); continue
        T.shape(rect(x - 270*k, 500 - 250*k, 540*k, 500*k), ['#22317a', '#2a5a3a', '#6a3020'][i], lw=9)
        if k > 0.9:
            if i == 0: palm(T, x, 520, 0.8); foam(T, x + 30*math.sin(t*3), 470, 0.8)
            elif i == 1: rat(T, t, x - 40, 560, 0.75, laugh=1.0, jump=0.6); waves(T, t, x + 180, 450, 3, SKYB, 0.7)
            else: lever(T, t, x - 80, 640, 0.5 + 0.5*math.sin(t*4)); lever(T, t, x + 100, 520, 0.5 - 0.5*math.sin(t*4), '#e6b088', -1)
        label(c, nm, x, 845, 56 if len(nm) > 16 else 70, col, -0.02, k)
    tit(c, u, "BY THE END, YOU'LL KNOW...", 150, 84, GOLD, 0.2)
sh_o7 = kclose(ROOM, 'KEEP THAT FEATHER AWAY!', PINK, lambda T, t, u: feather(T, t, 420, 600, 1.3, -0.4), sm=0.5, brow=-0.5, look=(-0.7, 0.0), armF=((-160, -230), 10), tx=600)

# ---------------------------------------------------------------- 2 two kinds
def sh_k1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i, (x, col) in enumerate(((520, '#2a5a8a'), (1400, '#8a2a5a'))):
        k = back((u - 0.6 - i*1.4)/0.35, 1.4)
        if k > 0.02: T.shape(rect(x - 330*k, 520 - 260*k, 660*k, 520*k), col, lw=9); label(c, str(i + 1), x, 520, 300*k, '#ffffff', 0, 1.0)
    tit(c, u, 'TWO KINDS OF TICKLE', 150, 110, GOLD, 0.0)
def sh_k2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#bfe8ff', '#eaf7ff')
    T.shape(rect(300, 520, 1320, 260), '#ffcfa8', shadow='#eaa982', shade_dir=(0, 1), shade_w=0.3, lw=9)
    for k in range(12): T.stroke([(360 + k*110, 560), (380 + k*110, 540)], lw=4, col='#d98a66')
    bx = 500 + ((u*120) % 900)
    T.shape(ellipse_pts(bx, 500, 40, 24, 16), '#3a2a2a', lw=5)
    for j in range(3): T.stroke([(bx - 20 + j*20, 510), (bx - 30 + j*20 + 8*math.sin(t*30 + j), 540)], lw=4)
    feather(T, t, 1150, 470, 1.0, -0.15)
    if u > 2.0: label(c, 'ITCHY!', 960, 330, 120, SKYB, -0.03, back((u - 2.0)/0.3, 1.6))
    if u > 4.2: label(c, 'KNISMESIS', 960, 880, 140, GOLD, 0, back((u - 4.2)/0.3, 1.8))
sh_k3 = kiko_r(None, 'KNIS-WHAT?!', PINK, brow=1.0, sm=-0.6, er=50, look=(-0.7, -0.5), headtilt=0.12)
def sh_k4(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    A = ((-180, 40), 30)
    nova_at(T, t, 600, 1000, 1.0, face=1, look=(0.8, 0.2), sm=0.9, brow=0.9, armF=((-200 + 30*math.sin(t*20), -20), 30), armB=((60, 60), 10))
    kiko_at(T, t, 1250 + 8*math.sin(t*30), 1000, 1.0, face=-1, brow=1.0, sm=1.0, o=0.7, closed=True, armF=((-60, -260), 10), armB=((60, -260), -10))
    hahas(c, t, 1300, 400); label(c, 'LAUGH!', 960, 160, 120, PINK, -0.03, back((u - 0.8)/0.3, 1.6))
    if u > 3.6: label(c, 'GARGALESIS', 960, 880, 140, GOLD, 0, back((u - 3.6)/0.3, 1.8))
sh_k5 = kiko_r(lambda T, t, u: [T.dot(900 + 40*k + 15*math.sin(t*8 + k), 330 - 50*k - 30*((t + k*0.3) % 1), 14 + 4*k, '#bfe9ff') for k in range(4)], 'GARGLING!', SKYB, sm=0.9, brow=0.6, o=0.5)
def sh_k6(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    T.shape(rect(180, 260, 640, 560), '#fff2d6', lw=9); T.shape(rect(1100, 260, 640, 560), '#fff2d6', lw=9)
    label(c, '1897', 960, 160, 120, GOLD, -0.02, back((u - 0.2)/0.3, 1.6))
    feather(T, t, 330, 520, 0.9, -0.1); label(c, 'YOURSELF: YES', 500, 740, 64, '#1e7a4c', 0, back((u - 3.0)/0.3, 1.6))
    for k in range(3): T.shape(rect(1240 + k*130, 470 + 20*math.sin(t*6 + k), 80, 140), '#ffcfa8', lw=6)
    label(c, 'YOURSELF:', 1420, 700, 64, RED, 0, back((u - 5.0)/0.3, 1.6)); label(c, 'ALMOST NEVER', 1420, 770, 64, RED, 0, back((u - 5.4)/0.3, 1.6))
    label(c, 'ITCHY', 500, 330, 70, SKYB, 0, 1.0); label(c, 'LAUGHING', 1420, 330, 70, PINK, 0, 1.0)
sh_k7 = kiko_r(lambda T, t, u: feather(T, t, 1500, 330, 0.9, 2.4, False), 'FEATHER FAIL', LILAC, sm=-0.4, brow=-0.4, look=(0.4, -0.6), armF=((-60, -180), 10))
sh_k8 = nova_r(None, "WHAT'S STOPPING YOU?", GOLD, sm=0.7, brow=1.0)

# ---------------------------------------------------------------- 3 brain predicts
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); brainview(T, t, 960, 520, 1.25, 0.0)
    for k in range(3):
        ph = (u*0.6 + k/3) % 1; T.shape(ellipse_pts(960 - 120 + k*120, 260 - 80*ph, 30, 30, 14), '#ffffff', lw=5, alpha=1 - ph); label(c, '?', 960 - 120 + k*120, 260 - 80*ph, 40, '#3a1f5a', 0, 1 - ph)
    tit(c, u, 'ALWAYS PREDICTING', 170, 104, GOLD, 0.3)
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); brainview(T, t, 860, 480, 1.25, ease((u - 1.8)/0.8))
    if u > 2.0: T.stroke([(1340, 760), (1150, 700)], lw=14, col=GOLD); label(c, 'CEREBELLUM', 1480, 820, 92, GOLD, -0.02, back((u - 2.0)/0.3, 1.6))
    if u > 4.0:
        T.shape(ellipse_pts(1550, 330, 120, 100, 30), '#c9a7ff', lw=8); T.glow(1550, 330, 70, '#ffffff', ((1.3, 0.4),)); label(c, 'FORTUNE TELLER', 1550, 180, 66, LILAC, 0, back((u - 4.0)/0.3, 1.6))
sh_b3 = kiko_r(lambda T, t, u: (T.shape(ellipse_pts(1500, 360, 90, 76, 24), '#c9a7ff', lw=7), T.glow(1500, 360, 50, '#ffffff', ((1.3, 0.4),))), 'IN MY HEAD?!', LILAC, brow=1.0, sm=-0.5, er=50, look=(0.6, -0.6))
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    palm(T, 380, 680, 0.9); feather(T, t, 300, 520, 0.8, -0.3)
    brainview(T, t, 1300, 520, 0.9, 1.0)
    k = ease((u - 1.0)/1.0)
    for j in range(6): T.dot(560 + (1300 - 560)*clamp(k - j*0.04), 600 - 120*math.sin(math.pi*clamp(k - j*0.04)), 14 - j, GOLD)
    if u > 2.4:
        T.shape(rect(560, 180, 820, 150), '#ffffff', lw=8); label(c, '"HEADS UP! IT\'S JUST YOU."', 970, 255, 58, '#3a3f8f', 0, back((u - 2.4)/0.3, 1.6), FONT, 6)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    vol = 1 - ease((u - 1.2)/1.6)
    brainview(T, t, 620, 520, 1.0, 1.0, vol); speaker(T, c, 1450, 500, 1.3, vol)
    label(c, 'VOLUME', 1450, 270, 80, GOLD, 0, 1.0); label(c, 'DOWN' if u > 2.0 else 'UP', 1450, 760, 110, RED if u > 2.0 else MINT, -0.03, 1.0)
sh_b6 = kiko_r(None, 'SPOILER!', ORNG, sm=0.4, brow=0.9, er=48, look=(0.3, -0.5))
def sh_b7(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    A = ((-200, 40), 30); sneak = ease((u - 0.6)/1.2)
    draw_adult(T, dict(t=t, x=300 + 250*sneak, y=1000, s=1.0, face=1, look=(0.8, 0.3), sm=0.9, brow=0.6, armF=((-210, -10), 30), armB=((-150, 20), 20)), GRANDPA)
    kiko_at(T, t, 1250 + (8*math.sin(t*30) if u > 2.2 else 0), 1000, 1.0, face=-1, brow=1.0 if u > 2.2 else 0.3, sm=1.0 if u > 2.2 else 0.3, o=0.7 if u > 2.2 else 0.0, closed=u > 2.2, look=(0.7, 0.0))
    if u > 2.2: hahas(c, t, 1300, 400)
    brainview(T, t, 1650, 250, 0.32, 0.2, 1.0 if u > 2.2 else 0.0)
    label(c, 'NO WARNING!', 760, 160, 110, RED, -0.03, back((u - 2.2)/0.3, 1.6)); tickle_meter(c, 960, 900, 0.95 if u > 2.2 else 0.05, 600, 'FEEL ALL OF IT')
sh_b8 = kclose(ROOM, 'SNEAK ATTACK!', PINK, lambda T, t, u: draw_adult(T, dict(t=t, x=420, y=1060, s=0.95, face=1, look=(0.8, 0.2), sm=1.0, brow=0.8, armF=((-210, -30), 30)), GRANDPA), sm=0.8, brow=0.8, look=(-0.7, 0.0))

# ---------------------------------------------------------------- 4 tickle robot
def robot_rig(T, t, u, delay=0.0, turn=0.0, x0=420, x1=1350):
    mv = 110*math.sin(t*3)
    handle_box(T, t, x0, 780, mv); palm(T, x1, 700, 1.05)
    lag = math.sin((t - delay)*3)
    fx = x1 + 0.8*110*(lag*math.cos(turn)); fy = 600 + 0.8*110*lag*math.sin(turn)*0.5
    robot_arm(T, t, x1 + 380, 780, fx, fy + 20); foam(T, fx, fy, 1.05)
    T.stroke([(x0 + 140, 760), (x0 + 400, 860), (x1 + 290, 790)], lw=6, col='#3a3f5a')
def sh_r1(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t); robot_rig(T, t, u)
    tit(c, u, 'THE TICKLE ROBOT', 140, 120, GOLD, 0.3); label(c, 'LONDON', 300, 300, 60, '#3a3f8f', -0.05, back((u - 1.0)/0.3, 1.5), FONT, 6)
def sh_r2(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t); robot_rig(T, t, u)
    label(c, 'YOU MOVE THIS', 420, 380, 70, '#3a3f8f', 0, back((u - 0.6)/0.3, 1.6), FONT, 6)
    label(c, 'ROBOT MOVES THIS', 1350, 330, 70, '#3a3f8f', 0, back((u - 2.8)/0.3, 1.6), FONT, 6)
    if u > 0.6: T.stroke([(420, 420), (440, 560)], lw=10, col=RED)
    if u > 2.8: T.stroke([(1350, 370), (1340, 540)], lw=10, col=RED)
sh_r3 = kiko_r(lambda T, t, u: (palm(T, 1500, 470, 0.5), foam(T, 1500 + 40*math.sin(t*3), 420, 0.5)), 'ROBOT ME!', MINT, sm=0.8, brow=0.9, look=(0.5, -0.3))
def sh_r4(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t); robot_rig(T, t, u)
    tickle_meter(c, 960, 160, 0.12, 600, 'STILL NOT TICKLY')
    if u > 3.6: stamp(c, u, '+ DELAY', 3.6, 1350, 380, 110, '#3a8fd8', 0.06)
def sh_r5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i, (d, txt) in enumerate(((0.4, '0.1 s'), (1.6, '0.2 s'), (2.8, '0.3 s'))):
        if u > d: dial(T, c, t, 420 + i*540, 470, 170, clamp((u - d)/0.5)*(i + 1)/3, txt, [MINT, GOLD, ORNG][i])
    tit(c, u, 'DELAY', 140, 110, GOLD, 0.0)
def sh_r6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    k = abs(math.sin(u*2.0)) > 0.97
    kiko_at(T, t, 960, 1350, 1.6, face=-1, closed=k, sm=0.6, brow=0.9, look=(0, -0.2))
    label(c, 'AS QUICK AS A BLINK!', 960, 160, 90, GOLD, -0.02, back((u - 0.3)/0.3, 1.6))
def sh_r7(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    d = 0.2*clamp(u/4.0); robot_rig(T, t, u, d, 0.0, 380, 1200)
    tickle_meter(c, 960, 150, 0.12 + 0.85*ease(u/4.0), 600, 'DELAY %.1f s' % (round(d*10)/10))
    if u > 4.4:
        T.shape(rect(1380, 320, 480, 180), '#ffffff', lw=8); label(c, '= SOMEONE ELSE!', 1620, 410, 62, PINK, 0, back((u - 4.4)/0.3, 1.6))
sh_r8 = kiko_r(lambda T, t, u: brainview(T, t, 1480, 380, 0.3, 0.5), 'SLOW ROBOT WINS?!', GOLD, sm=-0.2, brow=1.0, er=50, look=(0.6, -0.6))
def sh_r9(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    tr = math.pi/2*ease((u - 1.0)/1.5); robot_rig(T, t, u, 0.0, tr, 380, 1200)
    label(c, '%d\u00b0' % round(math.degrees(tr)), 1200, 330, 110, ORNG, 0, 1.0)
    if u > 3.4: stamp(c, u, 'WRONG GUESS!', 3.4, 960, 160, 90, RED, -0.04)
    if u > 5.0: label(c, '= TICKLY!', 1600, 900, 100, PINK, -0.03, back((u - 5.0)/0.3, 1.6))
def sh_r10(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); brainview(T, t, 960, 540, 1.2, 0.5 + 0.5*math.sin(t*20))
    for k in range(5): T.stroke([(700 + k*110, 260), (720 + k*110 + 30*math.sin(t*25 + k), 340)], lw=10, col=GOLD)
    stamp(c, u, 'HACKED!', 0.3, 960, 860, 140, RED, -0.06)

# ---------------------------------------------------------------- 5 blindfold
sh_m1 = kiko_r(lambda T, t, u: (T.shape(rect(1420, 220, 240, 180), '#ffffff', lw=7), label(T.c, '?', 1540, 310, 120, PINK, 0, 1.0)), 'JUST A GAME?', LILAC, sm=-0.2, brow=0.3, look=(0.4, -0.5), armF=((-80, -180), 10))
def machine(T, t, x, y, arm=0.0):
    T.shape(rect(x - 180, y - 300, 360, 300), '#9aa8c4', shadow='#7a88a4', shade_dir=(1, 0), shade_w=0.2, lw=8)
    T.shape(rect(x - 120, y - 250, 240, 90), '#2a1f4a', lw=6); [T.dot(x - 80 + k*50, y - 205, 12, [MINT, GOLD, RED, SKYB][k]) for k in range(4)]
    T.shape(noodle_pts((x - 160, y - 160), (x - 330, y - 200 + 30*math.sin(t*8)*arm), 0.2, 26, 22), '#c4cee2', lw=6)
def sh_m2(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    T.shape(rect(700, 600, 900, 50), '#c98a4a', lw=8); [T.shape(rect(x, 650, 36, 300), '#a86e34', lw=6) for x in (740, 1520)]
    machine(T, t, 1350, 600, 0.0)
    kiko_at(T, t, 560, 1050, 1.0, face=1, sm=0.3, brow=0.2, look=(0.3, 0.0))
    T.shape(rect(415, 538, 290, 56), '#2a1f4a', lw=6)
    label(c, 'BLINDFOLDED', 560, 250, 76, GOLD, -0.02, back((u - 1.0)/0.3, 1.6)); label(c, 'TICKLE MACHINE', 1350, 200, 76, SKYB, -0.02, back((u - 3.2)/0.3, 1.6))
def sh_m3(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    T.shape(rect(700, 600, 900, 50), '#c98a4a', lw=8); [T.shape(rect(x, 650, 36, 300), '#a86e34', lw=6) for x in (740, 1520)]
    T.flat(rect(780, 650, 740, 300), '#3a3550', 0.85)
    draw_adult(T, dict(t=t, x=1100, y=1200, s=0.8, face=-1, look=(-0.6, -0.2), sm=0.7, brow=0.8, armF=((-60, -300), 20)), DAD)
    machine(T, t, 1350, 600, 0.0); label(c, 'SECRETLY...', 960, 160, 110, PINK, -0.03, back((u - 0.3)/0.3, 1.6))
    if u > 1.4: T.stroke([(1500, 780), (1320, 760)], lw=12, col=GOLD); label(c, 'A PERSON!', 1640, 820, 80, GOLD, 0, back((u - 1.4)/0.3, 1.6))
sh_m4 = kiko_r(None, 'SNEAKY!', ORNG, sm=0.9, brow=0.9, look=(0.5, 0.3), lid=0.3, er=44)
def sh_m5(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    T.shape(rect(700, 600, 900, 50), '#c98a4a', lw=8); machine(T, t, 1350, 600, 1.0)
    kiko_at(T, t, 560 + 8*math.sin(t*28), 1050, 1.0, face=1, sm=1.0, o=0.6, brow=1.0, look=(0.3, 0.0), armF=((-60, -250), 10), armB=((60, -250), -10), rot=0.05*math.sin(t*12))
    T.shape(rect(415, 538, 290, 56), '#2a1f4a', lw=6); hahas(c, t, 560, 330, 3)
    label(c, 'GIGGLED ANYWAY!', 1200, 900, 96, PINK, -0.02, back((u - 2.0)/0.3, 1.6))
def sh_m6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    # knee reflex hammer card
    T.shape(rect(260, 300, 560, 480), '#2a3a7a', lw=9); T.shape(rect(1100, 300, 560, 480), '#2a3a7a', lw=9)
    ang = -0.6 + 0.6*abs(math.sin(t*4)); T.shape(rot(rect(400, 460, 260, 70), 420, 495, 0.0), '#ffcfa8', lw=6); T.shape(rot(rect(640, 490, 70, 220), 660, 500, ang), '#ffcfa8', lw=6)
    T.stroke([(560, 360), (620, 440)], lw=12, col='#c4cee2'); T.shape(ellipse_pts(560, 360, 40, 26, 14), RED, lw=6)
    label(c, 'REFLEX', 540, 850, 86, GOLD, 0, back((u - 0.8)/0.3, 1.6))
    label(c, 'JOKE?', 1380, 540, 120, '#5a68c8', 0, 1.0); stamp(c, u, 'NOT NEEDED', 3.0, 1380, 560, 70, RED, -0.12)
sh_m7 = kiko_r(None, 'JUST TICKLY!', MINT, sm=0.9, brow=0.6, look=(0.3, -0.3), armF=((-160, -220), 10))
def sh_m8(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#1a0a3a', '#5a1f6a')
    for i, (x, f) in enumerate(((640, lambda x: rat(T, t, x - 60, 620, 0.7)), (1280, lambda x: ape(T, t, x, 520, 0.8)))):
        f(x); T.flat(rect(x - 260, 260, 520, 520), '#0a0420', 0.8 if u < 2.5 + i*0.4 else 0.0)
        if u < 2.5 + i*0.4: label(c, '?', x, 520, 200, '#6a4a9a', 0.05*math.sin(t*3 + i), 1.0)
    tit(c, u, 'THE WEIRDEST PART...', 150, 110, PINK, 0.2)

# ---------------------------------------------------------------- 6 rats
def cage(T, t):
    cam(T, 960, 540, 1.0); T.flat(rect(-500, -500, 3000, 2000), '#f6e8d0')
    T.shape(rect(-100, 780, 2200, 400), '#e8c890', lw=8)
    for k in range(14): T.dot(80 + k*140 + 30*math.sin(k*3), 840 + (k % 3)*40, 14, '#d4a860')
def sh_a1(T, t, t0):
    u = t - t0; c = T.c; cage(T, t)
    rat(T, t, 860, 680, 1.2, laugh=0.0)
    hx = 1300 + 60*math.sin(t*6)*(u > 2.0)
    T.shape(noodle_pts((1900, 300), (hx, 560), 0.1, 70, 60), '#ffffff', lw=7); T.shape(ellipse_pts(hx, 580, 70, 50, 20), '#ffcfa8', lw=6)
    label(c, 'MEET A RAT', 760, 200, 110, GOLD, -0.03, back((u - 0.2)/0.3, 1.6)); label(c, 'BERLIN', 400, 340, 60, '#3a3f8f', -0.05, back((u - 1.6)/0.3, 1.5), FONT, 6)
sh_a2 = kiko_r(lambda T, t, u: rat(T, t, 1520, 400, 0.55, laugh=1.0), 'THEY LAUGHED?!', PINK, sm=-0.3, brow=1.0, er=50, look=(0.6, -0.4))
def sh_a3(T, t, t0):
    u = t - t0; c = T.c; cage(T, t)
    rat(T, t, 700, 680, 1.2, laugh=1.0); waves(T, t, 1080, 560, 4, SKYB, 1.2)
    label(c, 'SQUEAK! SQUEAK!', 1300, 300, 70, SKYB, 0.05, back((u - 0.6)/0.3, 1.6))
    if u > 2.6:
        T.shape(ellipse_pts(1550, 600, 110, 140, 30), '#ffcfa8', lw=8); T.shape(ellipse_pts(1550, 600, 50, 70, 20), '#e8a888', lw=5)
        stamp(c, u, "CAN'T HEAR IT", 2.6, 1500, 820, 64, RED, -0.06)
    if u > 5.0:
        T.stroke([(1750, 300), (1750, 620)], lw=12, col='#3a3f5a'); T.shape(ellipse_pts(1750, 270, 46, 60, 20), '#5a6688', lw=7); label(c, 'SPECIAL MIC', 1700, 160, 60, GOLD, 0, back((u - 5.0)/0.3, 1.6))
sh_a4 = kiko_r(lambda T, t, u: waves(T, t, 1500, 330, 3, SKYB, 0.8), 'SECRET RAT LAUGHS!', SKYB, sm=0.9, brow=0.8, look=(0.5, -0.5))
def sh_a5(T, t, t0):
    u = t - t0; c = T.c; cage(T, t)
    if u < 3.2:
        rat(T, t, 900, 640, 1.2, laugh=1.0, belly=True); waves(T, t, 1260, 480, 3, SKYB)
        label(c, 'BELLY = #1 SPOT', 960, 180, 100, GOLD, -0.03, back((u - 0.4)/0.3, 1.6))
    else:
        hx = 960 + 520*math.sin((u - 3.2)*1.4)
        T.shape(ellipse_pts(hx + 260, 560, 70, 50, 20), '#ffcfa8', lw=6)
        rat(T, t, hx - 60, 720, 0.9, laugh=1.0, jump=1.0)
        label(c, 'JOY JUMPS!', 960, 180, 120, MINT, -0.03, back((u - 3.4)/0.3, 1.6))
def sh_a6(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#2a2a3a', '#4a4a5a')
    T.glow(960, -60, 400, '#ffffd0', ((1.3, 0.25), (1.0, 0.4)))
    T.shape(rect(760, 640, 400, 40), '#9aa8c4', lw=7); T.shape(rect(940, 680, 40, 500), '#7a88a4', lw=6)
    rat(T, t + 0.0*(1), 920, 590, 0.75, laugh=0.0); T.shape([(1150, 470), (1165, 500), (1150, 510), (1135, 500)], '#bfe9ff', lw=5)
    waves(T, t, 1220, 500, 1, SKYB, 0.4); label(c, 'NERVOUS', 960, 170, 110, LILAC, -0.03, back((u - 0.4)/0.3, 1.6))
    tickle_meter(c, 960, 920, 0.15, 560, 'RAT LAUGHS')
sh_a7 = kiko_r(None, 'SCARED = NO LAUGHS', LILAC, sm=-0.5, brow=-0.8, er=50, look=(0.2, 0.2), sweat=True)
def sh_a8(T, t, t0):
    u = t - t0; c = T.c; cage(T, t)
    rat(T, t, 760, 680, 1.15, laugh=1.0 if u > 2.6 else 0.0); 
    if u > 2.6: waves(T, t, 1130, 520, 3, SKYB)
    T.shape(ellipse_pts(1500, 360, 200, 130, 30), '#ffb3c8', lw=8); T.glow(1460, 320, 50, PINK, ((1.6, 0.3*(u > 1.4)), (1.2, 0.6*(u > 1.4))))
    T.shape(rect(1580, 520, 140, 100), '#2a1f4a', lw=6); T.shape(rect(1610, 540, 30, 60), RED if u > 1.4 else '#5a3a5a', lw=4)
    label(c, 'NO TICKLING', 1500, 150, 70, '#3a3f8f', 0, back((u - 0.4)/0.3, 1.6), FONT, 6)
    if u > 3.0: label(c, 'GIGGLES ANYWAY!', 640, 260, 96, PINK, -0.03, back((u - 3.0)/0.3, 1.6))
sh_a9 = kiko_r(lambda T, t, u: (T.shape(ellipse_pts(1520, 360, 90, 90, 30), RED, shadow='#c01a3a', shade_dir=(1, 0.5), lw=8), label(T.c, 'HA', 1520, 360, 60, '#ffffff', 0, 1.0)), 'A LAUGH BUTTON?!', GOLD, sm=-0.2, brow=1.0, er=50, look=(0.6, -0.4))

# ---------------------------------------------------------------- 7 apes
def jungle(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#8fd8a0', '#d8f2c0', 900)
    T.shape([(-200, 820), (600, 780), (1300, 830), (2200, 790), (2200, 1500), (-200, 1500)], '#5aa84a', lw=8)
    for x, s in ((90, 1.1), (1830, 1.2)):
        T.shape([(x - 20*s, 900), (x + 20*s, 900), (x + 26*s, 900 - 420*s), (x - 6*s, 900 - 420*s)], '#8a5a34', lw=7)
        for k in range(6):
            a = -0.3 - k*0.5 + 0.04*math.sin(t*2 + k); hx, hy = x + 10*s, 900 - 420*s
            T.shape([(hx, hy), (hx + 130*s*math.cos(a), hy + 100*s*math.sin(a) - 26*s), (hx + 220*s*math.cos(a), hy + 130*s*math.sin(a) + 30*s), (hx + 110*s*math.cos(a), hy + 80*s*math.sin(a) + 12*s)], '#2f7a3a', lw=6)
APES = [('ORANGUTAN', '#c86a2a', '#f0c8a0', '#d87a3a'), ('GORILLA', '#3a3a44', '#6a6a78', None), ('CHIMP', '#4a3a30', '#e8c4a0', None), ('BONOBO', '#2a2228', '#c49a88', '#2a2228')]
def sh_p1(T, t, t0):
    u = t - t0; c = T.c; jungle(T, t)
    for i, (nm, col, fc, hair) in enumerate(APES + [('BABY', None, None, None)]):
        x = 230 + i*365; k = back((u - 0.8 - i*0.9)/0.3, 1.5)
        if k < 0.05: continue
        if nm == 'BABY': baby(T, t, x, 540, 0.62*k)
        else: ape(T, t, x, 540, 0.62*k, 1.0 if u > 6.5 else 0.0, col, fc, hair)
        label(c, nm, x, 760, 50, '#ffffff', 0, k, FONT, 8)
    tit(c, u, 'YOUNG APES, TICKLED', 150, 100, GOLD, 0.2)
sh_p2 = kiko_r(None, 'WHO LAUGHED BEST?', GOLD, sm=0.6, brow=0.9, look=(0.4, -0.5))
def sh_p3(T, t, t0):
    u = t - t0; c = T.c; jungle(T, t)
    ape(T, t, 620, 520, 1.1, 1.0, '#4a3a30', '#e8c4a0')
    inb = (t*2.5) % 1 < 0.5
    label(c, 'IN' if inb else 'OUT', 1350, 380, 200, SKYB if inb else PINK, 0, 1.0)
    for k in range(4): T.stroke([(900 + (0 if inb else 0), 560 + k*40), ((820 if inb else 1000) + 60*math.sin(t*10 + k), 560 + k*40)], lw=10, col=SKYB if inb else PINK, alpha=0.8)
    label(c, 'HAH-HAH-HAH', 1350, 700, 100, GOLD, -0.02, back((u - 2.0)/0.3, 1.6))
    sub_(c, u, 'HUMANS: OUT ONLY', 900, 64, '#ffffff', 3.2)
def sh_p4(T, t, t0):
    u = t - t0; c = T.c; jungle(T, t)
    kiko_at(T, t, 1350, 1300, 1.5, face=-1, sm=1.0, o=0.7, brow=1.0, closed=True, armF=((-200, -150), 10), armB=((200, -150), -10))
    ape(T, t, 500, 560, 0.9, 1.0, '#4a3a30', '#e8c4a0'); label(c, "I'M A CHIMP!", 560, 180, 104, MINT, -0.04, back((u - 0.3)/0.3, 1.6))
def sh_p5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    # family tree
    base = (960, 900); tips = [(300, 380), (620, 320), (960, 300), (1300, 320), (1620, 380)]
    k = ease((u - 0.5)/2.0)
    T.stroke([base, (960, 680)], lw=18, col='#c98a4a')
    for (x, y) in tips: T.stroke([(960, 680), (960 + (x - 960)*k, 680 + (y - 680)*k)], lw=14, col='#c98a4a')
    names = ['ORANGUTAN', 'GORILLA', 'HUMANS', 'CHIMP', 'BONOBO']
    for i, (x, y) in enumerate(tips):
        if k > 0.95:
            if names[i] == 'HUMANS': baby(T, t, x, y - 60, 0.4)
            else: a = APES[[0, 1, 0, 2, 3][i]]; ape(T, t, x, y - 60, 0.4, 1.0, a[1], a[2], a[3])
            label(c, names[i], x, y + 80, 40, '#ffffff', 0, 1.0, FONT, 6)
    T.glow(960, 680, 40, GOLD, ((1.6, 0.3), (1.0, 0.8))); label(c, '10 MILLION+ YEARS AGO', 960, 990, 80, GOLD, -0.01, back((u - 3.0)/0.3, 1.6))
    tit(c, u, 'THE FIRST TICKLE LAUGH', 140, 96, PINK, 0.2)
sh_p6 = kiko_r(None, 'OLDER THAN JOKES!', GOLD, sm=1.0, brow=0.9, look=(0.4, -0.4))
def sh_p7(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.shape(rect(200, 360, 640, 360), '#2a5a3a', lw=9); T.shape(rect(1080, 360, 640, 360), '#5a2a5a', lw=9)
    ape(T, t, 520, 520, 0.55, 1.0); label(c, '1. LAUGHING', 520, 800, 70, MINT, 0, back((u - 0.3)/0.3, 1.6))
    if u > 1.6: label(c, '"KNOCK KNOCK..."', 1400, 540, 70, '#ffffff', 0.04, back((u - 1.6)/0.3, 1.6)); label(c, '2. JOKES', 1400, 800, 70, PINK, 0, back((u - 1.6)/0.3, 1.6))

# ---------------------------------------------------------------- 8 crickets
def night(T, t):
    cam(T, 960, 540, 1.0); grad(T, '#0a1a3a', '#24507a', 800)
    for i in range(60): T.dot((i*197) % 1920, (i*113) % 600, 2 + (i % 3), '#ffffff')
    T.shape([(-200, 820), (2200, 800), (2200, 1500), (-200, 1500)], '#1f4a2a', lw=8)
    for k in range(30): x = k*70; T.shape([(x, 830), (x + 20, 700 + 40*math.sin(k)), (x + 34, 830)], '#2f6a3a', lw=4)
def sh_c1(T, t, t0):
    u = t - t0; c = T.c; night(T, t); cricket(T, t, 900, 640, 1.3, 0.0)
    tit(c, u, 'MEET A CRICKET', 160, 110, MINT, 0.4)
def sh_c2(T, t, t0):
    u = t - t0; c = T.c; night(T, t); cricket(T, t, 700, 640, 1.2, 1.0)
    for k in range(4): label(c, 'CHIRP!', 1150 + 140*k*((t*1.5 + k/4) % 1), 400 - 50*k, 60 + 20*((t*1.5 + k/4) % 1), GOLD, 0.1, 1.0)
    if u > 2.6:
        T.shape(ellipse_pts(1550, 250, 170, 120, 30), '#5a8f34', lw=7); speaker(T, c, 1550, 250, 0.6, 0.3)
        label(c, 'ITS BRAIN: VOLUME DOWN', 1300, 900, 76, GOLD, -0.01, back((u - 2.6)/0.3, 1.6))
sh_c3 = kclose(night, 'NOT DEAFENED!', MINT, lambda T, t, u: cricket(T, t, 480, 700, 0.9, 1.0), sm=0.8, brow=0.8, look=(-0.7, 0.2))
def sh_c4(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    for i, (x, txt) in enumerate(((420, 'YOUR TOUCH'), (960, 'ITS CHIRP'), (1500, 'EVERYTHING ELSE'))):
        k = back((u - 0.3 - i*1.3)/0.3, 1.5)
        if k < 0.05: continue
        big = i == 2
        T.shape(rect(x - 230*k, 520 - 200*k, 460*k, 400*k), '#5a2a7a' if big else '#2a1f4a', lw=9)
        if i == 0: palm(T, x, 560, 0.6*k); feather(T, t, x - 140, 430, 0.5*k, -0.3)
        elif i == 1: cricket(T, t, x - 30, 540, 0.5*k, 1.0)
        else: [T.dot(x - 120 + 60*j, 460 + 70*(j % 2), 22, [GOLD, PINK, SKYB, MINT, ORNG][j]) for j in range(5)]
        label(c, txt, x, 800, 56, '#ffffff', 0, k); label(c, 'LOUD!' if big else 'quiet', x, 230, 70 if big else 54, GOLD if big else '#8a7aaa', 0, k)
sh_c5 = kiko_r(None, "I'M BORING?!", LILAC, sm=-0.6, brow=-0.9, er=46, look=(0.2, 0.3))
def sh_c6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    lever(T, t, 640, 640, 0.5 + 0.5*math.sin(t*3)); lever(T, t, 1280, 640, 0.5 - 0.5*math.sin(t*3), '#e6b088', -1)
    tit(c, u, 'ONE SURPRISING SIDE EFFECT', 160, 88, GOLD, 0.3)

# ---------------------------------------------------------------- 9 force escalation
def pair_lab(T, t, u, pa, pb, ha, hb, la=None, lb=None):
    c = T.c; LAB(T, t)
    lever(T, t, 560, 700, pa); lever(T, t, 1360, 700, pb, '#e6b088', -1)
    forcebar(T, c, 300, 700, ha, SKYB, la); forcebar(T, c, 1620, 700, hb, PINK, lb)
def sh_f1(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    draw_adult(T, dict(t=t, x=420, y=1100, s=0.75, face=1, look=(0.6, 0.3), sm=0.4, brow=0.4, armF=((-170, 90), 20)), MOM)
    draw_adult(T, dict(t=t, x=1500, y=1100, s=0.75, face=-1, look=(-0.6, 0.3), sm=0.4, brow=0.4, armF=((-170, 90), 20)), DAD)
    lever(T, t, 760, 760, 0.0); lever(T, t, 1160, 760, 0.0, '#e6b088', -1)
    tit(c, u, 'PAIRS + A LITTLE LEVER', 160, 96, GOLD, 0.3); label(c, 'LONDON', 960, 280, 56, '#3a3f8f', 0, back((u - 1.0)/0.3, 1.5), FONT, 6)
def sh_f2(T, t, t0):
    u = t - t0; push = 1.0 if 0.8 < u < 2.4 else 0.0
    pair_lab(T, t, u, push, 1.0 if u > 3.6 else 0.0, 60, 60 if u > 3.6 else 0)
    label(T.c, 'SMALL PUSH', 560, 300, 72, SKYB, 0, back((u - 0.8)/0.3, 1.6)); label(T.c, 'SAME FORCE BACK', 1360, 300, 72, PINK, 0, back((u - 3.6)/0.3, 1.6))
sh_f3 = kiko_r(lambda T, t, u: (T.shape(rect(1400, 240, 300, 40), GOLD, lw=6), T.shape(rect(1530, 280, 40, 160), GOLD, lw=6), T.shape(rect(1420, 300, 80, 30), SKYB, lw=5), T.shape(rect(1600, 300, 80, 30), PINK, lw=5)), 'FAIR IS FAIR!', MINT, sm=0.7, brow=0.5, lid=0.2, er=44)
def sh_f4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    n = min(8, int(u/0.75) + 1)
    for i in range(n):
        h = 40*1.38**i; x = 330 + i*180
        T.shape(rect(x - 60, 880 - min(h, 640), 120, min(h, 640)), SKYB if i % 2 == 0 else PINK, lw=7)
        if i > 0: label(c, '+38%', x, 880 - min(h, 640) - 40, 40, GOLD, 0, 1.0)
    tit(c, u, 'EVERY TURN: ALMOST 40% HARDER', 150, 80, GOLD, 0.2)
sh_f5 = kiko_r(None, 'WHAT?!', RED, sm=-0.9, brow=1.0, er=54, o=0.8, look=(0.2, -0.6), armF=((-60, -260), 10), armB=((60, -260), -10))
def sh_f6(T, t, t0):
    u = t - t0; c = T.c; LAB(T, t)
    k = ease(u/3.0)
    T.shape(rect(560, 700 - 60 - 500*k, 800, 40 + 20*k), '#c4cee2', lw=7)
    sq = 1 - 0.55*k; T.shape(ellipse_pts(960, 700 - 50*sq, 120 + 40*k, 50*sq, 24), '#ffcfa8', lw=7); T.shape(rect(400, 700, 1120, 60), '#5a6688', lw=7)
    label(c, 'TAP', 600, 300, 80, SKYB, 0, 1 - k); label(c, 'BIG SQUISH!', 960, 300, 110 + 30*k, RED, -0.03, back((u - 2.4)/0.3, 1.6))
    if u > 4.0: label(c, '"I WAS FAIR!"', 500, 900, 70, SKYB, 0.03, back((u - 4.0)/0.3, 1.6)); label(c, '"NO, I WAS!"', 1420, 900, 70, PINK, -0.03, back((u - 4.8)/0.3, 1.6))
def sh_f7(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    T.shape(rect(260, 300, 600, 500), '#2a1f4a', lw=9); T.shape(rect(1060, 300, 600, 500), '#2a1f4a', lw=9)
    forcebar(T, c, 560, 720, 320, PINK, None); label(c, 'REAL PUSH', 560, 850, 64, '#ffffff', 0, 1.0)
    forcebar(T, c, 1360, 720, 320*(1 - 0.5*ease((u - 1.0)/1.0)), SKYB, None); label(c, 'WHAT YOU FEEL', 1360, 850, 64, '#ffffff', 0, 1.0)
    if u > 2.2: stamp(c, u, '1/2', 2.2, 1360, 380, 120, GOLD, 0.08)
    tit(c, u, 'YOUR OWN PUSH FEELS WEAKER', 160, 84, GOLD, 0.2)
def sh_f8(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); room(T, t, fridge=False)
    kiko_at(T, t, 620, 1000, 1.0, face=1, sm=-0.8, brow=-0.9, o=0.6, look=(0.8, 0.0), armF=((-180, -60), 20))
    draw_baby(T, dict(t=t, x=1300, y=1000, s=1.0, face=-1, look=(-0.8, 0.0), sm=-0.8, brow=-0.9, o=0.6))
    label(c, 'YOU HIT ME HARDER!', 620, 220, 76, PINK, 0.03, back((u - 0.4)/0.3, 1.6)); label(c, 'NO, YOU DID!', 1300, 330, 76, SKYB, -0.03, back((u - 2.4)/0.3, 1.6))
def sh_f9(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    for i in range(8):
        k = clamp((u - 0.3 - i*0.35)/0.3); r = 30*1.3**i*k
        if k > 0: T.shape(star(500 + i*140, 560, r*1.3, r*0.7, 8, t*0.3), [SKYB, PINK][i % 2], lw=6)
    stamp(c, u, 'BOTH TELL THE TRUTH', 1.2, 960, 200, 76, MINT, -0.03)
    if u > 3.6: label(c, 'LITTLE POKE = BIG FIGHT', 960, 900, 90, GOLD, 0, back((u - 3.6)/0.3, 1.6))
sh_f10 = kiko_r(lambda T, t, u: [T.dot(1500 + 120*math.cos(k*1.05 + u*3)*min(1, u), 330 + 120*math.sin(k*1.05 + u*3)*min(1, u), 18, [GOLD, PINK, SKYB][k % 3]) for k in range(6)], 'MIND. BLOWN.', GOLD, sm=-0.2, brow=1.0, er=54, o=0.9, armF=((-60, -270), 10), armB=((60, -270), -10))
def sh_f11(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t); brainview(T, t, 620, 540, 1.0, 1.0); speaker(T, c, 1450, 520, 1.2, 1 - ease((u - 1.0)/2.0))
    label(c, 'YOU: TURNED DOWN', 1450, 840, 80, GOLD, -0.02, back((u - 2.0)/0.3, 1.6))

# ---------------------------------------------------------------- 10 recap + poll
def recap(items, step):
    def f(T, t, t0):
        u = t - t0; c = T.c; BLUE(T, t); label(c, 'RECAP', W/2, 150, 110, GOLD, -0.03, back(u/0.3, 1.5))
        for i, (a, col, dr) in enumerate(items):
            k = u - 0.5 - i*step; x = W/2 + (i - (len(items) - 1)/2)*560
            T.shape(rect(x - 250, 270, 500, 470), '#141a52', lw=9)
            if k <= 0: label(c, '?', x, 500, 220, '#5a68c8', 0.05*math.sin(t*3), 1.0)
            else: dr(T, t, x, 490); label(c, a, x, 820, 62, col, -0.01, back(k/0.3, 1.6))
    return f
sh_e1 = recap([('CEREBELLUM PREDICTS', GOLD, lambda T, t, x, y: brainview(T, t, x - 20, y, 0.6, 1.0)), ('VOLUME DOWN', SKYB, lambda T, t, x, y: speaker(T, T.c, x, y, 0.9, 0.2))], 2.2)
sh_e2 = recap([('0.2 s DELAY', MINT, lambda T, t, x, y: dial(T, T.c, t, x, y - 40, 120, 0.66, '0.2 s')), ('RATS + APES LAUGH', PINK, lambda T, t, x, y: (rat(T, t, x - 120, y + 60, 0.45, laugh=1.0), ape(T, t, x + 120, y - 40, 0.35, 1.0))), ('YOUR PUSH: WEAKER', ORNG, lambda T, t, x, y: (forcebar(T, T.c, x - 60, y + 160, 260, PINK), forcebar(T, T.c, x + 60, y + 160, 130, SKYB)))], 1.6)
def sh_e3(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    kiko_at(T, t, 960, 1060, 1.1, face=-1, sm=0.6, brow=0.9, look=(0, -0.1), armF=((-160, -260), 10))
    T.shape(star(600, 420, 160, 120, 8, 0), RED, lw=9); label(c, 'STOP', 600, 420, 90, '#ffffff', 0, 1.0)
    label(c, 'STOP MEANS STOP!', 1400, 250, 90, RED, -0.03, back((u - 0.5)/0.3, 1.6))
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#3a8fd8'); T.flat(rect(960, -100, 1100, 1300), '#ff4fa3')
    foot(T, 480, 620, 0.9, 0.5, t); feather(T, t, 600, 760, 0.9, -0.6)
    kiko_at(T, t, 1440, 1060, 0.75, face=-1, sm=0.9, brow=0.9, closed=True, armF=((-150, -230), 10), armB=((150, -230), -10))
    feather(T, t, 1720, 900, 0.85, math.pi + 0.6)
    T.stroke([(960, -20), (960, 940)], lw=18, col='#ffffff')
    poll_chip(c, 480, 170, 'A: FEET', '#ff4fa3', k1); poll_chip(c, 1440, 170, 'B: ARMPITS', '#3a8fd8', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 5.0)/0.3, 1.6), back((u - 6.0)/0.3, 1.6)); tit(T.c, u, 'WHERE ARE YOU MOST TICKLISH?', 900, 80, GOLD, 3.0)
sh_pick = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#3a8fd8')), 'FEET!', GOLD, lambda T, t, u: foot(T, 520, 620, 1.0, 1.0, t), sm=1.0, brow=1.0, o=0.5, ty=220, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 900, 88, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6 o7  k1 k2 k3 k4 k5 k6 k7 k8  b1 b2 b3 b4 b5 b6 b7 b8  r1 r2 r3 r4 r5 r6 r7 r8 r9 r10  '
              'm1 m2 m3 m4 m5 m6 m7 m8  a1 a2 a3 a4 a5 a6 a7 a8 a9  p1 p2 p3 p4 p5 p6 p7  c1 c2 c3 c4 c5 c6  '
              'f1 f2 f3 f4 f5 f6 f7 f8 f9 f10 f11  e1 e2 e3 poll pick out').split()
NOPUNCH = {'o4', 'o6', 'k6', 'r5', 'r7', 'r9', 'a5', 'p1', 'p5', 'f4', 'f6', 'e1', 'e2', 'poll', 'out', 'b7', 'a3', 'c4'}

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
        for (nm, d, s_, g) in (('o2', 0.6, 'fwump', 0.4), ('o4', 0.2, 'chime4', 0.25), ('k3', 0.3, 'bloop', 0.3), ('r4', 3.6, 'fwump', 0.35), ('r9', 3.4, 'fwump', 0.35),
                               ('r10', 0.3, 'fwump', 0.4), ('m3', 1.4, 'bloop', 0.3), ('m6', 3.0, 'fwump', 0.35), ('a3', 2.6, 'fwump', 0.35), ('a9', 0.3, 'chime', 0.2),
                               ('f4', 0.3, 'chime4', 0.2), ('f7', 2.2, 'fwump', 0.4), ('f9', 1.2, 'fwump', 0.4), ('f10', 0.3, 'chime4', 0.25), ('e3', 0.5, 'bloop', 0.3)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'm8': DROPS.append((t0 - 0.3, t0 + 0.4))
        if n == 'f5': DROPS.append((t0 - 0.2, t0 + 0.5))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1350, 560, '#ff8ad0', '#7a1f6a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    kiko_at(T, 3.0, 1450, 1560, 1.9, face=-1, er=54, brow=-0.6, sm=-0.7, o=0.0, look=(-0.6, 0.6), blink=False, armF=((261, 60), 20))
    feather(T, 3.0, 1080, 1000, 1.25, -0.52, False)
    emoji_burst(c, 1730, 190, 120, '0%')
    big_text(c, 'WHY CAN\'T YOU', 520, 200, 110, max_w=880)
    big_text(c, 'TICKLE', 500, 470, 280, col='#ffd43b', max_w=900); big_text(c, 'YOURSELF?!', 500, 790, 200, col='#ff3b6a', max_w=900)
