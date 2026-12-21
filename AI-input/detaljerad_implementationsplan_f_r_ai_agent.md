# Implementationsplan för AI-agent: Pedagogik, UX & Nybörjarstöd — `6502.smutje.se`

## Roll, syfte och förutsättningar

Du är en autonom utvecklingsagent med uppgift att implementera samtliga pedagogiska förbättringar, nybörjarhjälpmedel, saknade SVG-diagram och det nya avslutande avbrottssteget (Steg 13) i `6502.smutje.se`.

**Förutsättning:** Om buggfixarna i `AGENT_BUGFIX_PLAN.md` ännu inte är genomförda ska `AGENT_BUGFIX_PLAN.md` köras **först**, så att länkskript, `--8<--`-inkluderingsvägar och `EEPROM_programmer` redan är korrigerade.

Arbeta **fas för fas i ordning (Fas 1 till Fas 9)** och verifiera varje fas innan du går vidare.

---

## Grundregler och arkitekturbegränsningar (OBLIGATORISKT)

1. **Rör ALDRIG `legacy/` eller `KiCad/`:** Dessa mappar är historiska arkiv och får inte ändras eller raderas.
2. **Rör ALDRIG `site/`:** Genereras automatiskt av `mkdocs build`.
3. **Kod inkluderas alltid live via PyMdown Snippets (`--8<--`):** Skriv aldrig in hel C++-, Python- eller 6502-assemblerkod direkt i `docs/*.md` för huvudprogrammen. Lägg koden under `Mega_2560_6502/` och inkludera med `--8<-- "Mega_2560_6502/..."`.
4. **Strikt MkDocs-formatering:**
   * Varje Markdown-tabell måste ha en **tomrad före** och en **tomrad efter**.
   * Varje admonition / utfällbart block (`!!! tip`, `!!! warning`, `??? note`, `??? tip`) måste ha en **tomrad** mellan rubrikraden och det 4-mellanslagsindenterade innehållet.
   * Klickbara checklistor ska skrivas med `- [ ] ` (med tomrad före listan) så att `pymdownx.tasklist` (`clickable_checkbox: true` i `mkdocs.yml`) renderar interaktiva kryssrutor.
5. **Berättarröst och språk:**
   * Skriv på naturlig, engagerande svenska.
   * Använd konsekvent *"jag"*-form i berättande brödtext (*"Nu kopplar jag in..."*, *"Här ser jag..."*) och direkt tilltal (*"du"*) i tipsrutor, checklistor och *"Prova själv"*-övningar (*"Prova att ändra..."*, *"Kontrollera innan du slår på strömmen"*).
6. **Visuell stil för nya SVG-filer i `docs/pinouts/`:**
   * Inspektera befintliga filer i `docs/pinouts/` (t.ex. `oversikt.svg`, `74hc00-sram.svg`, `w65c02s.svg`) innan du skapar nya SVG:er.
   * Följ exakt samma typsnitt (`monospace` / `sans-serif`), rundade hörn (`rx="6"`), linjetjocklekar och projektets etablerade färgpalett:
     * **Grön** (`#dcfce7` fyllning, `#22c55e` / `#4ade80` kant): SRAM / RAM
     * **Gul** (`#fef9c3` fyllning, `#eab308` / `#facc15` kant): W65C22 VIA / I/O
     * **Lila** (`#f3e8ff` fyllning, `#a855f7` / `#c4b5fd` kant): EEPROM / Vektorer / ROM
     * **Blå** (`#dbeafe` fyllning, `#3b82f6` / `#93c5fd` kant): Arduino / Programkod
     * **Grå** (`#f3f4f6` fyllning, `#6b7280` / `#9ca3af` kant): Passiva block / kopplingsdäck
   * Alla SVG:er måste ha `viewBox`, `role="img"` och ett beskrivande `aria-label`.

---

## Fas 1: Komplett startsida (`docs/index.md`) — Stegkarta, Inköpslista (BOM) & Verktyg

En nybörjare som besöker webbplatsen (`docs/index.md`) saknar idag information om vad hela bygget kräver och hur de 13 stegen hänger ihop. Utöka slutet av `docs/index.md` (efter avsnittet `## Arduino-kod`) med tre nya huvudavsnitt:

### 1.1 Avsnitt: `## Resan i 13 steg — vad jag bygger och lär mig`
Skapa en översiktstabell med kolumnerna `Steg`, `Fokus`, `Ny hårdvara` och `Vad du lär dig`:
* **Steg 1 — Ström och klocka:** W65C02S, LED, motstånd, $100\text{ nF}$ | Statisk CMOS, pull-up-motstånd, avkoppling, $1\text{ Hz}$ klockpuls.
* **Steg 2 — Adressbuss och reset:** 17 kopplingstrådar | 16-bitars adressrymd, hexadecimala adresser, reset-vektorn `$FFFC`/`$FFFD`, Arduinons portregister.
* **Steg 3 — Databuss och minne:** $8 \times 100\text{ }\Omega$ motstånd, 1 tråd | Dubbelriktad databuss, `R/W`, tri-state, minnesemulering, `NOP` (`$EA`) + automatisk kabeltest.
* **Steg 4 — Manuell stegning:** 2 tryckknappar, 1 tråd | `SYNC`-signalen, skillnad mellan klockcykel och instruktion, kontaktstuds (debounce).
* **Steg 5 — LCD-display:** LCD $16 \times 2$, $10\text{ k}\Omega$ pot, $220\text{ }\Omega$ | HD44780 i 4-bitarsläge, fristående buss-debugger på kopplingsdäcket.
* **Steg 6 — Eget 6502-program:** *(Ingen ny hårdvara)* | Maskinkod (opcode + operand), little-endian, X-registret, minnesskrivning (`STX`).
* **Steg 7 — VIA + LCD, styrd av 6502:** W65C22 VIA, 74HC00, $100\text{ nF}$ | Minnesmappad I/O, datariktningsregister (`DDR`), adressavkodning med NAND, 8-bitars LCD-styrning.
* **Steg 8 — Assembler med ca65:** *(Endast mjukvara: `cc65`)* | Riktig 6502-assembler, labels, subrutiner (`JSR`/`RTS`), stacken, automatisk byggkedja i PlatformIO.
* **Steg 9 — Riktigt RAM (62256):** 62256 SRAM, $100\text{ nF}$ | Fysiskt arbetsminne, zero page (`$00–$FF`), carry-aritmetik (`ADC`/`SBC`), Fibonacci i 8 bitar.
* **Steg 10 — EEPROM som ROM:** AT28C256 EEPROM, $100\text{ nF}$ | Icke-flyktigt ROM, EEPROM-bränning och sidverifiering över serieporten.
* **Steg 11 — Städad adressrymd:** *(Omkoppling, inga nya kretsar)* | Klassisk 64 KB minneskarta (32 KB RAM, 16 KB I/O, 16 KB ROM) + `PHI2`-synkroniserad skrivsignal.
* **Steg 12 — Fristående klocka:** $16\text{ MHz}$ oscillator, 74HC393, RC-reset | Frekvensdelning ($\div 16 \rightarrow 1\text{ MHz}$), power-on-reset med RC-krets, mjukvaru-delays vid $1\text{ MHz}$.
* **Steg 13 — Knappar och avbrott (`/IRQ`):** *(Återanvänder 2 knappar + $2 \times 10\text{ k}\Omega$)* | Hårdvaruavbrott (`/IRQ`), Interrupt Service Routine (`ISR`), `CLI`/`RTI`, interaktiv dator.

