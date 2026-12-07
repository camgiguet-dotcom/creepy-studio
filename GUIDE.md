# Guide : German realistic horror shorts ("Nacht N") — FORMAT 2 (from 2026-12-08)
Model: stories/drafts/020-mitgelesen.json (read it completely before writing). Set "format":"linear". NO choices, NO deaths, NO rules, NO rewind, NO "Wie oft bist du gestorben". All text in natural spoken German, "du", present tense, sentences of 3 to 9 words. 140-160 words, 53-60 s. Goal: maximum retention.

## Structure (never change)
1. Second 0-3: FIRST the clock ("Es ist *2:47{zwei Uhr siebenundvierzig} nachts."), and in the SAME first beat or the second one the danger: a short realistic notification/message that is instantly wrong (fx vib or ding). The viewer must understand in 3 seconds that something is off.
2. Escalation, 8-12 beats: each beat makes it worse (a new message, a sound, a light, a step, an object moved). No calm moment. Plant ONE small clue early that the viewer can notice.
3. Resolution in the last 15 s: "Woher weiß er ...?" -> the realistic explanation the viewer did not expect but that is logical with the clue (e.g. a linked device, a shared location, a spare key, an old phone, a baby monitor app). The viewer must think: "this could happen to ME tonight".
4. A last cold message that chills at once (one line).
5. Last beat: end2 with a short question + follow call, e.g. "Hättest du es gemerkt? Folge mir für Nacht N+1." (x.cta = short uppercase line linked to the story, e.g. "PRÜF DEINE GERÄTE"). Never say "morgen".

## Realism (obligatory)
- Everyday life of a German adult (target: 25-45): phone, messenger chat, partner, family group, neighbour, parcel, doorbell, car, babysitter app, smart home, work, flat, stairwell. Real features only (read receipts, "online", linked devices, location sharing, voice messages, doorbell camera, spare key...). No invented magic apps, no ghosts, no monsters, no supernatural.
- The threat is a human (stranger, ex, neighbour, someone who got access). Never show a face: use the silhouette shots (shadow, doorShadow, laptop with who:1).
- Must be logical: explain in ONE sentence why it happened. If you cannot, choose another story.
- Never name real brands or apps ("Messenger", "Chat", not a brand). No blood, no gore, nothing sexual, no suicide, no harm to children shown, no real persons.
- Each video is a complete, independent story. No link between videos.

## Shots for FORMAT 2 (src/real.jsx) — use THESE, not the old cartoon shots
- lockscreen: phone lock screen with a notification. {who, avatar, msg (one line)}. Use for the very first beat.
- phone: realistic messenger. {who, avatar, msg "line|line" (max 30 chars/line), me:1 = message sent by you (green, right), n:0 = "schreibt …" typing, info:[rows] = linked devices screen (a row containing "aktiv" turns red), since: red line under info}. Earlier messages of the same contact stay visible above automatically.
- call: phone call screen. {who ("110"), status, whisper:1}.
- bedTop: bed seen from above, you + partner asleep, your phone lit. {dark:1 phone off, empty:1 partner side empty, vib:1 shake}.
- profile: your face in profile lit by the phone. {scared:1}.
- stairsDown: stairs seen from the top, light below. {empty:1 = no shadow; default a human shadow climbs}.
- doorGap: closed bedroom door, light under it, shadows of two feet appear. {handle:1 the handle moves}.
- living: dark living room, laptop glowing. {who:1 hooded silhouette at the laptop, lamp:1 a light goes on}.
- peephole: fish-eye view through the door viewer, a silhouette outside. {who:0 nobody}.
- street: window at night, streetlamp, small silhouette outside. {who:0, car:1}.
- black: black frame (cut).
The clock HUD is hidden automatically on phone/lockscreen/call (the phone shows the time). Every scene must be coherent with the text (who is where, which room). If a scene you need does not exist, add it in src/extra.jsx in the same style (dark, light sources, silhouettes without faces, subjects above y=1250).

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
