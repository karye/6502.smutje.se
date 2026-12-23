# W65C02 8-bitarsdator med Arduino Mega-emulering

En hembyggd 8-bitarsdator med **W65C02S** CPU och **Arduino Mega 2560** som minnesemulator och klockgenerator. Projektet byggs stegvis — från en blinkande LED till en fullt fungerande dator med I/O-expansion (W65C22 VIA) och LCD-display styrd direkt av 6502-processorn.

---

## Webbplatsen (Material for MkDocs)

Sajten (6502.smutje.se) byggs från markdown-filerna i `docs/` med **Material for MkDocs**. `docs/` är källan — du redigerar bara markdown, aldrig `site/`.

### Bygga

```bash
cd /var/www/6502.smutje.se
.venv/bin/mkdocs build      # bygger site/ — Apache servear site/ direkt
.venv/bin/mkdocs serve      # lokal förhandsvisning på http://localhost:8000
```

### Arbetsflöde

1. Redigera `docs/*.md` (text, tabeller, bildreferenser)
2. Kör generatorerna när simulatorn ska uppdateras:
   - `python3 scripts/build_simulator_code.py` — läser `Mega_2560_6502/` och skriver `code-data.js` (rå kod) samt `code-html.js` (Pygments-färgad kod till kodfliken)
   - `python3 scripts/build_simulator_steps.py` — läser `docs/step*.md` och skriver `steps-data.js`
3. Kör `mkdocs build`
4. Sajten är omedelbart uppdaterad — inget mer behövs

### Simulatorns stegbeskrivning och kodfärgning

Simulatorns flik **Stegbeskrivning** visar samma text som stegsidorna, genererad från `docs/step*.md` av `scripts/build_simulator_steps.py`. Kodblock i panelen färgas med Pygments via `pymdownx.highlight`. Kodfliken får sin färgning från `code-html.js`, som laddas lazy första gången fliken öppnas; kopiering använder fortfarande rå text ur `code-data.js`. Redigera aldrig de genererade filerna i `docs/assets/simulator/` för hand — ändra källorna och kör skripten. Vilka avsnitt som visas i panelen styrs av `INCLUDED_SECTIONS` i `build_simulator_steps.py`.

### Simulatorns data och kontroll

Simulatorns geometri och kablar är på väg att flyttas till JSON-filer i `data/simulator/` (se `data/simulator/README.md`). `scripts/simulator-check.js` genererar SVG per steg i en Node-sandbox och jämför mot incheckade snapshots-hashar och en layoutbaslinje:

```bash
node scripts/simulator-check.js --verify
```

### Regler att hålla

- **Blankrader kring tabeller** — en tabell måste ha tomrad före och efter. Utan tomrad efter tabellen slukar tabellen nästa rubrik som tabellrad.
- **Kodrutorna är live** — kod visas via snippets (`--8<--`) direkt från `Mega_2560_6502/src/*.inc`, `asm/*.asm` och `scripts/*.py`. Ändra källfilen → kör generatorerna och `mkdocs build` → nya koden syns både på stegsidan och i simulatorns kodflik, utan att röra md.
- **`site/` rörs aldrig** — genereras vid varje bygge och skrivs över.
- **`legacy/`** — arkiv av den gamla handskrivna HTML-sajten (stepX.html, style.css).
- Nya sidor läggs till i `nav:` i `mkdocs.yml`.

### Installation på ny maskin

```bash
python3 -m venv .venv
.venv/bin/pip install mkdocs-material mdx-truly-sane-lists mkdocs-glightbox
```

---

## Komponenter (alla steg)

