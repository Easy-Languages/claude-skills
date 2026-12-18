#!/usr/bin/env python3
"""
Prüft einen vereinfachten deutschen Text grob auf A2-Niveau.

Aufruf:
    python3 pruefen.py --einfach einfach.txt [--original original.txt]

Prüft:
  1. Länge: Der einfache Text darf nicht länger sein als das Original.
  2. Wortschatz: Wörter, die nicht in den A1/A2-Listen stehen. Nur wenn
     data/A1.csv und data/A2.csv vorhanden sind; die Goethe-Listen sind
     lizenziert und liegen deshalb nicht im öffentlichen Repository.
  3. Satzlänge: Sätze mit mehr als 20 Wörtern.
  4. Grammatik: Hinweise auf B1-Strukturen (Passiv, Relativsatz, Genitiv ...).

Alle Ergebnisse sind Hinweise, keine harten Fehler. Das Skript kennt
keinen Kontext: Namen, Fachbegriffe und Fehlalarme sind normal.
"""

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
# Datenordner: im Claude-Skill ../data, im Custom GPT /mnt/data (alle Dateien flach)
KANDIDATEN = [HIER.parent / "data", HIER, Path("/mnt/data")]
DATA = next((d for d in KANDIDATEN if (d / "A1.csv").exists()), HIER.parent / "data")
MAX_SATZ = 20

# ---------------------------------------------------------------- Wortformen

def lade_formen():
    formen = {}
    pfad = DATA / "wortformen.txt"
    if pfad.exists():
        for z in pfad.read_text(encoding="utf-8").splitlines():
            if z and not z.startswith("#") and "\t" in z:
                form, lemma = z.split("\t", 1)
                formen[form] = lemma
    return formen

FORMEN = lade_formen()

# ---------------------------------------------------------------- Lemmatisierung

def lade_lemmatizer():
    try:
        from simplemma import lemmatize
        return lambda w: lemmatize(w, lang="de")
    except ImportError:
        pass
    if FORMEN:
        # Ohne simplemma: Grundformen aus wortformen.txt (reicht für die A1/A2-Wörter)
        return lambda w: FORMEN.get(w.lower(), w)
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--quiet",
             "--break-system-packages", "simplemma"],
            check=True, capture_output=True, timeout=60,
        )
        from simplemma import lemmatize
        return lambda w: lemmatize(w, lang="de")
    except Exception:
        print("HINWEIS: Keine Grundform-Erkennung verfügbar. Prüfung ist ungenauer.\n")
        return lambda w: w

LEMMA = lade_lemmatizer()

# ---------------------------------------------------------------- Wortlisten

def lade_listen():
    bekannt = {}   # kleingeschrieben -> Niveau
    verben = set()
    for niveau in ("A1", "A2"):
        pfad = DATA / f"{niveau}.csv"
        if not pfad.exists():
            continue
        with open(pfad, encoding="utf-8-sig", newline="") as f:
            for zeile in csv.DictReader(f):
                lemma = zeile["Lemma"].strip()
                bekannt.setdefault(lemma.lower(), niveau)
                if zeile.get("Wortart") == "Verb":
                    verben.add(lemma.lower())
    for datei, marke in (("ergaenzungen.txt", "A1/A2"), ("eigene_woerter.txt", "eigen")):
        pfad = DATA / datei
        if pfad.exists():
            for z in pfad.read_text(encoding="utf-8").splitlines():
                z = z.strip()
                if z and not z.startswith("#"):
                    for teil in z.split():
                        bekannt.setdefault(teil.lower(), marke)
    return bekannt, verben

BEKANNT, VERBEN = lade_listen()
LISTEN = any((DATA / f"{n}.csv").exists() for n in ("A1", "A2"))

FUGEN = ("es", "en", "er", "s", "n", "e", "")


def ist_bekannt(wort):
    w = wort.lower()
    if w in BEKANNT or FORMEN.get(w) in BEKANNT:
        return True
    for kandidat in (LEMMA(wort), LEMMA(w), LEMMA(wort.capitalize())):
        if kandidat.lower() in BEKANNT:
            return True
    # Komparativ/Superlativ von bekannten Adjektiven (A2-Grammatik)
    for endung in ("sten", "ste", "stes", "ster", "eren", "erer", "eres", "ere", "er"):
        if w.endswith(endung) and len(w) - len(endung) >= 3:
            stamm = w[: -len(endung)]
            if stamm in BEKANNT or LEMMA(stamm) in BEKANNT:
                return True
    return False