### 1.2 Avsnitt: `## Inköpslista (BOM) — allt du behöver`
Lägg in en samlad, utfällbar eller tydligt grupperad komponentlista i `docs/index.md` (och synka `README.md` så att båda matchar):
* **Viktig förenkling (se även Fas 5.2):** Lista **endast 1 st `74HC00`** i inköpslistan (inte 2 st som i gamla `README.md`), eftersom `U4A` pin 3 redan ger `NOT A15` i Steg 10 och hela Steg 11–13 bara använder 3 av 4 grindar i ett enda `74HC00`-chip.
* **Notera om Arduino Mega 2560:** Ange `1 st Arduino Mega 2560 (valfritt: 1 extra för smidigare EEPROM-bränning i steg 10–13, men det går utmärkt att klara sig med 1 st)`.
* Gruppera tabellen tydligt i:
  1. **Integrerade kretsar & moduler** (`W65C02S` DIP-40, `W65C22S` DIP-40, `62256` SRAM DIP-28, `AT28C256` EEPROM DIP-28, `74HC00` DIP-14, `74HC393` DIP-14, `16 MHz` DIL-14 kristalloscillator 5V, `LCD 16x2` HD44780 5V, `Arduino Mega 2560`).
  2. **Motstånd, kondensatorer & knappar** ($8 \times 100\text{ }\Omega$, $2 \times 220\text{ }\Omega$, $8 \times 10\text{ k}\Omega$ [5 CPU pull-ups + 1 reset + 2 VIA-knappar i steg 13], $1 \times 10\text{ k}\Omega$ trimpotentiometer, $1 \times$ röd LED, $6 \times 100\text{ nF}$ keramiska avkopplingskondensatorer [1 per IC + marginal], $2 \times 10\text{ }\mu\text{F}$ elektrolytkondensatorer [1 strömskena + 1 reset-RC], $3 \times$ taktila tryckknappar för breadboard).
  3. **Kopplingsdäck, kablage & ström** (`3–4 st` fullstora kopplingsdäck 830 hål [t.ex. BB830], solid kopplingstråd `22 AWG` / `0.6 mm` i minst 5 färger + dupont-kablar hane-hane mot Arduino, `9–12 V DC`-nätadapter med center-positiv `2.1 mm` barrel-plugg till Arduino Mega / `5 V` reglerad matning för fristående drift i steg 12–13).

### 1.3 Avsnitt: `## Verktyg och programvara`
Beskriv kort vad som behövs på skrivbordet och på datorn innan Steg 1:
* **Fysiska verktyg:** En enkel **digital multimeter** (för att mäta $5\text{ V}$ och summer/kontinuitet), avbitare/skaltång (om man kapar egen `22 AWG`-tråd), en liten plattång eller IC-utdragare (för att flytta `AT28C256` i Steg 10–13 utan att böja ben).
* **Programvara (gratis och plattformsoberoende):**
  1. **VS Code** med tillägget **PlatformIO IDE** (kompilerar och laddar upp Arduino-koden i Steg 1–11).
  2. **Python 3** + paketet `pyserial` (`pip install pyserial` — för EEPROM-uppladdning i Steg 10–13).
  3. **cc65** (`ca65` och `ld65` — 6502-assembler och länkare som används från Steg 8 och framåt; inkludera installationskommando för Linux `sudo apt install cc65`, macOS `brew install cc65` och länk till Windows-binärer på `https://cc65.github.io`).

---

## Fas 2: Fysisk kopplingsdäcks-planering & nybörjarsäkerhet i Steg 1 (`docs/step1.md`)

Det vanligaste misstaget nybörjare gör är att placera CPU:n mitt på ett enda kopplingsdäck i Steg 1 så att resten av datorn inte får plats i Steg 7–12, eller att falla på delade strömskenor.

### 2.1 Skapa SVG: `docs/pinouts/breadboard-layout.svg` ("Kvarterskartan")
Generera en ren, tydlig SVG (`viewBox="0 0 820 420"`) som visar hur **3 st 830-håls kopplingsdäck** snäpps ihop sida vid sida (vertikalt staplade över varandra) med **Arduino Mega 2560** placerad till höger:
* **Översta däcket (Däck 1 — Puls & Hjärna):** Till vänster reserverad plats för *Steg 12: 16 MHz Osc + 74HC393 + Reset-knapp*. I mitten/höger: **W65C02S CPU (40 pin)** (placeras här redan i Steg 1!).
* **Mellersta däcket (Däck 2 — Minne & Logik):** Vänster: *Steg 9: 62256 SRAM (28 pin)*. Mitten: *Steg 10: AT28C256 EEPROM (28 pin)*. Höger: *Steg 7: 74HC00 NAND (14 pin)*.
* **Nedersta däcket (Däck 3 — I/O & Skärm):** Vänster: *Steg 7: W65C22 VIA (40 pin)*. Höger: *Steg 5/7: LCD 16x2 + kontrastpotentiometer + knappar (Steg 4/13)*.
* **Till höger om däcken:** *Arduino Mega 2560 ("Startmotorn — tas bort i Steg 12")* med streckad kontur.
* **Markera även på SVG:n:** Små röda och svarta byglar mellan däckens `+5V`- och `GND`-skenor, samt byglar över **mittavbrottet** (rad 30–31) på långa strömskenor!

### 2.2 Lägg till avsnittet `## Planera kopplingsdäcket från start` i `docs/step1.md`
Placera detta avsnitt precis före `## Kopplingsschema` i `docs/step1.md`:
1. Bädda in `![Kvarterskarta över kopplingsdäcken](pinouts/breadboard-layout.svg)` och förklara att genom att klicka ihop tre 830-däck och placera `W65C02S` på det översta däcket redan nu slipper man riva och bygga om datorn när RAM, ROM och I/O tillkommer.
2. Lägg in en tydlig varningsruta om delade strömskenor:
   * `!!! warning "Se upp för delade strömskenor på kopplingsdäcket!"`
   * Förklara att många långa kopplingsdäck har ett osynligt avbrott på mitten av de långa röda (`+`) och blå/svarta (`-`) skenorna (ofta syns ett litet mellanrum i den tryckta färgade linjen). Be läsaren sätta små korta byglar över mitten på alla skenor och mäta med multimetern så att `+5V` och `GND` når hela vägen från vänster till höger.
3. Lägg in en rekommenderad **färgkodningstabell för kablar** (`??? tip "Tips: Färgkoda dina kablar från dag ett"`):
   * **Röd:** `+5V` (`VDD` / `VCC`)
   * **Svart (eller mörkblå):** `GND` (`VSS`)
   * **Gul / Orange:** Adressbuss (`A0–A15`)
   * **Blå:** Databuss (`D0–D7`)
   * **Grön / Vit:** Kontrollsignaler (`PHI2`, `R/W`, `/RESET`, `SYNC`, `/CE`, `/WE`)

