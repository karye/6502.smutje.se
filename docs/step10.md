# EEPROM som ROM

<p><a class="md-button" href="assets/simulator/simulator.html?steg=10a" target="_blank" rel="noopener">Öppna Steg 10a – brännaren i simulatorn (ny flik)</a> <a class="md-button" href="assets/simulator/simulator.html?steg=10b" target="_blank" rel="noopener">Öppna Steg 10b – ROM i simulatorn (ny flik)</a></p>

Med ROM-minne kan datorn starta direkt från ett chip — precis som en Commodore 64 eller Apple II. 

## Mål

Hittills har Arduinon levererat **6502**-programmet — varje gång CPU:n läser från `$8000` och uppåt är det Arduinons minnesarray som svarar. Det fungerar utmärkt, men en riktig dator har sitt program i ROM — icke-flyktigt minne som överlever strömavbrott. Nu tar jag det sista stora klivet: jag bränner in programmet på en **AT28C256** EEPROM och låter den ersätta Arduino som ROM.

En *andra Arduino Mega* används som EEPROM-programmerare. Via USB tar den emot en `.bin`-fil från datorn, bränner den på **AT28C256**, och verifierar att varje byte sitter rätt. Sedan flyttar jag EEPROM-chippet till datorns kopplingsdäck.

Arduinon på kopplingsdäcket finns kvar som klocka och diagnostikverktyg.

!!! abstract "Datorns arkitektur i detta steg"

    **CPU:** W65C02S (Äkta) · **I/O:** W65C22 VIA + LCD (Äkta) · **RAM:** 62256 SRAM (Äkta) · **ROM:** AT28C256 EEPROM (Äkta — NYTT!) · **Klocka:** Arduino

## Nya komponenter

En **AT28C256** EEPROM på 32 KB blir datorns ROM, en extra Arduino Mega agerar programmerare som bränner programmet, och en kondensator avkopplar strömmen. Någon extra 74HC00 behövs inte: den befintliga 74HC00:n från Steg 7/9 har redan signalen `NOT A15` på pin 3, och den räcker för att aktivera EEPROM:ets `/CE` vid `$8000`–`$FFFF`.

| Antal | Komponent | Används till |
|---|---|---|
| 1 | AT28C256 (32KB EEPROM, DIP-28) | Programminne — ersätter Arduino för $8000–$FFFF |
| 1 | Arduino Mega 2560 (extra) | EEPROM-programmerare — används endast vid bränning |
| — | Befintlig 74HC00 (pin 3, `NOT A15`) | Återanvänds för EEPROM `/CE` vid `$8000–$FFFF` |
| 1 | 100 nF keramisk kondensator | Avkoppling vid EEPROM:ets VCC/GND |
| — | Kopplingstråd | Adress, data, kontroll |

## AT28C256 — pinout

15 adresslinjer, 8 datalinjer, 3 kontrollsignaler. Nästan identisk med 62256 SRAM men med `/WE` som styr bränning och RDY/BUSY som signalerar när bränningen är klar (jag använder en enkel timeout istället).
![AT28C256 pinout](pinouts/at28c256.svg)

## Kopplingsschema — programmeraren

Den andra Arduino Mega kopplas 1:1 till AT28C256. Här finns inga andra kretsar — bara Arduino, EEPROM, och 100Ω skyddsmotstånd på databussen. När bränningen är klar kopplas allt isär.

![Steg 10 — EEPROM-programmerare](schematics/steg-10-1.svg)

## Kopplingsschema — datorn med EEPROM

EEPROM:et sitter nu på datorns adress- och databuss tillsammans med SRAM, VIA och Arduino. Den befintliga 74HC00:n från Steg 7/9 har redan `NOT A15` på pin 3 — dra en tråd därifrån till EEPROM:ets `/CE` (pin 20) så aktiveras EEPROM:et vid `$8000–$FFFF`. Det går förstås också bra med en separat inverterare om man föredrar det, som ritat i översiktsschemat.

![Steg 10 — datorn med EEPROM](schematics/steg-10-2.svg)

## Kopplingar

### Programmeraren — Arduino till AT28C256

Här är kopplingarna när den extra Arduinon programmerar EEPROM:et.

