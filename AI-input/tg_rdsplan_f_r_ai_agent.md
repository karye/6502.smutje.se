# Instruktioner & Åtgärdsplan för AI-agent — `6502.smutje.se`

## Roll och syfte
Du är en autonom utvecklingsagent med uppgift att åtgärda samtliga identifierade buggar i kodbasen (`Mega_2560_6502/`), dokumentationen (`docs/`) och projektkonfigurationen för **W65C02 8-bitarsdatorn**.

Genomför uppgifterna **fas för fas i angiven ordning** och kör verifieringskommandona efter varje fas innan du går vidare.

---

## Grundregler och begränsningar (VIKTIGT)

1. **Rör ALDRIG `legacy/` eller `KiCad/`:** Dessa mappar innehåller arkiverad gammal HTML respektive äldre CAD-filer och ska lämnas helt orörda.
2. **Rör ALDRIG `site/`:** Webbplatsen genereras automatiskt från `docs/` med Material for MkDocs.
3. **Kodblock i `docs/` är live-länkade:** Kopiera aldrig in rå C++-, Python- eller assemblerkod direkt i `docs/*.md` där PyMdown Snippets (`--8<-- "..."`) används. Ändra i källfilerna under `Mega_2560_6502/` och peka rätt med `--8<--`.
4. **Markdown-tabeller och detaljer:**
   - Alla Markdown-tabeller i `docs/*.md` **måste** ha en tomrad både före och efter tabellen.
   - Alla utfällbara block (`??? note "..."`) **måste** ha en tomrad mellan `??? note`-raden och det indenterade innehållet (4 mellanslag).
5. **Bevara berättarrösten:** Behåll projektets personliga *"jag"*-berättarröst på svenska i `docs/*.md`.
6. **Rör inte versionsnummer i `.github/workflows/ci.yml`:** Versionerna `actions/checkout@v7`, `actions/setup-python@v7` och `actions/cache@v6` är giltiga 2026-releaser och ska behållas.

---

## Fas 1: Länkskript, 6502-assembler och byggkedja (Steg 8–12)

### Bugg 1.1 — Fel binärstorlek vid EEPROM-bränning i Steg 10 (2 054 bytes istället för 32 KB)
* **Orsak:** `Mega_2560_6502/asm/program.cfg` skapar en komprimerad fil på 2 054 bytes (2 048 bytes `CODE` + 6 bytes `VECTORS`). Detta krävs av `step8.inc` och `step9.inc` som laddar programmet via `PROGMEM` i Arduino, men när samma `.bin`-fil bränns till `AT28C256` (32 KB) i Steg 10 hamnar reset-vektorn på EEPROM-offset `$0800` (CPU `$8800`) istället för `$7FFA` (CPU `$FFFA`).
* **Åtgärd:**
  1. **Behåll `Mega_2560_6502/asm/program.cfg` oförändrad** så att Steg 8 och Steg 9 fortsätter fungera med `PROGMEM`.
  2. Skapa ett nytt länkskript `Mega_2560_6502/asm/program_step10.cfg` som fyller hela 32 KB-ROM:et (`start = $8000, size = $8000, type = ro, file = %O, fill = yes, fillval = $EA;`) och placerar `CODE` från `$8000` samt `VECTORS` på `start = $FFFA` i samma minnesblock.
  3. Uppdatera `Mega_2560_6502/scripts/build_asm.py` så att skriptet utöver `.h`-filerna för Steg 8–9 även länkar `program_hello.o` mot `program_step10.cfg` till `Mega_2560_6502/asm/program_step10.bin` (exakt 32 768 bytes).
  4. Uppdatera `docs/step10.md` så att brännkommandot och exempelloggen använder `asm/program_step10.bin`.

