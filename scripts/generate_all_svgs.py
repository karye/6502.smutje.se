#!/usr/bin/env python3
"""generate_all_svgs.py — Genererar och XML-validerar samtliga 18 SVG-filer
för 6502.smutje.se (alla 14 kopplingsscheman i docs/schematics/ för Steg 1–13
samt de 4 detaljdiagrammen i docs/pinouts/).

Användning från repots rot:
    python3 scripts/generate_all_svgs.py                # Skriver alla 18 .svg-filer
    python3 scripts/generate_all_svgs.py --update-md    # Uppdaterar även .png -> .svg i docs/step*.md
    python3 scripts/generate_all_svgs.py --png          # Renderar även .png (kräver rsvg-convert, inkscape eller cairosvg)
    python3 scripts/generate_all_svgs.py --only schematics
"""

import argparse
import re
import shutil
import subprocess
from pathlib import Path
import xml.etree.ElementTree as ET

SVGS = {
    "docs/schematics/steg-1.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 876" role="img" aria-label="Steg 1 — Strömmatning och klocka (1 Hz)">
  <defs>
    <pattern id="grid-steg-1" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1260" height="876" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1236" height="852" rx="7" fill="url(#grid-steg-1)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 1 — Strömmatning och klocka (1 Hz)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">W65C02S får +5V, GND, 5× pull-up (10 kΩ), 100 nF avkoppling, /RESET LÅG och 1 Hz klockpuls med LED.</text>
  <line x1="1150.8" y1="34" x2="1165.8" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1170.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="1095.6" y1="34" x2="1110.6" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1115.6" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="1040.3999999999999" y1="34" x2="1055.3999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1060.3999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="912" y="814" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="923" y="831" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-1.svg</text>
  <text x="923" y="847" fill="#64748b" font-family="sans-serif" font-size="9.2">CPU, Arduino, LED, 220Ω, 5×10kΩ, 100nF</text>

  <rect x="212" y="94" width="192" height="702" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="213" y="95" width="190" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="212" y1="125" x2="404" y2="125" stroke="#334155" stroke-width="1.3"/>
  <text x="223" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="394" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">DIP-40</text>

  <rect x="676" y="94" width="224" height="702" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="677" y="95" width="222" height="30" rx="6" fill="#dbeafe"/>
  <line x1="676" y1="125" x2="900" y2="125" stroke="#2563eb" stroke-width="1.3"/>
  <text x="687" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="890" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <line x1="286" y1="94" x2="286" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="286" y1="79" x2="286" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="279" y1="70" x2="293" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="286" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 8)</text>
  <text x="286" y="140" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">VDD</text>
  <line x1="176" y1="79" x2="286" y2="79" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="286" cy="79" r="2.8" fill="#dc2626"/>
  <line x1="176" y1="79" x2="176" y2="136.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="168" y1="136.5" x2="184" y2="136.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="168" y1="143.5" x2="184" y2="143.5" stroke="#334155" stroke-width="2.2"/>
  <text x="164" y="139" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">C1</text>
  <text x="164" y="150" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.5">100nF</text>
  <line x1="176" y1="143.5" x2="176" y2="158" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="176" y1="158" x2="176" y2="166" stroke="#334155" stroke-width="1.8"/>
  <line x1="167" y1="166" x2="185" y2="166" stroke="#334155" stroke-width="2.1"/>
  <line x1="170" y1="170" x2="182" y2="170" stroke="#334155" stroke-width="1.8"/>
  <line x1="173.2" y1="174" x2="178.8" y2="174" stroke="#334155" stroke-width="1.6"/>

  <line x1="286" y1="796" x2="286" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="286" y1="808" x2="286" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="277" y1="816" x2="295" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="280" y1="820" x2="292" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="283.2" y1="824" x2="288.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <text x="286" y="785" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 21)</text>

  <line x1="788" y1="94" x2="788" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="788" y1="79" x2="788" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="781" y1="70" x2="795" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="788" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V</text>
  <line x1="788" y1="796" x2="788" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="788" y1="808" x2="788" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="779" y1="816" x2="797" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="782" y1="820" x2="794" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="785.2" y1="824" x2="790.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <line x1="38" y1="216" x2="170" y2="216" stroke="#dc2626" stroke-width="1.8"/>

  <line x1="104" y1="216" x2="104" y2="207" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="97" y1="207" x2="111" y2="207" stroke="#dc2626" stroke-width="2.4"/>
  <text x="104" y="203" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (5×10kΩ)</text>

  <line x1="38" y1="216" x2="38" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="32" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="38" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R1</text>
  <line x1="38" y1="262" x2="38" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="38" y1="310" x2="212" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="307" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">2</text>
  <text x="222" y="314" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">RDY</text>

  <line x1="71" y1="216" x2="71" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="65" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="71" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R2</text>
  <line x1="71" y1="262" x2="71" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="71" y1="344" x2="212" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="341" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">4</text>
  <text x="222" y="348" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">IRQ</text><line x1="222.0" y1="337.9" x2="241.2" y2="337.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="104" y1="216" x2="104" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="98" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="104" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R3</text>
  <line x1="104" y1="262" x2="104" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="104" y1="378" x2="212" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="375" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">6</text>
  <text x="222" y="382" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">NMI</text><line x1="222.0" y1="371.9" x2="241.2" y2="371.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="137" y1="216" x2="137" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="131" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="137" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R4</text>
  <line x1="137" y1="262" x2="137" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="137" y1="412" x2="212" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="409" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">36</text>
  <text x="222" y="416" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">BE</text>

  <line x1="170" y1="216" x2="170" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="164" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R5</text>
  <line x1="170" y1="262" x2="170" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="170" y1="446" x2="212" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="443" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">38</text>
  <text x="222" y="450" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">SO</text><line x1="222.0" y1="439.9" x2="234.8" y2="439.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="404" y1="148" x2="676" y2="148" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="145" fill="#64748b" font-family="monospace" font-size="8.8">40</text>
  <text x="394" y="152" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">RESET</text><line x1="363.5" y1="142.4" x2="394.0" y2="142.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="686" y="152" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D4 (hålls LÅG)</text>

  <line x1="404" y1="170" x2="412" y2="170" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="394" y="174" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.8" font-weight="600">R/W</text>
  <text x="686" y="174" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.8" font-weight="600">D3</text>

  <line x1="404" y1="192" x2="412" y2="192" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="394" y="196" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.8" font-weight="600">SYNC</text>
  <text x="686" y="196" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.8" font-weight="600">D13</text>

  <line x1="404" y1="216" x2="676" y2="216" stroke="#16a34a" stroke-width="2.1"/>
  <text x="409" y="213" fill="#64748b" font-family="monospace" font-size="8.8">37</text>
  <text x="394" y="220" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">PHI2</text>
  <text x="686" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (PHI2 1 Hz)</text>
  <circle cx="598" cy="216" r="3" fill="#16a34a"/>
  <line x1="598" y1="216" x2="598" y2="228" stroke="#16a34a" stroke-width="1.6"/>
  <rect x="593" y="228" width="10" height="22" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="589" y="242" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="8.6" font-weight="600">R6 220Ω</text>
  <line x1="598" y1="250" x2="598" y2="260" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="591,260 605,260 598,272" fill="#fecaca" stroke="#dc2626" stroke-width="1.7"/>
  <line x1="591" y1="272" x2="605" y2="272" stroke="#dc2626" stroke-width="2"/>
  <text x="588" y="270" text-anchor="end" fill="#dc2626" font-family="monospace" font-size="8.8" font-weight="700">D1 LED</text>
  <line x1="598" y1="272" x2="598" y2="280" stroke="#334155" stroke-width="1.6"/>
  
  <line x1="598" y1="280" x2="598" y2="288" stroke="#334155" stroke-width="1.8"/>
  <line x1="589" y1="288" x2="607" y2="288" stroke="#334155" stroke-width="2.1"/>
  <line x1="592" y1="292" x2="604" y2="292" stroke="#334155" stroke-width="1.8"/>
  <line x1="595.2" y1="296" x2="600.8" y2="296" stroke="#334155" stroke-width="1.6"/>

  <line x1="404" y1="310" x2="411" y2="310" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="310" x2="676" y2="310" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="313.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A0</text>
  <text x="685" y="313.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A0</text>

  <line x1="404" y1="326" x2="411" y2="326" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="326" x2="676" y2="326" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="329.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A1</text>
  <text x="685" y="329.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A1</text>

  <line x1="404" y1="342" x2="411" y2="342" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="342" x2="676" y2="342" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="345.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A2</text>
  <text x="685" y="345.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A2</text>

  <line x1="404" y1="358" x2="411" y2="358" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="358" x2="676" y2="358" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="361.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A3</text>
  <text x="685" y="361.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A3</text>

  <line x1="404" y1="374" x2="411" y2="374" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="374" x2="676" y2="374" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="377.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A4</text>
  <text x="685" y="377.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A4</text>

  <line x1="404" y1="390" x2="411" y2="390" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="390" x2="676" y2="390" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="393.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A5</text>
  <text x="685" y="393.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A5</text>

  <line x1="404" y1="406" x2="411" y2="406" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="406" x2="676" y2="406" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="409.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A6</text>
  <text x="685" y="409.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A6</text>

  <line x1="404" y1="422" x2="411" y2="422" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="422" x2="676" y2="422" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="425.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A7</text>
  <text x="685" y="425.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A7</text>

  <line x1="404" y1="443" x2="411" y2="443" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="443" x2="676" y2="443" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="446.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A8</text>
  <text x="685" y="446.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A8</text>

  <line x1="404" y1="459" x2="411" y2="459" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="459" x2="676" y2="459" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="462.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A9</text>
  <text x="685" y="462.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A9</text>

  <line x1="404" y1="475" x2="411" y2="475" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="475" x2="676" y2="475" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="478.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A10</text>
  <text x="685" y="478.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A10</text>

  <line x1="404" y1="491" x2="411" y2="491" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="491" x2="676" y2="491" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="494.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A11</text>
  <text x="685" y="494.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A11</text>

  <line x1="404" y1="507" x2="411" y2="507" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="507" x2="676" y2="507" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="510.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A12</text>
  <text x="685" y="510.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A12</text>

  <line x1="404" y1="523" x2="411" y2="523" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="523" x2="676" y2="523" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="526.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A13</text>
  <text x="685" y="526.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A13</text>

  <line x1="404" y1="539" x2="411" y2="539" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="539" x2="676" y2="539" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="542.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A14</text>
  <text x="685" y="542.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A14</text>

  <line x1="404" y1="555" x2="411" y2="555" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="555" x2="676" y2="555" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="558.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">A15</text>
  <text x="685" y="558.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">A15</text>

  <line x1="404" y1="594" x2="411" y2="594" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="594" x2="676" y2="594" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="597.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D0</text>
  <text x="685" y="597.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D22</text>

  <line x1="404" y1="611.5" x2="411" y2="611.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="611.5" x2="676" y2="611.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="614.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D1</text>
  <text x="685" y="614.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D23</text>

  <line x1="404" y1="629" x2="411" y2="629" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="629" x2="676" y2="629" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="632.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D2</text>
  <text x="685" y="632.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D24</text>

  <line x1="404" y1="646.5" x2="411" y2="646.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="646.5" x2="676" y2="646.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="649.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D3</text>
  <text x="685" y="649.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D25</text>

  <line x1="404" y1="664" x2="411" y2="664" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="664" x2="676" y2="664" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="667.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D4</text>
  <text x="685" y="667.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D26</text>

  <line x1="404" y1="681.5" x2="411" y2="681.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="681.5" x2="676" y2="681.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="684.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D5</text>
  <text x="685" y="684.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D27</text>

  <line x1="404" y1="699" x2="411" y2="699" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="699" x2="676" y2="699" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="702.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D6</text>
  <text x="685" y="702.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D28</text>

  <line x1="404" y1="716.5" x2="411" y2="716.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="716.5" x2="676" y2="716.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="719.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D7</text>
  <text x="685" y="719.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D29</text>

  <text x="685" y="747.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D11</text>
  <text x="685" y="779.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D12</text>
</svg>''',
    "docs/schematics/steg-2.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 876" role="img" aria-label="Steg 2 — Adressbuss (A0–A15) och kontrollerad reset">
  <defs>
    <pattern id="grid-steg-2" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1260" height="876" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1236" height="852" rx="7" fill="url(#grid-steg-2)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 2 — Adressbuss (A0–A15) och kontrollerad reset</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">16 adresslinjer kopplas till PORTF (A0–A7) och PORTK (A8–A15). CPU:n lämnar reset och läser $FFFC / $FFFD.</text>
  <line x1="1106" y1="34" x2="1121" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1126" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress (A0–A15)</text>
  <line x1="1018.8" y1="34" x2="1033.8" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1038.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="963.5999999999999" y1="34" x2="978.5999999999999" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="983.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="908.3999999999999" y1="34" x2="923.3999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="928.3999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="912" y="814" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="923" y="831" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-2.svg</text>
  <text x="923" y="847" fill="#64748b" font-family="sans-serif" font-size="9.2">+16 adresskablar (A0–A15), aktiv /RESET</text>

  <rect x="212" y="94" width="192" height="702" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="213" y="95" width="190" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="212" y1="125" x2="404" y2="125" stroke="#334155" stroke-width="1.3"/>
  <text x="223" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="394" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">DIP-40</text>

  <rect x="676" y="94" width="224" height="702" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="677" y="95" width="222" height="30" rx="6" fill="#dbeafe"/>
  <line x1="676" y1="125" x2="900" y2="125" stroke="#2563eb" stroke-width="1.3"/>
  <text x="687" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="890" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <line x1="286" y1="94" x2="286" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="286" y1="79" x2="286" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="279" y1="70" x2="293" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="286" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 8)</text>
  <text x="286" y="140" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">VDD</text>
  <line x1="176" y1="79" x2="286" y2="79" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="286" cy="79" r="2.8" fill="#dc2626"/>
  <line x1="176" y1="79" x2="176" y2="136.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="168" y1="136.5" x2="184" y2="136.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="168" y1="143.5" x2="184" y2="143.5" stroke="#334155" stroke-width="2.2"/>
  <text x="164" y="139" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">C1</text>
  <text x="164" y="150" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.5">100nF</text>
  <line x1="176" y1="143.5" x2="176" y2="158" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="176" y1="158" x2="176" y2="166" stroke="#334155" stroke-width="1.8"/>
  <line x1="167" y1="166" x2="185" y2="166" stroke="#334155" stroke-width="2.1"/>
  <line x1="170" y1="170" x2="182" y2="170" stroke="#334155" stroke-width="1.8"/>
  <line x1="173.2" y1="174" x2="178.8" y2="174" stroke="#334155" stroke-width="1.6"/>

  <line x1="286" y1="796" x2="286" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="286" y1="808" x2="286" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="277" y1="816" x2="295" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="280" y1="820" x2="292" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="283.2" y1="824" x2="288.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <text x="286" y="785" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 21)</text>

  <line x1="788" y1="94" x2="788" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="788" y1="79" x2="788" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="781" y1="70" x2="795" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="788" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V</text>
  <line x1="788" y1="796" x2="788" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="788" y1="808" x2="788" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="779" y1="816" x2="797" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="782" y1="820" x2="794" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="785.2" y1="824" x2="790.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <line x1="38" y1="216" x2="170" y2="216" stroke="#dc2626" stroke-width="1.8"/>

  <line x1="104" y1="216" x2="104" y2="207" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="97" y1="207" x2="111" y2="207" stroke="#dc2626" stroke-width="2.4"/>
  <text x="104" y="203" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (5×10kΩ)</text>

  <line x1="38" y1="216" x2="38" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="32" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="38" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R1</text>
  <line x1="38" y1="262" x2="38" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="38" y1="310" x2="212" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="307" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">2</text>
  <text x="222" y="314" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">RDY</text>

  <line x1="71" y1="216" x2="71" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="65" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="71" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R2</text>
  <line x1="71" y1="262" x2="71" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="71" y1="344" x2="212" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="341" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">4</text>
  <text x="222" y="348" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">IRQ</text><line x1="222.0" y1="337.9" x2="241.2" y2="337.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="104" y1="216" x2="104" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="98" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="104" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R3</text>
  <line x1="104" y1="262" x2="104" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="104" y1="378" x2="212" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="375" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">6</text>
  <text x="222" y="382" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">NMI</text><line x1="222.0" y1="371.9" x2="241.2" y2="371.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="137" y1="216" x2="137" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="131" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="137" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R4</text>
  <line x1="137" y1="262" x2="137" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="137" y1="412" x2="212" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="409" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">36</text>
  <text x="222" y="416" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">BE</text>

  <line x1="170" y1="216" x2="170" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="164" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R5</text>
  <line x1="170" y1="262" x2="170" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="170" y1="446" x2="212" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="443" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">38</text>
  <text x="222" y="450" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">SO</text><line x1="222.0" y1="439.9" x2="234.8" y2="439.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="404" y1="148" x2="676" y2="148" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="145" fill="#64748b" font-family="monospace" font-size="8.8">40</text>
  <text x="394" y="152" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">RESET</text><line x1="363.5" y1="142.4" x2="394.0" y2="142.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="686" y="152" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D4 (/RESET)</text>

  <line x1="404" y1="170" x2="412" y2="170" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="394" y="174" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.8" font-weight="600">R/W</text>
  <text x="686" y="174" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.8" font-weight="600">D3</text>

  <line x1="404" y1="192" x2="412" y2="192" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="394" y="196" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.8" font-weight="600">SYNC</text>
  <text x="686" y="196" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.8" font-weight="600">D13</text>

  <line x1="404" y1="216" x2="676" y2="216" stroke="#16a34a" stroke-width="2.1"/>
  <text x="409" y="213" fill="#64748b" font-family="monospace" font-size="8.8">37</text>
  <text x="394" y="220" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">PHI2</text>
  <text x="686" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (PHI2 500 Hz)</text>
  <circle cx="598" cy="216" r="3" fill="#16a34a"/>
  <line x1="598" y1="216" x2="598" y2="228" stroke="#16a34a" stroke-width="1.6"/>
  <rect x="593" y="228" width="10" height="22" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="589" y="242" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="8.6" font-weight="600">R6 220Ω</text>
  <line x1="598" y1="250" x2="598" y2="260" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="591,260 605,260 598,272" fill="#fecaca" stroke="#dc2626" stroke-width="1.7"/>
  <line x1="591" y1="272" x2="605" y2="272" stroke="#dc2626" stroke-width="2"/>
  <text x="588" y="270" text-anchor="end" fill="#dc2626" font-family="monospace" font-size="8.8" font-weight="700">D1 LED</text>
  <line x1="598" y1="272" x2="598" y2="280" stroke="#334155" stroke-width="1.6"/>
  
  <line x1="598" y1="280" x2="598" y2="288" stroke="#334155" stroke-width="1.8"/>
  <line x1="589" y1="288" x2="607" y2="288" stroke="#334155" stroke-width="2.1"/>
  <line x1="592" y1="292" x2="604" y2="292" stroke="#334155" stroke-width="1.8"/>
  <line x1="595.2" y1="296" x2="600.8" y2="296" stroke="#334155" stroke-width="1.6"/>
  <text x="522" y="298" text-anchor="middle" fill="#b45309" font-family="sans-serif" font-size="9.8" font-weight="700">ADRESSBUSS A0–A15 (16 ledningar → PORTF &amp; PORTK)</text>

  <line x1="404" y1="310" x2="676" y2="310" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="307.8" fill="#64748b" font-family="monospace" font-size="8">9</text>
  <text x="395" y="313.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0</text>
  <text x="685" y="313.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0 (PF0)</text>

  <line x1="404" y1="326" x2="676" y2="326" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="323.8" fill="#64748b" font-family="monospace" font-size="8">10</text>
  <text x="395" y="329.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1</text>
  <text x="685" y="329.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1 (PF1)</text>

  <line x1="404" y1="342" x2="676" y2="342" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="339.8" fill="#64748b" font-family="monospace" font-size="8">11</text>
  <text x="395" y="345.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2</text>
  <text x="685" y="345.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2 (PF2)</text>

  <line x1="404" y1="358" x2="676" y2="358" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="355.8" fill="#64748b" font-family="monospace" font-size="8">12</text>
  <text x="395" y="361.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3</text>
  <text x="685" y="361.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3 (PF3)</text>

  <line x1="404" y1="374" x2="676" y2="374" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="371.8" fill="#64748b" font-family="monospace" font-size="8">13</text>
  <text x="395" y="377.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4</text>
  <text x="685" y="377.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4 (PF4)</text>

  <line x1="404" y1="390" x2="676" y2="390" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="387.8" fill="#64748b" font-family="monospace" font-size="8">14</text>
  <text x="395" y="393.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5</text>
  <text x="685" y="393.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5 (PF5)</text>

  <line x1="404" y1="406" x2="676" y2="406" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="403.8" fill="#64748b" font-family="monospace" font-size="8">15</text>
  <text x="395" y="409.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6</text>
  <text x="685" y="409.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6 (PF6)</text>

  <line x1="404" y1="422" x2="676" y2="422" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="419.8" fill="#64748b" font-family="monospace" font-size="8">16</text>
  <text x="395" y="425.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7</text>
  <text x="685" y="425.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7 (PF7)</text>

  <line x1="404" y1="443" x2="676" y2="443" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="440.8" fill="#64748b" font-family="monospace" font-size="8">17</text>
  <text x="395" y="446.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8</text>
  <text x="685" y="446.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8 (PK0)</text>

  <line x1="404" y1="459" x2="676" y2="459" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="456.8" fill="#64748b" font-family="monospace" font-size="8">18</text>
  <text x="395" y="462.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9</text>
  <text x="685" y="462.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9 (PK1)</text>

  <line x1="404" y1="475" x2="676" y2="475" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="472.8" fill="#64748b" font-family="monospace" font-size="8">19</text>
  <text x="395" y="478.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10</text>
  <text x="685" y="478.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10 (PK2)</text>

  <line x1="404" y1="491" x2="676" y2="491" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="488.8" fill="#64748b" font-family="monospace" font-size="8">20</text>
  <text x="395" y="494.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11</text>
  <text x="685" y="494.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11 (PK3)</text>

  <line x1="404" y1="507" x2="676" y2="507" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="504.8" fill="#64748b" font-family="monospace" font-size="8">22</text>
  <text x="395" y="510.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12</text>
  <text x="685" y="510.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12 (PK4)</text>

  <line x1="404" y1="523" x2="676" y2="523" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="520.8" fill="#64748b" font-family="monospace" font-size="8">23</text>
  <text x="395" y="526.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13</text>
  <text x="685" y="526.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13 (PK5)</text>

  <line x1="404" y1="539" x2="676" y2="539" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="536.8" fill="#64748b" font-family="monospace" font-size="8">24</text>
  <text x="395" y="542.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14</text>
  <text x="685" y="542.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14 (PK6)</text>

  <line x1="404" y1="555" x2="676" y2="555" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="552.8" fill="#64748b" font-family="monospace" font-size="8">25</text>
  <text x="395" y="558.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15</text>
  <text x="685" y="558.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15 (PK7)</text>

  <line x1="404" y1="594" x2="411" y2="594" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="594" x2="676" y2="594" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="597.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D0</text>
  <text x="685" y="597.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D22</text>

  <line x1="404" y1="611.5" x2="411" y2="611.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="611.5" x2="676" y2="611.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="614.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D1</text>
  <text x="685" y="614.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D23</text>

  <line x1="404" y1="629" x2="411" y2="629" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="629" x2="676" y2="629" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="632.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D2</text>
  <text x="685" y="632.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D24</text>

  <line x1="404" y1="646.5" x2="411" y2="646.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="646.5" x2="676" y2="646.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="649.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D3</text>
  <text x="685" y="649.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D25</text>

  <line x1="404" y1="664" x2="411" y2="664" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="664" x2="676" y2="664" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="667.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D4</text>
  <text x="685" y="667.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D26</text>

  <line x1="404" y1="681.5" x2="411" y2="681.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="681.5" x2="676" y2="681.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="684.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D5</text>
  <text x="685" y="684.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D27</text>

  <line x1="404" y1="699" x2="411" y2="699" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="699" x2="676" y2="699" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="702.4" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D6</text>
  <text x="685" y="702.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D28</text>

  <line x1="404" y1="716.5" x2="411" y2="716.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <line x1="669" y1="716.5" x2="676" y2="716.5" stroke="#e2e8f0" stroke-width="1.4"/>
  <text x="395" y="719.9" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.2" font-weight="600">D7</text>
  <text x="685" y="719.9" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D29</text>

  <text x="685" y="747.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D11</text>
  <text x="685" y="779.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D12</text>
</svg>''',
    "docs/schematics/steg-3.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 876" role="img" aria-label="Steg 3 — Databuss (D0–D7 via 100 Ω), R/W och minnesemulering">
  <defs>
    <pattern id="grid-steg-3" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1260" height="876" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1236" height="852" rx="7" fill="url(#grid-steg-3)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 3 — Databuss (D0–D7 via 100 Ω), R/W och minnesemulering</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">8 dubbelriktade datalinjer skyddas med 100 Ω motstånd till PORTA (D22–D29). R/W styr bussriktningen.</text>
  <line x1="1125.2" y1="34" x2="1140.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1145.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data (D0–D7)</text>
  <line x1="993.2" y1="34" x2="1008.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1013.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress (A0–A15)</text>
  <line x1="906" y1="34" x2="921" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="926" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="850.8" y1="34" x2="865.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="870.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="795.5999999999999" y1="34" x2="810.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="815.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="912" y="814" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="923" y="831" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-3.svg</text>
  <text x="923" y="847" fill="#64748b" font-family="sans-serif" font-size="9.2">+8×100Ω skyddsmotstånd, +D0–D7, +R/W</text>

  <rect x="212" y="94" width="192" height="702" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="213" y="95" width="190" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="212" y1="125" x2="404" y2="125" stroke="#334155" stroke-width="1.3"/>
  <text x="223" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="394" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">DIP-40</text>

  <rect x="676" y="94" width="224" height="702" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="677" y="95" width="222" height="30" rx="6" fill="#dbeafe"/>
  <line x1="676" y1="125" x2="900" y2="125" stroke="#2563eb" stroke-width="1.3"/>
  <text x="687" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="890" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <line x1="286" y1="94" x2="286" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="286" y1="79" x2="286" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="279" y1="70" x2="293" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="286" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 8)</text>
  <text x="286" y="140" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">VDD</text>
  <line x1="176" y1="79" x2="286" y2="79" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="286" cy="79" r="2.8" fill="#dc2626"/>
  <line x1="176" y1="79" x2="176" y2="136.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="168" y1="136.5" x2="184" y2="136.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="168" y1="143.5" x2="184" y2="143.5" stroke="#334155" stroke-width="2.2"/>
  <text x="164" y="139" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">C1</text>
  <text x="164" y="150" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.5">100nF</text>
  <line x1="176" y1="143.5" x2="176" y2="158" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="176" y1="158" x2="176" y2="166" stroke="#334155" stroke-width="1.8"/>
  <line x1="167" y1="166" x2="185" y2="166" stroke="#334155" stroke-width="2.1"/>
  <line x1="170" y1="170" x2="182" y2="170" stroke="#334155" stroke-width="1.8"/>
  <line x1="173.2" y1="174" x2="178.8" y2="174" stroke="#334155" stroke-width="1.6"/>

  <line x1="286" y1="796" x2="286" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="286" y1="808" x2="286" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="277" y1="816" x2="295" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="280" y1="820" x2="292" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="283.2" y1="824" x2="288.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <text x="286" y="785" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 21)</text>

  <line x1="788" y1="94" x2="788" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="788" y1="79" x2="788" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="781" y1="70" x2="795" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="788" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V</text>
  <line x1="788" y1="796" x2="788" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="788" y1="808" x2="788" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="779" y1="816" x2="797" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="782" y1="820" x2="794" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="785.2" y1="824" x2="790.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <line x1="38" y1="216" x2="170" y2="216" stroke="#dc2626" stroke-width="1.8"/>

  <line x1="104" y1="216" x2="104" y2="207" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="97" y1="207" x2="111" y2="207" stroke="#dc2626" stroke-width="2.4"/>
  <text x="104" y="203" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (5×10kΩ)</text>

  <line x1="38" y1="216" x2="38" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="32" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="38" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R1</text>
  <line x1="38" y1="262" x2="38" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="38" y1="310" x2="212" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="307" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">2</text>
  <text x="222" y="314" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">RDY</text>

  <line x1="71" y1="216" x2="71" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="65" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="71" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R2</text>
  <line x1="71" y1="262" x2="71" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="71" y1="344" x2="212" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="341" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">4</text>
  <text x="222" y="348" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">IRQ</text><line x1="222.0" y1="337.9" x2="241.2" y2="337.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="104" y1="216" x2="104" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="98" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="104" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R3</text>
  <line x1="104" y1="262" x2="104" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="104" y1="378" x2="212" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="375" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">6</text>
  <text x="222" y="382" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">NMI</text><line x1="222.0" y1="371.9" x2="241.2" y2="371.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="137" y1="216" x2="137" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="131" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="137" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R4</text>
  <line x1="137" y1="262" x2="137" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="137" y1="412" x2="212" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="409" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">36</text>
  <text x="222" y="416" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">BE</text>

  <line x1="170" y1="216" x2="170" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="164" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R5</text>
  <line x1="170" y1="262" x2="170" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="170" y1="446" x2="212" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="443" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">38</text>
  <text x="222" y="450" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">SO</text><line x1="222.0" y1="439.9" x2="234.8" y2="439.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="404" y1="148" x2="676" y2="148" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="145" fill="#64748b" font-family="monospace" font-size="8.8">40</text>
  <text x="394" y="152" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">RESET</text><line x1="363.5" y1="142.4" x2="394.0" y2="142.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="686" y="152" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D4 (/RESET)</text>

  <line x1="404" y1="170" x2="676" y2="170" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="167" fill="#64748b" font-family="monospace" font-size="8.8">34</text>
  <text x="394" y="174" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">R/W</text>
  <text x="686" y="174" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D3 (R/W in)</text>

  <line x1="404" y1="192" x2="412" y2="192" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="394" y="196" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="9.8" font-weight="600">SYNC</text>
  <text x="686" y="196" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.8" font-weight="600">D13</text>

  <line x1="404" y1="216" x2="676" y2="216" stroke="#16a34a" stroke-width="2.1"/>
  <text x="409" y="213" fill="#64748b" font-family="monospace" font-size="8.8">37</text>
  <text x="394" y="220" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">PHI2</text>
  <text x="686" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (PHI2 500 Hz)</text>
  <circle cx="598" cy="216" r="3" fill="#16a34a"/>
  <line x1="598" y1="216" x2="598" y2="228" stroke="#16a34a" stroke-width="1.6"/>
  <rect x="593" y="228" width="10" height="22" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="589" y="242" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="8.6" font-weight="600">R6 220Ω</text>
  <line x1="598" y1="250" x2="598" y2="260" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="591,260 605,260 598,272" fill="#fecaca" stroke="#dc2626" stroke-width="1.7"/>
  <line x1="591" y1="272" x2="605" y2="272" stroke="#dc2626" stroke-width="2"/>
  <text x="588" y="270" text-anchor="end" fill="#dc2626" font-family="monospace" font-size="8.8" font-weight="700">D1 LED</text>
  <line x1="598" y1="272" x2="598" y2="280" stroke="#334155" stroke-width="1.6"/>
  
  <line x1="598" y1="280" x2="598" y2="288" stroke="#334155" stroke-width="1.8"/>
  <line x1="589" y1="288" x2="607" y2="288" stroke="#334155" stroke-width="2.1"/>
  <line x1="592" y1="292" x2="604" y2="292" stroke="#334155" stroke-width="1.8"/>
  <line x1="595.2" y1="296" x2="600.8" y2="296" stroke="#334155" stroke-width="1.6"/>
  <text x="522" y="298" text-anchor="middle" fill="#b45309" font-family="sans-serif" font-size="9.8" font-weight="700">ADRESSBUSS A0–A15 (16 ledningar → PORTF &amp; PORTK)</text>

  <line x1="404" y1="310" x2="676" y2="310" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="307.8" fill="#64748b" font-family="monospace" font-size="8">9</text>
  <text x="395" y="313.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0</text>
  <text x="685" y="313.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0 (PF0)</text>

  <line x1="404" y1="326" x2="676" y2="326" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="323.8" fill="#64748b" font-family="monospace" font-size="8">10</text>
  <text x="395" y="329.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1</text>
  <text x="685" y="329.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1 (PF1)</text>

  <line x1="404" y1="342" x2="676" y2="342" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="339.8" fill="#64748b" font-family="monospace" font-size="8">11</text>
  <text x="395" y="345.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2</text>
  <text x="685" y="345.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2 (PF2)</text>

  <line x1="404" y1="358" x2="676" y2="358" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="355.8" fill="#64748b" font-family="monospace" font-size="8">12</text>
  <text x="395" y="361.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3</text>
  <text x="685" y="361.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3 (PF3)</text>

  <line x1="404" y1="374" x2="676" y2="374" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="371.8" fill="#64748b" font-family="monospace" font-size="8">13</text>
  <text x="395" y="377.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4</text>
  <text x="685" y="377.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4 (PF4)</text>

  <line x1="404" y1="390" x2="676" y2="390" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="387.8" fill="#64748b" font-family="monospace" font-size="8">14</text>
  <text x="395" y="393.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5</text>
  <text x="685" y="393.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5 (PF5)</text>

  <line x1="404" y1="406" x2="676" y2="406" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="403.8" fill="#64748b" font-family="monospace" font-size="8">15</text>
  <text x="395" y="409.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6</text>
  <text x="685" y="409.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6 (PF6)</text>

  <line x1="404" y1="422" x2="676" y2="422" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="419.8" fill="#64748b" font-family="monospace" font-size="8">16</text>
  <text x="395" y="425.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7</text>
  <text x="685" y="425.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7 (PF7)</text>

  <line x1="404" y1="443" x2="676" y2="443" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="440.8" fill="#64748b" font-family="monospace" font-size="8">17</text>
  <text x="395" y="446.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8</text>
  <text x="685" y="446.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8 (PK0)</text>

  <line x1="404" y1="459" x2="676" y2="459" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="456.8" fill="#64748b" font-family="monospace" font-size="8">18</text>
  <text x="395" y="462.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9</text>
  <text x="685" y="462.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9 (PK1)</text>

  <line x1="404" y1="475" x2="676" y2="475" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="472.8" fill="#64748b" font-family="monospace" font-size="8">19</text>
  <text x="395" y="478.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10</text>
  <text x="685" y="478.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10 (PK2)</text>

  <line x1="404" y1="491" x2="676" y2="491" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="488.8" fill="#64748b" font-family="monospace" font-size="8">20</text>
  <text x="395" y="494.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11</text>
  <text x="685" y="494.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11 (PK3)</text>

  <line x1="404" y1="507" x2="676" y2="507" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="504.8" fill="#64748b" font-family="monospace" font-size="8">22</text>
  <text x="395" y="510.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12</text>
  <text x="685" y="510.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12 (PK4)</text>

  <line x1="404" y1="523" x2="676" y2="523" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="520.8" fill="#64748b" font-family="monospace" font-size="8">23</text>
  <text x="395" y="526.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13</text>
  <text x="685" y="526.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13 (PK5)</text>

  <line x1="404" y1="539" x2="676" y2="539" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="536.8" fill="#64748b" font-family="monospace" font-size="8">24</text>
  <text x="395" y="542.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14</text>
  <text x="685" y="542.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14 (PK6)</text>

  <line x1="404" y1="555" x2="676" y2="555" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="552.8" fill="#64748b" font-family="monospace" font-size="8">25</text>
  <text x="395" y="558.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15</text>
  <text x="685" y="558.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15 (PK7)</text>
  <text x="540" y="582" text-anchor="middle" fill="#1d4ed8" font-family="sans-serif" font-size="9.8" font-weight="700">DATABUSS D0–D7 (8 × 100 Ω skyddsmotstånd ↔ PORTA)</text>

  <line x1="404" y1="594" x2="522" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="588.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="597" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="594" x2="676" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="591.8" fill="#64748b" font-family="monospace" font-size="8">33</text>
  <text x="395" y="597.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D0</text>
  <text x="685" y="597.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22 (PA0)</text>

  <line x1="404" y1="611.5" x2="522" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="605.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="614.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="611.5" x2="676" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="609.3" fill="#64748b" font-family="monospace" font-size="8">32</text>
  <text x="395" y="614.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D1</text>
  <text x="685" y="614.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D23 (PA1)</text>

  <line x1="404" y1="629" x2="522" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="623.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="632" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="629" x2="676" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="626.8" fill="#64748b" font-family="monospace" font-size="8">31</text>
  <text x="395" y="632.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2</text>
  <text x="685" y="632.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D24 (PA2)</text>

  <line x1="404" y1="646.5" x2="522" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="640.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="649.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="646.5" x2="676" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="644.3" fill="#64748b" font-family="monospace" font-size="8">30</text>
  <text x="395" y="649.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D3</text>
  <text x="685" y="649.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D25 (PA3)</text>

  <line x1="404" y1="664" x2="522" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="658.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="667" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="664" x2="676" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="661.8" fill="#64748b" font-family="monospace" font-size="8">29</text>
  <text x="395" y="667.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4</text>
  <text x="685" y="667.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D26 (PA4)</text>

  <line x1="404" y1="681.5" x2="522" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="675.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="684.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="681.5" x2="676" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="679.3" fill="#64748b" font-family="monospace" font-size="8">28</text>
  <text x="395" y="684.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D5</text>
  <text x="685" y="684.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D27 (PA5)</text>

  <line x1="404" y1="699" x2="522" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="693.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="702" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="699" x2="676" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="696.8" fill="#64748b" font-family="monospace" font-size="8">27</text>
  <text x="395" y="702.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D6</text>
  <text x="685" y="702.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D28 (PA6)</text>

  <line x1="404" y1="716.5" x2="522" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="710.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="719.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="716.5" x2="676" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="714.3" fill="#64748b" font-family="monospace" font-size="8">26</text>
  <text x="395" y="719.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D7</text>
  <text x="685" y="719.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D29 (PA7)</text>

  <text x="685" y="747.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D11</text>
  <text x="685" y="779.4" text-anchor="start" fill="#cbd5e1" font-family="monospace" font-size="9.2" font-weight="600">D12</text>
