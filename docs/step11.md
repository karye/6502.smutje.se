# Städad adressrymd

<p><a class="md-button" href="assets/simulator/simulator.html?steg=11" target="_blank" rel="noopener">Öppna Steg 11 i simulatorn (ny flik)</a></p>

Dags för en klassisk 6502-layout: RAM längst ner, I/O i mitten och ROM högst upp.

## Mål

I steg 10 fick jag en fristående dator — men adressrymden var inte vacker. VIA:ns 16 bytes på `$4000` klippte av SRAM-minnet mitt i, och den övre halvan av **62256**-chippet (`$4000`–`$7FFF`) låg helt oanvänd. Det kändes slarvigt.

Nu städar jag upp. SRAM utökas till hela 32 KB (`$0000`–`$7FFF`) genom att ansluta `A14` — hela **62256**-chippet används äntligen. VIA:n flyttas till `$8000`–`$BFFF`, ett 16 KB-stort I/O-fönster i mitten av adressrymden, precis som I/O-portar sitter på riktiga 6502-datorer (Apple II hade I/O på `$C000`, C64 på `$D000`).

Resultatet är en adressrymd utan dött utrymme: RAM längst ner, I/O i ett fönster i mitten och ROM högst upp. Det här är den klassiska 6502-layouten — nu har jag byggt den själv. Fyra kablar och tre NAND-grindar i samma chip — och hela 64 KB har fått ett jobb.

Detta är den väg som *Steve Wozniak* använde i Apple II och som *Ben Eater* visade i sin klassiska 6502-serie.

!!! abstract "Datorns arkitektur i detta steg"

    **CPU:** W65C02S (Äkta) · **RAM:** 62256 SRAM 32 KB (Äkta — full storlek!) · **I/O:** W65C22 VIA (`$8000`) · **ROM:** AT28C256 (`$C000`) · **Klocka:** Arduino

## Nya komponenter

Inga nya kretsar! Det här steget handlar om att *omkoppla det jag redan har*. Jag använder tre av grindarna i en enda **74HC00**: en för EEPROM-avkodningen (`NAND(A15, A14)`) och två för att synkronisera SRAM:ns skrivsignal med `PHI2`. Dessutom en extra kopplingstråd för SRAM:ns `A14` och en för EEPROM:ets `A14`.

| Antal | Komponent | Används till |
|---|---|---|
| 1 | 74HC00 (tre grindar, ¾ av chippet) | EEPROM /CE = NAND(A15, A14) samt klocksynkroniserad SRAM /WE (U4B + U4C) |
| 1 | Kopplingstråd | SRAM A14 (pin 1) → CPU A14 — öppnar den andra halvan av 62256 |
| — | Kopplingstrådar (omkoppling) | Flytta VIA:ns /CS2 och EEPROM:ets /CE till nya avkodningssignaler, samt koppla SRAM /WE via 74HC00 |

## Kopplingsschema

Schemat visar den städade bussen: SRAM tar nedre halvan, VIA mitten och EEPROM toppen — varje enhet på sin egen tydliga region.

![Steg 11 — Adressavkodning och klocksynkroniserat SRAM](pinouts/steg11-adressavkodning.svg)

## Adressavkodning

Allt handlar om vilken enhet som får prata på bussen. Tre enheter, tre chip select-signaler — och en NAND-grind för EEPROM-avkodningen plus två grindar för att synkronisera SRAM:ns skrivsignal med `PHI2`.

??? note "Gamla kartan (steg 10) — problemen"

    ✗ SRAM bara 16 KB: 62256 är ett 32 KB-chip, men `A14` var inte ansluten. Den övre halvan låg död.

    ✗ VIA klippte av minnet: 16 bytes på `$4000` mitt i adressrymden delade RAM:et i två — `$0000`–`$3FFF` använt, `$4000`–`$7FFF` dött.

    ✗ EEPROM-avkodning enkel: bara NOT `A15` — fungerade, men kunde inte samexistera med VIA på samma sida.

