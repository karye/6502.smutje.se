# W65C02 8-bitarsdator

<p><a class="md-button md-button--primary" href="assets/simulator/simulator.html" target="_blank" rel="noopener">Öppna kopplingsdäckssimulatorn (ny flik)</a></p>

## En hembyggd dator från grunden

Jag har länge drömt om att bygga en riktig dator från grunden. Inte en emulator i mjukvara, inte en Raspberry Pi eller Arduino som kör Linux — utan en riktig 8-bitarsprocessor med minne och I/O på ett kopplingsdäck. För detta ändamål har jag valt **W65C02S** — en modern variant av den klassiska **MOS 6502**-processorn från 1975. Den är enkel, robust och lätt att förstå.

## En Arduino som startmotor

En **6502**-dator från 1970-talet behövde ROM och RAM som fysiska chips — och för att testa ett nytt program fick man bränna ett nytt EPROM, en process som tog 20 minuter per försök. Här använder jag en **Arduino Mega 2560** som startmotor: den står för klocka, minne och diagnostik i början, så att jag kan fokusera på processorn och se varje signal på kopplingsdäcket. 

Steg för steg ersätter jag Arduinons uppgifter med riktiga kretsar. **SRAM**-chippet tar över minnet, **EEPROM**:et tar över programkoden, **VIA**-kretsen tar över I/O till LCD-displayen. 

Det här är inte en emulator i mjukvara — processorn kör på riktigt, med riktiga elektriska signaler. Allt jag lär mig om 6502:ans instruktionsuppsättning, timing och bussprotokoll gäller på riktigt. 

## Hur det hänger ihop

Så här pratar de olika kretsarna med varandra. CPU:n i mitten, adressbussen åt ena hållet och databussen åt det andra. Arduino är startmotorn — streckad, eftersom den fasas ut steg för steg.
![Översikt över 6502-datorn](pinouts/oversikt.svg)

## Hur fungerar en 6502-processor?

### Två bussar — adress och data

Processorn har två uppsättningar ledningar ut till världen. Den första är adressbussen — 16 ledningar som tillsammans bildar ett tal mellan 0 och 65 535. Det talet är en minnesadress: *"jag vill läsa från adress 32 768"*, eller i hexadecimalt: `$8000`. Processorn lägger ut adressen på stiften A0–A15 och alla kretsar på bussen ser den samtidigt.

Den andra uppsättningen är databussen — 8 ledningar. Här kommer svaret tillbaka. När processorn vill läsa från en adress lägger den ut adressen, sätter R/W-signalen till HÖG (Read), och väntar. Den krets som känner igen adressen — i början Arduino, senare SRAM, EEPROM eller VIA — lägger ut rätt byte på databussen. Processorn läser av den och går vidare till nästa instruktion.

### Så jobbar processorn — cykel för cykel

Allt som processorn gör sker i takt med en klocksignal (**PHI2**). I varje enskild klockcykel sker ett strikt samspel mellan processorn och minnet över bussarna. 

Här är ett konkret exempel i tre cykler på hur processorn först hämtar instruktionen `LDA #$42` (ladda talet 42 i ackumulatorn) och därefter sparar det i minnet med `STA $0200`:

#### Cykel 1 — Hämta instruktion (Opcode fetch)

I den första cykeln hämtar processorn själva ordern (opkoden) från programminnet. Detta sker i två tydliga faser i takt med klocksignalens två halvor:

**Fas 1A — Adressering (Klockan LÅG):**

När klockan går LÅG lägger processorn ut adressen `$8000` på adressbussen och sätter **R/W** till HÖG (läs) samt **SYNC = 1**. Databussen är ännu tyst medan minnet söker fram adressen:

![Cykel 1, Fas A: Adressering](pinouts/cpu-cykel-1a.svg)

**Fas 1B — Svar från minnet (Klockan HÖG):**

När klockan slår om till HÖG aktiverar minnet sina datastift och driver ut opkoden `$A9` på databussen. Vid klockcykelns slut klockas byten in i CPU:n, som nu förstår ordern: *"Ladda A-registret med nästa byte"*:

