#!/usr/bin/env python3
"""Easy German transcript PDF (bilingual, A4, two columns, info box at the end).

Usage:
  python3 transkript_pdf.py --txt transcript.txt --title "Video title" \
      --series "Easy German 689" --url https://members.easygerman.org/videos/eg689 \
      --out out.pdf

In ../assets: Easy-German-Logo.png and fonts/ (Nunito woff2, weights 400/600/700,
latin + latin-ext). Without fonts/ they are fetched with npm (@fontsource/nunito).
Needs: Python 3, Pillow, pikepdf, Playwright with Chromium.
Prints one JSON line: the result, or an error when the transcript is malformed.
The design is fixed. Change it here only when the design itself changes.
"""
import argparse, html, json, os, subprocess, sys, tempfile

p = argparse.ArgumentParser()
p.add_argument("--txt", required=True)
p.add_argument("--title", required=True)
p.add_argument("--series", required=True)
p.add_argument("--url", required=True)
p.add_argument("--logo", default=None)
p.add_argument("--out", required=True)
p.add_argument("--fonts-dir", default=None)
a = p.parse_args()

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
TITLE, SERIES = a.title.strip(), a.series.strip()
URL = a.url.strip().rstrip("/")
URL_SHOWN = URL.split("://", 1)[-1]
e = html.escape

# ---------- design constants (CSS px at 96 px/in; A4 = 794 x 1123) ----------
W, H = 794, 1123
PT, PX, PB = 48, 48, 40          # page padding: top, sides, bottom
CG = 16                          # gap between the German and English column
CW = W - 2 * PX
FS, LH, RP = 14, 19, 1           # transcript font size, line height, row padding
GAP = 16                         # head -> text
FOOT = 18 + 10                   # page number line + its top padding
LOGO_W, LOGO_H = 120, 50
INK, GREY, LINE = "#191919", "#666666", "#d1d1d1"
GREEN, BRAND, TINT = "#056316", "#008d1b", "#eef8ec"
FONT = "Nunito, system-ui, sans-serif"
BOX_W = 666                      # info box design width, scaled down with zoom
BOX_TOPGAP = 40
BOX_SMAX = (W * 2 / 3) / BOX_W   # standard size: two thirds of the sheet width
BOX_SMIN = 0.7                   # below this the box moves to a page of its own
MEMBERS = "https://members.easygerman.org"
HOME = "https://www.easygerman.org"

# ---------- transcript ----------
raw = open(a.txt, encoding="utf-8-sig").read().replace("\r", "")
blocks = [[l.strip() for l in b.split("\n") if l.strip()] for b in raw.strip().split("\n\n")]
blocks = [b for b in blocks if b]
bad = [(i + 1, b) for i, b in enumerate(blocks) if len(b) != 2]
if bad:
    print(json.dumps({"error": "blocks_without_exactly_two_lines", "count": len(bad),
                      "first": [{"block": i, "lines": b} for i, b in bad[:5]]}, ensure_ascii=False))
    sys.exit(2)
pairs = blocks

# ---------- assets ----------
work = tempfile.mkdtemp(prefix="eg-transkript-")
from PIL import Image
im = Image.open(a.logo or os.path.join(KIT, "Easy-German-Logo.png")).convert("RGBA")
im = im.crop(im.getbbox())                       # trim the transparent border only
bg = Image.new("RGB", im.size, "#ffffff"); bg.paste(im, mask=im.split()[3])
lw = round(LOGO_W * 2.5)                         # 2.5x the printed size (240 dpi), keeps the PDF small
bg = bg.resize((lw, round(bg.height * lw / bg.width)), Image.LANCZOS)
logo_path = os.path.join(work, "logo.jpg")
bg.save(logo_path, "JPEG", quality=65, optimize=True, progressive=True)

fonts_dir = a.fonts_dir
if not fonts_dir and os.path.isfile(os.path.join(KIT, "fonts", "nunito-latin-400-normal.woff2")):
    fonts_dir = os.path.join(KIT, "fonts")
if not fonts_dir:
    cache = os.path.expanduser("~/.cache/eg-transkript")
    fonts_dir = os.path.join(cache, "node_modules/@fontsource/nunito/files")
    if not os.path.isfile(os.path.join(fonts_dir, "nunito-latin-400-normal.woff2")):
        os.makedirs(cache, exist_ok=True)
        subprocess.run(["npm", "install", "--prefix", cache, "--no-audit", "--no-fund", "@fontsource/nunito"],
                       check=True, stdout=subprocess.DEVNULL)
FONTS = "".join(
    f"@font-face{{font-family:Nunito;font-weight:{w};src:url('file://{fonts_dir}/nunito-latin-{w}-normal.woff2')}}"
    f"@font-face{{font-family:Nunito;font-weight:{w};unicode-range:U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB;"
    f"src:url('file://{fonts_dir}/nunito-latin-ext-{w}-normal.woff2')}}" for w in (400, 600, 700))

