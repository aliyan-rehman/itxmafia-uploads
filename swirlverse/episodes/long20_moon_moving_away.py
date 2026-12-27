# SPINE: Kiko learns the Moon is drifting away, so Nova measures it with the Apollo mirrors, shows the tides pushing it out and
# braking Earth's spin, rewinds to shorter days (dinosaur clam, 18-hour days), and fast-forwards to the last total solar eclipse
# and to why the Moon still never really leaves.
"""LONG20 - Is the Moon Moving AWAY From Earth? (Explained) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-27): 'is the moon moving away from earth' is a question people type ('People also ask'); 'moon' is in our
28-day search terms and December supermoon / Moon videos are in trends.json niche_last7d; a new family for longs (Earth-Moon
physics + deep time) after 3 animal longs and a chemistry long; never covered by Swirlverse (our Moon Shorts were the Moon
illusion, drive / fold to the Moon and the Theia collision).
Fresh angle: one story that runs both ways in time: mirrors + laser (how we know), tides (why), a 70-million-year-old clam
diary and 18-hour days (the past), and the end of total solar eclipses (the future), closing on 'it never really leaves'.
Research gate: curiosity 4, relatable 4 (everyone sees the Moon and has a 24 h day), visual 4, certainty 5 (NASA, JPL,
UW-Madison, Live Science, Smithsonian NASM), freshness 3 = 20/25.
Facts and sources (2+ each):
- Moon recedes about 3.8 cm (1.5 in) per year (NASA GSFC 'Measuring the Moon's Distance'; JPL 2019 'The Apollo experiment that
  keeps on giving'; UW-Madison 2018: 3.82 cm; Live Science). Ping-pong ball = 40 mm (standard ball size; comparison only).
- Since 1969: ~57 years x 3.8 cm = ~2.2 m, 'more than two meters' (our arithmetic, labelled as such in the description).
- Retroreflectors: Apollo 11 (1969, 100 corner cubes), Apollo 14 (100), Apollo 15 (300) (JPL 2019; NASA GSFC). Beam about four
  miles wide at the Moon; under good conditions only one photon returns every few seconds (NASA GSFC). Distance measured to a few
  millimeters (JPL). Light takes ~1.3 s each way (AMNH / ESA, used in our ep 'old light'), so ~2.5 s round trip.
- Corner reflectors send light back toward its source (standard optics; NASA GSFC describes corner-cube arrays).
- Tides: Earth's rotation carries the tidal bulge ahead of the Moon; the bulge pulls the Moon forward, so it spirals out about
  3 mm a month, and the bulges pull against and slow Earth's rotation (JPL 2019; NASA GSFC 'ocean tides on Earth have a direct
  influence on the Moon's orbit'; UW-Madison 2018).
- ~70 million years ago: rudist clam Torreites sanchezi, shallow tropical sea in today's Oman, one growth ring per day, read with
  a laser; 372 days a year, days about 23.5 hours (de Winter et al. 2020 Paleoceanography and Paleoclimatology, via Live Science
  and VUB press release).
- 1.4 billion years ago a day lasted just over 18 hours; the Moon was closer (Meyers & Malinverno 2018 PNAS, via UW-Madison and
  Columbia Earth Institute). Method: rock layers (Xiamaling Formation, China) recording Milankovitch orbital cycles.
- Sun ~400x wider than the Moon and ~400x farther away, so they look the same size (Smithsonian NASM 2017; Space.com 2017).
- Last total solar eclipse in about 600 million years; after that only annular ('ring-shaped') eclipses (Smithsonian NASM 2017;
  Space.com 2017 quoting NASA's Richard Vondrak; NPR 2017).
- The Moon will not leave Earth (Live Science). Earth would tidally lock to the Moon in ~50 billion years (Live Science;
  Universe Today), but the Sun becomes a red giant in about 5 billion years first (Live Science; Universe Today).
- The Moon already always shows us the same face (NASA tidal locking page; Live Science).
Dropped (unconfirmed or single source): exact lengthening in ms per century, the Moon's distance at formation, 5-hour early days,
fingernail-growth comparison.
Original cast only; no real people drawn (astronauts are not shown; the Apollo panels are generic drawings); no logos. Family
friendly; no fear content (the red giant is mentioned calmly as far-future)."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open (o1-o6)
 N("Right now, as you watch this, the Moon is drifting away from Earth.", 1, "Right now, as you watch this, the MOON is drifting AWAY from Earth."),
 K("Wait, what? The Moon is leaving us?!", 1, "WAIT, WHAT? The Moon is LEAVING us?!"),
 N("Very slowly. But it's real. And we measure it with mirrors that astronauts left on the Moon.", 1, "Very slowly. But it's REAL. We measure it with MIRRORS astronauts left on the Moon."),
 N("And it changes everything. It's making your days longer. And one day, it will end total solar eclipses, forever.", 1,
   "It's making your DAYS LONGER. And one day, it will END total solar eclipses. FOREVER."),
 N("By the end, you'll know how fast it's going, how we know, and whether the Moon will ever fly away.", 1,
   "By the end: HOW FAST it's going, HOW we know, and if it will EVER fly away."),
 K("Okay, I'm holding on to the Moon. Tell me everything!", 1, "Okay, I'm HOLDING ON to the Moon. Tell me EVERYTHING!", gap=0.8),
 # 2 quick answer (q1-q7)
 N("Quick answer first. Yes, the Moon is moving away. About three point eight centimeters every year.", 2, "Quick answer: YES. The Moon moves away about 3.8 CENTIMETERS every year."),
 N("That's about one and a half inches. Roughly the width of a ping-pong ball.", 2, "That's about 1.5 INCHES. Roughly the width of a PING-PONG BALL."),
 K("A ping-pong ball? That's nothing! Why is this a big deal?", 2, "A PING-PONG BALL? That's NOTHING! Why is this a big deal?"),
 N("Because it adds up. Since the first Moon landing in nineteen sixty nine, the Moon has moved more than two meters farther away.", 2,
   "It ADDS UP. Since the first Moon landing in 1969: more than 2 METERS farther away!"),
 K("Two meters! That's taller than Dad!", 2, "TWO METERS! That's TALLER than DAD!"),
 N("And over millions and billions of years, those tiny steps add up to thousands of kilometers.", 2, "Over MILLIONS and BILLIONS of years, tiny steps = THOUSANDS of kilometers."),
 K("But how can anyone measure a ping-pong ball, all the way out at the Moon?", 2, "But how do you measure a PING-PONG BALL... all the way out at the MOON?", gap=0.8),
 # 3 mirrors on the Moon (m1-m10)
 N("With one of the coolest experiments ever. In nineteen sixty nine, the Apollo eleven astronauts set a special mirror panel on the Moon.", 3,
   "With one of the COOLEST experiments ever. In 1969, APOLLO 11 set a MIRROR PANEL on the Moon."),
 N("Later, Apollo fourteen and fifteen left more. The panels are covered in hundreds of little glass corner mirrors.", 3,
   "APOLLO 14 and 15 left MORE. Hundreds of little glass CORNER MIRRORS."),
 K("Mirrors on the Moon? So the Moon can check its hair?", 3, "MIRRORS on the Moon? So the Moon can check its HAIR?"),
 N("Ha! Not quite. A corner mirror is special. Whatever direction light comes from, it bounces straight back to where it came from.", 3,
   "Not quite! A CORNER MIRROR sends light STRAIGHT BACK to where it came from."),
 K("Like a ball I throw into a corner, that comes right back to me!", 3, "Like a ball thrown into a CORNER that comes RIGHT BACK to me!"),
 N("Exactly! So scientists on Earth fire a powerful laser at the Moon, and wait for the light to come back.", 3,
   "EXACTLY! Scientists fire a powerful LASER at the Moon, and WAIT for it to come back."),
 N("By the time the beam reaches the Moon, it has spread out to about four miles wide.", 3, "By the time the beam reaches the Moon, it's about 4 MILES WIDE."),
 N("Only a tiny bit hits the mirrors. Sometimes just one single particle of light makes it home, every few seconds.", 3,
   "Only a TINY bit hits the mirrors. Sometimes just ONE particle of light comes home, every few seconds."),
 N("The trip there and back takes about two and a half seconds. Time it perfectly, and you know the distance to within a few millimeters.", 3,
   "There and back: about 2.5 SECONDS. Time it, and you know the distance to a few MILLIMETERS."),
 K("We've been bouncing lasers off the Moon for over fifty years? That is so cool.", 3, "Bouncing LASERS off the Moon for over 50 YEARS? So COOL.", gap=0.8),
 # 4 why: tides (t1-t9)
 K("But why is it moving away? Is the Moon mad at us?", 4, "But WHY is it moving away? Is the Moon MAD at us?"),
 N("Ha! No. It's because of tides. The Moon's gravity pulls on Earth's oceans, and makes them bulge.", 4, "No! It's the TIDES. The Moon's gravity pulls on our OCEANS and makes them BULGE."),
 N("But Earth spins much faster than the Moon goes around us. Earth spins once a day. The Moon takes about a month.", 4,
   "Earth spins ONCE A DAY. The Moon takes about a MONTH to go around us."),
 N("So Earth's spin drags that bulge of water a little bit ahead of the Moon.", 4, "So Earth's spin DRAGS the bulge a little bit AHEAD of the Moon."),
 K("The ocean is running ahead! Like an excited puppy!", 4, "The ocean is RUNNING AHEAD! Like an excited PUPPY!"),
 N("Ha, yes. And that bulge has gravity too. It tugs the Moon forward, giving it a tiny push.", 4, "And the bulge has GRAVITY too. It TUGS the Moon FORWARD. A tiny PUSH."),
 N("A push forward makes the Moon swing out into a slightly bigger orbit. About three millimeters farther, every month.", 4,
   "A push forward = a slightly BIGGER orbit. About 3 MILLIMETERS farther, EVERY MONTH."),
 N("And here's the trade. The Moon tugs back on the bulge, and that slowly brakes Earth's spin.", 4, "The trade: the Moon tugs BACK, and slowly BRAKES Earth's spin."),
 K("Wait. If Earth spins slower... then a day gets longer?", 4, "WAIT. If Earth spins SLOWER... a DAY gets LONGER?", gap=0.8),
 # 5 dinosaur days (d1-d8)
 N("Yes! And this is where it gets weird. In the past, days were shorter. And we can prove it with a shell.", 5,
   "YES! And this is where it gets WEIRD. Days used to be SHORTER. And a SHELL proves it."),
 N("Seventy million years ago, when dinosaurs were still around, a kind of clam lived in a warm sea, in what is now Oman.", 5,
   "70 MILLION years ago, with DINOSAURS around, a CLAM lived in a warm sea, in what is now OMAN."),
 N("It grew so fast that it added one thin growth ring, every single day. Like a diary, written in shell.", 5, "It added ONE growth ring EVERY DAY. Like a DIARY written in SHELL."),
 K("A clam diary! Dear diary, today I sat there. Again.", 5, "A CLAM DIARY! 'Dear diary, today I sat there. AGAIN.'"),
 N("Scientists used a laser to read the rings, day by day, and season by season.", 5, "Scientists used a LASER to read the rings: day by day, season by season."),
 N("And they found that its year had three hundred seventy two days. Not three hundred sixty five.", 5, "Its year had 372 DAYS. Not 365!"),
 N("Same trip around the Sun, but Earth spun faster. So each day was only about twenty three and a half hours.", 5,
   "Same trip around the Sun, but Earth spun FASTER. Each day: about 23.5 HOURS."),
 K("So a dinosaur's day was half an hour shorter than mine!", 5, "A DINOSAUR'S day was HALF AN HOUR shorter than mine!", gap=0.8),
 # 6 18-hour days (b1-b7)
 N("Now go back even further. One point four billion years ago, long before dinosaurs.", 6, "Now go back FURTHER. 1.4 BILLION years ago, long before dinosaurs."),
 N("Scientists studied ancient rock layers that recorded tiny, regular wobbles in Earth's orbit and spin.", 6,
   "Scientists read ancient ROCK LAYERS that recorded tiny WOBBLES in Earth's orbit and spin."),
 N("Their answer: back then, a day on Earth lasted just over eighteen hours.", 6, "Their answer: a day lasted just over 18 HOURS."),
 K("Eighteen hours! Breakfast, school, dinner, bed, and then it's breakfast again!", 6, "18 HOURS! Breakfast, school, dinner, bed... BREAKFAST AGAIN!"),
 N("And the Moon was closer to Earth. It would have looked bigger in the sky.", 6, "And the Moon was CLOSER. It would have looked BIGGER in the sky."),
 N("So the story runs one way. Short days and a close Moon in the past. Longer days and a farther Moon in the future.", 6,
   "PAST: short days, close Moon. FUTURE: longer days, farther Moon."),
 K("Okay, so what happens in the future? Does the Moon just keep going?", 6, "So what happens in the FUTURE? Does the Moon just KEEP GOING?", gap=0.8),
 # 7 the last total eclipse (e1-e11) - biggest wow
 N("Here's the biggest surprise. It's about solar eclipses.", 7, "Here's the BIGGEST surprise. It's about SOLAR ECLIPSES."),
 N("The Sun is about four hundred times wider than the Moon. But it's also about four hundred times farther away.", 7,
   "The Sun is about 400x WIDER than the Moon. But also about 400x FARTHER away."),
 N("So from Earth, they look almost exactly the same size in the sky.", 7, "So from Earth, they look almost EXACTLY the SAME SIZE."),
 K("That's a crazy coincidence!", 7, "That's a CRAZY coincidence!"),
 N("It is! That's why, in a total solar eclipse, the Moon can cover the Sun perfectly, and day turns into night.", 7,
   "That's why in a TOTAL eclipse, the Moon covers the Sun PERFECTLY, and DAY turns into NIGHT."),
 K("I've seen pictures! The sky goes dark in the middle of the day!", 7, "I've seen PICTURES! The sky goes DARK in the middle of the DAY!"),
 N("But the Moon is drifting away. And as it gets farther, it looks a tiny bit smaller.", 7, "But the Moon is DRIFTING AWAY. Farther away = a tiny bit SMALLER."),
 N("In about six hundred million years, the Moon will look too small to cover the whole Sun.", 7, "In about 600 MILLION years, it will look TOO SMALL to cover the whole Sun."),
 N("That's when Earth will see its last total solar eclipse. Ever.", 7, "That's when Earth sees its LAST total solar eclipse. EVER."),
 K("No! So what do we get instead?", 7, "NO! So what do we get INSTEAD?"),
 N("Only ring eclipses. The Moon covers the middle, and a bright ring of Sun shines around it. They're called annular eclipses.", 7,
   "Only RING eclipses: a bright ring of Sun around the Moon. They're called ANNULAR eclipses."),
 K("So we live in the lucky time, when the Moon fits perfectly. Lucky us!", 7, "So we live in the LUCKY time, when the Moon fits PERFECTLY!", gap=0.8),
 # 8 will it fly away (f1-f8)
 K("But wait. Will the Moon ever fly away completely?", 8, "But WAIT. Will the Moon ever FLY AWAY completely?"),
 N("No. Scientists say the Moon will not leave Earth.", 8, "NO. Scientists say the Moon will NOT leave Earth."),
 N("If nothing else changed, in about fifty billion years, Earth's spin would slow so much that it would always show the same side to the Moon.", 8,
   "In about 50 BILLION years, Earth would spin so slowly it always shows the Moon the SAME SIDE."),
 N("The Moon already does that to us. We always see the same face of the Moon.", 8, "The Moon ALREADY does that. We always see the SAME FACE of the Moon."),
 K("So Earth and the Moon would just stare at each other forever. Awkward.", 8, "So Earth and Moon would just STARE at each other FOREVER. Awkward."),
 N("But that will never happen, because the Sun changes first. In about five billion years, it will swell into a red giant.", 8,
   "But the SUN changes first: in about 5 BILLION years, it swells into a RED GIANT."),
 N("Long before that far future, the Moon will still be right there, keeping us company.", 8, "Long before that, the Moon is still RIGHT THERE, keeping us company."),
 K("So the Moon is leaving, very, very slowly. But it's never really leaving at all.", 8, "So it's leaving... VERY slowly. But never REALLY leaving at all.", gap=0.8),
 # 9 recap + poll (r1-r6)
 N("Let's recap. The Moon drifts away about three point eight centimeters a year, measured with mirrors left by astronauts.", 9,
   "Recap: the Moon drifts away about 3.8 CM a YEAR, measured with MIRRORS left by astronauts."),
 N("Tides push it out and slow Earth down. So days were shorter for the dinosaurs, and will be longer in the future.", 9,
   "TIDES push it out and SLOW Earth down. Shorter days for DINOSAURS, longer days in the FUTURE."),
 N("And in about six hundred million years, the last total solar eclipse will happen.", 9, "And in about 600 MILLION years: the LAST total solar eclipse."),
 N("Your turn. Which Earth would you pick? A, dinosaur Earth, with shorter days? Or B, future Earth, with longer days?", 9,
   "Your turn: which Earth would YOU pick? A: DINOSAUR Earth, shorter days? Or B: FUTURE Earth, longer days?"),
 K("B! Longer days mean longer weekends!", 9, "B! Longer days = LONGER WEEKENDS!"),
 N("Tell us in the comments. A new parallel world, every day.", 9, "Tell us in the comments! A new parallel world, every day.", gap=1.8),
]
CHAPTERS = {1: 'The Moon is drifting away', 2: 'The quick answer: 3.8 cm a year', 3: 'Mirrors on the Moon', 4: 'Why: the tides',
            5: 'A clam diary from the dinosaurs', 6: 'When a day was 18 hours', 7: 'The LAST total solar eclipse',
            8: 'Will the Moon ever fly away?', 9: 'Recap + your pick'}
META = dict(id='long20_moon_moving_away', title="Is the Moon Moving AWAY From Earth? (Explained) \U0001F300",
    description=("Is the Moon moving away from Earth? Yes: about 3.8 cm (1.5 inches) every year. Nova and Kiko find out how we "
                 "measure it with mirrors left on the Moon, why the tides push the Moon away and make our days longer, what a "
                 "70-million-year-old clam says about dinosaur days, and when Earth will see its LAST total solar eclipse.\n"
                 "Apollo 11, 14 and 15 left corner-mirror panels on the Moon; lasers fired from Earth bounce back in about 2.5 "
                 "seconds, so the distance is known to a few millimeters. Earth spins faster than the Moon orbits, so the tidal "
                 "bulge runs ahead of the Moon, tugs it forward into a bigger orbit and slowly brakes Earth's spin. A rudist clam "
                 "from about 70 million years ago grew one ring a day and shows 372 days a year, so days were about 23.5 hours; "
                 "1.4 billion years ago a day lasted just over 18 hours. The Sun is about 400 times wider than the Moon and about "
                 "400 times farther away, so they look the same size; in about 600 million years the Moon will look too small, "
                 "and only ring-shaped (annular) eclipses will be left. The Moon will not leave Earth: Earth would lock to the Moon "
                 "in about 50 billion years, but the Sun becomes a red giant in about 5 billion years first.\n"
                 "'More than 2 meters since 1969' is our own arithmetic (about 57 years x 3.8 cm).\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: NASA Goddard ('Measuring the Moon's Distance'); NASA JPL ('The Apollo experiment that keeps on giving', "
                 "2019); University of Wisconsin-Madison (Meyers & Malinverno, PNAS 2018); Columbia Earth Institute; Live Science "
                 "and Vrije Universiteit Brussel (de Winter et al. 2020, Paleoceanography and Paleoclimatology); Smithsonian "
                 "National Air and Space Museum ('Limited edition: total solar eclipses'); Space.com; NPR; Live Science ('Will Earth "
                 "ever lose its moon?'); Universe Today.\n\n"
                 "#moon #space #science #astronomy #swirlverse"),
    tags=['is the moon moving away from earth', 'moon moving away', 'why is the moon moving away', 'moon drifting away',
          'lunar laser ranging', 'apollo mirrors on the moon', 'are days getting longer', 'dinosaur day length',
          'last total solar eclipse', 'moon facts', 'space explained', 'science for kids', 'swirlverse'])
THINK = (4, 6)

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
def pingpong(T, x, y, r):
    T.shape(ellipse_pts(x, y, r, r, 30), '#ffffff', shadow='#e0e0e8', lw=6); T.stroke([(x - r*0.5, y - r*0.3), (x - r*0.2, y - r*0.6)], lw=5, col='#ffffff')
def panel(T, x, y, s=1.0, glint=0.0, n=10):
    w = 360*s; h = 260*s
    T.stroke([(x - w*0.35, y + h/2), (x - w*0.45, y + h/2 + 90*s)], lw=8, col='#8a8a96'); T.stroke([(x + w*0.35, y + h/2), (x + w*0.45, y + h/2 + 90*s)], lw=8, col='#8a8a96')
    T.shape(rect(x - w/2, y - h/2, w, h), '#7a7f8e', shadow='#5a5f6e', lw=8)
    m = 6; cw = (w - 30*s)/m; rows = 4; chh = (h - 30*s)/rows
    for j in range(rows):
        for i in range(m):
            cx = x - w/2 + 15*s + (i + 0.5)*cw; cy = y - h/2 + 15*s + (j + 0.5)*chh
            T.shape(ellipse_pts(cx, cy, cw*0.4, chh*0.4, 14), '#2a3a5a', lw=3)
            T.dot(cx - cw*0.12, cy - chh*0.12, 4*s, '#b8d8ff')
    if glint > 0: T.glow(x, y, 80*s, '#ffffff', ((2.0, 0.25*glint), (1.0, 0.6*glint)))
def ground_moon(T, y=820):
    T.shape([(-200, y), (400, y - 30), (900, y + 10), (1500, y - 25), (2200, y), (2200, 1400), (-200, 1400)], '#bdb8aa', shadow='#9a9486', lw=8)
    for (x, r) in ((200, 50), (700, 36), (1250, 60), (1700, 40)): T.shape(ellipse_pts(x, y + 90, r*1.6, r*0.4, 18), '#a7a194', lw=4)
def telescope(T, x, y, s=1.0, ang=-0.55):
    T.shape(rect(x - 160*s, y - 40*s, 320*s, 80*s), '#ffffff', shadow='#d0d4e0', lw=7)
    T.shape(ellipse_pts(x, y - 150*s, 170*s, 150*s, 40)[0:21] + [(x - 170*s, y - 150*s)], '#e8ecf5', shadow='#c0c6d6', lw=7)
    c = T.c; c.save(); X, Y = T.xf((x, y - 160*s)); c.translate(X, Y); c.rotate(ang); c.translate(-X, -Y)
    T.shape(rect(x - 30*s, y - 230*s, 230*s, 70*s), '#5a6178', lw=6); c.restore()
def beam(T, x0, y0, x1, y1, k, w0=6, w1=40, col=LASER, alpha=0.8):
    if k <= 0.01: return
    xe = x0 + (x1 - x0)*k; ye = y0 + (y1 - y0)*k; a = math.atan2(ye - y0, xe - x0); nx, ny = -math.sin(a), math.cos(a); w = w0 + (w1 - w0)*k
    T.flat([(x0 + nx*w0/2, y0 + ny*w0/2), (xe + nx*w/2, ye + ny*w/2), (xe - nx*w/2, ye - ny*w/2), (x0 - nx*w0/2, y0 - ny*w0/2)], col, alpha)
    T.glow(xe, ye, 16, col, ((2.0, 0.3), (1.0, 0.7)))
def photon(T, x, y, col=LASER): T.glow(x, y, 18, col, ((2.2, 0.25), (1.2, 0.6))); T.dot(x, y, 9, '#eaffea')
def clock(T, c, x, y, r, frac, txt=None, col=GOLD, hours=24):
    T.shape(ellipse_pts(x, y, r, r, 48), '#fff8e8', shadow='#e8dcc0', lw=8)
    for i in range(12): a = i*math.pi/6; T.stroke([(x + 0.82*r*math.cos(a), y + 0.82*r*math.sin(a)), (x + 0.92*r*math.cos(a), y + 0.92*r*math.sin(a))], lw=6, col=INK)
    if frac > 0:
        pts = [(x, y)] + [(x + 0.75*r*math.sin(2*math.pi*frac*i/40), y - 0.75*r*math.cos(2*math.pi*frac*i/40)) for i in range(41)]
        T.flat(pts, col, 0.55)
    a = 2*math.pi*frac; T.stroke([(x, y), (x + 0.7*r*math.sin(a), y - 0.7*r*math.cos(a))], lw=10, col=INK); T.dot(x, y, 12, INK)
    if txt: label(c, txt, x, y + r + 70, 72, col, 0, 1.0)
def clam(T, x, y, s=1.0, rings=0.0, t=0.0):
    T.shape([(x - 120*s, y + 120*s), (x - 160*s, y - 200*s), (x - 40*s, y - 300*s), (x + 60*s, y - 300*s), (x + 170*s, y - 200*s), (x + 120*s, y + 120*s)], '#d8b88a', shadow='#b8946a', lw=8)
    T.shape(ellipse_pts(x, y - 300*s, 120*s, 40*s, 26), '#c9a678', lw=7)
    n = int(18*rings)
    for i in range(n):
        yy = y + 100*s - i*21*s; ww = 130*s + 25*s*math.sin(i*0.5)
        T.stroke([(x - ww, yy), (x + ww, yy)], lw=4, col='#8a6a44' if i % 6 else '#5a3e22')
    T.dot(x - 40*s, y - 330*s, 9*s, INK); T.dot(x + 40*s, y - 330*s, 9*s, INK)
def dino(T, x, y, s=1.0, t=0.0):
    """original friendly cartoon long-neck dinosaur"""
    T.shape(ellipse_pts(x, y, 230*s, 120*s, 36), '#7ccf6a', shadow='#5aa84c', lw=8)
    nb = 12*math.sin(t*2)
    T.shape([(x + 150*s, y - 60*s), (x + 260*s + nb, y - 320*s), (x + 330*s + nb, y - 330*s), (x + 260*s, y - 40*s)], '#7ccf6a', shadow='#5aa84c', lw=7)
    T.shape(ellipse_pts(x + 320*s + nb, y - 345*s, 70*s, 45*s, 24), '#7ccf6a', shadow='#5aa84c', lw=7); T.dot(x + 340*s + nb, y - 355*s, 9*s, INK)
    T.shape([(x - 200*s, y - 20*s), (x - 420*s, y + 40*s), (x - 210*s, y + 50*s)], '#7ccf6a', shadow='#5aa84c', lw=7)
    for lx in (-130, -50, 70, 150): T.shape(rect(x + lx*s - 26*s, y + 70*s, 52*s, 120*s), '#6abb58', lw=6)
def rocks(T, c, x, y, w, h, k, t):
    n = 12
    for i in range(n):
        if i/n > k: break
        col = ('#c98a5a', '#e0b080', '#a86a44', '#d8a070')[i % 4]
        T.shape(rect(x, y + h - (i + 1)*h/n, w, h/n + 2), col, lw=4)
        T.stroke([(x + w*(0.1 + 0.8*j/20), y + h - (i + 0.5)*h/n + 6*math.sin(j*1.2 + i)) for j in range(21)], lw=3, col='#6a4428')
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
def drift_scene(T, c, t, u, mx0=1250, speed=40, label_t=0.8, txt='+3.8 cm EVERY YEAR', ex=420):
    mx = mx0 + speed*u
    T.stroke(ellipse_pts(ex, 560, mx - ex, (mx - ex)*0.18, 90) + [ellipse_pts(ex, 560, mx - ex, (mx - ex)*0.18, 90)[0]], lw=3, col='#5a5a9a', alpha=0.6)
    earth(T, ex, 560, 210, t); moon(T, mx, 560, 85, face=True, t=t)
    for i in range(4): T.stroke([(mx - 120 - i*40, 520 + i*26), (mx - 160 - i*40, 520 + i*26)], lw=6, col='#fff6d8', alpha=0.6)
    arrowh(T, mx + 110, 560, mx + 260, 560, GOLD, 12, ease((u - 0.4)/0.4))
    if txt: pop(c, u, txt, 960, 830, 84, GOLD, label_t)

# ---------------------------------------------------------------- 1 cold open
def sh_o1(T, t, t0):
    u = t - t0 + 1.2; c = T.c; space(T, t); drift_scene(T, c, t, u, 1150, 60, 0.0)
    label(c, 'THE MOON IS LEAVING?!', 960, 140, 100, '#ffffff', -0.02, 1.0)
def sh_o2(T, t, t0): kiko_r(lambda T, t, u: moon(T, 1520 + 30*u, 380, 80, face=True, t=t), 'LEAVING US?!', SKYB, brow=1.0, sm=-0.5, o=0.8, er=54, look=(0.6, -0.4))(T, t, t0)
def sh_o3(T, t, t0):
    u = t - t0; c = T.c; space(T, t, '#05061a', '#14122e'); ground_moon(T, 760); panel(T, 960, 560, 1.4, clamp(math.sin(u*2.5)))
    beam(T, 300, -60, 900, 470, ease(u/1.2), 6, 40)
    pop(c, u, 'MIRRORS ON THE MOON', 960, 140, 96, GOLD, 0.4)
def sh_o4(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    clock(T, c, 480, 460, 200, clamp(u/3.0)*1.0, 'LONGER DAYS', MINT)
    sun(T, 1440, 460, 170, t); k = clamp((u - 1.6)/1.4); disc(T, 1440 - 420*(1 - k), 460, 172)
    stamp(c, u, 'THE LAST ECLIPSE?', 3.4, 1440, 760, 76, RED, -0.05)
sh_o5 = card3("BY THE END, YOU'LL KNOW...", [
    ('HOW FAST', GOLD, lambda T, a, x, y: (pingpong(T, x, y - 40, 70), label(T.c, '3.8 cm?', x, y + 120, 70, GOLD, 0, 1.0))),
    ('HOW WE KNOW', LASER, lambda T, a, x, y: (panel(T, x, y + 60, 0.8, clamp(math.sin(a*3))), beam(T, x - 260, y - 260, x - 40, y + 20, clamp(a/0.8), 4, 20)))
    , ('WILL IT FLY AWAY?', PINK, lambda T, a, x, y: (moon(T, x + 20*math.sin(a), y, 120, face=True, t=a), label(T.c, '?', x + 180, y - 140, 140, PINK, 0.1, 1.0)))], 1.3, DARK)
sh_o6 = kclose(SPACE, 'HOLD ON, MOON!', GOLD, lambda T, t, u: moon(T, 620, 520, 170, face=True, t=t), ty=200, tx=620, sm=0.9, brow=0.8, armF=((-260, -160), 0), look=(-0.8, -0.2))

# ---------------------------------------------------------------- 2 quick answer
def sh_q1(T, t, t0):
    u = t - t0; c = T.c; space(T, t); drift_scene(T, c, t, u, 1250, 30, 0.6, '3.8 cm EVERY YEAR')
    stamp(c, u, 'YES!', 0.3, 1600, 220, 120, MINT, -0.1)
def sh_q2(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    pingpong(T, 960, 480, 160*back((u - 0.2)/0.3, 1.4) + 1)
    k = ease((u - 0.9)/0.6); tape(T, c, 800, 1120, 720, k)
    pop(c, u, '3.8 cm  =  1.5 INCHES', 960, 160, 96, GOLD, 0.5)
    pop(c, u, '= ONE PING-PONG BALL', 960, 860, 72, '#ffffff', 1.5)
sh_q3 = kiko_r(lambda T, t, u: pingpong(T, 1520, 420, 60 + 4*math.sin(t*5)), "THAT'S NOTHING!", PINK, brow=-0.4, sm=0.3, look=(0.6, -0.3))
def sh_q4(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    yrs = int(1969 + clamp(u/3.2)*57); cm = (yrs - 1969)*3.8
    label(c, str(yrs), 520, 330, 170, GOLD, 0, 1.0)
    for i in range(int(cm/38)): pingpong(T, 300 + (i % 15)*80, 560 + (i // 15)*90, 34)
    label(c, f'{cm/100:.1f} m' if cm > 0 else '0 m', 1420, 330, 170, MINT, 0, 1.0)
    pop(c, u, 'SINCE 1969: MORE THAN 2 METERS!', 960, 830, 76, '#ffffff', 3.0)
def sh_q5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(1400, 160), (1400, 880)], lw=10, col=GOLD)
    for i in range(11): T.stroke([(1370, 880 - i*72), (1430, 880 - i*72)], lw=6, col=GOLD)
    label(c, '2 m', 1560, 180, 90, GOLD, 0, 1.0)
    kiko_at(T, t, 760, 1060, 0.9, face=1, look=(0.8, -0.6), brow=1.0, sm=0.9, o=0.6, er=52)
    pop(c, u, 'TALLER THAN DAD!', 760, 150, 90, PINK, 0.4)
def sh_q6(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    k = ease(u/3.5); earth(T, 300, 540, 160, t); mx = 760 + 900*k; moon(T, mx, 540, 70)
    tape(T, c, 470, mx - 80, 700, 1.0)
    label(c, ('MILLIONS OF YEARS...' if k < 0.6 else 'BILLIONS OF YEARS...'), 960, 160, 88, GOLD, -0.02, back(u/0.3, 1.5))
    pop(c, u, 'THOUSANDS OF km', 1150, 830, 80, '#ffffff', 2.4)
sh_q7 = kiko_r(lambda T, t, u: (moon(T, 1560, 330, 70), pingpong(T, 1400, 520, 30), label(T.c, '?', 1480, 440, 90, GOLD, 0, 1.0)), 'HOW?!', GOLD, brow=1.0, sm=-0.2, o=0.5, look=(0.6, -0.5))

# ---------------------------------------------------------------- 3 mirrors
def sh_m1(T, t, t0):
    u = t - t0; c = T.c; space(T, t, '#05061a', '#14122e'); earth(T, 1640, 220, 90, t); ground_moon(T, 760)
    panel(T, 880, 600 - 300*(1 - ease(u/0.8)), 1.3)
    pop(c, u, 'APOLLO 11  \u2022  1969', 900, 150, 100, GOLD, 0.6)
def sh_m2(T, t, t0):
    u = t - t0; c = T.c; space(T, t, '#05061a', '#14122e'); ground_moon(T, 760)
    for i, (x, nm, n) in enumerate(((420, 'APOLLO 11', 100), (960, 'APOLLO 14', 100), (1500, 'APOLLO 15', 300))):
        k = back((u - 0.3 - i*0.6)/0.3, 1.4)
        if k > 0.02: panel(T, x, 560, 0.75*k*(1.4 if n == 300 else 1.0)); pop(c, u, nm, x, 300, 64, GOLD, 0.3 + i*0.6); pop(c, u, f'{n} MIRRORS', x, 830, 56, '#ffffff', 0.5 + i*0.6)
sh_m3 = kiko_r(lambda T, t, u: (T.shape(rect(1430, 290, 180, 240), '#cfe8ff', lw=7), moon(T, 1520, 410, 60, face=True, t=t)), 'MOON SELFIE?', PINK, sm=0.9, brow=0.6, look=(0.6, -0.3))
def sh_m4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(1500, 200), (1500, 800), (900, 800)], lw=16, col='#cfe8ff')
    p = (u*0.6) % 1.0; path = [(300, 300), (1500, 650), (1150, 800), (300, 430)]
    if p < 0.4: k = p/0.4; x = 300 + 1200*k; y = 300 + 350*k
    elif p < 0.55: k = (p - 0.4)/0.15; x = 1500 - 350*k; y = 650 + 150*k
    else: k = (p - 0.55)/0.45; x = 1150 - 850*k; y = 800 - 370*k
    T.stroke([(300, 300), (1500, 650)], lw=4, col=LASER, alpha=0.4); T.stroke([(1500, 650), (1150, 800), (300, 430)], lw=4, col=LASER, alpha=0.4)
    photon(T, x, y)
    pop(c, u, 'CORNER MIRROR', 760, 150, 100, GOLD, 0.2); pop(c, u, 'LIGHT GOES STRAIGHT BACK', 760, 860, 64, '#ffffff', 1.2)
def sh_m5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(1500, 200), (1500, 800), (900, 800)], lw=16, col='#ffb3c8')
    p = (u*0.7) % 1.0
    if p < 0.4: k = p/0.4; x = 300 + 1200*k; y = 300 + 350*k
    elif p < 0.55: k = (p - 0.4)/0.15; x = 1500 - 350*k; y = 650 + 150*k
    else: k = (p - 0.55)/0.45; x = 1150 - 850*k; y = 800 - 370*k
    T.shape(ellipse_pts(x, y, 40, 40, 24), '#ff9a3d', shadow='#e07020', lw=6)
    kiko_at(T, t, 200, 1080, 0.7, face=1, look=(0.6, -0.4), sm=0.9, brow=0.8)
    pop(c, u, 'BOING! RIGHT BACK!', 900, 150, 96, PINK, 0.3)
def sh_m6(T, t, t0):
    u = t - t0; c = T.c; space(T, t); earth(T, 300, 700, 260, t); telescope(T, 330, 470, 0.7)
    moon(T, 1650, 230, 90)
    k = ease((u - 0.4)/1.0); beam(T, 470, 360, 1600, 260, k, 6, 30)
    pop(c, u, 'FIRE THE LASER!', 1150, 650, 96, LASER, 0.3)
def sh_m7(T, t, t0):
    u = t - t0; c = T.c; space(T, t, '#05061a', '#14122e'); ground_moon(T, 760)
    k = ease(u/1.0); T.flat(ellipse_pts(960, 760, 900*k + 10, 110*k + 4, 40), LASER, 0.25)
    panel(T, 960, 640, 0.35)
    arrowh(T, 200, 640, 60, 640, '#ffffff', 8, ease((u - 1.0)/0.4)); arrowh(T, 1720, 640, 1860, 640, '#ffffff', 8, ease((u - 1.0)/0.4))
    pop(c, u, 'BEAM: ~4 MILES WIDE!', 960, 160, 100, GOLD, 0.8); pop(c, u, 'TINY MIRROR PANEL', 960, 470, 56, '#ffffff', 1.4)
def sh_m8(T, t, t0):
    u = t - t0; c = T.c; space(T, t); earth(T, 300, 700, 260, t); telescope(T, 330, 470, 0.7); moon(T, 1650, 230, 90)
    p = (u % 3.0)/3.0
    if u > 0.6: photon(T, 1600 - 1130*p, 260 + 100*p)
    for i in range(int(clamp(u/1.0, 0, 3))): T.dot(1200 + i*60, 830, 0, LASER)
    pop(c, u, 'ONE LIGHT PARTICLE...', 1150, 650, 80, LASER, 0.3); pop(c, u, '...EVERY FEW SECONDS', 1150, 760, 64, '#ffffff', 1.4)
def sh_m9(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t); earth(T, 260, 540, 150, t); moon(T, 1660, 540, 70)
    p = clamp(u/2.6); x = 420 + 1170*p*2 if p < 0.5 else 1590 - 1170*(p - 0.5)*2
    T.stroke([(420, 520), (1590, 520)], lw=4, col=LASER, alpha=0.5); photon(T, x, 520)
    label(c, f'{min(u, 2.5):.1f} s', 960, 360, 150, GOLD, 0, 1.0)
    pop(c, u, 'THERE AND BACK: ~2.5 SECONDS', 960, 150, 80, '#ffffff', 0.3); pop(c, u, 'ACCURATE TO A FEW MILLIMETERS!', 960, 800, 72, MINT, 2.8)
sh_m10 = kclose(SPACE, '50+ YEARS OF LASERS!', LASER, lambda T, t, u: (moon(T, 620, 500, 150), beam(T, 0, 1000, 620, 520, 1.0, 8, 30, alpha=0.6 + 0.3*math.sin(t*8))), ty=180, tx=660, sm=1.0, brow=0.9)

# ---------------------------------------------------------------- 4 tides
sh_t1 = kiko_r(lambda T, t, u: moon(T, 1520, 400, 80, face=True, t=t), 'IS THE MOON MAD?', RED, brow=-0.8, sm=-0.3, look=(0.6, -0.3))
def tide_scene(T, c, t, u, bang=0.0, mang=0.0, push=0.0, brake=0.0, spin=0.25, bul=0.35):
    space(T, t); ex, ey = 760, 560
    earth(T, ex, ey, 220, t, spin, bul, bang)
    R = 620; mx, my = ex + R*math.cos(mang), ey + R*math.sin(mang)*0.55; moon(T, mx, my, 70)
    if push > 0:
        bx, by = ex + 300*math.cos(bang), ey + 300*math.sin(bang)
        T.stroke([(bx, by), (mx, my)], lw=6, col=PINK, alpha=0.6*push)
        arrowh(T, mx, my, mx + 160*math.cos(mang + math.pi/2)*0.6 + 60*math.cos(mang), my + 160*math.sin(mang + math.pi/2)*0.55, PINK, 10, push)
    if brake > 0:
        for i in range(3):
            a = -1.2 + i*0.35; T.stroke([(ex + 290*math.cos(a + j*0.03), ey + 290*math.sin(a + j*0.03)) for j in range(12)], lw=10, col=RED, alpha=brake)
    return ex, ey
def sh_t2(T, t, t0):
    u = t - t0; c = T.c; tide_scene(T, c, t, u, 0.0, 0.0, bul=0.35*ease(u/1.5))
    pop(c, u, 'TIDES!', 960, 140, 120, SKYB, 0.2); pop(c, u, 'THE OCEANS BULGE', 760, 860, 72, '#ffffff', 1.2)
def sh_t3(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    earth(T, 520, 520, 220, t, 1.4); moon(T, 1440, 520, 120)
    T.stroke(ellipse_pts(1440, 520, 200, 200, 40)[0:int(clamp(u/4)*40) + 1], lw=8, col=GOLD)
    label(c, '1 DAY', 520, 840, 90, SKYB, 0, 1.0); label(c, '~1 MONTH', 1440, 840, 90, GOLD, 0, back((u - 0.8)/0.3, 1.5))
    pop(c, u, 'SPIN vs ORBIT', 960, 140, 100, '#ffffff', 0.2)
def sh_t4(T, t, t0):
    u = t - t0; c = T.c; bang = 0.45*ease((u - 0.5)/1.5)
    tide_scene(T, c, t, u, bang, 0.0, bul=0.35)
    if u > 1.8: arrowh(T, 760 + 300*math.cos(0.1), 560 + 300*math.sin(0.1) - 20, 760 + 300*math.cos(0.5), 560 + 300*math.sin(0.5), GOLD, 10, ease((u - 1.8)/0.4))
    pop(c, u, 'THE BULGE RUNS AHEAD!', 960, 140, 96, GOLD, 0.6)
def sh_t5(T, t, t0):
    u = t - t0; c = T.c; tide_scene(T, c, t, u, 0.45 + 0.05*math.sin(t*6), 0.0, bul=0.4)
    kiko_at(T, t, 1650, 1120, 0.7, face=-1, look=(-0.8, -0.3), sm=1.0, brow=0.8, o=0.5)
    pop(c, u, 'EXCITED PUPPY OCEAN!', 960, 140, 96, PINK, 0.3)
def sh_t6(T, t, t0):
    u = t - t0; c = T.c; tide_scene(T, c, t, u, 0.45, 0.0, push=ease((u - 0.6)/0.6), bul=0.4)
    pop(c, u, 'A TINY TUG FORWARD', 960, 140, 96, PINK, 0.3)
def sh_t7(T, t, t0):
    u = t - t0; c = T.c; space(T, t); ex, ey = 700, 560
    earth(T, ex, ey, 180, t, 0.25, 0.4, 0.45)
    a = u*0.5; R = 520 + 80*ease(u/4)
    for rr, al in ((520, 0.35), (R, 0.8)): T.stroke([(ex + rr*math.cos(i*0.1), ey + rr*0.55*math.sin(i*0.1)) for i in range(64)], lw=4, col=GOLD, alpha=al)
    moon(T, ex + R*math.cos(a), ey + R*0.55*math.sin(a), 64)
    pop(c, u, 'A BIGGER ORBIT', 960, 140, 100, GOLD, 0.2); pop(c, u, '+3 mm EVERY MONTH', 1350, 860, 76, '#ffffff', 1.6)
def sh_t8(T, t, t0):
    u = t - t0; c = T.c; tide_scene(T, c, t, u, 0.45, 0.0, brake=ease((u - 0.8)/0.5), spin=0.25*(1 - 0.5*clamp(u/4)), bul=0.4)
    stamp(c, u, 'BRAKES ON!', 1.6, 1500, 780, 90, RED, -0.06)
    pop(c, u, "THE TRADE", 960, 140, 100, GOLD, 0.2)
sh_t9 = kiko_r(lambda T, t, u: clock(T, T.c, 1520, 420, 110, (u*0.15) % 1.0), 'LONGER DAYS?!', MINT, brow=1.0, sm=-0.2, o=0.6, look=(0.6, -0.4))

# ---------------------------------------------------------------- 5 clam diary
def sh_d1(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); clam(T, 960, 640, 1.0, ease((u - 1.4)/1.4))
    pop(c, u, 'THIS IS WHERE IT GETS WEIRD...', 960, 140, 84, GOLD, 0.2)
    stamp(c, u, 'DAYS WERE SHORTER', 2.6, 960, 860, 70, RED, -0.04)
def sh_d2(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#7fd8ff', '#2aa0c8', 1080)
    T.shape([(-100, 760), (2100, 740), (2100, 1300), (-100, 1300)], '#e8d39a', shadow='#cdb478', lw=8)
    for i in range(6): T.stroke([(i*360 + 40*math.sin(t + i), 300 + i*60), (i*360 + 140 + 40*math.sin(t + i), 300 + i*60)], lw=5, col='#ffffff', alpha=0.5)
    dino(T, 520, 600, 0.75, t); clam(T, 1440, 720, 0.55)
    pop(c, u, '70 MILLION YEARS AGO', 960, 130, 96, GOLD, 0.2); pop(c, u, 'RUDIST CLAM', 1440, 380, 64, '#ffffff', 0.9); pop(c, u, 'TODAY: OMAN', 1440, 900, 60, INK, 1.8)
def sh_d3(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); clam(T, 760, 700, 1.3, clamp(u/3.2))
    T.shape(rect(1230, 320, 520, 440), '#fff8e0', lw=8)
    for i in range(int(clamp(u/3.2)*7)): label(c, f'DAY {i + 1}', 1490, 370 + i*56, 44, '#5a3e22', 0, 1.0, FONT, 4)
    pop(c, u, '1 RING = 1 DAY', 960, 140, 100, GOLD, 0.2); pop(c, u, 'RUDIST CLAM', 760, 830, 64, '#ffffff', 0.6)
sh_d4 = kiko_r(lambda T, t, u: clam(T, 1520, 560, 0.5, 1.0), 'DEAR DIARY...', GOLD, sm=0.4, brow=0.3, look=(0.6, -0.3), o=0.2)
def sh_d5(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); clam(T, 960, 700, 1.3, 1.0)
    yy = 820 - 420*((u*0.35) % 1.0); beam(T, 1700, 200, 1100, yy, 1.0, 4, 8, '#ff3b4f', 0.9)
    pop(c, u, 'LASER READS THE RINGS', 960, 140, 96, '#ffffff', 0.2)
def sh_d6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    n = int(365 + 7*ease((u - 0.8)/1.6))
    label(c, '365', 560, 470, 220, '#8aa0d8', 0, 1.0); label(c, 'TODAY', 560, 650, 70, '#8aa0d8', 0, 1.0)
    label(c, str(n), 1360, 470, 240, GOLD, 0, back((u - 0.5)/0.3, 1.5)); label(c, 'DAYS IN 1 YEAR', 1360, 650, 64, GOLD, 0, back((u - 0.5)/0.3, 1.5))
    pop(c, u, 'THE CLAM\'S YEAR', 960, 140, 100, '#ffffff', 0.2)
def sh_d7(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    clock(T, c, 560, 470, 210, 1.0, 'TODAY: 24 h', '#8aa0d8'); clock(T, c, 1360, 470, 210, 23.5/24*ease((u - 0.6)/1.4), 'THEN: ~23.5 h', GOLD)
    pop(c, u, 'EARTH SPUN FASTER', 960, 120, 96, MINT, 0.2)
def sh_d8(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#7fd8ff', '#bfeaff', 1080)
    T.shape([(-100, 860), (2100, 840), (2100, 1300), (-100, 1300)], '#9adf7a', lw=8)
    dino(T, 520, 700, 0.6, t); kiko_at(T, t, 1400, 1080, 0.85, face=-1, look=(-0.8, -0.4), brow=1.0, sm=0.7, o=0.6)
    pop(c, u, '-30 MINUTES!', 1000, 160, 110, PINK, 0.4)

# ---------------------------------------------------------------- 6 18-hour days
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    T.stroke([(150, 560), (1770, 560)], lw=12, col='#ffffff')
    for x, s_, col, d in ((1650, 'NOW', '#ffffff', 0.2), (1400, '70 MILLION', GOLD, 0.6), (300, '1.4 BILLION', PINK, 1.4)):
        T.stroke([(x, 520), (x, 600)], lw=10, col='#ffffff'); pop(c, u, s_, x, 680, 60, col, d)
    k = ease((u - 0.8)/1.4); T.dot(1650 - 1350*k, 560, 24, PINK)
    pop(c, u, 'GO BACK FURTHER...', 960, 160, 100, GOLD, 0.2)
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t); rocks(T, c, 560, 220, 800, 600, clamp(u/2.0), t)
    pop(c, u, 'ROCK LAYERS = A CLOCK', 960, 140, 96, GOLD, 0.6)
    T.shape(ellipse_pts(1560, 520, 130, 130, 30), '#dff4ff', lw=10, alpha=0.35); T.stroke([(1650, 610), (1760, 720)], lw=26, col='#8a5a3a')
def sh_b3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    clock(T, c, 960, 500, 270, 18/24*ease((u - 0.3)/1.4), None, PINK)
    pop(c, u, 'JUST OVER 18 HOURS', 960, 120, 110, PINK, 1.0)
    pop(c, u, '1.4 BILLION YEARS AGO', 960, 860, 70, '#ffffff', 1.4)
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    items = ('BREAKFAST', 'SCHOOL', 'DINNER', 'BED', 'BREAKFAST!')
    for i, s_ in enumerate(items):
        k = back((u - 0.2 - i*0.55)/0.25, 1.5)
        if k > 0.02: label(c, s_, 330 + i*330, 380 + (i % 2)*90, 62, (GOLD, MINT, ORNG, LILAC, PINK)[i], 0.04*(-1)**i, k)
    kiko_at(T, t, 960, 1120, 0.8, face=1, look=(0.2, -0.6), brow=1.0, sm=-0.4, o=0.8, er=54)
    pop(c, u, '18-HOUR DAY!', 960, 150, 100, PINK, 0.1)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#1a1450', '#e08aa8', 1080)
    T.shape([(-100, 860), (2100, 840), (2100, 1300), (-100, 1300)], '#3a2a4a', lw=8)
    r = 110 + 90*ease((u - 0.4)/1.6); moon(T, 1300, 420, r)
    moon(T, 520, 420, 110, glow=False); label(c, 'TODAY', 520, 640, 60, '#ffffff', 0, 1.0); label(c, 'THEN: CLOSER', 1300, 720, 60, GOLD, 0, back((u - 1.2)/0.3, 1.5))
    pop(c, u, 'A BIGGER MOON IN THE SKY', 960, 120, 88, GOLD, 0.2)
def sh_b6(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    T.stroke([(150, 600), (1770, 600)], lw=12, col='#ffffff'); arrowh(T, 150, 600, 1780, 600, '#ffffff', 12, 1.0)
    clock(T, c, 380, 400, 120, 18/24, None, PINK); moon(T, 380, 760, 70)
    clock(T, c, 960, 400, 120, 1.0, None, '#8aa0d8'); moon(T, 960, 760, 55)
    if u > 1.6: clock(T, c, 1540, 400, 120, ((u - 1.6)*0.3) % 1.0, None, MINT); moon(T, 1540, 760, 40)
    pop(c, u, 'PAST', 380, 180, 70, PINK, 0.2); pop(c, u, 'NOW', 960, 180, 70, '#ffffff', 0.8); pop(c, u, 'FUTURE', 1540, 180, 70, MINT, 1.6)
sh_b7 = kiko_r(lambda T, t, u: (moon(T, 1520 + 20*u, 380, 70), arrowh(T, 1620 + 20*u, 380, 1700 + 20*u, 380, GOLD, 8, 1.0)), 'KEEPS GOING?', GOLD, brow=0.9, sm=-0.1, look=(0.6, -0.4))

# ---------------------------------------------------------------- 7 eclipses
def sh_e1(T, t, t0):
    u = t - t0; c = T.c; space(T, t); k = ease(u/2.0)
    corona(T, 960, 500, 230, t, clamp((k - 0.9)/0.1)); sun(T, 960, 500, 230, t); disc(T, 960 - 500*(1 - k), 500, 232)
    pop(c, u, 'THE BIGGEST SURPRISE...', 960, 130, 96, GOLD, 0.2)
def sh_e2(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    sun(T, 1500, 540, 380*back((u - 0.2)/0.4, 1.2) + 1, t); moon(T, 300, 540, 30)
    pop(c, u, 'SUN: ~400x WIDER', 1400, 140, 90, GOLD, 0.4)
    if u > 2.0:
        T.stroke([(330, 640), (1100, 640)], lw=6, col='#ffffff'); pop(c, u, '...AND ~400x FARTHER', 700, 760, 72, SKYB, 2.0)
def sh_e3(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#3a8ae0', '#bfe4ff', 1080)
    T.shape([(-100, 860), (2100, 840), (2100, 1300), (-100, 1300)], '#7acf6a', lw=8)
    sun(T, 620, 400, 150, t); moon(T, 1300, 400, 150, glow=False)
    pop(c, u, 'THE SAME SIZE!', 960, 130, 110, GOLD, 0.6); pop(c, u, '=', 960, 400, 160, '#ffffff', 0.4)
sh_e4 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), grad(T, '#3a8ae0', '#bfe4ff', 1080)), 'CRAZY!', PINK, lambda T, t, u: (sun(T, 450, 450, 120, t), moon(T, 760, 450, 120, glow=False)), ty=800, tx=600, sm=0.9, brow=1.0, o=0.6, er=54)
def sh_e5(T, t, t0):
    u = t - t0; c = T.c; k = ease((u - 0.3)/2.4)
    cam(T, 960, 540, 1.0); grad(T, mixc('#3a8ae0', '#05061a', k), mixc('#bfe4ff', '#1a1240', k), 1080)
    if k > 0.6:
        for (x, y, r, p) in STARS[:40]: T.dot(x, y*0.8, r, '#dfe4ff')
    corona(T, 960, 420, 200, t, clamp((k - 0.85)/0.15)); sun(T, 960, 420, 200, t); disc(T, 960 - 460*(1 - k), 420, 202)
    T.shape([(-100, 860), (2100, 840), (2100, 1300), (-100, 1300)], mixc('#7acf6a', '#1a2a20', k), lw=8)
    pop(c, u, 'DAY TURNS INTO NIGHT', 960, 780, 84, GOLD, 2.4)
def sh_e6(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    for (x, y, r, p) in STARS[:40]: T.dot(x, y*0.8, r, '#dfe4ff')
    T.shape([(-100, 860), (2100, 840), (2100, 1300), (-100, 1300)], '#1a2a20', lw=8)
    corona(T, 1400, 330, 120, t); T.shape(ellipse_pts(1400, 330, 122, 122, 40), '#0b0b1a', lw=7)
    kiko_at(T, t, 700, 1100, 0.85, face=1, look=(0.8, -0.8), brow=1.0, sm=0.8, o=0.7, er=54)
    pop(c, u, 'DARK AT NOON!', 700, 160, 100, PINK, 0.3)
def sh_e7(T, t, t0):
    u = t - t0; c = T.c; space(T, t); r = 200 - 40*ease((u - 0.6)/2.6)
    corona(T, 960, 480, 200, t, clamp((r - 196)/4)); sun(T, 960, 480, 200, t); disc(T, 960, 480, r + 2)
    pop(c, u, 'FARTHER = SMALLER', 960, 130, 100, GOLD, 0.3)
    pop(c, u, '(EXAGGERATED)', 960, 820, 50, '#9aa0c8', 1.0)
def sh_e8(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    yrs = int(600*ease((u - 0.3)/2.2)); label(c, f'+{yrs} MILLION YEARS', 960, 300, 110, GOLD, 0, 1.0)
    sun(T, 960, 620, 150, t); disc(T, 960, 620, 152 - 22*ease((u - 0.3)/2.2))
    pop(c, u, 'TOO SMALL!', 1500, 820, 80, RED, 2.6)
def sh_e9(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    corona(T, 960, 480, 220, t, 1 - ease((u - 1.8)/0.8)); sun(T, 960, 480, 220, t); T.shape(ellipse_pts(960, 480, 222, 222, 48), '#0b0b1a', lw=8)
    pop(c, u, 'THE LAST TOTAL ECLIPSE', 960, 130, 100, GOLD, 0.3)
    stamp(c, u, 'EVER.', 1.8, 960, 820, 110, RED, -0.06)
sh_e10 = kiko_r(lambda T, t, u: (sun(T, 1520, 400, 90, t), disc(T, 1520, 400, 70)), 'NOOO!', RED, brow=1.0, sm=-0.9, o=0.9, er=56, look=(0.6, -0.4))
def sh_e11(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    sun(T, 960, 480, 230, t); disc(T, 960 - 380*(1 - ease((u - 0.2)/1.6)), 480, 190)
    pop(c, u, 'RING ECLIPSES ONLY', 960, 120, 100, GOLD, 1.6); pop(c, u, '"ANNULAR" = RING-SHAPED', 960, 830, 72, '#ffffff', 2.6)
sh_e12 = kclose(SPACE, 'LUCKY US!', GOLD, lambda T, t, u: (corona(T, 600, 480, 150, t), T.shape(ellipse_pts(600, 480, 152, 152, 40), '#0b0b1a', lw=7)), ty=820, tx=600, sm=1.0, brow=0.8, armF=((-200, -230), 10), armB=((200, -230), -10))

# ---------------------------------------------------------------- 8 fly away?
sh_f1 = kiko_r(lambda T, t, u: (moon(T, 1520 + 60*u, 380 - 10*u, 70, face=True, t=t)), 'BYE BYE, MOON?', SKYB, brow=1.0, sm=-0.5, o=0.6, look=(0.6, -0.5))
def sh_f2(T, t, t0):
    u = t - t0; c = T.c; space(T, t); earth(T, 600, 540, 200, t); moon(T, 1300, 540, 90, face=True, t=t)
    T.stroke([(800, 540), (1210, 540)], lw=8, col=GOLD, alpha=0.7)
    stamp(c, u, 'NOT LEAVING', 0.6, 960, 830, 100, MINT, -0.05)
def sh_f3(T, t, t0):
    u = t - t0; c = T.c; space(T, t); earth(T, 560, 540, 220, t, 0.25*(1 - ease((u - 0.8)/2.0))); moon(T, 1400, 540, 100)
    T.stroke([(780, 470), (1300, 520)], lw=4, col='#ffffff', alpha=0.4); T.stroke([(780, 610), (1300, 560)], lw=4, col='#ffffff', alpha=0.4)
    pop(c, u, '~50 BILLION YEARS', 960, 130, 100, GOLD, 0.3); pop(c, u, 'SAME SIDE, ALWAYS', 960, 840, 76, '#ffffff', 2.4)
def sh_f4(T, t, t0):
    u = t - t0; c = T.c; space(T, t); ex, ey = 760, 560; earth(T, ex, ey, 160, t)
    a = u*0.6; R = 470; mx, my = ex + R*math.cos(a), ey + R*0.55*math.sin(a)
    moon(T, mx, my, 80, face=True, t=t)
    T.stroke([(ex + R*math.cos(i*0.1), ey + R*0.55*math.sin(i*0.1)) for i in range(64)], lw=4, col=GOLD, alpha=0.4)
    pop(c, u, 'THE MOON ALWAYS FACES US', 960, 130, 88, GOLD, 0.3)
def sh_f5(T, t, t0):
    u = t - t0; c = T.c; space(T, t); earth(T, 560, 540, 220, 0.0); moon(T, 1400, 540, 110, face=True, t=t)
    for x in (480, 640): T.shape(ellipse_pts(x, 500, 26, 26, 14), '#ffffff', lw=4); T.dot(x + 10, 500, 11, INK)
    pop(c, u, 'STARING CONTEST...', 960, 130, 96, PINK, 0.3); pop(c, u, 'FOREVER', 960, 840, 80, '#ffffff', 1.4)
def sh_f6(T, t, t0):
    u = t - t0; c = T.c; space(T, t, '#1a0510', '#3a1020'); k = ease((u - 1.0)/2.4)
    sun(T, 960, 520, 160 + 260*k, t, mixc('#ffcf3a', '#ff5a3a', k), mixc('#ffa020', '#c02a20', k))
    pop(c, u, '~5 BILLION YEARS', 960, 120, 100, GOLD, 0.3); pop(c, u, 'RED GIANT', 960, 860, 100, ORNG, 2.4)
def sh_f7(T, t, t0):
    u = t - t0; c = T.c; cam(T, 960, 540, 1.0); grad(T, '#0a0a30', '#3a2a6a', 1080)
    for (x, y, r, p) in STARS[:60]: T.dot(x, y*0.7, r, '#dfe4ff')
    T.shape([(-100, 860), (2100, 840), (2100, 1300), (-100, 1300)], '#2a3a4a', lw=8)
    moon(T, 1450, 280, 110, face=True, t=t)
    kiko_at(T, t, 520, 1100, 0.85, face=1, look=(0.8, -0.8), sm=0.9, brow=0.5); nova_at(T, t, 1250, 1110, 0.8, face=1, look=(0.8, -0.8), sm=0.8)
    pop(c, u, 'STILL RIGHT THERE', 960, 120, 96, GOLD, 0.4)
sh_f8 = kclose(SPACE, 'NEVER REALLY LEAVING', MINT, lambda T, t, u: moon(T, 600, 480, 160, face=True, t=t), ty=800, tx=620, sm=1.0, brow=0.6)

# ---------------------------------------------------------------- 9 recap + poll
sh_r1 = card3('RECAP', [('3.8 cm A YEAR', GOLD, lambda T, a, x, y: (pingpong(T, x, y - 30, 80), label(T.c, '+1/YEAR', x, y + 140, 54, GOLD, 0, 1.0))),
                        ('MIRRORS + LASERS', LASER, lambda T, a, x, y: (panel(T, x, y + 60, 0.8, clamp(math.sin(a*3))), beam(T, x - 260, y - 260, x - 40, y + 20, 1.0, 4, 20))),
                        ('TIDES PUSH IT', SKYB, lambda T, a, x, y: (earth(T, x - 80, y, 120, a, 0.25, 0.4, 0.45), moon(T, x + 160, y - 60, 40)))], 0.9, DARK)
sh_r2 = card3('RECAP', [('DINO DAY: 23.5 h', MINT, lambda T, a, x, y: clock(T, T.c, x, y, 160, 23.5/24)),
                        ('18-HOUR DAYS', PINK, lambda T, a, x, y: clock(T, T.c, x, y, 160, 0.75, None, PINK)),
                        ('LONGER IN FUTURE', SKYB, lambda T, a, x, y: clock(T, T.c, x, y, 160, (a*0.2) % 1.0, None, SKYB))], 0.9, DARK)
def sh_r3(T, t, t0):
    u = t - t0; c = T.c; space(T, t)
    corona(T, 960, 480, 230, t); sun(T, 960, 480, 230, t); disc(T, 960, 480, 233)
    pop(c, u, '~600 MILLION YEARS: THE LAST TOTAL ECLIPSE', 960, 130, 64, GOLD, 0.3)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#1f4a2a'); T.flat(rect(960, -100, 1100, 1300), '#0a1450')
    dino(T, 420, 620, 0.55, t); clock(T, c, 760, 420, 110, 23.5/24, None, MINT)
    moon(T, 1440, 470, 70); clock(T, c, 1650, 650, 110, (u*0.2) % 1.0, None, SKYB)
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 170, 'A: DINOSAUR EARTH', '#2a8a4a', k1); poll_chip(c, 1440, 170, 'B: FUTURE EARTH', '#2a4ac0', k2)
def sh_poll(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 2.0)/0.3, 1.6), back((u - 3.6)/0.3, 1.6)); tit(T.c, u, 'WHICH EARTH?', 860, 96, GOLD, 0.6)
sh_pick = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#0a1450')), 'B! LONGER WEEKENDS!', SKYB,
                 lambda T, t, u: clock(T, T.c, 560, 480, 180, (u*0.3) % 1.0, None, SKYB), sm=1.0, brow=0.9, ty=820, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_out(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 860, 88, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6  q1 q2 q3 q4 q5 q6 q7  m1 m2 m3 m4 m5 m6 m7 m8 m9 m10  t1 t2 t3 t4 t5 t6 t7 t8 t9  '
              'd1 d2 d3 d4 d5 d6 d7 d8  b1 b2 b3 b4 b5 b6 b7  e1 e2 e3 e4 e5 e6 e7 e8 e9 e10 e11 e12  f1 f2 f3 f4 f5 f6 f7 f8  '
              'r1 r2 r3 poll pick out').split()
NOPUNCH = {'o1', 'o4', 'o5', 'q4', 'q6', 'm2', 'm4', 'm5', 'm8', 'm9', 't3', 't4', 't7', 't8', 'd3', 'd5', 'd6', 'd7', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6',
           'e1', 'e2', 'e5', 'e7', 'e8', 'e9', 'e11', 'f3', 'f4', 'f6', 'r1', 'r2', 'poll', 'out'}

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
        for (nm, d, s_, g) in (('q1', 0.3, 'chime', 0.25), ('q4', 3.0, 'chime4', 0.25), ('m6', 0.4, 'whistle_up', 0.25), ('m9', 2.6, 'chime', 0.25),
                               ('m5', 0.5, 'boing', 0.3), ('t5', 0.3, 'boing', 0.3), ('t8', 1.6, 'fwump', 0.3), ('d1', 2.6, 'fwump', 0.3),
                               ('d6', 0.8, 'squeak', 0.25), ('b3', 1.0, 'chime4', 0.25), ('e1', 2.0, 'fwump', 0.3), ('e9', 1.8, 'fwump', 0.4),
                               ('e5', 2.6, 'chime4', 0.25), ('f2', 0.6, 'fwump', 0.3), ('o4', 3.4, 'fwump', 0.3), ('e11', 1.8, 'chime', 0.25)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'd1': DROPS.append((t0 - 0.3, t0 + 0.5))
        if n == 'e1': DROPS.append((t0 - 0.2, t0 + 0.6))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1300, 420, '#2a2a8a', '#040418')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    earth(T, 1060, 640, 230, 0.0)
    moon(T, 1640, 330, 150, face=True, t=0.5)
    for i in range(4): T.stroke([(1440 - i*50, 280 + i*34), (1380 - i*50, 280 + i*34)], lw=10, col='#fff6d8', alpha=0.7)
    arrow(c, 1560, 560, 1820, 520, '#ffd43b') if False else None
    kiko_at(T, 3.0, 1330, 1320, 0.9, face=1, er=54, brow=1.0, sm=-0.8, o=0.8, look=(0.8, -0.6), blink=False, armF=((180, -300), 10), armB=((120, -280), -10))
    emoji_burst(c, 1780, 640, 90, '?!')
    big_text(c, "THE MOON", 430, 250, 170, col='#ffffff', max_w=800); big_text(c, 'IS DRIFTING', 430, 480, 160, col='#ffd43b', max_w=820)
    big_text(c, '+3.8 cm / YEAR', 430, 760, 120, col='#7fe8ff', max_w=820)