| Antal | Komponent |
|-------|-----------|
| 1 | W65C02S (DIP-40) |
| 1 | Arduino Mega 2560 (startmotor, steg 1–11) |
| 0–1 | Arduino Mega 2560 (extra, valfritt — EEPROM-programmerare i steg 10–13) |
| 1 | W65C22S VIA (DIP-40) — steg 7–13 |
| 1 | 74HC00 (quad NAND) — steg 7–13 (en enda krets, tre grindar används i steg 11) |
| 1 | 62256 SRAM (DIP-28, 32 KB) — steg 9–13 |
| 1 | AT28C256 EEPROM (DIP-28, 32 KB) — steg 10–13 |
| 1 | LCD 16×2 eller 20×4 (parallell, t.ex. QC1602A) — steg 5–13 |
| 1 | 16 MHz kristalloscillator (DIL-14, 5 V) — steg 12–13 |
| 1 | 74HC393 (dubbel 4-bitars ripple-räknare) — steg 12–13 |
| 1 | Röd lysdiod (klockindikering) |
| 8 | 100 Ω motstånd (databuss-skydd) |
| 2 | 220 Ω motstånd (LED-strömbegränsning + LCD-bakgrundsbelysning) |
| 8 | 10 kΩ motstånd (5 CPU pull-ups: RDY, IRQB, NMIB, SOB, BE + 1 reset + 2 VIA-knappar i steg 13) |
| 1 | 10 kΩ trimpotentiometer (LCD-kontrast) |
| 6 | 100 nF keramiska kondensatorer (avkoppling, cirka en per IC + marginal) |
| 2 | 10 µF elektrolytiska kondensatorer (strömstabilisering + reset-RC) |
| 3 | Taktila tryckknappar (klocksteg, instruktionssteg, reset) |
| 1 sats | Solid kopplingstråd 22 AWG i minst 5 färger + dupont-kablar |
| 3–4 | Kopplingsdäck 830 hål (t.ex. BB830) |
| 1 | 9–12 V DC-nätadapter med centerpositiv 2,1 mm barrelplugg till Arduino Mega |
| 1 | 5 V reglerad matning för fristående drift i steg 12–13 |

---

## W65C02S — pinout  

![W65C02S pinout](docs/assets/w65c02s-pinout.png)

| Pin | Namn | I/O | Beskrivning |
|-----|------|-----|-------------|
| 1 | VPB | Ut | Vector Pull — utgång, ansluts ej |
| 2 | RDY | In | Ready — HÖG = CPU kör, LÅG = paus |
| 3 | PHI1O | Ut | Phase 1 Out — klocka ut, ansluts ej |
| 4 | IRQB | In | Interrupt Request (aktiv LÅG) |
| 5 | MLB | Ut | Memory Lock — utgång, ansluts ej |
| 6 | NMIB | In | Non-Maskable Interrupt (aktiv LÅG) |
| 7 | SYNC | Ut | Opcode fetch — HÖG vid instruktionshämtning |
| 8 | VDD | — | Strömmatning +5V |
| 9 | A0 | Ut | Adressbuss bit 0 |
| 10 | A1 | Ut | Adressbuss bit 1 |
| 11 | A2 | Ut | Adressbuss bit 2 |
| 12 | A3 | Ut | Adressbuss bit 3 |
| 13 | A4 | Ut | Adressbuss bit 4 |
| 14 | A5 | Ut | Adressbuss bit 5 |
| 15 | A6 | Ut | Adressbuss bit 6 |
| 16 | A7 | Ut | Adressbuss bit 7 |
| 17 | A8 | Ut | Adressbuss bit 8 |
| 18 | A9 | Ut | Adressbuss bit 9 |
| 19 | A10 | Ut | Adressbuss bit 10 |
| 20 | A11 | Ut | Adressbuss bit 11 |
| 21 | VSS | — | Systemjord GND |
| 22 | A12 | Ut | Adressbuss bit 12 |
| 23 | A13 | Ut | Adressbuss bit 13 |
| 24 | A14 | Ut | Adressbuss bit 14 |
| 25 | A15 | Ut | Adressbuss bit 15 |
| 26 | D7 | I/O | Databuss bit 7 (MSB) |
| 27 | D6 | I/O | Databuss bit 6 |
| 28 | D5 | I/O | Databuss bit 5 |
| 29 | D4 | I/O | Databuss bit 4 |
| 30 | D3 | I/O | Databuss bit 3 |
| 31 | D2 | I/O | Databuss bit 2 |
| 32 | D1 | I/O | Databuss bit 1 |
| 33 | D0 | I/O | Databuss bit 0 (LSB) |
| 34 | RWB | Ut | Read/Write — HÖG = läs, LÅG = skriv |
| 35 | NC | — | Ej ansluten |
| 36 | BE | In | Bus Enable — HÖG = bussar aktiva, LÅG = tri-state |
| 37 | PHI2 | In | Phase 2 In — klockingång |
| 38 | SOB | In | Set Overflow (aktiv LÅG) |
| 39 | PHI2O | Ut | Phase 2 Out — klocka ut, ansluts ej |
| 40 | RESB | In | Reset (aktiv LÅG) |

