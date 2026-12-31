# SPINE: Kiko's '21-day New Year plan' meets the real experiment (66 days on average, 18 to 254), so Nova follows a habit
# from the myth's origin -> the automaticity curve -> autopilot (43%) -> the rat brain that brackets a routine -> the fresh
# start effect -> start-goals beat stop-goals, and ends on the biggest wow: the brain keeps a saved copy of old habits, so
# the trick is to change the cue and make an if-then plan.
"""LONG22 - How Long Does It Take to Form a Habit? (21-Day MYTH) (16:9 DEEP DIVE, search-first title).
Why this topic (2026-12-31, New Year's Eve): 'how long does it take to form a habit' is a classic search question that peaks
at New Year (fresh start effect), US viewers lead our audience (46K of ~50K 28-day views), and it opens a new family for longs
(psychology / everyday brain) after chemistry (fireworks), space (Moon) and food (pepper). Never covered on the channel.
Low competition for a cartoon science deep dive (results are mostly self-help talking heads and blogs).
Research gate: curiosity 4, relatable 5, visual 4, certainty 4, freshness 3 = 20/25.
Facts and sources (2+ each):
- Average 66 days to reach automaticity, range 18 to 254 days (UCL News 2009-08-04 'How long does it take to form a habit?';
  Univ. of Surrey 2026 interview with Dr Pippa Lally 'the range was 18 to 254 days'; Scientific American 'How long does it
  really take to form a habit?').
- Habits tried included eating a piece of fruit with lunch, drinking a bottle of water with lunch, running for 15 minutes
  before dinner (Scientific American; UCL/Lally study as reported by Live Science). People rated daily how automatic it felt
  (UCL; Lally et al. 2010, Eur. J. Soc. Psychol.).
- Missing one opportunity did not significantly affect habit formation; very inconsistent people did not succeed (UCL News
  2009; Lally et al. 2010 paper).
- 21-day myth: 1960 self-help book Psycho-Cybernetics by plastic surgeon Maxwell Maltz, who observed patients needed about /
  a minimum of 21 days to get used to their new look; no formal experiment (Scientific American; Live Science). Named only in
  the description; nobody is drawn.
- ~43% of everyday actions are done repeatedly almost every day in the same context, often while thinking of something else
  (Wendy Wood, NPR 2019-12-11; APA Monitor Nov 2020, citing JPSP 2002). Habits are cue-context associations; changing cues
  (e.g. a different route to work) can break them (APA Monitor 2020; NPR 2019).
- MIT (Graybiel lab): rats in a T-maze; once the run became a habit, striatum neurons fired at the beginning and the end and
  went quiet in the middle (MIT News 2005-10-19, Nature; MIT McGovern 2018-02-08 'task-bracketing', Current Biology).
- When the reward was removed the pattern faded; when it returned, the old beginning/end pattern 'appeared again' - 'the
  brain retains a memory of the habit context' (MIT News 2005, Barnes et al., Nature). Cues trigger habits (APA; NPR).
- Fresh start effect (Dai, Milkman, Riis 2014, Management Science): searches for 'diet' highest at the start of a week, month
  and year; university gym visits rose at the start of a new week, month, semester and after birthdays (Wharton Knowledge
  2014; Scientific American 'Is it the right time for a fresh start?'; Mondays also peak).
- Oscarsson et al. 2020, PLOS ONE: 1,066 participants (Sweden); most popular: physical health 33%, weight loss 20%, eating
  habits 13%; after one year 55% considered themselves successful; approach goals 58.9% vs avoidance goals 47.1% (PMC7725288;
  Stockholm University 2022).
- If-then / when-where plans: a clear plan of when and where makes you more likely to do it than a vague intention (Univ. of
  Surrey, Lally 2026; Oscarsson 2020 describes implementation intentions as where, when and how).
Dropped (unverified or one source): number of study participants, 2024 review figures, '+82% diet searches', '+33% gym',
Gollwitzer meta-analysis numbers, 'water easier than 50 sit-ups'.
Health: general facts only, no medical advice. Original cast only; no real people drawn; no logos or brands."""
def N(t, ch, cap=None, gap=0.3):
    d = {"who": "NOVA", "text": t, "gap": gap, "ch": ch}
    if cap: d["cap"] = cap
    return d
def K(t, ch, cap=None, gap=0.3):
    d = N(t, ch, cap, gap); d["who"] = "KIKO"; return d
