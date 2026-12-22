# Manuell stegning

<p><a class="md-button" href="assets/simulator/simulator.html?steg=4" target="_blank" rel="noopener">Öppna Steg 4 i simulatorn (ny flik)</a></p>

Att se en processor arbeta i realtid är kul, men svårt att felsöka.

## Mål

I steg 3 körde CPU:n fritt i en `NOP`-loop — kul att se, men svårt att felsöka. Nu kopplar jag in två tryckknappar och `SYNC`-signalen för att kunna styra exekveringen manuellt. Det här är en av de stora fördelarna med **W65C02S**: eftersom den är statisk CMOS kan klockan stoppas hur länge som helst.

**Knapp 1 (klocksteg)**: varje tryckning ger en enda klockcykel. Perfekt för att se vad som händer på bussen i ultrarapid.

**Knapp 2 (instruktionssteg)**: kör klockan tills CPU:n signalerar att en ny instruktion har hämtats. `SYNC`-pinnen (pin 7) går HÖG vid varje opcode fetch. Jag pulserar klockan tills `SYNC` går hög — då vet jag att CPU:n är i början av nästa instruktion.

!!! abstract "Datorns arkitektur i detta steg"

    **CPU:** W65C02S (Äkta) · **Klocka:** Arduino + knappar (enkelstegning via SYNC) · **RAM & ROM:** Arduino · **I/O:** Seriemonitor

## Nya komponenter

Två tryckknappar och en kopplingstråd för `SYNC` — det är allt. 

| Antal | Komponent |
|---|---|
| 2 | Tryckknappar |
| 1 | Kopplingstråd (SYNC → D13) |

## Kopplingsschema

Schemat visar de två tryckknapparna: en mellan Arduino `D11` och `GND` för klocksteg, en mellan `D12` och `GND` för instruktionssteg. Dessutom löper `SYNC`-signalen från CPU pin 7 till Arduino `D13`. Allt annat är oförändrat från steg 3.

![Steg 4 — manuell stegning](schematics/steg-4.svg)

## Kopplingar

Här är varenda koppling i steg 4, pinne för pinne.

??? note "📦 Kopplingar — CPU, klocka, ström, adressbuss, reset, databuss och knappar"

    | Pin | Signal | Kopplas till | Varför |
    |---|---|---|---|
    | 8 | `VDD` | +5V | Strömmatning — CPU:ns driftspänning |
    | 21 | `VSS` | GND | Systemjord — sluten krets |
    | 37 | `PHI2` | Arduino D2 | Klockingång — Arduino skickar fyrkantsvåg |
    | 2 | `RDY` | +5V via 10kΩ | Ready — HÖG = CPU får köra. Utan denna stannar CPU:n |
    | 4 | `/IRQ` | +5V via 10kΩ | Interrupt request — HÖG = inget avbrott |
    | 6 | `/NMI` | +5V via 10kΩ | Non-maskable interrupt — måste vara HÖG |
    | 36 | `BE` | +5V via 10kΩ | Bus Enable — HÖG = bussarna aktiva. Utan denna är CPU:n bortkopplad! |
    | 38 | `/SO` | +5V via 10kΩ | Set Overflow — avaktiverad |
    | 40 | `/RESET` | Arduino D4 | Kontrollerad reset — Arduino håller CPU:n i reset tills jag är redo |
    | 9–16 | `A0–A7` | Arduino A0–A7 | Låga adressbyte — läses via PORTF |
    | 17–20, 22–25 | `A8–A15` | Arduino A8–A15 | Höga adressbyte — läses via PORTK |
    | 34 | `R/W` | Arduino D3 | HÖG = CPU läser, LÅG = CPU skriver. Arduino måste veta detta |
    | 33 | `D0` | Arduino D22 via 100Ω | Databit 0 (LSB) |
    | 32 | `D1` | Arduino D23 via 100Ω | Databit 1 |
    | 31 | `D2` | Arduino D24 via 100Ω | Databit 2 |
    | 30 | `D3` | Arduino D25 via 100Ω | Databit 3 |
    | 29 | `D4` | Arduino D26 via 100Ω | Databit 4 |
    | 28 | `D5` | Arduino D27 via 100Ω | Databit 5 |
    | 27 | `D6` | Arduino D28 via 100Ω | Databit 6 |
    | 26 | `D7` | Arduino D29 via 100Ω | Databit 7 (MSB) |
    | 7 | `SYNC` | Arduino D13 | HÖG = CPU:n hämtar första byten av ny instruktion |

## Arduino-kod

I steg 3 körde CPU:n fritt i en loop av `NOP`-instruktioner. Nu vill jag kunna styra exekveringen manuellt, och det kräver några ändringar i koden.