??? note "Nya kartan (steg 11)"

    ✓ SRAM 32 KB (`$0000`–`$7FFF`): `A14` ansluts, `/CE` = `A15` direkt (aktivt låg) — hela chippet aktivt när `A15`=0.

    ✓ VIA på `$8000`–`$BFFF`: `A15` → `CS1` (aktivt hög), `A14` → `/CS2` (aktivt låg) — *inga grindar alls*, kretsens egna chip-selects gör jobbet.

    ✓ EEPROM på `$C000`–`$FFFF`: `/CE` = NAND(`A15`, `A14`) — en grind, och `A14` kopplas även till EEPROM:ets `A14` så chippet läser sin övre halva.

    ✓ SRAM `/WE`: synkroniseras med `PHI2` via U4B + U4C, så skrivning sker bara när `R/W`=LÅG och `PHI2`=HÖG. Inga falska skrivningar vid 1 MHz.

### Sanningstabell — vem svarar på vilken adress?

Varje enhet har en egen region — inga fönster, inga speglingar mellan enheter. Adressavkodningen är bara fyra kablar och tre NAND-grindar i samma 74HC00.

| Adressintervall | A15 | A14 | SRAM /CE | VIA CS1·/CS2 | EEPROM /CE | Vem svarar |
|---|---|---|---|---|---|---|
| $0000–$7FFF | 0 | – | LÅG ✓ | – | HÖG | SRAM |
| $8000–$BFFF | 1 | 0 | HÖG | AKTIV ✓ | HÖG | VIA |
| $C000–$FFFF | 1 | 1 | HÖG | – | LÅG ✓ | EEPROM |

VIA: CS1 = A15 (aktivt hög) och /CS2 = A14 (aktivt låg) — aktiveras när A15=1 och A14=0. A0–A3 går till RS0–RS3 och väljer register; de speglas var 16:e byte i fönstret. EEPROM: A14 kopplas också till chippets A14 så det läser övre halvan.

## Kopplingar

Här är vad som ändras jämfört med steg 10. Allt annat — ström, klocka, reset, adress-/databuss till SRAM och EEPROM — är oförändrat.

### SRAM — nu med `A14`

| Pin | Signal | Kopplas till | Varför |
|---|---|---|---|
| 1 | `A14` | CPU A14 (NY!) | Öppnar den andra halvan av 62256 — SRAM blir 32 KB |
| 20 | `/CE` | CPU `A15` direkt (aktivt låg) | LÅG när A15=0 — hela nedre halvan, ingen grind behövs |
| 27 | `/WE` | 74HC00 U4C pin 8 (NY!) | Klocksynkroniserad skrivsignal — LÅG endast när `R/W`=LÅG och `PHI2`=HÖG |

### VIA — flyttad till `$8000`

| Pin | Signal | Kopplas till | Varför |
|---|---|---|---|
| 23 | `/CS2` | CPU `A14` direkt (aktivt låg) | LÅG när A14=0 → VIA vid $8000–$BFFF |
| 24 | `CS1` | CPU `A15` direkt (aktivt hög) | HÖG när A15=1 → övre halvan |
| 38–35 | `RS0–RS3` | CPU A0–A3 (oförändrad) | Väljer register — de speglas var 16:e byte i fönstret |

### EEPROM — övre halvan (`$C000`–`$FFFF`)

| Pin | Signal | Kopplas till | Varför |
|---|---|---|---|
| 20 | `/CE` | NAND-grindens utgång (74HC00 pin 3) | LÅG när A15=1 och A14=1 → $C000–$FFFF |
| 1 | `A14` | CPU `A14` | EEPROM läser sin övre halva — $C000–$FFFF |

### Adressavkodning och SRAM-skrivning — tre NAND-grindar i samma 74HC00

