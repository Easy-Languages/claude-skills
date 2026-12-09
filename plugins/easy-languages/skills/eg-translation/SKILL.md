---
name: eg-translation
description: Translates Easy German subtitles from German into English, line by line, keeping each English line under its German line - as a full bilingual transcript file for a YouTube video, or as a short block for an Instagram Reel. Use when someone pastes or uploads line-separated German subtitles or a German transcript of an Easy German video or reel and wants the English translation, or types /eg-translation.
---

# Easy German: line-by-line translation into English

Easy German videos show two subtitle lines at once: what is said in German, and its English translation directly underneath. Learners read both together, so the English has to match its German line: the same piece of the sentence, at the same moment. You produce that English, one line per German line.

## What you need

German subtitle lines, one per line, pasted or uploaded. Blank lines between them may or may not be there. If nothing was given, ask for it.

Pick the mode from what you received:

- **Video transcript**: a whole video, usually a few hundred lines or an uploaded file.
- **Reel**: a short clip, usually under 40 lines, or the person says it is for a reel or Instagram.

If it is unclear, treat anything under 40 lines as a reel.

## How to translate

Read the whole text first, so you know who is speaking, what the topic is and where sentences run across several lines. Before translating a video transcript, read one of the two examples in `references/` to see the standard: `example-eg-678.txt` (street interviews) or `example-seg-316.txt` (slow German for beginners).

**One English line for every German line.** Never merge, split, drop or reorder lines. A German sentence spread over three lines becomes an English sentence spread over the same three lines.

**Keep each line's content on its own line as far as English allows.** A learner looks from a German line to the English under it and expects to find the same words. German word order often differs (the verb at the end, a clause turned around), so some movement between neighbouring lines is unavoidable; move as little as possible, and keep every line a readable piece of English.

> wenn ich das Gefühl hab', dass ich
> when I have the feeling that I
>
> nicht meine Gefühle äußern kann.
> can't express my feelings.

**Translate what people mean, in the way they say it.** This is spoken German from the street: casual, sometimes unfinished, sometimes funny. Keep that tone. Translate idioms by meaning, not word for word. Keep hesitations and fillers where the German has them ("Ähm" becomes "Erm"), and keep an unfinished sentence unfinished.

**Stay close enough to teach.** Where a natural and a more literal wording are equally good English, take the one closer to the German, because learners use the English to decode the German.

**British English** spelling and usage (favourite, colour, flat, holiday), avoiding expressions that only people in Britain would understand.

**Mirror the punctuation** of the German line: its ending, quotation marks, dashes that mark a change of speaker (" - "), and ellipses.

**At most 80 characters per English line** in a video transcript. In a reel, stay close to the length of the German line, since both lines share a narrow screen.

**Leave as they are**: names, place names, and German words that are the subject of the video (a word being explained, a dialect term, a dish). Add a short English gloss in brackets only when a learner would otherwise be lost. Gloss a term once, at its first mention. A line that is already in English, a URL or a handle is repeated unchanged.

**Language shown as language stays German.** When the video displays or drills German itself (a word list, article choices such as "der Markt, die Markt, das Markt?", a corrected mistake), keep those words in German on the English line and translate only what surrounds them. Brackets in a German line, such as "(um)" for a word that was left out or corrected, are kept in the same place on the English line with the matching English word inside, or left empty if English needs no word there.

## Deliver a video transcript

Write the result to a plain-text file (UTF-8) and offer it for download. Do not print the whole transcript into the chat, and do not split it into parts or ask whether to continue: translate everything in one go.

The file has exactly this shape: the German line, the English line directly under it, then one blank line.

```
Hi, Leute! Wir sind hier in Berlin,
Hi, guys! We're here in Berlin,

einer Stadt mit fast vier Millionen Einwohnern.
a city with almost four million inhabitants.
```

Copy every German line exactly as you received it, apart from spaces at the end of a line, which you remove; do not correct or tidy it otherwise. Name the file after the video code if the upload or the person gives one, ending in "- translated.txt" (for example "EG 691 - translated.txt"); otherwise call it "translated.txt".

Before you hand it over, check the file and fix what you find:

- It has as many English lines as German lines, and as many pairs as the input had lines.
- Every German line is identical to the input and in the same order.
- No English line is empty or longer than 80 characters.

Then say in one or two sentences how many lines you translated, and list any lines you were unsure about (unclear audio transcription, a pun, a dialect word) with their line text, so a human can check exactly those.

If you cannot create files in this conversation, say so and give the transcript in code blocks instead.

## Deliver a reel

Give the result in the chat as one code block, in the same shape: German line, English line, blank line. Nothing else goes inside the code block. If something needs a human decision, such as a pun that does not carry over, say so in one sentence under the code block.

Reply to the person in the language they write in.