### Bugg 1.2 — Trasig minnesmappning och EEPROM `A14`-offset i Steg 11 och Steg 12
* **Orsak A (Steg 11 krockar med Steg 8–10):** `docs/step11.md` ber användaren skriva över `asm/program.cfg` (vilket saboterar Steg 8–9) och påstår att assemblerfilen inte behöver ändras, trots att `program_hello.asm` har hårdkodat `.org $8000` och `VIA_ORB = $4000` (i Steg 11 ligger SRAM på `$4000`, VIA på `$8000` och EEPROM på `$C000`).
* **Orsak B (Kritisk EEPROM `A14`-mismatch i Steg 11 & 12):** I Steg 11 kopplas `AT28C256` pin 1 (`A14`) till `CPU A14`. När CPU:n läser `$C000–$FFFF` är `A14 = 1`, vilket innebär att EEPROM-kretsen läser sin **övre halva** (intern EEPROM-adress `$4000–$7FFF`). En 16 KB-binärfil som bränns från EEPROM-adress `$0000` hamnar i den *undre* halvan (`$0000–$3FFF`) och blir helt osynlig för CPU:n!
* **Åtgärd:**
  1. Skapa en dedikerad mapp `Mega_2560_6502/asm/step11/` med `program_step11.asm` och `program_step11.cfg` (precis som `asm/standalone/` för Steg 12):
     - I `program_step11.asm`: sätt `VIA_ORB = $8000`, `VIA_ORA = $8001`, `VIA_DDRB = $8002`, `VIA_DDRA = $8003` och starta koden på `$C000`.
  2. Konfigurera både `asm/step11/program_step11.cfg` och `asm/standalone/program_standalone.cfg` så att den utmatade `.bin`-filen för `AT28C256` blir **32 KB (`$8000` bytes)** där:
     - Första 16 KB (EEPROM `$0000–$3FFF`, motsvarande `$8000–$BFFF`) fylls med `$FF` (`fill = yes, fillval = $FF;`). Eftersom Fas 2 optimerar `upload_eeprom.py` till att hoppa över `0xFF`-sidor tar dessa 16 KB **0 sekunder** att bränna!
     - Övre 16 KB (EEPROM `$4000–$7FFF`, motsvarande CPU `$C000–$FFFF`) innehåller `CODE` vid `$C000` och `VECTORS` vid `$FFFA`.
     - *Resultat:* Hårdvarukopplingen i `step11.md` (`EEPROM A14 -> CPU A14`) fungerar direkt utan att användaren behöver skicka manuella offset-flaggor till programmeraren!
  3. Utöka `Mega_2560_6502/scripts/build_asm.py` (eller lägg till tydliga byggkommandon) så att både `step11` och `standalone` kan byggas automatiskt och verifieras.
  4. Uppdatera `docs/step11.md` och `docs/step12.md` så att de pekar på `asm/step11/program_step11.cfg` (via `--8<--`), nämner att `VIA_ORB` ändras till `$8000` och visar rätt bygg- och brännkommando.

---

## Fas 2: EEPROM-programmerare och uppladdningsskript (Steg 10–12)

### Bugg 2.1 — Ingen verklig verifiering och tusentals skräprader i seriemonitorn
* **Orsak:** `Mega_2560_6502/EEPROM_programmer/EEPROM_programmer.ino` skriver ut `V <addr> <val>` för varje byte utan att jämföra mot skriven data, och `scripts/upload_eeprom.py` dumpar bara ut alla rader rått i terminalen utan kontroll.
* **Åtgärd:**
  1. Uppdatera protokollet mellan `EEPROM_programmer.ino` och `scripts/upload_eeprom.py`:
     - Skicka sidnummer med varje skrivkommando: `'P'` + `1 byte page_index (0..127)` + `256 bytes data`.
     - Lägg till ett sidläsningskommando: `'R'` + `1 byte page_index (0..127)` varpå Arduinon läser 256 bytes från `page_index * 256` med `read_eeprom()` och skickar tillbaka de 256 råa byten över serieporten.
  2. Låt `upload_eeprom.py` utföra riktig byte-för-byte-verifiering mot källfilen i Python, räkna eventuella avvikelser, skriva ut exakt var ett fel uppstod om verifieringen misslyckas, och vid framgång skriva ut en ren sammanfattning som matchar `docs/step10.md`.