def zerlege(wort):
    """Versucht, ein Kompositum in zwei bekannte Teile zu zerlegen."""
    if "-" in wort:
        teile = [t for t in wort.split("-") if t]
        if teile and all(ist_bekannt(t) or len(t) <= 3 for t in teile):
            return " + ".join(teile)
        return None
    w = wort.lower()
    for i in range(len(w) - 3, 2, -1):
        kopf, rest = w[:i], w[i:]
        if len(rest) < 3 or not ist_bekannt(rest):
            continue
        for fuge in FUGEN:
            if fuge and not kopf.endswith(fuge):
                continue
            basis = kopf[: len(kopf) - len(fuge)] if fuge else kopf
            if len(basis) >= 3 and (ist_bekannt(basis) or ist_bekannt(basis + "en")):
                return f"{basis} + {rest}"
    return None

# ---------------------------------------------------------------- Text zerlegen

WORT_RE = re.compile(r"[A-Za-zÄÖÜäöüß]+(?:-[A-Za-zÄÖÜäöüß]+)*")
URL_RE = re.compile(r"(https?://\S+|www\.\S+|\S+@\S+\.\w+)")


def saetze(text):
    text = URL_RE.sub(" ", text)
    teile = re.split(r"(?<=[^\d][.!?:])\s+|\n+", text)
    return [t.strip() for t in teile if WORT_RE.search(t)]


def woerter(text):
    return WORT_RE.findall(URL_RE.sub(" ", text))

# ---------------------------------------------------------------- Grammatik

B1_KONNEKTOREN = {
    "obwohl": "obwohl → Gegensatz mit »aber« ausdrücken",
    "deshalb": "deshalb → zwei Sätze oder »weil«",
    "deswegen": "deswegen → zwei Sätze oder »weil«",
    "daher": "daher → zwei Sätze oder »weil«",
    "trotzdem": "trotzdem → »aber«",
    "sodass": "sodass → zwei Sätze",
    "indem": "indem → zwei Sätze",
    "nachdem": "nachdem → »zuerst … dann …«",
    "während": "während → »und« / zwei Sätze",
    "seitdem": "seitdem → »seit« + Zeitangabe",
    "sobald": "sobald → »wenn«",
    "falls": "falls → »wenn«",
    "solange": "solange → »wenn«",
    "damit": "damit (Zweck?) → »so kann …« / zwei Sätze",
    "ob": "ob (indirekte Frage) → direkte Frage",
    "bevor": "bevor → »zuerst … dann …«",
}
GENITIV = {"des", "eines", "deren", "dessen", "wegen", "trotz", "innerhalb",
           "außerhalb", "aufgrund", "bezüglich", "hinsichtlich", "anhand"}
WERDEN = {"werde", "wirst", "wird", "werden", "werdet"}
WURDE = {"wurde", "wurdest", "wurden", "wurdet", "worden"}
HATTE_WAR = {"hatte", "hattest", "hatten", "hattet", "war", "warst", "waren", "wart"}
KONJ1 = {"sei", "seien", "habe"}
HILFSVERBEN = {"werden", "haben", "sein", "können", "müssen", "dürfen",
               "sollen", "wollen", "mögen", "möchten"}


def ist_partizip(w):
    wl = w.lower()
    if not (wl.endswith("t") or wl.endswith("en")) or len(wl) < 5:
        return False
    if wl in BEKANNT:          # z. B. Adjektiv "bereit"
        return False
    if wl.endswith("st") and not wl.endswith("sst"):   # du-Form: "möchtest", "wirst"
        return False
    lemma = LEMMA(wl)
    if lemma in HILFSVERBEN and not wl.startswith("ge"):
        return False
    if lemma != wl:
        return lemma in VERBEN or lemma.endswith("en") or lemma.endswith("rn")
    # Unbekanntes Verb: grobe Form-Heuristik für Partizip II
    return bool(re.fullmatch(
        r"(?:ab|an|auf|aus|ein|mit|nach|vor|weg|zu|zurück)?ge[a-zäöüß]{3,}(?:t|en)"
        r"|(?:be|er|ver|ent|zer|miss|über|unter)[a-zäöüß]{4,}(?:t|et)", wl))


def ist_infinitiv(w):
    wl = w.lower()
    return wl in VERBEN and LEMMA(wl) == wl


