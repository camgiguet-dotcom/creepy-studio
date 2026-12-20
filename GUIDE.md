# Guide : German realistic horror shorts ("Nacht N") — FORMAT 2 (from 2026-12-08)
Model: stories/drafts/modele-varie.json (read it completely: rhythm, variety of pictures, resolution; NEVER copy its opening, place or subject). Set "format":"linear". NO choices, NO deaths, NO rules, NO rewind, NO "Wie oft bist du gestorben". All text in natural spoken German, "du", present tense, sentences of 3 to 9 words. 140-160 words, 53-60 s. Goal: maximum retention.

## Structure (never change)
1. OPENING (Camille 2026-12-20: "it is always the same beginning, it must ALWAYS be different"). Nacht 51-59 all started word for word with "Es ist 2:31 nachts. Dein Handy vibriert." on the same bed. Never again. validate.py compares each story with all the previous ones (scripts/variety.py) and refuses repeated openings.
   - Every story has a root field "opening", one of the 12 types below. A type cannot come back before 5 other stories. The 3 stories of a day have 3 different types, 3 different first shots, 3 different places, 3 different times of day.
   - What stays the same because it works: something wrong in the very first sentence (12 words maximum), spoken at once over a scene that moves, two pictures in that sentence (cuts), a strong sound in the first 2 beats, and by beat 2 or 3 the one fact that makes it impossible. Never bigNotif (frozen lock screen) at the start: it cut the retention in half.
   - The 12 types (the examples show the idea; write your own sentence, never copy them):
     klopfen: someone is at the door (knock, doorGap, peephole, krause) "Es klopft. Drei Mal. Dann geht der *Schlüssel."
     stimme: a voice speaks first, before the narrator (V/K/O/R on call, outside, krause, radio) K: "Mach nicht *auf. Das bin nicht *ich."
     gegenstand: one object is wrong (sink, keys, coat, bon, photo, kitchen, trash, wecker) "In deinem Bad stehen *zwei Zahnbürsten."
     kamera: a camera or a screen shows it (cam, tv, laptop, living) "Deine Kamera zeigt *jemanden. Auf *deinem Sofa."
     heimweg: outside, street, car, snow (snow, street, outside, run) "Seit der Haltestelle hörst du *Schritte."
     arbeit: office, shop, night shift (desk, store, list, run) "Du bist allein im Büro. Der *Aufzug kommt."
     treppenhaus: stairs, cellar, lift, attic (keller, stairsDown, shadow, well) "Im Keller brennt *Licht. In *deinem Abteil."
     fenster: you look out or someone looks in (street, sofaBack, wave, leave) "Gegenüber steht ein Mann. Er *zählt deine Fenster."
     morgen: daylight, breakfast, the discovery (morning, kitchen, dinner, leave, sink) "Sonntagmorgen. Der Kaffee ist schon *gekocht."
     geraeusch: only a sound (feet4, doorShadow, under, toes, bed) "Unter deinem Bett *klingelt etwas."
     behauptung: a fact that hurts, said flatly (lie, keys, coat, living) "Seit drei Wochen wohnt jemand in deinem *Gästezimmer."
     handy: the phone (bed2, sofa, lie, call), the ONLY type where "Dein Handy vibriert" is allowed
   - "Es ist X Uhr" may open at most one story out of 5, and the same clock time never comes back within 25 stories. Use the whole day: 6:40, 13:15, 18:20, 21:47, 23:58..., not always 2 or 3 o'clock in the night.
2. Escalation, 8-12 beats: each beat makes it worse (a new message, a sound, a light, a step, an object moved). No calm moment. Plant ONE small clue early that the viewer can notice.
3. Resolution in the last 15 s: "Woher weiß er ...?" -> the realistic explanation the viewer did not expect but that is logical with the clue (e.g. a linked device, a shared location, a spare key, an old phone, a baby monitor app). The viewer must think: "this could happen to ME tonight".
4. A last cold message that chills at once (one line).
5. Last beat: end2 with a concrete question that makes people comment (a choice, e.g. "Würdest du dich umdrehen? Ja oder nein?") + follow call "Folge mir für die nächste Nacht." The question is about THIS story and never the same first words as in the last 6 stories (not always "Hättest du es gemerkt?" / "Würdest du aufmachen?") (x.cta = short uppercase line linked to the story, e.g. "PRÜF DEINE GERÄTE"). Never say "morgen".

## Realism (obligatory)
- Everyday life of a German adult (target: 25-45): phone, messenger chat, partner, family group, neighbour, parcel, doorbell, car, babysitter app, smart home, work, flat, stairwell. Real features only (read receipts, "online", linked devices, location sharing, voice messages, doorbell camera, spare key...). No invented magic apps, no ghosts, no monsters, no supernatural.
- The threat is a human (stranger, ex, neighbour, someone who got access). Never show a face: use the silhouette shots (shadow, doorShadow, laptop with who:1).
- Must be logical: explain in ONE sentence why it happened. If you cannot, choose another story.
- Never name real brands or apps ("Messenger", "Chat", not a brand). No blood, no gore, nothing sexual, no suicide, no harm to children shown, no real persons.
- Each video is a complete, independent story. No link between videos.