??? note "📦 Kopplingar — Arduino och EEPROM"

    | Signal       | Arduino         | AT28C256               | Varför                                         |
    | ------------ | --------------- | ---------------------- | ---------------------------------------------- |
    | `VDD`, `VSS` | 5V, GND         | `VDD` (28), `VSS` (14) | Strömmatning — glöm inte 100nF avkoppling      |
    | `A0–A7`      | A0–A7 (PORTF)   | `A0–A7`                | Låga adressbyte — vilken byte som ska brännas  |
    | `A8–A14`     | A8–A14 (PORTK)  | `A8–A14`               | Höga adressbyte — 15 bitar = 32 768 adresser   |
    | `D0–D7`      | D22–D29 (PORTA) | `D0–D7` via 100Ω       | Data — samma portregister som alltid           |
    | `/WE`        | D2              | `/WE` (27)             | Write Enable — pulsas LÅG för att bränna       |
    | `/OE`        | D3              | `/OE` (22)             | Output Enable — LÅG vid läsning/verifiering    |
    | `/CE`        | GND             | `/CE` (20)             | Chip Enable — alltid aktiv under programmering |

### Datorn — EEPROM på bussen

Här är kopplingarna när EEPROM:et sitter på datorns adress- och databuss tillsammans med SRAM, VIA och Arduino. 

??? note "📦 Kopplingar — CPU, VIA, SRAM, Arduino och EEPROM"

    | Pin | Signal | Ansluts till | Varför |
    |---|---|---|---|
    | 28, 14 | `VDD`, `VSS` | +5V, GND | Strömmatning |
    | 1–10, 21–26 | `A0–A14` | CPU `A0–A14` | Delad adressbuss med SRAM, VIA, Arduino |
    | 11–13, 15–19 | `D0–D7` | CPU `D0–D7` via 100Ω | Delad databuss |
    | 20 | `/CE` | 74HC00-utgång | Aktiveras vid $8000–$FFFF (A15=1) |
    | 22 | `/OE` | GND | Alltid läs ut — EEPROM är read-only i datorn |
    | 27 | `/WE` | +5V | Aldrig skriva — ROM-läge |

### 74HC00 — EEPROM-avkodning (återanvänder `NOT A15`)

Ingen ny 74HC00 behövs. I Steg 7/9 skapar U4A i den befintliga 74HC00:n redan signalen `NOT A15` på pin 3. En CMOS-utgång driver enkelt både de interna grindarna och EEPROM:ets `/CE`-ingång, så det är bara att dra en tråd från pin 3 till EEPROM pin 20. (En separat inverterargrind fungerar förstås också, som ritat i översiktsschemat.)

??? note "📦 Kopplingar — befintlig 74HC00 för EEPROM"

    | Pin | Signal | Kopplas till | Varför |
    |---|---|---|---|
    | 1, 2 | `A15` (in) | CPU `A15` | Befintlig U4A från Steg 7/9: NAND = NOT A15 |
    | 3 | NOT `A15` (ut) | EEPROM `/CE` (pin 20) | LÅG när A15=1 → EEPROM aktivt vid $8000–$FFFF |
    | 14 | `VCC` | +5V | Strömmatning |
    | 7 | `GND` | GND | Systemjord |

## Minneskarta

EEPROM:et tar över `$8000–$FFFF` från **Arduinon**. Programmet ligger nu i äkta ROM.

<div class="memmap">

      <div style="height:200px;display:flex;align-items:stretch;border-bottom:2px solid #d1d5db;border-bottom:2px solid #a855f7">
        <div style="min-height:8px;width:5rem;padding-right:.75rem;display:flex;flex-direction:column;justify-content:space-between;text-align:right">
          <span style="color:#6b7280">$FFFF</span>
          <span style="color:#6b7280">$8000</span>
        </div>
        <div style="flex:1 1 0%;background-color:#f3e8ff;border-left:1px solid #a78bfa;border-right:1px solid #a78bfa;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center;font-weight:700">AT28C256 EEPROM — 32 KB ROM</div>
        <div style="width:3.5rem;text-align:right;color:#6b7280;padding-right:.5rem">32 KB</div>
      </div>
      <div style="height:100px;display:flex;align-items:stretch;border-bottom:1px solid #e5e7eb">
        <div style="width:5rem;text-align:right;padding-right:.75rem;color:#9ca3af;align-self:flex-start;padding-top:.25rem">$7FFF</div>
        <div style="flex:1 1 0%;background-color:#f3f4f6;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center;color:#9ca3af">oanvänt</div>
        <div style="width:3.5rem;text-align:right;color:#9ca3af;padding-right:.5rem;align-self:flex-start;padding-top:.25rem">~16 KB</div>
      </div>
      <div style="min-height:8px;display:flex;align-items:stretch;border-bottom:2px solid #d1d5db;border-bottom:2px solid #eab308">
        <div style="min-height:8px;width:5rem;padding-right:.75rem;display:flex;flex-direction:column;justify-content:space-between;text-align:right">
          <span style="color:#6b7280">$4010</span>
          <span style="color:#6b7280">$4000</span>
        </div>
        <div style="min-height:8px;flex:1 1 0%;background-color:#fef9c3;border-left:1px solid #facc15;border-right:1px solid #facc15;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center;font-weight:700">W65C22 VIA — fysisk I/O</div>
        <div style="width:3.5rem;text-align:right;color:#6b7280;padding-right:.5rem">16 B</div>
      </div>
      <div style="height:100px;display:flex;align-items:stretch;border-bottom:2px solid #d1d5db;border-bottom:2px solid #22c55e">
        <div style="min-height:8px;width:5rem;padding-right:.75rem;display:flex;flex-direction:column;justify-content:space-between;text-align:right">
          <span style="color:#6b7280">$3FFF</span>
          <span style="color:#6b7280">$0000</span>
        </div>
        <div style="flex:1 1 0%;background-color:#dcfce7;border-left:1px solid #4ade80;border-right:1px solid #4ade80;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center;font-weight:700">62256 SRAM — 16 KB RAM</div>
        <div style="width:3.5rem;text-align:right;color:#6b7280;padding-right:.5rem">16 KB</div>
      </div>
    