LINES = [
 # 1 cold open (o1-o6)
 N("Everyone says it takes twenty one days to build a new habit. Scientists tested it. The real average was sixty six days.", 1,
   "Everyone says 21 DAYS to build a habit. Scientists TESTED it: the real average was 66 DAYS."),
 K("Sixty six?! My New Year's plan only had twenty one days!", 1, "66?! My New Year's plan only had 21 DAYS!"),
 N("And for some people, it took more than eight months.", 1, "And for some people, it took more than 8 MONTHS."),
 N("By the end, you'll know where the twenty one day myth came from, what your brain does when a habit forms, and why it never really forgets one.", 1,
   "By the end: where the 21-DAY MYTH came from, what your BRAIN does, and why it never really FORGETS a habit."),
 N("Plus the simple trick that makes a new habit stick.", 1, "Plus the SIMPLE TRICK that makes a new habit STICK."),
 K("Perfect timing. It's New Year! Let's go!", 1, "Perfect timing. It's NEW YEAR! Let's GO!", gap=0.8),
 # 2 quick answer (q1-q7)
 N("Quick answer first. In a famous study from University College London, people picked one healthy habit to do every day.", 2,
   "Quick answer: in a famous study from UNIVERSITY COLLEGE LONDON, people picked ONE healthy habit to do EVERY DAY."),
 N("Like drinking a bottle of water with lunch, eating a piece of fruit, or going for a fifteen minute run.", 2,
   "Like a bottle of WATER with lunch, a piece of FRUIT, or a 15-MINUTE RUN."),
 N("Every day, they rated how automatic it felt. How much they did it without even thinking.", 2,
   "Every day, they rated how AUTOMATIC it felt: doing it WITHOUT THINKING."),
 N("On average, it took sixty six days for the habit to become about as automatic as it would ever get.", 2,
   "On average: 66 DAYS until the habit was about as AUTOMATIC as it would get."),
 N("But the range was huge. The fastest took just eighteen days. The slowest took two hundred and fifty four.", 2,
   "But the range was HUGE. Fastest: 18 DAYS. Slowest: 254 DAYS."),
 K("Two hundred fifty four days? For one habit?!", 2, "254 DAYS? For ONE habit?!"),
 K("So twenty one days is just a nice round guess?", 2, "So 21 days is just a nice ROUND GUESS?", gap=0.8),
 # 3 the myth (m1-m7)
 N("Pretty much. The idea seems to come from a self-help book from nineteen sixty.", 3, "Pretty much. The idea seems to come from a SELF-HELP BOOK from 1960."),
 N("Its author was a plastic surgeon. He noticed his patients needed about twenty one days to get used to their new look.", 3,
   "Its author was a PLASTIC SURGEON. His patients needed about 21 DAYS to get used to their NEW LOOK."),
 N("That was about getting used to a change. Not about building a habit. And no experiment tested it.", 3,
   "That was about getting USED to a change. Not BUILDING a habit. And NO EXPERIMENT tested it."),
 K("So a guess about mirrors became a rule for the whole world?", 3, "So a guess about MIRRORS became a rule for the WHOLE WORLD?"),
 N("Exactly. People repeated it, and repeated it, until it sounded like science.", 3, "People REPEATED it, and REPEATED it, until it SOUNDED like science."),
 N("Which is funny, because that's how habits work too. Repeat something enough, and it sticks.", 3,
   "Funny, because that's how HABITS work too. REPEAT something enough, and it STICKS."),
 K("Okay, I'm hooked. So what is a habit, really?", 3, "Okay, I'm HOOKED. So what IS a habit, really?", gap=0.8),
 # 4 autopilot (a1-a8)
 N("A habit is something you do automatically, because of a cue. A place, a time, or something you just did.", 4,
   "A HABIT is something you do AUTOMATICALLY, because of a CUE: a PLACE, a TIME, or something you JUST DID."),
 N("Like brushing your teeth right after breakfast. You don't decide. You just do it.", 4, "Like BRUSHING your teeth after BREAKFAST. You don't DECIDE. You just DO it."),
 N("And here's a big number. Researchers found that about forty three percent of everyday actions work this way.", 4,
   "Big number: about 43% of EVERYDAY ACTIONS work this way."),
 N("Repeated almost every day, in the same place, often while you're thinking about something else.", 4,
   "Repeated almost EVERY DAY, in the SAME PLACE, often while you think about something ELSE."),
 K("Forty three percent? So almost half my day is on autopilot!", 4, "43%? Almost HALF my day is on AUTOPILOT!"),
 N("Pretty much. And that's a good thing. It frees up your attention for new problems.", 4, "And that's GOOD: it frees up your ATTENTION for NEW problems."),
 N("That's why the first days of a new habit feel hard. You still have to remember and decide, every single time.", 4,
   "That's why the FIRST DAYS feel HARD: you still have to REMEMBER and DECIDE, every time."),
 K("Like climbing a hill every morning!", 4, "Like climbing a HILL every MORNING!", gap=0.8),
 # 5 the curve (d1-d7)
 N("Look at the shape of the curve from the study. The first weeks bring the biggest jumps.", 5,
   "Look at the CURVE from the study: the FIRST WEEKS bring the BIGGEST jumps."),
 N("Then it slowly flattens out, like a path through tall grass that gets easier to walk every day.", 5,
   "Then it FLATTENS out, like a path through TALL GRASS that gets EASIER every day."),
 N("And here's some good news. In the study, missing one day did not ruin the habit.", 5,
   "GOOD NEWS: in the study, MISSING ONE DAY did NOT ruin the habit."),
 K("Phew! So one lazy Sunday is okay?", 5, "PHEW! So one LAZY SUNDAY is okay?"),
 N("One day, yes. But people who were very inconsistent, skipping again and again, did not build the habit.", 5,
   "One day, YES. But people who skipped AGAIN and AGAIN did NOT build the habit."),
 N("And every person, and every habit, is different. That's why the range was so big.", 5,
   "And every PERSON and every HABIT is different. That's why the range was so BIG."),
 K("So the real rule is: keep going, even when it's slow.", 5, "The REAL rule: KEEP GOING, even when it's SLOW.", gap=0.8),
 # 6 the brain - mid re-hook (b1-b9)
 N("But the weirdest part is still coming. What happens inside your brain.", 6, "But the WEIRDEST part is still coming: what happens inside your BRAIN."),
 N("Scientists at M I T trained rats to run through a T-shaped maze to find a treat.", 6, "Scientists at MIT trained RATS to run a T-SHAPED MAZE to find a TREAT."),
 N("While the rats were learning, their brain cells were busy all the way through the run.", 6, "While LEARNING, their brain cells were BUSY all the way through."),
 N("But once the run became a habit, something strange happened.", 6, "But once the run became a HABIT, something STRANGE happened."),
 N("The brain cells fired at the beginning, went quiet in the middle, and fired again at the end.", 6,
   "The cells FIRED at the BEGINNING, went QUIET in the middle, and FIRED again at the END."),
 K("So the brain just says: start! And then: done!", 6, "So the brain just says: START! ... DONE!"),
 N("Exactly. Scientists call it task bracketing. The whole routine gets packed into one chunk.", 6,
   "Scientists call it TASK BRACKETING: the whole routine gets PACKED into ONE CHUNK."),
 N("It's a bit like tying your shoes. You start, and your hands just finish the job.", 6, "Like TYING YOUR SHOES: you START, and your hands just FINISH."),
 K("My hands have their own autopilot!", 6, "My hands have their own AUTOPILOT!", gap=0.8),
 # 7 fresh start (f1-f7)
 K("But why does everyone start new habits on January first?", 7, "But WHY does everyone start on JANUARY 1st?"),
 N("Scientists call it the fresh start effect.", 7, "Scientists call it the FRESH START EFFECT."),
 N("Researchers found that searches for the word diet are highest at the start of a week, a month, and a year.", 7,
   "Searches for 'DIET' are HIGHEST at the start of a WEEK, a MONTH and a YEAR."),
 N("And at a university gym, visits went up at the start of a new week, a new month, a new semester, and after birthdays.", 7,
   "At a university GYM, visits went UP after a new WEEK, MONTH, SEMESTER, and after BIRTHDAYS."),
 N("A new date feels like a clean page. Like the old you is in the past.", 7, "A new date feels like a CLEAN PAGE. The old you is in the PAST."),
 K("New year, new Kiko!", 7, "NEW YEAR, NEW KIKO!"),
 N("It really can help you start. But does it help you keep going?", 7, "It helps you START. But does it help you KEEP GOING?", gap=0.8),
 # 8 do resolutions work (r1-r7)
 N("A big study in Sweden followed more than a thousand people with New Year's resolutions, for a whole year.", 8,
   "A big study in SWEDEN followed more than 1,000 PEOPLE with New Year's resolutions, for a WHOLE YEAR."),
 N("The most popular goals were about health, losing weight, and eating better.", 8, "Most popular goals: HEALTH, LOSING WEIGHT, and EATING BETTER."),
 N("After one year, fifty five percent said they had been successful.", 8, "After ONE YEAR: 55% said they had been SUCCESSFUL."),
 K("More than half! That's better than I thought!", 8, "More than HALF! Better than I THOUGHT!"),
 N("And the way they wrote the goal really mattered.", 8, "And the WAY they wrote the goal really MATTERED."),
 N("Goals to start doing something, like eat more fruit, worked better than goals to stop doing something, like stop eating sweets.", 8,
   "START goals ('eat more FRUIT') beat STOP goals ('stop eating SWEETS')."),
 N("About fifty nine percent of start goals succeeded, compared with about forty seven percent of stop goals.", 8,
   "About 59% of START goals succeeded, vs about 47% of STOP goals.", gap=0.8),
 # 9 biggest wow (x1-x11)
 N("Now, remember how your brain never really forgets a habit? Here's the proof.", 9, "Remember: your brain never really FORGETS a habit? Here's the PROOF."),
 N("Back to the rats. The scientists took the treat away, so the habit slowly faded.", 9, "Back to the RATS. The scientists took the TREAT away, so the habit FADED."),
 N("The start and end pattern in the brain faded too. It looked like the habit was gone.", 9, "The START and END pattern FADED too. The habit looked GONE."),
 N("But when the treat came back, the old pattern came right back with it.", 9, "But when the TREAT came back, the OLD PATTERN came right BACK."),
 K("Whoa. So my brain keeps a saved copy of my old habits?", 9, "WHOA. My brain keeps a SAVED COPY of my old habits?"),
 N("Kind of. The scientist said the brain seems to keep a memory of the habit, ready for the right cues.", 9,
   "The brain seems to keep a MEMORY of the habit, ready for the right CUES."),
 N("That's why old habits come back so easily. And it gives us the trick.", 9, "That's why OLD habits come back so EASILY. And it gives us the TRICK."),
 N("To change a habit, change the cue. Like taking a different route, or moving the thing that starts it.", 9,
   "To CHANGE a habit, change the CUE: a DIFFERENT ROUTE, or MOVE the thing that starts it."),
 N("And to build a new one, make an if-then plan. If it's lunch, then I drink a glass of water.", 9,
   "To BUILD one, make an IF-THEN PLAN: IF it's LUNCH, THEN I drink WATER."),
 N("A clear plan of when and where makes you more likely to do it than a vague wish.", 9, "A clear plan of WHEN and WHERE beats a VAGUE WISH."),
 K("If I wake up, then I do one push-up. Done!", 9, "IF I wake up, THEN one PUSH-UP. DONE!", gap=0.8),
 # 10 recap + poll (e1-e6)
 N("Recap. Twenty one days is a myth. In the study, the average was sixty six days, from eighteen to two hundred fifty four.", 10,
   "RECAP: 21 days is a MYTH. Average: 66 DAYS, from 18 to 254."),
 N("About forty three percent of what you do each day is habit, and missing one day is okay.", 10, "About 43% of your day is HABIT. Missing ONE day is OKAY."),
 N("Your brain packs a habit into a start and an end, and it keeps a saved copy, ready for the right cue.", 10,
   "Your brain packs a habit into a START and an END, and keeps a SAVED COPY."),
 N("Your turn. Which trick will you try this year? A, an if-then plan? Or B, a start-doing goal?", 10,
   "Your turn: which trick will you try? A: an IF-THEN PLAN? B: a START-DOING goal?"),
 K("A! If it's lunch, then water!", 10, "A! IF it's LUNCH, THEN WATER!"),
 N("Tell us in the comments. A new parallel world, every day.", 10, "Tell us in the comments! A new parallel world, every day.", gap=1.8),
]
CHAPTERS = {1: '21 days? Scientists tested it', 2: 'The quick answer: 66 days', 3: 'Where the 21-day myth came from', 4: 'Almost HALF your day is autopilot',
            5: 'The habit curve (and missing a day)', 6: 'What your brain does', 7: 'Why we start on January 1st', 8: 'Do New Year resolutions work?',
            9: 'Your brain keeps a SAVED COPY', 10: 'Recap + your pick'}
META = dict(id='long22_form_a_habit', title="How Long Does It Take to Form a Habit? (21-Day MYTH) \U0001F300",
    description=("How long does it take to form a habit? Not 21 days. In a famous University College London study, it took 66 days on "
                 "average for a new daily habit to become automatic, with a range from 18 to 254 days. Nova and Kiko find out where "
                 "the 21-day myth came from, what your brain does when a habit forms, why we start on January 1st, whether New Year's "
                 "resolutions work, and why your brain keeps a saved copy of old habits.\n"
                 "In the UCL study (Lally and colleagues), people picked one daily habit, like water or fruit with lunch or a 15-minute "
                 "run, and rated every day how automatic it felt; missing one day did not ruin the habit, but skipping a lot did. The "
                 "21-day idea seems to come from the 1960 self-help book Psycho-Cybernetics by plastic surgeon Maxwell Maltz, about "
                 "patients getting used to a new look, and was never tested. About 43% of everyday actions are habits done in the same "
                 "context (Wendy Wood). MIT rats in a T-maze: once the run was a habit, brain cells fired at the start and end and went "
                 "quiet in the middle ('task bracketing'); when the treat came back after the habit faded, the old pattern came back. "
                 "The fresh start effect: 'diet' searches and gym visits rise at new weeks, months, years and birthdays. A Swedish "
                 "study of 1,066 people: 55% said they succeeded after a year; 'start' goals ~59% vs 'stop' goals ~47%. Tips: change "
                 "the cue to break a habit, and make an if-then plan (when and where) to build one. General information, not medical "
                 "advice.\n\n"
                 "{CHAPTERS}\n\n"
                 "Sources: UCL News (2009, 'How long does it take to form a habit?'); University of Surrey (2026, Dr Pippa Lally); "
                 "Scientific American ('How long does it really take to form a habit?'; 'Is it the right time for a fresh start?'); "
                 "Live Science; NPR (2019, Wendy Wood); APA Monitor (2020); MIT News (2005, Graybiel lab, Nature); MIT McGovern "
                 "Institute (2018); Wharton Knowledge (2014, Dai, Milkman & Riis); Oscarsson et al., PLOS ONE (2020); Stockholm "
                 "University (2022).\n\n"
                 "#habits #newyear #science #psychology #swirlverse"),
    tags=['how long does it take to form a habit', '21 day habit myth', '66 days habit', 'how to build a habit', 'habit formation',
          'new year resolutions science', 'do new years resolutions work', 'fresh start effect', 'how habits work in the brain',
          'how to break a bad habit', 'psychology explained', 'brain science', 'science for kids', 'swirlverse'])
THINK = (6, 7)

# ===== SHOTS =====
from longkit import *
_label0 = label
def label(c, txt, x, y, size, *a, **k):
    if 900 < y < 1080: y = 895
    return _label0(c, txt, x, y, size, *a, **k)
import random

GOLD = '#ffd43b'; PINK = '#ff4fa3'; MINT = '#7dff9a'; SKYB = '#4fd8ff'; LILAC = '#c9a7ff'; RED = '#ff2d55'; ORNG = '#ff8a3d'
INK = '#1b1422'; GRASS = '#5cc35a'; GRASSD = '#3a9a40'; DIRT = '#d9a86a'
SFX = []
DROPS = []

def tit(c, u, s, y=150, size=104, col=GOLD, d=0.3, rot_=-0.025, x=W/2): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def pop(c, u, s, x, y, size, col, d, rot_=-0.02): label(c, s, x, y, size, col, rot_, back((u - d)/0.3, 1.6))
def board_bg(col, gridc):
    return lambda T, t: (cam(T, 960, 540, 1.0), board(T, t, col, gridc))