Här är tricket: kretsarnas egna chip-select-pinnar gör avkodningen. SRAM:s `/CE` är aktivt låg, och VIA:n har *två* chip-selects med motsatt polaritet — `CS1` (pin 24, aktivt hög) och `/CS2` (pin 23, aktivt låg). Då matchar adressbitarna kretsarna direkt, och bara EEPROM:s `/CE` behöver en NAND-grind (U4A). De två övriga lediga grindarna i samma 74HC00 (U4B och U4C) används till att synkronisera SRAM:ns skrivsignal med `PHI2`, så att `/WE` bara går LÅG när `R/W`=LÅG och `PHI2`=HÖG. Det kostar inga nya komponenter och gör minnet 100 % stabilt inför 1 MHz-hoppet i steg 12. Aktiveringslogiken finns i sanningstabellen i Adressavkodning-sektionen ovan, och de direktanslutna signalerna står i kretstabellerna ovan.

??? note "📦 Kopplingar — 74HC00 NAND-grindar"

    | Pin | Signal | Kopplas till | Varför |
    |---|---|---|---|
    | 74HC00 — U4A, U4B och U4C (U4D oanvänd) |  |  |  |
    | 1, 2 | `A15`, `A14` (in) | CPU `A15`, CPU `A14` | U4A: NAND(`A15`, `A14`) — HÖG när någon är 0 |
    | 3 | EEPROM `/CE` (ut) | AT28C256 pin 20 | LÅG när A15=1 och A14=1 → $C000–$FFFF |
    | 4, 5 | `R/W` (in) | CPU `R/W` (pin 34), båda ingångarna sammankopplade | U4B: inverterare → ut = NOT(`R/W`) |
    | 6 | NOT(`R/W`) (ut) | U4C pin 9 | HÖG vid skrivning (`R/W`=LÅG) |
    | 9 | NOT(`R/W`) (in) | U4B pin 6 | Ingång till U4C |
    | 10 | `PHI2` (in) | CPU `PHI2` (pin 37) | Ingång till U4C |
    | 8 | SRAM `/WE` (ut) | 62256 pin 27 | U4C: LÅG endast när `R/W`=LÅG och `PHI2`=HÖG |
    | 14, 7 | VCC, GND | +5V, GND | Strömmatning |

    Med den här kopplingen går SRAM:ns `/WE` bara LÅG när CPU:n skriver (`R/W`=LÅG) och klockan är HÖG (`PHI2`=HÖG). Adressbussen, som byter värde medan `PHI2` är LÅG, hinner därmed bli helt stabil innan skrivningen sker — inga falska skrivningar vid 1 MHz.

## Minneskarta

Nu används hela 64 KB, varje enhet på sin egen tydliga region: **SRAM** nedtill, **VIA** i mitten, **EEPROM** upptill.

