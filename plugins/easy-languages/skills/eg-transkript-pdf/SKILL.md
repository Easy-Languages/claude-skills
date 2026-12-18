---
name: eg-transkript-pdf
description: Renders an Easy German bilingual transcript .txt (German line, English line underneath) into the designed A4 PDF for the membership platform. Use for /eg-transkript-pdf, "Transkript-PDF", or a German/English transcript txt that should become a PDF.
---

# Easy German Transkript-PDF

Turns a bilingual transcript into the fixed Easy German PDF: A4, German left and English right, title header with logo on page 1, short header with the members URL on the following pages, info box at the end.

The script `scripts/transkript_pdf.py` in this skill's folder does the rendering, using the logo and the Nunito fonts in `assets/`. The design lives only in that script. This skill collects four inputs, runs the script and checks the result. Talk to the person in their language.

## 1. Collect the four inputs

1. **Transcript** `.txt`: blocks separated by an empty line, each block the German line followed by the English line. This is the file `eg-translation` makes.
2. **Title** of the video, as it should stand at the top.
3. **Series and number**: `Easy German 689` or `Super Easy German 123`.
4. **URL** of the page on the membership platform.

Take what the person already gave. A file name such as `EG 689 - This City Has More Bikes Than People - translated.txt` suggests series, number and title. Ask for everything still open in one round.

Propose the URL from the series and number:

- Easy German N: `https://members.easygerman.org/videos/egN`
- Super Easy German N: `https://members.easygerman.org/videos/segN`
- Podcast episode N: `https://members.easygerman.org/podcast/N`

A proposed URL and a title or series read from a file name are guesses. The person confirms each guess before you render; a value they typed themselves needs no confirmation.

Podcast episode: the info box at the end says "this video" and lists video extras. Say so before rendering and let the person decide.

## 2. Render

Run the script where Python with Playwright and its Chromium is available.

```
python3 <skill folder>/scripts/transkript_pdf.py --txt "<transcript.txt>" --title "<title>" --series "<series and number>" --url "<url>" --out "<output.pdf>"
```

Name the output `<EG or SEG> <number> - <title> - Transkript.pdf`.

A missing Python module: install `pillow` or `pikepdf` with pip. When `import playwright` fails, install it with `pip install playwright` and then `python3 -m playwright install chromium`.

The script prints one JSON line:

- `"error": "blocks_without_exactly_two_lines"`: the transcript has blocks that are not one German plus one English line. Show the person the listed blocks and let them correct the txt. The transcript text is theirs to fix.
- Otherwise the result: `pages`, `kb`, `wrapped_pairs`, `title_lines`, `infobox_scale`, `infobox_on_own_page`, `compacted`.

## 3. Check and deliver

Render the first and the last page to images (`pdftoppm -png -r 70`) and look at both: title, series and logo at the top of page 1; the info box complete at the end with its button; nothing cut off at the page edges.

Then deliver the PDF, and save it beside the transcript when that folder is on the person's computer. Report the page count and file size, plus whatever the JSON shows that the person should know: a title on two lines, an info box that was scaled down (`infobox_scale` below 1) or moved to a page of its own, `compacted` false (the PDF is valid but larger).

## Changing the design

A design change is an edit to `scripts/transkript_pdf.py`, followed by a test render. Every later PDF then carries it. Keep each single PDF free of one-off adjustments.