### `SYNC` — processorns "nu börjar jag"-signal

CPU:ns pin 7 (`SYNC`) är en av de mest användbara signalerna på hela kretsen. Den går **HÖG** under den klockcykel då processorn hämtar första byten av en ny instruktion (opcode fetch). Varje gång jag ser `SYNC` tändas vet jag att CPU:n precis har påbörjat nästa instruktion — oavsett om det är en enkel `NOP` eller en komplex adresseringsmod. 

### Två knappar, två olika beteenden

Koden ändrar bara `loop()` och lägger till några nya pinkonstanter — allt annat är oförändrat från steg 3. Så här fungerar knapparna:

- **Knapp 1 (`D11`)** — klocksteg: varje tryckning ger exakt en klockcykel. Jag ser en ny rad i seriemonitor för varje tryck. Perfekt för att inspektera bussen.
- **Knapp 2 (`D12`)** — instruktionssteg: pulserar klockan tills `SYNC` går hög. Då vet jag att CPU:n är i början av nästa instruktion. En enda tryckning kan generera flera klockcykler (t.ex. 2 cykler för en `NOP`), men stannar alltid på en instruktionsgräns.

### Debounce — att hantera kontaktstudsar

När jag trycker på en mekanisk knapp studsar metallkontakterna mikroskopiskt — en enda tryckning kan generera dussintals snabba på/av-signaler. Utan debounce skulle CPU:n ta flera steg per tryck. Lösningen är enkel: `delay(50)` efter att knappen detekterats, vänta på att den släpps, och `delay(50)` igen. `INPUT_PULLUP` gör att Arduinons inbyggda pull-up-motstånd används — knappen kopplas direkt mellan pinne och `GND`, inga externa motstånd behövs.

### Vad som är nytt jämfört med steg 3

`SYNC`-pinnen kopplas in på `D13`. `loop()` ändras från en enkel `pulse()`-loop till knappläsning med debounce. Instruktionsstegningen (`do { pulse(); } while (!digitalRead(SYNC))`) ersätter den tidigare oändliga klockpulseringen. Resten av koden är oförändrad — CPU:n är fortfarande en *minnesemulator* som svarar på adressbussen och `R/W`-signalen.

??? note "📦 Arduino-kod"

    ```cpp
    --8<-- "Mega_2560_6502/src/step4.inc"
    ```

## Kontrollista innan strömpåslag

- [ ] Knapp 1 sitter mellan `D11` och `GND` — inte till `+5V`
- [ ] Knapp 2 sitter mellan `D12` och `GND`
- [ ] `SYNC` (CPU pin 7) går till Arduino `D13`
- [ ] `INPUT_PULLUP` används i koden för båda knapparna
- [ ] Ingen kortslutning mellan `+5V` och `GND` vid knapparna

## Exempel på körning

Efter uppladdning har CPU:n precis avslutat sin 5-cyklers reset-sekvens i `setup()` och står nu pausad med stillastående klocka i väntan på första knapptrycket. Jag trycker på Knapp 1, och CPU:n tar ett steg. I seriemonitorn ser jag:

```text title="Terminal"
Steg 4 — Knappstegning
Knapp 1 = klocksteg, Knapp 2 = instruktionssteg

[Knapp 1 trycks]
R $FFFC
[Knapp 1 trycks igen]
R $FFFD
[Knapp 1 trycks igen]
R $8000
[Knapp 2 trycks — flera cykler körs automatiskt]
R $8001
R $8002
R $8003
R $8004
```

!!! tip "Prova själv!"

    1. Håll koll på hur många gånger du måste trycka på **Knapp 1** (klocksteg) för att ta dig igenom hela reset-sekvensen fram till `$8000`.
    2. Jämför ett tryck på **Knapp 2** (`SYNC`-steg) — hur många klockcykler tar en `NOP`-instruktion på W65C02S?

## Så här felsöker man

Här är några saker jag kontrollerar:

- Gör knapparna inget? Då kontrollerar man att `INPUT_PULLUP` är satt, och att knappen sitter mellan rätt pinne och `GND`.
- Flera steg per tryck? Då är debounce-tiden (50 ms) för kort. Man ökar till 100 ms.
- Stannar Knapp 2 aldrig? Då är `SYNC` inte inkopplad eller på fel pinne. Man mäter CPU pin 7 — den ska gå HÖG periodiskt.

## Vad händer härnäst?

Datorn går att styra med fingertopparna, men jag är fortfarande beroende av laptopens seriemonitor för att se vad som händer. I Steg 5 får kopplingsdäcket sin egen skärm.