</svg>''',
    "docs/schematics/steg-4.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 876" role="img" aria-label="Steg 4 — Manuell stegning med knappar och SYNC">
  <defs>
    <pattern id="grid-steg-4" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1260" height="876" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1236" height="852" rx="7" fill="url(#grid-steg-4)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 4 — Manuell stegning med knappar och SYNC</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Knapp 1 (D11) stegar en klockcykel. Knapp 2 (D12) kör tills SYNC (pin 7 → D13) signalerar ny opcode.</text>
  <line x1="1125.2" y1="34" x2="1140.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1145.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data (D0–D7)</text>
  <line x1="993.2" y1="34" x2="1008.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1013.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress (A0–A15)</text>
  <line x1="906" y1="34" x2="921" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="926" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="850.8" y1="34" x2="865.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="870.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="795.5999999999999" y1="34" x2="810.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="815.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="912" y="814" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="923" y="831" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-4.svg</text>
  <text x="923" y="847" fill="#64748b" font-family="sans-serif" font-size="9.2">+2 tryckknappar (D11, D12), +SYNC (D13)</text>

  <rect x="212" y="94" width="192" height="702" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="213" y="95" width="190" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="212" y1="125" x2="404" y2="125" stroke="#334155" stroke-width="1.3"/>
  <text x="223" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="394" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">DIP-40</text>

  <rect x="676" y="94" width="224" height="702" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="677" y="95" width="222" height="30" rx="6" fill="#dbeafe"/>
  <line x1="676" y1="125" x2="900" y2="125" stroke="#2563eb" stroke-width="1.3"/>
  <text x="687" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="890" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <line x1="286" y1="94" x2="286" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="286" y1="79" x2="286" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="279" y1="70" x2="293" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="286" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 8)</text>
  <text x="286" y="140" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">VDD</text>
  <line x1="176" y1="79" x2="286" y2="79" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="286" cy="79" r="2.8" fill="#dc2626"/>
  <line x1="176" y1="79" x2="176" y2="136.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="168" y1="136.5" x2="184" y2="136.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="168" y1="143.5" x2="184" y2="143.5" stroke="#334155" stroke-width="2.2"/>
  <text x="164" y="139" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">C1</text>
  <text x="164" y="150" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.5">100nF</text>
  <line x1="176" y1="143.5" x2="176" y2="158" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="176" y1="158" x2="176" y2="166" stroke="#334155" stroke-width="1.8"/>
  <line x1="167" y1="166" x2="185" y2="166" stroke="#334155" stroke-width="2.1"/>
  <line x1="170" y1="170" x2="182" y2="170" stroke="#334155" stroke-width="1.8"/>
  <line x1="173.2" y1="174" x2="178.8" y2="174" stroke="#334155" stroke-width="1.6"/>

  <line x1="286" y1="796" x2="286" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="286" y1="808" x2="286" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="277" y1="816" x2="295" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="280" y1="820" x2="292" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="283.2" y1="824" x2="288.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <text x="286" y="785" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 21)</text>

  <line x1="788" y1="94" x2="788" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="788" y1="79" x2="788" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="781" y1="70" x2="795" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="788" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V</text>
  <line x1="788" y1="796" x2="788" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="788" y1="808" x2="788" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="779" y1="816" x2="797" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="782" y1="820" x2="794" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="785.2" y1="824" x2="790.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <line x1="38" y1="216" x2="170" y2="216" stroke="#dc2626" stroke-width="1.8"/>

  <line x1="104" y1="216" x2="104" y2="207" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="97" y1="207" x2="111" y2="207" stroke="#dc2626" stroke-width="2.4"/>
  <text x="104" y="203" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (5×10kΩ)</text>

  <line x1="38" y1="216" x2="38" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="32" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="38" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R1</text>
  <line x1="38" y1="262" x2="38" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="38" y1="310" x2="212" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="307" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">2</text>
  <text x="222" y="314" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">RDY</text>

  <line x1="71" y1="216" x2="71" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="65" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="71" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R2</text>
  <line x1="71" y1="262" x2="71" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="71" y1="344" x2="212" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="341" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">4</text>
  <text x="222" y="348" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">IRQ</text><line x1="222.0" y1="337.9" x2="241.2" y2="337.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="104" y1="216" x2="104" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="98" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="104" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R3</text>
  <line x1="104" y1="262" x2="104" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="104" y1="378" x2="212" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="375" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">6</text>
  <text x="222" y="382" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">NMI</text><line x1="222.0" y1="371.9" x2="241.2" y2="371.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="137" y1="216" x2="137" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="131" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="137" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R4</text>
  <line x1="137" y1="262" x2="137" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="137" y1="412" x2="212" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="409" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">36</text>
  <text x="222" y="416" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">BE</text>

  <line x1="170" y1="216" x2="170" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="164" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R5</text>
  <line x1="170" y1="262" x2="170" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="170" y1="446" x2="212" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="443" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">38</text>
  <text x="222" y="450" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">SO</text><line x1="222.0" y1="439.9" x2="234.8" y2="439.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="404" y1="148" x2="676" y2="148" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="145" fill="#64748b" font-family="monospace" font-size="8.8">40</text>
  <text x="394" y="152" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">RESET</text><line x1="363.5" y1="142.4" x2="394.0" y2="142.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="686" y="152" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D4 (/RESET)</text>

  <line x1="404" y1="170" x2="676" y2="170" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="167" fill="#64748b" font-family="monospace" font-size="8.8">34</text>
  <text x="394" y="174" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">R/W</text>
  <text x="686" y="174" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D3 (R/W in)</text>

  <line x1="404" y1="192" x2="676" y2="192" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="189" fill="#64748b" font-family="monospace" font-size="8.8">7</text>
  <text x="394" y="196" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">SYNC</text>
  <text x="686" y="196" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D13 (Opcode fetch)</text>

  <line x1="404" y1="216" x2="676" y2="216" stroke="#16a34a" stroke-width="2.1"/>
  <text x="409" y="213" fill="#64748b" font-family="monospace" font-size="8.8">37</text>
  <text x="394" y="220" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">PHI2</text>
  <text x="686" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (PHI2 500 Hz)</text>
  <circle cx="598" cy="216" r="3" fill="#16a34a"/>
  <line x1="598" y1="216" x2="598" y2="228" stroke="#16a34a" stroke-width="1.6"/>
  <rect x="593" y="228" width="10" height="22" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="589" y="242" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="8.6" font-weight="600">R6 220Ω</text>
  <line x1="598" y1="250" x2="598" y2="260" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="591,260 605,260 598,272" fill="#fecaca" stroke="#dc2626" stroke-width="1.7"/>
  <line x1="591" y1="272" x2="605" y2="272" stroke="#dc2626" stroke-width="2"/>
  <text x="588" y="270" text-anchor="end" fill="#dc2626" font-family="monospace" font-size="8.8" font-weight="700">D1 LED</text>
  <line x1="598" y1="272" x2="598" y2="280" stroke="#334155" stroke-width="1.6"/>
  
  <line x1="598" y1="280" x2="598" y2="288" stroke="#334155" stroke-width="1.8"/>
  <line x1="589" y1="288" x2="607" y2="288" stroke="#334155" stroke-width="2.1"/>
  <line x1="592" y1="292" x2="604" y2="292" stroke="#334155" stroke-width="1.8"/>
  <line x1="595.2" y1="296" x2="600.8" y2="296" stroke="#334155" stroke-width="1.6"/>
  <text x="522" y="298" text-anchor="middle" fill="#b45309" font-family="sans-serif" font-size="9.8" font-weight="700">ADRESSBUSS A0–A15 (16 ledningar → PORTF &amp; PORTK)</text>

  <line x1="404" y1="310" x2="676" y2="310" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="307.8" fill="#64748b" font-family="monospace" font-size="8">9</text>
  <text x="395" y="313.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0</text>
  <text x="685" y="313.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0 (PF0)</text>

  <line x1="404" y1="326" x2="676" y2="326" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="323.8" fill="#64748b" font-family="monospace" font-size="8">10</text>
  <text x="395" y="329.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1</text>
  <text x="685" y="329.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1 (PF1)</text>

  <line x1="404" y1="342" x2="676" y2="342" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="339.8" fill="#64748b" font-family="monospace" font-size="8">11</text>
  <text x="395" y="345.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2</text>
  <text x="685" y="345.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2 (PF2)</text>

  <line x1="404" y1="358" x2="676" y2="358" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="355.8" fill="#64748b" font-family="monospace" font-size="8">12</text>
  <text x="395" y="361.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3</text>
  <text x="685" y="361.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3 (PF3)</text>

  <line x1="404" y1="374" x2="676" y2="374" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="371.8" fill="#64748b" font-family="monospace" font-size="8">13</text>
  <text x="395" y="377.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4</text>
  <text x="685" y="377.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4 (PF4)</text>

  <line x1="404" y1="390" x2="676" y2="390" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="387.8" fill="#64748b" font-family="monospace" font-size="8">14</text>
  <text x="395" y="393.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5</text>
  <text x="685" y="393.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5 (PF5)</text>

  <line x1="404" y1="406" x2="676" y2="406" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="403.8" fill="#64748b" font-family="monospace" font-size="8">15</text>
  <text x="395" y="409.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6</text>
  <text x="685" y="409.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6 (PF6)</text>

  <line x1="404" y1="422" x2="676" y2="422" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="419.8" fill="#64748b" font-family="monospace" font-size="8">16</text>
  <text x="395" y="425.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7</text>
  <text x="685" y="425.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7 (PF7)</text>

  <line x1="404" y1="443" x2="676" y2="443" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="440.8" fill="#64748b" font-family="monospace" font-size="8">17</text>
  <text x="395" y="446.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8</text>
  <text x="685" y="446.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8 (PK0)</text>

  <line x1="404" y1="459" x2="676" y2="459" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="456.8" fill="#64748b" font-family="monospace" font-size="8">18</text>
  <text x="395" y="462.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9</text>
  <text x="685" y="462.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9 (PK1)</text>

  <line x1="404" y1="475" x2="676" y2="475" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="472.8" fill="#64748b" font-family="monospace" font-size="8">19</text>
  <text x="395" y="478.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10</text>
  <text x="685" y="478.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10 (PK2)</text>

  <line x1="404" y1="491" x2="676" y2="491" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="488.8" fill="#64748b" font-family="monospace" font-size="8">20</text>
  <text x="395" y="494.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11</text>
  <text x="685" y="494.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11 (PK3)</text>

  <line x1="404" y1="507" x2="676" y2="507" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="504.8" fill="#64748b" font-family="monospace" font-size="8">22</text>
  <text x="395" y="510.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12</text>
  <text x="685" y="510.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12 (PK4)</text>

  <line x1="404" y1="523" x2="676" y2="523" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="520.8" fill="#64748b" font-family="monospace" font-size="8">23</text>
  <text x="395" y="526.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13</text>
  <text x="685" y="526.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13 (PK5)</text>

  <line x1="404" y1="539" x2="676" y2="539" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="536.8" fill="#64748b" font-family="monospace" font-size="8">24</text>
  <text x="395" y="542.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14</text>
  <text x="685" y="542.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14 (PK6)</text>

  <line x1="404" y1="555" x2="676" y2="555" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="552.8" fill="#64748b" font-family="monospace" font-size="8">25</text>
  <text x="395" y="558.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15</text>
  <text x="685" y="558.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15 (PK7)</text>
  <text x="540" y="582" text-anchor="middle" fill="#1d4ed8" font-family="sans-serif" font-size="9.8" font-weight="700">DATABUSS D0–D7 (8 × 100 Ω skyddsmotstånd ↔ PORTA)</text>

  <line x1="404" y1="594" x2="522" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="588.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="597" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="594" x2="676" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="591.8" fill="#64748b" font-family="monospace" font-size="8">33</text>
  <text x="395" y="597.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D0</text>
  <text x="685" y="597.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22 (PA0)</text>

  <line x1="404" y1="611.5" x2="522" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="605.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="614.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="611.5" x2="676" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="609.3" fill="#64748b" font-family="monospace" font-size="8">32</text>
  <text x="395" y="614.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D1</text>
  <text x="685" y="614.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D23 (PA1)</text>

  <line x1="404" y1="629" x2="522" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="623.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="632" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="629" x2="676" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="626.8" fill="#64748b" font-family="monospace" font-size="8">31</text>
  <text x="395" y="632.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2</text>
  <text x="685" y="632.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D24 (PA2)</text>

  <line x1="404" y1="646.5" x2="522" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="640.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="649.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="646.5" x2="676" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="644.3" fill="#64748b" font-family="monospace" font-size="8">30</text>
  <text x="395" y="649.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D3</text>
  <text x="685" y="649.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D25 (PA3)</text>

  <line x1="404" y1="664" x2="522" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="658.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="667" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="664" x2="676" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="661.8" fill="#64748b" font-family="monospace" font-size="8">29</text>
  <text x="395" y="667.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4</text>
  <text x="685" y="667.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D26 (PA4)</text>

  <line x1="404" y1="681.5" x2="522" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="675.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="684.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="681.5" x2="676" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="679.3" fill="#64748b" font-family="monospace" font-size="8">28</text>
  <text x="395" y="684.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D5</text>
  <text x="685" y="684.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D27 (PA5)</text>

  <line x1="404" y1="699" x2="522" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="693.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="702" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="699" x2="676" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="696.8" fill="#64748b" font-family="monospace" font-size="8">27</text>
  <text x="395" y="702.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D6</text>
  <text x="685" y="702.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D28 (PA6)</text>

  <line x1="404" y1="716.5" x2="522" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="710.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="719.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="716.5" x2="676" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="714.3" fill="#64748b" font-family="monospace" font-size="8">26</text>
  <text x="395" y="719.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D7</text>
  <text x="685" y="719.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D29 (PA7)</text>

  <line x1="622" y1="744" x2="676" y2="744" stroke="#16a34a" stroke-width="1.8"/>
  <rect x="566" y="734" width="56" height="20" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.6"/>
  <text x="594" y="747.5" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="8.8" font-weight="700">KNAPP 1</text>
  <text x="542" y="747.5" text-anchor="end" fill="#475569" font-family="sans-serif" font-size="9" font-weight="600">Klocksteg (1 cykel)</text>
  <line x1="550" y1="744" x2="566" y2="744" stroke="#334155" stroke-width="1.7"/>

  <line x1="622" y1="776" x2="676" y2="776" stroke="#16a34a" stroke-width="1.8"/>
  <rect x="566" y="766" width="56" height="20" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.6"/>
  <text x="594" y="779.5" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="8.8" font-weight="700">KNAPP 2</text>
  <text x="542" y="779.5" text-anchor="end" fill="#475569" font-family="sans-serif" font-size="9" font-weight="600">Instruktionssteg (SYNC)</text>
  <line x1="550" y1="776" x2="566" y2="776" stroke="#334155" stroke-width="1.7"/>

  <line x1="550" y1="744" x2="550" y2="788" stroke="#334155" stroke-width="1.8"/>
  <circle cx="550" cy="776" r="3" fill="#334155"/>
  
  <line x1="550" y1="788" x2="550" y2="796" stroke="#334155" stroke-width="1.8"/>
  <line x1="541" y1="796" x2="559" y2="796" stroke="#334155" stroke-width="2.1"/>
  <line x1="544" y1="800" x2="556" y2="800" stroke="#334155" stroke-width="1.8"/>
  <line x1="547.2" y1="804" x2="552.8" y2="804" stroke="#334155" stroke-width="1.6"/>
  <text x="685" y="747.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D11 (INPUT_PULLUP)</text>
  <text x="685" y="779.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D12 (INPUT_PULLUP)</text>
</svg>''',
    "docs/schematics/steg-5.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 876" role="img" aria-label="Steg 5 — LCD-display (16×2 i 4-bitarsläge på Arduino)">
  <defs>
    <pattern id="grid-steg-5" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1260" height="876" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1236" height="852" rx="7" fill="url(#grid-steg-5)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 5 — LCD-display (16×2 i 4-bitarsläge på Arduino)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Fristående debug-skärm på kopplingsdäcket som visar aktuell adress och data i realtid.</text>
  <line x1="1125.2" y1="34" x2="1140.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1145.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data (D0–D7)</text>
  <line x1="993.2" y1="34" x2="1008.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1013.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress (A0–A15)</text>
  <line x1="906" y1="34" x2="921" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="926" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="850.8" y1="34" x2="865.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="870.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="795.5999999999999" y1="34" x2="810.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="815.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="912" y="814" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="923" y="831" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-5.svg</text>
  <text x="923" y="847" fill="#64748b" font-family="sans-serif" font-size="9.2">+LCD 16×2, +10kΩ pot, +220Ω motstånd</text>

  <rect x="212" y="94" width="192" height="702" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="213" y="95" width="190" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="212" y1="125" x2="404" y2="125" stroke="#334155" stroke-width="1.3"/>
  <text x="223" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="394" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">DIP-40</text>

  <rect x="676" y="94" width="224" height="702" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="677" y="95" width="222" height="30" rx="6" fill="#dbeafe"/>
  <line x1="676" y1="125" x2="900" y2="125" stroke="#2563eb" stroke-width="1.3"/>
  <text x="687" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="890" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <line x1="286" y1="94" x2="286" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="286" y1="79" x2="286" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="279" y1="70" x2="293" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="286" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 8)</text>
  <text x="286" y="140" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">VDD</text>
  <line x1="176" y1="79" x2="286" y2="79" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="286" cy="79" r="2.8" fill="#dc2626"/>
  <line x1="176" y1="79" x2="176" y2="136.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="168" y1="136.5" x2="184" y2="136.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="168" y1="143.5" x2="184" y2="143.5" stroke="#334155" stroke-width="2.2"/>
  <text x="164" y="139" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">C1</text>
  <text x="164" y="150" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.5">100nF</text>
  <line x1="176" y1="143.5" x2="176" y2="158" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="176" y1="158" x2="176" y2="166" stroke="#334155" stroke-width="1.8"/>
  <line x1="167" y1="166" x2="185" y2="166" stroke="#334155" stroke-width="2.1"/>
  <line x1="170" y1="170" x2="182" y2="170" stroke="#334155" stroke-width="1.8"/>
  <line x1="173.2" y1="174" x2="178.8" y2="174" stroke="#334155" stroke-width="1.6"/>

  <line x1="286" y1="796" x2="286" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="286" y1="808" x2="286" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="277" y1="816" x2="295" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="280" y1="820" x2="292" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="283.2" y1="824" x2="288.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <text x="286" y="785" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 21)</text>

  <line x1="788" y1="94" x2="788" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="788" y1="79" x2="788" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="781" y1="70" x2="795" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="788" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V</text>
  <line x1="788" y1="796" x2="788" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="788" y1="808" x2="788" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="779" y1="816" x2="797" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="782" y1="820" x2="794" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="785.2" y1="824" x2="790.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <line x1="38" y1="216" x2="170" y2="216" stroke="#dc2626" stroke-width="1.8"/>

  <line x1="104" y1="216" x2="104" y2="207" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="97" y1="207" x2="111" y2="207" stroke="#dc2626" stroke-width="2.4"/>
  <text x="104" y="203" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (5×10kΩ)</text>

  <line x1="38" y1="216" x2="38" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="32" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="38" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R1</text>
  <line x1="38" y1="262" x2="38" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="38" y1="310" x2="212" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="307" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">2</text>
  <text x="222" y="314" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">RDY</text>

  <line x1="71" y1="216" x2="71" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="65" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="71" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R2</text>
  <line x1="71" y1="262" x2="71" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="71" y1="344" x2="212" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="341" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">4</text>
  <text x="222" y="348" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">IRQ</text><line x1="222.0" y1="337.9" x2="241.2" y2="337.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="104" y1="216" x2="104" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="98" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="104" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R3</text>
  <line x1="104" y1="262" x2="104" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="104" y1="378" x2="212" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="375" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">6</text>
  <text x="222" y="382" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">NMI</text><line x1="222.0" y1="371.9" x2="241.2" y2="371.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="137" y1="216" x2="137" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="131" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="137" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R4</text>
  <line x1="137" y1="262" x2="137" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="137" y1="412" x2="212" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="409" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">36</text>
  <text x="222" y="416" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">BE</text>

  <line x1="170" y1="216" x2="170" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="164" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R5</text>
  <line x1="170" y1="262" x2="170" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="170" y1="446" x2="212" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="443" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">38</text>
  <text x="222" y="450" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">SO</text><line x1="222.0" y1="439.9" x2="234.8" y2="439.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="404" y1="148" x2="676" y2="148" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="145" fill="#64748b" font-family="monospace" font-size="8.8">40</text>
  <text x="394" y="152" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">RESET</text><line x1="363.5" y1="142.4" x2="394.0" y2="142.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="686" y="152" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D4 (/RESET)</text>

  <line x1="404" y1="170" x2="676" y2="170" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="167" fill="#64748b" font-family="monospace" font-size="8.8">34</text>
  <text x="394" y="174" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">R/W</text>
  <text x="686" y="174" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D3 (R/W in)</text>

  <line x1="404" y1="192" x2="676" y2="192" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="189" fill="#64748b" font-family="monospace" font-size="8.8">7</text>
  <text x="394" y="196" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">SYNC</text>
  <text x="686" y="196" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D13 (Opcode fetch)</text>

  <line x1="404" y1="216" x2="676" y2="216" stroke="#16a34a" stroke-width="2.1"/>
  <text x="409" y="213" fill="#64748b" font-family="monospace" font-size="8.8">37</text>
  <text x="394" y="220" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">PHI2</text>
  <text x="686" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (PHI2 500 Hz)</text>
  <circle cx="598" cy="216" r="3" fill="#16a34a"/>
  <line x1="598" y1="216" x2="598" y2="228" stroke="#16a34a" stroke-width="1.6"/>
  <rect x="593" y="228" width="10" height="22" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="589" y="242" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="8.6" font-weight="600">R6 220Ω</text>
  <line x1="598" y1="250" x2="598" y2="260" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="591,260 605,260 598,272" fill="#fecaca" stroke="#dc2626" stroke-width="1.7"/>
  <line x1="591" y1="272" x2="605" y2="272" stroke="#dc2626" stroke-width="2"/>
  <text x="588" y="270" text-anchor="end" fill="#dc2626" font-family="monospace" font-size="8.8" font-weight="700">D1 LED</text>
  <line x1="598" y1="272" x2="598" y2="280" stroke="#334155" stroke-width="1.6"/>
  
  <line x1="598" y1="280" x2="598" y2="288" stroke="#334155" stroke-width="1.8"/>
  <line x1="589" y1="288" x2="607" y2="288" stroke="#334155" stroke-width="2.1"/>
  <line x1="592" y1="292" x2="604" y2="292" stroke="#334155" stroke-width="1.8"/>
  <line x1="595.2" y1="296" x2="600.8" y2="296" stroke="#334155" stroke-width="1.6"/>
  <text x="522" y="298" text-anchor="middle" fill="#b45309" font-family="sans-serif" font-size="9.8" font-weight="700">ADRESSBUSS A0–A15 (16 ledningar → PORTF &amp; PORTK)</text>

  <line x1="404" y1="310" x2="676" y2="310" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="307.8" fill="#64748b" font-family="monospace" font-size="8">9</text>
  <text x="395" y="313.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0</text>
  <text x="685" y="313.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0 (PF0)</text>

  <line x1="404" y1="326" x2="676" y2="326" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="323.8" fill="#64748b" font-family="monospace" font-size="8">10</text>
  <text x="395" y="329.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1</text>
  <text x="685" y="329.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1 (PF1)</text>

  <line x1="404" y1="342" x2="676" y2="342" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="339.8" fill="#64748b" font-family="monospace" font-size="8">11</text>
  <text x="395" y="345.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2</text>
  <text x="685" y="345.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2 (PF2)</text>

  <line x1="404" y1="358" x2="676" y2="358" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="355.8" fill="#64748b" font-family="monospace" font-size="8">12</text>
  <text x="395" y="361.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3</text>
  <text x="685" y="361.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3 (PF3)</text>

  <line x1="404" y1="374" x2="676" y2="374" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="371.8" fill="#64748b" font-family="monospace" font-size="8">13</text>
  <text x="395" y="377.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4</text>
  <text x="685" y="377.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4 (PF4)</text>

  <line x1="404" y1="390" x2="676" y2="390" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="387.8" fill="#64748b" font-family="monospace" font-size="8">14</text>
  <text x="395" y="393.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5</text>
  <text x="685" y="393.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5 (PF5)</text>

  <line x1="404" y1="406" x2="676" y2="406" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="403.8" fill="#64748b" font-family="monospace" font-size="8">15</text>
  <text x="395" y="409.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6</text>
  <text x="685" y="409.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6 (PF6)</text>

  <line x1="404" y1="422" x2="676" y2="422" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="419.8" fill="#64748b" font-family="monospace" font-size="8">16</text>
  <text x="395" y="425.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7</text>
  <text x="685" y="425.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7 (PF7)</text>

  <line x1="404" y1="443" x2="676" y2="443" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="440.8" fill="#64748b" font-family="monospace" font-size="8">17</text>
  <text x="395" y="446.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8</text>
  <text x="685" y="446.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8 (PK0)</text>

  <line x1="404" y1="459" x2="676" y2="459" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="456.8" fill="#64748b" font-family="monospace" font-size="8">18</text>
  <text x="395" y="462.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9</text>
  <text x="685" y="462.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9 (PK1)</text>

  <line x1="404" y1="475" x2="676" y2="475" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="472.8" fill="#64748b" font-family="monospace" font-size="8">19</text>
  <text x="395" y="478.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10</text>
  <text x="685" y="478.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10 (PK2)</text>

  <line x1="404" y1="491" x2="676" y2="491" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="488.8" fill="#64748b" font-family="monospace" font-size="8">20</text>
  <text x="395" y="494.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11</text>
  <text x="685" y="494.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11 (PK3)</text>

  <line x1="404" y1="507" x2="676" y2="507" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="504.8" fill="#64748b" font-family="monospace" font-size="8">22</text>
  <text x="395" y="510.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12</text>
  <text x="685" y="510.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12 (PK4)</text>

  <line x1="404" y1="523" x2="676" y2="523" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="520.8" fill="#64748b" font-family="monospace" font-size="8">23</text>
  <text x="395" y="526.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13</text>
  <text x="685" y="526.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13 (PK5)</text>

  <line x1="404" y1="539" x2="676" y2="539" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="536.8" fill="#64748b" font-family="monospace" font-size="8">24</text>
  <text x="395" y="542.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14</text>
  <text x="685" y="542.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14 (PK6)</text>

  <line x1="404" y1="555" x2="676" y2="555" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="552.8" fill="#64748b" font-family="monospace" font-size="8">25</text>
  <text x="395" y="558.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15</text>
  <text x="685" y="558.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15 (PK7)</text>
  <text x="540" y="582" text-anchor="middle" fill="#1d4ed8" font-family="sans-serif" font-size="9.8" font-weight="700">DATABUSS D0–D7 (8 × 100 Ω skyddsmotstånd ↔ PORTA)</text>

  <line x1="404" y1="594" x2="522" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="588.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="597" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="594" x2="676" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="591.8" fill="#64748b" font-family="monospace" font-size="8">33</text>
  <text x="395" y="597.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D0</text>
  <text x="685" y="597.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22 (PA0)</text>

  <line x1="404" y1="611.5" x2="522" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="605.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="614.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="611.5" x2="676" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="609.3" fill="#64748b" font-family="monospace" font-size="8">32</text>
  <text x="395" y="614.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D1</text>
  <text x="685" y="614.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D23 (PA1)</text>

  <line x1="404" y1="629" x2="522" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="623.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="632" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="629" x2="676" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="626.8" fill="#64748b" font-family="monospace" font-size="8">31</text>
  <text x="395" y="632.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2</text>
  <text x="685" y="632.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D24 (PA2)</text>

  <line x1="404" y1="646.5" x2="522" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="640.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="649.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="646.5" x2="676" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="644.3" fill="#64748b" font-family="monospace" font-size="8">30</text>
  <text x="395" y="649.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D3</text>
  <text x="685" y="649.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D25 (PA3)</text>

  <line x1="404" y1="664" x2="522" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="658.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="667" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="664" x2="676" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="661.8" fill="#64748b" font-family="monospace" font-size="8">29</text>
  <text x="395" y="667.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4</text>
  <text x="685" y="667.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D26 (PA4)</text>

  <line x1="404" y1="681.5" x2="522" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="675.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="684.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="681.5" x2="676" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="679.3" fill="#64748b" font-family="monospace" font-size="8">28</text>
  <text x="395" y="684.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D5</text>
  <text x="685" y="684.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D27 (PA5)</text>

  <line x1="404" y1="699" x2="522" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="693.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="702" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="699" x2="676" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="696.8" fill="#64748b" font-family="monospace" font-size="8">27</text>
  <text x="395" y="702.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D6</text>
  <text x="685" y="702.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D28 (PA6)</text>

  <line x1="404" y1="716.5" x2="522" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="710.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="719.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="716.5" x2="676" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="714.3" fill="#64748b" font-family="monospace" font-size="8">26</text>
  <text x="395" y="719.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D7</text>
  <text x="685" y="719.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D29 (PA7)</text>

  <line x1="622" y1="744" x2="676" y2="744" stroke="#16a34a" stroke-width="1.8"/>
  <rect x="566" y="734" width="56" height="20" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.6"/>
  <text x="594" y="747.5" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="8.8" font-weight="700">KNAPP 1</text>
  <text x="542" y="747.5" text-anchor="end" fill="#475569" font-family="sans-serif" font-size="9" font-weight="600">Klocksteg (1 cykel)</text>
  <line x1="550" y1="744" x2="566" y2="744" stroke="#334155" stroke-width="1.7"/>

  <line x1="622" y1="776" x2="676" y2="776" stroke="#16a34a" stroke-width="1.8"/>
  <rect x="566" y="766" width="56" height="20" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.6"/>
  <text x="594" y="779.5" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="8.8" font-weight="700">KNAPP 2</text>
  <text x="542" y="779.5" text-anchor="end" fill="#475569" font-family="sans-serif" font-size="9" font-weight="600">Instruktionssteg (SYNC)</text>
  <line x1="550" y1="776" x2="566" y2="776" stroke="#334155" stroke-width="1.7"/>

  <line x1="550" y1="744" x2="550" y2="788" stroke="#334155" stroke-width="1.8"/>
  <circle cx="550" cy="776" r="3" fill="#334155"/>
  
  <line x1="550" y1="788" x2="550" y2="796" stroke="#334155" stroke-width="1.8"/>
  <line x1="541" y1="796" x2="559" y2="796" stroke="#334155" stroke-width="2.1"/>
  <line x1="544" y1="800" x2="556" y2="800" stroke="#334155" stroke-width="1.8"/>
  <line x1="547.2" y1="804" x2="552.8" y2="804" stroke="#334155" stroke-width="1.6"/>
  <text x="685" y="747.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D11 (INPUT_PULLUP)</text>
  <text x="685" y="779.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D12 (INPUT_PULLUP)</text>

  <rect x="1012" y="138" width="218" height="344" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="1013" y="139" width="216" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="1012" y1="169" x2="1230" y2="169" stroke="#0284c7" stroke-width="1.3"/>
  <text x="1023" y="158" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2</text>
  <text x="1220" y="158" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">4-bit debug</text>

  <line x1="900" y1="196" x2="1012" y2="196" stroke="#16a34a" stroke-width="1.8"/>
  <text x="891" y="199.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D5</text>
  <text x="1021" y="199.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">4: RS</text>

  <line x1="900" y1="222" x2="1012" y2="222" stroke="#16a34a" stroke-width="1.8"/>
  <text x="891" y="225.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D6</text>
  <text x="1021" y="225.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">6: E</text>

  <line x1="900" y1="256" x2="1012" y2="256" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="259.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D10</text>
  <text x="1021" y="259.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">11: DB4</text>

  <line x1="900" y1="282" x2="1012" y2="282" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="285.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D9</text>
  <text x="1021" y="285.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">12: DB5</text>

  <line x1="900" y1="308" x2="1012" y2="308" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="311.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D8</text>
  <text x="1021" y="311.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">13: DB6</text>

  <line x1="900" y1="334" x2="1012" y2="334" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="337.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D7</text>
  <text x="1021" y="337.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">14: DB7</text>

  <rect x="1026" y="360" width="190" height="50" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.5"/>
  <text x="1036" y="380" fill="#1a2e05" font-family="monospace" font-size="10.5" font-weight="700">A:$8001</text>
  <text x="1036" y="400" fill="#1a2e05" font-family="monospace" font-size="10.5" font-weight="700">D:$EA   (NOP)</text>
  <text x="1121" y="432" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.6">Pin 1,5(R/W),16 = GND · 2 = +5V</text>
  <text x="1121" y="449" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.6">Pin 3 (VO) = 10kΩ Potentiometer</text>
  <text x="1121" y="466" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.6">Pin 15 (A) = 220Ω → +5V</text>
