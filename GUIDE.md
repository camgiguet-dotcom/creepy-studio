# Guide : German interactive horror shorts ("Nacht N")
Models: stories/done/001, 003, 004 and 005-007 (done or queue). Read them completely before writing. All text in natural spoken German, "du", present tense, sentences of 3 to 9 words. 195-235 words (dialogue voices are slow), 70-82 s.

## Structure (never change)
1. FIRST the clock ("Es ist *3:33{drei Uhr dreiunddreißig} nachts."), then the anomaly, then a scary notification or message. Within 6 seconds the viewer must be hooked. Include one line of doubt ("Du denkst, das ist ein Scherz. Aber im selben Moment ...").
2. An ally or an app gives ONE fair clue. 3. Choice 1: wrong option first -> short cold sentence spoken by the app/monster linked to the story -> "*Du *bist *tot." -> explanation -> "Regel Nummer eins: ..." -> "Wir *spulen *zurück." -> right option. 4. Choice 2, same pattern, no rule. 5. Morning, "Du hast *überlebt." 6. A cold, everyday last message that terrifies at once. 7. end1 "Wie oft bist du gestorben?" then end2: a creepy teaser for the next night and a call to follow, e.g. "Was passiert in der nächsten Nacht? Folge mir, wenn du es wissen willst." (x.cta = short uppercase line, e.g. "FOLGE FÜR NACHT N+1"). Never say "morgen". The teaser stays vague: it never reveals or hints at the next story, which is a completely different one.
The right answer must always be deducible. No empty pauses (gap <= 0.35). The monster stays calm until the death. No blood, no gore, nothing sexual, no suicide, no real persons or brands, no harm to children shown.

## Every video stands alone (obligatory, from Nacht 17)
Inside a video: ONE clear thread from the first second to the last (one situation, one danger, one monster, clue -> choices -> survival -> last message, all linked).
Between videos: NO link, NO saga. Each video is a complete, independent story, solved by the end. Never refer to an earlier night, never reuse "Der Andere", the double, the replaced face/voice/badge or any recurring mystery, never plant clues for a later video. "Nacht N" is only the episode number. The last message chills, but it belongs to THIS story only. Only the final call (step 7) teases "the next night", without saying anything about it.

## Subjects: what works in this genre
Everyday situations that go wrong at night: a delivery, a children's game, an app or official alert, public transport, a ride, cameras, a holiday rental, a phone assistant, a door, a neighbour, an unknown tag. Use this kind of premise, but the plot, characters, monster, clue, choices, deaths, rules, dialogue and ending must be our own. Never translate, paraphrase or retell an existing creator's video. Never repeat a subject, rule or ending already in stories/done or stories/queue.

## Format
Look at scripts/validate.py and src/Video.jsx. Beat = [voice, text, shot, options]. `*word` = red, `shown{spoken}` = different pronunciation. Voices: N narrator, C app, K Frau Krause, O grandma, L friend, V man, R radio, D double, M female monster. Options: place, z (zoom 0-2), fx, gap, choice+id, chip [A,B,index], rule [1,line1,line2], rewind, jump "HH:MM:SS", cta, plus the options of each shot (read its code in src/shots.jsx).
One idea = one shot that shows EXACTLY what is said; change shot every 1-2 s. chat: who, n 0 (typing) / 2 (message), msg with | line breaks (max 30 characters per line). Choice text lines max 20 characters, buttons max 12.
Existing shots cover: living room, bedroom, hall, bathroom, closet, kitchen, stairs, shop, snow street, phone, doorbell camera, night camera, key, shoes/feet, ID card, police officer, boss, Krause, calendar, photo, babyphone, radio, coat, mirror...
You may add new shots only in src/extra.jsx (flat vector SVG, dark violet, rim light, same characters; export them in EXTRA). Never edit the other source files. If you add shots: `npm ci`, `npx remotion browser ensure`, `npx remotion bundle src/index.jsx --out-dir out/bundle`, render stills and LOOK at them. If that is impossible in your environment, use only existing shots.

## Lessons from the first test (obligatory)
- The picture must SHOW the key object of the story (the red band, the desk, the salt). If no existing shot shows it, draw it in src/extra.jsx and look at the stills. Never reuse a shot that shows something else (no mannequin aisle in a flat, no hero under the bed for a typing sound). No key object drawable -> choose another story that existing shots can show.
- Same shot at most 8 times (chat 14); hall + intruder + bed together at most 11.
- Message lines: 30 characters maximum. The written message and the spoken line must say the same thing.
- Wrong option always FIRST in the choice. Scary, not funny: the monster never jokes. The cold line before each death is short.
- The clue for choice 2 is given before choice 1. Explain each death in one sentence.
