#!/usr/bin/env python3
"""fix_pinout_svgs.py — Skriver över alla 4 nya SVG-illustrationer i docs/pinouts/
med kollisionsfria, pixelkontrollerade versioner.

Kör från repots rot:
    python3 scripts/fix_pinout_svgs.py
"""

from pathlib import Path
import xml.etree.ElementTree as ET

OUT_DIR = Path("docs/pinouts")

SVGS = {
    "breadboard-layout.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 565" role="img" aria-label="Kvarterskarta över tre sammankopplade 830-håls kopplingsdäck och Arduino Mega 2560">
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
    "steg11-adressavkodning.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 520" role="img" aria-label="Steg 11 adressavkodning och klocksynkroniserad SRAM-skrivning med en enda 74HC00">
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
    "steg12-klocka-reset.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 450" role="img" aria-label="Steg 12 fristående 1 MHz kristallklocka med 74HC393 och RC-resetkrets">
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
    "steg13-irq-knappar.svg": r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 450" role="img" aria-label="Steg 13 tryckknappar på W65C22 VIA CA1 och PA7 med hårdvaruavbrott /IRQ till W65C02S">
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

def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for filename, content in SVGS.items():
        # Validera XML-syntax innan vi skriver
        ET.fromstring(content)
        target = OUT_DIR / filename
        target.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"[OK] Skrev {target} ({target.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