![Cykel 1, Fas B: Datahämtning](pinouts/cpu-cykel-1b.svg)

#### Cykel 2 — Hämta data (Operand fetch)

I nästa cykel hämtar processorn det värde som instruktionen behöver (operanden). Även detta sker i två faser:

**Fas 2A — Adressering (Klockan LÅG):**

Processorn stegar fram programräknaren till `$8001` och lägger ut adressen på adressbussen. **R/W** är fortfarande HÖG (läs) och **SYNC** slår om till LÅG (eftersom detta är data, inte en ny instruktion). Databussen väntar:

![Cykel 2, Fas A: Adressering](pinouts/cpu-cykel-2a.svg)

**Fas 2B — Svar från minnet och lagring i A (Klockan HÖG):**

Minnet lägger ut operanden `$42` på databussen. Vid cykelns slut läser processorn av databen D0–D7 och sparar värdet i sitt interna ackumulatorregister (**A = $42**). Instruktionen `LDA #$42` är nu helt klar:

![Cykel 2, Fas B: Datahämtning](pinouts/cpu-cykel-2b.svg)

#### Cykel 3 — Skriva till minne (Store)

Nu körs nästa instruktion: `STA $0200` (spara ackumulatorns värde till minnesadress `$0200` i RAM). 

Här finns en viktig skillnad mot läsning: vid skrivning behöver processorn inte vänta på något svar från minnet. Processorn kontrollerar hela bussen och skickar **adress**, **skrivsignal** och **data** samtidigt i ett enda sammanhängande flöde:

![Cykel 3: Skrivning till minne](pinouts/cpu-cykel-3.svg)

1. **Processorn** lägger ut måladressen `$0200` på adressbussen och sänker **R/W** till LÅG (skrivläge).
2. **Processorn** kopplar om sina egna datastift till utgångar och driver själv ut värdet `$42` (från A-registret) på databussen.
3. **RAM-minnet** känner av skrivsignalen på sitt skrivstift (`/WE`) och sparar byten `$42` direkt i minnescell `$0200`. Instruktionen `STA $0200` är klar!

### Arduino emulerar ram och rom

En **6502**-dator från 1970-talet hade ROM och RAM som fysiska chips. Varje gång man vill testa ett nytt program får man bränna ett nytt EPROM under UV-ljus — en process som tar 20 minuter per försök. Arduino vänder på det här: jag laddar upp ett nytt program på två sekunder över USB. Arduino läser av processorns adressbuss, slår upp rätt byte i sin interna array, och lägger ut den på databussen — allt inom samma klockcykel. 

Detta är inte en emulator i mjukvara — processorn kör på riktigt, med riktiga elektriska signaler. Arduinon är bara minnet. Det betyder att allt jag lär mig om 6502:ans instruktionsuppsättning, timing och bussprotokoll gäller på riktigt. Jag kan ta bort Arduino och ersätta den med ett EEPROM och ett SRAM-chip — och datorn fungerar precis likadant. 

### Arduino läser adressbussen

**Arduino Mega 2560** har 54 digitala I/O-pinnar — nästan tillräckligt för att täcka 16 adresslinjer + 8 datalinjer + kontrollsignaler. Men den har också något bättre: portregister. Istället för att läsa en pinne i taget med `digitalRead()` (långsamt!) läser jag hela 8-bitarsportar på en gång: 

- PORTF — 8 bitar, läser CPU:ns A0–A7 i en enda maskininstruktion
- PORTK — 8 bitar, läser CPU:ns A8–A15
- PORTA — 8 bitar, driver databussen D0–D7 (eller går tri-state)

Tre registerläsningar, en villkorssats, och jag vet exakt vad processorn vill göra — redo att svara inom samma klockcykel. 

## Arduino-kod

Arduino-koden fungerar som datorns "startmotor" och minnesemulator. Mjukvaran är uppbyggd kring tre grundläggande funktioner med tydliga roller:

![Översikt över funktionerna i Arduino-koden: setup, loop och pulse](pinouts/arduino-funktioner.svg)