BLUE = board_bg('#1f2450', '#2c3366'); PURP = board_bg('#3a1f5a', '#4c2e72'); TEAL = board_bg('#14403f', '#1f5554'); WARM = board_bg('#5a2a1f', '#6e3a2c')
DARK = board_bg('#121228', '#1c1c3a')
def ROOM(T, t): cam(T, 960, 540, 1.0); room(T, t)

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
def card3(title, items, step=1.2, bgf=None, tcol=GOLD, ty=140):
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
        tit(c, u, title, ty, 96 if len(title) < 24 else 76, tcol, 0.1)
    return f
def sc(bgf, draw, title=None, tcol=GOLD, ty=140, tsize=None, nova=None):
    """board scene: draw(T, c, t, u); optional small Nova presenter at bottom-left (nova=dict)"""
    def f(T, t, t0):
        u = t - t0; bgf(T, t); draw(T, T.c, t, u)
        if nova is not None:
            cam(T, 960, 540, 1.0); nova_at(T, t, nova.get('x', 210), 1150, 0.58, **{k: v for k, v in nova.items() if k != 'x'})
        if title: tit(T.c, u, title, ty, tsize or (100 if len(title) < 20 else 80 if len(title) < 28 else 64), tcol, 0.2)
    return f

# ---------------------------------------------------------------- props
def calendar(T, c, x, y, cols, rows, cell, n_on=0, miss=(), hot=None, col=MINT, num=True, cross=None, t=0.0):
    """grid of days; first n_on cells ticked, cells in miss shown empty-red; hot cell pulses"""
    T.shape(rect(x - 14, y - 70, cols*cell + 28, rows*cell + 84), '#ffffff', lw=8)
    T.flat(rect(x - 14, y - 70, cols*cell + 28, 56), '#ff4f6a')
    for i in range(cols*rows):
        cx = x + (i % cols)*cell; cy = y + (i//cols)*cell
        fill = '#f1ecff'
        if i < n_on: fill = '#ffd6dd' if i in miss else '#d8ffd8'
        T.shape(rect(cx + 3, cy + 3, cell - 6, cell - 6), fill, lw=3, amp=0.6)
        if i < n_on and i not in miss:
            T.stroke([(cx + cell*0.22, cy + cell*0.52), (cx + cell*0.42, cy + cell*0.72), (cx + cell*0.78, cy + cell*0.28)], lw=max(3, cell*0.1), col='#2a9a40')
        if i < n_on and i in miss:
            T.stroke([(cx + cell*0.25, cy + cell*0.25), (cx + cell*0.75, cy + cell*0.75)], lw=max(3, cell*0.08), col='#e0203a')
            T.stroke([(cx + cell*0.75, cy + cell*0.25), (cx + cell*0.25, cy + cell*0.75)], lw=max(3, cell*0.08), col='#e0203a')
        if hot is not None and i == hot:
            T.stroke(rect(cx, cy, cell, cell) + [(cx, cy)], lw=8, col=GOLD, alpha=0.6 + 0.4*math.sin(t*8))
        if num and cell >= 60 and not (i < n_on):
            label(c, str(i + 1), cx + cell/2, cy + cell/2, cell*0.38, '#8a7ab0', 0, 1.0, FONT, 0)
def curve_pts(x0, y0, w, h, dmax, upto, gaps=()):
    pts = []; a = 0.0; d_prev = 0
    for d in range(0, int(upto) + 1):
        if d > 0:
            a = a + (1 - a)*(0.0 if d in gaps else 0.045)
        pts.append((x0 + w*d/dmax, y0 - h*a))
    return pts
def curve(T, c, u, x0=260, y0=860, w=1400, h=560, dmax=120, upto=120, d=0.3, dur=2.5, gaps=(), col=MINT, mark=None, axis=True, inconsistent=False):
    if axis:
        T.stroke([(x0, y0 - h - 40), (x0, y0), (x0 + w + 30, y0)], lw=8, col='#ffffff')
        label(c, 'DAYS', x0 + w - 40, y0 + 50, 46, '#ffffff', 0, 1.0); label(c, 'AUTOMATIC', x0 + 10, y0 - h - 80, 46, '#ffffff', 0, 1.0)
    k = ease((u - d)/dur); n = max(1, int(upto*k))
    if inconsistent:
        pts = []; a = 0.0
        for dd in range(0, n + 1):
            if dd > 0: a = a + (1 - a)*(0.045 if dd % 3 == 0 else 0.0) - a*(0.01 if dd % 3 else 0)
            pts.append((x0 + w*dd/dmax, y0 - h*a))
    else:
        pts = curve_pts(x0, y0, w, h, dmax, n, gaps)
    if len(pts) > 1: T.stroke(pts, lw=14, col=col)
    T.dot(pts[-1][0], pts[-1][1], 16, GOLD)
    if mark and k > 0.95:
        mx = x0 + w*mark/dmax; T.stroke([(mx, y0), (mx, y0 - h - 10)], lw=6, col=GOLD, alpha=0.8)
        label(c, f'DAY {mark}', mx, y0 - h - 40, 60, GOLD, 0, back((u - d - dur)/0.3, 1.5))
def bottle(T, x, y, s=1.0):
    T.shape(rect(x - 40*s, y - 160*s, 80*s, 160*s), '#9fe0ff', lw=6, alpha=0.9); T.shape(rect(x - 22*s, y - 200*s, 44*s, 44*s), '#4fa8ff', lw=6)
    T.flat(rect(x - 34*s, y - 90*s, 68*s, 40*s), '#ffffff', 0.7)
def apple(T, x, y, s=1.0):
    T.shape(ellipse_pts(x, y, 80*s, 72*s, 30), '#ff4a4a', shadow='#d02a2a', lw=6); T.stroke([(x, y - 70*s), (x + 8*s, y - 110*s)], lw=9*s, col='#6a4020')
    T.shape(ellipse_pts(x + 34*s, y - 98*s, 28*s, 13*s, 14), GRASS, lw=4)
def shoe(T, x, y, s=1.0, lace=1.0):
    T.shape([(x - 120*s, y), (x - 120*s, y - 70*s), (x - 40*s, y - 90*s), (x + 30*s, y - 40*s), (x + 120*s, y - 30*s), (x + 130*s, y)], '#4fd8ff', shadow='#2aa8d8', lw=7)
    T.flat(rect(x - 125*s, y - 8*s, 260*s, 18*s), '#ffffff')
    for i in range(3):
        if lace > i/3: T.stroke([(x - 60*s + i*25*s, y - 75*s + i*12*s), (x - 20*s + i*25*s, y - 85*s + i*12*s)], lw=6*s, col='#ffffff')
    if lace >= 0.99: T.stroke([(x - 10*s, y - 70*s), (x + 10*s, y - 120*s), (x + 40*s, y - 80*s)], lw=6*s, col='#ffffff')
def toothbrush(T, x, y, s=1.0, ang=-0.4):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(a, b): return (x + a*ca - b*sa, y + a*sa + b*ca)
    T.shape([P(-150*s, -12*s), P(110*s, -12*s), P(110*s, 12*s), P(-150*s, 12*s)], '#ff8ad0', lw=6)
    T.shape([P(60*s, -45*s), P(110*s, -45*s), P(110*s, -12*s), P(60*s, -12*s)], '#ffffff', lw=5)
def clock(T, c, x, y, r, t=0.0, hh=8.0):
    T.shape(ellipse_pts(x, y, r, r, 36), '#ffffff', lw=8)
    for i in range(12): a = i*math.pi/6; T.dot(x + r*0.8*math.cos(a), y + r*0.8*math.sin(a), r*0.05, INK)
    a1 = (hh % 12)/12*2*math.pi - math.pi/2; a2 = t*1.5
    T.stroke([(x, y), (x + r*0.5*math.cos(a1), y + r*0.5*math.sin(a1))], lw=r*0.09, col=INK)
    T.stroke([(x, y), (x + r*0.75*math.cos(a2), y + r*0.75*math.sin(a2))], lw=r*0.06, col=RED)
def book(T, c, x, y, s=1.0, txt='1960'):
    T.shape(rect(x - 150*s, y - 200*s, 300*s, 400*s), '#3a8fd8', shadow='#2a6ab0', lw=8)
    T.flat(rect(x - 150*s, y - 200*s, 30*s, 400*s), '#1e4f8a')
    T.shape(ellipse_pts(x + 10*s, y - 40*s, 80*s, 80*s, 24), '#ffd43b', lw=5)
    label(c, txt, x + 10*s, y + 120*s, 70*s, '#ffffff', 0, 1.0)
def mirror(T, x, y, s=1.0, t=0.0, smile=0.6):
    T.shape(ellipse_pts(x, y, 190*s, 250*s, 36), '#c9a26a', lw=8); T.shape(ellipse_pts(x, y, 160*s, 220*s, 36), '#bfe8ff', lw=6)
    T.flat(ellipse_pts(x - 60*s, y - 90*s, 30*s, 60*s, 16), '#ffffff', 0.6)
    T.shape(ellipse_pts(x, y + 10*s, 85*s, 100*s, 28), '#ffd2b0', lw=6)
    for dx in (-30, 30): T.dot(x + dx*s, y - 10*s, 9*s, INK)
    T.stroke([(x - 30*s, y + 40*s), (x, y + 40*s + 22*smile*s), (x + 30*s, y + 40*s)], lw=6*s, col=INK)
    T.shape(rect(x + 20*s, y - 60*s, 50*s, 16*s), '#ffffff', lw=3)
def bubble(T, c, x, y, txt, size=56, col='#ffffff', k=1.0):
    if k <= 0.02: return
    w = len(txt)*size*0.55 + 60; h = size*1.8
    T.shape(rect(x - w*k/2, y - h*k/2, w*k, h*k), col, lw=6); T.shape([(x - 20*k, y + h*k/2 - 4), (x + 10*k, y + h*k/2 - 4), (x - 30*k, y + h*k/2 + 40*k)], col, lw=5)
    label(c, txt, x, y, size*k, '#2a5ab0', 0, 1.0)
def grass_path(T, c, t, wear=0.0, walker=None):
    cam(T, 960, 540, 1.0)
    for i in range(8): T.flat(rect(-100, i*70 - 10, 2200, 80), mixc('#7fd8ff', '#d8f4ff', i/7))
    T.flat(rect(-100, 520, 2200, 700), GRASS)
    # path: a curved band from bottom-left to the horizon
    pts_c = [(300 + 1300*v**1.3, 1100 - 560*v) for v in [i/30 for i in range(31)]]
    wd = lambda v: (110 - 90*v)
    left = [(px - wd(i/30)*(0.3 + 0.7*wear), py) for i, (px, py) in enumerate(pts_c)]; right = [(px + wd(i/30)*(0.3 + 0.7*wear), py) for i, (px, py) in enumerate(pts_c)]
    if wear > 0.02: T.flat(left + right[::-1], mixc(GRASS, DIRT, min(1, wear*1.2)), 1.0)
    rnd = random.Random(7)
    for i in range(170):
        gx = rnd.uniform(-50, 1970); gy = rnd.uniform(560, 1080); sz = 0.4 + 0.9*(gy - 520)/560
        v = clamp((1100 - gy)/560); px = 300 + 1300*v**1.3
        near = abs(gx - px) < wd(v)*(0.3 + 0.7*wear)
        hgt = (60 if not near else 60*(1 - wear))*sz
        if hgt < 6: continue
        sw = 6*math.sin(t*2 + i)
        T.stroke([(gx, gy), (gx + sw - 8*sz, gy - hgt)], lw=6*sz, col=GRASSD); T.stroke([(gx + 10*sz, gy), (gx + 12*sz + sw, gy - hgt*0.85)], lw=6*sz, col=GRASSD)
    if walker is not None:
        v = walker % 1.0; px, py = 300 + 1300*v**1.3, 1100 - 560*v
        kiko_at(T, t, px, py, 0.55 - 0.3*v, face=1, look=(0.6, -0.2), legL=(10*math.sin(t*10), 0), legR=(-10*math.sin(t*10), 0))
def donut(T, c, x, y, r, frac, col=PINK, txt=None, k=1.0):
    T.shape(ellipse_pts(x, y, r, r, 60), '#2a2a50', lw=8)
    f = frac*k
    if f > 0.005:
        pts = [(x, y)] + [(x + r*math.cos(-math.pi/2 + 2*math.pi*f*i/60), y + r*math.sin(-math.pi/2 + 2*math.pi*f*i/60)) for i in range(61)]
        T.shape(pts, col, lw=6)
    T.shape(ellipse_pts(x, y, r*0.55, r*0.55, 40), '#121228', lw=6)
    label(c, txt or f'{int(round(frac*100*k))}%', x, y, r*0.42, '#ffffff', 0, 1.0)
def maze(T, c, x, y, s=1.0):
    """T-shaped maze seen from above: stem going up, arms left/right"""
    wcol = '#8a7ab0'; fl = '#e8e0ff'
    T.shape(rect(x - 70*s, y - 520*s, 140*s, 560*s), fl, lw=8); T.shape(rect(x - 520*s, y - 640*s, 1040*s, 140*s), fl, lw=8)
    T.flat(rect(x - 66*s, y - 520*s, 132*s, 30*s), fl)
def run_pos(x, y, s, v):
    """position along the T-maze run (0 start bottom, 0.7 junction, 1 right arm end)"""
    if v < 0.65: return (x, y - 480*s*v/0.65)
    w = (v - 0.65)/0.35; return (x + 440*s*w, y - 570*s)
def rat(T, x, y, s=0.5, t=0.0, ang=0.0):
    c = T.c; b = 3*math.sin(t*14)
    T.shape(ellipse_pts(x, y + b, 95*s, 60*s, 24), '#c9c3d9', shadow='#a7a0bd', lw=6)
    T.shape(ellipse_pts(x + 90*s*math.cos(ang), y + b - 10*s + 90*s*math.sin(ang), 50*s, 42*s, 18), '#d6d0e6', lw=6)
    T.dot(x + 110*s*math.cos(ang), y + b - 20*s + 110*s*math.sin(ang), 8*s, INK)
    T.stroke([(x - 95*s, y + 10*s), (x - 170*s, y - 10*s + 10*math.sin(t*9)), (x - 210*s, y + 20*s)], lw=6, col='#ff9fb8')
def cheese(T, x, y, s=1.0, k=1.0):
    if k <= 0.02: return
    T.shape([(x - 60*s*k, y + 30*s*k), (x + 60*s*k, y + 30*s*k), (x + 60*s*k, y - 30*s*k), (x - 60*s*k, y + 0)], '#ffd43b', shadow='#e0a820', lw=6)
    T.dot(x + 20*s*k, y + 5*s*k, 9*s*k, '#e0a820')
def trace(T, c, x0, y0, w, h, mode, u, d=0.2, dur=2.2, col='#4fd8ff', fade=1.0):
    """brain activity trace across the run: mode 'busy' (high all along) or 'bracket' (start + end spikes) or 'flat'"""
    T.flat(rect(x0 - 20, y0 - h - 30, w + 40, h + 60), '#0b0b24', 0.85); T.stroke([(x0, y0), (x0 + w, y0)], lw=4, col='#4a4a7a')
    k = ease((u - d)/dur); n = int(160*k); pts = []
    rnd = random.Random(3)
    for i in range(n + 1):
        v = i/160; jit = rnd.uniform(-1, 1)
        if mode == 'busy': a = 0.55 + 0.35*jit
        elif mode == 'bracket': a = 0.05 + 0.04*jit + 0.95*math.exp(-((v - 0.06)/0.035)**2) + 0.95*math.exp(-((v - 0.94)/0.035)**2)
        else: a = 0.05 + 0.04*jit
        a *= fade
        pts.append((x0 + w*v, y0 - h*clamp(a, 0, 1)))
    if len(pts) > 1: T.stroke(pts, lw=6, col=col)
    label(c, 'START', x0 + 0.06*w, y0 + 40, 40, '#ffffff', 0, 1.0); label(c, 'END', x0 + 0.94*w, y0 + 40, 40, '#ffffff', 0, 1.0)
def searchbar(T, c, x, y, w, txt, k=1.0):
    T.shape(rect(x - w/2, y - 50, w, 100), '#ffffff', lw=7); T.shape(ellipse_pts(x - w/2 + 60, y - 6, 24, 24, 16), '#ffffff', lw=6)
    T.stroke([(x - w/2 + 76, y + 12), (x - w/2 + 96, y + 34)], lw=8, col=INK)
    label(c, txt[:max(0, int(len(txt)*k + 0.99))].upper(), x - w/2 + 150 + len(txt)*22, y, 66, '#2a5ab0', 0, 1.0)
def bars(T, c, x0, y0, vals, labs, w=120, gap=40, h=420, cols=None, k=1.0, lsize=40):
    for i, (v, lb) in enumerate(zip(vals, labs)):
        x = x0 + i*(w + gap); hh = max(6, h*v*ease(k*1.3 - i*0.05))
        T.shape(rect(x, y0 - hh, w, hh), (cols[i] if cols else SKYB), lw=6)
        label(c, lb, x + w/2, y0 + 40, lsize, '#ffffff', 0, 1.0)
def dumbbell(T, x, y, s=1.0):
    T.shape(rect(x - 120*s, y - 12*s, 240*s, 24*s), '#c0c8d8', lw=6)
    for dx in (-120, 100): T.shape(rect(x + dx*s - 10*s, y - 60*s, 30*s, 120*s), '#3a3f6b', lw=6)
def people(T, x, y, cols, rows, gap, s, n, col=SKYB, k=1.0):
    m = int(cols*rows*k)
    for i in range(min(m, n)):
        px = x + (i % cols)*gap; py = y + (i//cols)*gap
        T.shape(ellipse_pts(px, py - 26*s, 14*s, 14*s, 10), col, lw=3); T.shape(ellipse_pts(px, py + 10*s, 20*s, 18*s, 10, math.pi, 2*math.pi), col, lw=3)
def note(T, c, x, y, w, h, lines_, col='#fff6a8', rot_=0.0, size=60, tcol='#2a5ab0'):
    T.shape(rect(x - w/2, y - h/2, w, h), col, lw=7)
    for i, (txt, tc) in enumerate(lines_):
        label(c, txt, x, y - (len(lines_) - 1)*size*0.6 + i*size*1.2, size, tcol if tc in (None, INK) else tc, rot_, 1.0)
def savecopy(T, c, x, y, s=1.0, k=1.0):
    if k <= 0.02: return
    T.shape(rect(x - 90*s*k, y - 90*s*k, 180*s*k, 180*s*k), '#3a8fd8', lw=7); T.shape(rect(x - 50*s*k, y - 90*s*k, 100*s*k, 60*s*k), '#ffffff', lw=5)
    T.shape(rect(x - 60*s*k, y + 10*s*k, 120*s*k, 70*s*k), '#c9e6ff', lw=5)
def hill(T, t, kx=None):
    cam(T, 960, 540, 1.0)
    for i in range(8): T.flat(rect(-100, i*140 - 10, 2200, 150), mixc('#ffb38a', '#ffe8c8', i/7))
    T.shape([(-100, 1100), (-100, 980), (500, 900), (1100, 520), (1500, 380), (2100, 360), (2100, 1100)], GRASS, shadow=GRASSD, lw=8)
def hill_y(x):
    pts = [(-100, 980), (500, 900), (1100, 520), (1500, 380), (2100, 360)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1: return y0 + (y1 - y0)*(x - x0)/(x1 - x0)
    return 360
def ifthen(T, c, x, y, u, a='IT\'S LUNCH', b='I DRINK WATER', d=0.3, size=66):
    k1 = back((u - d)/0.3, 1.4); k2 = back((u - d - 1.0)/0.3, 1.4)
    if k1 > 0.02:
        T.shape(rect(x - 760, y - 90, 700*k1, 180), '#3a8fd8', lw=8); label(c, 'IF ' + a, x - 410, y, size*k1, '#ffffff', 0, 1.0)
    arrowh(T, x - 40, y, x + 40, y, GOLD, 12, ease((u - d - 0.7)/0.3))
    if k2 > 0.02:
        T.shape(rect(x + 60, y - 90, 700*k2, 180), '#2a9a40', lw=8); label(c, 'THEN ' + b, x + 410, y, size*k2, '#ffffff', 0, 1.0)

# ---------------------------------------------------------------- 1 cold open
def sh_o1(T, t, t0):
    u = t - t0 + 1.2; c = T.c; BLUE(T, t)
    calendar(T, c, 160, 330, 7, 3, 92, 21, (), None, num=False)
    stamp(c, 5, 'MYTH?', 0, 480, 470, 130, RED, -0.14)
    label(c, '66 DAYS', 1420, 430, 210, GOLD, -0.03, 1.0); label(c, 'THE REAL AVERAGE', 1420, 620, 70, '#ffffff', 0, 1.0)
    label(c, '21 DAYS?', 480, 180, 120, '#ffffff', -0.03, 1.0)
sh_o2 = kclose(lambda T, t: ROOM(T, t), '66?!', GOLD,
               lambda T, t, u: note(T, T.c, 560, 620, 560, 360, [('MY 21-DAY', INK), ('NEW YEAR', '#e0203a'), ('PLAN', INK)], '#fff6a8', -0.04, 70),
               ty=230, brow=1.0, sm=-0.6, o=0.9, er=56, look=(-0.7, 0.1), armF=((-260, -120), 0))
def sh_o3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    n = int(254*ease((u - 0.2)/3.0))
    for i in range(254):
        cx = 120 + (i % 32)*53; cy = 300 + (i//32)*62
        T.shape(rect(cx, cy, 46, 52), '#d8ffd8' if i < n else '#2a2a50', lw=3, amp=0.4)
    pop(c, u, '254 DAYS', 960, 150, 130, GOLD, 0.2); pop(c, u, '= MORE THAN 8 MONTHS!', 960, 870, 80, '#ffffff', 2.4)
sh_o4 = card3("BY THE END, YOU'LL KNOW...", [
    ('THE MYTH', GOLD, lambda T, a, x, y: book(T, T.c, x, y + 10, 0.85)),
    ('YOUR BRAIN', PINK, lambda T, a, x, y: brain(T, x, y + 10, 0.75, 0.0, a)),
    ('THE SAVED COPY', SKYB, lambda T, a, x, y: savecopy(T, T.c, x, y + 10, 1.4))], 1.4, DARK)
def sh_o5(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    T.shape(rect(260, 380, 1400, 300), '#0b0b24', lw=9); label(c, '?', 960, 530, 220, '#5a8a8a', 0.05*math.sin(t*3), 1.0)
    pop(c, u, 'THE TRICK THAT MAKES IT STICK', 960, 170, 84, GOLD, 0.2)
sh_o6 = kclose(lambda T, t: ROOM(T, t), "LET'S GO!", GOLD,
               lambda T, t, u: (label(T.c, 'HAPPY', 560, 520, 120, PINK, -0.05, 1.0), label(T.c, 'NEW YEAR!', 560, 660, 120, GOLD, -0.03, 1.0)),
               ty=230, sm=0.9, brow=0.8, armF=((-200, -260), 10), armB=((190, -240), -10))

# ---------------------------------------------------------------- 2 quick answer
def sh_q1(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    people(T, 300, 440, 14, 4, 95, 1.3, 56, SKYB, ease((u - 0.3)/1.5))
    pop(c, u, 'THE EXPERIMENT', 960, 200, 110, GOLD, 0.2); pop(c, u, 'ONE NEW HABIT, EVERY DAY', 960, 870, 74, '#ffffff', 1.6)
sh_q2 = card3('PICK ONE HABIT', [
    ('WATER AT LUNCH', SKYB, lambda T, a, x, y: bottle(T, x, y + 140, 1.4)),
    ('FRUIT AT LUNCH', RED, lambda T, a, x, y: apple(T, x, y + 40, 1.5)),
    ('15-MINUTE RUN', MINT, lambda T, a, x, y: shoe(T, x, y + 80, 1.5))], 1.2, BLUE)
def sh_q3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    k = 0.15 + 0.7*ease((u - 0.5)/2.5)
    T.shape(rect(360, 440, 1200, 140), '#2a2a50', lw=8); T.shape(rect(370, 450, 1180*k, 120), mixc('#ff8a3d', MINT, k), lw=5)
    label(c, 'HOW AUTOMATIC?', 960, 300, 100, GOLD, -0.02, 1.0); label(c, 'HAVE TO THINK', 470, 660, 52, '#ffffff', 0, 1.0); label(c, 'NO THINKING', 1450, 660, 52, '#ffffff', 0, 1.0)
    nova_at(T, t, 210, 1150, 0.58)
def sh_q4(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    curve(T, c, u, mark=66, d=0.2, dur=2.6); pop(c, u, 'AVERAGE: 66 DAYS', 1100, 140, 96, GOLD, 2.6)
def sh_q5(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    x0, x1 = 160, 1760; sx = lambda d: x0 + (x1 - x0)*d/260
    T.shape(rect(x0, 500, x1 - x0, 60), '#2a2a50', lw=6)
    k = ease((u - 0.4)/1.6); T.shape(rect(sx(18), 500, max(4, (sx(254) - sx(18))*k), 60), PINK, lw=6)
    for d_, col, dl in ((18, MINT, 0.4), (66, GOLD, 1.2), (254, RED, 2.0)):
        kk = back((u - dl)/0.3, 1.5)
        if kk > 0.02:
            T.stroke([(sx(d_), 470), (sx(d_), 600)], lw=10, col=col); label(c, str(d_), sx(d_), 400, 110*kk, col, 0, 1.0)
    label(c, 'DAYS', 960, 700, 70, '#ffffff', 0, 1.0); pop(c, u, 'FASTEST', sx(18) + 60, 260, 60, MINT, 0.6); pop(c, u, 'SLOWEST', sx(254) - 60, 260, 60, RED, 2.2)
    T.stroke([(sx(21), 580), (sx(21), 640)], lw=6, col='#ffffff', alpha=0.7); pop(c, u, '21?', sx(21) + 30, 680, 50, '#ffffff', 2.8)
sh_q6 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, '254', 1540, 360, 150, RED, 0.05*math.sin(t*3), 1.0), '254 DAYS?!', RED, brow=1.0, sm=-0.7, o=0.9, er=56, look=(0.6, -0.3), sweat=1)(T, t, t0)
sh_q7 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, '21?', 1560, 360, 170, GOLD, 0.05*math.sin(t*3), 1.0), 'JUST A GUESS?', GOLD, brow=0.9, sm=-0.2, o=0.4, look=(0.6, -0.5))(T, t, t0)

# ---------------------------------------------------------------- 3 the myth
def sh_m1(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    book(T, c, 960, 560 + 10*math.sin(t*2), 1.3); pop(c, u, 'A SELF-HELP BOOK', 960, 200, 100, GOLD, 0.2); stamp(c, u, '1960', 1.2, 1460, 760, 110, RED, 0.1)
def sh_m2(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    mirror(T, 620, 560, 1.3, t, 0.2 + 0.7*ease((u - 1.0)/2.0))
    calendar(T, c, 1080, 420, 7, 3, 92, int(21*ease((u - 0.6)/3.0)), (), None, num=False)
    pop(c, u, 'GETTING USED TO A NEW LOOK', 960, 140, 80, GOLD, 0.2); pop(c, u, '~21 DAYS', 1400, 820, 90, '#ffffff', 2.8)
def sh_m3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    mirror(T, 520, 560, 1.0, t, 0.8); arrowh(T, 820, 560, 1060, 560, '#ffffff', 12, 1.0)
    T.shape(rect(1120, 380, 560, 360), '#2a2a50', lw=8); label(c, 'HABIT?', 1400, 560, 120, '#8a7ab0', 0, 1.0)
    stamp(c, u, 'NOT TESTED', 1.6, 1400, 560, 100, RED, -0.12); pop(c, u, 'A CHANGE IS NOT A HABIT', 960, 150, 96, GOLD, 0.2)
sh_m4 = lambda T, t, t0: kiko_r(lambda T, t, u: mirror(T, 1440, 330, 0.45, t, 0.6), 'MIRRORS?!', GOLD, brow=1.0, sm=-0.3, o=0.6, look=(0.6, -0.3))(T, t, t0)
def sh_m5(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    rnd = random.Random(5)
    for i in range(14):
        kk = back((u - 0.2 - i*0.25)/0.3, 1.5); bubble(T, c, rnd.uniform(300, 1620), rnd.uniform(260, 820), '21 DAYS!', 54, ('#ffffff', '#fff6a8', '#d8f4ff')[i % 3], kk)
    pop(c, u, 'REPEATED... AND REPEATED', 960, 130, 90, GOLD, 0.1)
def sh_m6(T, t, t0):
    u = t - t0; grass_path(T, T.c, t, ease((u - 0.3)/3.0), walker=(u*0.35) % 1.0); tit(T.c, u, 'REPEAT IT, AND IT STICKS', 140, 92, '#ffffff', 0.2)
sh_m7 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, 'HABIT = ?', 1540, 360, 100, GOLD, 0.05*math.sin(t*3), 1.0), "I'M HOOKED!", PINK, brow=0.9, sm=0.8, o=0.4, look=(0.6, -0.4))(T, t, t0)

# ---------------------------------------------------------------- 4 autopilot
def sh_a1(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    k1, k2, k3 = [back((u - d)/0.3, 1.4) for d in (0.6, 1.6, 2.6)]
    if k1 > 0.02: clock(T, c, 380, 520, 150*k1, t, 8)
    if k2 > 0.02: T.shape(rect(820 - 120*k2, 520 - 170*k2, 240*k2, 340*k2), '#c98a4a', lw=8); T.dot(900, 520, 14*k2, GOLD)
    if k3 > 0.02: toothbrush(T, 1500, 540, 1.6*k3)
    label(c, 'A TIME', 380, 790, 64, '#ffffff', 0, k1); label(c, 'A PLACE', 820, 790, 64, '#ffffff', 0, k2); label(c, 'WHAT YOU JUST DID', 1500, 790, 56, '#ffffff', 0, k3)
    pop(c, u, 'CUE, THEN AUTOMATIC ACTION', 960, 200, 90, GOLD, 0.1)
def sh_a2(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    clock(T, c, 1650, 240, 110, t, 8); toothbrush(T, 980 + 30*math.sin(t*14), 470, 1.0, -0.2)
    kiko_at(T, t, 1100, FLOOR + 150, 0.95, face=-1, look=(-0.4, 0), sm=0.5, armF=((-160, -300), 30))
    pop(c, u, "YOU DON'T DECIDE. YOU JUST DO IT.", 820, 860, 66, GOLD, 0.8)
def sh_a3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    donut(T, c, 960, 540, 300, 0.43, PINK, None, ease((u - 0.3)/2.2)); pop(c, u, 'OF EVERYDAY ACTIONS', 960, 940, 80, '#ffffff', 2.0)
    pop(c, u, 'HABIT!', 1550, 300, 110, GOLD, 2.4, 0.08)
def sh_a4(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    toothbrush(T, 1000 + 30*math.sin(t*14), 470, 1.0, -0.2)
    kiko_at(T, t, 1100, FLOOR + 150, 0.95, face=-1, look=(0.3, -0.6), sm=0.3, lid=0.4, armF=((-160, -300), 30))
    bubble(T, c, 1450, 220, 'PIZZA...', 64, '#ffffff', back((u - 0.6)/0.3, 1.4))
    pop(c, u, 'SAME PLACE. ALMOST EVERY DAY.', 700, 860, 66, GOLD, 1.2)
sh_a5 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#3a1f5a')), 'AUTOPILOT!', GOLD,
               lambda T, t, u: donut(T, T.c, 560, 600, 220, 0.43, PINK), ty=200, brow=1.0, sm=0.8, o=0.7, er=56, armF=((-200, -250), 10))
def sh_a6(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    brain(T, 960, 520, 1.2, 0.0, t)
    T.glow(1150, 420, 90, GOLD, ((1.8, 0.15 + 0.1*math.sin(t*4)), (1.3, 0.3)))
    pop(c, u, 'MORE ATTENTION FOR NEW PROBLEMS', 960, 150, 80, GOLD, 0.2); pop(c, u, '?', 1150, 420, 120, '#ffffff', 1.2)
def sh_a7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    for i, txt in enumerate(('REMEMBER', 'DECIDE', 'REMEMBER', 'DECIDE')):
        pop(c, u, txt, 480 + (i % 2)*960, 380 + (i//2)*260, 100, (GOLD, PINK)[i % 2], 0.3 + i*0.7, (-0.05, 0.05)[i % 2])
    pop(c, u, 'THE FIRST DAYS FEEL HARD', 960, 140, 92, '#ffffff', 0.1)
def sh_a8(T, t, t0):
    u = t - t0; hill(T, t); x = 300 + 700*ease(u/4.0); y = hill_y(x)
    kiko_at(T, t, x, y + 20, 0.6, face=1, look=(0.7, -0.4), brow=0.9, sm=-0.4, sweat=1, lean=0.25, legL=(12*math.sin(t*9), 0), legR=(-12*math.sin(t*9), 0))
    tit(T.c, u, 'EVERY. SINGLE. MORNING.', 140, 92, '#ffffff', 0.4)

# ---------------------------------------------------------------- 5 the curve
def sh_d1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    curve(T, c, u, d=0.1, dur=1.2, upto=35, mark=None)
    T.flat(rect(260, 300, 1400*35/120, 560), MINT, 0.12); pop(c, u, 'BIGGEST JUMPS!', 900, 640, 80, MINT, 1.0)
    tit(c, u, 'THE FIRST WEEKS', 190, 92, GOLD, 0.2, x=1150)
def sh_d2(T, t, t0):
    u = t - t0; grass_path(T, T.c, t, 0.35 + 0.6*ease((u - 0.2)/3.5), walker=(0.1 + u*0.3) % 1.0); tit(T.c, u, 'EASIER EVERY DAY', 140, 100, '#ffffff', 0.2)
def sh_d3(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    calendar(T, c, 160, 380, 7, 4, 80, int(28*ease((u - 0.3)/2.5)), (9,), 9, num=False, t=t)
    curve(T, c, u, 820, 860, 900, 480, 30, 30, 0.3, 2.5, gaps=(10,), axis=True)
    stamp(c, u, 'STILL OK!', 2.8, 1300, 300, 100, '#2a9a40', -0.1); tit(c, u, 'MISSED ONE DAY?', 120, 92, GOLD, 0.1)
sh_d4 = lambda T, t, t0: kiko_r(lambda T, t, u: calendar(T, T.c, 1400, 300, 3, 1, 80, 3, (1,), None, num=False), 'PHEW!', MINT, brow=0.6, sm=0.9, o=0.5, look=(0.6, -0.3))(T, t, t0)
def sh_d5(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    calendar(T, c, 160, 380, 7, 4, 80, int(28*ease((u - 0.3)/2.5)), set(i for i in range(28) if i % 3), None, num=False)
    curve(T, c, u, 820, 860, 900, 480, 30, 30, 0.3, 2.5, axis=True, inconsistent=True, col=ORNG)
    stamp(c, u, 'NO HABIT', 2.8, 1300, 300, 100, RED, -0.1); tit(c, u, 'SKIPPING AGAIN AND AGAIN?', 120, 80, GOLD, 0.1)
def sh_d6(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    T.stroke([(260, 300), (260, 860), (1690, 860)], lw=8, col='#ffffff')
    for i, (rate, col) in enumerate(((0.12, MINT), (0.05, GOLD), (0.02, PINK), (0.009, SKYB))):
        k = ease((u - 0.2 - i*0.4)/2.0); n = int(120*k); a = 0.0; pts = []
        for dd in range(n + 1):
            if dd > 0: a = a + (1 - a)*rate
            pts.append((260 + 1400*dd/120, 860 - 520*a))
        if len(pts) > 1: T.stroke(pts, lw=10, col=col)
    tit(c, u, 'EVERY PERSON, EVERY HABIT: DIFFERENT', 140, 70, GOLD, 0.1); label(c, 'DAYS', 1600, 920, 46, '#ffffff', 0, 1.0)
sh_d7 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#14403f')), 'KEEP GOING!', MINT,
               lambda T, t, u: curve(T, T.c, u + 3, 160, 900, 760, 380, 120, 120, 0, 1, axis=False), ty=200, brow=0.7, sm=0.8, armF=((-200, -250), 10))

# ---------------------------------------------------------------- 6 the brain
def sh_b1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    brain(T, 960, 560, 1.3 + 0.03*math.sin(t*3), 0.0, t); T.glow(960, 520, 300, PINK, ((1.5, 0.08 + 0.05*math.sin(t*5)), (1.2, 0.12)))
    pop(c, u, 'THE WEIRDEST PART', 960, 200, 110, GOLD, 0.2); pop(c, u, 'INSIDE YOUR BRAIN', 960, 900, 80, '#ffffff', 1.4)
def maze_scene(T, c, t, u, v, treat=1.0):
    cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 2200, 1300), '#2a2450')
    maze(T, c, 700, 960, 1.0); cheese(T, 1150, 390, 1.0, treat)
    px, py = run_pos(700, 960, 1.0, v); ang = -math.pi/2 if v < 0.65 else 0.0
    rat(T, px, py, 0.6, t, ang)
def sh_b2(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, clamp((u - 0.4)/3.0)); pop(c, u, 'MIT: RATS IN A T-MAZE', 1100, 120, 86, GOLD, 0.2)
    pop(c, u, 'TREAT!', 1500, 390, 70, '#ffffff', 1.0)
def sh_b3(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, clamp((u - 0.2)/3.2)); trace(T, c, 1080, 900, 760, 260, 'busy', u, 0.2, 3.2, '#ff8a3d')
    pop(c, u, 'LEARNING: BUSY ALL THE WAY', 1100, 120, 76, GOLD, 0.2)
def sh_b4(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, (u*0.6) % 1.0); stamp(c, u, 'HABIT!', 0.8, 1450, 560, 120, '#2a9a40', -0.1)
    pop(c, u, 'SOMETHING STRANGE...', 1100, 120, 86, GOLD, 0.2)
def sh_b5(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, clamp((u - 0.2)/3.4)); trace(T, c, 1080, 900, 760, 260, 'bracket', u, 0.2, 3.4, MINT)
    pop(c, u, 'FIRE... QUIET... FIRE!', 1100, 120, 86, GOLD, 0.2)
sh_b6 = lambda T, t, t0: kiko_r(lambda T, t, u: (pop(T.c, u, 'START!', 1480, 260, 100, MINT, 0.6), pop(T.c, u, 'DONE!', 1620, 470, 100, PINK, 1.8)), None, PINK, brow=0.9, sm=0.9, o=0.6, look=(0.6, -0.3))(T, t, t0)
def sh_b7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    k = ease((u - 1.2)/1.0)
    for i in range(5):
        x = 360 + i*300 - (i - 2)*160*k; T.shape(rect(x - 110, 440, 220, 200), (SKYB, MINT, GOLD, PINK, LILAC)[i], lw=7)
    label(c, '[', 360 - 220 + 320*k, 540, 300, '#ffffff', 0, 1.0); label(c, ']', 1560 + 220 - 320*k, 540, 300, '#ffffff', 0, 1.0)
    pop(c, u, 'TASK BRACKETING', 960, 150, 110, GOLD, 0.2); pop(c, u, 'ONE CHUNK!', 960, 850, 96, '#ffffff', 2.4)
def sh_b8(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    shoe(T, 960, 680, 2.6, ease((u - 0.6)/2.0)); pop(c, u, 'START...', 480, 300, 96, MINT, 0.4); pop(c, u, '...HANDS FINISH!', 1440, 300, 96, PINK, 2.0)
sh_b9 = kclose(lambda T, t: ROOM(T, t), 'AUTO-HANDS!', GOLD, lambda T, t, u: shoe(T, 560, 640, 1.8, 1.0), ty=230, brow=0.9, sm=0.9, o=0.6, armF=((-220, -240), 10), armB=((200, -240), -10))

# ---------------------------------------------------------------- 7 fresh start
sh_f1 = lambda T, t, t0: kiko_r(lambda T, t, u: (label(T.c, 'JAN', 1560, 250, 110, '#ff4f6a', 0, 1.0), label(T.c, '1st', 1560, 400, 150, '#ffffff', 0.04, 1.0)), 'WHY JAN 1st?', GOLD, brow=1.0, sm=-0.2, o=0.4, look=(0.6, -0.4))(T, t, t0)
def sh_f2(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    k = ease((u - 0.3)/1.2); T.shape(rect(560, 300, 800, 520), '#ffffff', lw=9)
    T.shape([(1360, 300), (1360 - 400*k, 300 + 30*k), (1360 - 400*k, 820 + 30*k), (1360, 820)], '#f1ecff', lw=7)
    pop(c, u, 'THE FRESH START EFFECT', 960, 150, 100, GOLD, 0.2); pop(c, u, 'NEW PAGE!', 960, 560, 110, '#3a8fd8', 1.4)
def sh_f3(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    searchbar(T, c, 960, 230, 900, 'diet', ease((u - 0.2)/0.8))
    vals = [0.9 if i in (0, 7, 14, 21) else 0.35 + 0.1*math.sin(i*1.7) for i in range(28)]
    for i, v in enumerate(vals):
        hh = 420*v*ease((u - 1.0 - i*0.04)/0.5); T.shape(rect(300 + i*48, 860 - max(4, hh), 38, max(4, hh)), GOLD if v > 0.8 else SKYB, lw=4)
    pop(c, u, 'NEW WEEK', 330, 380, 46, GOLD, 2.6); pop(c, u, 'NEW MONTH', 960, 380, 46, GOLD, 2.9); pop(c, u, 'NEW YEAR', 1500, 380, 46, GOLD, 3.2)
def sh_f4(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    dumbbell(T, 300, 300 + 10*math.sin(t*4), 1.2)
    bars(T, c, 560, 840, [0.85, 0.8, 0.9, 0.8, 0.45], ['WEEK', 'MONTH', 'SEMESTER', 'BIRTHDAY', 'OTHER DAYS'], 200, 60, 460, [MINT, MINT, MINT, PINK, '#6a6a9a'], ease((u - 0.4)/2.5), 36)
    pop(c, u, 'GYM VISITS GO UP AFTER A NEW...', 1050, 140, 70, GOLD, 0.2)
def sh_f5(T, t, t0):
    u = t - t0; c = T.c; ROOM(T, t)
    k = ease((u - 0.5)/1.5); T.shape(rect(760, 260, 420, 460), '#ffffff', lw=8)
    if k < 1: T.shape([(1180, 260), (1180 - 420*k, 260 - 40*math.sin(k*math.pi)), (1180 - 420*k, 720), (1180, 720)], '#ffe0e0', lw=6); label(c, 'OLD ME', 1180 - 210*k, 490, 60*(1 - k) + 1, '#e0203a', 0, 1.0)
    else: label(c, 'NEW ME', 970, 490, 80, '#2a9a40', 0, 1.0)
    pop(c, u, 'A CLEAN PAGE', 960, 860, 96, GOLD, 0.2)
sh_f6 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#3a1f5a')), 'NEW YEAR,', GOLD,
               lambda T, t, u: (label(T.c, 'NEW KIKO!', 560, 400, 110, PINK, -0.04, back((u - 0.8)/0.3, 1.6)), [T.dot(200 + 130*i, 150 + 700*((t*0.3 + i*0.37) % 1.0), 14, (GOLD, PINK, SKYB, MINT)[i % 4]) for i in range(10)]),
               ty=230, brow=0.8, sm=1.0, o=0.5, armF=((-200, -260), 10), armB=((190, -250), -10))
def sh_f7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    pop(c, u, 'START', 560, 480, 160, MINT, 0.2); arrowh(T, 860, 480, 1080, 480, '#ffffff', 14, ease((u - 0.8)/0.4))
    pop(c, u, 'KEEP GOING?', 1430, 480, 120, GOLD, 1.4); label(c, '?', 1430, 720, 160, PINK, 0.05*math.sin(t*3), 1.0)

# ---------------------------------------------------------------- 8 resolutions
def sh_r1(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    people(T, 140, 330, 30, 8, 57, 0.85, 240, SKYB, ease((u - 0.3)/2.5))
    pop(c, u, '1,066 PEOPLE IN SWEDEN', 960, 200, 96, GOLD, 0.2); pop(c, u, 'FOLLOWED FOR 1 YEAR', 960, 870, 76, '#ffffff', 2.0)
sh_r2 = card3('MOST POPULAR GOALS', [
    ('HEALTH', MINT, lambda T, a, x, y: (T.shape([(x, y + 130), (x - 140, y), (x - 110, y - 90), (x - 40, y - 100), (x, y - 50), (x + 40, y - 100), (x + 110, y - 90), (x + 140, y)], '#ff4a6a', lw=7))),
    ('LOSING WEIGHT', SKYB, lambda T, a, x, y: (T.shape(rect(x - 150, y - 60, 300, 200), '#d8e0f0', lw=7), T.shape(ellipse_pts(x, y + 30, 70, 70, 24), '#ffffff', lw=5), T.stroke([(x, y + 30), (x + 40, y - 10)], lw=6, col=RED))),
    ('EATING BETTER', RED, lambda T, a, x, y: (apple(T, x - 60, y + 40, 1.0), T.shape(ellipse_pts(x + 90, y + 60, 60, 40, 20), '#ff9a3d', lw=5)))], 1.0, PURP)
def sh_r3(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    donut(T, c, 960, 540, 300, 0.55, MINT, None, ease((u - 0.3)/2.0)); pop(c, u, 'SAID THEY SUCCEEDED', 960, 940, 80, '#ffffff', 2.0); pop(c, u, 'AFTER 1 YEAR', 1560, 300, 80, GOLD, 1.0, 0.06)
sh_r4 = lambda T, t, t0: kiko_r(lambda T, t, u: label(T.c, '55%', 1560, 360, 170, MINT, 0.05*math.sin(t*3), 1.0), 'MORE THAN HALF!', MINT, brow=0.7, sm=0.9, o=0.5, look=(0.6, -0.3))(T, t, t0)
def sh_r5(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    note(T, c, 560, 560, 620, 380, [('GOAL:', INK), ('?????', '#8a7ab0')], '#fff6a8', -0.04, 80)
    note(T, c, 1360, 560, 620, 380, [('GOAL:', INK), ('?????', '#8a7ab0')], '#d8f4ff', 0.04, 80)
    pop(c, u, 'HOW YOU WRITE IT MATTERS', 960, 150, 90, GOLD, 0.2)
def sh_r6(T, t, t0):
    u = t - t0; c = T.c; WARM(T, t)
    k1 = back((u - 0.4)/0.3, 1.4); k2 = back((u - 2.4)/0.3, 1.4)
    if k1 > 0.02: note(T, c, 560, 560, 620*k1, 380*k1, [('START:', '#2a9a40'), ('EAT MORE', INK), ('FRUIT', INK)], '#d8ffd8', -0.04, 70*k1); apple(T, 820, 320, 0.8*k1)
    if k2 > 0.02: note(T, c, 1360, 560, 620*k2, 380*k2, [('STOP:', '#e0203a'), ('EATING', INK), ('SWEETS', INK)], '#ffd6dd', 0.04, 70*k2)
    pop(c, u, 'START GOAL  vs  STOP GOAL', 960, 150, 90, GOLD, 0.1)
def sh_r7(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    k = ease((u - 0.3)/2.0)
    T.shape(rect(560, 860 - 600*0.589*k, 300, max(4, 600*0.589*k)), MINT, lw=7); T.shape(rect(1060, 860 - 600*0.471*k, 300, max(4, 600*0.471*k)), PINK, lw=7)
    label(c, 'START', 710, 930, 70, MINT, 0, 1.0); label(c, 'STOP', 1210, 930, 70, PINK, 0, 1.0)
    pop(c, u, '~59%', 710, 860 - 600*0.589 - 60, 90, '#ffffff', 2.2); pop(c, u, '~47%', 1210, 860 - 600*0.471 - 60, 90, '#ffffff', 2.4)
    pop(c, u, 'SUCCEEDED', 960, 130, 96, GOLD, 0.2); stamp(c, u, 'START WINS', 3.2, 1600, 400, 70, '#2a9a40', 0.1)

# ---------------------------------------------------------------- 9 the saved copy (biggest wow)
def sh_x1(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    brain(T, 760, 560, 1.1, 0.0, t); savecopy(T, c, 1450, 520, 1.6, back((u - 1.0)/0.3, 1.5))
    pop(c, u, 'NEVER REALLY FORGETS?', 960, 200, 100, GOLD, 0.2); pop(c, u, "HERE'S THE PROOF", 960, 880, 84, '#ffffff', 1.8)
def sh_x2(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, clamp((u - 0.2)/3.5)*0.5, 1 - ease((u - 0.6)/0.8)); stamp(c, u, 'NO TREAT', 1.4, 1450, 300, 90, RED, -0.1)
    pop(c, u, 'TAKE THE TREAT AWAY...', 1100, 120, 80, GOLD, 0.2)
def sh_x3(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, clamp((u - 0.2)/3.2), 0.0)
    trace(T, c, 1080, 900, 760, 260, 'bracket', u + 4, 0, 0.1, MINT, fade=1 - ease((u - 0.4)/2.4))
    pop(c, u, 'THE PATTERN FADES...', 1100, 120, 86, GOLD, 0.2); pop(c, u, 'GONE?', 1460, 520, 110, '#ffffff', 2.6)
def sh_x4(T, t, t0):
    u = t - t0; c = T.c; maze_scene(T, c, t, u, clamp((u - 1.0)/2.6), ease((u - 0.2)/0.4))
    trace(T, c, 1080, 900, 760, 260, 'bracket', u, 1.0, 2.6, GOLD)
    pop(c, u, 'TREAT COMES BACK...', 1100, 120, 86, GOLD, 0.1); stamp(c, u, "IT'S BACK!", 3.4, 1460, 470, 110, '#2a9a40', -0.1)
sh_x5 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#121228')), 'A SAVED COPY?!', GOLD,
               lambda T, t, u: (brain(T, 560, 560, 0.7, 0.0, t), savecopy(T, T.c, 760, 700, 0.9, 1.0)), ty=200, brow=1.0, sm=-0.4, o=0.9, er=58, armF=((-220, -230), 10))
def sh_x6(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    brain(T, 700, 560, 1.0, 0.0, t); savecopy(T, c, 760, 520, 0.8, 1.0)
    for i, (txt, col) in enumerate((('SAME PLACE', SKYB), ('SAME TIME', MINT), ('SAME TRIGGER', PINK))):
        pop(c, u, txt, 1450, 330 + i*170, 76, col, 0.8 + i*0.6); arrowh(T, 1180, 330 + i*170, 1000, 480, '#ffffff', 8, ease((u - 1.0 - i*0.6)/0.4))
    pop(c, u, 'READY FOR THE RIGHT CUES', 960, 130, 86, GOLD, 0.2)
def sh_x7(T, t, t0):
    u = t - t0; c = T.c; DARK(T, t)
    pop(c, u, 'OLD HABITS', 560, 420, 120, PINK, 0.2); arrowh(T, 940, 420, 1080, 420, '#ffffff', 14, ease((u - 0.8)/0.4)); pop(c, u, 'COME BACK!', 1420, 420, 120, GOLD, 1.0)
    pop(c, u, 'SO HERE IS THE TRICK...', 960, 760, 96, '#ffffff', 2.2)
def sh_x8(T, t, t0):
    u = t - t0; c = T.c; TEAL(T, t)
    # a route on a little map: the old path crossed out, a new path drawn
    T.shape(rect(200, 280, 760, 560), '#e8f6e0', lw=8)
    T.stroke([(280, 760), (560, 600), (880, 360)], lw=16, col='#c0a070'); T.dot(880, 360, 30, RED)
    k = ease((u - 0.8)/1.2); T.stroke([(280, 760), (280 + 300*k, 760 - 40*k), (280 + 560*k, 760 - 400*k)], lw=16, col=MINT) if k > 0.02 else None
    stamp(c, u, 'NEW ROUTE', 1.2, 580, 860, 60, '#2a9a40', -0.04)
    T.shape(rect(1200, 380, 420, 300), '#c98a4a', lw=8); T.shape(rect(1220 + 200*ease((u - 2.0)/0.8), 300, 120, 120), '#ffffff', lw=6)
    pop(c, u, 'MOVE THE TRIGGER', 1420, 760, 70, '#ffffff', 2.6)
    tit(c, u, 'CHANGE THE CUE', 130, 110, GOLD, 0.2)
def sh_x9(T, t, t0):
    u = t - t0; c = T.c; BLUE(T, t)
    ifthen(T, c, 960, 520, u, d=0.6); bottle(T, 1700, 860, 1.0); clock(T, c, 220, 830, 90, t, 12.5)
    tit(c, u, 'MAKE AN IF-THEN PLAN', 150, 100, GOLD, 0.1)
def sh_x10(T, t, t0):
    u = t - t0; c = T.c; PURP(T, t)
    note(T, c, 560, 540, 640, 400, [('WHEN + WHERE', '#2a9a40'), ('12:00 AT LUNCH', INK), ('= WATER', INK)], '#d8ffd8', -0.04, 64)
    T.shape(ellipse_pts(1380, 540, 300, 190, 36), '#ffffff', lw=7, alpha=0.6); label(c, '"SOMEDAY..."', 1380, 540, 70, '#8a7ab0', 0, 1.0)
    stamp(c, u, 'WINS', 1.6, 560, 800, 90, '#2a9a40', -0.08); pop(c, u, 'A CLEAR PLAN  vs  A VAGUE WISH', 960, 140, 80, GOLD, 0.2)
sh_x11 = kclose(lambda T, t: ROOM(T, t), 'IF I WAKE UP...', GOLD,
                lambda T, t, u: pop(T.c, u, 'THEN 1 PUSH-UP!', 560, 400, 96, PINK, 1.4),
                ty=230, brow=0.8, sm=0.9, o=0.5, armF=((-220, -250), 10), armB=((200, -250), -10))

# ---------------------------------------------------------------- 10 recap + poll
sh_e1 = card3('RECAP', [('21 DAYS = MYTH', RED, lambda T, a, x, y: (book(T, T.c, x, y, 0.7))),
                        ('AVERAGE 66 DAYS', GOLD, lambda T, a, x, y: label(T.c, '66', x, y, 220, GOLD, 0, 1.0)),
                        ('18 TO 254', PINK, lambda T, a, x, y: (label(T.c, '18', x - 120, y, 110, MINT, 0, 1.0), label(T.c, '254', x + 110, y, 110, RED, 0, 1.0)))], 0.9, DARK, ty=200)
sh_e2 = card3('RECAP', [('43% = HABIT', PINK, lambda T, a, x, y: donut(T, T.c, x, y, 170, 0.43, PINK)),
                        ('MISS 1 DAY? OK', MINT, lambda T, a, x, y: calendar(T, T.c, x - 180, y - 60, 4, 2, 90, 8, (5,), None, num=False)),
                        ('START > STOP', GOLD, lambda T, a, x, y: (label(T.c, 'START', x, y - 60, 90, MINT, 0, 1.0), label(T.c, 'STOP', x, y + 80, 70, PINK, 0, 1.0)))], 0.9, DARK)
sh_e3 = card3('RECAP', [('START + END', MINT, lambda T, a, x, y: trace(T, T.c, x - 220, y + 120, 440, 220, 'bracket', 5, 0, 0.1, MINT)),
                        ('A SAVED COPY', SKYB, lambda T, a, x, y: savecopy(T, T.c, x, y, 1.4)),
                        ('CHANGE THE CUE', GOLD, lambda T, a, x, y: clock(T, T.c, x, y, 150, a, 8))], 0.9, DARK)
def pollbg(T, t, u, k1=1, k2=1):
    c = T.c; cam(T, 960, 540, 1.0); T.flat(rect(-100, -100, 1060, 1300), '#14406a'); T.flat(rect(960, -100, 1100, 1300), '#1f5a2a')
    note(T, c, 480, 560, 640, 360, [('IF IT\'S LUNCH', '#3a8fd8'), ('THEN', INK), ('WATER', '#2a9a40')], '#ffffff', -0.03, 64)
    note(T, c, 1440, 560, 640, 360, [('START:', '#2a9a40'), ('EAT MORE', INK), ('FRUIT', INK)], '#d8ffd8', 0.03, 64)
    T.stroke([(960, -20), (960, 1100)], lw=18, col='#ffffff')
    poll_chip(c, 480, 200, 'A: AN IF-THEN PLAN', '#2a6ac0', k1); poll_chip(c, 1440, 200, 'B: A START GOAL', '#2a9a40', k2)
def sh_e4(T, t, t0): u = t - t0; pollbg(T, t, u, back((u - 2.4)/0.3, 1.6), back((u - 4.0)/0.3, 1.6)); tit(T.c, u, 'WHICH TRICK WILL YOU TRY?', 900, 80, GOLD, 0.6)
sh_e5 = kclose(lambda T, t: (cam(T, 960, 540, 1.0), T.flat(rect(-100, -100, 2200, 1300), '#14406a')), 'A! IF-THEN!', SKYB,
               lambda T, t, u: (bottle(T, 560, 860, 1.6), clock(T, T.c, 360, 520, 110, t, 12.5)), sm=1.0, brow=0.9, ty=180, armF=((-190, -230), 10), armB=((190, -230), -10))
def sh_e6(T, t, t0): u = t - t0; pollbg(T, t, u); tit(T.c, u, 'TELL US IN THE COMMENTS!', 900, 80, '#ffffff', 0.2)

# ---------------- assembly
SHOT_NAMES = ('o1 o2 o3 o4 o5 o6  q1 q2 q3 q4 q5 q6 q7  m1 m2 m3 m4 m5 m6 m7  a1 a2 a3 a4 a5 a6 a7 a8  d1 d2 d3 d4 d5 d6 d7  '
              'b1 b2 b3 b4 b5 b6 b7 b8 b9  f1 f2 f3 f4 f5 f6 f7  r1 r2 r3 r4 r5 r6 r7  x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11  '
              'e1 e2 e3 e4 e5 e6').split()
NOPUNCH = {'o1', 'o3', 'o4', 'q2', 'q4', 'q5', 'm5', 'm6', 'a1', 'a3', 'a8', 'd1', 'd2', 'd3', 'd5', 'd6', 'b2', 'b3', 'b5', 'b7',
           'f3', 'f4', 'r1', 'r2', 'r3', 'r6', 'r7', 'x2', 'x3', 'x4', 'x6', 'x8', 'x9', 'x10', 'e1', 'e2', 'e3', 'e4', 'e6'}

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
        for (nm, d, s_, g) in (('o1', 0.0, 'whistle_up', 0.2), ('o3', 2.4, 'chime4', 0.25), ('q4', 2.6, 'chime', 0.25), ('q5', 0.4, 'pop2', 0.25), ('q5', 1.2, 'pop2', 0.25),
                               ('q5', 2.0, 'fwump', 0.3), ('m1', 1.2, 'fwump', 0.3), ('m3', 1.6, 'fwump', 0.35), ('a3', 2.4, 'chime4', 0.25), ('d3', 2.8, 'chime', 0.25),
                               ('d5', 2.8, 'fwump', 0.3), ('b1', 0.2, 'fwump', 0.35), ('b4', 0.8, 'fwump', 0.3), ('b7', 2.4, 'chime', 0.25), ('f3', 2.6, 'pop2', 0.25),
                               ('f3', 2.9, 'pop2', 0.25), ('f3', 3.2, 'pop2', 0.25), ('r3', 2.0, 'chime', 0.25), ('r7', 3.2, 'fwump', 0.3), ('x2', 1.4, 'fwump', 0.3),
                               ('x4', 3.4, 'chime4', 0.3), ('x8', 1.2, 'fwump', 0.3), ('x10', 1.6, 'fwump', 0.3)):
            if n == nm: SFX.append((t0 + d, s_, g))
        if n == 'b1': DROPS.append((t0 - 0.3, t0 + 0.5))
        if n == 'x4': DROPS.append((t0 + 3.0, t0 + 3.8))
    return EDL, None, set()

def thumbnail(c, LK):
    from thumbkit import burst, big_text, emoji_burst, arrow
    burst(c, 1920, 1080, 1350, 500, '#ff4fa3', '#2a0a3a')
    T = Toon(c, 3.0); T.cx, T.cy, T.z = 960, 540, 1.0
    calendar(T, c, 1180, 300, 7, 3, 92, 21, (), None, num=False)
    stamp(c, 5, 'MYTH!', 0, 1500, 430, 150, RED, -0.14)
    kiko_at(T, 3.0, 1500, 1560, 1.3, face=-1, er=58, brow=1.0, sm=-0.9, o=0.9, look=(-0.8, -0.5), blink=False, sweat=1, armF=((-180, -300), 10), armB=((150, -280), -10))
    emoji_burst(c, 1830, 150, 80, '?!')
    big_text(c, '21 DAYS', 470, 250, 200, col='#ffffff', max_w=860); big_text(c, 'TO A HABIT?', 470, 470, 140, col='#ffd43b', max_w=860)
    big_text(c, 'SCIENCE SAYS...', 470, 720, 100, col='#ffffff', max_w=860)
