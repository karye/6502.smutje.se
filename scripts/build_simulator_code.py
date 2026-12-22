#!/usr/bin/env python3
"""build_simulator_code.py — Bygger koddata till kopplingsdäckssimulatorn.

Läser Arduino-, assembler- och konfigurationsfiler från Mega_2560_6502/ och
skriver två filer i docs/assets/simulator/:

  • code-data.js — window.SIMULATOR_CODE med rå text (används för kopiering)
  • code-html.js — window.SIMULATOR_CODE_HTML med Pygments-färgad HTML
    (samma ordning som code-data.js; laddas lazy när Kod-fliken öppnas)

Kör från repots rot:
    python3 scripts/build_simulator_code.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_ROOT = ROOT / "Mega_2560_6502"
OUT = ROOT / "docs" / "assets" / "simulator" / "code-data.js"
OUT_HTML = ROOT / "docs" / "assets" / "simulator" / "code-html.js"

STEP_FILES = {
    "1": ["src/step1.inc"],
    "2": ["src/step2.inc"],
    "3": ["src/step3.inc"],
    "4": ["src/step4.inc"],
    "5": ["src/step5.inc"],
    "6": ["src/step6.inc"],
    "7": ["src/step7.inc"],
    "8": ["src/step8.inc", "asm/program_hello.asm", "scripts/build_asm.py"],
    "9": ["src/step9.inc", "asm/program_fib.asm"],
    "10a": [
        "EEPROM_programmer/EEPROM_programmer.ino",
        "scripts/upload_eeprom.py",
    ],
    "10b": [
        "src/step10.inc",
        "asm/program_hello.asm",
        "asm/program_step10.cfg",
    ],
    "11": [
        "src/step11.inc",
        "asm/step11/program_step11.asm",
        "asm/step11/program_step11.cfg",
    ],
    "12": [
        "asm/standalone/program_standalone.asm",
        "asm/standalone/program_standalone.cfg",
    ],
    "13": [
        "asm/step13/program_irq.asm",
        "asm/step13/program_irq.cfg",
    ],
}

LANG_BY_SUFFIX = {
    ".inc": "Arduino C++",
    ".ino": "Arduino C++",
    ".asm": "6502-assembler",
    ".cfg": "ld65-config",
    ".py": "Python",
}

# Simulatorns språknamn -> Pygments lexer-alias.
PYGMENTS_LEXER_BY_LANG = {
    "Arduino C++": "arduino",
    "6502-assembler": "ca65",
    "Python": "python",
    "ld65-config": "ini",
    "Text": "text",
}


def ensure_pygments():
    """Importera pygments, med venvens site-packages som reserv."""
    try:
        import pygments  # noqa: F401
        return
    except ImportError:
        pass
    for base in (Path(sys.prefix) / "lib", ROOT / ".venv" / "lib"):
        for site in sorted(base.glob("python*/site-packages")):
            if (site / "pygments").is_dir() and str(site) not in sys.path:
                sys.path.insert(0, str(site))
    import pygments  # noqa: F401


def build_code_map():
    code_map = {}
    for step, rel_paths in STEP_FILES.items():
        entries = []
        for rel_path in rel_paths:
            source = SRC_ROOT / rel_path
            if not source.is_file():
                raise FileNotFoundError(f"Källfil saknas: {source}")
            entries.append({
                "name": rel_path,
                "lang": LANG_BY_SUFFIX.get(source.suffix, "Text"),
                "code": source.read_text(encoding="utf-8"),
            })
        code_map[step] = entries
    return code_map


def build_html_map(code_map):
    """Färga varje fil med Pygments (HTML utan yttre <pre>, behåller vitrum exakt)."""
    from pygments import highlight
    from pygments.formatters import HtmlFormatter
    from pygments.lexers import get_lexer_by_name

    formatter = HtmlFormatter(nowrap=True)
    html_map = {}
    for step, entries in code_map.items():
        highlighted = []
        for entry in entries:
            alias = PYGMENTS_LEXER_BY_LANG.get(entry["lang"], "text")
            lexer = get_lexer_by_name(alias, stripnl=False, ensurenl=False)
            highlighted.append(highlight(entry["code"], lexer, formatter))
        html_map[step] = highlighted
    return html_map


def main():
    ensure_pygments()
    code_map = build_code_map()
    html_map = build_html_map(code_map)
    OUT.parent.mkdir(parents=True, exist_ok=True)

    js = (
        "// Genererad av scripts/build_simulator_code.py — redigera inte för hand.\n"
        "window.SIMULATOR_CODE = "
        + json.dumps(code_map, ensure_ascii=False, indent=2)
        + ";\n"
    )
    OUT.write_text(js, encoding="utf-8")

    js_html = (
        "// Genererad av scripts/build_simulator_code.py — redigera inte för hand.\n"
        "window.SIMULATOR_CODE_HTML = "
        + json.dumps(html_map, ensure_ascii=False, indent=2)
        + ";\n"
    )
    OUT_HTML.write_text(js_html, encoding="utf-8")

    total_files = sum(len(v) for v in code_map.values())
    print(
        f"[OK] Skrev {OUT} ({OUT.stat().st_size} bytes) och {OUT_HTML} "
        f"({OUT_HTML.stat().st_size} bytes), {total_files} filer över {len(code_map)} steg"
    )


if __name__ == "__main__":
    main()