### Bugg 2.2 — Extremt långsam bränntid (~5,5 minuter för 32 KB)
* **Orsak:** `write_eeprom()` i `EEPROM_programmer.ino` kör en hårdkodad `delay(10)` för varje enskild byte (`32 768 * 10 ms = 327 s`).
* **Åtgärd:**
  1. **Hoppa över tomma `0xFF`-sidor i `upload_eeprom.py`** (om hela 256-bytessidan i `.bin`-filen bara består av `0xFF` och inte behöver skrivas — alternativt lägg till en flagga `--full` om man vill tvinga överskrivning av gammalt innehåll, eller ännu bättre: låt `write_eeprom()` i Arduinon först kolla `if (read_eeprom(addr) == data) return;` innan den bränner!).
     - *Obs!* Att i `write_eeprom()` först läsa `if (read_eeprom(addr) == data) return;` tar bara ~2 mikrosekunder per oförändrad byte och garanterar **både** att gammalt skräp på ett tidigare använt EEPROM raderas till `0xFF` där det behövs **och** att redan raderade `0xFF`-celler hoppas över blixtsnabbt!
  2. **Byt `delay(10)` mot `DATA`-polling i `write_eeprom()`:**
     - På `AT28C256` ska `/WE`-pulsen vara kort (t.ex. `digitalWrite(WE, LOW); delayMicroseconds(1); digitalWrite(WE, HIGH);` — en 10 ms låg puls håller faktiskt kretsens skrivtimer öppen i onödan!).
     - Polla därefter `read_eeprom(addr)` i en loop tills det avlästa värdet är lika med `data`, med en säkerhets-timeout på `15 ms` (`millis()`).
  3. Synka exempelloggen i `docs/step10.md` med de faktiska utskrifterna från `upload_eeprom.py`.

---

## Fas 3: Arduino C++-kod och PlatformIO (`Mega_2560_6502/`)

### Bugg 3.1 — Oåtkomlig loggning av Reset-vektorn (`$FFFC` / `$FFFD`) i Steg 7, 8, 10 och 11
* **Orsak:** I `pulse()` i `src/step7.inc`, `src/step8.inc`, `src/step10.inc` och `src/step11.inc` ligger villkoren `else if (a >= 0x8000 && rw)` respektive `else if (is_eeprom(a))` **före** `else if (a == 0xFFFC)` och `else if (a == 0xFFFD)`. Eftersom `$FFFC` och `$FFFD` är `>= 0x8000` (och ligger i EEPROM) nås aldrig utskrifterna `RESET-VEKTOR LÅG` / `RESET-VEKTOR HÖG`.
* **Åtgärd:** Flytta kontrollerna för `a == 0xFFFC` och `a == 0xFFFD` så att de utvärderas **först** i diagnostik-kedjan i `step7.inc`, `step8.inc`, `step10.inc` och `step11.inc`.

### Bugg 3.2 — Trasig manuell knappstegning i `step8.inc`, `step10.inc` och `step11.inc`
* **Orsak:**
  - I `step8.inc` påstår kommentaren vid `loop()` att manuell stegning sker via knappar, men funktionen innehåller bara `pulse();`.
  - I `step10.inc` och `step11.inc` läses `BTN_CLK` och `BTN_INSTR` av i `loop()`, men längst ner i `loop()` anropas `pulse();` ovillkorligt, vilket gör att klockan aldrig stannar.
* **Åtgärd:** Inför en `bool free_run = true;` i `step8.inc`, `step10.inc` och `step11.inc`:
  - Vid uppstart är `free_run = true` så att datorn direkt initierar LCD:n och visar text utan att användaren behöver trycka tusen gånger på en knapp.
  - Så fort användaren trycker på `BTN_CLK` eller `BTN_INSTR` sätts `free_run = false;` (skriv ut t.ex. `"Manuell stegning aktiverad"` en gång i seriemonitorn) och programmet stegar exakt en klockcykel (`BTN_CLK`) eller en instruktion till nästa `SYNC` (`BTN_INSTR`). `pulse()` i slutet av `loop()` körs endast `if (free_run) pulse();`.