# ---------- building blocks ----------
GRID = f"display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: {CG}px"

def row(de, en):
    return (f'<div style="{GRID}; padding: {RP}px 0">'
            f'<div style="font-size: {FS}px; line-height: {LH}px; font-weight: 600">{e(de)}</div>'
            f'<div style="font-size: {FS}px; line-height: {LH}px; font-weight: 400">{e(en)}</div></div>')

def head_first(extra=0):
    # The logo never moves. The text block is centred on the logo; a two-line title
    # grows evenly up and down, and `extra` pushes the divider line down by the overhang.
    return (f'<div style="padding-bottom: {14 + extra}px; border-bottom: 1px solid {LINE}">'
            f'<div style="height: {LOGO_H}px; display: flex; justify-content: space-between; align-items: center; gap: 32px">'
            f'<div id="tb" style="display: flex; flex-direction: column; gap: 2px; min-width: 0">'
            f'<h1 style="margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; text-wrap: balance">{e(TITLE)}</h1>'
            f'<div style="font-size: 14px; line-height: 20px; font-weight: 600; color: {GREY}">{e(SERIES)}</div></div>'
            f'<a href="{HOME}" style="display: block; flex-shrink: 0; line-height: 0">'
            f'<img src="file://{logo_path}" alt="Easy German – Learning German from the Streets" style="width: {LOGO_W}px; height: {LOGO_H}px; object-fit: contain"></a>'
            f'</div></div>')

HEAD_NEXT = (f'<div style="display: flex; justify-content: space-between; gap: 24px; padding-bottom: 10px; border-bottom: 1px solid {LINE}; '
             f'font-size: 12px; line-height: 18px; font-weight: 600; color: {GREY}">'
             f'<div style="font-weight: 700; color: {INK}; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{e(TITLE)}</div>'
             f'<a href="{e(URL)}" style="flex-shrink: 0; color: {GREY}; text-decoration: none">{e(URL_SHOWN)}</a></div>')

COLHEAD = (f'<div style="{GRID}; padding-bottom: 8px; font-size: 12px; line-height: 18px; font-weight: 700; '
           f'letter-spacing: 0.08em; text-transform: uppercase; color: {GREEN}"><div>Deutsch</div><div>English</div></div>')