</svg>''',
    "docs/schematics/steg-6.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 876" role="img" aria-label="Steg 6 — Första egna 6502-programmet (9-bytes räknare)">
  <defs>
    <pattern id="grid-steg-6" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1260" height="876" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1236" height="852" rx="7" fill="url(#grid-steg-6)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 6 — Första egna 6502-programmet (9-bytes räknare)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Samma koppling som Steg 5. CPU:n exekverar LDX #$00 · INX · STX $0200 · JMP $8002 i maskinkod.</text>
  <line x1="1125.2" y1="34" x2="1140.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1145.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data (D0–D7)</text>
  <line x1="993.2" y1="34" x2="1008.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1013.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress (A0–A15)</text>
  <line x1="906" y1="34" x2="921" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="926" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="850.8" y1="34" x2="865.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="870.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="795.5999999999999" y1="34" x2="810.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="815.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="912" y="814" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="923" y="831" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-6.svg</text>
  <text x="923" y="847" fill="#64748b" font-family="sans-serif" font-size="9.2">Ingen ny hårdvara — 9 bytes 6502-kod</text>

  <rect x="212" y="94" width="192" height="702" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="213" y="95" width="190" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="212" y1="125" x2="404" y2="125" stroke="#334155" stroke-width="1.3"/>
  <text x="223" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="394" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">DIP-40</text>

  <rect x="676" y="94" width="224" height="702" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="677" y="95" width="222" height="30" rx="6" fill="#dbeafe"/>
  <line x1="676" y1="125" x2="900" y2="125" stroke="#2563eb" stroke-width="1.3"/>
  <text x="687" y="114" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="890" y="114" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <line x1="286" y1="94" x2="286" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="286" y1="79" x2="286" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="279" y1="70" x2="293" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="286" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 8)</text>
  <text x="286" y="140" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">VDD</text>
  <line x1="176" y1="79" x2="286" y2="79" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="286" cy="79" r="2.8" fill="#dc2626"/>
  <line x1="176" y1="79" x2="176" y2="136.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="168" y1="136.5" x2="184" y2="136.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="168" y1="143.5" x2="184" y2="143.5" stroke="#334155" stroke-width="2.2"/>
  <text x="164" y="139" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">C1</text>
  <text x="164" y="150" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.5">100nF</text>
  <line x1="176" y1="143.5" x2="176" y2="158" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="176" y1="158" x2="176" y2="166" stroke="#334155" stroke-width="1.8"/>
  <line x1="167" y1="166" x2="185" y2="166" stroke="#334155" stroke-width="2.1"/>
  <line x1="170" y1="170" x2="182" y2="170" stroke="#334155" stroke-width="1.8"/>
  <line x1="173.2" y1="174" x2="178.8" y2="174" stroke="#334155" stroke-width="1.6"/>

  <line x1="286" y1="796" x2="286" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="286" y1="808" x2="286" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="277" y1="816" x2="295" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="280" y1="820" x2="292" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="283.2" y1="824" x2="288.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <text x="286" y="785" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 21)</text>

  <line x1="788" y1="94" x2="788" y2="79" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="788" y1="79" x2="788" y2="70" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="781" y1="70" x2="795" y2="70" stroke="#dc2626" stroke-width="2.4"/>
  <text x="788" y="66" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V</text>
  <line x1="788" y1="796" x2="788" y2="808" stroke="#334155" stroke-width="2"/>
  
  <line x1="788" y1="808" x2="788" y2="816" stroke="#334155" stroke-width="1.8"/>
  <line x1="779" y1="816" x2="797" y2="816" stroke="#334155" stroke-width="2.1"/>
  <line x1="782" y1="820" x2="794" y2="820" stroke="#334155" stroke-width="1.8"/>
  <line x1="785.2" y1="824" x2="790.8" y2="824" stroke="#334155" stroke-width="1.6"/>
  <line x1="38" y1="216" x2="170" y2="216" stroke="#dc2626" stroke-width="1.8"/>

  <line x1="104" y1="216" x2="104" y2="207" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="97" y1="207" x2="111" y2="207" stroke="#dc2626" stroke-width="2.4"/>
  <text x="104" y="203" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (5×10kΩ)</text>

  <line x1="38" y1="216" x2="38" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="32" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="38" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R1</text>
  <line x1="38" y1="262" x2="38" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="38" y1="310" x2="212" y2="310" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="307" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">2</text>
  <text x="222" y="314" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">RDY</text>

  <line x1="71" y1="216" x2="71" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="65" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="71" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R2</text>
  <line x1="71" y1="262" x2="71" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="71" y1="344" x2="212" y2="344" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="341" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">4</text>
  <text x="222" y="348" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">IRQ</text><line x1="222.0" y1="337.9" x2="241.2" y2="337.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="104" y1="216" x2="104" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="98" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="104" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R3</text>
  <line x1="104" y1="262" x2="104" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="104" y1="378" x2="212" y2="378" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="375" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">6</text>
  <text x="222" y="382" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">NMI</text><line x1="222.0" y1="371.9" x2="241.2" y2="371.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="137" y1="216" x2="137" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="131" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="137" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R4</text>
  <line x1="137" y1="262" x2="137" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="137" y1="412" x2="212" y2="412" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="409" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">36</text>
  <text x="222" y="416" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">BE</text>

  <line x1="170" y1="216" x2="170" y2="234" stroke="#dc2626" stroke-width="1.5"/>
  <rect x="164" y="234" width="12" height="28" rx="1.8" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="251" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.6" font-weight="700">R5</text>
  <line x1="170" y1="262" x2="170" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <line x1="170" y1="446" x2="212" y2="446" stroke="#16a34a" stroke-width="1.5"/>
  <text x="206" y="443" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">38</text>
  <text x="222" y="450" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="600">SO</text><line x1="222.0" y1="439.9" x2="234.8" y2="439.9" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="404" y1="148" x2="676" y2="148" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="145" fill="#64748b" font-family="monospace" font-size="8.8">40</text>
  <text x="394" y="152" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">RESET</text><line x1="363.5" y1="142.4" x2="394.0" y2="142.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="686" y="152" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D4 (/RESET)</text>

  <line x1="404" y1="170" x2="676" y2="170" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="167" fill="#64748b" font-family="monospace" font-size="8.8">34</text>
  <text x="394" y="174" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">R/W</text>
  <text x="686" y="174" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D3 (R/W in)</text>

  <line x1="404" y1="192" x2="676" y2="192" stroke="#16a34a" stroke-width="2"/>
  <text x="409" y="189" fill="#64748b" font-family="monospace" font-size="8.8">7</text>
  <text x="394" y="196" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">SYNC</text>
  <text x="686" y="196" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D13 (Opcode fetch)</text>

  <line x1="404" y1="216" x2="676" y2="216" stroke="#16a34a" stroke-width="2.1"/>
  <text x="409" y="213" fill="#64748b" font-family="monospace" font-size="8.8">37</text>
  <text x="394" y="220" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">PHI2</text>
  <text x="686" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (PHI2 500 Hz)</text>
  <circle cx="598" cy="216" r="3" fill="#16a34a"/>
  <line x1="598" y1="216" x2="598" y2="228" stroke="#16a34a" stroke-width="1.6"/>
  <rect x="593" y="228" width="10" height="22" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="589" y="242" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="8.6" font-weight="600">R6 220Ω</text>
  <line x1="598" y1="250" x2="598" y2="260" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="591,260 605,260 598,272" fill="#fecaca" stroke="#dc2626" stroke-width="1.7"/>
  <line x1="591" y1="272" x2="605" y2="272" stroke="#dc2626" stroke-width="2"/>
  <text x="588" y="270" text-anchor="end" fill="#dc2626" font-family="monospace" font-size="8.8" font-weight="700">D1 LED</text>
  <line x1="598" y1="272" x2="598" y2="280" stroke="#334155" stroke-width="1.6"/>
  
  <line x1="598" y1="280" x2="598" y2="288" stroke="#334155" stroke-width="1.8"/>
  <line x1="589" y1="288" x2="607" y2="288" stroke="#334155" stroke-width="2.1"/>
  <line x1="592" y1="292" x2="604" y2="292" stroke="#334155" stroke-width="1.8"/>
  <line x1="595.2" y1="296" x2="600.8" y2="296" stroke="#334155" stroke-width="1.6"/>
  <text x="522" y="298" text-anchor="middle" fill="#b45309" font-family="sans-serif" font-size="9.8" font-weight="700">ADRESSBUSS A0–A15 (16 ledningar → PORTF &amp; PORTK)</text>

  <line x1="404" y1="310" x2="676" y2="310" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="307.8" fill="#64748b" font-family="monospace" font-size="8">9</text>
  <text x="395" y="313.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0</text>
  <text x="685" y="313.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0 (PF0)</text>

  <line x1="404" y1="326" x2="676" y2="326" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="323.8" fill="#64748b" font-family="monospace" font-size="8">10</text>
  <text x="395" y="329.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1</text>
  <text x="685" y="329.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A1 (PF1)</text>

  <line x1="404" y1="342" x2="676" y2="342" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="339.8" fill="#64748b" font-family="monospace" font-size="8">11</text>
  <text x="395" y="345.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2</text>
  <text x="685" y="345.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A2 (PF2)</text>

  <line x1="404" y1="358" x2="676" y2="358" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="355.8" fill="#64748b" font-family="monospace" font-size="8">12</text>
  <text x="395" y="361.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3</text>
  <text x="685" y="361.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A3 (PF3)</text>

  <line x1="404" y1="374" x2="676" y2="374" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="371.8" fill="#64748b" font-family="monospace" font-size="8">13</text>
  <text x="395" y="377.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4</text>
  <text x="685" y="377.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A4 (PF4)</text>

  <line x1="404" y1="390" x2="676" y2="390" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="387.8" fill="#64748b" font-family="monospace" font-size="8">14</text>
  <text x="395" y="393.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5</text>
  <text x="685" y="393.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A5 (PF5)</text>

  <line x1="404" y1="406" x2="676" y2="406" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="403.8" fill="#64748b" font-family="monospace" font-size="8">15</text>
  <text x="395" y="409.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6</text>
  <text x="685" y="409.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A6 (PF6)</text>

  <line x1="404" y1="422" x2="676" y2="422" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="419.8" fill="#64748b" font-family="monospace" font-size="8">16</text>
  <text x="395" y="425.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7</text>
  <text x="685" y="425.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A7 (PF7)</text>

  <line x1="404" y1="443" x2="676" y2="443" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="440.8" fill="#64748b" font-family="monospace" font-size="8">17</text>
  <text x="395" y="446.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8</text>
  <text x="685" y="446.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A8 (PK0)</text>

  <line x1="404" y1="459" x2="676" y2="459" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="456.8" fill="#64748b" font-family="monospace" font-size="8">18</text>
  <text x="395" y="462.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9</text>
  <text x="685" y="462.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A9 (PK1)</text>

  <line x1="404" y1="475" x2="676" y2="475" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="472.8" fill="#64748b" font-family="monospace" font-size="8">19</text>
  <text x="395" y="478.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10</text>
  <text x="685" y="478.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A10 (PK2)</text>

  <line x1="404" y1="491" x2="676" y2="491" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="488.8" fill="#64748b" font-family="monospace" font-size="8">20</text>
  <text x="395" y="494.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11</text>
  <text x="685" y="494.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A11 (PK3)</text>

  <line x1="404" y1="507" x2="676" y2="507" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="504.8" fill="#64748b" font-family="monospace" font-size="8">22</text>
  <text x="395" y="510.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12</text>
  <text x="685" y="510.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A12 (PK4)</text>

  <line x1="404" y1="523" x2="676" y2="523" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="520.8" fill="#64748b" font-family="monospace" font-size="8">23</text>
  <text x="395" y="526.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13</text>
  <text x="685" y="526.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A13 (PK5)</text>

  <line x1="404" y1="539" x2="676" y2="539" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="536.8" fill="#64748b" font-family="monospace" font-size="8">24</text>
  <text x="395" y="542.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14</text>
  <text x="685" y="542.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A14 (PK6)</text>

  <line x1="404" y1="555" x2="676" y2="555" stroke="#d97706" stroke-width="1.5"/>
  <text x="408" y="552.8" fill="#64748b" font-family="monospace" font-size="8">25</text>
  <text x="395" y="558.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15</text>
  <text x="685" y="558.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A15 (PK7)</text>
  <text x="540" y="582" text-anchor="middle" fill="#1d4ed8" font-family="sans-serif" font-size="9.8" font-weight="700">DATABUSS D0–D7 (8 × 100 Ω skyddsmotstånd ↔ PORTA)</text>

  <line x1="404" y1="594" x2="522" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="588.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="597" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="594" x2="676" y2="594" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="591.8" fill="#64748b" font-family="monospace" font-size="8">33</text>
  <text x="395" y="597.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D0</text>
  <text x="685" y="597.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22 (PA0)</text>

  <line x1="404" y1="611.5" x2="522" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="605.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="614.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="611.5" x2="676" y2="611.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="609.3" fill="#64748b" font-family="monospace" font-size="8">32</text>
  <text x="395" y="614.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D1</text>
  <text x="685" y="614.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D23 (PA1)</text>

  <line x1="404" y1="629" x2="522" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="623.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="632" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="629" x2="676" y2="629" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="626.8" fill="#64748b" font-family="monospace" font-size="8">31</text>
  <text x="395" y="632.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2</text>
  <text x="685" y="632.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D24 (PA2)</text>

  <line x1="404" y1="646.5" x2="522" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="640.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="649.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="646.5" x2="676" y2="646.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="644.3" fill="#64748b" font-family="monospace" font-size="8">30</text>
  <text x="395" y="649.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D3</text>
  <text x="685" y="649.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D25 (PA3)</text>

  <line x1="404" y1="664" x2="522" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="658.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="667" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="664" x2="676" y2="664" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="661.8" fill="#64748b" font-family="monospace" font-size="8">29</text>
  <text x="395" y="667.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4</text>
  <text x="685" y="667.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D26 (PA4)</text>

  <line x1="404" y1="681.5" x2="522" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="675.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="684.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="681.5" x2="676" y2="681.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="679.3" fill="#64748b" font-family="monospace" font-size="8">28</text>
  <text x="395" y="684.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D5</text>
  <text x="685" y="684.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D27 (PA5)</text>

  <line x1="404" y1="699" x2="522" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="693.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="702" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="699" x2="676" y2="699" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="696.8" fill="#64748b" font-family="monospace" font-size="8">27</text>
  <text x="395" y="702.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D6</text>
  <text x="685" y="702.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D28 (PA6)</text>

  <line x1="404" y1="716.5" x2="522" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="522" y="710.7" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="540" y="719.5" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="558" y1="716.5" x2="676" y2="716.5" stroke="#2563eb" stroke-width="1.65"/>
  <text x="408" y="714.3" fill="#64748b" font-family="monospace" font-size="8">26</text>
  <text x="395" y="719.9" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D7</text>
  <text x="685" y="719.9" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D29 (PA7)</text>

  <line x1="622" y1="744" x2="676" y2="744" stroke="#16a34a" stroke-width="1.8"/>
  <rect x="566" y="734" width="56" height="20" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.6"/>
  <text x="594" y="747.5" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="8.8" font-weight="700">KNAPP 1</text>
  <text x="542" y="747.5" text-anchor="end" fill="#475569" font-family="sans-serif" font-size="9" font-weight="600">Klocksteg (1 cykel)</text>
  <line x1="550" y1="744" x2="566" y2="744" stroke="#334155" stroke-width="1.7"/>

  <line x1="622" y1="776" x2="676" y2="776" stroke="#16a34a" stroke-width="1.8"/>
  <rect x="566" y="766" width="56" height="20" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.6"/>
  <text x="594" y="779.5" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="8.8" font-weight="700">KNAPP 2</text>
  <text x="542" y="779.5" text-anchor="end" fill="#475569" font-family="sans-serif" font-size="9" font-weight="600">Instruktionssteg (SYNC)</text>
  <line x1="550" y1="776" x2="566" y2="776" stroke="#334155" stroke-width="1.7"/>

  <line x1="550" y1="744" x2="550" y2="788" stroke="#334155" stroke-width="1.8"/>
  <circle cx="550" cy="776" r="3" fill="#334155"/>
  
  <line x1="550" y1="788" x2="550" y2="796" stroke="#334155" stroke-width="1.8"/>
  <line x1="541" y1="796" x2="559" y2="796" stroke="#334155" stroke-width="2.1"/>
  <line x1="544" y1="800" x2="556" y2="800" stroke="#334155" stroke-width="1.8"/>
  <line x1="547.2" y1="804" x2="552.8" y2="804" stroke="#334155" stroke-width="1.6"/>
  <text x="685" y="747.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D11 (INPUT_PULLUP)</text>
  <text x="685" y="779.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D12 (INPUT_PULLUP)</text>

  <rect x="1012" y="138" width="218" height="344" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="1013" y="139" width="216" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="1012" y1="169" x2="1230" y2="169" stroke="#0284c7" stroke-width="1.3"/>
  <text x="1023" y="158" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2</text>
  <text x="1220" y="158" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">4-bit debug</text>

  <line x1="900" y1="196" x2="1012" y2="196" stroke="#16a34a" stroke-width="1.8"/>
  <text x="891" y="199.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D5</text>
  <text x="1021" y="199.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">4: RS</text>

  <line x1="900" y1="222" x2="1012" y2="222" stroke="#16a34a" stroke-width="1.8"/>
  <text x="891" y="225.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D6</text>
  <text x="1021" y="225.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">6: E</text>

  <line x1="900" y1="256" x2="1012" y2="256" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="259.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D10</text>
  <text x="1021" y="259.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">11: DB4</text>

  <line x1="900" y1="282" x2="1012" y2="282" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="285.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D9</text>
  <text x="1021" y="285.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">12: DB5</text>

  <line x1="900" y1="308" x2="1012" y2="308" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="311.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D8</text>
  <text x="1021" y="311.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">13: DB6</text>

  <line x1="900" y1="334" x2="1012" y2="334" stroke="#2563eb" stroke-width="1.8"/>
  <text x="891" y="337.4" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D7</text>
  <text x="1021" y="337.4" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">14: DB7</text>

  <rect x="1026" y="360" width="190" height="50" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.5"/>
  <text x="1036" y="380" fill="#1a2e05" font-family="monospace" font-size="10.5" font-weight="700">A:$0200  (W!)</text>
  <text x="1036" y="400" fill="#1a2e05" font-family="monospace" font-size="10.5" font-weight="700">D:$05   (STX)</text>
  <text x="1121" y="432" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.6">Pin 1,5(R/W),16 = GND · 2 = +5V</text>
  <text x="1121" y="449" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.6">Pin 3 (VO) = 10kΩ Potentiometer</text>
  <text x="1121" y="466" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.6">Pin 15 (A) = 220Ω → +5V</text>

  <rect x="1012" y="506" width="218" height="184" rx="7" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
  <text x="1024" y="528" fill="#1e3a8a" font-family="monospace" font-size="10.5" font-weight="700">6502-program ($8000)</text>
  <line x1="1012" y1="536" x2="1230" y2="536" stroke="#93c5fd" stroke-width="1.2"/>
  <text x="1024" y="558" fill="#0f172a" font-family="monospace" font-size="9.5">$8000: A2 00    LDX #$00</text>
  <text x="1024" y="580" fill="#0f172a" font-family="monospace" font-size="9.5">$8002: E8       INX</text>
  <text x="1024" y="602" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">$8003: 8E 00 02 STX $0200</text>
  <text x="1024" y="624" fill="#0f172a" font-family="monospace" font-size="9.5">$8006: 4C 02 80 JMP $8002</text>
  <text x="1024" y="654" fill="#475569" font-family="sans-serif" font-size="9.2">Reset-vektor $FFFC → $8000</text>
  <text x="1024" y="673" fill="#15803d" font-family="sans-serif" font-size="9.2" font-weight="700">Första RAM-skrivningen!</text>
</svg>''',
    "docs/schematics/steg-7.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 7 — W65C22 VIA + 74HC00: Processorn styr själv LCD-displayen">
  <defs>
    <pattern id="grid-steg-7" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-7)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 7 — W65C22 VIA + 74HC00: Processorn styr själv LCD-displayen</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">74HC00 avkodar $4000–$7FFF till VIA /CS2. LCD:n flyttas från Arduino till VIA:ns 8-bitarsport (PB0–PB7 + PA0/PA2).</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="1013.2" y1="34" x2="1028.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1033.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="926" y1="34" x2="941" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="946" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="870.8" y1="34" x2="885.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="890.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="815.5999999999999" y1="34" x2="830.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="835.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-7.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">+W65C22S VIA, +74HC00 NAND, +100nF</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">500 Hz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6" font-weight="400">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="404" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#dbeafe"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#2563eb" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <text x="60" y="528" fill="#1d4ed8" font-family="sans-serif" font-size="10" font-weight="700">Klocka + Emulerat RAM &amp; ROM</text>

  <line x1="312" y1="560" x2="356" y2="560" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="560" r="3" fill="#16a34a"/>
  <text x="303" y="564" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2 → PHI2 (500 Hz)</text>

  <line x1="312" y1="590" x2="356" y2="590" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="590" r="3" fill="#16a34a"/>
  <text x="303" y="594" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4 → /RESET · D3 ← R/W</text>

  <line x1="312" y1="638" x2="388" y2="638" stroke="#d97706" stroke-width="2.4"/>
  <circle cx="388" cy="638" r="3.2" fill="#d97706"/>
  <text x="303" y="642" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0–A15 (PORTF / PORTK)</text>

  <line x1="312" y1="686" x2="420" y2="686" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="686" r="3.2" fill="#2563eb"/>
  <text x="303" y="690" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22–D29 (8×100Ω PORTA)</text>

  <rect x="60" y="714" width="240" height="150" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="68" y="735" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="700">Tri-state (DDRA = 0x00) vid:</text>
  <text x="68" y="757" fill="#b45309" font-family="monospace" font-size="9">• $4000–$7FFF (W65C22 VIA)</text>
  <text x="68" y="779" fill="#64748b" font-family="monospace" font-size="9">• RAM $0000–$03FF i Arduino</text>
  <text x="68" y="801" fill="#1d4ed8" font-family="monospace" font-size="9">• ROM $8000+ i Arduino</text>
  <text x="68" y="828" fill="#475569" font-family="sans-serif" font-size="9">Stegknappar: D11 (klocka) &amp; D12</text>
  <text x="68" y="846" fill="#475569" font-family="sans-serif" font-size="9">(instruktion via D13 ← SYNC pin 7)</text>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">2 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <text x="516" y="152" fill="#7c2d12" font-family="monospace" font-size="9.3" font-weight="700">U4A (pin 1,2=A15 → ut 3): NOT A15</text>
  <text x="516" y="180" fill="#b45309" font-family="monospace" font-size="9.3" font-weight="700">U4B (pin 4=Ā15, 5=A14 → ut 6): VIA /CS2</text>
  <text x="516" y="212" fill="#64748b" font-family="sans-serif" font-size="9.5">Grind U4C &amp; U4D är lediga till Steg 9 (SRAM).</text>
  <text x="516" y="258" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND</text>

  <!-- CS1 i vänster CS-kanal (x=448): U4B pin 6 -> VIA /CS2 (y=536) -->
  <polyline points="502,177 448,177 448,536 502,536" fill="none" stroke="#ca8a04" stroke-width="1.9"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#3b82f6" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#eff6ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#3b82f6" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">ROM ($8000): i Arduino</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Blir U5 i Steg 10</text>

  <text x="516" y="352" fill="#0f172a" font-family="monospace" font-size="9.3">• setup() laddar LCD-programmet i program[2048]</text>
  <text x="516" y="378" fill="#0f172a" font-family="monospace" font-size="9.3">• Tips: Verifiera VIA med LED på PB0 först!</text>
  <text x="516" y="404" fill="#0f172a" font-family="monospace" font-size="9.3">• Reset-vektor $FFFC/$FFFD → $8000</text>
  <text x="516" y="440" fill="#64748b" font-family="sans-serif" font-size="9.2">Samma storlek som U5 AT28C256 som placeras här i Steg 10.</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$4000–$7FFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">← /CS2 (pin 23) från U4B · CS1 (24) = +5V</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">= 6502 VIA LCD =</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">Hello, W65C02S!</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#f0fdf4"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">RAM ($0000): i Arduino</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Blir U6 i Steg 9</text>

  <text x="516" y="770" fill="#475569" font-family="sans-serif" font-size="9.5">Zero Page ($0000–$00FF) och Stacken ($0100–$01FF)</text>
  <text x="516" y="794" fill="#475569" font-family="sans-serif" font-size="9.5">emuleras av Arduinons ram[1024]-array i Steg 7–8.</text>
  <text x="516" y="832" fill="#15803d" font-family="sans-serif" font-size="9.4" font-weight="600">Samma storlek som U6 62256 SRAM som sätts här i Steg 9.</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 7</text>

  <rect x="988" y="142" width="242" height="128" rx="4" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="266" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="210" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">Arduino ROM + Vektorer</text>

  <rect x="988" y="276" width="242" height="86" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="289" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="358" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$4000</text>
  <text x="1000" y="323" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA ($4000)</text>

  <rect x="988" y="368" width="242" height="94" rx="4" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.6"/>
  <text x="980" y="381" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$3FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="419" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">Arduino RAM (1 KB)</text>