---

## W65C22 VIA — pinout

![W65C22 VIA pinout](docs/assets/w65c22s-pinout.png)

## 74HC00 — pinout

![74HC00 pinout](docs/assets/74hc00-pinout.png)

---

## CPU-kopplingar (gäller alla steg)

| CPU-pin | Signal | Arduino | Not |
|---------|--------|---------|-----|
| 8 | VDD | 5V | Strömmatning |
| 21 | VSS | GND | Systemjord |
| 37 | PHI2 | D2 | Klocka (500 Hz) |
| 34 | R/W | D3 | Read/Write |
| 40 | /RESET | D4 | Reset |
| 2 | RDY | 5V via 10kΩ | Pull-up |
| 4 | /IRQ | 5V via 10kΩ | Pull-up |
| 6 | /NMI | 5V via 10kΩ | Pull-up |
| 36 | BE | +5V via 10kΩ | Bus Enable — HÖG = bussar aktiva |
| 38 | /SO | 5V via 10kΩ | Pull-up |

### Adressbuss (1:1)
| CPU | Arduino | Register |
|-----|---------|----------|
| A0–A7 (pin 9–16) | A0–A7 | `PORTF` |
| A8–A15 (pin 17–20,22–25) | A8–A15 | `PORTK` |

### Databuss
| CPU | Arduino | Register |
|-----|---------|----------|
| D0–D7 (pin 26–33) | D22–D29 | `PORTA` |

### Knappar & SYNC
| Signal | Arduino |
|--------|---------|
| SYNC (CPU pin 7) | D13 |
| BTN1 (klocksteg) | D11 → GND |
| BTN2 (instr.steg) | D12 → GND |

---

## Adressrymd

```
$FFFF ┌──────────────┐
      │  EEPROM ROM   │  $C000–$FFFF (steg 11: program + vektorer)
$C000 ├──────────────┤
$BFFF │  W65C22 VIA   │  $8000–$BFFF (I/O-fönster, 16 KB)
$8000 ├──────────────┤
      │              │
$7FFF ├──────────────┤
      │  62256 SRAM   │  $0000–$7FFF (steg 11: 32 KB, hela chippet)
$0000 └──────────────┘
```

Steg 7–10 använde VIA på $4000 (register speglas i $4000–$7FFF). Steg 9–10 använde SRAM på $0000–$3FFF; steg 7–8 hade Arduino-emulerat RAM (1 KB). Från och med steg 11: SRAM täcker hela 32 KB, VIA sitter i ett I/O-fönster på $8000 och EEPROM på $C000. I steg 11 synkroniseras dessutom SRAM:ns /WE med PHI2 via U4B + U4C i 74HC00 (LÅG endast när R/W=LÅG och PHI2=HÖG), så minnet blir stabilt inför 1 MHz i steg 12.

---

## Stegöversikt

| Steg | Innehåll | Ny hårdvara |
|------|----------|-------------|
| 1 | CPU + ström + klocka + LED | CPU, LED, 100nF, 10µF |
| 2 | Adressbuss + reset | 16 kopplingstrådar |
| 3 | Databuss + minnesemulering | 8×100Ω |
| 4 | Knappar + stegning | 2 knappar |
| 5 | LCD via Arduino (parallell 4-bit) | LCD, 10kΩ pot, 220Ω |
| 6 | Eget 6502-program (räknare) | — (samma hårdvara) |
| 7 | W65C22 VIA + 74HC00, LCD via VIA | VIA, 74HC00 |
| 8 | Assembler-bygge med ca65 | — (samma hårdvara) |
| 9 | Riktigt RAM (62256 SRAM) | 62256 SRAM |
| 10 | EEPROM som ROM (AT28C256) | AT28C256 EEPROM, valfritt 2:a Arduino (programmerare) |
| 11 | Städad adressrymd | — (omkoppling, ingen ny krets) |
| 12 | Fristående klocka | 16 MHz-oscillator, 74HC393 |
| 13 | Knappar och avbrott (`/IRQ`) | Återanvänder 2 knappar + 2 × 10 kΩ pull-up |

---

## Steg 5–6: LCD-koppling (parallell 4-bit, Arduino direkt)