## Pictures for FORMAT 2 (Camille, 2026-12-20: always different; checked by validate.py)
Measured: the hero's scared face was 5-10 % of the pictures in Nacht 1-19, but 35-48 % since Nacht 21, always in the SCHLAFZIMMER. Every video looked the same.
- One picture per second: every beat of 6 words or more needs "cuts": [[shot,{options}],...]. The beat is split in equal parts: its own shot, then each cut. A cut inherits the options of its beat.
- Show the PLACE, the OBJECT, the THREAT. The close-up of the face (face, mute, profile) is at most 20 % of the pictures and never twice in a row: keep it for the 3-4 strongest moments.
- Phone screens (chat, phone, lockscreen, call) at most 25 %. Many stories need no phone at all.
- At least 14 different shots and at least 2 places per story ("place" changes when the hero moves). Not more than 60 % of the shots of the previous story.
- Every picture must match the text. If the hero is in the cellar, do not show him on his sofa. If he lives alone: bed2 with empty:1, never sleeper; bedTop only with solo:1 (and not more than once in 8 stories).
- lockscreen always with who and msg. phone with info:[...] needs "head" = the title of the list (e.g. "SCHLÜSSELLISTE", "VERKNÜPFTE GERÄTE").
- Catalogue (checked on 2026-12-20, all look good): HOME sofa, sofaBack (hero from behind, city window), living (who:1 = silhouette at the laptop), kitchen, hall (shadow:1), bath, sink (two toothbrushes), mirror, bed, bed2, lie (asleep), under (under the bed), closet (seen through the slats), sit2 (from behind in front of the TV), tv, morning (daylight, broken mirror), leave (city at sunrise), dinner. DOOR AND STAIRS knock, doorGap (feet, light), doorShadow, feet4 (several feet), peephole (silhouette), slip (under the door), outside (hero from behind at the front door), stairsDown (empty:1), shadow (empty:1), keller (13 compartments), well (looking down the stairwell), key (turning the lock), keys (h:1 in the hand). OUTSIDE AND WORK snow (in front of the house), street (car:1), wave (hero at the window, seen from outside), run (corridor, exit), store (shop with dummies), list (inventory of dummies only), desk, laptop (who:1). OBJECTS coat, bon (receipt), photo, trash, cal (advent calendar), wecker, radio (walkie-talkie), baby (baby monitor), sw (light switch, on:0/1), heart, ausweis, friends (polaroid). PEOPLE krause (old neighbour), cop, silhouettes. CAMERA cam with m:"full" (never dark:1, almost black).
- Never the monster shots (nanny, stairs, grin, intruder, hornhall, behind, manq, compare, breath5): the threat is a human silhouette.
- You may draw ONE new shot per day in src/extra.jsx when a story needs an object or a place that does not exist (flat SVG, same style, subject above y=1150), then look at the still.

## Voices
N narrator; V = male message voice (Christoph), K/O female message voices, R = device/system notices (German). Do NOT use C (English voice mispronounces German).

## Numbering
Next night number = highest number found in stories/done, stories/queue AND stories/drafts, plus 1.

## Subjects
- Vary the kind of threat too. Already used far too often: a stranger who writes, a spare or copied key, "Du wohnst allein", a man at the door at 3 a.m., final message "Danke für ..." or "Ich bin schon da". The 3 stories of a day have 3 different kinds of explanation (technical, a person you know, a mistake of yours, a job or service, the building, the past of the flat...).
Never repeat a subject or ending already in stories/done, stories/queue or stories/drafts. Never translate, paraphrase or retell an existing creator's video.

## Format
Look at scripts/validate.py and src/Video.jsx. Beat = [voice, text, shot, options]. `*word` = red, `shown{spoken}` = different pronunciation. Voices: N narrator, C app, K Frau Krause, O grandma, L friend, V man, R radio, D double, M female monster. Options: place, z (zoom 0-2), fx, gap, choice+id, chip [A,B,index], rule [1,line1,line2], rewind, jump "HH:MM:SS", cta, plus the options of each shot (read its code in src/shots.jsx).
One idea = one shot that shows EXACTLY what is said; change shot every 1-2 s. chat: who, n 0 (typing) / 2 (message), msg with | line breaks (max 30 characters per line). Choice text lines max 20 characters, buttons max 12.
Existing shots cover (realistic ones: chat, face, bed, laptop, shadow, doorShadow, cam, peep, cop, kitchen, hall, sofa, morning...): living room, bedroom, hall, bathroom, closet, kitchen, stairs, shop, snow street, phone, doorbell camera, night camera, key, shoes/feet, ID card, police officer, boss, Krause, calendar, photo, babyphone, radio, coat, mirror...
You may add new shots only in src/extra.jsx (flat vector SVG, dark violet, rim light, same characters; export them in EXTRA). Never edit the other source files. If you add shots: `npm ci`, `npx remotion browser ensure`, `npx remotion bundle src/index.jsx --out-dir out/bundle`, render stills and LOOK at them. If that is impossible in your environment, use only existing shots.

## Lessons (obligatory)
- The picture must SHOW what is said. If no shot shows it, draw it in src/extra.jsx (flat SVG, keep subjects above y=1150 because subtitles cover the bottom) and look at the stills.
- Same shot at most 5 times (chat 12). Change shot every 1.5-2.5 s.
- Message lines: 30 characters maximum. The written message and the spoken line must say the same thing.
- Scary, not funny. Short sentences. No empty pauses (gap <= 0.35).

## Caption and numbers (STATS 2026-12-15, replaces 2026-12-09)
- The night number is back: caption starts with "Nacht N: " (N = "night") then the situation in ONE short sentence (not the quoted message), an emoji, a concrete question, exactly 5 hashtags. The YouTube title becomes "Nacht N: <title> 🌙 Überlebst du?" automatically. Videos with "Nacht N" had 5x more views than the quoted-message titles.
- Example: "Nacht 24: Dein Ex lädt Fotos in euer Album hoch. Alle aus deiner Wohnung. 📸 Hättest du es gemerkt?\n#horror #gruselgeschichte #creepypasta #horrorstory #wahregeschichte"
