#!/usr/bin/env python3
"""build_simulator_steps.py — Bygger stegbeskrivningar till kopplingsdäckssimulatorn.

Läser markdown-sidorna i docs/ (källan för webbplatsens text) och skriver
docs/assets/simulator/steps-data.js med window.SIMULATOR_STEPS och
window.SIMULATOR_STEP_PAGES.

Panelen i simulatorn visar det berättande innehållet: inledning, mål,
förklarande avsnitt, kontrollista, felsökning och "Vad händer härnäst?".
Pinoutbilder, kopplingsscheman, kopplingstabeller och kodavsnitt utelämnas,
eftersom simulatorn redan visar dem visuellt.

Kör från repots rot:
    python3 scripts/build_simulator_steps.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = DOCS / "assets" / "simulator" / "steps-data.js"

# Steg som har en genererad beskrivning i simulatorn (utökas stegvis).
STEP_SOURCES = {
    "1": "step1.md",
    "2": "step2.md",
    "3": "step3.md",
    "4": "step4.md",
    "5": "step5.md",
    "6": "step6.md",
    "7": "step7.md",
    "8": "step8.md",
    "9": "step9.md",
    "10a": "step10.md",
    "10b": "step10.md",
    "11": "step11.md",
    "12": "step12.md",
    "13": "step13.md",
}

# Alla simulatorsteg -> stegsida, för länken "Öppna hela stegsidan".
STEP_PAGES = {
    "1": "step1.html",
    "2": "step2.html",
    "3": "step3.html",
    "4": "step4.html",
    "5": "step5.html",
    "6": "step6.html",
    "7": "step7.html",
    "8": "step8.html",
    "9": "step9.html",
    "10a": "step10.html",
    "10b": "step10.html",
    "11": "step11.html",
    "12": "step12.html",
    "13": "step13.html",
}

# Avsnitt (## rubriker) som visas i läsläget. Matchas mot början av rubriken.
INCLUDED_SECTIONS = (
    "Mål",
    "Planera kopplingsdäcket",
    "Så här fungerar",
    "Mellansteg",
    "Så här använder man det",
    "Adressavkodning",
    "Klockkedjan",
    "Polling vs. avbrott",
    "Kontrollista innan",
    "Så här felsöker man",
    "Vad händer härnäst?",
    "Sammanfattning — resan",
)

MARKDOWN_EXTENSIONS = [
    "tables",
    "admonition",
    "def_list",
    "attr_list",
    "md_in_html",
    "pymdownx.details",
    "pymdownx.highlight",
    "pymdownx.superfences",
    "pymdownx.tasklist",
]
MARKDOWN_EXTENSION_CONFIGS = {
    "pymdownx.tasklist": {"custom_checkbox": True, "clickable_checkbox": True},
    # Kodblock får Pygments-färger direkt i panelen (utan radnummer och titel).
    "pymdownx.highlight": {
        "auto_title": False,
        "linenums": False,
        "anchor_linenums": False,
        "pygments_lang_class": True,
        "pygments_style": "monokai",
    },
}


def ensure_markdown():
    """Importera markdown/pymdownx/pygments, med venvens site-packages som reserv."""
    try:
        import markdown  # noqa: F401
        import pygments  # noqa: F401
        return
    except ImportError:
        pass
    for base in (Path(sys.prefix) / "lib", ROOT / ".venv" / "lib"):
        for site in sorted(base.glob("python*/site-packages")):
            if (site / "markdown").is_dir() and str(site) not in sys.path:
                sys.path.insert(0, str(site))
    import markdown  # noqa: F401
    import pygments  # noqa: F401


FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
H2_RE = re.compile(r"^##\s+(.*\S)\s*$")
H1_RE = re.compile(r"^#\s+(.*\S)\s*$")


def split_sections(md_text):
    """Dela markdown i inledning (före första ##) och (## rubrik, rader)-par."""
    try:
        lines = md_text.splitlines()
        intro = []
        sections = []
        in_fence = None
        fence_char = ""
        fence_len = 0
        heading = None
        body = intro
        for line in lines:
            fence = FENCE_RE.match(line)
            if in_fence is None:
                if fence:
                    marker = fence.group(1)
                    in_fence, fence_char, fence_len = True, marker[0], len(marker)
            else:
                if fence and fence.group(1)[0] == fence_char and len(fence.group(1)) >= fence_len and not fence.group(2).strip():
                    in_fence = None
            if not in_fence:
                h2 = H2_RE.match(line)
                if h2:
                    heading = h2.group(1).strip()
                    body = []
                    sections.append((heading, body))
                    continue
            body.append(line)
        return intro, sections
    except Exception as exc:  # pragma: no cover - tydligt felmeddelande
        raise SystemExit(f"Kunde inte dela markdown i avsnitt: {exc}")


def clean_html(html: str) -> str:
    """Ta bort simulator-knappar, bilder och gör .md-länkar till .html."""
    # Simulator-knappen högst upp i varje stegsida.
    html = re.sub(r'<p>\s*<a[^>]*class="[^"]*md-button[^"]*"[^>]*>.*?</a>\s*</p>', "", html, flags=re.S)
    # Bilder visas i simulatorn som kopplingsdäck/scheman redan.
    html = re.sub(r"<img\b[^>]*>", "", html)
    html = re.sub(r"<p>\s*</p>", "", html)
    # Relativa länkar mellan stegsidor ska peka på den byggda sajtens .html-sidor.
    def fix_link(match: re.Match[str]) -> str:
        href, anchor = match.group(1), match.group(2) or ""
        return f'href="{href}.html{anchor}"'

    html = re.sub(r'href="(?!https?:|mailto:|#)([^"#]+?)\.md(#[^"]*)?"', fix_link, html)
    return html.strip()


def first_heading(md_text: str) -> str:
    for line in md_text.splitlines():
        m = H1_RE.match(line)
        if m:
            return m.group(1).strip()
    return ""


def render_step(key: str, filename: str) -> dict:
    import markdown

    source = DOCS / filename
    if not source.is_file():
        raise SystemExit(f"Saknar källfil: {source}")
    md_text = source.read_text(encoding="utf-8")
    title = first_heading(md_text)

    intro_lines, sections = split_sections(md_text)
    # Inledningen: hoppa över H1-raden (titeln visas separat).
    intro_body = "\n".join(line for line in intro_lines if not H1_RE.match(line)).strip()

    selected = []
    if intro_body:
        selected.append(intro_body)
    for heading, body in sections:
        low = heading.lower()
        if any(low.startswith(prefix.lower()) for prefix in INCLUDED_SECTIONS):
            selected.append(f"## {heading}\n" + "\n".join(body).strip())

    md = markdown.Markdown(
        extensions=MARKDOWN_EXTENSIONS,
        extension_configs=MARKDOWN_EXTENSION_CONFIGS,
    )
    html = clean_html(md.convert("\n\n".join(selected)))

    return {
        "step": key,
        "title": title,
        "source": f"docs/{filename}",
        "page": STEP_PAGES.get(key, ""),
        "html": html,
    }



META_OUT = DOCS / "assets" / "simulator" / "steps-meta.js"

# Steg som redan har en hårdkodad, utökad STEP_META i simulatorn (behålls orörda).
CURATED_STEPS = {"1", "2", "3"}

SCOPE_TIPS = {
    "4": "Stega med +½ Φ2 eller +1 cykel (eller klicka på knapparna på Däck 3) och följ instruktionshämtningarna.",
    "5": "Följ hur LCD_E pulserar när Arduino skriver tecken till displayen.",
    "6": "Se SYNC markera LDX, INX, STX och JMP i spåret ovanför vågformerna.",
    "7": "VIA styr nu LCD:n. Titta på adressen $4000 och skrivpulserna i oscilloskopet.",
    "8": "Samma hårdvara som steg 7, men koden byggs med ca65 och PlatformIO.",
    "9": "SRAM tar över låga adresser — följ adress- och databussen under Fibonacci-programmet.",
    "10a": "Programmeraren stegar sida för sida; följ adressen som räknas upp.",
    "10b": "Programmet ligger nu i EEPROM:et; resetvektorn läses från $FFFC/$FFFD.",
    "11": "Adressavkodningen delar upp $0000–$7FFF (SRAM), $8000–$BFFF (VIA) och $C000–$FFFF (EEPROM).",
    "12": "Tryck ↻ /RESET (eller på den röda RESET-knappen på Däck 1) för att dra /RESB låg och starta om 1 MHz-datorn.",
    "13": "Klicka på BTN1 på däcket och se hur /IRQ drar processorn in i avbrottsrutinen.",
}

DEFAULT_CHANNELS_BY_NUM = {
    4: ["PHI2", "RESB", "RWB", "ADDR"],
    5: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "LCD_E"],
    6: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "LCD_E"],
    7: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "LCD_E"],
    8: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "LCD_E"],
    9: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "LCD_E", "RAM_CE"],
    10: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "RAM_CE", "ROM_CE"],
    11: ["PHI2", "RESB", "RWB", "ADDR", "DATA", "RAM_CE", "ROM_CE", "LCD_E"],
    12: ["PHI2", "PHI1O", "RESB", "RWB", "ADDR", "DATA"],
    13: ["PHI2", "PHI1O", "RESB", "RWB", "IRQB", "ADDR", "DATA"],
}