1. **`setup()` — Initiering (körs 1 gång vid start):** Ställer in I/O-portar, laddar programmet och reset-vektorn i minnet samt startar 6502-processorn.
2. **`loop()` — Huvudloop (snurrar för evigt):** Håller klocktakten (500 Hz eller manuell knappstegning) och anropar `pulse()` om och om igen.
3. **`pulse()` — Klockpuls & minnesemulering (en cykel):** Genererar klocksignalen (PHI2), läser CPU:ns adressbuss, svarar med rätt byte på databussen (PORTA) och loggar resultatet till seriemonitorn.

## Resan i 13 steg — vad jag bygger och lär mig

Hela resan från en blinkande lysdiod till en fristående 1 MHz-dator med hårdvaruavbrott. Varje steg bygger vidare på det förra och avvecklar successivt Arduinons roll som startmotor.

| Steg | Fokus | Ny hårdvara | Vad du lär dig |
|---|---|---|---|
| Steg 1 | Ström och klocka | W65C02S, LED, motstånd, 100 nF | Statisk CMOS, pull-up-motstånd, avkoppling, 1 Hz klockpuls |
| Steg 2 | Adressbuss och reset | 17 kopplingstrådar | 16-bitars adressrymd, hexadecimala adresser, reset-vektorn `$FFFC`/`$FFFD`, Arduinons portregister |
| Steg 3 | Databuss och minne | 8 × 100 Ω motstånd, 1 tråd | Dubbelriktad databuss, `R/W`, tri-state, minnesemulering, `NOP` (`$EA`) + automatisk kabeltest |
| Steg 4 | Manuell stegning | 2 tryckknappar, 1 tråd | `SYNC`-signalen, skillnaden mellan klockcykel och instruktion, kontaktstuds (debounce) |
| Steg 5 | LCD-display | LCD 16×2, 10 kΩ pot, 220 Ω | HD44780 i 4-bitarsläge, fristående buss-debugger på kopplingsdäcket |
| Steg 6 | Eget 6502-program | Ingen ny hårdvara | Maskinkod (opcode + operand), little-endian, X-registret, minnesskrivning (`STX`) |
| Steg 7 | VIA + LCD, styrd av 6502 | W65C22 VIA, 74HC00, 100 nF | Minnesmappad I/O, datariktningsregister (`DDR`), adressavkodning med NAND, 8-bitars LCD-styrning |
| Steg 8 | Assembler med ca65 | Endast mjukvara: `cc65` | Riktig 6502-assembler, labels, subrutiner (`JSR`/`RTS`), stacken, automatisk byggkedja i PlatformIO |
| Steg 9 | Riktigt RAM (62256) | 62256 SRAM, 100 nF | Fysiskt arbetsminne, zero page (`$00–$FF`), carry-aritmetik (`ADC`/`SBC`), Fibonacci i 8 bitar |
| Steg 10 | EEPROM som ROM | AT28C256 EEPROM, 100 nF | Icke-flyktigt ROM, EEPROM-bränning och sidverifiering över serieporten |
| Steg 11 | Städad adressrymd | Omkoppling, inga nya kretsar | Klassisk 64 KB-minneskarta (32 KB RAM, 16 KB I/O, 16 KB ROM) + `PHI2`-synkroniserad skrivsignal |
| Steg 12 | Fristående klocka | 16 MHz-oscillator, 74HC393, RC-reset | Frekvensdelning (÷16 → 1 MHz), power-on-reset med RC-krets, mjukvaru-delays vid 1 MHz |
| Steg 13 | Knappar och avbrott (`/IRQ`) | Återanvänder 2 knappar + 2 × 10 kΩ | Hårdvaruavbrott (`/IRQ`), interrupt service routine (ISR), `CLI`/`RTI`, interaktiv dator |

## Inköpslista (BOM) — allt du behöver

Här är en samlad inköpslista för hela bygget. Den viktigaste förenklingen jämfört med äldre varianter av projektet är att det bara behövs **en enda 74HC00**: i Steg 10 återanvänds den befintliga `NOT A15`-signalen från pin 3, och i Steg 11–13 används tre av chippets fyra grindar.

