# Swirlverse content formats and the viral-research gate

The channel is no longer "what if" only. Any **curiosity video** that fits Swirlverse is allowed. Every video must be all three:
- science or psychology based
- explained by Nova and Kiko
- fun

Every run must research the topic and score it **before** writing anything.

## 1. Formats (pick the one that fits the topic best)
| Format | Title pattern | Kit shots | Example |
|---|---|---|---|
| **WHAT IF** (parallel world) | What If <thing> Was <CAPS twist>? | hook → arrive → inserts → end | What If We Didn't Need SLEEP? |
| **WHY** (everyday mystery) | Why <surprising everyday fact>? / Why You Should NEVER <x> | cold_open → kcu/ncu → stat/custom → verdict or end | Why You Shouldn't Decide When ANGRY |
| **IS IT TRUE?** (myth or fact) | Is <common belief> TRUE? / <belief>? MYTH! | cold_open → test/custom → verdict(MYTH!/TRUE!/IT DEPENDS) → end | Do Big and Small Tyres Travel the SAME 100 km? |
| **VS** (showdown) | <A> vs <B>: Which Wins? | cold_open → versus → compare/stat → verdict → end | Cold Shower vs Hot Shower |
| **MIND HACK** (psychology) | Your Brain Does THIS When… | cold_open → custom brain/board → stat → end | Why Songs Get STUCK in Your Head |
| **IMAGINE** (belief or legend, told respectfully) | What If <belief> Was REAL? | hook (portal) → arrive → story → science angle → end | What If We Really Had 7 Lives? |

- **Portal:** WHAT IF and IMAGINE use the portal ("In our world… but in this parallel world…"). The other formats may use it as a twist ("let's test it in a parallel world"), but don't have to.
- **Endings:** always end with a 2-option question or poll, and "A new parallel world, every day." (or "New mystery every day.").
- **Shorts:** 25–45 s, with the hook in the first 2 s. Show the question on screen immediately with `K.cold_open(question=…)`.

## 2. Research gate (must pass, write the result into the episode docstring)
1. **Is it true?** Check every claim with WebSearch, with at least 2 independent reliable sources: .gov or .edu, encyclopedias, peer-reviewed papers, major science outlets. Note the numbers exactly and round honestly. If the honest answer is "it depends", say so: it's a great verdict.
2. **Do people actually wonder about it?** Look for evidence of real curiosity:
   - "People also ask" style questions in search results
   - Reddit, Quora or forum threads
   - news from the last 12 months, trending events, seasonal hooks (exams, winter, festivals, World Cup…)
   - viral claims doing the rounds
3. **Is our angle fresh?** Search `"<topic>" youtube`, `what if <topic>`, `why <topic>`.
   - If big channels already made the same angle, find a twist (a parallel-world test, a surprising number, a versus, a local angle) or pick another topic.
   - Never copy another channel's script, title, thumbnail or characters.
4. **Score it 1–5** on each of these, and only make it if the **total is ≥ 19/25** and no score is 1:
   - Curiosity gap: would someone stop scrolling to know the answer?
   - Relatable: everyday life or something everyone has wondered
   - Visual: can we show it in one clear, funny image?
   - Fact certainty: solid sources
   - Freshness: our angle isn't already everywhere
5. Log the format, the score and 2–3 source names in the STRATEGY.md experiment row.

## 3. Title + thumbnail = one curiosity gap
- **Title:** ask the question or tease the surprise. Don't give the answer away.
  - Use 1 CAPS word and, where possible, a number: "Why You Should NEVER Decide When ANGRY", "Is 100 km the SAME on Every Tyre?"
  - Keep it under 60 characters and honest: the video must answer it.
- **Thumbnail:** don't repeat the title. Add to it, using thumbkit's burst, big_text, arrow and emoji_burst:
  - 2–4 huge words
  - 1 BIG character with an extreme face
  - 1 hero object
  - an arrow, a "?!" sticker or a verdict stamp
  - It must show something that really happens in the video. Never fake a result.
- Shorts: keep the text in the top 45%. Long videos: put the text on the left or right third, with the face on the other side.

## 4. Sensitive topics (religion, culture, health, money)
- **Beliefs** (rebirth/7 janams, astrology, ghosts, luck):
  - Allowed only as respectful **IMAGINE** stories.
  - Say clearly that it is a belief held by many people ("In Hindu belief…"). Never mock it, and never claim a religion is true or false.
  - The science part talks only about what science can measure (memory, probability, biology).
  - No gods or holy figures as characters. No sacred symbols used as jokes.
- **Health:** general, well-sourced facts only. Never give medical advice or dosages. Add "talk to a doctor" if it's relevant.
- No politics, no tragedies or disasters for views, no fear-bait, nothing a child shouldn't see.

## 4b. SPORTS SCIENCE: real athletes (owner approved 2026-11-24)
Real, famous athletes (Ronaldo, Messi, Bolt, Babar Azam, Virat Kohli, etc.) explained with **physics, biology and stats**. Nova and Kiko narrate; the athlete appears as a **cartoon caricature**, in the video and in the thumbnail, with their real name.
- **Topics (curiosity first):**
  - "How does Ronaldo jump 2.5 m?"
  - "Why is Messi's height a superpower?"
  - "Could Bolt beat a cheetah for 30 m?"
  - "What would make Ronaldo even BETTER?" Answer this with science: age curve, recovery, sleep, sprint decline, measurable stats. No personal opinions or insults.
  - "Messi vs Ronaldo: who is faster at 30 m?" Use VS with real data only.
- **Accuracy (stricter than normal):**
  - every stat from official sources (FIFA/UEFA/league sites, ICC, World Athletics, Opta/club data via reputable outlets) or peer-reviewed sports science, with 2+ sources
  - state the date or season of each stat ("as of Nov 2026")
  - if a number is disputed or viral but unverified, say so or leave it out
  - research "every factor" behind a claim (height, muscle type, training, technique, age), not one cherry-picked reason