| LCD-pin | Arduino | Funktion |
|---------|---------|----------|
| VSS (1) | GND | Jord |
| VDD (2) | 5V | Ström |
| VO (3) | Potentiometer | Kontrast |
| RS (4) | D5 | Register Select |
| R/W (5) | GND | Write-only |
| E (6) | D6 | Enable |
| DB4 (11) | D10 | Data (omvänd ordning) |
| DB5 (12) | D9 | |
| DB6 (13) | D8 | |
| DB7 (14) | D7 | |
| A (15) | 5V via 220Ω | Bakgrundsbelysning |
| K (16) | GND | |

## PlatformIO — växla mellan steg

Steg 1–11 finns som separata `.inc`-filer i `src/`. `main.cpp` är en dispatcher som inkluderar rätt fil baserat på `-DSTEPx`. Steg 12 är helt fristående — ingen Arduino-kod, programmet bränns i EEPROM:en.

### I VS Code
Välj aktiv miljö i PlatformIO-fliken: `env:step1` … `env:step11`, klicka sedan Upload.

### Kommandorad
```bash
pio run -e step11 -t upload -t monitor  # steg 11 (städad adressrymd)
pio run -e step10 -t upload -t monitor  # steg 10 (EEPROM som ROM)
pio run -e step8 -t upload -t monitor   # steg 8 (assembler-bygge)
pio run -e step7 -t upload -t monitor   # steg 7 (VIA + LCD)
pio run -e step6 -t upload -t monitor   # steg 6 (räknarprogram)
pio run -t upload -t monitor            # default = steg 9
```

### Filstruktur
```
src/
├── main.cpp        # dispatcher (#ifdef)
├── step1.inc       # klocka + lysdiod
├── step2.inc       # adressbuss + reset
├── step3.inc       # databuss + NOP
├── step4.inc       # knappar
├── step5.inc       # LCD via Arduino
├── step6.inc       # räknarprogram
├── step7.inc       # VIA + LCD
├── step8.inc       # Assembler-bygge (ca65)
├── step9.inc       # 62256 SRAM
├── step10.inc      # EEPROM som ROM
├── step11.inc      # städad adressrymd
├── program_hello.h # genereras av build_asm.py (ca65 → ld65 → bin2h)
└── program_fib.h   # genereras av build_asm.py

asm/
├── program.cfg            # ld65-länkskript, PROGMEM-bild (steg 8–9)
├── program_step10.cfg     # ld65-länkskript, 32 KB EEPROM-bild (steg 10)
├── program_hello.asm      # LCD-hello, $8000
├── program_fib.asm        # Fibonacci-program
├── step11/
│   ├── program_step11.asm # LCD-hello med VIA på $8000, kod på $C000
│   └── program_step11.cfg # 32 KB EEPROM-bild, undre halvan $FF
└── standalone/
    ├── program_standalone.asm # fristående LCD-hello med delay, $C000
    └── program_standalone.cfg # 32 KB EEPROM-bild, undre halvan $FF

scripts/
├── build_asm.py    # pre-build-hook: ca65 + ld65 + bin2h samt 32 KB EEPROM-bilder
├── bin2h.py        # .bin → C-header
└── upload_eeprom.py # skicka .bin, hoppar över 0xFF-sidor och verifierar byte för byte (steg 10–12)

EEPROM_programmer/
└── EEPROM_programmer.ino  # separat Arduino (steg 10, Arduino IDE)
```

## Steg 7: LCD via VIA (8-bit parallell)

CPU:n ($8000-programmet i steg 8–10, $C000-programmet i steg 11–12) styr LCD:n genom att skriva till VIA:ns register ($4000–$4003 i steg 7–10, $8000–$8003 från steg 11).
Arduinon är endast minnesemulator + klocka — all LCD-logik körs på 6502.

### VIA → LCD

| VIA-pin | Signal | LCD-pin | Funktion |
|---------|--------|---------|----------|
| 2 | PA0 | 4 (RS) | Register Select |
| 4 | PA2 | 6 (E) | Enable |
| 10–17 | PB0–PB7 | 7–14 (DB0–DB7) | 8-bitars data |

### 74HC00 adressavkodning → VIA $4000–$400F

