# Fristående klocka

<p><a class="md-button" href="assets/simulator/simulator.html?steg=12" target="_blank" rel="noopener">Öppna Steg 12 i simulatorn (ny flik)</a></p>

Det sista som påminner om Arduinon är klockan. Nu byter jag ut den mot en riktig kristalloscillator.

## Mål

Sedan steg 10 levererar EEPROM:et programmet och SRAM:et minnet — men Arduinon har fortfarande skött *klockan*. Nu kopplar jag in en riktig klockgenerator: en 16 MHz-oscillator vars frekvens jag delar ner med en **74HC393** till **1 MHz**. En enkel RC-krets sköter reset.

När det här steget är klart kan jag koppla bort Arduinon helt. Slå på strömmen och datorn startar på egen hand — programmet ur EEPROM:en, minnet i SRAM:en, texten på LCD:n. En riktig, fristående 6502-dator.

Hastigheten förändrar en sak: vid **1 MHz** tar varje instruktion bara några mikrosekunder, och LCD:n hinner inte med om programmet inte själv väntar. Därför lär jag mig också *tidshantering* — delay-subrutiner som ger displayen de pauser den kräver.

**1 MHz** är samma fart som original-Apple II:n — snabbt nog att kännas som en riktig dator, långsamt nog att följa med i vad som händer.

!!! abstract "Datorns arkitektur i detta steg"

    **CPU:** W65C02S (Äkta) · **RAM:** 62256 SRAM (Äkta) · **I/O:** W65C22 VIA + LCD (Äkta) · **ROM:** AT28C256 (Äkta) · **Klocka & reset:** 1 MHz kristall + RC (Äkta — 100 % fristående!)

## Nya komponenter

| Antal | Komponent | Används till |
|---|---|---|
| 1 | 16 MHz-oscillator (DIL-14, 5V) | Klockans källa — ren 16 MHz fyrkantsvåg direkt på utgången |
| 1 | 74HC393 (dubbel 4-bitars ripple-räknare, DIP-14) | Delar 16 MHz → 1 MHz (÷16) för `PHI2` |
| 1 | Tryckknapp | Manuell reset |
| 1 | 10 µF elektrolytisk kondensator | Reset-RC — håller `/RESET` låg en stund vid start |
| 1 | 10 kΩ motstånd | Pull-up till `/RESET` |
| 1 | 100 nF keramisk kondensator | Avkoppling vid 74HC393:ns VCC/GND |

## Kopplingsschema

Schemat visar klockkedjan: oscillatorn längst till vänster, **74HC393**:an i mitten som delare, och `PHI2` ut till CPU:n. Resten av datorn (SRAM, VIA, EEPROM) är oförändrad från steg 11.

![Steg 12 — Klockdelare (1 MHz) och RC-reset](pinouts/steg12-klocka-reset.svg)

## Klockkedjan — från 16 MHz till 1 MHz

En oscillator är en komplett klockkrets i en kapsel: kristallen och förstärkaren sitter inbyggda, och utgången ger en ren fyrkantsvåg direkt — inget att bygga runt. 16 MHz är för snabbt för **W65C02S** (max 14 MHz), så jag delar ner frekvensen med en **74HC393**.

**74HC393**:an innehåller *två* oberoende 4-bitars räknare. Varje steg halverar frekvensen, och alla utgångar har 50% arbetscykel — perfekt för `PHI2`:

| Utgång | Delning | Frekvens | Användning |
|---|---|---|---|
| 1Q0 (pin 3) | ÷2 | 8 MHz | Snabbast som är säker — men LCD-timing kräver många delay-loopar |
| 1Q1 (pin 4) | ÷4 | 4 MHz | Mellanfart |
| 1Q2 (pin 5) | ÷8 | 2 MHz | Mellanfart |
| 1Q3 (pin 6) | ÷16 | 1 MHz | Jag använder denna — klassisk 6502-fart, snäll mot LCD:n |

## 74HC393 — pinout

Två oberoende 4-bitars ripple-räknare (1 och 2). `1Q3` är den utgång jag använder — 16 MHz ÷16 = 1 MHz till `PHI2`.
![74HC393 pinout](pinouts/74hc393.svg)

## Kopplingar