### Bugg 3.3 — Inkonsekventa LCD-texter (16x2 vs 20x4) mellan kod och dokumentation
* **Orsak:** Dokumentationen anger genomgående en `16x2` LCD-display, men `asm/program_hello.asm` skriver strängar på upp till 20 tecken (`"=== 6502 VIA LCD ==="`, `"Hello from W65C02!"` som klipps av vid 16 tecken) plus rad 3 och 4, medan `src/step7.inc` skriver helt andra strängar (`"W65C02 VIA LCD"` och `"smutje.se W65C02"`).
* **Åtgärd:**
  1. Säkerställ att rad 1 och rad 2 i `src/step7.inc`, `asm/program_hello.asm` och `asm/step11/program_step11.asm` använder **samma strängar** och att båda är **högst 16 tecken långa** (t.ex. `"= 6502 VIA LCD ="` [16 tecken] och `"Hello, W65C02S!"` [15 tecken]). Om rad 3–4 behålls i `.asm`-filen för 20x4-skärmar, kommentera tydligt i koden att rad 3–4 enbart syns på 20x4-displayer.
  2. Uppdatera LCD-exempelrutorna i `docs/step7.md`, `docs/step8.md`, `docs/step10.md` och `docs/step11.md` så att de visar exakt samma strängar som koden skriver ut.

### Bugg 3.4 — Städa `Mega_2560_6502/platformio.ini`
* **Åtgärd:**
  1. Ta bort `lib_deps = LiquidCrystal` från `env:step7`, `env:step8`, `env:step9` och `env:megaatmega2560` (från och med Steg 7 styrs LCD:n av 6502 via VIA, inte av Arduino).
  2. Standardisera `build_src_filter = +<*> -<*.asm>` på alla miljöer från `step7` och uppåt så att AVR-kompilatorn aldrig försöker kompilera 6502-assembler.

---

## Fas 4: Hårdvarutiming — `PHI2`-synkronisering av 62256 SRAM (Steg 9–12)

### Bugg 4.1 — Risk för minneskorruption i SRAM vid 1 MHz p.g.a. ogrindad `/WE`
* **Orsak:** På W65C02S är adressbussen under omställning medan `PHI2` är LÅG. Om CPU:ns `R/W` kopplas direkt till `62256 /WE` samtidigt som `/CE` enbart beror på `A15` (och `A14`) riskerar det snabba SRAM-chippet (55–70 ns) att utföra falska skrivningar till övergående adresser innan `PHI2` går HÖG — särskilt vid **1 MHz kristallklocka i Steg 12**.
* **Viktig kontext:** I Steg 11 och Steg 12 används bara **1 av 4** NAND-grindar i `74HC00` (`U4A` för EEPROM `/CE`), vilket lämnar **3 NAND-grindar lediga** — och varken `step11.md` eller `step12.md` har låsta PNG-kopplingsscheman ännu!
* **Åtgärd:**
  1. **I `docs/step9.md`:** Ändra inte PNG-schemat, men lägg till en kort pedagogisk notis (`??? info` eller `!!! note`) under kopplingarna som förklarar att direktkoppling av `R/W` till `/WE` fungerar vid Arduinons långsamma 500 Hz-klocka, men att en riktig 1 MHz-buss kräver att skrivsignalen synkroniseras med `PHI2` (vilket införs när grindar frigörs i Steg 11).
  2. **I `docs/step11.md` (och verifiera att det hänger med till `docs/step12.md`):** Använd två av de lediga NAND-grindarna i `74HC00` (`U4B` och `U4C`) för att generera en klocksynkroniserad skrivsignal till SRAM `/WE` (pin 27):
     - `U4B` (pin 4 & 5 sammankopplade till CPU `R/W`, utgång pin 6): fungerar som inverterare -> ger `NOT(R/W)` (HÖG vid skrivning).
     - `U4C` (pin 9 till `U4B` pin 6 `NOT(R/W)`, pin 10 till CPU `PHI2`, utgång pin 8): kopplas till **SRAM `/WE` (pin 27)**.
     - Uppdatera kopplingstabellerna och brödtexten i `docs/step11.md` (där det nu blir *tre* använda grindar i samma enda `74HC00`-chip istället för en, utan några nya komponenter!) och förklara *varför*: SRAM `/WE` går nu LÅG **endast** när `R/W = LÅG` **och** `PHI2 = HÖG`, vilket gör minnet 100 % stabilt inför 1 MHz-hoppet i Steg 12.

---

## Fas 5: Dokumentationsbuggar (`docs/*.md`) och Repo-hygien