</div>

## Arduino-kod — programmeraren

Det här programmet laddas upp på den andra Arduino Mega och tar emot en `.bin`-fil från datorn via USB. Den bränner filen på **AT28C256** och verifierar att varje byte sitter rätt.

### Hur EEPROM-bränning går till

**AT28C256** har inbyggd själv-timing. Först läser `write_eeprom()` tillbaka byten och hoppar över den direkt om den redan har rätt värde — det tar bara några mikrosekunder och gör att tomma `0xFF`-celler går blixtsnabbt. Annars sätter jag adress och data, drar `/WE` låg en kort stund (1 µs), och drar `/WE` hög igen. Sedan pollar jag DATA genom att läsa tillbaka tills byten stämmer, med en säkerhets-timeout på 15 ms. Kretsen sköter skrivtiden internt.

Protokollet mellan Python och Arduino är sidbaserat: `'P'` + sidnummer + 256 bytes bränner en sida, och `'R'` + sidnummer läser tillbaka 256 råa bytes. `upload_eeprom.py` hoppar som standard över sidor som bara består av `0xFF` (flaggan `--full` tvingar överskrivning av alla sidor). Verifieringen sker i Python, byte för byte mot originalfilen. Om något inte stämmer skrivs exakt adress, förväntat värde och läst värde ut — annars skrivs "OK — 32768 bytes verifierade, 0 avvikelser."

??? note "📦 EEPROM-programmeraren"

    ```cpp
    --8<-- "Mega_2560_6502/EEPROM_programmer/EEPROM_programmer.ino"
    ```

## Python-skript — skicka .bin-fil till programmeraren

Ett enkelt Python-skript som läser `program.bin` och skickar det sida för sida över serieporten. Kräver `pyserial` (`pip install pyserial`).

??? note "📦 Python-skript"

    ```python
    --8<-- "Mega_2560_6502/scripts/upload_eeprom.py"
    ```

## Arduino-kod — datorn

Koden på datorns Arduino förenklas dramatiskt. `program[2048]` och de hundratals `write_mem()`-anropen försvinner. Istället får jag en ny funktion `is_eeprom()` som returnerar `true` för adresser mellan `$8000` och `$FFFF`. När CPU:n läser från dessa adresser tri-statar Arduino bussen — EEPROM:et svarar själv.

Arduinon är nu reducerad till *klockgenerator, reset-kontroll och seriell diagnostik*. Alla minnesarrayer utom `vectors[6]` är borta. Vektorn på `$FFFA–$FFFF` ligger sist i EEPROM-bilden — `.segment "VECTORS"` i assembler-koden placerar dem där.

Koden nedan är baserad på steg 9 men med `is_eeprom()` istället för `program[]`. `read_mem()` returnerar 0 för EEPROM-adresser — Arduino rör dem inte.

??? note "📦 Datorns Arduino — step10.inc"

    ```cpp
    --8<-- "Mega_2560_6502/src/step10.inc"
    ```

??? tip "Har du bara en enda Arduino Mega 2560? Så här gör du!"

    Du klarar hela projektet med en enda Arduino Mega 2560:

    1. I Steg 10–11 är Arduinons enda uppgift på datorns kopplingsdäck att ge klockpuls (`D2 -> PHI2`), reset (`D4 -> /RESET`) och frivillig serieloggning. Sätt programmeringskopplingen för AT28C256 på ett litet separat kopplingsdäck och flytta över Arduino Mega dit när EEPROM:et ska brännas.
    2. I Steg 12 har datorn fått sin egen 1 MHz kristalloscillator och RC-reset. Då kan du flytta loss Arduinon permanent och låta den leva vidare som din dedikerade USB-EEPROM-programmerare.

    Som kuriosa: W65C02S har pinnen `BE` (Bus Enable, pin 36) som helt kopplar loss processorn från bussarna när den dras LÅG. I teorin gör det *in-system programming* möjlig — men det är inget som behövs för den här guiden.