def icon(inner):
    return (f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{BRAND}" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0">{inner}</svg>')

ICONS = {
    "bulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"></path><path d="M9 18h6"></path><path d="M10 22h4"></path>',
    "list": '<path d="M3 12h.01"></path><path d="M3 18h.01"></path><path d="M3 6h.01"></path><path d="M8 12h13"></path><path d="M8 18h13"></path><path d="M8 6h13"></path>',
    "video": '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"></path><rect x="2" y="6" width="14" height="12" rx="2"></rect>',
    "cc": '<rect width="18" height="14" x="3" y="5" rx="2" ry="2"></rect><path d="M7 15h4M15 15h2M7 11h2M13 11h4"></path>',
    "audio": '<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"></path>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"></path>',
}
BOX_ITEMS = [  # icon, German bold, German rest, English bold, English rest
    ("bulb", "Interaktive Übungen", "zu Wortschatz, Verständnis, freiem Schreiben und mehr", "Interactive exercises", "for vocabulary, comprehension, free writing and more"),
    ("list", "Vokabellisten", "mit Übersetzung und Niveaustufe", "Vocab lists", "with translations and levels"),
    ("video", "Bonus-Content", "wie Outtakes und Szenen hinter den Kulissen", "Bonus content", "such as outtakes and behind-the-scenes clips"),
    ("cc", "Drei Videoversionen:", "Untertitel auf Deutsch und Englisch, nur auf Deutsch oder ganz ohne Untertitel", "Three video versions:", "subtitles in German and English, in German only, or without any subtitles"),
    ("audio", "Audio unserer Videos", "zum Herunterladen, auch als Podcast-Feed", "Audio from our videos", "to download, also as a podcast feed"),
    ("chat", "Fragen und Austausch:", "Chatte auf Discord mit uns und der Community", "Questions and chat:", "join us and the community on Discord"),
]

def infobox():
    t = "font-size: 14px; line-height: 19px"
    g = "display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 24px"
    h = f"margin: 0; font-size: 18px; line-height: 26px; font-weight: 700; color: {GREEN}"
    rows = "".join(
        f'<div style="{g}"><div style="display: flex; gap: 8px; align-items: flex-start">{icon(ICONS[i])}'
        f'<div style="{t}"><span style="font-weight: 700">{d1}</span> {d2}</div></div>'
        f'<div style="{t}"><span style="font-weight: 700">{e1}</span> {e2}</div></div>' for i, d1, d2, e1, e2 in BOX_ITEMS)
    arrow = (f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{GREEN}" stroke-width="2.25" stroke-linecap="round" '
             f'stroke-linejoin="round" style="flex-shrink: 0"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>')
    button = (f'<a href="{MEMBERS}" style="display: flex; align-items: center; gap: 8px; padding: 8px 24px 8px 20px; border-radius: 24px; '
              f'border: 3px solid {BRAND}; background: {TINT}; font-size: 16px; line-height: 24px; font-weight: 700; color: {GREEN}; '
              f'text-decoration: none">{arrow}<span>members.easygerman.org</span></a>')
    return (f'<div style="width: {BOX_W}px; padding-bottom: 24px"><div style="width: {BOX_W}px; box-sizing: border-box; padding: 20px 24px; '
            f'border-radius: 16px; border: 3px solid {BRAND}; background: #ffffff; display: flex; flex-direction: column; gap: 12px">'
            f'<div style="{g}; padding-bottom: 6px">'
            f'<div style="display: flex; flex-direction: column; gap: 2px"><h2 style="{h}">Lerne weiter mit diesem Video</h2><div style="{t}">Auf unserer Membership-Plattform findest du:</div></div>'
            f'<div style="display: flex; flex-direction: column; gap: 2px"><div style="{h}">Keep learning with this video</div><div style="{t}">On our membership platform, you\'ll find:</div></div></div>'
            f'<div style="display: flex; flex-direction: column; gap: 8px">{rows}</div>'
            f'<div style="padding-top: 8px; display: flex; justify-content: center; margin-bottom: -45px">{button}</div></div></div>')

# ---------- PDF size ----------
def compact_pdf(path):
    """Shrink a Chromium PDF: Chromium writes one positioned operator per glyph;
    this merges each line of text into a single TJ array. The look does not change."""
    import pikepdf
    from pikepdf import Operator, Array, String

    def widths(font):
        d = font.DescendantFonts[0]
        dw = float(d.get("/DW", 1000)); w = {}
        arr = list(d.get("/W", [])); i = 0
        while i < len(arr):
            c = int(arr[i])
            if isinstance(arr[i + 1], Array):
                for k, x in enumerate(arr[i + 1]): w[c + k] = float(x)
                i += 2
            else:
                for cc in range(c, int(arr[i + 1]) + 1): w[cc] = float(arr[i + 2])
                i += 3
        return lambda gid: w.get(gid, dw)

    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        for pg in pdf.pages:
            fonts = {k: widths(v) for k, v in pg.Resources.get("/Font", {}).items() if v.get("/Subtype") == "/Type0"}
            out, run, wof, size = [], None, None, 1.0
            carry = 0.0   # x shift of removed Td operators, owed to a later relative Td
            def flush():
                nonlocal run
                if run:
                    arr, buf = [], b""
                    for s, k in run:
                        buf += s
                        if k:
                            arr.append(String(buf)); arr.append(k); buf = b""
                    if buf: arr.append(String(buf))
                    out.append(([Array(arr)], Operator("TJ")))
                run = None
            def adv(s):
                return sum(wof((s[j] << 8) | s[j + 1]) for j in range(0, len(s) - 1, 2)) * size / 1000
            err = 0.0
            for operands, op in pikepdf.parse_content_stream(pg):
                o = str(op)
                if o == "Tf":
                    flush(); wof = fonts.get(str(operands[0])); size = float(operands[1]); out.append((operands, op))
                elif o == "Tj" and wof is not None:
                    s = bytes(operands[0])
                    if run is None: run, err = [[s, 0]], 0.0
                    else: run.append([s, 0])
                elif o == "Td" and run is not None and float(operands[1]) == 0 and wof is not None:
                    dx = float(operands[0])
                    exact = (adv(run[-1][0]) - dx) * 1000 / size + err
                    k = round(exact); err = exact - k
                    run[-1][1] = k; carry += dx
                elif o == "Td":
                    flush(); out.append(([float(operands[0]) + carry, operands[1]], op)); carry = 0.0
                else:
                    flush()
                    if o in ("Tm", "BT", "ET", "T*", "TD"): carry = 0.0 if o != "TD" else carry
                    out.append((operands, op))
            flush()
            pg.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
        pdf.save(path, compress_streams=True, recompress_flate=True,
                 object_stream_mode=pikepdf.ObjectStreamMode.generate)

# ---------- measure, paginate, render ----------
from playwright.sync_api import sync_playwright

def box(i, w, inner):
    return f'<div id="{i}" style="width: {w}px">{inner}</div>'

base_css = f"{FONTS}body{{margin:0;font-family:{FONT};color:{INK}}}"
measure_doc = (f"<!doctype html><meta charset=utf-8><style>{base_css}</style>"
               + box("h1", CW, head_first()) + box("hn", CW, HEAD_NEXT) + box("ch", CW, COLHEAD)
               + box("rows", CW, "".join(row(*pr) for pr in pairs)) + box("ib", BOX_W, infobox()))
mpath = os.path.join(work, "measure.html")
open(mpath, "w", encoding="utf-8").write(measure_doc)

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    pg = browser.new_page(viewport={"width": W, "height": H})
    pg.goto(f"file://{mpath}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
    m = pg.evaluate("""() => { const h = i => document.getElementById(i).getBoundingClientRect().height;
        return { h1: h('h1'), hn: h('hn'), ch: h('ch'), ib: h('ib'), tb: h('tb'),
                 rows: [...document.getElementById('rows').children].map(c => c.getBoundingClientRect().height) } }""")

    extra = max(0, round((m["tb"] - LOGO_H) / 2))
    HEAD_FIRST = head_first(extra)
    inner = H - PT - PB
    def avail(n):  # height for transcript rows on page n (0-based)
        return inner - FOOT - GAP - ((m["h1"] + extra + m["ch"]) if n == 0 else m["hn"])

    pages, i = [], 0
    while i < len(pairs):
        used, rows_ = 0, []
        while i < len(pairs) and used + m["rows"][i] <= avail(len(pages)) + 0.01:
            used += m["rows"][i]; rows_.append(i); i += 1
        if not rows_:
            rows_.append(i); i += 1
        pages.append(rows_)

    last = len(pages) - 1
    rem = avail(last) - sum(m["rows"][k] for k in pages[last])
    if rem >= BOX_TOPGAP + m["ib"] * BOX_SMAX: scale, own_page = BOX_SMAX, False
    elif rem >= 0.15 * H and rem >= BOX_TOPGAP + m["ib"] * BOX_SMIN: scale, own_page = (rem - BOX_TOPGAP) / m["ib"], False
    else: scale, own_page = BOX_SMAX, True
    total = len(pages) + (1 if own_page else 0)

    def boxwrap(top):
        return f'<div style="display: flex; justify-content: center; padding-top: {top}px"><div style="zoom: {scale:.4f}">{infobox()}</div></div>'

    def page(n, rows_, tail=""):
        head = HEAD_FIRST if n == 0 else HEAD_NEXT
        body = (COLHEAD if n == 0 else "") + "".join(row(*pairs[k]) for k in rows_)
        return (f'<div class="page" style="width: {W}px; height: {H}px; box-sizing: border-box; padding: {PT}px {PX}px {PB}px; '
                f'display: flex; flex-direction: column; background: #ffffff; overflow: hidden">'
                f'<div style="padding-bottom: {GAP}px">{head}</div><div style="display: flex; flex-direction: column">{body}</div>{tail}'
                f'<div style="margin-top: auto; padding-top: 10px; display: flex; justify-content: flex-end; font-size: 12px; '
                f'line-height: 18px; font-weight: 600; color: {GREY}"><div>{n + 1} / {total}</div></div></div>')

    out = [page(n, r, boxwrap(BOX_TOPGAP) if (n == last and not own_page) else "") for n, r in enumerate(pages)]
    if own_page:
        out.append(page(last + 1, [], boxwrap(8)))
    doc = (f'<!doctype html><html lang="de"><meta charset=utf-8><title>{e(TITLE)} – {e(SERIES)}</title>'
           f"<style>{base_css}@page{{size:{W}px {H}px;margin:0}}.page{{break-after:page}}</style>" + "".join(out) + "</html>")
    dpath = os.path.join(work, "doc.html")
    open(dpath, "w", encoding="utf-8").write(doc)
    pg.goto(f"file://{dpath}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
    pg.pdf(path=a.out, width=f"{W}px", height=f"{H}px", print_background=True)
    browser.close()

raw_kb = round(os.path.getsize(a.out) / 1024)
try:
    compact_pdf(a.out); compacted = True
except Exception as ex:  # the PDF stays valid, only larger
    compacted = False; print(json.dumps({"warning": "not_compacted", "reason": str(ex)}), file=sys.stderr)

print(json.dumps({
    "out": a.out, "compacted": compacted, "kb_before": raw_kb, "kb": round(os.path.getsize(a.out) / 1024), "pages": total, "pairs": len(pairs),
    "wrapped_pairs": sum(1 for h in m["rows"] if h > LH + 2 * RP + 1),
    "title_lines": round((m["tb"] - 22) / 26), "infobox_scale": round(scale / BOX_SMAX, 2), "infobox_on_own_page": own_page,
}, ensure_ascii=False))
