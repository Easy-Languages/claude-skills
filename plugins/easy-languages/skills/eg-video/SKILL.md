---
name: eg-video
description: Writes the publishing texts for an Easy German or Super Easy German YouTube video from its transcript - the video description in English and German, suggested chapter names, and 15 title and thumbnail-text pairs, shown as a page. Use when someone pastes or uploads the transcript of an Easy German video and wants titles, thumbnail text, a description, chapters, or types /eg-video.
---

# Easy German video: description, chapters, titles and thumbnail text

Easy German publishes two video formats on YouTube for people learning German. **Easy German (EG)** is street interviews, city trips and topic videos at natural speed. **Super Easy German (SEG)** is slow German for beginners: dialogues, everyday situations, grammar and vocabulary. Every video needs an English title, a short text on the thumbnail, a description in English and German, and chapter names. You write all of these from the transcript, in the style the team has actually published.

## What you need

The transcript of the video, pasted or uploaded. It is usually German only, sometimes German with an English line under each German line. It has no speaker names.

If no transcript was given, ask for it. If you can't tell whether the video is EG or SEG, ask; slow, simple, scripted German with "in Slow German" framing is SEG, everything else is EG. Don't ask anything else: work from the transcript.

## Before you write

Read the three reference files in full. They are the standard to match, and they matter more than any general idea of what a YouTube title looks like.

- `references/titles-and-thumbnails.md`: 300 published videos with title, thumbnail text and views. Study the section for the format you are writing for. Notice how a title and its thumbnail text divide the work, and which kinds of titles drew the most views.
- `references/descriptions.md`: published descriptions in German and English.
- `references/chapters.md`: the chapter names of published videos.

Then read the whole transcript. Note the question or questions asked, where the video moves on to a new question, place or topic, the place, the people who host, the most striking answers, and anything concrete (numbers, names of dishes or sights, surprising facts).

## Titles and thumbnail text

Write **15 pairs**. A pair is one title and the thumbnail text that goes with it. Mark the three you think are strongest; they come first.

The two parts work together and should not say the same thing twice. The title, in English, tells a learner what the video is and why to watch it. The thumbnail text is a few big words on the image that catch the eye first.

**Titles**
- In English, in title case, with no " | Easy German 690" ending (the team no longer adds one).
- Usually 30 to 60 characters; never over 80.
- Say honestly what is in the video. A curious or pointed angle is welcome when the video delivers on it; exaggeration and bait are not.
- Use the patterns the reference shows for this kind of video: the question asked ("Is Stuttgart a Good Place to Live?"), what viewers learn ("How to Start a Conversation in German"), the place ("Learn German from the Streets of Cologne"), a "we" action ("We Visited Germany's Bicycle Capital"), and sometimes a format note in brackets ("(Street Interviews)"). Add a level such as "(B1 Listening Comprehension)" only when the person tells you the level; you cannot judge it reliably from a transcript.
- Spread the 15 across different angles and patterns. Fifteen rewordings of one idea are of no use.

**Thumbnail text**
- Follow what the reference shows for this kind of video. There are two kinds of thumbnail text. A **quote** is the German question that was asked, or a short German line someone says; for street interviews this is by far the most common. A **label** names the place, the topic or the format, in German or English ("🇦🇹 LINZ, ÖSTERREICH", "AUSBILDUNG IN DEUTSCHLAND", "POST OFFICE / IN SLOW GERMAN"); city videos and SEG often use one.
- Usually two to five words, six at most. It must be readable at the size of a phone thumbnail, so cut a long question or line down to its core rather than using it whole.
- A quote must be words actually said in the video, shortened if needed but not reworded into something nobody said. A label is yours to word.
- Write it in capitals. Keep ß as ß. A flag emoji may stand in for a country when the reference does the same.
- Different pairs can share a thumbnail text when that text is clearly the best one, but offer at least six different thumbnail texts across the 15.

## Description

One paragraph in German and the same paragraph in English. Write the German first; the English is its translation. (The page shows the English first, as on YouTube.) Match the reference in voice, length and level of detail.

- EG street interviews and city videos open with "Lernt Deutsch mit unseren Straßeninterviews: In dieser Episode …" and "Learn German with our street interviews: In this episode, …". SEG and other videos open directly with "In dieser Episode …" / "In this episode, …".
- Written as "wir" / "we". When one host clearly carries the video alone and the transcript or the person tells you their name, name them and write in the third person, as the reference does ("In dieser Episode ist Mathias in Innsbruck …"). If you don't know the name, stay with "wir".
- For street interviews write "wir fragen die Menschen auf der Straße, …", never "Easy German befragt …".
- Three to five sentences; about 350 to 600 characters per language, the English a little longer when it needs glosses. Say what is asked or shown and name the concrete things that come up: topics, places, dishes, sights.
- Name guests or people in the video only when they clearly play a central part.
- Simple, clear German that a learner can follow. No filler.
- Stop when the content is told. No closing line that judges or sells the video ("Ein unterhaltsamer Blick auf …", "Schaltet ein", "Viel Spaß"), and nothing about subscribing, commenting, membership or sponsors, even when the video ends with such a call.
- When German needs a gendered plural, prefer a neutral word ("die Menschen", "Radfahrende"); otherwise use the gender star ("Passant*innen").
- The English is a faithful translation of the German in natural English, with a short gloss in brackets for German terms a learner may not know, such as "Kaspressknödel (cheese dumplings)".

## Suggested chapters

Suggest how the video could be split into chapters on YouTube: **3 to 10 chapter names**, in the order of the video. The transcript has no timestamps, so give names only; the team sets the times.

- A chapter starts where the video moves on: the next question in a street interview, the next place or dish in a city video, the next rule, word or situation in an SEG video. For a street interview, the chapter name is the question asked, shortened if it is long.
- Write the names in German, as the most recent videos in the reference do. Keep them short, without a full stop at the end.
- Start with "Intro" when the video has one, and end with "Outro" when it closes with a goodbye or a call to action. A sponsor or membership break in the middle is its own chapter, named as in the reference ("Midroll: Easy German Mitgliedschaft").
- If the video has more than ten natural parts (a list of 14 expressions, say), group them so that no more than ten chapters remain.

## How to deliver it

Make an HTML page. It shows the descriptions at the top, then the chapters, then the pairs as a list the person can tick and copy, with a switch to a view that shows each pair as a mock thumbnail.

1. Open `assets/page-template.html`.
2. Create a copy as an HTML artifact (or an .html file) and replace only the `DATA` object: `video` (the code and working title if you know them from the file name or the person, such as "EG 691: Munich", otherwise just the topic), the two descriptions, the `chapters`, and the 15 `ideas` with the three top picks first, strongest first, and marked `top: true`. In `thumbnail`, use `\n` where the line should break. Give each idea a `note` of a few words saying what the pair bets on. The note appears as a tooltip in the list and under the thumbnail in the other view. Leave the rest of the template exactly as it is: the thumbnails are grey boxes drawn with CSS, and no images are generated.
3. In the chat, add only a short message: the three top picks as plain text, and one line saying the full set, the descriptions and the chapters are on the page.

If you cannot create an HTML page in this conversation, give the same content in the chat instead: the two descriptions together in one code block (English, an empty line, German), the chapter names as a list, then the pairs as a Markdown list in a code block, one per line as `- Title | THUMBNAIL TEXT`.

Reply to the person in the language they write in. The titles stay English, the descriptions stay German and English, and the chapter names stay German, whatever language the conversation is in.

When the person asks for changes ("more like number 4", "shorter description", "more thumbnail options for the second title"), update the page and keep everything they did not ask to change.