</svg>''',
    "docs/schematics/steg-8.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 8 — Assembler-kodning med ca65 och automatisk byggkedja">
  <defs>
    <pattern id="grid-steg-8" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-8)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 8 — Assembler-kodning med ca65 och automatisk byggkedja</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Samma hårdvara som Steg 7. Koden byggs från asm/program_hello.asm via ca65 → ld65 → bin2h.py → PROGMEM.</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="1013.2" y1="34" x2="1028.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1033.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="926" y1="34" x2="941" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="946" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="870.8" y1="34" x2="885.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="890.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="815.5999999999999" y1="34" x2="830.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="835.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-8.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">Ingen ny hårdvara — cc65 byggkedja</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">500 Hz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6" font-weight="400">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="404" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#dbeafe"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#2563eb" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <text x="60" y="528" fill="#1d4ed8" font-family="sans-serif" font-size="10" font-weight="700">Klocka + Emulerat RAM &amp; ROM</text>

  <line x1="312" y1="560" x2="356" y2="560" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="560" r="3" fill="#16a34a"/>
  <text x="303" y="564" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2 → PHI2 (500 Hz)</text>

  <line x1="312" y1="590" x2="356" y2="590" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="590" r="3" fill="#16a34a"/>
  <text x="303" y="594" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4 → /RESET · D3 ← R/W</text>

  <line x1="312" y1="638" x2="388" y2="638" stroke="#d97706" stroke-width="2.4"/>
  <circle cx="388" cy="638" r="3.2" fill="#d97706"/>
  <text x="303" y="642" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0–A15 (PORTF / PORTK)</text>

  <line x1="312" y1="686" x2="420" y2="686" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="686" r="3.2" fill="#2563eb"/>
  <text x="303" y="690" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22–D29 (8×100Ω PORTA)</text>

  <rect x="60" y="714" width="240" height="150" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="68" y="735" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="700">Tri-state (DDRA = 0x00) vid:</text>
  <text x="68" y="757" fill="#b45309" font-family="monospace" font-size="9">• $4000–$7FFF (W65C22 VIA)</text>
  <text x="68" y="779" fill="#64748b" font-family="monospace" font-size="9">• RAM $0000–$03FF i Arduino</text>
  <text x="68" y="801" fill="#1d4ed8" font-family="monospace" font-size="9">• ROM $8000+ i Arduino</text>
  <text x="68" y="828" fill="#475569" font-family="sans-serif" font-size="9">Stegknappar: D11 (klocka) &amp; D12</text>
  <text x="68" y="846" fill="#475569" font-family="sans-serif" font-size="9">(instruktion via D13 ← SYNC pin 7)</text>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">2 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <text x="516" y="152" fill="#7c2d12" font-family="monospace" font-size="9.3" font-weight="700">U4A (pin 1,2=A15 → ut 3): NOT A15</text>
  <text x="516" y="180" fill="#b45309" font-family="monospace" font-size="9.3" font-weight="700">U4B (pin 4=Ā15, 5=A14 → ut 6): VIA /CS2</text>
  <text x="516" y="212" fill="#64748b" font-family="sans-serif" font-size="9.5">Grind U4C &amp; U4D är lediga till Steg 9 (SRAM).</text>
  <text x="516" y="258" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND</text>

  <!-- CS1 i vänster CS-kanal (x=448): U4B pin 6 -> VIA /CS2 (y=536) -->
  <polyline points="502,177 448,177 448,536 502,536" fill="none" stroke="#ca8a04" stroke-width="1.9"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#3b82f6" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#eff6ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#3b82f6" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">ROM: ca65 Byggkedja</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Blir U5 i Steg 10</text>

  <text x="516" y="352" fill="#0f172a" font-family="monospace" font-size="9.3">1. asm/program_hello.asm (JSR/RTS + labels)</text>
  <text x="516" y="378" fill="#0f172a" font-family="monospace" font-size="9.3">2. ca65 + ld65 → 2054 B binär → bin2h.py</text>
  <text x="516" y="404" fill="#0f172a" font-family="monospace" font-size="9.3">3. Lagras i Arduino PROGMEM (Flash)</text>
  <text x="516" y="440" fill="#64748b" font-family="sans-serif" font-size="9.2">Samma storlek som U5 AT28C256 som placeras här i Steg 10.</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$4000–$7FFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">← /CS2 (pin 23) från U4B · CS1 (24) = +5V</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">= 6502 VIA LCD =</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">Hello, W65C02S!</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#f0fdf4"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">RAM ($0000): i Arduino</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Blir U6 i Steg 9</text>

  <text x="516" y="770" fill="#475569" font-family="sans-serif" font-size="9.5">Zero Page ($0000–$00FF) och Stacken ($0100–$01FF)</text>
  <text x="516" y="794" fill="#475569" font-family="sans-serif" font-size="9.5">emuleras av Arduinons ram[1024]-array i Steg 7–8.</text>
  <text x="516" y="832" fill="#15803d" font-family="sans-serif" font-size="9.4" font-weight="600">Samma storlek som U6 62256 SRAM som sätts här i Steg 9.</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 8</text>

  <rect x="988" y="142" width="242" height="128" rx="4" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="266" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="210" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">Arduino ROM + Vektorer</text>

  <rect x="988" y="276" width="242" height="86" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="289" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="358" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$4000</text>
  <text x="1000" y="323" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA ($4000)</text>

  <rect x="988" y="368" width="242" height="94" rx="4" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.6"/>
  <text x="980" y="381" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$3FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="419" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">Arduino RAM (1 KB)</text>
</svg>''',
    "docs/schematics/steg-9.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 9 — Riktigt RAM-minne (62256 SRAM på $0000–$3FFF)">
  <defs>
    <pattern id="grid-steg-9" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-9)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 9 — Riktigt RAM-minne (62256 SRAM på $0000–$3FFF)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Alla 4 grindar i 74HC00 används: U4C+U4D aktiverar 62256 SRAM på $0000–$3FFF för Zero Page, Stack och Fibonacci.</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="1013.2" y1="34" x2="1028.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1033.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="926" y1="34" x2="941" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="946" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="870.8" y1="34" x2="885.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="890.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="815.5999999999999" y1="34" x2="830.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="835.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-9.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">+62256 SRAM (32 KB DIP-28), +100nF</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">500 Hz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6" font-weight="400">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="404" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#dbeafe"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#2563eb" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Startmotor</text>

  <text x="60" y="528" fill="#1d4ed8" font-family="sans-serif" font-size="10" font-weight="700">Klocka + Emulerat ROM ($8000)</text>

  <line x1="312" y1="560" x2="356" y2="560" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="560" r="3" fill="#16a34a"/>
  <text x="303" y="564" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2 → PHI2 (500 Hz)</text>

  <line x1="312" y1="590" x2="356" y2="590" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="590" r="3" fill="#16a34a"/>
  <text x="303" y="594" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4 → /RESET · D3 ← R/W</text>

  <line x1="312" y1="638" x2="388" y2="638" stroke="#d97706" stroke-width="2.4"/>
  <circle cx="388" cy="638" r="3.2" fill="#d97706"/>
  <text x="303" y="642" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0–A15 (PORTF / PORTK)</text>

  <line x1="312" y1="686" x2="420" y2="686" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="686" r="3.2" fill="#2563eb"/>
  <text x="303" y="690" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D22–D29 (8×100Ω PORTA)</text>

  <rect x="60" y="714" width="240" height="150" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="68" y="735" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="700">Tri-state (DDRA = 0x00) vid:</text>
  <text x="68" y="757" fill="#b45309" font-family="monospace" font-size="9">• $4000–$7FFF (W65C22 VIA)</text>
  <text x="68" y="779" fill="#15803d" font-family="monospace" font-size="9">• $0000–$3FFF (62256 16KB)</text>
  <text x="68" y="801" fill="#1d4ed8" font-family="monospace" font-size="9">• ROM $8000+ i Arduino</text>
  <text x="68" y="828" fill="#475569" font-family="sans-serif" font-size="9">Stegknappar: D11 (klocka) &amp; D12</text>
  <text x="68" y="846" fill="#475569" font-family="sans-serif" font-size="9">(instruktion via D13 ← SYNC pin 7)</text>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">4 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <text x="516" y="152" fill="#7c2d12" font-family="monospace" font-size="9.3" font-weight="700">U4A (pin 1,2=A15 → ut 3): NOT A15</text>
  <text x="516" y="180" fill="#b45309" font-family="monospace" font-size="9.3" font-weight="700">U4B (pin 4=Ā15, 5=A14 → ut 6): VIA /CS2</text>
  <text x="516" y="208" fill="#14532d" font-family="monospace" font-size="9.3">U4C (pin 9,10=A14 → ut 8): NOT A14</text>
       <text x="516" y="234" fill="#15803d" font-family="monospace" font-size="9.3" font-weight="700">U4D (pin 12=Ā14, 13=Ā15 → ut 11): SRAM /CE</text>
  <text x="516" y="258" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND</text>

  <!-- CS1 i vänster CS-kanal (x=448): U4B pin 6 -> VIA /CS2 (y=536) -->
  <polyline points="502,177 448,177 448,536 502,536" fill="none" stroke="#ca8a04" stroke-width="1.9"/>
  <!-- CS2 i vänster CS-kanal (x=462): U4D pin 11 -> SRAM /CE (y=754) -->
  <polyline points="502,231 462,231 462,754 502,754" fill="none" stroke="#16a34a" stroke-width="1.9"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#3b82f6" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#eff6ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#3b82f6" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">ROM ($8000): i Arduino</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Blir U5 i Steg 10</text>

  <text x="516" y="352" fill="#0f172a" font-family="monospace" font-size="9.3">1. asm/program_fib.asm (Fibonacci i Zero Page)</text>
  <text x="516" y="378" fill="#0f172a" font-family="monospace" font-size="9.3">2. ca65 + ld65 → 2054 B binär → bin2h.py</text>
  <text x="516" y="404" fill="#0f172a" font-family="monospace" font-size="9.3">3. Lagras i Arduino PROGMEM (Flash)</text>
  <text x="516" y="440" fill="#64748b" font-family="sans-serif" font-size="9.2">Samma storlek som U5 AT28C256 som placeras här i Steg 10.</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$4000–$7FFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">← /CS2 (pin 23) från U4B · CS1 (24) = +5V</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">Fib:</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">144</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#dcfce7"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U6: 62256 SRAM</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">16 KB RAM</text>

  <line x1="356" y1="776" x2="502" y2="776" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="776" r="3" fill="#16a34a"/>

  <line x1="388" y1="806" x2="502" y2="806" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="806" r="3.2" fill="#d97706"/>
  <line x1="420" y1="838" x2="502" y2="838" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="838" r="3.2" fill="#2563eb"/>

  <text x="516" y="758" fill="#14532d" font-family="monospace" font-size="9.4" font-weight="700">← /CE (pin 20): $0000–$3FFF (16 KB aktivt)</text>
  <text x="516" y="780" fill="#0f172a" font-family="monospace" font-size="9.2">/WE (pin 27) ← CPU R/W (pin 34)</text>
  <text x="516" y="810" fill="#0f172a" font-family="monospace" font-size="9.2">A0–A13 ← Adressbuss (Zero Page + Stack + RAM)</text>
  <text x="516" y="842" fill="#0f172a" font-family="monospace" font-size="9.2">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="866" fill="#64748b" font-family="monospace" font-size="8.6">/OE (pin 22) = GND · VDD (28) = +5V (+100nF) · VSS (14)</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 9</text>

  <rect x="988" y="142" width="242" height="128" rx="4" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="266" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="210" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">Arduino ROM + Vektorer</text>

  <rect x="988" y="276" width="242" height="86" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="289" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="358" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$4000</text>
  <text x="1000" y="323" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA ($4000)</text>

  <rect x="988" y="368" width="242" height="94" rx="4" fill="#dcfce7" stroke="#22c55e" stroke-width="1.6"/>
  <text x="980" y="381" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$3FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="419" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">62256 SRAM (16 KB)</text>