---

## Fas 3: Visuell "Statusrad" & Klickbara Kontrollistor i alla steg (`docs/step1.md`–`step13.md`)

### 3.1 Återkommande statusruta ("Vad är äkta kisel just nu?")
Direkt under `## Mål` i **varje stegfil** (`step1.md` t.o.m. `step13.md`), lägg in en kompakt informationsruta (`!!! abstract "Datorns arkitektur i detta steg"`) som visar exakt vilka delar som är riktiga kretsar respektive emulerade av Arduino. Använd konsekvent formatet:

* **Steg 1:** `CPU: W65C02S (Äkta — i reset)` · `Klocka: Arduino (1 Hz)` · `Adress/Data: Ej inkopplat` · `RAM/ROM/I/O: Ej inkopplat`
* **Steg 2:** `CPU: W65C02S (Äkta — läser buss)` · `Klocka: Arduino (500 Hz)` · `Adressbuss: Äkta (16 bitar)` · `RAM/ROM: Ej inkopplat`
* **Steg 3:** `CPU: W65C02S (Äkta)` · `Klocka: Arduino (500 Hz)` · `RAM & ROM: Arduino (emulerat)` · `I/O: Seriemonitor (USB)`
* **Steg 4:** `CPU: W65C02S (Äkta)` · `Klocka: Arduino + Knappar (enkelstegning via SYNC)` · `RAM & ROM: Arduino` · `I/O: Seriemonitor`
* **Steg 5:** `CPU: W65C02S (Äkta)` · `Klocka: Arduino + Knappar` · `RAM & ROM: Arduino` · `I/O: LCD 16x2 (via Arduino debug)`
* **Steg 6:** `CPU: W65C02S (Äkta — kör eget program!)` · `Klocka: Arduino + Knappar` · `RAM & ROM: Arduino` · `I/O: LCD 16x2 (via Arduino)`
* **Steg 7:** `CPU: W65C02S (Äkta)` · `I/O: W65C22 VIA + 74HC00 + LCD (Äkta — NYTT!)` · `RAM & ROM: Arduino` · `Klocka: Arduino (500 Hz)`
* **Steg 8:** `CPU: W65C02S (Äkta)` · `I/O: W65C22 VIA + LCD (Äkta)` · `Verktygskedja: ca65 Assembler (NYTT!)` · `RAM & ROM: Arduino` · `Klocka: Arduino`
* **Steg 9:** `CPU: W65C02S (Äkta)` · `I/O: W65C22 VIA + LCD (Äkta)` · `RAM: 62256 SRAM 16 KB (Äkta — NYTT!)` · `ROM: Arduino` · `Klocka: Arduino`
* **Steg 10:** `CPU: W65C02S (Äkta)` · `I/O: W65C22 VIA + LCD (Äkta)` · `RAM: 62256 SRAM (Äkta)` · `ROM: AT28C256 EEPROM (Äkta — NYTT!)` · `Klocka: Arduino`
* **Steg 11:** `CPU: W65C02S (Äkta)` · `RAM: 62256 SRAM 32 KB (Äkta — full storlek!)` · `I/O: W65C22 VIA ($8000)` · `ROM: AT28C256 ($C000)` · `Klocka: Arduino`
* **Steg 12:** `CPU: W65C02S (Äkta)` · `RAM: 62256 SRAM (Äkta)` · `I/O: W65C22 VIA + LCD (Äkta)` · `ROM: AT28C256 (Äkta)` · `Klocka & Reset: 1 MHz Kristall + RC (Äkta — 100 % FRISTÅENDE!)`
* **Steg 13:** `100 % Fristående 1 MHz 6502-dator` + `Input: Fysiska knappar & hårdvaruavbrott (/IRQ) via W65C22 VIA (NYTT!)`

### 3.2 Klickbara kontrollistor (`## Kontrollista innan strömpåslag`)
Lägg in ett kort avsnitt `## Kontrollista innan strömpåslag` precis före `## Exempel på körning` i **alla steg med hårdvaruändringar** (`step1.md`–`step5.md`, `step7.md`, `step9.md`–`step13.md`; i `step6.md` och `step8.md` kan avsnittet heta `## Kontrollista innan uppladdning` med fokus på mjukvarukontroller). Använd 4–5 stegspecifika `- [ ]`-punkter per sida, till exempel:
* **Steg 1:** IC-orientering (halvmånen på W65C02S), ingen kortslutning mellan `+5V` och `GND`, `100 nF` nära pin 8/21, alla 5 pull-up-motstånd ($10\text{ k}\Omega$) på `RDY`, `/IRQ`, `/NMI`, `BE`, `/SO`, LED i rätt polaritet med $220\text{ }\Omega$.
* **Steg 2:** Pin 21 (`VSS`) ej förväxlad med adresspinne (eftersom `A11` är pin 20 och `A12` är pin 22 — en klassisk fälla på DIP-40!), `A0–A7` går till Arduino `A0–A7`, `A8–A15` går till Arduino `A8–A15`, `/RESET` (pin 40) går till `D4`.
* **Steg 3:** Alla 8 st $100\text{ }\Omega$ skyddsmotstånd sitter i serie på `D0–D7` (viktigt: `D0` är CPU pin 33 -> Arduino `D22`, omvänd fysisk ordning på CPU:n där pin 26 är `D7` och pin 33 är `D0`!), `R/W` (pin 34) går till Arduino `D3`.
* **Steg 4:** Knappar kopplade mellan `D11`/`D12` och `GND` (inte `+5V`), `SYNC` från CPU pin 7 till `D13`.
* **Steg 5:** LCD `R/W` (pin 5) kopplad till `GND`, omvänd ordning `DB4–DB7` -> `D10–D7`, $220\text{ }\Omega$ på bakgrundsbelysningen (pin 15).
* **Steg 7:** VIA orienterad åt rätt håll (40-pin kapsel, **obs:** på W65C22 är `VDD` pin **20** och `VSS` pin **1** — inte som på W65C02S! Lyft fram denna livsviktiga varning i checklistan!), `74HC00` har `VCC` (pin 14) och `GND` (pin 7), `CS1` (pin 24) till `+5V`, `100 nF` vid VIA.
* **Steg 9:** `62256` `VDD` (pin 28) och `VSS` (pin 14) + `100 nF`, `/OE` (pin 22) till `GND`, `/WE` (pin 27) till `R/W`, `/CE` (pin 20) till `74HC00` pin 11.
* **Steg 10:** Efter flytten från programmeraren till datorn: EEPROM orienterad rätt (`VDD` pin 28, `VSS` pin 14), `/WE` (pin 27) låst till `+5V` (skrivskyddad i datorn!), `/OE` (pin 22) till `GND`, `/CE` (pin 20) till `NOT A15` (`74HC00` pin 3).
* **Steg 11:** `SRAM A14` (pin 1) och `EEPROM A14` (pin 1) anslutna till `CPU A14`, `SRAM /CE` direkt till `CPU A15`, `VIA CS1` till `A15` och `VIA /CS2` till `A14`, `SRAM /WE` via `PHI2`-synkroniserad `74HC00`-utgång (pin 8), EEPROM ombränt med Steg 11-binären.
* **Steg 12:** Arduino bortkopplad från `PHI2` och `/RESET` (och vid helt fristående körning: matning på `+5V`/`GND` kontrollerad till exakt $5.0\text{ V}$, **aldrig** $9–12\text{ V}$ direkt på kopplingsdäcket!), `74HC393` `1MR` (pin 2) till `GND`, `10 uF` elektrolytkondensator på `/RESET` rättvänd (minusbenet till `GND`), EEPROM ombränt med `program_standalone.bin`.