<div class="memmap">

        <div style="height:100px;display:flex;align-items:stretch;border-bottom:2px solid #d1d5db;border-bottom:2px solid #a855f7">
          <div style="min-height:8px;width:5rem;padding-right:.75rem;display:flex;flex-direction:column;justify-content:space-between;text-align:right">
            <span style="color:#6b7280">$FFFF</span>
            <span style="color:#6b7280">$C000</span>
          </div>
          <div style="flex:1 1 0%;background-color:#f3e8ff;border-left:1px solid #a78bfa;border-right:1px solid #a78bfa;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center">AT28C256 EEPROM — program + vektorer</div>
          <div style="width:3.5rem;text-align:right;color:#6b7280;padding-right:.5rem">16 KB</div>
        </div>
        <div style="height:100px;display:flex;align-items:stretch;border-bottom:2px solid #d1d5db;border-bottom:2px solid #eab308">
          <div style="min-height:16px;width:5rem;padding-right:.75rem;display:flex;flex-direction:column;justify-content:space-between;text-align:right">
            <span style="color:#6b7280">$BFFF</span>
            <span style="color:#6b7280">$8000</span>
          </div>
          <div style="flex:1 1 0%;background-color:#fef9c3;border-left:1px solid #facc15;border-right:1px solid #facc15;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center;font-weight:700">W65C22 VIA — I/O-fönster</div>
          <div style="width:3.5rem;text-align:right;color:#6b7280;padding-right:.5rem">16 KB</div>
        </div>
        <div style="height:200px;display:flex;align-items:stretch;border-bottom:2px solid #d1d5db;border-bottom:2px solid #22c55e">
          <div style="min-height:8px;width:5rem;padding-right:.75rem;display:flex;flex-direction:column;justify-content:space-between;text-align:right">
            <span style="color:#6b7280">$7FFF</span>
            <span style="color:#6b7280">$0000</span>
          </div>
          <div style="flex:1 1 0%;background-color:#dcfce7;border-left:1px solid #4ade80;border-right:1px solid #4ade80;padding-left:.5rem;padding-right:.5rem;display:flex;align-items:center;font-weight:700">62256 SRAM — 32 KB (hela chippet)</div>
          <div style="width:3.5rem;text-align:right;color:#6b7280;padding-right:.5rem">32 KB</div>
        </div>
      
</div>

## Arduino-kod

Ändringarna i Arduinon är minimala — bara tre konstanter och en villkorsändring i `is_eeprom()`. Koden vet nu att SRAM täcker `$0000`–`$7FFF`, VIA bor på `$8000` och EEPROM på `$C000`. Allt annat är tri-state för fysiska kretsar.

??? note "📦 Arduino-kod"

    ```cpp
    --8<-- "Mega_2560_6502/src/step11.inc"
    ```

## Länkskript och assemblerfil — asm/step11/

I steg 8 skapade jag `asm/program.cfg` för Arduino-emuleringen (PROGMEM). Den filen lämnar jag helt orörd så att steg 8 och steg 9 fortsätter fungera. I stället skapar jag en egen katalog `asm/step11/` med programmet och länkskriptet för den nya adressrymden.

Två saker ändras i programmet: VIA:ns register flyttar från `$4000` till `$8000`–`$8003`, och koden startar nu på `$C000` i stället för `$8000`. Det nya länkskriptet `asm/step11/program_step11.cfg` bygger en komplett 32 KB-binär för AT28C256. Den undre halvan (EEPROM `$0000`–`$3FFF`, CPU `$8000`–`$BFFF`) fylls med `$FF` — tack vare att A14 på EEPROM:et är kopplad till CPU A14 läser chippet sin övre halva när CPU:n läser `$C000`–`$FFFF`. Därför hamnar koden på rätt plats i EEPROM:et när hela 32 KB-bilden bränns från adress 0, utan manuella offset-flaggor.

??? note "📦 Länkskript — program_step11.cfg"

    ```cfg
    --8<-- "Mega_2560_6502/asm/step11/program_step11.cfg"
    ```

Programmet byggs automatiskt av `build_asm.py` när PlatformIO körs, men kan också byggas för hand:

``` text title="Terminal"
cd Mega_2560_6502
ca65 -o asm/step11/program_step11.o asm/step11/program_step11.asm
ld65 -C asm/step11/program_step11.cfg -o asm/step11/program_step11.bin asm/step11/program_step11.o
python3 scripts/upload_eeprom.py asm/step11/program_step11.bin /dev/ttyACM1
```

Koden läggs i `$C000`–`$FFFF` (ROM, 16 KB) och reset-vektorn ligger som alltid på `$FFFA`–`$FFFF`. Resultatet är en 32 768 bytes stor EEPROM-bild, klar att brännas direkt från EEPROM-adress 0.

## Kontrollista innan strömpåslag