</svg>''',
    "docs/schematics/steg-10-1.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1140 825" role="img" aria-label="Steg 10 (Del 1) — USB EEPROM-programmerare (Arduino Mega → AT28C256)">
  <defs>
    <pattern id="grid-steg-10-1" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1140" height="825" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1116" height="801" rx="7" fill="url(#grid-steg-10-1)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 10 (Del 1) — USB EEPROM-programmerare (Arduino Mega → AT28C256)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Fristående brännarkoppling: upload_eeprom.py skickar 32 KB .bin sida för sida, bränner med DATA-polling och verifierar.</text>
  <line x1="966.8" y1="34" x2="981.8" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="986.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D0–D7 (100 Ω)</text>
  <line x1="847.5999999999999" y1="34" x2="862.5999999999999" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="867.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A0–A14</text>
  <line x1="657.9999999999999" y1="34" x2="672.9999999999999" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="677.9999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Brännkontroll (/WE, /OE)</text>
  <line x1="602.7999999999998" y1="34" x2="617.7999999999998" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="622.7999999999998" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="547.5999999999998" y1="34" x2="562.5999999999998" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="567.5999999999998" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="792" y="763" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="803" y="780" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-10-1.svg</text>
  <text x="803" y="796" fill="#64748b" font-family="sans-serif" font-size="9.2">Arduino Mega + AT28C256 + 8×100Ω + 100nF</text>

  <rect x="95" y="98" width="245" height="620" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1"/>
  <rect x="96" y="99" width="243" height="30" rx="6" fill="#dbeafe"/>
  <line x1="95" y1="129" x2="340" y2="129" stroke="#2563eb" stroke-width="1.3"/>
  <text x="106" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="330" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Programmerare</text>

  <rect x="775" y="98" width="250" height="620" rx="7" fill="#f8fafc" stroke="#9333ea" stroke-width="2.1"/>
  <rect x="776" y="99" width="248" height="30" rx="6" fill="#f3e8ff"/>
  <line x1="775" y1="129" x2="1025" y2="129" stroke="#9333ea" stroke-width="1.3"/>
  <text x="786" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">AT28C256 EEPROM</text>
  <text x="1015" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">32 KB DIP-28</text>

  <line x1="215" y1="98" x2="215" y2="83" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="215" y1="83" x2="215" y2="74" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="208" y1="74" x2="222" y2="74" stroke="#dc2626" stroke-width="2.4"/>
  <text x="215" y="70" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (12V DC!)</text>
  <line x1="215" y1="718" x2="215" y2="730" stroke="#334155" stroke-width="2"/>
  
  <line x1="215" y1="730" x2="215" y2="738" stroke="#334155" stroke-width="1.8"/>
  <line x1="206" y1="738" x2="224" y2="738" stroke="#334155" stroke-width="2.1"/>
  <line x1="209" y1="742" x2="221" y2="742" stroke="#334155" stroke-width="1.8"/>
  <line x1="212.2" y1="746" x2="217.8" y2="746" stroke="#334155" stroke-width="1.6"/>

  <line x1="900" y1="98" x2="900" y2="83" stroke="#dc2626" stroke-width="2"/>
  
  <line x1="900" y1="83" x2="900" y2="74" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="893" y1="74" x2="907" y2="74" stroke="#dc2626" stroke-width="2.4"/>
  <text x="900" y="70" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (pin 28)</text>
  <line x1="900" y1="83" x2="1063" y2="83" stroke="#dc2626" stroke-width="1.5"/>
  <circle cx="900" cy="83" r="2.8" fill="#dc2626"/>
  <line x1="1063" y1="83" x2="1063" y2="144.5" stroke="#dc2626" stroke-width="1.5"/>
  <line x1="1055" y1="144.5" x2="1071" y2="144.5" stroke="#334155" stroke-width="2.2"/>
  <line x1="1055" y1="151.5" x2="1071" y2="151.5" stroke="#334155" stroke-width="2.2"/>
  <text x="1075" y="152" fill="#0f172a" font-family="monospace" font-size="9" font-weight="700">100nF</text>
  <line x1="1063" y1="151.5" x2="1063" y2="166" stroke="#334155" stroke-width="1.5"/>
  
  <line x1="1063" y1="166" x2="1063" y2="174" stroke="#334155" stroke-width="1.8"/>
  <line x1="1054" y1="174" x2="1072" y2="174" stroke="#334155" stroke-width="2.1"/>
  <line x1="1057" y1="178" x2="1069" y2="178" stroke="#334155" stroke-width="1.8"/>
  <line x1="1060.2" y1="182" x2="1065.8" y2="182" stroke="#334155" stroke-width="1.6"/>

  <line x1="900" y1="718" x2="900" y2="730" stroke="#334155" stroke-width="2"/>
  
  <line x1="900" y1="730" x2="900" y2="738" stroke="#334155" stroke-width="1.8"/>
  <line x1="891" y1="738" x2="909" y2="738" stroke="#334155" stroke-width="2.1"/>
  <line x1="894" y1="742" x2="906" y2="742" stroke="#334155" stroke-width="1.8"/>
  <line x1="897.2" y1="746" x2="902.8" y2="746" stroke="#334155" stroke-width="1.6"/>
  <text x="900" y="708" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10" font-weight="700">VSS (pin 14)</text>

  <line x1="340" y1="160" x2="775" y2="160" stroke="#16a34a" stroke-width="2"/>
  <text x="330" y="164" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D2 (/WE puls)</text>
  <text x="785" y="164" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">WE (pin 27)</text><line x1="785.0" y1="154.4" x2="852.1" y2="154.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="340" y1="188" x2="775" y2="188" stroke="#16a34a" stroke-width="2"/>
  <text x="330" y="192" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">D3 (/OE läs)</text>
  <text x="785" y="192" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">OE (pin 22)</text><line x1="785.0" y1="182.4" x2="852.1" y2="182.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>

  <line x1="710" y1="216" x2="775" y2="216" stroke="#334155" stroke-width="1.8"/>
  <line x1="710" y1="216" x2="710" y2="228" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="710" y1="228" x2="710" y2="236" stroke="#334155" stroke-width="1.8"/>
  <line x1="701" y1="236" x2="719" y2="236" stroke="#334155" stroke-width="2.1"/>
  <line x1="704" y1="240" x2="716" y2="240" stroke="#334155" stroke-width="1.8"/>
  <line x1="707.2" y1="244" x2="712.8" y2="244" stroke="#334155" stroke-width="1.6"/>
  <text x="785" y="220" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="10" font-weight="600">CE (pin 20 = GND)</text><line x1="785.0" y1="210.4" x2="888.7" y2="210.4" stroke="#0f172a" stroke-width="1.25" stroke-linecap="round"/>
  <text x="558" y="251" text-anchor="middle" fill="#b45309" font-family="sans-serif" font-size="10" font-weight="700">15 ADRESSLINJER A0–A14 (32 768 bytes: PORTF + PORTK)</text>

  <line x1="340" y1="263" x2="775" y2="263" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="266.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A0 (PF0)</text>
  <text x="785" y="266.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A0 (pin 10)</text>

  <line x1="340" y1="280.5" x2="775" y2="280.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="284" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A1 (PF1)</text>
  <text x="785" y="284" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A1 (pin 9)</text>

  <line x1="340" y1="298" x2="775" y2="298" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="301.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A2 (PF2)</text>
  <text x="785" y="301.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A2 (pin 8)</text>

  <line x1="340" y1="315.5" x2="775" y2="315.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="319" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A3 (PF3)</text>
  <text x="785" y="319" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A3 (pin 7)</text>

  <line x1="340" y1="333" x2="775" y2="333" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="336.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A4 (PF4)</text>
  <text x="785" y="336.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A4 (pin 6)</text>

  <line x1="340" y1="350.5" x2="775" y2="350.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="354" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A5 (PF5)</text>
  <text x="785" y="354" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A5 (pin 5)</text>

  <line x1="340" y1="368" x2="775" y2="368" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="371.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A6 (PF6)</text>
  <text x="785" y="371.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A6 (pin 4)</text>

  <line x1="340" y1="385.5" x2="775" y2="385.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="389" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A7 (PF7)</text>
  <text x="785" y="389" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A7 (pin 3)</text>

  <line x1="340" y1="409" x2="775" y2="409" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="412.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A8 (PK0)</text>
  <text x="785" y="412.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A8 (pin 25)</text>

  <line x1="340" y1="426.5" x2="775" y2="426.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="430" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A9 (PK1)</text>
  <text x="785" y="430" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A9 (pin 24)</text>

  <line x1="340" y1="444" x2="775" y2="444" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="447.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A10 (PK2)</text>
  <text x="785" y="447.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A10 (pin 21)</text>

  <line x1="340" y1="461.5" x2="775" y2="461.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="465" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A11 (PK3)</text>
  <text x="785" y="465" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A11 (pin 23)</text>

  <line x1="340" y1="479" x2="775" y2="479" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="482.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A12 (PK4)</text>
  <text x="785" y="482.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A12 (pin 2)</text>

  <line x1="340" y1="496.5" x2="775" y2="496.5" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="500" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A13 (PK5)</text>
  <text x="785" y="500" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A13 (pin 26)</text>

  <line x1="340" y1="514" x2="775" y2="514" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="517.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A14 (PK6)</text>
  <text x="785" y="517.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">A14 (pin 1)</text>
  <text x="558" y="548" text-anchor="middle" fill="#1d4ed8" font-family="sans-serif" font-size="10" font-weight="700">8 DATALINJER D0–D7 (PORTA D22–D29 via 8 × 100 Ω skydd)</text>

  <line x1="340" y1="560" x2="540" y2="560" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="554.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="563" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="560" x2="775" y2="560" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="563.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D22 (PA0)</text>
  <text x="785" y="563.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O0 (pin 11)</text>

  <line x1="340" y1="579" x2="540" y2="579" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="573.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="582" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="579" x2="775" y2="579" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="582.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D23 (PA1)</text>
  <text x="785" y="582.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O1 (pin 12)</text>

  <line x1="340" y1="598" x2="540" y2="598" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="592.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="601" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="598" x2="775" y2="598" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="601.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D24 (PA2)</text>
  <text x="785" y="601.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O2 (pin 13)</text>

  <line x1="340" y1="617" x2="540" y2="617" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="611.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="620" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="617" x2="775" y2="617" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="620.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D25 (PA3)</text>
  <text x="785" y="620.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O3 (pin 15)</text>

  <line x1="340" y1="636" x2="540" y2="636" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="630.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="639" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="636" x2="775" y2="636" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="639.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D26 (PA4)</text>
  <text x="785" y="639.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O4 (pin 16)</text>

  <line x1="340" y1="655" x2="540" y2="655" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="649.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="658" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="655" x2="775" y2="655" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="658.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D27 (PA5)</text>
  <text x="785" y="658.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O5 (pin 17)</text>

  <line x1="340" y1="674" x2="540" y2="674" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="668.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="677" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="674" x2="775" y2="674" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="677.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D28 (PA6)</text>
  <text x="785" y="677.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O6 (pin 18)</text>

  <line x1="340" y1="693" x2="540" y2="693" stroke="#2563eb" stroke-width="1.65"/>
  <rect x="540" y="687.2" width="36" height="11.6" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.45"/>
  <text x="558" y="696" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="7.8" font-weight="700">100Ω</text>
  <line x1="576" y1="693" x2="775" y2="693" stroke="#2563eb" stroke-width="1.65"/>
  <text x="330" y="696.5" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">D29 (PA7)</text>
  <text x="785" y="696.5" text-anchor="start" fill="#0f172a" font-family="monospace" font-size="9.6" font-weight="600">I/O7 (pin 19)</text>
</svg>''',
    "docs/schematics/steg-10-2.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 10 (Del 2) — AT28C256 EEPROM som äkta ROM ($8000–$FFFF)">
  <defs>
    <pattern id="grid-steg-10-2" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-10-2)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 10 (Del 2) — AT28C256 EEPROM som äkta ROM ($8000–$FFFF)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">AT28C256 tar över $8000–$FFFF! NOT A15 (74HC00 pin 3) styr EEPROM /CE. Arduino är nu bara klocka och logg.</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="1013.2" y1="34" x2="1028.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1033.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="926" y1="34" x2="941" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="946" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="870.8" y1="34" x2="885.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="890.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="815.5999999999999" y1="34" x2="830.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="835.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-10-2.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">+AT28C256 EEPROM på bussen, +100nF</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">500 Hz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6" font-weight="400">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="404" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#dbeafe"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#2563eb" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Endast Klocka</text>

  <text x="60" y="528" fill="#1d4ed8" font-family="sans-serif" font-size="10" font-weight="700">Endast 500 Hz Klocka &amp; Busslogg</text>

  <line x1="312" y1="560" x2="356" y2="560" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="560" r="3" fill="#16a34a"/>
  <text x="303" y="564" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2 → PHI2 (500 Hz)</text>

  <line x1="312" y1="590" x2="356" y2="590" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="590" r="3" fill="#16a34a"/>
  <text x="303" y="594" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4 → /RESET · D3 ← R/W</text>

  <line x1="312" y1="638" x2="388" y2="638" stroke="#d97706" stroke-width="2.4"/>
  <circle cx="388" cy="638" r="3.2" fill="#d97706"/>
  <text x="303" y="642" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0–A15 (PORTF / PORTK)</text>

  <line x1="312" y1="686" x2="420" y2="686" stroke="#2563eb" stroke-width="2.4" stroke-dasharray="4,3"/>
  <circle cx="420" cy="686" r="3.2" fill="#2563eb"/>
  <text x="303" y="690" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5" font-weight="600">D22–D29 (Alltid tri-state!)</text>

  <rect x="60" y="714" width="240" height="150" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="68" y="735" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="700">Tri-state (DDRA = 0x00) vid:</text>
  <text x="68" y="757" fill="#b45309" font-family="monospace" font-size="9">• $4000–$7FFF (W65C22 VIA)</text>
  <text x="68" y="779" fill="#15803d" font-family="monospace" font-size="9">• $0000–$3FFF (62256 16KB)</text>
  <text x="68" y="801" fill="#7e22ce" font-family="monospace" font-size="9">• $8000–$FFFF (AT28C256 ROM)</text>
  <text x="68" y="828" fill="#475569" font-family="sans-serif" font-size="9">Stegknappar: D11 (klocka) &amp; D12</text>
  <text x="68" y="846" fill="#475569" font-family="sans-serif" font-size="9">(instruktion via D13 ← SYNC pin 7)</text>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">4 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <text x="516" y="152" fill="#7c2d12" font-family="monospace" font-size="9.3" font-weight="700">U4A (pin 1,2=A15 → ut 3): NOT A15</text>
  <text x="516" y="180" fill="#b45309" font-family="monospace" font-size="9.3" font-weight="700">U4B (pin 4=Ā15, 5=A14 → ut 6): VIA /CS2</text>
  <text x="516" y="208" fill="#14532d" font-family="monospace" font-size="9.3">U4C (pin 9,10=A14 → ut 8): NOT A14</text>
       <text x="516" y="234" fill="#15803d" font-family="monospace" font-size="9.3" font-weight="700">U4D (pin 12=Ā14, 13=Ā15 → ut 11): SRAM /CE</text>
  <text x="516" y="258" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND</text>

  <!-- CS1 i vänster CS-kanal (x=448): U4B pin 6 -> VIA /CS2 (y=536) -->
  <polyline points="502,177 448,177 448,536 502,536" fill="none" stroke="#ca8a04" stroke-width="1.9"/>
  <!-- CS2 i vänster CS-kanal (x=462): U4D pin 11 -> SRAM /CE (y=754) -->
  <polyline points="502,231 462,231 462,754 502,754" fill="none" stroke="#16a34a" stroke-width="1.9"/>
  <!-- CS3 i vänster CS-kanal (x=476): U4A pin 3 -> EEPROM /CE (y=346) -->
  <polyline points="502,160 476,160 476,346 502,346" fill="none" stroke="#9333ea" stroke-width="2"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#9333ea" stroke-width="2.1"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#f3e8ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#9333ea" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U5: AT28C256 EEPROM</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$8000 ROM</text>

  <line x1="388" y1="370" x2="502" y2="370" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="370" r="3.2" fill="#d97706"/>
  <line x1="420" y1="408" x2="502" y2="408" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="408" r="3.2" fill="#2563eb"/>

  <text x="516" y="349" fill="#6b21a8" font-family="monospace" font-size="9.6" font-weight="700">← /CE (pin 20): $8000–$FFFF (32 KB ROM)</text>
  <text x="516" y="374" fill="#0f172a" font-family="monospace" font-size="9.3">A0–A14 ← Adressbuss (32 768 adresser)</text>
  <text x="516" y="412" fill="#0f172a" font-family="monospace" font-size="9.3">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="436" fill="#475569" font-family="monospace" font-size="8.8">/OE (pin 22) = GND · /WE (pin 27) = +5V (skrivskyddad)</text>
  <text x="516" y="454" fill="#64748b" font-family="monospace" font-size="8.6">VDD (pin 28) = +5V (+100nF) · VSS (pin 14) = GND</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$4000–$7FFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">← /CS2 (pin 23) från U4B · CS1 (24) = +5V</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">= 6502 VIA LCD =</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">Hello, W65C02S!</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#dcfce7"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U6: 62256 SRAM</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">16 KB RAM</text>

  <line x1="356" y1="776" x2="502" y2="776" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="776" r="3" fill="#16a34a"/>

  <line x1="388" y1="806" x2="502" y2="806" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="806" r="3.2" fill="#d97706"/>
  <line x1="420" y1="838" x2="502" y2="838" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="838" r="3.2" fill="#2563eb"/>

  <text x="516" y="758" fill="#14532d" font-family="monospace" font-size="9.4" font-weight="700">← /CE (pin 20): $0000–$3FFF (16 KB aktivt)</text>
  <text x="516" y="780" fill="#0f172a" font-family="monospace" font-size="9.2">/WE (pin 27) ← CPU R/W (pin 34)</text>
  <text x="516" y="810" fill="#0f172a" font-family="monospace" font-size="9.2">A0–A13 ← Adressbuss (Zero Page + Stack + RAM)</text>
  <text x="516" y="842" fill="#0f172a" font-family="monospace" font-size="9.2">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="866" fill="#64748b" font-family="monospace" font-size="8.6">/OE (pin 22) = GND · VDD (28) = +5V (+100nF) · VSS (14)</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 10-2</text>

  <rect x="988" y="142" width="242" height="128" rx="4" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="266" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="210" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">AT28C256 EEPROM (32 KB)</text>

  <rect x="988" y="276" width="242" height="86" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="289" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="358" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$4000</text>
  <text x="1000" y="323" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA ($4000)</text>

  <rect x="988" y="368" width="242" height="94" rx="4" fill="#dcfce7" stroke="#22c55e" stroke-width="1.6"/>
  <text x="980" y="381" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$3FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="419" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">62256 SRAM (16 KB)</text>