def extract_arch_and_prose(html: str):
    """Lyft ut abstract-admonition till arkitekturkortet och returnera (arch_html, prose_html)."""
    m = re.search(r'<div class="admonition abstract">\s*<p class="admonition-title">([\s\S]*?)</p>([\s\S]*?)</div>', html)
    if not m:
        return "", html
    title, body = m.group(1).strip(), m.group(2).strip()
    arch = f"<strong>{title}</strong> " + body
    prose = (html[:m.start()] + html[m.end():]).strip()
    return arch, prose


def extract_checklist(md_text: str, key: str):
    """Plocka komponentrader ur markdown-tabeller under komponent-/verktygsrubriker."""
    items = []
    in_comp = False
    for line in md_text.splitlines():
        heading = re.match(r"^#{2,3}\s+(.*\S)\s*$", line)
        if heading:
            low = heading.group(1).strip().lower()
            in_comp = ("komponent" in low or "verktyg" in low) and "pinout" not in low
            continue
        if not in_comp:
            continue
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if cells[0].lower().startswith(("antal", "verktyg")):
            continue
        qty, comp = cells[0], cells[1]
        name = cells[2] if len(cells) > 2 else ""
        title = (comp + (" — " + name if name else "")).replace("**", "").strip()
        if not title:
            continue
        loc = (qty + " st") if qty and qty not in ("—", "-") else ""
        items.append({
            "id": f"{key}_{len(items) + 1}",
            "net": "",
            "title": title[:90],
            "loc": loc[:40],
        })
        if len(items) >= 10:
            break
    return items


