# Knappar och avbrott (/IRQ)

<p><a class="md-button" href="assets/simulator/simulator.html?steg=13" target="_blank" rel="noopener">Öppna Steg 13 i simulatorn (ny flik)</a></p>

Datorn är fristående och kör i 1 MHz — nu är det dags att låta den lyssna på mig också. I det här sista steget kopplar jag in tryckknappar direkt till VIA-kretsen och väcker processorns hårdvaruavbrott.

## Mål

I Steg 12 blev datorn helt fristående: egen kristallklocka, egen reset och programmet i EEPROM. Men den kan bara visa text — den kan inte ta emot någon input från mig. Dessutom har `/IRQ` (pin 4) legat passivt bunden till `+5V` genom hela serien.

Nu återanvänder jag de två tryckknapparna från Steg 4 och två `10 kΩ` pull-up-motstånd. Den ena knappen kopplas till VIA:ns `CA1`-pinne och utlöser ett riktigt hårdvaruavbrott via VIA `/IRQ` → CPU `/IRQ`. Den andra kopplas till `PA7` och läses med vanlig polling i huvudloopen. Plötsligt förstår jag varför det satt ett pull-up-motstånd på `/IRQ` redan i Steg 1 — och varför det finns en IRQ-vektor på `$FFFE` i länkskriptet!

!!! abstract "Datorns arkitektur i detta steg"

    **100 % fristående 1 MHz 6502-dator** · **Input:** Fysiska knappar och hårdvaruavbrott (`/IRQ`) via W65C22 VIA (NYTT!)

## Polling vs. avbrott — dörrklockan i processorn

Tänk dig att du lagar mat i köket och väntar på att någon ska komma med ett paket.

- **Polling** är att springa till ytterdörren var femte sekund för att titta om någon står där. Det fungerar, men du gör inget annat än att springa fram och tillbaka.
- **Avbrott (`/IRQ`)** är en dörrklocka. Du lagar mat i lugn och ro tills någon faktiskt trycker på knappen. Då sätter du ett bokmärke i receptet på stacken, öppnar dörren, tar emot paketet och återvänder till receptet med `RTI` (*Return from Interrupt*).

I Steg 13 använder jag båda: Knapp 1 ringer på dörrklockan (`/IRQ`), medan Knapp 2 läses med polling i huvudloopen.

## Nya komponenter

Inga nya kretsar att köpa! Jag återanvänder de två tryckknapparna från Steg 4 och lägger till två `10 kΩ` pull-up-motstånd.

| Antal | Komponent | Används till |
|---|---|---|
| 2 | Tryckknappar (återanvänds från Steg 4) | Knapp 1 = avbrott på `CA1`, Knapp 2 = nollställ på `PA7` |
| 2 | 10 kΩ motstånd | Pull-up till `+5V` för `CA1` och `PA7` |
| — | Kopplingstrådar | VIA `/IRQ` till CPU `/IRQ` samt knapparna |

## Kopplingsschema

![Steg 13 — Knappar och avbrott via VIA](pinouts/steg13-irq-knappar.svg)

## Kopplingar

Här är kopplingarna för knapparna och avbrottslinjen. Allt annat — ström, bussar, SRAM, EEPROM, VIA och LCD — är oförändrat från Steg 11–12.

??? note "📦 Kopplingar — knappar och /IRQ"

    | Pin | Signal | Kopplas till | Varför |
    |---|---|---|---|
    | VIA 21 | `/IRQ` (ut, open drain) | CPU `/IRQ` (pin 4) | Drar avbrottslinjen LÅG när VIA vill avbryta |
    | CPU 4 | `/IRQ` (in) | +5V via befintligt `10 kΩ` från Steg 1 | Pull-up krävs eftersom VIA `/IRQ` är open drain |
    | VIA 40 | `CA1` (in) | Knapp 1 → GND, samt `10 kΩ` pull-up till `+5V` | Fallande flank på `CA1` sätter VIA:s CA1-flagga |
    | VIA 9 | `PA7` (in) | Knapp 2 → GND, samt `10 kΩ` pull-up till `+5V` | Läses som bit 7 i `VIA_ORA` (`DDRA = $7F`) |
    | VIA 23 | `/CS2` | CPU `A14` | Oförändrat från Steg 11 |
    | VIA 24 | `CS1` | CPU `A15` | Oförändrat från Steg 11 |

## Programmet — ISR, stackskydd och RTI

Programmet ligger i `Mega_2560_6502/asm/step13/program_irq.asm` och byggs mot `program_irq.cfg` med exakt samma 32 KB-layout som Steg 11–12.

VIA:ns avbrott styrs av tre register:

- `VIA_PCR` (`$800C`): bit 0 = `0` väljer **fallande flank** på `CA1` (alltså när knappen trycks ned).
- `VIA_IER` (`$800E`): skriv `$82` (`%10000010`) för att aktivera `CA1`-avbrott.
- `VIA_IFR` (`$800D`): visar vilken flagga som utlöste avbrottet. Skriv `$02` för att kvittera `CA1`-flaggan.

Det absolut viktigaste i en avbrottsrutin är att **spara alla register som ändras** på stacken. Huvudloopen kan avbrytas mitt i en beräkning, och när `RTI` körs måste allt vara precis som innan. Därför börjar `irq_handler` med `PHA`, `TXA`/`PHA` och `TYA`/`PHA`, och avslutar med att återställa dem i omvänd ordning innan `RTI`.

