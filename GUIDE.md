# Guide : German horror shorts, FORMAT 3 "dilemma" (from 2027-01-02)
Camille validated this style on 2027-01-01 ("parfait, magnifique"): EVERY new video uses it. The old formats (linear, photos) are finished.
Adult, unhealthy-looking cartoon; a killer in close-up in the very first picture; dark textured places; a countdown; survival rules; the story happens to YOU ("du"). Models, read them completely for the rhythm: `stories/*/096-minute.json`, `097-*.json`, `098-*.json`. NEVER copy their sentences, place, killer or ending.

## The story (125-185 words, 50-65 s, natural spoken German, present tense, sentences of 2 to 9 words)
1. SECOND 0: the killer is on the screen (first shot one of: mann, fern, spion with killer, fenster, lift with auf, rueckspiegel, spiegel, bett, schrank, nacken, schacht) and the first sentence says a concrete threat against YOU, 12 words maximum, with a strong sound (fx). Never a greeting, never a description.
2. Second 3-8: where you are and what time it is, then the one impossible fact.
3. The countdown starts ("zeitAn": seconds shown on the clock, 30, 60 or 90) and stops at the escape ("zeitAus"). It is the spine of the video: between both, EVERY beat makes it worse. No calm moment.
4. 1 to 3 rules ("Regel eins." with the shot regel, then a concrete order: "Licht aus."). Another person may give them (police, neighbour, call). At least one rule fails or turns against you. In one story out of three, no rules but a choice: shot frage with a/b ("Treppe oder Aufzug?").
5. The near miss: he is centimetres away (nacken, schrank, hinter near:1, griff).
6. The escape, then a twist that makes everything worse, explained by ONE clear clue (photos, a camera, a key, a note).
7. Last beat: a question to the viewer that makes people comment + "Folge mir." + one last order about THEIR home tonight. "cta": "FOLGE MIR" or a short line. Never "morgen", never "Teil 2".
At least 3 lines are spoken by other people (voices below): dialogue keeps people watching.

## Always different (checked by validate.py against the previous stories)
- killer: not one of the last 3 stories. du: not one of the last 2. First place: not one of the last 3. First shot: not one of the last 2. Clock time never the same within 25 stories. First sentence, title and last question never close to an older one.
- The 3 stories of a night have 3 killers, 3 victims, 3 places, 3 kinds of threat (at the door, already inside, on the way home, at work, in a vehicle, on holiday, a person who is not who they say they are, somebody you know...), 3 kinds of twist.
- At least 14 different shots and 2 places per story. The same shot at most 4 times.

## Limits (obligatory)
The threat is a human. No ghosts, no demons. Fear, not gore: no wound, no killing shown, no torture, nothing sexual, no suicide, no self-harm, no child in danger, no real person, real crime, brand, religion, politics or nationality. Never describe a method to hurt people. Never translate or retell an existing creator's video: invent.

## The file stories/queue/NNN-slug.json
`{"title","night":N,"format":"dilemma","rate":"+8%","clock":"HH:MM:SS","killer":"...","du":"...","beats":[[voice,text,shot,{options}],...],"caption"}`
- `*word` = red. Every other group gets its yellow word alone. `shown{spoken}` = other pronunciation. Write times in letters.
- title: max 60 characters, the threat itself. caption: "Nacht N: " + situation in one sentence + emoji + question, new line, exactly 5 hashtags.
- Voices: N narrator; P man (police, calm); F woman; V man 2; K old woman; O old woman 2; D deep distorted voice (the killer speaks); M distorted woman (female killer speaks); R voice on the phone/radio. Never C or L (English).
- Options of every beat: fx, gap (silence before, max 0.5), cuts [[shot,{options}],...] (the beat is split in equal parts; obligatory from 9 words on), ort (stays until the next ort), jump "HH:MM:SS" (the clock jumps), zeitAn, zeitAus, cta.
- fx: hit, knock, door, lock, creak, steps, chain, breath, heart, vib, ring, bell, ding, rule, glass, siren, static, lamp, drip, lull, rew.

## Catalogue (drawn and checked; use only this)
KILLER: mann (greasy long hair), alte (old lady, pearls), kurier (red cap, parcels), nachbar (glasses, tie), schwester (false nurse), puppe (white porcelain mask, black hood), koch (cook). The killer must fit the story.
DU (victim): du (woman, brown hair), tom (beard, check shirt), lea (red bun, glasses), ayo (curly hair, yellow hoodie), oma, opa.
WER (other people): alt and frau (police), sani (emergency doctor), fahrer, wache (security), kollegin, oma, opa, tom, lea, ayo, du.
ORT: wohnzimmer, schlafzimmer, kueche, bad, flur, treppenhaus, keller, aufzug, dachboden, hausaussen, strasse, haltestelle, bahn, parkhaus, tankstelle, laden, buero, hotel, krankenhaus, wald, zelt.
SHOTS with the killer: mann {smile 0-1} close-up · fern {nah:1, dx, arm:1} full body in the place · hinter {near 0-1} behind you · nacken breath on your neck · flur {who:1} at the end of the corridor · spion {killer:"kurier"} · fenster (outside, hand on the glass; leer:1 = nobody) · schrank seen through the slats · bett under the bed (leer:1 = photos) · spiegel behind you in the mirror (leer:1) · rueckspiegel on the back seat (leer:1) · lenkrad {who:1} on the road · lift {nr, auf:1} doors open on him (leer:1) · schacht looking down the stairwell (leer:1) · dunkel {smile:1} only eyes · rennen {who:1} you run, he follows · griff his hand on your shoulder · kamera {who:1, wer, txt} surveillance picture · schatten feet under the door · fuesse bare feet.
SHOTS with people: du {open, look:[x,y], spricht:1 when YOU speak} · person {wer, zweite, smile, wide, brow, sweat, look} (mouth moves when the voice is not N) · spion {wer} or nothing = two police officers · polizist, block ("NICHT UMDREHEN"), funk (only for police at the door) · augen {wer} the killer reflected in the eyes · raus {wer} somebody pulls you out.
OBJECTS AND PLACES: ort {dunkel:1} · tuer {nr, klinke:1 handle moves, zu:1 slams, schloss:1 key turns} · kette {auf:1} · leer (open window) · fotos (11 photos of you asleep) · handy {msg, name} (msg: lines with |, 22 characters per line, 3 lines) · anruf {name} · zettel {txt with |, rot:1} · ding {was}: schluessel, paket, puppe, tassen, zahnbuersten, radio, babyfon, koffer, schuhe, wecker, brille, sicherung · rad (bicycle) · zeit {txt:"1:00", wort:"MINUTE"} · regel {n} · frage {a,b}.
- The picture shows exactly what is said at that moment. If it does not exist here, change the sentence. In one sentence, never more than one new idea.