def build_code_entry(key: str):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_simulator_code as codegen  # noqa: E402
    rel_paths = codegen.STEP_FILES.get(key, [])
    chunks = []
    names = []
    for rel in rel_paths:
        source = codegen.SRC_ROOT / rel
        if not source.is_file():
            continue
        names.append(rel)
        chunks.append(f"// ===== {rel} =====\n" + source.read_text(encoding="utf-8"))
    code = "\n\n".join(chunks) if chunks else "// Ingen kod registrerad för detta steg."
    if not names:
        return "Kod", "Ingen kodfil", code
    first = names[0]
    extra = f" m.fl. ({len(names)} filer)" if len(names) > 1 else ""
    base = Path(first).name
    return f"Kod ({base}{extra})", f"Mega_2560_6502/{first}{extra}", code


def build_step_meta(key: str, filename: str, steps: dict) -> dict:
    import markdown
    source = DOCS / filename
    md_text = source.read_text(encoding="utf-8")
    entry = steps.get(key, {})
    html = entry.get("html", "")
    arch, prose = extract_arch_and_prose(html)
    num = int(re.sub(r"\D", "", key) or 1)
    code_tab, code_file, code = build_code_entry(key)
    title = entry.get("title") or first_heading(md_text) or key
    # Första meningen i inledningen blir underrubrik om ingen bättre finns
    plain = re.sub(r"<[^>]+>", "", html)
    first_para = next((p.strip() for p in re.split(r"\n+", plain) if len(p.strip()) > 20), title)
    subtitle = first_para[:150]
    clean_title = re.sub(r"^Steg\s+\S+\s*[—–-]\s*", "", title).strip() or title
    return {
        "badge": f"Steg {key} av {len(STEP_SOURCES)}",
        "kicker": clean_title,
        "tag": "",
        "title": title,
        "subtitle": subtitle,
        "quote": "",
        "arch": arch or f"<strong>{esc_html(clean_title)}:</strong>",
        "prose": prose or "<p>Ingen stegtext hittades.</p>",
        "scopeTip": SCOPE_TIPS.get(key, "Stega med +½ Φ2 eller +1 Cykel och följ signalerna i oscilloskopet."),
        "codeFile": code_file,
        "codeTab": code_tab,
        "defaultChannels": DEFAULT_CHANNELS_BY_NUM.get(num, ["PHI2", "RESB"]),
        "checklist": extract_checklist(md_text, key),
        "code": code,
    }


def esc_html(value: str) -> str:
    return (value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def write_steps_meta(steps: dict) -> None:
    meta = {}
    for key, filename in STEP_SOURCES.items():
        if key in CURATED_STEPS:
            continue
        meta[key] = build_step_meta(key, filename, steps)
    payload = (
        "// Genererad av scripts/build_simulator_steps.py – redigera docs/stepN.md, inte denna fil!\n"
        f"window.SIMULATOR_STEP_KEYS = {json.dumps(list(STEP_SOURCES.keys()), ensure_ascii=False)};\n"
        f"window.SIMULATOR_STEP_META_EXTRA = {json.dumps(meta, ensure_ascii=False, indent=2)};\n"
    )
    META_OUT.write_text(payload, encoding="utf-8")
    print(f"Skrev {META_OUT.relative_to(ROOT)} ({len(payload)} tecken, {len(meta)} genererade steg)")


def main() -> int:
    ensure_markdown()
    steps = {}
    for key, filename in STEP_SOURCES.items():
        entry = render_step(key, filename)
        steps[key] = entry
        print(f"Steg {key}: {entry['title']} – {len(entry['html'])} tecken HTML ({entry['source']})")

    payload = (
        "// Genererad av scripts/build_simulator_steps.py – redigera docs/stepN.md, inte denna fil!\n"
        f"window.SIMULATOR_STEP_PAGES = {json.dumps(STEP_PAGES, ensure_ascii=False, indent=2)};\n"
        f"window.SIMULATOR_STEPS = {json.dumps(steps, ensure_ascii=False, indent=2)};\n"
    )
    OUT.write_text(payload, encoding="utf-8")
    print(f"Skrev {OUT.relative_to(ROOT)} ({len(payload)} tecken)")
    write_steps_meta(steps)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