</svg>''',
    "docs/schematics/steg-11.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 11 — Städad 64 KB adressrymd + PHI2-synkroniserad SRAM-skrivning">
  <defs>
    <pattern id="grid-steg-11" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-11)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 11 — Städad 64 KB adressrymd + PHI2-synkroniserad SRAM-skrivning</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">SRAM utökas till 32 KB ($0000–$7FFF) med PHI2-grindad /WE, VIA flyttas till $8000–$BFFF och EEPROM till $C000–$FFFF.</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="1013.2" y1="34" x2="1028.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1033.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="926" y1="34" x2="941" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="946" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="870.8" y1="34" x2="885.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="890.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="815.5999999999999" y1="34" x2="830.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="835.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-11.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">Omkoppling med 1 st 74HC00 (3/4 grindar)</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">500 Hz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6" font-weight="400">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="404" rx="7" fill="#f8fafc" stroke="#2563eb" stroke-width="2.1" stroke-dasharray="6,4"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#dbeafe"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#2563eb" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Arduino Mega 2560</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Endast Klocka</text>

  <text x="60" y="528" fill="#1d4ed8" font-family="sans-serif" font-size="10" font-weight="700">Endast 500 Hz Klocka &amp; Busslogg</text>

  <line x1="312" y1="560" x2="356" y2="560" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="560" r="3" fill="#16a34a"/>
  <text x="303" y="564" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D2 → PHI2 (500 Hz)</text>

  <line x1="312" y1="590" x2="356" y2="590" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="590" r="3" fill="#16a34a"/>
  <text x="303" y="594" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">D4 → /RESET · D3 ← R/W</text>

  <line x1="312" y1="638" x2="388" y2="638" stroke="#d97706" stroke-width="2.4"/>
  <circle cx="388" cy="638" r="3.2" fill="#d97706"/>
  <text x="303" y="642" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="600">A0–A15 (PORTF / PORTK)</text>

  <line x1="312" y1="686" x2="420" y2="686" stroke="#2563eb" stroke-width="2.4" stroke-dasharray="4,3"/>
  <circle cx="420" cy="686" r="3.2" fill="#2563eb"/>
  <text x="303" y="690" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5" font-weight="600">D22–D29 (Alltid tri-state!)</text>

  <rect x="60" y="714" width="240" height="150" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="68" y="735" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="700">Tri-state (DDRA = 0x00) vid:</text>
  <text x="68" y="757" fill="#b45309" font-family="monospace" font-size="9">• $8000–$BFFF (W65C22 VIA)</text>
  <text x="68" y="779" fill="#15803d" font-family="monospace" font-size="9">• $0000–$7FFF (62256 32KB)</text>
  <text x="68" y="801" fill="#7e22ce" font-family="monospace" font-size="9">• $C000–$FFFF (AT28C256 ROM)</text>
  <text x="68" y="828" fill="#475569" font-family="sans-serif" font-size="9">Stegknappar: D11 (klocka) &amp; D12</text>
  <text x="68" y="846" fill="#475569" font-family="sans-serif" font-size="9">(instruktion via D13 ← SYNC pin 7)</text>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">3 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <line x1="356" y1="198" x2="502" y2="198" stroke="#16a34a" stroke-width="2"/>
  <circle cx="356" cy="198" r="3.2" fill="#16a34a"/>
  <text x="516" y="154" fill="#6b21a8" font-family="monospace" font-size="9.3" font-weight="700">U4A (1=A15, 2=A14 → ut 3): EEPROM /CE ($C000)</text>
  <text x="516" y="184" fill="#0f172a" font-family="monospace" font-size="9.3">U4B (4,5=R/W → ut 6): NOT(R/W)</text>
  <text x="516" y="214" fill="#15803d" font-family="monospace" font-size="9.3" font-weight="700">U4C (9=R̄/W, 10=PHI2 → ut 8): SRAM /WE (synkad!)</text>
  <text x="516" y="240" fill="#475569" font-family="sans-serif" font-size="9.1">SRAM /CE=A15 &amp; VIA CS1=A15, /CS2=A14 går direkt!</text>
  <text x="516" y="259" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND (U4D ledig)</text>

  <!-- CS1 i vänster CS-kanal (x=476): U4A pin 3 -> EEPROM /CE (y=346) -->
  <polyline points="502,162 476,162 476,346 502,346" fill="none" stroke="#9333ea" stroke-width="2"/>
  <!-- CS2 i vänster CS-kanal (x=462): U4C pin 8 -> SRAM /WE (y=754) -->
  <polyline points="502,214 462,214 462,754 502,754" fill="none" stroke="#15803d" stroke-width="2"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#9333ea" stroke-width="2.1"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#f3e8ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#9333ea" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U5: AT28C256 EEPROM</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$C000 ROM</text>

  <line x1="388" y1="370" x2="502" y2="370" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="370" r="3.2" fill="#d97706"/>
  <line x1="420" y1="408" x2="502" y2="408" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="408" r="3.2" fill="#2563eb"/>

  <text x="516" y="349" fill="#6b21a8" font-family="monospace" font-size="9.6" font-weight="700">← /CE (pin 20): $C000–$FFFF (16 KB ROM)</text>
  <text x="516" y="374" fill="#0f172a" font-family="monospace" font-size="9.3">A0–A14 ← Adressbuss (pin 1 = CPU A14 övre 16KB!)</text>
  <text x="516" y="412" fill="#0f172a" font-family="monospace" font-size="9.3">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="436" fill="#475569" font-family="monospace" font-size="8.8">/OE (pin 22) = GND · /WE (pin 27) = +5V (skrivskyddad)</text>
  <text x="516" y="454" fill="#64748b" font-family="monospace" font-size="8.6">VDD (pin 28) = +5V (+100nF) · VSS (pin 14) = GND</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$8000–$BFFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">CS1 (24) ← CPU A15 · /CS2 (23) ← CPU A14</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">= 6502 VIA LCD =</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">Hello, W65C02S!</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#dcfce7"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U6: 62256 SRAM</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">32 KB RAM</text>

  <line x1="388" y1="806" x2="502" y2="806" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="806" r="3.2" fill="#d97706"/>
  <line x1="420" y1="838" x2="502" y2="838" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="838" r="3.2" fill="#2563eb"/>

  <text x="516" y="758" fill="#14532d" font-family="monospace" font-size="9.4" font-weight="700">← /WE synkad (pin 27): $0000–$7FFF (32 KB — hela!)</text>
  <text x="516" y="780" fill="#0f172a" font-family="monospace" font-size="9.2">/CE (pin 20) ← CPU A15 direkt (aktiv LÅG)</text>
  <text x="516" y="810" fill="#0f172a" font-family="monospace" font-size="9.2">A0–A14 ← Adressbuss (pin 1 = CPU A14 NY!)</text>
  <text x="516" y="842" fill="#0f172a" font-family="monospace" font-size="9.2">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="866" fill="#64748b" font-family="monospace" font-size="8.6">/OE (pin 22) = GND · VDD (28) = +5V (+100nF) · VSS (14)</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 11</text>

  <rect x="988" y="142" width="242" height="80" rx="4" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="218" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$C000</text>
  <text x="1000" y="186" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">AT28C256 EEPROM (16 KB)</text>

  <rect x="988" y="228" width="242" height="80" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="241" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$BFFF</text>
  <text x="980" y="304" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="272" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA I/O (16 KB)</text>

  <rect x="988" y="314" width="242" height="148" rx="4" fill="#dcfce7" stroke="#22c55e" stroke-width="1.6"/>
  <text x="980" y="327" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="392" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">62256 SRAM (32 KB, hela!)</text>
</svg>''',
    "docs/schematics/steg-12.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 12 — Fristående 1 MHz-dator (Kristalloscillator + 74HC393 + RC-reset)">
  <defs>
    <pattern id="grid-steg-12" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-12)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 12 — Fristående 1 MHz-dator (Kristalloscillator + 74HC393 + RC-reset)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Arduinon kopplas bort helt! 16 MHz delas ner (÷16) till 1 MHz PHI2 och RC-kretsen sköter Power-On Reset.</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="1013.2" y1="34" x2="1028.2" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1033.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="926" y1="34" x2="941" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="946" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="870.8" y1="34" x2="885.8" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="890.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="815.5999999999999" y1="34" x2="830.5999999999999" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="835.5999999999999" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-12.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">+16MHz Osc, +74HC393, +10µF/10kΩ/Knapp</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">1 MHz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6" font-weight="400">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="200" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#ffedd5"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#ea580c" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">1 MHz Kristallklocka</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Arduino borta!</text>

  <rect x="60" y="521" width="102" height="98" rx="5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="111" y="541" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">16 MHz Osc</text>
  <text x="111" y="559" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.2">DIL-14 (5V)</text>
  <text x="111" y="577" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.2">14=+5V · 7=GND</text>
  <text x="111" y="601" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="8.8" font-weight="700">Pin 8: OUT →</text>

  <rect x="186" y="521" width="114" height="108" rx="5" fill="#fffbeb" stroke="#d97706" stroke-width="1.6"/>
  <text x="243" y="541" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="9.5" font-weight="700">74HC393</text>
  <text x="243" y="559" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.2">Pin 1: 1CLK in</text>
  <text x="243" y="575" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.2">Pin 2: 1MR = GND</text>
  <text x="243" y="593" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8">÷16 neddelning</text>
  <text x="243" y="613" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="8.8" font-weight="700">Pin 6 (1Q3)=1MHz</text>

  <line x1="162" y1="597" x2="186" y2="597" stroke="#16a34a" stroke-width="2"/>
  <line x1="300" y1="609" x2="356" y2="609" stroke="#16a34a" stroke-width="2.3"/>
  <circle cx="356" cy="609" r="3.2" fill="#16a34a"/>
  <text x="180" y="658" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">1,000 MHz PHI2 → CPU &amp; VIA (+100nF)</text>

  <rect x="48" y="700" width="264" height="180" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="49" y="701" width="262" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="48" y1="731" x2="312" y2="731" stroke="#334155" stroke-width="1.3"/>
  <text x="59" y="720" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Power-On Reset (RC)</text>
  <text x="302" y="720" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Auto-start</text>

  <text x="62" y="754" fill="#0f172a" font-family="monospace" font-size="9.1" font-weight="700">+5V ──[10 kΩ]──┬──► /RESET (CPU+VIA)</text>
  <text x="62" y="778" fill="#475569" font-family="monospace" font-size="9">               ├──[+10 µF]──► GND</text>
  <text x="62" y="802" fill="#475569" font-family="monospace" font-size="9">               └──[KNAPP ]──► GND</text>
  <text x="62" y="834" fill="#64748b" font-family="sans-serif" font-size="9.2">Håller /RESET LÅG ~50 ms vid påslag</text>
  <text x="62" y="852" fill="#15803d" font-family="sans-serif" font-size="9.2" font-weight="600">Tryck på knappen för manuell omstart</text>
  <line x1="312" y1="751" x2="356" y2="751" stroke="#16a34a" stroke-width="2.2"/>
  <circle cx="356" cy="751" r="3.2" fill="#16a34a"/>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">3 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <line x1="356" y1="198" x2="502" y2="198" stroke="#16a34a" stroke-width="2"/>
  <circle cx="356" cy="198" r="3.2" fill="#16a34a"/>
  <text x="516" y="154" fill="#6b21a8" font-family="monospace" font-size="9.3" font-weight="700">U4A (1=A15, 2=A14 → ut 3): EEPROM /CE ($C000)</text>
  <text x="516" y="184" fill="#0f172a" font-family="monospace" font-size="9.3">U4B (4,5=R/W → ut 6): NOT(R/W)</text>
  <text x="516" y="214" fill="#15803d" font-family="monospace" font-size="9.3" font-weight="700">U4C (9=R̄/W, 10=PHI2 → ut 8): SRAM /WE (synkad!)</text>
  <text x="516" y="240" fill="#475569" font-family="sans-serif" font-size="9.1">SRAM /CE=A15 &amp; VIA CS1=A15, /CS2=A14 går direkt!</text>
  <text x="516" y="259" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND (U4D ledig)</text>

  <!-- CS1 i vänster CS-kanal (x=476): U4A pin 3 -> EEPROM /CE (y=346) -->
  <polyline points="502,162 476,162 476,346 502,346" fill="none" stroke="#9333ea" stroke-width="2"/>
  <!-- CS2 i vänster CS-kanal (x=462): U4C pin 8 -> SRAM /WE (y=754) -->
  <polyline points="502,214 462,214 462,754 502,754" fill="none" stroke="#15803d" stroke-width="2"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#9333ea" stroke-width="2.1"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#f3e8ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#9333ea" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U5: AT28C256 EEPROM</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$C000 ROM</text>

  <line x1="388" y1="370" x2="502" y2="370" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="370" r="3.2" fill="#d97706"/>
  <line x1="420" y1="408" x2="502" y2="408" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="408" r="3.2" fill="#2563eb"/>

  <text x="516" y="349" fill="#6b21a8" font-family="monospace" font-size="9.6" font-weight="700">← /CE (pin 20): $C000–$FFFF (16 KB ROM)</text>
  <text x="516" y="374" fill="#0f172a" font-family="monospace" font-size="9.3">A0–A14 ← Adressbuss (pin 1 = CPU A14 övre 16KB!)</text>
  <text x="516" y="412" fill="#0f172a" font-family="monospace" font-size="9.3">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="436" fill="#475569" font-family="monospace" font-size="8.8">/OE (pin 22) = GND · /WE (pin 27) = +5V (skrivskyddad)</text>
  <text x="516" y="454" fill="#64748b" font-family="monospace" font-size="8.6">VDD (pin 28) = +5V (+100nF) · VSS (pin 14) = GND</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$8000–$BFFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">CS1 (24) ← CPU A15 · /CS2 (23) ← CPU A14</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">6502 FRISTAENDE</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">1 MHz KRISTALL</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#dcfce7"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U6: 62256 SRAM</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">32 KB RAM</text>

  <line x1="388" y1="806" x2="502" y2="806" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="806" r="3.2" fill="#d97706"/>
  <line x1="420" y1="838" x2="502" y2="838" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="838" r="3.2" fill="#2563eb"/>

  <text x="516" y="758" fill="#14532d" font-family="monospace" font-size="9.4" font-weight="700">← /WE synkad (pin 27): $0000–$7FFF (32 KB — hela!)</text>
  <text x="516" y="780" fill="#0f172a" font-family="monospace" font-size="9.2">/CE (pin 20) ← CPU A15 direkt (aktiv LÅG)</text>
  <text x="516" y="810" fill="#0f172a" font-family="monospace" font-size="9.2">A0–A14 ← Adressbuss (pin 1 = CPU A14 NY!)</text>
  <text x="516" y="842" fill="#0f172a" font-family="monospace" font-size="9.2">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="866" fill="#64748b" font-family="monospace" font-size="8.6">/OE (pin 22) = GND · VDD (28) = +5V (+100nF) · VSS (14)</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 12</text>

  <rect x="988" y="142" width="242" height="80" rx="4" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="218" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$C000</text>
  <text x="1000" y="186" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">AT28C256 EEPROM (16 KB)</text>

  <rect x="988" y="228" width="242" height="80" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="241" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$BFFF</text>
  <text x="980" y="304" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="272" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA I/O (16 KB)</text>

  <rect x="988" y="314" width="242" height="148" rx="4" fill="#dcfce7" stroke="#22c55e" stroke-width="1.6"/>
  <text x="980" y="327" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="392" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">62256 SRAM (32 KB, hela!)</text>
</svg>''',
    "docs/schematics/steg-13.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 960" role="img" aria-label="Steg 13 — Interaktiv 1 MHz-dator: Tryckknappar och Hårdvaruavbrott (/IRQ)">
  <defs>
    <pattern id="grid-steg-13" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#f1f5f9" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="1280" height="960" rx="10" fill="#ffffff"/>
  <rect x="12" y="12" width="1256" height="936" rx="7" fill="url(#grid-steg-13)" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="30" y="38" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 13 — Interaktiv 1 MHz-dator: Tryckknappar och Hårdvaruavbrott (/IRQ)</text>
  <text x="30" y="56" fill="#64748b" font-family="sans-serif" font-size="11.3">Knapp 1 på VIA CA1 utlöser hårdvaruavbrott via VIA /IRQ (pin 21) → CPU /IRQ (pin 4). Knapp 2 på PA7 nollställer.</text>
  <line x1="1145.2" y1="34" x2="1160.2" y2="34" stroke="#e11d48" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1165.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">/IRQ Avbrott</text>
  <line x1="1032.4" y1="34" x2="1047.4" y2="34" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1052.4" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Data D[0..7]</text>
  <line x1="900.4000000000001" y1="34" x2="915.4000000000001" y2="34" stroke="#d97706" stroke-width="3.2" stroke-linecap="round"/>
  <text x="920.4000000000001" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Adress A[0..15]</text>
  <line x1="813.2" y1="34" x2="828.2" y2="34" stroke="#16a34a" stroke-width="3.2" stroke-linecap="round"/>
  <text x="833.2" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">Kontroll</text>
  <line x1="758" y1="34" x2="773" y2="34" stroke="#334155" stroke-width="3.2" stroke-linecap="round"/>
  <text x="778" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">GND</text>
  <line x1="702.8" y1="34" x2="717.8" y2="34" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>
  <text x="722.8" y="38" fill="#0f172a" font-family="sans-serif" font-size="10.5" font-weight="600">+5V</text>
  <rect x="932" y="898" width="326" height="44" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>
  <text x="943" y="915" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">6502.smutje.se — steg-13.svg</text>
  <text x="943" y="931" fill="#64748b" font-family="sans-serif" font-size="9.2">+2 knappar på VIA, +2×10kΩ, +/IRQ-tråd</text>

  <text x="356" y="103" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">CTRL</text>
  <text x="388" y="103" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="9" font-weight="700">ADDR</text>
  <text x="420" y="103" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="9" font-weight="700">DATA</text>
  <line x1="356" y1="112" x2="356" y2="872" stroke="#16a34a" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="388" y1="112" x2="388" y2="872" stroke="#d97706" stroke-width="4.2" stroke-linecap="round"/>
  <line x1="420" y1="112" x2="420" y2="872" stroke="#2563eb" stroke-width="4.2" stroke-linecap="round"/>

  <rect x="86" y="98" width="226" height="336" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="87" y="99" width="224" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="86" y1="129" x2="312" y2="129" stroke="#334155" stroke-width="1.3"/>
  <text x="97" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U1: W65C02S</text>
  <text x="302" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">1 MHz CMOS</text>

  <line x1="168" y1="98" x2="168" y2="87" stroke="#dc2626" stroke-width="1.8"/>
  
  <line x1="168" y1="87" x2="168" y2="78" stroke="#dc2626" stroke-width="1.8"/>
  <line x1="161" y1="78" x2="175" y2="78" stroke="#dc2626" stroke-width="2.4"/>
  <text x="168" y="74" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+5V (8)</text>
  <text x="254" y="146" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.8">C1: 100nF</text>
  <line x1="168" y1="434" x2="168" y2="444" stroke="#334155" stroke-width="1.8"/>
  
  <line x1="168" y1="444" x2="168" y2="452" stroke="#334155" stroke-width="1.8"/>
  <line x1="159" y1="452" x2="177" y2="452" stroke="#334155" stroke-width="2.1"/>
  <line x1="162" y1="456" x2="174" y2="456" stroke="#334155" stroke-width="1.8"/>
  <line x1="165.2" y1="460" x2="170.8" y2="460" stroke="#334155" stroke-width="1.6"/>

  <!-- Pull-ups till vänster om CPU (fast storlek 48×148 i alla Steg 7–13) -->
  <rect x="24" y="184" width="48" height="148" rx="4" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>
  <text x="48" y="201" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="8.5" font-weight="700">+5V</text>
  <text x="48" y="216" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="8" font-weight="600">5×10kΩ</text>
  <text x="48" y="233" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">RDY (2)</text>
  <text x="48" y="248" text-anchor="middle" fill="#e11d48" font-family="monospace" font-size="7.6" font-weight="700">/IRQ (4)</text>
  <text x="48" y="263" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/NMI (6)</text>
  <text x="48" y="278" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">BE (36)</text>
  <text x="48" y="293" text-anchor="middle" fill="#475569" font-family="monospace" font-size="7.6">/SO (38)</text>
  <line x1="72" y1="258" x2="86" y2="258" stroke="#16a34a" stroke-width="1.6"/>

  <!-- CPU till Systembussen -->
  <line x1="312" y1="168" x2="356" y2="168" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="168" r="3" fill="#16a34a"/>
  <text x="303" y="172" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">PHI2 (37)</text>

  <line x1="312" y1="198" x2="356" y2="198" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="198" r="3" fill="#16a34a"/>
  <text x="303" y="202" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">/RESET (40)</text>

  <line x1="312" y1="228" x2="356" y2="228" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="228" r="3" fill="#16a34a"/>
  <text x="303" y="232" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="9.8" font-weight="600">R/W (34)</text>

  <line x1="312" y1="293" x2="388" y2="293" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="388" cy="293" r="3.4" fill="#d97706"/>
  <text x="303" y="297" text-anchor="end" fill="#b45309" font-family="monospace" font-size="10" font-weight="600">A0–A15 (9..25)</text>

  <line x1="312" y1="358" x2="420" y2="358" stroke="#2563eb" stroke-width="3.2"/>
  <circle cx="420" cy="358" r="3.4" fill="#2563eb"/>
  <text x="303" y="362" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="600">D0–D7 (26..33)</text>

  <rect x="48" y="476" width="264" height="200" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="49" y="477" width="262" height="30" rx="6" fill="#ffedd5"/>
  <line x1="48" y1="507" x2="312" y2="507" stroke="#ea580c" stroke-width="1.3"/>
  <text x="59" y="496" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">1 MHz Kristallklocka</text>
  <text x="302" y="496" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Arduino borta!</text>

  <rect x="60" y="521" width="102" height="98" rx="5" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
  <text x="111" y="541" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">16 MHz Osc</text>
  <text x="111" y="559" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.2">DIL-14 (5V)</text>
  <text x="111" y="577" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8.2">14=+5V · 7=GND</text>
  <text x="111" y="601" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="8.8" font-weight="700">Pin 8: OUT →</text>

  <rect x="186" y="521" width="114" height="108" rx="5" fill="#fffbeb" stroke="#d97706" stroke-width="1.6"/>
  <text x="243" y="541" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="9.5" font-weight="700">74HC393</text>
  <text x="243" y="559" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.2">Pin 1: 1CLK in</text>
  <text x="243" y="575" text-anchor="middle" fill="#475569" font-family="monospace" font-size="8.2">Pin 2: 1MR = GND</text>
  <text x="243" y="593" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="8">÷16 neddelning</text>
  <text x="243" y="613" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="8.8" font-weight="700">Pin 6 (1Q3)=1MHz</text>

  <line x1="162" y1="597" x2="186" y2="597" stroke="#16a34a" stroke-width="2"/>
  <line x1="300" y1="609" x2="356" y2="609" stroke="#16a34a" stroke-width="2.3"/>
  <circle cx="356" cy="609" r="3.2" fill="#16a34a"/>
  <text x="180" y="658" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="9" font-weight="700">1,000 MHz PHI2 → CPU &amp; VIA (+100nF)</text>

  <rect x="48" y="700" width="264" height="180" rx="7" fill="#f8fafc" stroke="#334155" stroke-width="2.1"/>
  <rect x="49" y="701" width="262" height="30" rx="6" fill="#e2e8f0"/>
  <line x1="48" y1="731" x2="312" y2="731" stroke="#334155" stroke-width="1.3"/>
  <text x="59" y="720" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Power-On Reset (RC)</text>
  <text x="302" y="720" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Auto-start</text>

  <text x="62" y="754" fill="#0f172a" font-family="monospace" font-size="9.1" font-weight="700">+5V ──[10 kΩ]──┬──► /RESET (CPU+VIA)</text>
  <text x="62" y="778" fill="#475569" font-family="monospace" font-size="9">               ├──[+10 µF]──► GND</text>
  <text x="62" y="802" fill="#475569" font-family="monospace" font-size="9">               └──[KNAPP ]──► GND</text>
  <text x="62" y="834" fill="#64748b" font-family="sans-serif" font-size="9.2">Håller /RESET LÅG ~50 ms vid påslag</text>
  <text x="62" y="852" fill="#15803d" font-family="sans-serif" font-size="9.2" font-weight="600">Tryck på knappen för manuell omstart</text>
  <line x1="312" y1="751" x2="356" y2="751" stroke="#16a34a" stroke-width="2.2"/>
  <circle cx="356" cy="751" r="3.2" fill="#16a34a"/>

  <rect x="502" y="98" width="344" height="174" rx="7" fill="#f8fafc" stroke="#ea580c" stroke-width="2.1"/>
  <rect x="503" y="99" width="342" height="30" rx="6" fill="#ffedd5"/>
  <line x1="502" y1="129" x2="846" y2="129" stroke="#ea580c" stroke-width="1.3"/>
  <text x="513" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U4: 74HC00 NAND</text>
  <text x="836" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">3 av 4 grindar</text>

  <line x1="388" y1="144" x2="502" y2="144" stroke="#d97706" stroke-width="2"/>
  <circle cx="388" cy="144" r="3.2" fill="#d97706"/>

  <line x1="356" y1="198" x2="502" y2="198" stroke="#16a34a" stroke-width="2"/>
  <circle cx="356" cy="198" r="3.2" fill="#16a34a"/>
  <text x="516" y="154" fill="#6b21a8" font-family="monospace" font-size="9.3" font-weight="700">U4A (1=A15, 2=A14 → ut 3): EEPROM /CE ($C000)</text>
  <text x="516" y="184" fill="#0f172a" font-family="monospace" font-size="9.3">U4B (4,5=R/W → ut 6): NOT(R/W)</text>
  <text x="516" y="214" fill="#15803d" font-family="monospace" font-size="9.3" font-weight="700">U4C (9=R̄/W, 10=PHI2 → ut 8): SRAM /WE (synkad!)</text>
  <text x="516" y="240" fill="#475569" font-family="sans-serif" font-size="9.1">SRAM /CE=A15 &amp; VIA CS1=A15, /CS2=A14 går direkt!</text>
  <text x="516" y="259" fill="#64748b" font-family="monospace" font-size="8.6">Pin 14 = +5V (+100nF) · Pin 7 = GND (U4D ledig)</text>

  <!-- CS1 i vänster CS-kanal (x=476): U4A pin 3 -> EEPROM /CE (y=346) -->
  <polyline points="502,162 476,162 476,346 502,346" fill="none" stroke="#9333ea" stroke-width="2"/>
  <!-- CS2 i vänster CS-kanal (x=462): U4C pin 8 -> SRAM /WE (y=754) -->
  <polyline points="502,214 462,214 462,754 502,754" fill="none" stroke="#15803d" stroke-width="2"/>

  <rect x="502" y="294" width="344" height="174" rx="7" fill="#f8fafc" stroke="#9333ea" stroke-width="2.1"/>
  <rect x="503" y="295" width="342" height="30" rx="6" fill="#f3e8ff"/>
  <line x1="502" y1="325" x2="846" y2="325" stroke="#9333ea" stroke-width="1.3"/>
  <text x="513" y="314" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U5: AT28C256 EEPROM</text>
  <text x="836" y="314" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$C000 ROM</text>

  <line x1="388" y1="370" x2="502" y2="370" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="370" r="3.2" fill="#d97706"/>
  <line x1="420" y1="408" x2="502" y2="408" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="408" r="3.2" fill="#2563eb"/>

  <text x="516" y="349" fill="#6b21a8" font-family="monospace" font-size="9.6" font-weight="700">← /CE (pin 20): $C000–$FFFF (16 KB ROM)</text>
  <text x="516" y="374" fill="#0f172a" font-family="monospace" font-size="9.3">A0–A14 ← Adressbuss (pin 1 = CPU A14 övre 16KB!)</text>
  <text x="516" y="412" fill="#0f172a" font-family="monospace" font-size="9.3">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="436" fill="#475569" font-family="monospace" font-size="8.8">/OE (pin 22) = GND · /WE (pin 27) = +5V (skrivskyddad)</text>
  <text x="516" y="454" fill="#64748b" font-family="monospace" font-size="8.6">VDD (pin 28) = +5V (+100nF) · VSS (pin 14) = GND</text>

  <rect x="502" y="490" width="344" height="196" rx="7" fill="#f8fafc" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="503" y="491" width="342" height="30" rx="6" fill="#fef9c3"/>
  <line x1="502" y1="521" x2="846" y2="521" stroke="#ca8a04" stroke-width="1.3"/>
  <text x="513" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U3: W65C22S VIA</text>
  <text x="836" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">$8000–$BFFF</text>

  <line x1="356" y1="558" x2="502" y2="558" stroke="#16a34a" stroke-width="1.9"/>
  <circle cx="356" cy="558" r="3" fill="#16a34a"/>
  <line x1="388" y1="582" x2="502" y2="582" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="582" r="3.2" fill="#d97706"/>
  <line x1="420" y1="606" x2="502" y2="606" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="606" r="3.2" fill="#2563eb"/>

  <text x="516" y="540" fill="#854d0e" font-family="monospace" font-size="9.2" font-weight="700">CS1 (24) ← CPU A15 · /CS2 (23) ← CPU A14</text>
  <text x="516" y="562" fill="#0f172a" font-family="monospace" font-size="9.1">PHI2 (25) · R/W (22) · /RESET (34)</text>
  <text x="516" y="586" fill="#0f172a" font-family="monospace" font-size="9.1">RS0–RS3 (pin 38..35) ← A0–A3</text>
  <text x="516" y="610" fill="#0f172a" font-family="monospace" font-size="9.1">D0–D7 (pin 33..26) ↔ Databuss</text>

  <text x="834" y="604" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA0 (2) →</text>
  <text x="834" y="628" text-anchor="end" fill="#15803d" font-family="monospace" font-size="9.2" font-weight="700">PA2 (4) →</text>
  <text x="834" y="652" text-anchor="end" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">PB0–PB7 (10..17) →</text>
  <text x="516" y="672" fill="#b91c1c" font-family="monospace" font-size="8.5" font-weight="700">VIA VDD = pin 20 (+100nF) · VSS = pin 1</text>

  <rect x="922" y="490" width="324" height="196" rx="7" fill="#f8fafc" stroke="#0284c7" stroke-width="2.1"/>
  <rect x="923" y="491" width="322" height="30" rx="6" fill="#e0f2fe"/>
  <line x1="922" y1="521" x2="1246" y2="521" stroke="#0284c7" stroke-width="1.3"/>
  <text x="933" y="510" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">LCD 16×2 (HD44780)</text>
  <text x="1236" y="510" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">8-bit på VIA</text>

  <line x1="846" y1="600" x2="922" y2="600" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="624" x2="922" y2="624" stroke="#16a34a" stroke-width="2"/>
  <line x1="846" y1="648" x2="922" y2="648" stroke="#2563eb" stroke-width="3.6"/>

  <!-- Grönt LCD-fönster i egen övre zon (y=viaY+40..86), pinntext under (y=viaY+114..162) -->
  <rect x="936" y="530" width="296" height="46" rx="4" fill="#d9f99d" stroke="#65a30d" stroke-width="1.4"/>
  <text x="946" y="549" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">1 MHz IRQ-DATOR *</text>
  <text x="946" y="567" fill="#1a2e05" font-family="monospace" font-size="9.5" font-weight="700">Tryck: 42</text>

  <text x="934" y="604" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 4: RS (0=cmd, 1=data)</text>
  <text x="934" y="628" fill="#0f172a" font-family="monospace" font-size="9.2" font-weight="600">Pin 6: E (läser på ↓ flank)</text>
  <text x="934" y="652" fill="#1d4ed8" font-family="monospace" font-size="9.2" font-weight="700">Pin 7..14: DB0–DB7 (8-bit)</text>
  <text x="934" y="673" fill="#64748b" font-family="monospace" font-size="8.4">1,5,16=GND · 2=+5V · 3=10k Pot · 15=220Ω</text>

  <rect x="502" y="708" width="344" height="172" rx="7" fill="#f8fafc" stroke="#16a34a" stroke-width="2.1"/>
  <rect x="503" y="709" width="342" height="30" rx="6" fill="#dcfce7"/>
  <line x1="502" y1="739" x2="846" y2="739" stroke="#16a34a" stroke-width="1.3"/>
  <text x="513" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">U6: 62256 SRAM</text>
  <text x="836" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">32 KB RAM</text>

  <line x1="388" y1="806" x2="502" y2="806" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="388" cy="806" r="3.2" fill="#d97706"/>
  <line x1="420" y1="838" x2="502" y2="838" stroke="#2563eb" stroke-width="2.4"/>
  <circle cx="420" cy="838" r="3.2" fill="#2563eb"/>

  <text x="516" y="758" fill="#14532d" font-family="monospace" font-size="9.4" font-weight="700">← /WE synkad (pin 27): $0000–$7FFF (32 KB — hela!)</text>
  <text x="516" y="780" fill="#0f172a" font-family="monospace" font-size="9.2">/CE (pin 20) ← CPU A15 direkt (aktiv LÅG)</text>
  <text x="516" y="810" fill="#0f172a" font-family="monospace" font-size="9.2">A0–A14 ← Adressbuss (pin 1 = CPU A14 NY!)</text>
  <text x="516" y="842" fill="#0f172a" font-family="monospace" font-size="9.2">D0–D7 (pin 11..13, 15..19) ↔ Databuss</text>
  <text x="516" y="866" fill="#64748b" font-family="monospace" font-size="8.6">/OE (pin 22) = GND · VDD (28) = +5V (+100nF) · VSS (14)</text>

  <rect x="922" y="98" width="324" height="370" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2.1"/>
  <rect x="923" y="99" width="322" height="30" rx="6" fill="#f1f5f9"/>
  <line x1="922" y1="129" x2="1246" y2="129" stroke="#64748b" stroke-width="1.3"/>
  <text x="933" y="118" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Minneskarta (64 KB)</text>
  <text x="1236" y="118" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 13</text>

  <rect x="988" y="142" width="242" height="80" rx="4" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.6"/>
  <text x="980" y="155" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$FFFF</text>
  <text x="980" y="218" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$C000</text>
  <text x="1000" y="186" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">AT28C256 EEPROM (16 KB)</text>

  <rect x="988" y="228" width="242" height="80" rx="4" fill="#fef9c3" stroke="#eab308" stroke-width="1.6"/>
  <text x="980" y="241" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$BFFF</text>
  <text x="980" y="304" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$8000</text>
  <text x="1000" y="272" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">W65C22S VIA I/O (16 KB)</text>

  <rect x="988" y="314" width="242" height="148" rx="4" fill="#dcfce7" stroke="#22c55e" stroke-width="1.6"/>
  <text x="980" y="327" text-anchor="end" fill="#475569" font-family="monospace" font-size="8.8" font-weight="700">$7FFF</text>
  <text x="980" y="458" text-anchor="end" fill="#64748b" font-family="monospace" font-size="8.8">$0000</text>
  <text x="1000" y="392" fill="#0f172a" font-family="monospace" font-size="9.5" font-weight="700">62256 SRAM (32 KB, hela!)</text>

  <rect x="922" y="708" width="324" height="172" rx="7" fill="#f8fafc" stroke="#e11d48" stroke-width="2.1"/>
  <rect x="923" y="709" width="322" height="30" rx="6" fill="#ffe4e6"/>
  <line x1="922" y1="739" x2="1246" y2="739" stroke="#e11d48" stroke-width="1.3"/>
  <text x="933" y="728" fill="#0f172a" font-family="monospace" font-size="12" font-weight="700">Knappar &amp; /IRQ</text>
  <text x="1236" y="728" text-anchor="end" fill="#475569" font-family="monospace" font-size="9.5" font-weight="700">Steg 13 NY!</text>

  <text x="936" y="760" fill="#9f1239" font-family="monospace" font-size="9.4" font-weight="700">KNAPP 1 → VIA CA1 (pin 40)</text>
  <text x="936" y="778" fill="#475569" font-family="sans-serif" font-size="9">+ 10 kΩ pull-up (fallande flank = IRQ!)</text>
  <text x="936" y="810" fill="#075985" font-family="monospace" font-size="9.4" font-weight="700">KNAPP 2 → VIA PA7 (pin 9)</text>
  <text x="936" y="828" fill="#475569" font-family="sans-serif" font-size="9">+ 10 kΩ pull-up (nollställer räknaren)</text>
  <text x="936" y="860" fill="#9f1239" font-family="monospace" font-size="8.8" font-weight="700">IER=$82 · PCR=$00 · Vektor $FFFE → ISR</text>

  <!-- Korsningsfri L-koppling från Knappar in till VIA högersida -->
  <polyline points="922,758 892,758 892,670 846,670" fill="none" stroke="#e11d48" stroke-width="2"/>

  <!-- Hårdvaruavbrott /IRQ från VIA pin 21 (vänster) via fri toppkanal y=74 till CPU pin 4 -->
  <polyline points="502,528 488,528 488,74 58,74 58,144 86,144" fill="none" stroke="#e11d48" stroke-width="2.4" stroke-dasharray="6,3"/>
  <text x="96" y="148" text-anchor="start" fill="#e11d48" font-family="monospace" font-size="9.8" font-weight="600">IRQ (4)</text><line x1="96.0" y1="138.6" x2="137.8" y2="138.6" stroke="#e11d48" stroke-width="1.25" stroke-linecap="round"/>
  <text x="275" y="69" fill="#e11d48" font-family="monospace" font-size="9.2" font-weight="700">/IRQ: VIA pin 21 (open-drain) ──► CPU pin 4 (+ R2 10kΩ pull-up till +5V)</text>
</svg>''',
    "docs/pinouts/breadboard-layout.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 565" role="img" aria-label="Kvarterskarta över tre sammankopplade 830-håls kopplingsdäck och Arduino Mega 2560">
