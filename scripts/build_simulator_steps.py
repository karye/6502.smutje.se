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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