---

## Fas 4: Inbyggd "Kabeltest-assistent" i Arduino-koden (Steg 2 & Steg 3)

När en nybörjare kopplar 16 adresslinjer i Steg 2 och 8 datalinjer i Steg 3 är en felkopplad tråd svår att hitta manuellt. Förvandla Arduinon till en automatisk labbassistent!

### 4.1 Automatisk reset-vektorkontroll i `Mega_2560_6502/src/step2.inc`
* I `setup()` i `step2.inc`, under de första klockcyklerna direkt efter `digitalWrite(RESB, HIGH);`, spara de avlästa adresserna i en liten lokal array `uint16_t boot_addrs[10];` (anropa `pulse()` eller läs `PINF`/`PINK` under de 10 startcyklerna och skriv ut varje rad som vanligt).
* Kontrollera om både `0xFFFC` och `0xFFFD` dyker upp i följd under startsekvensen (W65C02S tar några interna initieringscykler efter att `RESB` går hög och läser sedan `$FFFC` följt av `$FFFD`):
  * **Om `0xFFFC` och `0xFFFD` hittas i följd:** Skriv ut:
    `"[OK] Kabeltest: Reset-vektorn $FFFC -> $FFFD hittades! Alla 16 adresslinjer ser friska ut."`
  * **Om alla adresser är `0x0000` eller `0xFFFF`:** Skriv ut:
    `"[TIPS] Kabeltest: Adressbussen står stilla — kontrollera att BE (pin 36) har +5V och att /RESET (pin 40) går till D4."`
  * **Om en adress är *nära* `0xFFFC` (t.ex. `popcount(addr ^ 0xFFFC) <= 3`) eller om `0xFFFC` hittades men nästa adress inte blev `0xFFFD`:** Räkna ut `uint16_t diff` och skriv ut exakt vilken adressbit `A0..A15` som avviker (t.ex. `"[TIPS] Kabeltest: Förväntade $FFFD efter $FFFC — kontrollera adresskabel A0 (CPU pin 9 -> Arduino A0)!"`).

### 4.2 Automatisk data- och adressbusskontroll i `Mega_2560_6502/src/step3.inc`
* I `setup()` i `step3.inc` laddas reset-vektorn `$8000` och `NOP` (`$EA`) på alla programadresser. Det innebär att en rättkopplad dator **måste** läsa sekvensen `$FFFC`, `$FFFD` och därefter räkna linjärt `$8000`, `$8001`, `$8002`, `$8003` (2 cykler per `NOP` på W65C02S, där den läser `$8000`, `$8001`, `$8001`, `$8002`... *Obs!* Var noga med W65C02S exakta cykelbeteende för `NOP`: cykel 1 läser opcode `$EA` på `$8000`, cykel 2 gör en dummy-läsning på nästa adress `$8001` utan att öka PC, cykel 3 läser opcode `$EA` på `$8001`, cykel 4 dummy-läser `$8002`, osv. — adressen antingen är samma som föregående cykel `+0` eller ökar med `+1`!).
* Implementera en 12-cyklers självtest i `setup()` i `step3.inc`:
  1. Verifiera att `$8000` nås direkt efter `$FFFC` och `$FFFD`. Om CPU:n istället hoppar till en annan adress `start_addr` efter `$FFFD`, räkna ut `uint16_t bad_data_bits = start_addr ^ 0x8000;` (låg byte testas mot `0x00`, hög byte mot `0x80`) och skriv ut vilka databusskablar `D0–D7` som sannolikt sitter fel eller saknar kontakt!
  2. Verifiera under de följande cyklerna att `(addr == prev_addr || addr == prev_addr + 1)`. Om allt stämmer, skriv ut:
     `"[OK] Kabeltest: Adressbuss (16 kablar) och databuss (8 kablar) godkända! CPU:n kör NOP från $8000."`
* Uppdatera `docs/step2.md` och `docs/step3.md` (under *Arduino-kod* och *Exempel på körning*) så att den nya inbyggda kabeltest-utskriften visas och förklaras.

---

## Fas 5: Mjuka upp projektets tre friktionspunkter (Steg 7, Steg 10 & 1-Arduino-spår)

### 5.1 Steg 7 — Inför ett tryggt 5-minuters mellansteg ("Testa VIA med en lysdiod först") + Översiktslista
Behåll stegnumreringen (`step7` = VIA + LCD, `step8` = ca65) så att alla befintliga kopplingsscheman (`schematics/steg-7.png`, `steg-9.png`, `steg-10-2.png`) och URL:er fortsätter gälla, men sänk den kognitiva tröskeln kraftigt i `docs/step7.md` och `Mega_2560_6502/src/step7.inc`:
1. **Lägg till `"### Vad är nytt i det här steget?"` under `## Mål` i `docs/step7.md`:** En numrerad 5-punktslista som delar upp kapitlet i hanterbara bitar (1. VIA-kretsens portar & register, 2. Adressavkodning med `74HC00`, 3. Snabbtest med en lysdiod på `PB0`, 4. LCD i 8-bitarsläge på VIA, 5. Arduino kliver åt sidan med `is_via()`).
2. **Lägg till `"## Mellansteg: Verifiera VIA med en blinkande lysdiod"`** i `docs/step7.md` (precis efter VIA- och `74HC00`-kopplingarna, *innan* man kopplar de 10 LCD-kablarna!):
   * Be läsaren tillfälligt sätta den röda lysdioden + $220\text{ }\Omega$ från Steg 1 mellan **VIA `PB0` (pin 10)** och `GND`.
   * Lägg in en `#ifdef VIA_LED_TEST`-gren (eller en tydlig bool/kommenterad `load_led_test()`-funktion) i `Mega_2560_6502/src/step7.inc` som laddar ett minimalt 13-bytes 6502-program på `$8000`:
     * `LDA #$FF` (`A9 FF`), `STA $4002` (`8D 02 40` — `DDRB` utgång), loop på `$8005`: `LDA #$01` (`A9 01`), `STA $4000` (`8D 00 40` — LED tänd), `LDA #$00` (`A9 00`), `STA $4000` (`8D 00 40` — LED släckt), `JMP $8005` (`4C 05 80`).
   * Förklara pedagogiskt: *"Om lysdioden flimrar/blinkar när du kör eller stegar med knapparna vet du till 100 % att CPU, bussar, `74HC00` och `VIA` fungerar! Först nu kopplar vi in LCD-displayens 10 kablar."*