### Bugg 5.1 — Felaktiga `--8<--` kodinkluderingsvägar i 9 av 11 stegfiler
* **Orsak:** `step2.md`–`step9.md` samt `step11.md` inkluderar alla `Mega_2560_6502/src/step1.inc`.
* **Åtgärd:** Rätta `--8<--`-raderna så att varje steg inkluderar sin egen fil:
  - `docs/step2.md` -> `--8<-- "Mega_2560_6502/src/step2.inc"`
  - `docs/step3.md` -> `--8<-- "Mega_2560_6502/src/step3.inc"`
  - `docs/step4.md` -> `--8<-- "Mega_2560_6502/src/step4.inc"`
  - `docs/step5.md` -> `--8<-- "Mega_2560_6502/src/step5.inc"`
  - `docs/step6.md` -> `--8<-- "Mega_2560_6502/src/step6.inc"`
  - `docs/step7.md` -> `--8<-- "Mega_2560_6502/src/step7.inc"`
  - `docs/step8.md` -> `--8<-- "Mega_2560_6502/src/step8.inc"`
  - `docs/step9.md` -> `--8<-- "Mega_2560_6502/src/step9.inc"`
  - `docs/step11.md` -> `--8<-- "Mega_2560_6502/src/step11.inc"`

### Bugg 5.2 — Faktafel i brödtexten
* **`docs/step11.md`:** Ingressen och Mål-avsnittet säger två gånger *"RAM längst ner, ROM i mitten och I/O högst upp"*. Ändra båda till **"RAM längst ner, I/O i mitten och ROM högst upp"** (`$0000–$7FFF` SRAM, `$8000–$BFFF` VIA I/O, `$C000–$FFFF` EEPROM ROM).
* **`docs/step7.md` & `docs/step9.md`:** Brödtexten påstår att `is_via()` returnerar `true` enbart för `$4000–$400F`. Ändra så att texten matchar koden och hårdvaruavkodningen: `is_via()` returnerar `true` för hela fönstret `$4000–$7FFF` (där VIA-kretsens 16 register speglas) så att Arduino aldrig krockar på bussen inom VIA:ns avkodade område.
* **`docs/step1.md`:** Komponenttabellen anger `5 | 10 kΩ motstånd (pull-up: RDY, IRQB, NMIB, SOB)` (bara 4 signaler uppräknade). Lägg till `BE` i parentesen så att alla 5 pull-up-motstånd stämmer med kopplingstabellen.
* **`docs/step4.md`:**
  1. Ändra `(t.ex. 4 cykler för en NOP)` till `(t.ex. 2 cykler för en NOP)` eftersom `NOP` (`$EA`) på W65C02S tar 2 klockcykler.
  2. Under *"Exempel på körning"* står *"Efter uppladdning händer ingenting — CPU:n är i reset."* Ändra detta till att CPU:n precis har avslutat sin 5-cyklers reset-sekvens i `setup()` och nu står pausad med stillastående klocka i väntan på första knapptrycket.
* **`docs/step7.md`:** Under *"Nya komponenter"* listas `LCD 16x2` som ny komponent trots att den infördes i Steg 5. Förtydliga i tabellens notkolumn att det är samma LCD från Steg 5 som nu flyttas från Arduino till VIA.

### Bugg 5.3 — Trasig HTML, Markdown-syntax och språkmissar
1. **Felaktig stängningstagg i minneskartor (`docs/step6.md`, `step7.md`, `step8.md`, `step9.md`):**
   Byt `<span style="color:#6b7280">$FFFA</small>` mot `<span style="color:#6b7280">$FFFA</span>`.
2. **Trasig länk i `docs/step8.md`:**
   Byt `[cc65.github.io (Windows)` mot `[cc65.github.io](https://cc65.github.io) (Windows)`.
3. **Trasig fotnotsrad i sanningstabellen i `docs/step11.md`:**
   Flytta ut den långa förklaringsraden `| VIA: CS1 = A15 ... | | | | | | |` ur själva Markdown-tabellen och lägg den som ett vanligt textstycke med en tomrad under tabellen.
