# Guide : German realistic horror shorts ("Nacht N") — FORMAT 2 (from 2026-12-08)
Model: stories/drafts/020-mitgelesen.json (read it completely before writing). Set "format":"linear". NO choices, NO deaths, NO rules, NO rewind, NO "Wie oft bist du gestorben". All text in natural spoken German, "du", present tense, sentences of 3 to 9 words. 140-160 words, 53-60 s. Goal: maximum retention.

## Structure (never change)
1. HOOK, FRAME 0 (Camille 2026-12-09, most important rule): the FIRST beat is ALWAYS the shot "bigNotif" = the hero's phone in his hand, lock screen with ONE big notification that is instantly scary, readable from the very first frame (it is the TikTok cover). Options: "who" (sender, e.g. "Unbekannt", "Mama", "Du (eigene Nummer)", "Türkamera"), "msg" (2 short lines with |, max 30 characters each), "time" ("3:12", same as clock), "day" ("Mittwoch, 9. Dezember"), "fx":"ding" or "vib", "place", and "cuts":[["face",{"light":"#9fc4ff","scared":1}]]. The voice of the sender (V, K, O or R) READS the message as the very first words of the video. NEVER start with "Es ist ... nachts" (the clock is already shown at the top of the screen). Beat 2 = the one fact that makes it impossible (e.g. "Die Nachricht kommt von deiner eigenen Nummer." / "Du wohnst allein."), also on bigNotif or chat. The message must speak to the viewer ("du") and be specific and new: e.g. "Dreh dich nicht um. Ich stehe hinter dir." / "Warum schläfst du mit Licht im Flur?" / "Deine Tochter hat mir aufgemacht." Never reuse a hook message already used in stories/done.
2. Escalation, 8-12 beats: each beat makes it worse (a new message, a sound, a light, a step, an object moved). No calm moment. Plant ONE small clue early that the viewer can notice.
3. Resolution in the last 15 s: "Woher weiß er ...?" -> the realistic explanation the viewer did not expect but that is logical with the clue (e.g. a linked device, a shared location, a spare key, an old phone, a baby monitor app). The viewer must think: "this could happen to ME tonight".
4. A last cold message that chills at once (one line).
5. Last beat: end2 with a concrete question that makes people comment (a choice, e.g. "Würdest du dich umdrehen? Ja oder nein?") + follow call "Folge mir für die nächste Nacht." (x.cta = short uppercase line linked to the story, e.g. "PRÜF DEINE GERÄTE"). Never say "morgen".

## Realism (obligatory)
- Everyday life of a German adult (target: 25-45): phone, messenger chat, partner, family group, neighbour, parcel, doorbell, car, babysitter app, smart home, work, flat, stairwell. Real features only (read receipts, "online", linked devices, location sharing, voice messages, doorbell camera, spare key...). No invented magic apps, no ghosts, no monsters, no supernatural.
- The threat is a human (stranger, ex, neighbour, someone who got access). Never show a face: use the silhouette shots (shadow, doorShadow, laptop with who:1).
- Must be logical: explain in ONE sentence why it happened. If you cannot, choose another story.
- Never name real brands or apps ("Messenger", "Chat", not a brand). No blood, no gore, nothing sexual, no suicide, no harm to children shown, no real persons.
- Each video is a complete, independent story. No link between videos.

## Pictures for FORMAT 2 (Camille, 2026-12-07): our hero characters, fast cuts
- Keep the hero and the characters of the old shots (black head, turquoise jacket). The hero must be SEEN often (face, bed2, hall, mute...).
- ONE IMAGE PER SECOND MAXIMUM: every beat of 6 words or more needs "cuts": [[shot,{options}],...]. The beat is split in equal parts: first the beat's own shot, then each cut. Alternate: what is said / the hero's reaction (face scared) / the threat. Example: ["N","Aber Jonas liegt neben dir. Er schläft.","bed2",{"up":1,"scared":1,"cuts":[["sleeper",{}]]}].
- Useful shots: bed2 (couple in bed: sleep:1 both asleep, phone:1 + vib:1 phone on the nightstand, up:1 hero sits up with phone, shake:1 hero shakes the partner, empty:1 partner gone), sleeper (partner asleep close-up), chat (message on the phone: who, n:0 typing / n:2 + msg), face (hero; light "#9fc4ff" = lit by the phone, scared:1), mute, heart, cop, shadow (silhouette on stairs; empty:1 = only the light below), feet4 (light under the door, feet), doorShadow, laptop (who:1 silhouette at the laptop), desk, hall, kitchen, sofa, peep, cam, knock, sw, toes, morning, phone (only for screens like info:[linked devices] / since).
- Every picture must match the text and stay coherent (who is where). Never the monster shots (nanny, stairs, grin, intruder, hornhall, behind, manq): the threat is a human silhouette.

## Voices
N narrator; V = male message voice (Christoph), K/O female message voices, R = device/system notices (German). Do NOT use C (English voice mispronounces German).

## Numbering
Next night number = highest number found in stories/done, stories/queue AND stories/drafts, plus 1.

## Subjects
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

## Caption and numbers (Camille 2026-12-09)
- The night number is NEVER shown or said at the start (no "Nacht N" on screen, not at the start of the caption): new viewers must not think they missed episodes.
- caption = the hook message in quotes + one short line + a concrete question to comment + exactly 5 hashtags. Example: "„Dreh dich nicht um. Ich stehe hinter dir.“ Die Nachricht kam von deiner eigenen Nummer. 📱 Würdest du dich umdrehen? #horror #gruselgeschichte #creepypasta #horrorstory #wahregeschichte"