### 5.2 Steg 10 — Slipp köpa en *andra* `74HC00` + Förvarna om adresskartan
1. **I `docs/step7.md` och `docs/step9.md`:** Lägg till en kort notis vid minneskartan som förklarar varför VIA temporärt ligger på `$4000` medan Arduino agerar ROM på `$8000`, och att vi i Steg 11 kommer att städa upp hela kartan till fulla 32 KB SRAM utan några extra kretsar.
2. **I `docs/step10.md`:**
   * I Steg 7 och Steg 9 används `U4A` (pin 1 & 2 till `CPU A15`, utgång **pin 3**) i det befintliga `74HC00`-chippet redan för att skapa signalen **`NOT A15`**!
   * Uppdatera *"Nya komponenter"* och *"Kopplingar — 74HC00 för EEPROM"* i `docs/step10.md` (samt BOM i `README.md` och `docs/index.md`): ta bort kravet på en *extra* `74HC00`-krets! Förklara istället att vi helt enkelt drar en kopplingstråd från **befintliga `74HC00` pin 3 (`NOT A15`)** direkt till **EEPROM `/CE` (pin 20)** (en CMOS-utgång driver enkelt både grindarna på samma chip och EEPROM:ets `/CE`-ingång; nämn i en liten parentes att det förstås går lika bra med en separat inverterargrind om man föredrar, som ritat i översiktsschemat `steg-10-2.png`).

### 5.3 Steg 10 & Steg 12 — Guide för den som bara har *en* Arduino Mega 2560
Lägg in en utfällbar tipsruta `??? tip "Har du bara en enda Arduino Mega 2560? Så här gör du!"` i `docs/step10.md`:
* Förklara steg för steg hur man klarar sig med **en** Arduino Mega:
  1. I **Steg 10–11** är Arduinons enda uppgift på datorns kopplingsdäck att ge klockpuls (`D2 -> PHI2`), reset (`D4 -> /RESET`) och frivillig serieloggning. Om man sätter programmeringskopplingen för `AT28C256` på ett litet separat kopplingsdäck kan man flytta över sin Arduino Mega (eller i Steg 12 — då datorn har fått sin egen $1\text{ MHz}$ kristalloscillator — flytta loss Arduinon permanent så att den *enbart* lever vidare som din dedikerade USB-EEPROM-programmerare!).
  2. Nämn även som kuriosa hur `BE`-pinnen (pin 36 på W65C02S) fungerar vid *In-System Programming*.

---

## Fas 6: Aktivt lärande ("Prova själv!") & Röd tråd ("Vad händer härnäst?") i Steg 1–12

För att varje kapitel ska uppmuntra till eget experimenterande och ha en stark berättartråd hela vägen i mål ska **samtliga steg (`docs/step1.md`–`docs/step12.md`)** få två standardiserade block längst ner på sidan:
1. Precis i slutet av `## Exempel på körning`: en grön tipsruta `!!! tip "Prova själv!"` med 1–2 konkreta, ofarliga experiment.
2. Allra sist på sidan (efter `## Så här felsöker man`): ett kort framåtblickande avsnitt `## Vad händer härnäst?` (2–3 meningar i *"jag"*-form som bygger bryggan till nästa kapitel).

Implementera följande konkreta innehåll per steg:

* **Steg 1 (`step1.md`):**
  * *Prova själv:* (1) Ändra `CLOCK_HZ` från `1` till `5` respektive `50` — vid vilken frekvens slutar ögat se enskilda blinkningar? (2) Mät spänningen på `PHI2` (pin 37) med multimetern vid $1\text{ Hz}$ (pendlar $0\text{ V} / 5\text{ V}$) jämfört med $50\text{ Hz}$ (visar $\approx 2.5\text{ V}$ medelvärde — ett knep vi använder för att mäta snabba klockor senare!).
  * *Härnäst:* Processorn har puls och ström, men ligger låst i reset och har ingenstans att vända sig. I nästa steg kopplar jag in de 16 adresslinjerna och släpper reset för att höra processorns allra första fråga.
* **Steg 2 (`step2.md`):**
  * *Prova själv:* (1) Tryck på Arduinons fysiska reset-knapp medan seriemonitorn är öppen och se hur `$FFFC` och `$FFFD` alltid kommer först. (2) Dra tillfälligt ur kabeln för `BE` (pin 36) eller sätt den till `GND` — vad läser Arduinon på adressbussen när CPU:n släpper taget? (Sätt tillbaka `BE` till $+5\text{ V}$ via $10\text{ k}\Omega$ efteråt!).
  * *Härnäst:* Nu kan jag höra var processorn vill läsa, men utan databuss får den bara slumpmässigt brus till svar. I Steg 3 kopplar jag in databussen och låter Arduinon svara som ett riktigt minne.
* **Steg 3 (`step3.md`):**
  * *Prova själv:* (1) Ändra reset-vektorn i `setup()` från `$8000` (`0x00, 0x80`) till `$1234` (`0x34, 0x12`) — var börjar CPU:n sin `NOP`-vandring nu? (2) Byt ut fallback-värdet `0xEA` (`NOP`) på en adress till `0x4C` följt av `0x00, 0x80` (`JMP $8000`) så att CPU:n hoppar tillbaka i en kort loop istället för att vandra genom alla 65 536 adresser.
  * *Härnäst:* Vid $500\text{ Hz}$ rullar hundratals rader förbi i seriemonitorn varje sekund. I Steg 4 kopplar jag in två tryckknappar och `SYNC`-pinnen så att jag kan frysa tiden och stega en instruktion i taget.
* **Steg 4 (`step4.md`):**
  * *Prova själv:* (1) Håll koll på hur många gånger du måste trycka på **Knapp 1** (klocksteg) för att ta dig igenom hela reset-sekvensen fram till `$8000`. (2) Jämför ett tryck på **Knapp 2** (`SYNC`-steg) — hur många klockcykler tar en `NOP`-instruktion på `W65C02S`?
  * *Härnäst:* Datorn går att styra med fingertopparna, men jag är fortfarande beroende av laptopens seriemonitor för att se vad som händer. I Steg 5 får kopplingsdäcket sin egen skärm.
* **Steg 5 (`step5.md`):**
  * *Prova själv:* (1) Lägg till utskrift av `R` (läs) eller `W` (skriv) uppe i högra hörnet på LCD-rad 0 i `pulse()` baserat på `rw`-variabeln. (2) Koppla loss USB-kabeln och driv Arduinon enbart via DC-adaptern — stega med knapparna och se hur datorn arbetar helt utan laptop!
  * *Härnäst:* All infrastruktur är klar, men processorn gör fortfarande ingenting mer än `NOP`. I Steg 6 är det dags att skriva mitt allra första riktiga 6502-program i maskinkod.