4. **Saknade tomrader vid `??? note`-block:**
   - I `docs/step9.md`: lägg till en tomrad före `??? note "📦 Kopplingar — SRAM"`.
   - I `docs/step10.md`: lägg till en tomrad mellan `??? note "📦 Datorns Arduino — step10.inc · 124 rader"` och det indenterade ```` ```cpp ````-blocket (uppdatera eller ta även bort det hårdkodade radantalet `· 124 rader` så det inte blir inaktuellt).
   - Kontrollera samtliga `docs/*.md` med ett skript så att alla tabeller och `???`-block omges av korrekta tomrader.
5. **Fel språktaggar på kodblock:**
   - `docs/step2.md`: Byt ```` ```asm ```` till ```` ```cpp ```` runt `uint16_t addr = (PINF << 0) | (PINK << 8);`.
   - `docs/step5.md`: Byt ```` ```text title="Terminal" ```` till ```` ```cpp ```` runt `LiquidCrystal lcd(...)`.
6. **Saknad fetstil i `docs/begrepp.md`:**
   Under `## Bygget`, formatera `**Kopplingsdäck**` och `**Kopplingstråd**` med fetstil precis som alla övriga uppslagsord i filen.
7. **Stavfel och oredigerade pronomen i `docs/step1.md`–`step12.md`:**
   - `docs/step1.md`: `ETt hjärtslag` -> `Ett hjärtslag`
   - `docs/step5.md`: `en laptopen` -> `en laptop`, `om man display har rak ordning` -> `om displayen har rak ordning`
   - `docs/step6.md`: `Minneskatar` -> `Minneskartan`
   - `docs/step12.md`: `Kryssaloscillatorn` -> `Kristalloscillatorn`, `Ingen seriemonitorn längre` -> `Ingen seriemonitor längre`
   - Gå igenom alla `"Så här felsöker man"`-avsnitt i `docs/step1.md`–`docs/step12.md` där automatisk sök-och-ersätt lämnat liten bokstav efter punkt eller frågetecken (`. man ` / `? man `) och rätta till stor bokstav `Man` (eller konsekvent `jag`-form där meningen börjar med *"Ser jag..."*).

### Bugg 5.4 — `.gitignore` och `README.md`
1. Uppdatera `.gitignore` i repots rot så att den ignorerar:
   - `.venv/`
   - `site/`
   - `__pycache__/`
   - `Mega_2560_6502/asm/**/*.o`
   - `Mega_2560_6502/asm/**/*.bin`
2. Synka `README.md` i roten så att eventuella ändrade sökvägar/skriptnamn (t.ex. `program_step10.bin` / `asm/step11/`) och SRAM `/WE`-avkodningen i Steg 11 stämmer överens med `docs/`.

---

## Fas 6: Slutverifiering (Definition of Done)

Innan du avslutar ditt arbete ska du köra och verifiera följande kontroller utan fel:

1. **Verifiera 6502-assemblering och binärstorlekar:**
   - Kör `ca65` och `ld65` på samtliga `.asm`-filer (`program_hello.asm`, `program_fib.asm`, `step11/program_step11.asm`, `standalone/program_standalone.asm`).
   - Bekräfta med Python eller `stat` att:
     - `program_hello.bin` och `program_fib.bin` (för Steg 8–9 `PROGMEM`) är `2054` bytes.
     - `program_step10.bin`, `program_step11.bin` och `program_standalone.bin` (för `AT28C256` EEPROM i Steg 10–12) är exakt `32768` bytes och att de 6 sista byten på offset `0x7FFA–0x7FFF` innehåller giltig reset-vektor (`$8000` för Steg 10, `$C000` för Steg 11–12).
2. **Verifiera PlatformIO-kompilering (om `pio` finns i miljön):**
   - Kompilera samtliga miljöer `pio run -e step1` till och med `pio run -e step11` i `Mega_2560_6502/` med 0 kompileringsfel.
3. **Verifiera dokumentationsbygget och länkar:**
   - Kör `grep -rn "step1.inc" docs/` och bekräfta att **endast** `docs/step1.md` matchar.
   - Kör `grep -rn "</small>" docs/` och bekräfta **0** träffar på felmatchade `<span>`-taggar.
   - Kör `mkdocs build --strict` i repots rot och bekräfta att sajten byggs helt utan fel eller brutna referenser.