- [ ] `SRAM A14` (pin 1) och `EEPROM A14` (pin 1) är anslutna till `CPU A14`
- [ ] `SRAM /CE` (pin 20) är direkt kopplad till `CPU A15`
- [ ] `VIA CS1` (pin 24) till `A15` och `VIA /CS2` (pin 23) till `A14`
- [ ] `SRAM /WE` (pin 27) går via den klocksynkroniserade `74HC00`-utgången (pin 8)
- [ ] EEPROM är ombränt med `asm/step11/program_step11.bin`

## Exempel på körning

När jag laddat upp koden och startat datorn ser jag i seriemonitorn att enheterna svarar på sina nya adresser:

=== "Terminal"

    ```text
    Steg 11 — städad adressrymd
    SRAM 32 KB ($0000-$7FFF), VIA ($8000), EEPROM ($C000+)
    CPU startad.

    R $FFFC  ← RESET-VEKTOR LÅG (EEPROM)
    R $FFFD  ← RESET-VEKTOR HÖG (EEPROM)
    R $C000  ← EEPROM
    R $C001  ← EEPROM
    W $0200  ← SRAM            (variabel skrivning)
    W $8000  ← VIA: 01         (LCD-kommando via VIA)
    W $8001  ← VIA: 05         (registerval)
    ...
    W $8000  ← VIA: 3D         (tecknet "=")
    ...
    ```

=== "LCD 16×2"

    ```text
    = 6502 VIA LCD =
    Hello, W65C02S!
    ```

Samma program som steg 8–10, men VIA:n adresseras nu på `$8000` istället för `$4000` (VIA_ORB = `$8000`, VIA_ORA = `$8001`). Programmet ligger i `asm/step11/program_step11.asm` och byggs mot `asm/step11/program_step11.cfg`.

Lägg märke till skillnaden mot steg 10: SRAM-skrivningar kan nu ske var som helst i `$0000`–`$7FFF`, VIA:n svarar på `$8000` och EEPROM på `$C000`. Bussloggen visar tydligt vilken enhet som pratar.

!!! tip "Prova själv!"

    1. Skriv och läs en testbyte högt uppe i den nyöppnade övre halvan av SRAM, till exempel på adress `$6000` (som tidigare låg död i Steg 9–10!), och verifiera i seriemonitorn att `← SRAM` svarar.
    2. Mät på `74HC00` pin 8 (`SRAM /WE`) medan du stegar en skrivinstruktion och se hur skrivpulsen bara aktiveras när `PHI2` är HÖG.

## Så här felsöker man

Här är några saker man kontrollerar:

- Läser CPU:n `$FFFC`/`$FFFD` men hoppar till fel adress? Då är EEPROM:ets `/CE` förmodligen inte rätt avkodat. Man kontrollerar NAND-grinden (74HC00 pin 3) — den måste ge LÅG när `A15`=1 och `A14`=1.
- Svarar VIA:n inte på `$8000`? Då kontrollerar man `CS1` (pin 24) = `A15` (hög) och `/CS2` (pin 23) = `A14` (låg) — VIA:n kräver båda samtidigt. Man dubbelkollar att `RS0–RS3` fortfarande går till `A0–A3`.
- Är SRAM fortfarande bara 16 KB? Då är `A14` (SRAM pin 1) inte ansluten. Utan den kan processorn inte nå `$4000`–`$7FFF`.
- Busskrockar? Då kan två enheter svara samtidigt om avkodningen är fel. Man mäter `/CE` och `/CS2` medan CPU:n läser — exakt en ska vara LÅG.
- Kraschar programmet vid `$8000`? Då placerade länkskriptet kod i VIA-fönstret. Man kontrollerar `asm/step11/program_step11.cfg` — ROM ska börja på `$C000`, inte tidigare.

## Vad händer härnäst?

Nu återstår bara en enda tråd till Arduinon som datorn faktiskt behöver: klockpulsen på `PHI2` (och reset). I Steg 12 ersätter jag Arduinon med en 1 MHz kristallklocka och gör datorn helt fristående.