* **Steg 6 (`step6.md`):**
  * *Prova själv:* (1) Byt ut `INX` (`0xE8` — räkna uppåt) mot `DEX` (`0xCA` — räkna nedåt) på adress `$8002` — vad visar adress `$0200` efter första steget från `0`? (`$FF` = 255!). (2) Lägg in en extra `INX` (`0xE8`) precis före `STX $0200` (och justera efterföljande adresser med `+1`) så att datorn räknar `0, 2, 4, 6...`.
  * *Härnäst:* Hittills har Arduinon skött LCD-displayen åt processorn. I Steg 7 tar jag det stora klivet in i riktig datorarkitektur: jag kopplar in I/O-kretsen `W65C22 VIA` och låter 6502-processorn själv styra skärmen.
* **Steg 7 (`step7.md`):**
  * *Prova själv:* (1) Ändra strängarna `line1` och `line2` i `setup()` till ditt eget namn eller ett meddelande. (2) Byt ut LCD-kommandot `$0C` (*Display ON, cursor OFF*) mot `$0F` (*Display ON, cursor ON, blink ON*) i initieringssekvensen — ser du den klassiska blinkande 70-talsmarkören efter texten?
  * *Härnäst:* Att bygga program genom att mata in råa hex-bytes i `setup()` fungerar, men blir snabbt ohanterligt. I Steg 8 byter jag ut sifferkoderna mot riktig 6502-assembler med `ca65`.
* **Steg 8 (`step8.md`):**
  * *Prova själv:* (1) Skriv en egen liten subrutin `lcd_bang:` i `program_hello.asm` som laddar `'!'` (`lda #'!'`) och anropar `jsr lcd_data` tre gånger innan den avslutar med `rts`, och anropa den med `jsr lcd_bang` efter rad 2. (2) Kolla på den genererade `src/program_hello.h` för att se hur `ca65` översatte dina instruktioner till hex-bytes!
  * *Härnäst:* Processorn styr nu sin egen I/O med kod skriven i riktig assembler, men arbetsminnet (stacken och variablerna) bor fortfarande inuti Arduinon. I Steg 9 kopplar jag in ett äkta `62256` SRAM-chip.
* **Steg 9 (`step9.md`):**
  * *Prova själv:* (1) Öka eller minska fördröjningen i `delay_ms` i `program_fib.asm` (ändra `ldx #5` / `ldy #5` till t.ex. `#15`) och se hur takten på Fibonacci-utskriften ändras. (2) Ändra startvärdena från `0, 1` till `2, 1` — då beräknar datorn *Lucas-talen* (`2, 1, 3, 4, 7, 11, 18, 29...`) istället för Fibonacci!
  * *Härnäst:* Nu är både CPU, I/O och RAM äkta kisel — bara programminnet (ROM) emuleras fortfarande av Arduinon. I Steg 10 bränner jag in programmet på ett fysiskt `AT28C256` EEPROM.
* **Steg 10 (`step10.md`):**
  * *Prova själv:* (1) Bryt strömmen helt till kopplingsdäcket i 10 sekunder, slå på igen och se hur programmet finns kvar i EEPROM:et och startar direkt! (2) Assemblera och bränn in Fibonacci-programmet från Steg 9 på EEPROM:et och kör det helt från äkta ROM + äkta SRAM.
  * *Härnäst:* Alla tre huvudkretsarna (SRAM, VIA och EEPROM) sitter nu på bussen, men halva SRAM-chippet ligger oanvänt och adressavkodningen är onödigt krånglig. I Steg 11 städar jag upp hela 64 KB-adressrymden.
* **Steg 11 (`step11.md`):**
  * *Prova själv:* (1) Skriv och läs en testbyte högt uppe i den nyöppnade övre halvan av SRAM, t.ex. på adress `$6000` (som tidigare låg död i Steg 9–10!), och verifiera i seriemonitorn att `<- SRAM` svarar. (2) Mät på `74HC00` pin 8 (`SRAM /WE`) medan du stegar en skrivinstruktion och se hur skrivpulsen bara aktiveras när `PHI2` är HÖG.
  * *Härnäst:* Nu återstår bara en enda tråd till Arduinon som datorn faktiskt behöver: klockpulsen på `PHI2` (och reset). I Steg 12 ersätter jag Arduinon med en $1\text{ MHz}$ kristallklocka och gör datorn helt fristående.
* **Steg 12 (`step12.md`):**
  * *Prova själv:* (1) Flytta kabeln till `CPU PHI2` på `74HC393` från `1Q3` (pin 6 = $1\text{ MHz}$) till `1Q2` (pin 5 = $2\text{ MHz}$) eller `1Q1` (pin 4 = $4\text{ MHz}$) — kör programmet dubbelt respektive fyra gånger så snabbt, eller hinner LCD-displayen inte längre med? (Flytta tillbaka till `1Q3` för stabil $1\text{ MHz}$!). (2) Koppla en andra räknarhalva (`2CLK` på `74HC393` pin 13 matad från `1Q3` pin 6) för att dela ner ytterligare $\div 16$ till $62.5\text{ kHz}$!
  * *Härnäst:* Datorn är helt fristående och kör i $1\text{ MHz}$ — men hittills kan den bara visa text, inte lyssna på mig. I det avslutande **Steg 13** kopplar jag in tryckknappar direkt till VIA-kretsen och väcker processorns hårdvaruavbrott (`/IRQ`)!

---

## Fas 7: Skapa de saknade schemana för Steg 11 och Steg 12 som skarpa SVG-diagram

I `docs/step11.md` och `docs/step12.md` står idag platshållaren `Schema kommer snart`. Ersätt båda platshållarna med tydliga, pedagogiska SVG-kopplingsdiagram i `docs/pinouts/`:

### 7.1 Skapa `docs/pinouts/steg11-adressavkodning.svg` och bädda in i `docs/step11.md`
* **Innehåll i SVG:n:** Visa tydligt hur hela adress- och skrivavkodningen i Steg 11 fungerar med **ett enda `74HC00`-chip** (med exakt pinnumrering utskriven på alla block!):
  * **Vänster:** `W65C02S CPU` med utgångarna `A15` (pin 25), `A14` (pin 24), `R/W` (pin 34) och `PHI2` (pin 37).
  * **Mitten:** `74HC00` med tre utritade NAND-grindar:
    * `U4A` (pin 1=`A15`, pin 2=`A14` -> ut pin 3) -> går till `EEPROM /CE` (pin 20).
    * `U4B` (pin 4 & 5=`R/W` -> ut pin 6 `NOT R/W`) -> går till `U4C` pin 9.
    * `U4C` (pin 9=`NOT R/W`, pin 10=`PHI2` -> ut pin 8) -> går till `SRAM /WE` (pin 27).
  * **Höger (de tre minnes/I/O-blocken i sina signaturfärger):**
    * Grön: `62256 SRAM ($0000–$7FFF, 32 KB)` — `/CE` (pin 20) direkt från `A15`, `A14` (pin 1) direkt från `A14`, `/WE` (pin 27) från `U4C` pin 8, `/OE` (pin 22) till `GND`.
    * Gul: `W65C22 VIA ($8000–$BFFF, 16 KB)` — `CS1` (pin 24) direkt från `A15`, `/CS2` (pin 23) direkt från `A14`.
    * Lila: `AT28C256 EEPROM ($C000–$FFFF, 16 KB)` — `/CE` (pin 20) från `U4A` pin 3, `A14` (pin 1) från `A14`, `/OE` (pin 22) till `GND`, `/WE` (pin 27) till `+5V`.