## Kontrollista innan strömpåslag

- [ ] EEPROM är rättvänt efter flytten: `VDD` pin 28, `VSS` pin 14
- [ ] `/WE` (pin 27) är låst till `+5V` — skrivskyddat i datorn
- [ ] `/OE` (pin 22) är kopplad till `GND`
- [ ] `/CE` (pin 20) går till `NOT A15` (`74HC00` pin 3)
- [ ] Rätt 32 KB-bild `asm/program_step10.bin` är bränd och verifierad

## Exempel på körning

### Fas 1 — bränna EEPROM

Bygga programmet med **ca65** som vanligt, köra Python-skriptet för att bränna:

```text title="Terminal"
$ pio run -e step10 -t upload    # Ladda upp dator-Arduinon
$ python3 scripts/upload_eeprom.py asm/program_step10.bin /dev/ttyACM1

Öppnar /dev/ttyACM1...
Skickar 32768 bytes (128 sidor)...
Hoppar över 119 tomma 0xFF-sidor (använd --full för att skriva dem ändå).
Sida 1/128 (adress $0000) ... OK
Sida 2/128 (adress $0100) ... OK
...
Sida 8/128 (adress $0700) ... OK
Sida 128/128 (adress $7F00) ... OK
Skrev 9 sidor, hoppade över 119 tomma 0xFF-sidor.
Verifierar 32768 bytes...
OK — 32768 bytes verifierade, 0 avvikelser.
Alla sidor klara.
KLAR
Klart.
```

### Fas 2 — flytta EEPROM till datorn

Koppla bort programmerings-Arduinon. Flytta **AT28C256**-chippet till datorns kopplingsdäck och anslut enligt kopplingstabellen ovan. Slå på strömmen.

=== "Terminal"

    ```text
    Steg 10 — EEPROM som ROM
    Programmet ligger i AT28C256 — inte i Arduino.
    CPU startad. EEPROM levererar programkoden.

    R $FFFC  ← RESET-VEKTOR LÅG (EEPROM)
    R $FFFD  ← RESET-VEKTOR HÖG (EEPROM)
    R $8000  ← EEPROM
    R $8001  ← EEPROM
    W $4002  ← VIA: FF
    W $4003  ← VIA: FF
    W $4000  ← VIA: 30  (LCD-init)
    ...
    W $4000  ← VIA: 3D  (=)
    ...
    ```

=== "LCD 16×2"

    ```text
    = 6502 VIA LCD =
    Hello, W65C02S!
    ```

Varje gång jag ser `← EEPROM` i loggen är det AT28C256 som svarar — inte Arduino. Reset-vektorn på `$FFFC`/`$FFFD` ligger i EEPROM:ets sista bytes, inskrivna av assembler-kedjan. CPU:n läser dem, hoppar till `$8000`, och kör programmet direkt från äkta ROM.

!!! tip "Prova själv!"

    1. Bryt strömmen helt till kopplingsdäcket i 10 sekunder, slå på igen och se hur programmet finns kvar i EEPROM:et och startar direkt!
    2. Assemblera och bränn in Fibonacci-programmet från Steg 9 på EEPROM:et och kör det helt från äkta ROM + äkta SRAM.

## Så här felsöker man

Här är några saker man kontrollerar:

- Läser CPU:n `$FFFC`/`$FFFD` men hoppar till fel adress? Då är EEPROM:ets `/CE` förmodligen inte rätt avkodat. Man kontrollerar att 74HC00-grinden får `A15` på båda ingångarna och att utgången går till EEPROM pin 20.
- Körs programmet inte alls? Då kontrollerar man att `/OE` är kopplat till `GND` och `/WE` till +`5V`. Utan `/OE` låg kör EEPROM:et inte ut data.
- Misslyckas bränningen? Då mäter man spänningen vid EEPROM:ets `VDD` — den måste vara minst 4.8V. Man använder 12V DC-adapter till programmerings-Arduinon.
- Busskrockar? Då är 100Ω motstånd på databussen nu ännu viktigare — fyra enheter delar på samma 8 ledningar.
- Man glömmer inte avkopplingskondensatorn vid EEPROM:ets VDD/GND.

## Vad händer härnäst?

Alla tre huvudkretsarna (SRAM, VIA och EEPROM) sitter nu på bussen, men halva SRAM-chippet ligger oanvänt och adressavkodningen är onödigt krånglig. I Steg 11 städar jag upp hela 64 KB-adressrymden.