- **Caricature rules:**
  - recognisable by hairstyle, build, shirt number and kit colours
  - drawn respectfully in our toon style
  - **no club or sponsor logos, crests or brand marks** (plain kit colours only)
  - no photos and no traced photos
- **Never:**
  - invent quotes or dialogue for a real person (they may react with poses and expressions, but never speak lines we wrote)
  - put them in fake scenarios that could be mistaken for news (injuries, transfers, retirement, scandals)
  - show them endorsing anything
  - mock their body, family, religion or nationality
  - cover health or private-life speculation
- **Title and thumbnail:**
  - the real name plus the curiosity hook ("RONALDO'S Jump Is IMPOSSIBLE?")
  - the caricature big, plus one hero visual (jump height bar, speed gauge)
  - the claim must be answered truthfully in the video
- **Cadence:** about 2 per week to start (Short or long). Track performance against the other formats in STRATEGY.md.

## 4c. AUDIENCE SEARCHES (from YouTube Studio → Research, 2026-11-29): high priority
These are what Swirlverse viewers actually search. **"Content gap"** means YouTube says few Shorts answer it, so make those FIRST.
Rule: about **1 in every 3 Shorts** comes from this list until it is used up. Title it close to the search words, so it can rank, and keep the curiosity hook.
| Priority | Search (viewer words) | Suggested title |
|---|---|---|
| GAP ★ | universe size comparison | "How BIG Is the Universe, Really? (Size Comparison)" |
| GAP ★ | planets in our solar system | "Every Planet in Our Solar System in 60 Seconds" or "Which Planet Would Kill You FASTEST?" |
| GAP ★ | are we the universe's way of knowing itself | "Are WE the Universe Knowing ITSELF?" (Carl Sagan's idea, explained honestly: an idea, not a fact) |
| high | how fast is the universe expanding | "How FAST Is the Universe Expanding?" (Hubble constant ~67–73 km/s/Mpc; explain the Hubble tension) |
| high | what if earth spins backwards | "What If Earth Spun BACKWARDS?" (2018 climate-model study: Sahara turns green) |
| high | what if gravity kept getting stronger | "What If Gravity Kept Getting STRONGER?" |
| high | what if earth was the only planet | "What If Earth Was the ONLY Planet?" (no Jupiter shield, no Moon tides…) |
| high | what if binary planets collide | "What If Two Planets COLLIDED?" (the Theia impact made our Moon) |
| med | what would happen if the earth was flat | Short version of LONG01: "What If Earth Was FLAT? (60 s)" (search-titled) |
| med | interesting planets in the universe | "The WEIRDEST Planets Ever Found" (diamond planet 55 Cancri e, glass-rain HD 189733b…) |
| med | what happens on other planets | "What Happens to YOU on Every Planet?" |
| med | slowest things in the universe | "The SLOWEST Things in the Universe" |
Check every number with 2+ sources (NASA, ESA, peer-reviewed). Re-read Studio → Research when the owner shares new screenshots and update this table.

## 4d. LADDER + "YOU" EXTREMES (from Studio → Research outliers in our niche, 2026-12-04)
The niche outliers that beat their channel average by 20–100x share two shapes:
1. **LADDER / RANKING:** one question asked across 5–9 items, revealed one by one, with the biggest last. Examples: "How far animals can smell" (3 m → 15 km) 1.1M; "What actually rains on each planet" 20M; "How HIGH could you jump on other worlds" 1.2M.
   - Frame 0 shows the WHOLE ladder with the values hidden (blanks or "?"), so viewers stay to fill it in.
   - Every 3–4 s a new rung is revealed with a number pop and a sound. The craziest rung is last, then loop.
   - Our version: Kiko tries each rung (jumps on each planet, smells like each animal…). Nova gives the number.
2. **"YOU" EXTREMES:** a second-person, physical, high-stakes hypothetical with one giant image. Examples: "What happens if you jump into Saturn?" 951K; "What if the Earth was actually flat?" 1.5M from an 8.7K-sub channel; "Someday Earth will have rings?" 13M.
   - Title starts "What Happens If YOU…" / "How HIGH Could YOU…". Kiko is the "you" who experiences it step by step, falling, burning or floating (show it happening).
Idea seeds (check facts and our history before use):
- What rains on each planet
- How long you'd survive on each planet
- How far animals hear
- How loud animals are
- What happens if you fall into Jupiter
- What if you drilled through the Earth and jumped in
- What if Earth had rings
- How fast you'd fall on each planet
- Which animal sleeps the most (ladder)
Target: at least 1 Short per day from §4d for the next 6 days, then compare "stayed to watch" and views in STRATEGY.md.

## 5. Idea bank (examples from the owner; research before using, then add new ones)
| Format | Idea |
|---|---|
| IMAGINE | What if we really had 7 janams (rebirth)? (respectfully, see section 4) |
| IS IT TRUE / VS | Do different-size tyres travel the same 100 km? (odometer, revolutions per km, why the speedometer reads wrong with the wrong tyre size) |
| WHY / MIND HACK | Why you shouldn't make decisions when very happy or very angry |
| WHAT IF | What if humans never needed sleep? |
| IS IT TRUE / WHY | Do mosquitoes poop? (viewer suggestion 2026-11-30; females release fluid while feeding, research before using) |

More directions: why we yawn when others yawn, why time feels faster as you get older, is 5-second rule true, why onions make you cry, cold vs hot water freezing faster (Mpemba), why cats always land on feet, what if the internet stopped for a day, what if we could photosynthesise, why we can't tickle ourselves, is a dog year really 7 human years.