* Ersätt det indenterade `Schema kommer snart`-blocket i `docs/step11.md` med `![Steg 11 — Adressavkodning och klocksynkroniserat SRAM](pinouts/steg11-adressavkodning.svg)`.

### 7.2 Skapa `docs/pinouts/steg12-klocka-reset.svg` och bädda in i `docs/step12.md`
* **Innehåll i SVG:n (två tydliga delkretsar sida vid sida):**
  * **Del A — Klockkedjan ($16\text{ MHz} \rightarrow 1\text{ MHz}$):** `16 MHz DIL-14 Oscillator` (`pin 14 = +5V`, `pin 7 = GND`, `pin 1 = NC`, `pin 8 OUT = 16 MHz`) -> kopplad till `74HC393` `1CLK` (`pin 1`), med `1MR` (`pin 2 = GND`), `VCC` (`pin 14 = +5V` + `100 nF`), `GND` (`pin 7`), samt de fyra delade utgångarna markerade där `1Q3` (`pin 6 = 1 MHz`) går vidare till `CPU PHI2 (pin 37)` och `VIA PHI2 (pin 25)`.
  * **Del B — Power-On Reset (RC-krets):** `+5V` -> $10\text{ k}\Omega$ motstånd -> noden `/RESET` (som går till `CPU pin 40` och `VIA pin 34`) -> parallellt ner till `GND` via både en $10\text{ }\mu\text{F}$ elektrolytkondensator (`+` mot `/RESET`, `-` mot `GND`) och en manuell reset-tryckknapp.
* Ersätt `Schema kommer snart`-blocket i `docs/step12.md` med `![Steg 12 — Klockdelare (1 MHz) och RC-reset](pinouts/steg12-klocka-reset.svg)`.

---

## Fas 8: Nytt Steg 13 — Knappar och hårdvaruavbrott (`/IRQ`) på den fristående datorn

I Steg 12 blev datorn fristående, men tryckknapparna som tidigare satt på Arduinon blev överblivna och `CPU /IRQ` (pin 4) har legat passivt bunden till $+5\text{ V}$ sedan Steg 1. Skapa ett komplett **Steg 13** som gör datorn interaktiv och lär ut hur hårdvaruavbrott fungerar!

### 8.1 Hårdvarudesign för Steg 13 (Inga nya kretsar att köpa!)
Återanvänd de två tryckknapparna från Steg 4 + två $10\text{ k}\Omega$ pull-up-motstånd + tre kopplingstrådar:
1. **Avbrottslinjen:** Koppla en tråd mellan **W65C22 VIA `/IRQ` (pin 21)** och **W65C02S CPU `/IRQ` (pin 4)**. *(Viktigt att förklara: Det befintliga $10\text{ k}\Omega$ pull-up-motståndet på CPU pin 4 från Steg 1 **ska sitta kvar**, eftersom VIA `/IRQ` är en open-drain-utgång som kräver extern pull-up!).*
2. **Knapp 1 (Avbrottsknapp — öka räknare):** Kopplas mellan **VIA `CA1` (pin 40)** och `GND`, med ett $10\text{ k}\Omega$ pull-up-motstånd från `CA1` (pin 40) till `+5V`. När knappen trycks ned skapas en fallande flank på `CA1`, vilket får VIA att dra `/IRQ` låg!
3. **Knapp 2 (Nollställ / Läge):** Kopplas mellan **VIA `PA7` (pin 9)** och `GND`, med ett $10\text{ k}\Omega$ pull-up-motstånd från `PA7` (pin 9) till `+5V` (visar kontrast mellan *avbrottsstyrd* input på `CA1` och *vanlig portavläsning* där `DDRA` har bit 7 som ingång `0` och bit 0–6 som utgångar `$7F`!).
4. Skapa ett tydligt SVG-kopplingsdiagram `docs/pinouts/steg13-irq-knappar.svg` som visar `Knapp 1 -> VIA CA1 (pin 40)`, `Knapp 2 -> VIA PA7 (pin 9)`, och `VIA /IRQ (pin 21) -> CPU /IRQ (pin 4 med 10k pull-up)`.

### 8.2 6502-assemblerkod: `Mega_2560_6502/asm/step13/program_irq.asm` & `program_irq.cfg`
1. Skapa `Mega_2560_6502/asm/step13/program_irq.cfg` (identisk 32 KB EEPROM-layout som `standalone` med övre 16 KB på `$C000–$FFFF` och `$FF`-utfyllnad i undre 16 KB).
2. Skapa `Mega_2560_6502/asm/step13/program_irq.asm` med rika svenska kommentarer:
   * **Konstanter för VIA (`$8000`):**
     * `VIA_ORB = $8000`, `VIA_ORA = $8001`, `VIA_DDRB = $8002`, `VIA_DDRA = $8003`
     * `VIA_PCR = $800C` (*Peripheral Control Register* — bit 0 = `0` betyder aktiv på fallande flank på `CA1`)
     * `VIA_IFR = $800D` (*Interrupt Flag Register* — visar vad som utlöste avbrottet)
     * `VIA_IER = $800E` (*Interrupt Enable Register* — skriv `$82` [`%10000010`] för att aktivera `CA1`-avbrott!)
   * **Zero-page-variabler i SRAM:**
     * `CLICK_CNT = $00` (antal knapptryck via `/IRQ`, 0–255)
     * `NEED_REDRAW = $01` (flagga `1` när skärmen ska uppdateras)
     * `SPINNER_IDX = $02` (0..3 för en liten snurrande aktivitetsindikator på rad 1 som bevisar att huvudloopen jobbar ostört i bakgrunden!)
     * `DELAY_TMP = $10`
   * **Initiering (`reset:`):**
     * `sei` (stäng av avbrott under uppstart)
     * `ldx #$FF`, `txs` (initiera stackpekaren till `$01FF` — god sed vid avbrott!)
     * Sätt `VIA_DDRB = $FF` (LCD data ut) och `VIA_DDRA = $7F` (`PA0–PA6` utgångar för LCD `RS`/`E`, `PA7` ingång för Knapp 2!).
     * Initiera LCD i 8-bitarsläge (med `delay_ms` som i Steg 12), nollställ `CLICK_CNT`, skriv `"1 MHz IRQ-DATOR "` på rad 1 och `"Tryck: 0"` på rad 2.
     * Konfigurera VIA-avbrott: `lda #$00`, `sta VIA_PCR` (fallande flank på `CA1`), `lda #$82`, `sta VIA_IER` (slå på `CA1`-interrupt). Läs `lda VIA_ORA` en gång för att rensa eventuella gamla flaggor.
     * Kör **`cli`** (*Clear Interrupt Disable* — nu lyssnar CPU:n på `/IRQ`!).
   * **Huvudloop (`main_loop:`):**
     * Uppdaterar en liten spinnande symbol längst ut till höger på rad 1 (DDRAM `$8F`) var ~150:e millisekund så att man med blotta ögat ser att CPU:n hela tiden arbetar i huvudprogrammet.
     * Kollar om Knapp 2 (`PA7`, bit 7 i `VIA_ORA` — obs: använd `BIT VIA_ORA` eller `LDA VIA_ORA` + `BMI` *utan* att råka störa `CA1` om `CA1` just skett, eller kvittera `CA1` i `ISR` via `VIA_IFR` genom att skriva `lda #$02`, `sta VIA_IFR`! **Tips:** Att kvittera `CA1`-flaggan i `ISR` med `lda #$02` -> `sta VIA_IFR` är mycket renare än `lda VIA_ORA` eftersom läsning av `VIA_ORA` i huvudloopen annars kan råka rensa `CA1`-flaggan!). Använd därför **`lda #$02` / `sta VIA_IFR`** i `irq_handler`!
     * Om `PA7` är LÅG (Knapp 2 tryckt): nollställ `CLICK_CNT = 0` och sätt `NEED_REDRAW = 1`.
     * Om `NEED_REDRAW != 0`: nollställ `NEED_REDRAW` och skriv ut `"Tryck: <decimaltal>"` på rad 2 med samma `show_num`-rutin som i Steg 9!
   * **Avbrottsrutin (`irq_handler:`):**
     * **Kritiskt för 6502:** Spara undan alla register som ändras i `ISR` på stacken (`pha`, och om X/Y används: `phx`/`phy` på W65C02S eller `txa`/`pha`)!
     * Kontrollera/rensa VIA:s `CA1`-flagga med `lda #$02`, `sta VIA_IFR`.
     * Öka `inc CLICK_CNT` och sätt `lda #1`, `sta NEED_REDRAW`.
     * Enkel kontaktstuds-dämpning (~20 ms kort loop inuti `ISR` följt av en till `lda #$02`, `sta VIA_IFR` så att kontaktstudsar under nedtryckningen inte utlöser 5 extra avbrott direkt när `RTI` körs!).
     * Återställ register (`pla`) och avsluta med **`rti`** (*Return from Interrupt*)!
   * **Vektorsegment (`VECTORS` på `$FFFA`):**
     * `.word $0000` (`NMI`)
     * `.word reset` (`RESET` -> `$C000`)
     * `.word irq_handler` (**`IRQ` på `$FFFE` — äntligen används den tredje vektorn!**)
