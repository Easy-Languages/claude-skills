---
name: eg-podcast
description: Writes the publishing texts for an Easy German Podcast episode from its transcript - 40 title ideas, three different versions of the episode description, the short description, and the links for the show notes as Markdown, all in German. Use when someone pastes or uploads the transcript of an Easy German Podcast episode and wants title ideas, a description, a short description (subtitle), show-notes links, or types /eg-podcast.
---

# Easy German Podcast: titles, descriptions and show-notes links

The Easy German Podcast is a German-language conversation podcast for people learning German. The hosts (usually Manuel and Cari, often Janusz or a guest) talk about life in Germany, language, culture and listeners' questions. Many episodes are built from recurring segments such as "Thema der Woche", "Ausdruck der Woche", "Eure Fragen", "Das nervt", "Das ist schön", "Empfehlung der Woche" and "Follow-up".

Each episode is published with a title, a description at the top of the show notes, a short description (the subtitle shown in podcast apps), and a list of links in the show notes. You write all four from the transcript, in German, in the style the team has actually published.

## What you need

The transcript of the episode, pasted or uploaded. It is usually the team's HTML transcript: speaker names in bold, timestamps in square brackets, and chapter headings that name the segments. A plain-text transcript works too. Ignore timestamps and markup, and use the speaker names and chapter headings.

The person may also send links that must be in the show notes, as bare addresses or with titles. These are the given links: every one of them goes in (see "Show-notes links").

If no transcript was given, ask for it. Ask nothing else.

## Before you write

Read the three reference files in full. They are the standard to match.

- `references/titles.md`: the titles of the last 300 episodes.
- `references/descriptions.md`: the short description and description of 40 recent episodes.
- `references/show-notes-links.md`: the link sections of the show notes of recent episodes, in the Markdown the team uses.

Then read the whole transcript. Note the segments and their topics, who is speaking, and lines that are funny, odd, pointed or memorable. Leave out of the titles and descriptions, and of the links:

- Sponsor reads and pitches for the membership. A real conversation that only ends in a pitch still counts as a topic; drop just the pitch.
- The bonus or aftershow chapter at the end, which only members hear.
- A title already written in the transcript file (its heading may read "717: …"). It is a working title: do not copy it, and do not avoid the idea either if it is good.

## Titles

Write **40 title ideas** in two groups of about 20.

**Group 1: quotes.** Words actually said in the episode: a funny, strange or memorable phrase, an idiom that is discussed, a claim someone makes. Most published titles are of this kind ("Berlin ist nicht Deutschland", "Außen hui, innen pfui", "Empathie für Tauben"). Keep the speaker's words: you may cut a sentence down to its core, drop filler words and write numbers as digits, but do not reword it into something nobody said. If the episode has an "Ausdruck der Woche", it is always a candidate.

**Group 2: topics.** What the episode is about, phrased so that someone scrolling a podcast app wants to press play: a question the episode answers ("Sind Deutsche kalt?", "Was ist eine Kartoffel?"), a promise ("Wie Lara ganz alleine akzentfrei Deutsch gelernt hat"), or a pointed statement of the theme ("Die Kunst des Loslassens"). Interesting, never misleading: the episode has to deliver what the title suggests.

For both groups:
- German, without the episode number (the team adds "716: " itself).
- Short. Most published titles are two to six words; go past eight only when the reference shows that shape, such as an interview title with the guest's name.
- Written the way the reference capitalises and punctuates: sentence-style German, no full stop at the end, question and exclamation marks where they belong.
- Draw from the whole episode, not only the first ten minutes, and do not offer several rewordings of the same idea.

## Description

Write **three versions** of the description, each one paragraph of **400 to 500 characters** for the top of the show notes. The team picks one, so the three must be three different ways of summing up the episode, not three wordings of the same summary.

Give each version its own approach. These are the usual ones; choose the three that suit the episode, and use another approach when the episode calls for it:

- **In order**: walks through the main topics in the order of the episode, joined naturally ("Dann …", "Anschließend …", "Außerdem …", "Zum Schluss …"). This is the shape of most published descriptions, so one of the three is always this one.
- **One topic in front**: opens with the strongest or most unusual topic and gives it most of the room, then names the rest briefly.
- **Another topic in front**: the same, built around a different topic, so the two put a different part of the episode in the foreground.
- **As a whole**: describes what the episode is about overall, the thread or mood that connects its parts, and names the topics inside that picture instead of listing them one after the other.
- **From a question**: opens with a question or a tension the episode deals with ("Warum …?", "Was passiert, wenn …?") and tells the episode from there.

The three versions differ in what comes first, what gets the most room and how the paragraph is built. They do not differ in the facts, and none of them leaves out a main topic entirely.

All three follow the same rules:

- In the "wir" voice, naming the hosts by first name where it helps ("Cari ist zurück aus Marokko und gibt Tipps zum Fliegen. Dann sprechen wir über …").
- Name the segment when the reference does ("In „Das nervt“ ärgert Manuel sich darüber, dass …").
- Concrete and plain: say what is discussed, in simple German a learner can follow.
- No greeting, no call to listen, subscribe or join, no sponsor, and no closing line that sums up or praises the episode.
- German quotation marks („…“) for expressions and segment names.
- For an interview episode, say who the guest is and what they talk about.