<rect width="940" height="565" rx="10" fill="#ffffff"/>
<text x="374" y="24" text-anchor="middle" fill="#b91c1c" font-family="sans-serif" font-size="11.5" font-weight="700">Byglar över mittavbrottet (rad 30–31) på både +5V och GND</text>
<line x1="374" y1="28" x2="374" y2="41" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="3,2"/>

          <!-- Kopplingsdäck 1 ytterram -->
          <rect x="92" y="42" width="564" height="138" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>
          <!-- Avskiljningslinjer för strömskenor + mittskåra -->
          <line x1="102" y1="70" x2="646" y2="70" stroke="#e2e8f0" stroke-width="1.2"/>
          <line x1="102" y1="152" x2="646" y2="152" stroke="#e2e8f0" stroke-width="1.2"/>
          <rect x="106" y="118" width="536" height="6" rx="3" fill="#e2e8f0"/>

          <!-- Övre strömskena (+5V & GND) med mittavbrott -->
          <line x1="110" y1="54" x2="362" y2="54" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="386" y1="54" x2="638" y2="54" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="110" y1="64" x2="362" y2="64" stroke="#2563eb" stroke-width="2.2"/>
          <line x1="386" y1="64" x2="638" y2="64" stroke="#2563eb" stroke-width="2.2"/>
          <!-- Byglar över övre mittavbrottet -->
          <path d="M 363 54 C 366 47, 382 47, 385 54" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M 363 64 C 366 70, 382 70, 385 64" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="363" cy="54" r="2.2" fill="#dc2626"/><circle cx="385" cy="54" r="2.2" fill="#dc2626"/>
          <circle cx="363" cy="64" r="2.2" fill="#1d4ed8"/><circle cx="385" cy="64" r="2.2" fill="#1d4ed8"/>

          <!-- Undre strömskena (+5V & GND) med mittavbrott -->
          <line x1="110" y1="158" x2="362" y2="158" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="386" y1="158" x2="638" y2="158" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="110" y1="168" x2="362" y2="168" stroke="#2563eb" stroke-width="2.2"/>
          <line x1="386" y1="168" x2="638" y2="168" stroke="#2563eb" stroke-width="2.2"/>
          <!-- Byglar över undre mittavbrottet -->
          <path d="M 363 158 C 366 152, 382 152, 385 158" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M 363 168 C 366 175, 382 175, 385 168" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="363" cy="158" r="2.2" fill="#dc2626"/><circle cx="385" cy="158" r="2.2" fill="#dc2626"/>
          <circle cx="363" cy="168" r="2.2" fill="#1d4ed8"/><circle cx="385" cy="168" r="2.2" fill="#1d4ed8"/>

          <!-- + / - markeringar -->
          <text x="101" y="57" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+</text>
          <text x="101" y="67" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="700">−</text>
          <text x="101" y="161" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+</text>
          <text x="101" y="171" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="700">−</text>

          <!-- Dedikerad DÄCK-rubrik i fri zon (dy=43) OVANFÖR alla kretsar! -->
          <text x="110" y="85" fill="#334155" font-family="monospace" font-size="11.5" font-weight="700">DÄCK 1 — Puls &amp; hjärna (överst)</text>
        

          <!-- Kopplingsdäck 2 ytterram -->
          <rect x="92" y="198" width="564" height="138" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>
          <!-- Avskiljningslinjer för strömskenor + mittskåra -->
          <line x1="102" y1="226" x2="646" y2="226" stroke="#e2e8f0" stroke-width="1.2"/>
          <line x1="102" y1="308" x2="646" y2="308" stroke="#e2e8f0" stroke-width="1.2"/>
          <rect x="106" y="274" width="536" height="6" rx="3" fill="#e2e8f0"/>

          <!-- Övre strömskena (+5V & GND) med mittavbrott -->
          <line x1="110" y1="210" x2="362" y2="210" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="386" y1="210" x2="638" y2="210" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="110" y1="220" x2="362" y2="220" stroke="#2563eb" stroke-width="2.2"/>
          <line x1="386" y1="220" x2="638" y2="220" stroke="#2563eb" stroke-width="2.2"/>
          <!-- Byglar över övre mittavbrottet -->
          <path d="M 363 210 C 366 203, 382 203, 385 210" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M 363 220 C 366 226, 382 226, 385 220" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="363" cy="210" r="2.2" fill="#dc2626"/><circle cx="385" cy="210" r="2.2" fill="#dc2626"/>
          <circle cx="363" cy="220" r="2.2" fill="#1d4ed8"/><circle cx="385" cy="220" r="2.2" fill="#1d4ed8"/>

          <!-- Undre strömskena (+5V & GND) med mittavbrott -->
          <line x1="110" y1="314" x2="362" y2="314" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="386" y1="314" x2="638" y2="314" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="110" y1="324" x2="362" y2="324" stroke="#2563eb" stroke-width="2.2"/>
          <line x1="386" y1="324" x2="638" y2="324" stroke="#2563eb" stroke-width="2.2"/>
          <!-- Byglar över undre mittavbrottet -->
          <path d="M 363 314 C 366 308, 382 308, 385 314" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M 363 324 C 366 331, 382 331, 385 324" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="363" cy="314" r="2.2" fill="#dc2626"/><circle cx="385" cy="314" r="2.2" fill="#dc2626"/>
          <circle cx="363" cy="324" r="2.2" fill="#1d4ed8"/><circle cx="385" cy="324" r="2.2" fill="#1d4ed8"/>

          <!-- + / - markeringar -->
          <text x="101" y="213" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+</text>
          <text x="101" y="223" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="700">−</text>
          <text x="101" y="317" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+</text>
          <text x="101" y="327" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="700">−</text>

          <!-- Dedikerad DÄCK-rubrik i fri zon (dy=43) OVANFÖR alla kretsar! -->
          <text x="110" y="241" fill="#334155" font-family="monospace" font-size="11.5" font-weight="700">DÄCK 2 — Minne &amp; adressavkodning (mitten)</text>
        

          <!-- Kopplingsdäck 3 ytterram -->
          <rect x="92" y="354" width="564" height="138" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>
          <!-- Avskiljningslinjer för strömskenor + mittskåra -->
          <line x1="102" y1="382" x2="646" y2="382" stroke="#e2e8f0" stroke-width="1.2"/>
          <line x1="102" y1="464" x2="646" y2="464" stroke="#e2e8f0" stroke-width="1.2"/>
          <rect x="106" y="430" width="536" height="6" rx="3" fill="#e2e8f0"/>

          <!-- Övre strömskena (+5V & GND) med mittavbrott -->
          <line x1="110" y1="366" x2="362" y2="366" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="386" y1="366" x2="638" y2="366" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="110" y1="376" x2="362" y2="376" stroke="#2563eb" stroke-width="2.2"/>
          <line x1="386" y1="376" x2="638" y2="376" stroke="#2563eb" stroke-width="2.2"/>
          <!-- Byglar över övre mittavbrottet -->
          <path d="M 363 366 C 366 359, 382 359, 385 366" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M 363 376 C 366 382, 382 382, 385 376" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="363" cy="366" r="2.2" fill="#dc2626"/><circle cx="385" cy="366" r="2.2" fill="#dc2626"/>
          <circle cx="363" cy="376" r="2.2" fill="#1d4ed8"/><circle cx="385" cy="376" r="2.2" fill="#1d4ed8"/>

          <!-- Undre strömskena (+5V & GND) med mittavbrott -->
          <line x1="110" y1="470" x2="362" y2="470" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="386" y1="470" x2="638" y2="470" stroke="#ef4444" stroke-width="2.2"/>
          <line x1="110" y1="480" x2="362" y2="480" stroke="#2563eb" stroke-width="2.2"/>
          <line x1="386" y1="480" x2="638" y2="480" stroke="#2563eb" stroke-width="2.2"/>
          <!-- Byglar över undre mittavbrottet -->
          <path d="M 363 470 C 366 464, 382 464, 385 470" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M 363 480 C 366 487, 382 487, 385 480" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="363" cy="470" r="2.2" fill="#dc2626"/><circle cx="385" cy="470" r="2.2" fill="#dc2626"/>
          <circle cx="363" cy="480" r="2.2" fill="#1d4ed8"/><circle cx="385" cy="480" r="2.2" fill="#1d4ed8"/>

          <!-- + / - markeringar -->
          <text x="101" y="369" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+</text>
          <text x="101" y="379" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="700">−</text>
          <text x="101" y="473" fill="#dc2626" font-family="monospace" font-size="9.5" font-weight="700">+</text>
          <text x="101" y="483" fill="#1d4ed8" font-family="monospace" font-size="10" font-weight="700">−</text>

          <!-- Dedikerad DÄCK-rubrik i fri zon (dy=43) OVANFÖR alla kretsar! -->
          <text x="110" y="397" fill="#334155" font-family="monospace" font-size="11.5" font-weight="700">DÄCK 3 — I/O, skärm &amp; knappar (nederst)</text>
        

        <!-- Vertikal +5V matningsstam mellan alla 3 däck -->
        <line x1="44" y1="54" x2="44" y2="470" stroke="#dc2626" stroke-width="2.6" stroke-linecap="round"/>
        <!-- Vertikal GND matningsstam mellan alla 3 däck -->
        <line x1="62" y1="64" x2="62" y2="480" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/>
      

          <line x1="44" y1="54" x2="110" y2="54" stroke="#dc2626" stroke-width="2"/>
          <line x1="44" y1="158" x2="110" y2="158" stroke="#dc2626" stroke-width="2"/>
          <circle cx="44" cy="54" r="3" fill="#dc2626"/>
          <circle cx="44" cy="158" r="3" fill="#dc2626"/>

          <line x1="62" y1="64" x2="110" y2="64" stroke="#1d4ed8" stroke-width="2"/>
          <line x1="62" y1="168" x2="110" y2="168" stroke="#1d4ed8" stroke-width="2"/>
          <circle cx="62" cy="64" r="3" fill="#1d4ed8"/>
          <circle cx="62" cy="168" r="3" fill="#1d4ed8"/>
        

          <line x1="44" y1="210" x2="110" y2="210" stroke="#dc2626" stroke-width="2"/>
          <line x1="44" y1="314" x2="110" y2="314" stroke="#dc2626" stroke-width="2"/>
          <circle cx="44" cy="210" r="3" fill="#dc2626"/>
          <circle cx="44" cy="314" r="3" fill="#dc2626"/>

          <line x1="62" y1="220" x2="110" y2="220" stroke="#1d4ed8" stroke-width="2"/>
          <line x1="62" y1="324" x2="110" y2="324" stroke="#1d4ed8" stroke-width="2"/>
          <circle cx="62" cy="220" r="3" fill="#1d4ed8"/>
          <circle cx="62" cy="324" r="3" fill="#1d4ed8"/>
        

          <line x1="44" y1="366" x2="110" y2="366" stroke="#dc2626" stroke-width="2"/>
          <line x1="44" y1="470" x2="110" y2="470" stroke="#dc2626" stroke-width="2"/>
          <circle cx="44" cy="366" r="3" fill="#dc2626"/>
          <circle cx="44" cy="470" r="3" fill="#dc2626"/>

          <line x1="62" y1="376" x2="110" y2="376" stroke="#1d4ed8" stroke-width="2"/>
          <line x1="62" y1="480" x2="110" y2="480" stroke="#1d4ed8" stroke-width="2"/>
          <circle cx="62" cy="376" r="3" fill="#1d4ed8"/>
          <circle cx="62" cy="480" r="3" fill="#1d4ed8"/>
        
<text x="24" y="268" text-anchor="middle" fill="#b91c1c" font-family="sans-serif" font-size="11" font-weight="700" transform="rotate(-90 24 268)">+5V (röd) &amp; GND (blå) mellan däcken</text>

          <rect x="110" y="93" width="212" height="54" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="2" stroke-dasharray="6,4"/>
          
          <text x="216" y="116" text-anchor="middle" fill="#475569" font-family="monospace" font-size="12.5" font-weight="700">16 MHz + 74HC393 + RC</text>
          <text x="216" y="134" text-anchor="middle" fill="#475569" font-family="sans-serif" font-size="10.8">Reservera för Steg 12</text>
        

          <rect x="340" y="93" width="288" height="54" rx="7" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
          <path d="M 340 114 A 6 6 0 0 1 340 126" fill="none" stroke="#2563eb" stroke-width="1.8"/>
          <text x="484" y="116" text-anchor="middle" fill="#1e3a8a" font-family="monospace" font-size="12.5" font-weight="700">W65C02S CPU (40 pin)</text>
          <text x="484" y="134" text-anchor="middle" fill="#1e3a8a" font-family="sans-serif" font-size="10.8">Placeras här redan i Steg 1!</text>
        

          <rect x="110" y="249" width="174" height="54" rx="7" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
          <path d="M 110 270 A 6 6 0 0 1 110 282" fill="none" stroke="#16a34a" stroke-width="1.8"/>
          <text x="197" y="272" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="12.5" font-weight="700">62256 SRAM (28p)</text>
          <text x="197" y="290" text-anchor="middle" fill="#14532d" font-family="sans-serif" font-size="10.8">Steg 9 + 11 (32 KB)</text>
        

          <rect x="296" y="249" width="178" height="54" rx="7" fill="#f3e8ff" stroke="#9333ea" stroke-width="2"/>
          <path d="M 296 270 A 6 6 0 0 1 296 282" fill="none" stroke="#9333ea" stroke-width="1.8"/>
          <text x="385" y="272" text-anchor="middle" fill="#581c87" font-family="monospace" font-size="12.5" font-weight="700">AT28C256 ROM (28p)</text>
          <text x="385" y="290" text-anchor="middle" fill="#581c87" font-family="sans-serif" font-size="10.8">Steg 10 + 11 (EEPROM)</text>
        

          <rect x="486" y="249" width="148" height="54" rx="7" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>
          <path d="M 486 270 A 6 6 0 0 1 486 282" fill="none" stroke="#ca8a04" stroke-width="1.8"/>
          <text x="560" y="272" text-anchor="middle" fill="#713f12" font-family="monospace" font-size="12.5" font-weight="700">74HC00 (14p)</text>
          <text x="560" y="290" text-anchor="middle" fill="#713f12" font-family="sans-serif" font-size="10.8">Steg 7–11 (NAND)</text>
        

          <rect x="110" y="405" width="232" height="54" rx="7" fill="#fef9c3" stroke="#d97706" stroke-width="2"/>
          <path d="M 110 426 A 6 6 0 0 1 110 438" fill="none" stroke="#d97706" stroke-width="1.8"/>
          <text x="226" y="428" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="12.5" font-weight="700">W65C22S VIA (40 pin)</text>
          <text x="226" y="446" text-anchor="middle" fill="#78350f" font-family="sans-serif" font-size="10.8">Steg 7 (I/O-portar &amp; /IRQ)</text>
        

          <rect x="356" y="405" width="278" height="54" rx="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
          <path d="M 356 426 A 6 6 0 0 1 356 438" fill="none" stroke="#0284c7" stroke-width="1.8"/>
          <text x="495" y="428" text-anchor="middle" fill="#0c4a6e" font-family="monospace" font-size="12.5" font-weight="700">LCD 16×2 + Pot + Knappar</text>
          <text x="495" y="446" text-anchor="middle" fill="#0c4a6e" font-family="sans-serif" font-size="10.8">Steg 4, 5, 7 och 13</text>
        

        <rect x="708" y="86" width="208" height="356" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2.4" stroke-dasharray="8,5"/>
        <text x="812" y="130" text-anchor="middle" fill="#1e3a8a" font-family="monospace" font-size="16" font-weight="700">Arduino Mega</text>
        <text x="812" y="152" text-anchor="middle" fill="#1e3a8a" font-family="monospace" font-size="16" font-weight="700">2560</text>
        <text x="812" y="184" text-anchor="middle" fill="#2563eb" font-family="sans-serif" font-size="13" font-weight="700">Startmotorn</text>
        <text x="812" y="208" text-anchor="middle" fill="#475569" font-family="sans-serif" font-size="11.2">Klocka, reset, minne &amp; logg</text>
        <text x="812" y="226" text-anchor="middle" fill="#475569" font-family="sans-serif" font-size="11.2">under Steg 1–11</text>

        <rect x="726" y="254" width="172" height="82" rx="7" fill="#ffffff" stroke="#93c5fd" stroke-width="1.4"/>
        <text x="812" y="276" text-anchor="middle" fill="#b45309" font-family="monospace" font-size="10.5" font-weight="700">A0–A15 (PORTF / PORTK)</text>
        <text x="812" y="297" text-anchor="middle" fill="#1d4ed8" font-family="monospace" font-size="10.5" font-weight="700">D0–D7  (PORTA via 100Ω)</text>
        <text x="812" y="318" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="10.5" font-weight="700">PHI2 · R/W · /RESET</text>

        <text x="812" y="378" text-anchor="middle" fill="#64748b" font-family="sans-serif" font-size="10.8">Streckad kontur = fasas ut</text>
        <text x="812" y="396" text-anchor="middle" fill="#64748b" font-family="sans-serif" font-size="10.8">och kopplas loss helt</text>
        <text x="812" y="414" text-anchor="middle" fill="#1e40af" font-family="sans-serif" font-size="11" font-weight="700">i Steg 12 (1 MHz kristall)!</text>

        <!-- Streckade anslutningspilar mellan däcken och Arduinon -->
        <line x1="656" y1="120" x2="708" y2="120" stroke="#3b82f6" stroke-width="2" stroke-dasharray="5,4"/>
        <line x1="656" y1="276" x2="708" y2="276" stroke="#3b82f6" stroke-width="2" stroke-dasharray="5,4"/>
        <line x1="656" y1="432" x2="708" y2="432" stroke="#3b82f6" stroke-width="2" stroke-dasharray="5,4"/>
      