Skillnaden mellan `RTS` och `RTI`: `RTS` hämtar en vanlig returadress från stacken (från `JSR`), medan `RTI` dessutom återställer processorstatusregistret (flaggor och interrupt-mask) som CPU:n sparade automatiskt när avbrottet inträffade.

### Nya instruktioner i det här programmet

??? note "📦 Instruktioner i avbrottsprogrammet"

    | Instruktion | Exempel i programmet | Vad CPU:n gör |
    |---|---|---|
    | SEI | `sei` i reset | Sätter interrupt-disable-flaggan — stänger av `/IRQ` under uppstarten |
    | CLI | `cli` före huvudloopen | Rensar interrupt-disable — nu lyssnar CPU:n på `/IRQ` |
    | RTI | `rti` i `irq_handler` | Återvänder från avbrottet och återställer statusregistret |
    | INC | `inc CLICK_CNT` | Ökar en byte i zero page (antalet knapptryck) |
    | PHA / PLA | spara/återställ register i ISR | Lägger A på stacken och hämtar tillbaka det — skyddar huvudloopen |
    | TXA / TYA | spara X och Y | Kopierar X/Y till A så att de kan sparas på stacken |

??? note "📦 Programmet — program_irq.asm"

    ```asm
    --8<-- "Mega_2560_6502/asm/step13/program_irq.asm"
    ```

Programmet byggs med ca65 + ld65 (eller automatiskt av `build_asm.py`) och bränns i EEPROM:en:

``` text title="Terminal"
cd Mega_2560_6502
ca65 -o asm/step13/program_irq.o asm/step13/program_irq.asm
ld65 -C asm/step13/program_irq.cfg -o asm/step13/program_irq.bin asm/step13/program_irq.o
python3 scripts/upload_eeprom.py asm/step13/program_irq.bin /dev/ttyACM1
```

Binären är 32 768 bytes, kod på `$C000`, reset-vektor på `$FFFC` och **IRQ-vektor på `$FFFE`** som pekar på `irq_handler`.

## Kontrollista innan strömpåslag

- [ ] VIA `/IRQ` (pin 21) är kopplad till CPU `/IRQ` (pin 4)
- [ ] Det befintliga `10 kΩ` pull-up-motståndet på CPU `/IRQ` sitter kvar
- [ ] Knapp 1 sitter mellan VIA `CA1` (pin 40) och `GND` med `10 kΩ` pull-up till `+5V`
- [ ] Knapp 2 sitter mellan VIA `PA7` (pin 9) och `GND` med `10 kΩ` pull-up till `+5V`
- [ ] EEPROM är ombränt med `asm/step13/program_irq.bin`

## Exempel på körning

När strömmen slås på initieras LCD:n och datorn börjar direkt räkna sina knapptryck. Rad 1 visar en liten spinner som roterar i bakgrunden, och rad 2 visar räknaren:

```text title="LCD 16×2"
1 MHz IRQ-DATOR|
Tryck: 0
```

Varje gång jag trycker på Knapp 1 ökar räknaren med ett, och Knapp 2 nollställer den:

```text title="LCD 16×2"
1 MHz IRQ-DATOR/
Tryck: 3
```

Spinnern fortsätter snurra hela tiden — det visar att huvudloopen arbetar ostört medan avbrotten sköter räkningen i bakgrunden.

!!! tip "Prova själv!"

    1. Ändra `lda #$00` / `sta VIA_PCR` i reset till `lda #$01` / `sta VIA_PCR` — då utlöses avbrottet på **stigande flank** i stället, alltså när du släpper knappen!
    2. Prova att hålla in Knapp 1 en stund — hur många avbrott hinner räknaren med innan kontaktstuds-dämpningen på 20 ms stoppar studsarna?
    3. Lägg till en tredje knapp på en ledig VIA-pinne och låt den styra en meny eller ett enkelt reaktionsspel på LCD:n.

## Så här felsöker man

Här är några saker man kontrollerar:

- Räknaren ökar inte när Knapp 1 trycks? Då kontrollerar man att VIA `/IRQ` (pin 21) går till CPU `/IRQ` (pin 4), att pull-up `10 kΩ` sitter kvar och att `CLI` körs efter `VIA_IER`.
- Räknaren ökar flera gånger per tryck? Då är kontaktstuds-dämpningen för kort — öka värdet `ldx #16` i `irq_handler`.
- Händer ingenting alls? Då kontrollerar man att `VIA_PCR` bit 0 är `0` (fallande flank) och att `VIA_IER` får `$82`.
- Fungerar Knapp 2 inte? Då kontrollerar man att `DDRB` är `$FF`, att `DDRA` är `$7F` (PA7 ingång) och att `PA7` (pin 9) har pull-up till `+5V`.
- Hänger sig datorn vid avbrott? Då har `irq_handler` förmodligen glömt spara eller återställa ett register, eller avslutats med `RTS` i stället för `RTI`.

## Sammanfattning — resan från en blinkande LED till en riktig dator

Det började med en lysdiod som blinkade i 1 Hz och en W65C02S som låg i reset på ett kopplingsdäck. Steg för steg tog jag över en uppgift i taget från Arduinon: adressbussen, databussen, minnet, I/O:n, programmet, klockan och till sist reset-kretsen. När jag nu trycker på Knapp 1 svarar en 6502-processor som kör i 1 MHz ur eget EEPROM, med eget SRAM och egen kristalloscillator — och ett riktigt hårdvaruavbrott som skickar den rakt in i en interrupt service routine.

Jag har byggt en dator från grunden. Inte en emulator, utan riktiga elektriska signaler, riktig timing och riktigt kisel. Och nu kan den till och med lyssna på mig.