Tre små kretsar att koppla: oscillatorn, delaren och reset-kretsen. Allt annat — ström, bussar, SRAM, VIA, EEPROM — är oförändrat från steg 11. Det betyder bland annat att SRAM:ns `/WE` fortfarande är klocksynkroniserad via U4B och U4C i 74HC00 (LÅG endast när `R/W`=LÅG och `PHI2`=HÖG), vilket är precis vad som behövs nu när klockan går i 1 MHz.

### Kristalloscillatorn — 16 MHz

Här är kopplingarna för 16 MHz-oscillatorn. Den har inbyggd kristall och förstärkare, och utgången ger en ren fyrkantsvåg direkt.

??? note "📦 Kopplingar — 16 MHz-oscillator"

    | Pin | Signal | Kopplas till | Varför |
    |---|---|---|---|
    | 14 | `VCC` | +5V | Strömmatning — glöm inte 100 nF avkoppling |
    | 7 | `GND` | GND | Systemjord |
    | 8 | `OUT` | 74HC393 pin 1 (`1CLK`) | 16 MHz fyrkantsvåg till räknaren |
    | 1 | `ENA` | — (lämnas oansluten) | Enable — de flesta moduler kör alltid |

### 74HC393 — frekvensdelare

Här är kopplingarna för 74HC393:an som delar ner **16 MHz → 1 MHz**. Jag använder bara den ena räknaren (1) och utgången `1Q3` (pin 6) till CPU:n.

??? note "📦 Kopplingar — 74HC393"

    | Pin | Signal | Kopplas till | Varför |
    |---|---|---|---|
    | 1 | `1CLK` | Oscillatorns ut (pin 8) | 16 MHz in — räknaren tickar på varje fallande flank |
    | 2 | `1MR` | GND | Master reset — LÅG = räknaren räknar |
    | 6 | `1Q3` | CPU `PHI2` (pin 37) | 16 MHz ÷16 = 1 MHz — datorns nya hjärtslag |
    | 14 | `VCC` | +5V | Strömmatning — 100 nF avkoppling till GND |
    | 7 | `GND` | GND | Systemjord |

### Reset-RC — start utan Arduino

För att datorn ska starta på egen hand behövs en enkel RC-krets som håller `/RESET` låg en stund när strömmen slås på. En tryckknapp ger möjlighet till manuell reset.

??? note "📦 Kopplingar — reset-RC"

    | Komponent | Kopplas till | Varför |
    |---|---|---|
    | 10 kΩ | +5V → CPU `/RESET` (pin 40) | Pull-up — håller `/RESET` HÖG i drift |
    | 10 µF | CPU `/RESET` → GND | Laddas långsamt vid start → `/RESET` hålls LÅG några ms, sedan HÖG |
    | Knapp | CPU `/RESET` → GND | Manuell reset — tryck så startar datorn om |

## Programmet — nu med tidshantering

Programmet är samma LCD-hello som tidigare, men med en viktig skillnad: vid **1 MHz** tar en instruktion bara ~2–3 µs, och **HD44780**-displayen kräver pauser mellan kommandon (klartext-rensning tar t.ex. 1,64 ms). Förut, vid 500 Hz, hanns allt med av sig själv — nu måste 6502-programmet *självt* vänta.

Lösningen är en `delay_ms`-subrutin med nästlade loopar. Varje varv i den inre loopen tar ~4 cykler ≈ 4 µs; 250 varv ≈ 1 ms. `lcd_cmd` väntar ~2 ms efter varje kommando, `lcd_data` ~1 ms efter varje tecken. Displayen får alltid den paus den behöver.

VIA:n ligger kvar på samma adresser som i steg 11: `VIA_ORB = $8000`, `VIA_ORA = $8001`, `VIA_DDRB = $8002` och `VIA_DDRA = $8003`. Koden startar på `$C000` i EEPROM:ens övre halva.

??? note "📦 Programmet"

    ```asm
    --8<-- "Mega_2560_6502/asm/standalone/program_standalone.asm"
    ```

Länkskriptet i steg 12 använder samma 32 KB-layout som steg 11 — den undre halvan fylls med `$FF` och koden placeras i den övre halvan från `$C000`. Här är steg 11:s länkskript som referens:

??? note "📦 Länkskriptet från steg 11 — program_step11.cfg"

    ```cfg
    --8<-- "Mega_2560_6502/asm/step11/program_step11.cfg"
    ```

Programmet byggs med ca65 + ld65 och bränns om i EEPROM:en med steg 10-programmeraren:

``` text title="Terminal"
cd Mega_2560_6502
ca65 -o asm/standalone/program_standalone.o asm/standalone/program_standalone.asm
ld65 -C asm/standalone/program_standalone.cfg -o asm/standalone/program_standalone.bin asm/standalone/program_standalone.o
python3 scripts/upload_eeprom.py asm/standalone/program_standalone.bin /dev/ttyACM1
```

Binären är 32 768 bytes: de första 16 KB (EEPROM `$0000`–`$3FFF`, CPU `$8000`–`$BFFF`) är fyllda med `$FF` och hoppas över automatiskt av `upload_eeprom.py`. Den övre halvan (EEPROM `$4000`–`$7FFF`, CPU `$C000`–`$FFFF`) innehåller koden med start på `$C000` och vektorer på `$FFFA` — samma minneskarta som steg 11. Länkskriptet `program_standalone.cfg` finns i `asm/standalone/`. Programmet kan också byggas automatiskt av `build_asm.py`.

## Ingen Arduino-kod

Det här steget har ingen Arduino-kod — Arduino finns inte med på kopplingsdäcket längre. Allt som återstår av den gamla startmotorn är minnet av hur den hjälpte mig: klockan sköter kristallen nu, reset sköter RC-kretsen, och programmet ligger i EEPROM:en.

## Kontrollista innan strömpåslag

- [ ] Arduino är bortkopplad från `PHI2` och `/RESET`
- [ ] Matningen till kopplingsdäcket är exakt 5,0 V — aldrig 9–12 V direkt på däcket!
- [ ] `74HC393` `1MR` (pin 2) är kopplad till `GND`
- [ ] `10 µF` elektrolytkondensatorn på `/RESET` är rättvänd (minus till `GND`)
- [ ] EEPROM är ombränt med `asm/standalone/program_standalone.bin`

## Exempel på körning

Strömmen slås på. Inget att ladda upp, inget att ansluta — datorn bara startar. Efter en kort stund (LCD-initieringen) visas:

```text title="LCD 16×2"
6502 FRISTAENDE
1 MHz KRISTALL
```

- Texten skrivs om i en loop: visa en stund, rensa, börja om.
- Stäng av strömmen och slå på igen — datorn startar direkt ur EEPROM:en.
- Tryck på reset-knappen — datorn startar om utan att strömmen bryts.
- Koppla bort Arduino helt om den fortfarande sitter i — den behövs inte.

Ingen seriemonitor längre: LCD:n är datorns enda ansikte utåt.

!!! tip "Prova själv!"

    1. Flytta kabeln till `CPU PHI2` på `74HC393` från `1Q3` (pin 6 = 1 MHz) till `1Q2` (pin 5 = 2 MHz) eller `1Q1` (pin 4 = 4 MHz) — kör programmet dubbelt respektive fyra gånger så snabbt, eller hinner LCD-displayen inte längre med? Flytta tillbaka till `1Q3` för stabil 1 MHz!
    2. Koppla en andra räknarhalva (`2CLK` på `74HC393` pin 13 matad från `1Q3` pin 6) för att dela ner ytterligare ÷16 till 62,5 kHz!

## Så här felsöker man

Här är några saker man kontrollerar:

- Ingen klocka? Då mäter man oscillatorns ut (pin 8) — en multimeter visar ~2,5 V medel om 16 MHz-pulsen finns. Man kontrollerar VCC (pin 14) och GND (pin 7).
- Startar CPU:n inte? Då mäter man `PHI2` (pin 37) — ska vara 1 MHz, och `/RESET` (pin 40) — ska vara HÖG efter start. Man kontrollerar reset-RC: 10 kΩ till +5V, 10 µF till GND.
- Är LCD:n blank? Då måste programmet i EEPROM:en vara rätt version — med delay-loopar. Man bränner om med `program_standalone.bin` (inte `program_step10.bin` från steg 10).
- Skakig eller felaktig text? Då kontrollerar man avkopplingen (100 nF) vid 74HC393:ns VCC/GND och att `1MR` (pin 2) är GND.
- Busskrockar? Samma som tidigare: exakt en enhet ska vara aktiv per klockcykel — man mäter chip-selects medan man stegar.

## Vad händer härnäst?

Datorn är helt fristående och kör i 1 MHz — men hittills kan den bara visa text, inte lyssna på mig. I det avslutande **Steg 13** kopplar jag in tryckknappar direkt till VIA-kretsen och väcker processorns hårdvaruavbrott (`/IRQ`)!