3. Uppdatera `Mega_2560_6502/scripts/build_asm.py` så att även `asm/step13/program_irq.asm` assembleras och länkas automatiskt vid test/bygge.

### 8.3 Dokumentationssida: `docs/step13.md`, `mkdocs.yml` & `docs/begrepp.md`
1. Skapa `docs/step13.md` med exakt samma kapitelstruktur och röst som `step12.md`:
   * `# Knappar och avbrott (/IRQ)` + personlig öppningsrad
   * `## Mål` + statusrutan (`!!! abstract`)
   * `## Polling vs. Avbrott — dörrklockan i processorn` (pedagogisk liknelse: *polling* = springa till ytterdörren var femte sekund för att titta; *interrupt (`/IRQ`)* = en dörrklocka som låter dig laga mat i lugn och ro tills någon faktiskt trycker på knappen, varpå du sätter ett bokmärke i receptet på stacken, öppnar dörren och återvänder med `RTI`!).
   * `## Nya komponenter` (återanvänder 2 knappar + $2 \times 10\text{ k}\Omega$)
   * `## Kopplingsschema` (`![Steg 13 — Knappar och avbrott via VIA](pinouts/steg13-irq-knappar.svg)`)
   * `## Kopplingar` (`??? note`-tabell)
   * `## Programmet — ISR, stackskydd och RTI` (förklara `VIA_PCR`, `VIA_IER`, `VIA_IFR`, varför `PHA`/`PLA` är livsviktigt i en avbrottsrutin, skillnaden mellan `RTS` och `RTI`, och visa en tabell över de nya instruktionerna `SEI`, `CLI`, `RTI`, `INC`) + `--8<-- "Mega_2560_6502/asm/step13/program_irq.asm"` + bygg/brännkommando.
   * `## Kontrollista innan strömpåslag` (`- [ ]`)
   * `## Exempel på körning` + `!!! tip "Prova själv!"` (t.ex. ändra `VIA_PCR` bit 0 från `0` till `1` så att avbrottet sker när man *släpper* knappen på stigande flank istället för när man trycker ned den!).
   * `## Så här felsöker man`
   * `## Sammanfattning — resan från en blinkande LED till en riktig dator` (ett varmt, stolt slutord som knyter ihop hela resan från Steg 1 till Steg 13).
2. Lägg till `- Steg 13 — Knappar och avbrott: step13.md` under `Steg:` i `mkdocs.yml`.
3. Utöka `docs/begrepp.md` med de nya begreppen: **Avbrott (`/IRQ`)**, **Avbrottsrutin (ISR)**, **Polling**, **`SEI` / `CLI`** och **`RTI`**.

---

## Fas 9: Slutkontroll och Automatisk Verifiering (Definition of Done)

Innan uppgiften markeras som slutförd ska du köra följande verifieringssteg och åtgärda minsta varning eller fel:

1. **Validera alla nya SVG-filer med Python XML-parser:**
   * Kör ett Python-kommando med `xml.etree.ElementTree.parse()` på samtliga `docs/pinouts/*.svg` (inklusive `breadboard-layout.svg`, `steg11-adressavkodning.svg`, `steg12-klocka-reset.svg` och `steg13-irq-knappar.svg`) så att 0 XML-syntaxfel existerar och att alla har `viewBox`, `role="img"` och `aria-label`.
2. **Assemblera och verifiera samtliga 6502-program (inklusive Steg 13):**
   * Bygg alla `.asm`-filer med `ca65` och `ld65`.
   * Verifiera med Python att `program_irq.bin` är exakt `32768` bytes, att reset-vektorn på offset `0x7FFC–0x7FFD` pekar på `$C000`, och att **IRQ-vektorn på offset `0x7FFE–0x7FFF` är skild från `$0000` och ligger i intervallet `$C000–$FFF9`**.
3. **Kompilera Arduino-miljöerna:**
   * Om `pio` är installerat, verifiera att `step2`, `step3` och `step7` (med den nya kabeltest- respektive LED-testkoden) samt övriga `env:step1`–`env:step11` kompilerar utan varningar eller fel.
4. **Kontrollera Markdown-struktur i `docs/*.md` med ett skript:**
   * Verifiera att varje steg `step1.md`–`step13.md` innehåller:
     * Statusrutan `!!! abstract`
     * Kontrollistan med `- [ ]`
     * Övningsrutan `!!! tip "Prova själv!"`
     * Avslutningssektionen (`## Vad händer härnäst?` i Steg 1–12, sammanfattning i Steg 13)
   * Verifiera att `Schema kommer snart` inte längre förekommer någonstans i `docs/`.
   * Verifiera att alla tabeller och `!!!`/`???`-block har tomrad före/efter som krävs av Material for MkDocs.
5. **Bygg hela webbplatsen strikt:**
   * Kör `mkdocs build --strict` i repots rot och bekräfta att bygget passerar med exitkod `0` utan saknade bilder, brutna länkar eller snippet-fel.