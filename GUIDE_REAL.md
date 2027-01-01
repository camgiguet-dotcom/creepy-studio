# Guide : German REALISTIC horror shorts (format "real", from 2027-01-01)
Camille: "it must look really real, real people, not imagined characters; people must say to themselves: this is real. And it must be scary." The old cartoon format (GUIDE.md, src/shots.jsx) is STOPPED: 57 % of viewers swiped away at the first picture.
Models, read them completely: `stories/drafts/096-polizei.json` (story) and `real/shots/096-polizei.json` (pictures), with the sheet `real/planches/096-polizei.jpg`. Copy the rhythm, NEVER the plot.

## The story (40-50 s, 105-150 words, natural spoken German, "du", present tense, sentences of 2 to 10 words)
1. First sentence = an ordinary situation that everybody knows, already wrong: "Die Polizei steht vor deiner Tür. Du hast sie nicht gerufen." One loud sound (fx), two pictures.
2. A tiny detail does not fit (a look, a trembling hand, a shoe, a wrong name). The viewer understands the danger BEFORE "you".
3. It gets worse with every sentence. Another person speaks (voices P, V, F, K) in short, polite, normal sentences: that is what frightens.
4. The turn: the danger is not where you thought. Explained in one or two sentences, logical, possible tonight in any German flat.
5. Last cold fact (one short sentence: "Das Foto ist elf Tage alt."), then one question about THIS story + "Folge mir".
- Everyday places: front door, stairwell, lift, car park, petrol station, night bus, hotel, holiday flat, lake, office at night, hospital corridor, cellar, parcel service, craftsman, neighbour, taxi, flat viewing, babysitter, delivery, motorway rest area. The 3 stories of a day: 3 different places, 3 different threats, 3 different explanations.
- No ghosts, no monsters, no magic. The threat is a human being, or something hidden that is explained.
- Never: blood, wounds, weapons in use, sexual content, suicide, children in danger, real persons, real criminal cases, real brands, political or religious subjects, a nationality or origin as a threat.
- It is fiction: never write "wahre Geschichte", never use #wahregeschichte, never imitate a news report or an official warning.
- Never repeat a plot, first sentence, explanation or last sentence of stories/done. Original, never a retelling of somebody else's video.

## The pictures: real/shots/<NNN-slug>.json
`{"seed":1,"cast":{"OLD":"..."},"shots":{"name":"English prompt with {OLD}"}}` : 14 to 16 pictures per story.
- "cast": one very precise sentence per person (age, hair, beard, face, clothes, colours), always reused with {NAME}: that keeps the same face. Ordinary faces, never models. Adults only.
- Write what a PHONE would really photograph: place, distance, light source, what is sharp, what is hidden. First person view, peephole, doorbell camera, security camera, zoomed phone photo through a window, over the shoulder, hands, feet, doors, dark corridors. "You" are seen only from behind, or hands, or not at all.
- The first picture is a human face or a figure that looks straight at the viewer.
- What frightens is half hidden: a figure at the end of a corridor, a hand on a door frame, feet under a curtain, a face in a dark window. Never a grimace, never a monster, never blood.
- Text inside a picture: 3 words maximum, in "quotation marks", once per story at most.
- One subject per picture, no crowd, at most 2 people, hands simple.

## The montage: stories/queue/<NNN-slug>.json
`{"title","night":N,"format":"real","rate":"+5%","clock":"HH:MM:SS","images":"NNN-slug","beats":[[voice,text,picture,options],...],"caption"}`
- Voices: N narrator, P calm man (policeman, caretaker), V younger man, F woman, K older woman. `*word` = red, 5 to 7 times per story.
- Options: `f:[x%,y%,zoom start,zoom end]` (point of interest; zoom 1 to 2.2; vary wide / close), `cam`: "hand" (default), "foto" (phone photo), "still" (peephole), "cctv" (security camera, with `label`), `flicker:1` (bad lamp), `fx`: knock, door, lock, creak, steps, hit, breath, heart, vib, ring, ding, static, bell, glass. `gap` up to 0.4 before an important sentence. `cuts:[["picture",{options}],...]` = more pictures in the same sentence.
- A new picture or a new framing every 1.5 to 3 seconds. Use "hit" at most 4 times. Last beat: `cta:"FOLGE MIR"`.
- The picture shows exactly what is said.
- title: the situation, 60 characters maximum, no question, no "Nacht N". caption: starts with "Nacht N: ", one short sentence, an emoji, one question, exactly 5 hashtags.

## Order of work
1. Write the real/shots files of the 3 stories, one commit, push. The Action "images" makes them (about 15 to 45 minutes) and commits `real/planches/<NNN-slug>.jpg`.
2. `git pull` every 2 minutes. OPEN each sheet with Read and judge severely: does it look like a real photo? same face everywhere? hands, eyes, text correct? does it frighten? Nothing sexual, no child in danger, no blood.
3. For bad pictures: rewrite the prompt, set `"todo":["name",...]` and a new `"seed"`, push, wait, look again. Two rounds at most, then replace the picture in the story by a good one.
4. Only then write the stories, `python3 scripts/validate.py stories/queue/*.json`, one single push.
