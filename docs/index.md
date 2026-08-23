# W65C02 8-bitarsdator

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

### Arduino emulerar ram och rom

En **6502**-dator från 1970-talet hade ROM och RAM som fysiska chips. Varje gång man vill testa ett nytt program får man bränna ett nytt EPROM under UV-ljus — en process som tar 20 minuter per försök. Arduino vänder på det här: jag laddar upp ett nytt program på två sekunder över USB. Arduino läser av processorns adressbuss, slår upp rätt byte i sin interna array, och lägger ut den på databussen — allt inom samma klockcykel. 

Detta är inte en emulator i mjukvara — processorn kör på riktigt, med riktiga elektriska signaler. Arduinon är bara minnet. Det betyder att allt jag lär mig om 6502:ans instruktionsuppsättning, timing och bussprotokoll gäller på riktigt. Jag kan ta bort Arduino och ersätta den med ett EEPROM och ett SRAM-chip — och datorn fungerar precis likadant. 

### Arduino läser adressbussen

**Arduino Mega 2560** har 54 digitala I/O-pinnar — nästan tillräckligt för att täcka 16 adresslinjer + 8 datalinjer + kontrollsignaler. Men den har också något bättre: portregister. Istället för att läsa en pinne i taget med `digitalRead()` (långsamt!) läser jag hela 8-bitarsportar på en gång: 

- PORTF — 8 bitar, läser CPU:ns A0–A7 i en enda maskininstruktion
- PORTK — 8 bitar, läser CPU:ns A8–A15
- PORTA — 8 bitar, driver databussen D0–D7 (eller går tri-state)

Tre registerläsningar, en villkorssats, och jag vet exakt vad processorn vill göra — redo att svara inom samma klockcykel. 

## Byggstegen

| Steg | Du lär dig | Svårighet |
|---|---|---|
| 1 · Ström och klocka | 5V, GND, klocka, lysdiod | Lätt |
| 2 · Adressbuss | Hex, reset-vektorn, portregister | Lätt |
| 3 · Databuss | R/W, tri-state, minnesemulering | Medel |
| 4 · Knappar | SYNC, enstegning, debounce | Lätt |
| 5 · LCD | Parallell kommunikation, kontrast | Lätt |
| 6 · Eget program | Maskinkod, opcode/operand, little-endian | Medel |
| 7 · VIA + LCD | I/O-krets, minnesmappad I/O, adressavkodning | Hög — seriens största kliv |
| 8 · Assembler | ca65/ld65, labels, subrutiner | Hög |
| 9 · SRAM | Riktigt minne, chip enable, zero page, carry-aritmetik | Medel |
| 10 · EEPROM | ROM, programmering, bränning | Medel |
| 11 · Adressrymd | Chip select, spegling, minimal avkodning | Hög |
| 12 · Fristående klocka | Oscillator, frekvensdelning, tidshantering (delay-loopar) | Medel |

## Verktyg och programvara
| Verktyg | Används till | Från steg |
|---|---|---|
| Multimeter | Mäta spänningar och kontrollera signaler — felsökningens viktigaste verktyg | 1 |
| Kopplingsdäck + trådar | Bygga kretsen utan lödning | 1 |
| PlatformIO + VS Code | Bygga och ladda upp Arduino-koden | 1 |
| ca65 + ld65 | Assemblera 6502-program till binärer | 8 |
| Python + pyserial | Skicka .bin-filer till EEPROM-programmeraren | 10 |
| Arduino IDE | Ladda upp EEPROM-programmeraren (andra Arduinon) | 10 |

Fastnade du på ett ord? Se [Begrepp och förkortningar](begrepp.md).

## Arduino-kod

Arduino-kod består av tre lager: `setup()`, `loop()` och `pulse()`. Här är en skiss på struktur och innehåll i Arduinokod:

| Steg | Beskrivning |
|---|---|
| `setup()` | Initierar portregister, klocka, reset, seriemonitor |
| `loop()` | Hanterar huvudloopen och klocksignalen |
| `pulse()` | Hanterar klockpulser och signaler |