!!! tip "Har du redan en Arduino Mega 2560?"

    Det går utmärkt att klara hela projektet med **en** Arduino Mega 2560. En extra Arduino gör EEPROM-bränningen i Steg 10–13 smidigare, men du kan också flytta över din Arduino till ett litet programmeringskopplingsdäck när EEPROM:et ska brännas.

### Integrerade kretsar och moduler

| Antal | Komponent | Används i |
|---|---|---|
| 1 | W65C02S (DIP-40) | Steg 1–13 |
| 1 | W65C22S VIA (DIP-40) | Steg 7–13 |
| 1 | 62256 SRAM, 32 KB (DIP-28) | Steg 9–13 |
| 1 | AT28C256 EEPROM, 32 KB (DIP-28) | Steg 10–13 |
| 1 | 74HC00, quad NAND (DIP-14) | Steg 7–13 |
| 1 | 74HC393, dubbel 4-bitars ripple-räknare (DIP-14) | Steg 12–13 |
| 1 | 16 MHz kristalloscillator, DIL-14, 5 V | Steg 12–13 |
| 1 | LCD 16×2 med HD44780, 5 V | Steg 5–13 |
| 1 | Arduino Mega 2560 | Steg 1–11 (startmotor) |
| 0–1 | Arduino Mega 2560 (extra, valfritt) | Steg 10–13 (EEPROM-programmerare) |

### Motstånd, kondensatorer och knappar

| Antal | Komponent | Används till |
|---|---|---|
| 8 | 100 Ω motstånd | Databuss-skydd `D0–D7` |
| 2 | 220 Ω motstånd | Klock-LED och LCD-bakgrundsbelysning |
| 8 | 10 kΩ motstånd | 5 CPU pull-ups (`RDY`, `/IRQ`, `/NMI`, `BE`, `/SO`) + reset pull-up + 2 VIA-knappar i Steg 13 |
| 1 | 10 kΩ trimpotentiometer | LCD-kontrast |
| 1 | Röd lysdiod | Klockindikering |
| 6 | 100 nF keramiska kondensatorer | Avkoppling, cirka en per IC + marginal |
| 2 | 10 µF elektrolytkondensatorer | Strömskena + reset-RC i Steg 12 |
| 3 | Taktila tryckknappar för kopplingsdäck | Klocksteg, instruktionssteg och reset |

### Kopplingsdäck, kablage och ström

| Antal | Komponent | Not |
|---|---|---|
| 3–4 | Fullstora kopplingsdäck, 830 hål (t.ex. BB830) | Se kvarterskartan i Steg 1 |
| 1 sats | Solid kopplingstråd 22 AWG / 0,6 mm i minst 5 färger | Röd, svart, gul/orange, blå, grön/vit |
| 1 sats | Dupont-kablar hane–hane | Från kopplingsdäck till Arduino Mega |
| 1 | 9–12 V DC-nätadapter med centerpositiv 2,1 mm barrelplugg | Till Arduino Mega |
| 1 | 5 V reglerad matning | För fristående drift i Steg 12–13 |

## Verktyg och programvara

### Fysiska verktyg

- En enkel **digital multimeter** för att mäta 5 V och kontinuitet.
- Avbitare och skaltång om du kapar egen 22 AWG-tråd.
- En liten plattång eller IC-utdragare för att flytta AT28C256 i Steg 10–13 utan att böja benen.

### Programvara

Allt är gratis och plattformsoberoende:

1. **VS Code** med tillägget **PlatformIO IDE** — kompilerar och laddar upp Arduino-koden i Steg 1–11.
2. **Python 3** med paketet `pyserial` (`pip install pyserial`) — används för EEPROM-uppladdning i Steg 10–13.
3. **cc65** (`ca65` och `ld65`) — 6502-assembler och länkare som används från Steg 8 och framåt.

```bash
# Linux (Debian/Ubuntu)
sudo apt install cc65

# macOS
brew install cc65
```

Windows-binärer finns på [cc65.github.io](https://cc65.github.io).