| 74HC00 | Ansluts till | Funktion |
|--------|-------------|----------|
| 1, 2 (U4A in) | CPU A15 | Inverterare (NOT A15) |
| 3 (U4A ut) | U4B pin 4 | NOT A15 → NAND-ingång |
| 5 (U4B in) | CPU A14 | (NOT A15) NAND A14 |
| 6 (U4B ut) | VIA pin 23 (CS2B) | LÅG vid $4000–$7FFF → VIA aktiv |
| 14 (VCC) | +5V | Strömmatning |
| 7 (GND) | GND | Systemjord |

### 6502-programflöde (steg 7)

1. **Sätt VIA-portar:** `LDA #$FF` → `STA $4002` (DDRB) → `STA $4003` (DDRA)
2. **LCD-init (8-bit):** $30 × 3 → $38 (function set) → $0C (display ON) → $01 (clear) → $06 (entry mode)
3. **Skriv text:** Flytta cursor via kommando ($80, $C0 för rad 1–2), skriv tecken via PORTB + pulsa E på PORTA
4. **Clear + loop:** $01 (clear display) → JMP tillbaka till start

### Felsökning steg 7

| Symptom | Trolig orsak |
|---------|-------------|
| CPU startar ej (RWB=L, adress=0) | BE ej kopplad till +5V, eller RESB når ej CPU |
| CPU läser $FFFC/$FFFD men hoppar till $0000 | Databuss-timing: `DDRA=0x00` måste ske EFTER `PHI2=LOW` |
| VIA-skrivningar i logg men LCD visar inget | Kontrollera VIA→LCD-kablar, särskilt DB0–DB7 (8 st) |
| E/RS växlar men LCD blank | Vrid kontrast-potentiometer, kolla bakgrundsbelysning (A/K) |
| Text skrivs om på flera rader | JMP pekar tillbaka till hello-start istället för halt-loop |

---

## Steg 10–12: EEPROM-bilder och bränning

| Fil | Innehåll | Storlek |
|-----|----------|---------|
| `asm/program_hello.bin` | PROGMEM-bild för Arduino (steg 8–9) | 2 054 bytes |
| `asm/program_fib.bin` | PROGMEM-bild för Arduino (steg 9) | 2 054 bytes |
| `asm/program_step10.bin` | EEPROM-bild, kod på `$8000`, vektorer på `$FFFA`, fyllnad `$EA` | 32 768 bytes |
| `asm/step11/program_step11.bin` | EEPROM-bild, undre halvan `$FF`, kod på `$C000`, vektorer på `$FFFA` | 32 768 bytes |
| `asm/standalone/program_standalone.bin` | EEPROM-bild för steg 12, samma layout som steg 11 | 32 768 bytes |

`upload_eeprom.py` skickar sidindex (0–127), hoppar som standard över helt `0xFF`-fyllda sidor (`--full` tvingar överskrivning), verifierar varje sida byte för byte via `R`-kommandot och rapporterar exakt adress vid avvikelse.

## Steg 11: SRAM /WE-avkodning

I steg 11 används tre av grindarna i den enda 74HC00:n. U4A avkodar EEPROM `/CE` (`NAND(A15, A14)`), medan U4B och U4C synkroniserar SRAM:ns `/WE` med `PHI2`:

| 74HC00 | Koppling | Funktion |
|--------|----------|----------|
| U4A (pin 1, 2 → 3) | `A15`, `A14` → EEPROM `/CE` (pin 20) | LÅG vid `$C000`–`$FFFF` |
| U4B (pin 4, 5 → 6) | `R/W` på båda ingångarna | Inverterare: ut = NOT(`R/W`) |
| U4C (pin 9, 10 → 8) | U4B pin 6 + `PHI2` → SRAM `/WE` (pin 27) | LÅG endast när `R/W`=LÅG och `PHI2`=HÖG |

Resultatet: SRAM `/WE` går bara LÅG när klockan är HÖG och CPU:n skriver, vilket ger 100 % stabila skrivningar inför 1 MHz-hoppet i steg 12. Inga nya komponenter behövs.

---

## Varningar

- **100Ω seriemotstånd på databussen är obligatoriska** — utan dem kan en busskollision förstöra CPU och Arduino.
- **BE (pin 36) måste vara HÖG (+5V)** — LÅG tri-statar bussarna.
- **Använd 12–18V DC-adapter** till Arduino för stabil 5V-matning.
- **Kopplingsbrädor kan ha dolda kortslutningar** — flytta kretsen vid misstänkt fel.