def grammatik(satz):
    hinweise = []
    ws = woerter(satz)
    klein = [w.lower() for w in ws]
    menge = set(klein)

    if menge & WURDE and any(ist_partizip(w) for w in ws):
        hinweise.append("Passiv (wurde/worden + Partizip) → aktiv formulieren (»wir«, »man«)")
    elif menge & WERDEN:
        if any(ist_partizip(w) for w in ws):
            hinweise.append("wahrscheinlich Passiv (werden + Partizip) → aktiv formulieren")
        elif any(ist_infinitiv(w) for w in ws[1:]) and not (menge & {"würde", "würden"}):
            hinweise.append("vielleicht Futur I → Präsens + Zeitangabe")
    if menge & HATTE_WAR and any(ist_partizip(w) for w in ws) and not (menge & WURDE):
        hinweise.append("vielleicht Plusquamperfekt (hatte/war + Partizip) → Perfekt")
    if re.search(r",\s*(?:der|die|das|dem|den|denen|deren|dessen|welche[rsnm]?|wo)\s+\w+", satz):
        hinweise.append("vielleicht Relativsatz → zwei Hauptsätze")
    if menge & GENITIV:
        gefunden = ", ".join(sorted(menge & GENITIV))
        hinweise.append(f"Genitiv ({gefunden}) → »von« + Dativ oder umformulieren")
    if menge & KONJ1 and re.search(r"\b(er|sie|es|man)\b[^.]*\b(sei|habe)\b", satz, re.I):
        hinweise.append("vielleicht Konjunktiv I (sei/habe) → direkte Rede oder Indikativ")
    for k in sorted(menge & set(B1_KONNEKTOREN)):
        hinweise.append(B1_KONNEKTOREN[k])
    if re.search(r"\bum\b[^.,]*\bzu\s+\w+en\b", satz):
        hinweise.append("um … zu → zwei Sätze oder »weil ich … will«")
    return hinweise

# ---------------------------------------------------------------- Bericht

def bericht(einfach, original=None):
    zeilen = []
    w_einfach = woerter(einfach)

    zeilen.append("== 1. LÄNGE ==")
    if original is not None:
        w_orig = woerter(original)
        diff = len(w_einfach) - len(w_orig)
        status = "OK" if diff <= 0 else f"ZU LANG (+{diff} Wörter) → kürzen"
        zeilen.append(f"Original: {len(w_orig)} Wörter | Einfach: {len(w_einfach)} Wörter | {status}")
    else:
        zeilen.append(f"Einfach: {len(w_einfach)} Wörter (kein Original zum Vergleich)")

    zeilen.append("\n== 2. WÖRTER AUSSERHALB A1/A2 ==")
    unbekannt, komposita = {}, {}
    if not LISTEN:
        zeilen.append("  nicht geprüft (keine A1/A2-Wortlisten im Ordner data/) → Wortschatz selbst prüfen")
    for w in (w_einfach if LISTEN else []):
        if len(w) <= 2 or ist_bekannt(w):
            continue
        z = zerlege(w)
        if z:
            komposita[w] = z
        else:
            unbekannt[w] = unbekannt.get(w, 0) + 1
    if unbekannt:
        for w, n in sorted(unbekannt.items(), key=lambda x: x[0].lower()):
            zeilen.append(f"  - {w}" + (f" ({n}x)" if n > 1 else ""))
        zeilen.append("  → Einfacher ersetzen. Namen, Marken und nötige Fachwörter dürfen bleiben.")
    elif LISTEN:
        zeilen.append("  keine")
    if komposita:
        zeilen.append("  Zusammengesetzt aus bekannten Wörtern (meist verständlich):")
        for w, z in sorted(komposita.items(), key=lambda x: x[0].lower()):
            zeilen.append(f"    · {w} ({z})")

    zeilen.append(f"\n== 3. LANGE SÄTZE (> {MAX_SATZ} Wörter) ==")
    lang = [(len(woerter(s)), s) for s in saetze(einfach) if len(woerter(s)) > MAX_SATZ]
    if lang:
        for n, s in lang:
            zeilen.append(f"  - ({n} Wörter) {s}")
    else:
        zeilen.append("  keine")

    zeilen.append("\n== 4. GRAMMATIK-HINWEISE (B1 und höher) ==")
    gefunden = False
    for s in saetze(einfach):
        h = grammatik(s)
        if h:
            gefunden = True
            zeilen.append(f"  - »{s}«")
            for x in h:
                zeilen.append(f"      · {x}")
    if not gefunden:
        zeilen.append("  keine")

    zeilen.append("\nHinweis: automatische Prüfung, Fehlalarme sind möglich. Im Zweifel selbst entscheiden.")
    return "\n".join(zeilen)


def main():
    p = argparse.ArgumentParser(description="Grobe A2-Prüfung für deutsche Texte")
    p.add_argument("--einfach", required=True, help="Datei mit dem vereinfachten Text")
    p.add_argument("--original", help="Datei mit dem Originaltext (für den Längenvergleich)")
    a = p.parse_args()
    einfach = Path(a.einfach).read_text(encoding="utf-8")
    original = Path(a.original).read_text(encoding="utf-8") if a.original else None
    print(bericht(einfach, original))


if __name__ == "__main__":
    main()