## Short description

One line of **90 to 180 characters**, usually three short noun phrases written as separate sentences, the last introduced by "Und:" (sometimes "Außerdem:"):

> Caris Erfahrungen in Marokko. Dinge, die nur in einer App funktionieren. Und: Unser perfekter Tag in 2026.

It lists topics; it does not tell them. Interview and special episodes instead get one full sentence, as in the reference ("Ivanka aus der Ukraine erzählt, wie sie Deutschlehrerin wurde und …").

## Show-notes links

The show notes list links to what was talked about, grouped by chapter. Write this list as Markdown, in exactly the form of the reference:

```
<br>
#### Ausdruck der Woche: Klagen auf hohem Niveau

* [auf hohem Niveau jammern / klagen / schimpfen / meckern](https://www.redensarten-index.de/…) (Redensarten-Index)

<br>
#### Das ist schön: Unsere Me-Manuals

* [Manual of me: Ohne groß reden – so klappt die Zusammenarbeit im Team](https://www.impulse.de/…) (impulse.de)
* [Staubsaugen hat mir den Tag ruiniert](https://www.easygerman.org/podcast/episodes/106) (Easy German Podcast 106)

<br>
#### Lied der Woche

* Danger Dan: [Aber dann](https://www.youtube.com/watch?v=…) (YouTube) [AI-SUGGESTED — PLEASE REVIEW]
```

**Form**
- One section per chapter that has something to list, in the order of the episode. A line with `<br>`, then directly under it the heading with four hash signs, then an empty line, then the list. Every list item starts with `* `, never with `- `. One empty line between sections. Chapters with nothing to list get no section.
- The heading is the segment and the chapter title, "Segment: Titel" ("Follow-up: Krieg in der Ukraine"), or only the title when the chapter belongs to no segment (an interview: the guest's name).
- A line is the linked text, then the source in round brackets. The linked text is the original title of the page, article, video or episode, not your description of it.
- Write sources as the reference does: "Easy German Podcast 106", "Easy German 518", "Super Easy German 167", "Redensarten-Index", "Duden", "Wikipedia", "YouTube", "Spiegel", "ZDF"; otherwise the name of the publication or site.
- For a song, book, film or video, the creator comes first, outside the link: `Danger Dan: [Aber dann](…) (YouTube)`.
- No source in brackets when the link is a person's or project's own website. A guest's Instagram is written "Instagram: [@name](…)".
- "Eure Fragen" lists each question as in the reference ("Kamila aus Polen fragt: Macht ihr euch Sorgen, dass …?"), with links for a question indented under it, and ends with the fixed line: `* Hast du eine Frage an uns? Auf [easygerman.fm](http://www.easygerman.fm) kannst du uns eine Sprachnachricht schicken.`

**Given links**
Every link the person sent goes in, under the chapter it belongs to, without a marker. If they gave a title, keep it; if they gave only an address, open the page if you can and use its real title, and otherwise write the best title you can from the address and say so under the block. Never drop or replace a given link.

**Suggested links**
Then add what else a listener would want to look up: the "Ausdruck der Woche" in the Redensarten-Index or Duden, earlier podcast episodes and Easy German videos that are mentioned, articles, studies, books, films, songs and tools that come up, and a guest's website and Instagram. A few good links per chapter; not every passing mention needs one.

- Every link you add yourself ends with the marker `[AI-SUGGESTED — PLEASE REVIEW]`, written exactly like that and without backticks, so the team can check it and delete the marker.
- **Never invent an address.** Search the web for each suggested link and use only an address you have actually found, on the page you mean. The one exception is an earlier podcast episode whose number is said in the episode: its address is always `https://www.easygerman.org/podcast/episodes/` followed by the number; take its title from `references/titles.md` if it is listed there, otherwise search for it.
- If you cannot find the address (or cannot search the web in this conversation), still list the item, without a link, as `* Title (Source) [LINK FEHLT]`, so the team knows what to look up.

## How to deliver it

Answer in the chat, in this order:

1. **Titel**: all 40 titles in one code block, as a Markdown list (`- Title`), so the whole list can be copied in one click and pasted elsewhere. Quotes first, then an empty line, then the topics. Nothing but the titles: no numbers, no headings inside the block, no favourites, no comments or reasons.
2. **Beschreibung**: the three versions, each in its own code block so it can be copied in one click. Above each block, one short line with its number and its approach ("Idee 1: chronologisch", "Idee 2: Fokus auf Marokko"); under each block, its character count.
3. **Kurzbeschreibung**: in a code block, followed by its character count.
4. **Links für die Shownotes**: the whole Markdown list in one code block. Under it, at most two short lines: how many links were given and how many you suggested, and anything the team should check first (a link you could not find, a given address whose title you had to guess).

Count the characters, spaces included, before you state a number ("489 Zeichen"), and rewrite if a text falls outside its range.

Reply to the person in the language they write in, and in German if they sent only the transcript; the titles, the descriptions, the short description and the show notes are always German. When they ask for changes ("more like „Empathie für Tauben“", "shorter", "less about politics"), give only what they asked for and leave the rest as it was.