<text x="92" y="534" fill="#475569" font-family="sans-serif" font-size="12">Tips: Snäpp ihop tre 830-håls kopplingsdäck redan i Steg 1, bygla alla mittavbrott och mät 5,0 V i alla fyra hörnen!</text>
</svg>''',
    "docs/pinouts/steg11-adressavkodning.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 520" role="img" aria-label="Steg 11 adressavkodning och klocksynkroniserad SRAM-skrivning med en enda 74HC00">
  <rect width="940" height="520" rx="10" fill="#ffffff"/>
  <text x="28" y="34" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 11 — Städad 64 KB adressrymd + PHI2-synkroniserad SRAM /WE (1 st 74HC00)</text>
  <text x="28" y="53" fill="#64748b" font-family="sans-serif" font-size="11.5">Tre av fyra NAND-grindar i ett enda 74HC00-chip ger både 64 KB-avkodning och glappfri 1 MHz SRAM-skrivning.</text>

  <!-- VÄNSTER: W65C02S CPU -->
  <rect x="28" y="80" width="186" height="390" rx="8" fill="#f8fafc" stroke="#334155" stroke-width="2.2"/>
  <rect x="29" y="81" width="184" height="32" rx="7" fill="#e2e8f0"/>
  <text x="121" y="102" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="13" font-weight="700">W65C02S CPU</text>

  <!-- CPU Utgångar -->
  <text x="202" y="144" text-anchor="end" fill="#b45309" font-family="monospace" font-size="11.5" font-weight="700">A15 (pin 25)</text>
  <text x="202" y="204" text-anchor="end" fill="#b45309" font-family="monospace" font-size="11.5" font-weight="700">A14 (pin 24)</text>
  <text x="202" y="314" text-anchor="end" fill="#15803d" font-family="monospace" font-size="11.5" font-weight="700">R/W (pin 34)</text>
  <text x="202" y="384" text-anchor="end" fill="#15803d" font-family="monospace" font-size="11.5" font-weight="700">PHI2 (pin 37)</text>

  <!-- MITTEN: 74HC00 (3 av 4 grindar) -->
  <rect x="320" y="110" width="248" height="330" rx="8" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
  <rect x="321" y="111" width="246" height="30" rx="7" fill="#fef3c7"/>
  <text x="444" y="131" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="12" font-weight="700">74HC00 (3 av 4 grindar)</text>
  <text x="444" y="428" text-anchor="middle" fill="#92400e" font-family="monospace" font-size="9.8">Pin 14 = +5V (+100nF) · Pin 7 = GND</text>

  <!-- Grind U4A: NAND(A15, A14) -> EEPROM /CE -->
  <path d="M 405 156 L 427 156 A 20 20 0 0 1 427 196 L 405 196 Z" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
  <circle cx="451" cy="176" r="4" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
  <text x="424" y="180" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="10" font-weight="700">U4A</text>
  <text x="399" y="164" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5">pin 1</text>
  <text x="399" y="193" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5">pin 2</text>
  <text x="460" y="170" fill="#78350f" font-family="monospace" font-size="9.5" font-weight="700">pin 3</text>

  <!-- Grind U4B: NOT(R/W) -->
  <path d="M 380 290 L 402 290 A 20 20 0 0 1 402 330 L 380 330 Z" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
  <circle cx="426" cy="310" r="4" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
  <text x="399" y="314" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="10" font-weight="700">U4B</text>
  <text x="374" y="302" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5">pin 4,5</text>
  <text x="434" y="304" fill="#78350f" font-family="monospace" font-size="9.5" font-weight="700">pin 6 (R̄/W)</text>

  <!-- Grind U4C: NAND(NOT R/W, PHI2) -> SRAM /WE -->
  <path d="M 468 352 L 490 352 A 20 20 0 0 1 490 392 L 468 392 Z" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
  <circle cx="514" cy="372" r="4" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
  <text x="487" y="376" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="10" font-weight="700">U4C</text>
  <text x="463" y="361" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5">pin 9</text>
  <text x="463" y="389" text-anchor="end" fill="#64748b" font-family="monospace" font-size="9.5">pin 10</text>
  <text x="522" y="366" fill="#78350f" font-family="monospace" font-size="9.5" font-weight="700">pin 8</text>

  <!-- HÖGER TOPP: AT28C256 EEPROM ($C000-$FFFF) -->
  <rect x="646" y="74" width="266" height="122" rx="8" fill="#faf5ff" stroke="#9333ea" stroke-width="2.1"/>
  <rect x="647" y="75" width="264" height="28" rx="7" fill="#f3e8ff"/>
  <text x="779" y="94" text-anchor="middle" fill="#581c87" font-family="monospace" font-size="12" font-weight="700">AT28C256 EEPROM ($C000–$FFFF)</text>
  <text x="658" y="124" fill="#581c87" font-family="monospace" font-size="10.5" font-weight="700">/CE (pin 20) ← NAND(A15, A14)</text>
  <text x="658" y="146" fill="#334155" font-family="monospace" font-size="10.5">A14 (pin 1)  ← CPU A14 (övre 16 KB)</text>
  <text x="658" y="168" fill="#64748b" font-family="monospace" font-size="10">/OE (pin 22) = GND · /WE (pin 27) = +5V</text>

  <!-- HÖGER MITTEN: W65C22S VIA ($8000-$BFFF) -->
  <rect x="646" y="216" width="266" height="114" rx="8" fill="#fefce8" stroke="#ca8a04" stroke-width="2.1"/>
  <rect x="647" y="217" width="264" height="28" rx="7" fill="#fef9c3"/>
  <text x="779" y="236" text-anchor="middle" fill="#713f12" font-family="monospace" font-size="12" font-weight="700">W65C22S VIA ($8000–$BFFF)</text>
  <text x="658" y="266" fill="#713f12" font-family="monospace" font-size="10.5" font-weight="700">CS1  (pin 24) ← CPU A15 direkt (HÖG)</text>
  <text x="658" y="288" fill="#713f12" font-family="monospace" font-size="10.5" font-weight="700">/CS2 (pin 23) ← CPU A14 direkt (LÅG)</text>
  <text x="658" y="310" fill="#64748b" font-family="monospace" font-size="10">Inga externa logikgrindar behövs!</text>

  <!-- HÖGER BOTTEN: 62256 SRAM ($0000-$7FFF) -->
  <rect x="646" y="350" width="266" height="132" rx="8" fill="#f0fdf4" stroke="#16a34a" stroke-width="2.1"/>
  <rect x="647" y="351" width="264" height="28" rx="7" fill="#dcfce7"/>
  <text x="779" y="370" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="12" font-weight="700">62256 SRAM ($0000–$7FFF · 32 KB)</text>
  <text x="658" y="398" fill="#15803d" font-family="monospace" font-size="10.5" font-weight="700">/WE (pin 27) ← U4C pin 8 (PHI2-synkad!)</text>
  <text x="658" y="420" fill="#14532d" font-family="monospace" font-size="10.5" font-weight="700">/CE (pin 20) ← CPU A15 direkt (LÅG)</text>
  <text x="658" y="442" fill="#334155" font-family="monospace" font-size="10.5">A14 (pin 1)  ← CPU A14 (alla 32 KB!)</text>
  <text x="658" y="464" fill="#64748b" font-family="monospace" font-size="10">/OE (pin 22) = GND</text>

  <!-- LEDNINGAR (korsningsfria stammar vid x=250 för A15 och x=280 för A14) -->
  <!-- A15 (y=140) -> U4A pin 1 (y=166), VIA CS1 (y=262) och SRAM /CE (y=416) -->
  <line x1="214" y1="140" x2="250" y2="140" stroke="#d97706" stroke-width="2.2"/>
  <line x1="250" y1="140" x2="250" y2="455" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="250" cy="166" r="3.2" fill="#d97706"/>
  <line x1="250" y1="166" x2="405" y2="166" stroke="#d97706" stroke-width="2"/>
  <!-- A15 grenar runt 74HC00 till VIA CS1 och SRAM /CE via x=602 -->
  <polyline points="250,92 602,92 602,416 646,416" fill="none" stroke="#d97706" stroke-width="2"/>
  <line x1="250" y1="92" x2="250" y2="140" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="250" cy="140" r="3.2" fill="#d97706"/>
  <circle cx="602" cy="262" r="3.2" fill="#d97706"/>
  <line x1="602" y1="262" x2="646" y2="262" stroke="#d97706" stroke-width="2"/>

  <!-- A14 (y=200) -> U4A pin 2 (y=186), EEPROM A14 (y=142), VIA /CS2 (y=284), SRAM A14 (y=438) -->
  <line x1="214" y1="200" x2="282" y2="200" stroke="#ea580c" stroke-width="2"/>
  <polyline points="282,186 405,186" fill="none" stroke="#ea580c" stroke-width="2"/>
  <polyline points="282,200 282,102 622,102 622,438 646,438" fill="none" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="5,3"/>
  <circle cx="282" cy="186" r="3" fill="#ea580c"/>
  <circle cx="622" cy="142" r="3" fill="#ea580c"/>
  <line x1="622" y1="142" x2="646" y2="142" stroke="#ea580c" stroke-width="1.8"/>
  <circle cx="622" cy="284" r="3" fill="#ea580c"/>
  <line x1="622" y1="284" x2="646" y2="284" stroke="#ea580c" stroke-width="1.8"/>

  <!-- U4A ut pin 3 -> EEPROM /CE (y=120) -->
  <polyline points="455,176 582,176 582,120 646,120" fill="none" stroke="#9333ea" stroke-width="2.2"/>

  <!-- R/W (y=310) -> U4B pin 4 & 5 -->
  <line x1="214" y1="310" x2="365" y2="310" stroke="#16a34a" stroke-width="2"/>
  <polyline points="365,300 380,300" fill="none" stroke="#16a34a" stroke-width="2"/>
  <polyline points="365,300 365,320 380,320" fill="none" stroke="#16a34a" stroke-width="2"/>
  <circle cx="365" cy="310" r="3" fill="#16a34a"/>

  <!-- U4B pin 6 -> U4C pin 9 -->
  <polyline points="430,310 452,310 452,362 468,362" fill="none" stroke="#16a34a" stroke-width="2"/>

  <!-- PHI2 (y=380) -> U4C pin 10 -->
  <line x1="214" y1="382" x2="468" y2="382" stroke="#16a34a" stroke-width="2.1"/>

  <!-- U4C pin 8 -> SRAM /WE (y=394) -->
  <polyline points="518,372 582,372 582,394 646,394" fill="none" stroke="#15803d" stroke-width="2.4"/>
</svg>''',
    "docs/pinouts/steg12-klocka-reset.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 450" role="img" aria-label="Steg 12 fristående 1 MHz kristallklocka med 74HC393 och RC-resetkrets">
  <rect width="940" height="450" rx="10" fill="#ffffff"/>
  <text x="28" y="34" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 12 — Fristående 1 MHz-klocka (16 MHz ÷ 16) och Power-On Reset (RC-krets)</text>
  <text x="28" y="53" fill="#64748b" font-family="sans-serif" font-size="11.5">Arduinon kopplas bort helt! Två små kretsar ger datorn eget hjärtslag och automatisk startpuls.</text>

  <!-- PANEL A (VÄNSTER): KLOCKKEDJAN 16 MHz -> 1 MHz -->
  <rect x="26" y="74" width="510" height="346" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="46" y="102" fill="#0f172a" font-family="sans-serif" font-size="13" font-weight="700">A. Klockkedja: 16 MHz kristalloscillator → 74HC393 → 1 MHz PHI2</text>

  <!-- 16 MHz Oscillator DIL-14 -->
  <rect x="48" y="142" width="166" height="176" rx="7" fill="#ffffff" stroke="#334155" stroke-width="2"/>
  <rect x="49" y="143" width="164" height="28" rx="6" fill="#e2e8f0"/>
  <text x="131" y="162" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="11.5" font-weight="700">16 MHz Oscillator</text>
  <text x="131" y="186" text-anchor="middle" fill="#64748b" font-family="monospace" font-size="10">DIL-14 (helkapsel)</text>
  <text x="62" y="214" fill="#dc2626" font-family="monospace" font-size="10.5" font-weight="700">Pin 14: VCC (+5V)</text>
  <text x="62" y="236" fill="#334155" font-family="monospace" font-size="10.5">Pin 7:  GND</text>
  <text x="62" y="258" fill="#64748b" font-family="monospace" font-size="10">Pin 1:  NC (öppen)</text>
  <text x="202" y="294" text-anchor="end" fill="#15803d" font-family="monospace" font-size="11" font-weight="700">Pin 8: OUT</text>

  <!-- 74HC393 Delare -->
  <rect x="272" y="142" width="238" height="222" rx="7" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
  <rect x="273" y="143" width="236" height="28" rx="6" fill="#fef3c7"/>
  <text x="391" y="162" text-anchor="middle" fill="#78350f" font-family="monospace" font-size="11.5" font-weight="700">74HC393 (4-bit räknare)</text>
  <text x="286" y="196" fill="#dc2626" font-family="monospace" font-size="10">Pin 14 = +5V (+100nF) · Pin 7 = GND</text>
  <text x="286" y="220" fill="#334155" font-family="monospace" font-size="10.5" font-weight="600">Pin 2 (1MR) ──► GND (räknar alltid)</text>
  <text x="286" y="250" fill="#64748b" font-family="monospace" font-size="10">Pin 3 (1Q0): ÷2  = 8 MHz</text>
  <text x="286" y="268" fill="#64748b" font-family="monospace" font-size="10">Pin 4 (1Q1): ÷4  = 4 MHz</text>
  <text x="286" y="286" fill="#64748b" font-family="monospace" font-size="10">Pin 5 (1Q2): ÷8  = 2 MHz</text>
  <text x="286" y="294" fill="#0f172a" font-family="monospace" font-size="11" font-weight="700"></text>
  <text x="286" y="314" fill="#15803d" font-family="monospace" font-size="11" font-weight="700">Pin 1 (1CLK) ◄── 16 MHz in</text>
  <rect x="284" y="326" width="214" height="26" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="391" y="343" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="11" font-weight="700">Pin 6 (1Q3): ÷16 = 1,0 MHz UT</text>

  <!-- Klockledning Osc pin 8 -> 74HC393 pin 1 -->
  <polyline points="214,290 244,290 244,310 272,310" fill="none" stroke="#16a34a" stroke-width="2.3"/>
  <!-- 1 MHz ut till CPU & VIA -->
  <polyline points="391,352 391,394" fill="none" stroke="#16a34a" stroke-width="2.4"/>
  <text x="280" y="408" text-anchor="middle" fill="#15803d" font-family="monospace" font-size="11" font-weight="700">1,000 MHz PHI2 ──► CPU pin 37 &amp; VIA pin 25</text>

  <!-- PANEL B (HÖGER): POWER-ON RESET (RC-KRETS + KNAPP) -->
  <rect x="556" y="74" width="358" height="346" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="576" y="102" fill="#0f172a" font-family="sans-serif" font-size="13" font-weight="700">B. Power-On Reset (RC-krets + knapp)</text>

  <!-- +5V Matning -->
  <text x="650" y="138" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="12" font-weight="700">+5V</text>
  <line x1="638" y1="145" x2="662" y2="145" stroke="#dc2626" stroke-width="2.6"/>
  <line x1="650" y1="145" x2="650" y2="168" stroke="#dc2626" stroke-width="2"/>

  <!-- 10 kOhm Pull-up -->
  <rect x="642" y="168" width="16" height="44" rx="2" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
  <text x="632" y="188" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="700">10 kΩ</text>
  <text x="632" y="203" text-anchor="end" fill="#64748b" font-family="sans-serif" font-size="9.5">Pull-up</text>

  <!-- /RESET-nod (y=242) -->
  <line x1="650" y1="212" x2="650" y2="278" stroke="#16a34a" stroke-width="2.2"/>
  <circle cx="650" cy="242" r="4" fill="#16a34a"/>
  <line x1="650" y1="242" x2="800" y2="242" stroke="#16a34a" stroke-width="2.4"/>

  <!-- Målruta för /RESET -->
  <rect x="795" y="218" width="104" height="48" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
  <text x="847" y="238" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="11" font-weight="700">/RESET ut:</text>
  <text x="847" y="255" text-anchor="middle" fill="#14532d" font-family="monospace" font-size="9.8">CPU(40) VIA(34)</text>

  <!-- 10 uF Elektrolytkondensator till GND -->
  <line x1="636" y1="278" x2="664" y2="278" stroke="#334155" stroke-width="2.6"/>
  <line x1="636" y1="287" x2="664" y2="287" stroke="#334155" stroke-width="2.6"/>
  <text x="670" y="274" fill="#dc2626" font-family="monospace" font-size="11" font-weight="700">+</text>
  <text x="628" y="282" text-anchor="end" fill="#0f172a" font-family="monospace" font-size="10.5" font-weight="700">10 µF</text>
  <text x="628" y="296" text-anchor="end" fill="#64748b" font-family="sans-serif" font-size="9.5">Elektrolyt</text>
  <line x1="650" y1="287" x2="650" y2="336" stroke="#334155" stroke-width="2"/>

  <!-- Parallell Reset-tryckknapp vid x=742 -->
  <circle cx="742" cy="242" r="3.5" fill="#16a34a"/>
  <line x1="742" y1="242" x2="742" y2="272" stroke="#16a34a" stroke-width="2"/>
  <circle cx="742" cy="275" r="3" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
  <circle cx="742" cy="303" r="3" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
  <line x1="750" y1="272" x2="750" y2="306" stroke="#334155" stroke-width="2.2"/>
  <line x1="750" y1="289" x2="760" y2="289" stroke="#334155" stroke-width="2.2"/>
  <text x="767" y="293" fill="#0f172a" font-family="monospace" font-size="10" font-weight="700">RESET-knapp</text>
  <line x1="742" y1="306" x2="742" y2="336" stroke="#334155" stroke-width="2"/>

  <!-- Gemensam GND-skena -->
  <line x1="650" y1="336" x2="742" y2="336" stroke="#334155" stroke-width="2"/>
  <circle cx="696" cy="336" r="3" fill="#334155"/>
  <line x1="696" y1="336" x2="696" y2="352" stroke="#334155" stroke-width="2"/>
  <line x1="682" y1="352" x2="710" y2="352" stroke="#334155" stroke-width="2.4"/>
  <line x1="687" y1="358" x2="705" y2="358" stroke="#334155" stroke-width="2"/>
  <line x1="692" y1="364" x2="700" y2="364" stroke="#334155" stroke-width="1.8"/>
  <text x="696" y="382" text-anchor="middle" fill="#334155" font-family="monospace" font-size="10.5" font-weight="700">GND</text>
  <text x="735" y="406" text-anchor="middle" fill="#64748b" font-family="sans-serif" font-size="10">Håller /RESET LÅG i ~50 ms vid strömpåslag</text>
</svg>''',
    "docs/pinouts/steg13-irq-knappar.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 450" role="img" aria-label="Steg 13 tryckknappar på W65C22 VIA CA1 och PA7 med hårdvaruavbrott /IRQ till W65C02S">
  <rect width="940" height="450" rx="10" fill="#ffffff"/>
  <text x="28" y="34" fill="#0f172a" font-family="sans-serif" font-size="15.5" font-weight="700">Steg 13 — Knappar och Hårdvaruavbrott (/IRQ) på den fristående 1 MHz-datorn</text>
  <text x="28" y="53" fill="#64748b" font-family="sans-serif" font-size="11.5">Knapp 1 triggar VIA CA1 på fallande flank → VIA drar /IRQ LÅG → CPU kör irq_handler ($FFFE) och återvänder med RTI!</text>

  <!-- VÄNSTER: TVÅ TRYCKKNAPPAR MED 10 kOhm PULL-UP -->
  <rect x="28" y="82" width="260" height="330" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8"/>
  <text x="158" y="108" text-anchor="middle" fill="#0f172a" font-family="sans-serif" font-size="12.5" font-weight="700">Fysiska knappar + 2× 10 kΩ</text>

  <!-- Knapp 1 (CA1) -->
  <text x="90" y="138" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10.5" font-weight="700">+5V</text>
  <line x1="90" y1="143" x2="90" y2="156" stroke="#dc2626" stroke-width="1.8"/>
  <rect x="84" y="156" width="12" height="30" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <text x="77" y="175" text-anchor="end" fill="#334155" font-family="monospace" font-size="9.5" font-weight="600">10kΩ</text>
  <line x1="90" y1="186" x2="90" y2="216" stroke="#e11d48" stroke-width="2"/>
  <circle cx="90" cy="200" r="3.5" fill="#e11d48"/>
  <!-- Knapp 1 till GND -->
  <rect x="60" y="216" width="60" height="24" rx="5" fill="#ffe4e6" stroke="#e11d48" stroke-width="1.6"/>
  <text x="90" y="232" text-anchor="middle" fill="#9f1239" font-family="monospace" font-size="10" font-weight="700">KNAPP 1</text>
  <text x="164" y="232" fill="#64748b" font-family="sans-serif" font-size="10">Öka räknare (IRQ)</text>
  <line x1="90" y1="240" x2="90" y2="255" stroke="#334155" stroke-width="1.8"/>
  <text x="90" y="268" text-anchor="middle" fill="#334155" font-family="monospace" font-size="9.5" font-weight="700">GND</text>

  <!-- Knapp 2 (PA7) -->
  <text x="90" y="295" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10.5" font-weight="700">+5V</text>
  <line x1="90" y1="300" x2="90" y2="313" stroke="#dc2626" stroke-width="1.8"/>
  <rect x="84" y="313" width="12" height="30" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <text x="77" y="332" text-anchor="end" fill="#334155" font-family="monospace" font-size="9.5" font-weight="600">10kΩ</text>
  <line x1="90" y1="343" x2="90" y2="365" stroke="#0284c7" stroke-width="2"/>
  <circle cx="90" cy="354" r="3.5" fill="#0284c7"/>
  <rect x="60" y="365" width="60" height="24" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>
  <text x="90" y="381" text-anchor="middle" fill="#075985" font-family="monospace" font-size="10" font-weight="700">KNAPP 2</text>
  <text x="164" y="381" fill="#64748b" font-family="sans-serif" font-size="10">Nollställ (Polling)</text>
  <line x1="90" y1="389" x2="90" y2="400" stroke="#334155" stroke-width="1.8"/>
  <text x="90" y="409" text-anchor="middle" fill="#334155" font-family="monospace" font-size="9.5" font-weight="700">GND</text>

  <!-- MITTEN: W65C22S VIA ($8000) -->
  <rect x="348" y="82" width="246" height="330" rx="8" fill="#fefce8" stroke="#ca8a04" stroke-width="2.2"/>
  <rect x="349" y="83" width="244" height="32" rx="7" fill="#fef9c3"/>
  <text x="471" y="104" text-anchor="middle" fill="#713f12" font-family="monospace" font-size="12.5" font-weight="700">W65C22S VIA ($8000)</text>

  <!-- Ledningar från Knapp 1 & 2 till VIA -->
  <line x1="90" y1="200" x2="348" y2="200" stroke="#e11d48" stroke-width="2.2"/>
  <text x="360" y="204" fill="#9f1239" font-family="monospace" font-size="11" font-weight="700">CA1 (pin 40) — Avbrott</text>

  <line x1="90" y1="354" x2="348" y2="354" stroke="#0284c7" stroke-width="2.2"/>
  <text x="360" y="358" fill="#075985" font-family="monospace" font-size="11" font-weight="700">PA7 (pin 9)  — Ingång</text>

  <!-- VIA Intern konfiguration -->
  <rect x="364" y="232" width="214" height="92" rx="6" fill="#ffffff" stroke="#eab308" stroke-width="1.4"/>
  <text x="376" y="254" fill="#334155" font-family="monospace" font-size="10" font-weight="700">DDRA ($8003) = $7F (PA7=in)</text>
  <text x="376" y="274" fill="#334155" font-family="monospace" font-size="10">PCR  ($800C) = $00 (↓ flank)</text>
  <text x="376" y="294" fill="#9f1239" font-family="monospace" font-size="10" font-weight="700">IER  ($800E) = $82 (CA1 på)</text>
  <text x="376" y="314" fill="#64748b" font-family="monospace" font-size="9.5">IFR  ($800D) = kvittera $02</text>

  <!-- VIA /IRQ ut på högersidan (y=165) -->
  <text x="582" y="169" text-anchor="end" fill="#e11d48" font-family="monospace" font-size="11.5" font-weight="700">/IRQ (pin 21)</text>

  <!-- HÖGER: W65C02S CPU -->
  <rect x="692" y="82" width="220" height="330" rx="8" fill="#f8fafc" stroke="#334155" stroke-width="2.2"/>
  <rect x="693" y="83" width="218" height="32" rx="7" fill="#e2e8f0"/>
  <text x="802" y="104" text-anchor="middle" fill="#0f172a" font-family="monospace" font-size="12.5" font-weight="700">W65C02S CPU</text>

  <!-- /IRQ-ledning mellan VIA pin 21 och CPU pin 4 + OBLIGATORISKT 10 kOhm pull-up till +5V! -->
  <line x1="594" y1="165" x2="692" y2="165" stroke="#e11d48" stroke-width="2.6"/>
  <circle cx="643" cy="165" r="3.8" fill="#e11d48"/>
  <line x1="643" y1="165" x2="643" y2="136" stroke="#e11d48" stroke-width="1.8"/>
  <rect x="637" y="106" width="12" height="30" rx="1.5" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <line x1="643" y1="92" x2="643" y2="106" stroke="#dc2626" stroke-width="1.8"/>
  <text x="643" y="87" text-anchor="middle" fill="#dc2626" font-family="monospace" font-size="10" font-weight="700">+5V (R2 10kΩ kvar!)</text>

  <text x="704" y="169" fill="#e11d48" font-family="monospace" font-size="11.5" font-weight="700">/IRQ (pin 4)</text>

  <!-- CPU Avbrottsflöde -->
  <rect x="708" y="205" width="188" height="178" rx="6" fill="#fff1f2" stroke="#fda4af" stroke-width="1.5"/>
  <text x="802" y="227" text-anchor="middle" fill="#9f1239" font-family="monospace" font-size="10.5" font-weight="700">När /IRQ går LÅG:</text>
  <text x="718" y="250" fill="#334155" font-family="monospace" font-size="9.8">1. Sparar PC + SR på stack</text>
  <text x="718" y="270" fill="#334155" font-family="monospace" font-size="9.8">2. Läser vektor $FFFE/$FFFF</text>
  <text x="718" y="290" fill="#9f1239" font-family="monospace" font-size="9.8" font-weight="700">3. Hoppar till irq_handler:</text>
  <text x="726" y="310" fill="#475569" font-family="monospace" font-size="9.5">PHA          ; skydda A</text>
  <text x="726" y="326" fill="#475569" font-family="monospace" font-size="9.5">INC $00      ; öka räknare</text>
  <text x="726" y="342" fill="#475569" font-family="monospace" font-size="9.5">LDA #$02     ; rensa CA1</text>
  <text x="726" y="358" fill="#475569" font-family="monospace" font-size="9.5">STA $800D    ; i VIA_IFR</text>
  <text x="726" y="374" fill="#9f1239" font-family="monospace" font-size="9.5" font-weight="700">PLA · RTI    ; tillbaka!</text>
</svg>'''
}


def export_png_if_available(svg_path: Path) -> bool:
    """Konverterar en .svg till högupplöst .png om ett renderarverktyg finns."""
    png_path = svg_path.with_suffix(".png")
    if shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", "-z", "2", str(svg_path), "-o", str(png_path)], check=True)
        return True
    if shutil.which("inkscape"):
        subprocess.run(["inkscape", str(svg_path), "--export-type=png", f"--export-filename={png_path}", "-d", "192"], check=True)
        return True
    try:
        import cairosvg  # type: ignore
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_path), scale=2.0)
        return True
    except Exception:
        return False


def update_markdown_links(docs_dir: Path) -> None:
    """Byter ut schematics/steg-*.png mot schematics/steg-*.svg i docs/step*.md."""
    pattern = re.compile(r"(schematics/steg-[0-9-]+)\.png")
    for md_file in sorted(docs_dir.glob("step*.md")):
        original = md_file.read_text(encoding="utf-8")
        updated, count = pattern.subn(r"\1.svg", original)
        if count > 0:
            md_file.write_text(updated, encoding="utf-8")
            print(f"[MD]  Uppdaterade {count} bildlänk(ar) i {md_file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generera alla kopplingsscheman och SVG-diagram (Steg 1-13).")
    parser.add_argument("--only", choices=["all", "schematics", "pinouts"], default="all", help="Välj delmängd att skriva ut")
    parser.add_argument("--update-md", action="store_true", help="Uppdatera docs/step*.md från schematics/*.png till *.svg")
    parser.add_argument("--png", action="store_true", help="Exportera även PNG-filer bredvid SVG-filerna")
    args = parser.parse_args()

    written = 0
    for rel_path, content in SVGS.items():
        if args.only == "schematics" and not rel_path.startswith("docs/schematics/"):
            continue
        if args.only == "pinouts" and not rel_path.startswith("docs/pinouts/"):
            continue

        # Validera att SVG-koden är 100 % välformad XML innan skrivning
        ET.fromstring(content)

        target = Path(rel_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content.strip() + "\n", encoding="utf-8")
        written += 1
        extra = ""
        if args.png:
            ok = export_png_if_available(target)
            extra = " (+ .png)" if ok else " (ingen PNG-renderare hittades)"
        print(f"[OK]  Skrev {target} ({target.stat().st_size} bytes){extra}")

    print(f"\nKlart! Genererade och XML-validerade {written} SVG-filer.")

    if args.update_md:
        update_markdown_links(Path("docs"))


if __name__ == "__main__":
    main()
