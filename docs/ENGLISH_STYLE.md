# 영어 대본 쓰는 법 (English script guide)

The channels grow with English-speaking viewers first; Korean viewers get subtitles and a Korean dub.
So the English is **rewritten for a native listener**, not translated word for word, while every line keeps the meaning, facts and hedges of the Korean line it sits on.

## Rules
1. One English line per Korean line, in the same order (the picture changes with the line). `python -m bilingual lines longform <name>` prints them; captions, card titles, map labels and sources are mixed in with narration.
2. It is spoken aloud. Short, plain sentences, contractions, active voice, present or past as the story needs, but do not switch inside a scene. Read each line aloud. No em dashes; use commas and full stops.
3. Length: a narration line should take about as long as the Korean one. Aim for 1.6 to 2.2 English characters per Korean character. On-screen labels must be SHORT (a map pin is one or two words, a card title at most 28 characters, a "big" text at most 24, its sub line at most 45).
4. Open like a storyteller: the first three lines must make a stranger want the fourth. No "In this video", no "Hello everyone".
5. Never add a fact, number or quotation. Keep "it is said", "about", "one later book says". If the Korean says a scene is a guess, so does the English.
6. Names use the usual English spelling (Avicenna-style exonyms only when they are the common ones). Give a Korean, Japanese or Arabic term a short gloss the first time if the Korean line does so or an outsider would be lost, without making the line much longer.
7. Numbers in narration: write years as digits (1021), small numbers as words. Write out what a voice would stumble on ("7,000" is fine, "km" is "kilometers"). Convert units only when the Korean does not depend on them; Korean traditional units get the meaning, not the unit.
8. Confucian or classical lines are our own translation from the public-domain original. Never copy a published translation. Name the source in English (Analects, 2.18).
9. Straight quotes only. `<` and `>` are not allowed anywhere. No Hangul. A line break inside a caption is written as backslash n.
10. Avoid AI-sounding filler: "delve", "testament to", "a tapestry of", "little did he know", "it wasn't just X, it was Y".

## File (`longform/en/<name>.txt`)
```
[title] Up to 70 characters. What a stranger would click: the person's odd situation, then the name.
[description]
Two or three hook sentences.

A quotation line and one question to the viewer.

{chapters}

Notes on sources and what is reconstructed (same as the Korean description).
Map data: Natural Earth (public domain). Borders are modern.
Pictures and music made for this channel. AI voice narration.
[tags] comma separated, 5 to 8, in English
[lines]
one English line per Korean line
```
Shorts use `shorts_factory/content/en/<id>.txt`: only `[title]`, `[tags]` and `[lines]`. The `*stress*` marks stay, on the English words that carry the weight. Any word painted inside a custom scene must be added to `SIGNS` in `shorts_factory/props.py`.
Health topics use `health/en/<topic>.txt` (`[title]`, `[tags]`, `[lines]`). Keep every warning sign, number and "talk to a doctor" line exactly as strong as the Korean.

Then `python -m bilingual stamp longform <name>` and `python -m bilingual check longform <name>`.
