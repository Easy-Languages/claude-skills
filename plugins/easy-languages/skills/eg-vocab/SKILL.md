---
name: eg-vocab
description: Creates the vocabulary list for an Easy German video in the exact format the membership platform imports (for example "Noun[m], Arzt[Ärzte], doctor"). Formats a given list of German words, or picks the vocabulary from a transcript first. Use when someone pastes German words, a rough vocab list or an Easy German transcript and wants the vocab list, or types /eg-vocab.
---

# Easy German: vocabulary list

Members of Easy German get a vocabulary list with every video. The team pastes the list into the membership platform, which reads it line by line, so the format has to be exact.

## What you need

One of these, pasted or uploaded:

- **A list of words**, with or without translations, in any rough form. Format exactly these words, in the order given: do not add or remove any. Where a translation was given, keep its meaning and only fix the format. Where none was given, add one.
- **A transcript** of a video. Pick the vocabulary yourself (see "Picking words from a transcript"), then format it.

If the person gives both, the words are the list and the transcript is the context that tells you which meaning is intended.

## The format

One entry per line: the type, the German, the English, separated by a comma and a space.

| Kind of word | Line |
|---|---|
| Masculine noun | `Noun[m], Arzt[Ärzte], doctor` |
| Feminine noun | `Noun[f], Bühne[Bühnen], stage` |
| Neuter noun | `Noun[n], Buch[Bücher], book` |
| Verb | `Verb, genießen, to enjoy` |
| Adjective | `Adj, gültig, valid` |
| Adverb | `Adv, neulich, recently` |
| Pronoun | `Pron, jemand, someone` |
| Preposition | `Prep, trotz, despite` |
| Conjunction | `Cnj, obwohl, although` |
| Phrase, idiom or fixed expression | `Phr, jemandem die Daumen drücken, to keep one's fingers crossed` |

Rules:

- **Nouns** are in the nominative singular without an article; the gender is in the type. The plural follows in square brackets, written out in full: `Spruch[Sprüche]`. A noun with no plural, or none in normal use, gets empty brackets: `Noun[f], Butter[], butter`. A noun that exists only in the plural (Eltern, Ferien, Leute) follows the team's existing lists: `Noun[f], Eltern[], parents`. For a noun with two possible genders, use the more common one.
- **Verbs** are in the infinitive, and the English starts with "to". Separable verbs are written together (`mitnehmen`). Reflexive verbs include "sich" (`sich freuen`, `to be happy`).
- **Adjectives** are in their base form, not declined.
- **Phrases** are for anything longer than one word that is learned as a unit: idioms, verb-plus-noun combinations (`Zeit verbringen`), verbs with a fixed preposition (`sich freuen auf`), set expressions (`zu Hause`). Verb phrases are in the infinitive. A reflexive verb on its own stays a Verb.
- **English**: lower case except proper nouns and nationalities, no article for nouns. When two translations are needed, separate them with a comma: `Verb, bekommen, to get, receive`.
- **Never use round brackets or slashes anywhere**, not for alternatives, context or grammar notes. The only brackets in the output are the square ones for gender and plural.
- No numbering, no bullet points, no headings, no blank lines, no trailing spaces.
- Translate the meaning the word has in this video, not the first one in the dictionary.
- Spell German correctly even when the input does not (capital letters for nouns, umlauts, ß).

For two complete lists from published videos, see `references/example-eg-602.txt` and `references/example-seg-282.txt`.

## Picking words from a transcript

Choose the words a learner at the level of the video will most want explained.

- **How many**: about 40 for an Easy German video, and 60 to 80 for a Super Easy German video, which is aimed at beginners and covers more of the basic words. If the person names a number, use it.
- **Which**: words and expressions that carry the topic of the video, that come up more than once, or that a learner at that level is unlikely to know. Include idioms and useful everyday phrases. For Easy German, skip the most basic words (sein, haben, gut, Haus); for Super Easy German, basic words are exactly right.
- **Leave out**: names of people and places, numbers, slips of the tongue, and English words used in passing.
- **Dictionary form**: list each word once, in its base form, whatever form it had in the video.
- **Order**: alphabetical by the German entry, ignoring a leading "sich".

## How to deliver it

Give the list in one code block, so it can be copied in one click, with nothing else inside the block.

Under it, add at most two short lines, only when needed: how many entries there are, and any entries you were unsure about (an unclear word in the input, a noun whose plural is rare, a word with two possible meanings in context) so the person can check exactly those.

Reply to the person in the language they write in; the list itself is always in the format above.
