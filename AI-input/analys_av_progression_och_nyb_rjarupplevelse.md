# Progression, luckor och nybörjarupplevelse — `6502.smutje.se`

## 1. Helhetsomdöme om stegen och progressionen

Grundidén i projektet — **"Arduino som startmotor som stegvis avvecklar sig själv"** — är pedagogiskt sett i absolut toppklass.

Jämfört med den välkända *Ben Eater*-serien löser ditt upplägg de tre största trösklarna som brukar få nybörjare att ge upp ett 6502-bygge:
1. **Ingen dyr specialhårdvara i starten:** Byggaren slipper börja med att bygga en 555-klockmodul på ett eget kopplingsdäck och köpa en separat USB-EEPROM-brännare för 800 kr innan processorn ens har visat ett livstecken.
2. **Inbyggd röntgenblick:** Eftersom Arduinon loggar varje klockcykel i seriemonitorn ser nybörjaren direkt *vad* processorn försöker göra, istället för att stirra på ett dött kopplingsdäck.
3. **Sekundsnabb feedbackloop:** Att kunna ändra sitt 6502-program och ladda upp det på två sekunder i Steg 3–9 uppmuntrar till lek och experimenterande.

### Tempot genom serien
* **Steg 1–6 ( Guldläge ):** Här är progressionen nästan perfekt. Varje steg tillför exakt *en* ny sak (ström/klocka -> adressbuss -> databuss -> knappar/SYNC -> LCD på Arduino -> 9 bytes egen maskinkod). Belöningen kommer omedelbart i varje kapitel.
* **Steg 7–9 ( Brant backe ):** Här ökar komplexiteten markant, både i antal kablar och i abstraktionsnivå.
* **Steg 10–12 ( Stark final ):** Känslan i att ersätta Arduinon med EEPROM, städa minneskartan och till sist klippa navelsträngen med en $1\text{ MHz}$ kristalloscillator ger ett väldigt tillfredsställande avslut på berättelsen.

---

## 2. Tre friktionspunkter i stegordningen (och hur de kan jämnas ut)

### A. Steg 7 och Steg 8 ligger i "omvänd" ordning — och Steg 7 gör för mycket på en gång
I **Steg 7** kopplar nybörjaren för första gången in två nya IC-kretsar (`W65C22 VIA` + `74HC00`), drar om hela LCD-displayen från 4-bitarsläge till 8-bitarsläge *och* möts av ett C++-program med hundratals rader råa hex-anrop (`write_mem(next++, 0x8D)`). Först i **Steg 8** introduceras assemblern `ca65`.

Om skärmen förblir blank i Steg 7 är det mycket svårt för en nybörjare att veta om felet sitter i:
1. `74HC00`-adressavkodningen,
2. `VIA`-busskopplingen,
3. de 10 kablarna mellan `VIA` och `LCD`,
4. LCD-initieringssekvensen, eller
5. en felaktig byte i `write_mem()`-listan.

**Förslag på förenkling:**
* **Alternativ 1 (Minst ingrepp — "Blinka en LED på VIA först"):** Låt första halvan av Steg 7 bara koppla in `VIA` + `74HC00` och sätta **en enda lysdiod på `PB0`**. Ett 6502-program på 8 bytes som blinkar lysdioden bevisar på 5 minuter att CPU, buss, `74HC00` och `VIA` pratar med varandra. Därefter kopplar man tryggt på LCD:n!
* **Alternativ 2 (Bäst flöde — Byt plats på Steg 7 och Steg 8):** Introducera `ca65`-assemblern redan på det lilla räknarprogrammet från Steg 6 (ingen ny hårdvara, bara 9 bytes kod att förstå i `.asm`!). När byggaren sedan kliver in i VIA + LCD-steget har hen redan en riktig assembler och slipper någonsin se ett 200-bytes LCD-program skrivet som råa hex-bytes i C++.

### B. "Omkopplingsskulden" mellan Steg 9, 10 och 11
I Steg 7–10 ligger VIA på `$4000`, i Steg 9 används alla fyra grindar i en `74HC00`, och i Steg 10 måste byggaren skaffa en **andra `74HC00`** för EEPROM — bara för att i Steg 11 riva upp avkodningen, plocka bort den extra `74HC00`-kretsen och flytta VIA till `$8000` och EEPROM till `$C000`.
* **Risk för nybörjare:** Varje gång man drar ur och flyttar sladdar på ett redan fullpackat kopplingsdäck ökar risken för glappkontakt och följdfel. Dessutom känns det onödigt att köpa en extra `74HC00` som bara används under ett enda mellansteg.
* **Förslag:** Antingen väljer man Steg 11:s eleganta adresskarta redan från början (VIA på `$8000` i Steg 7 kräver *ingen* `74HC00` alls eftersom `CS1 = A15` och `/CS2 = A14` räcker direkt på VIA-kretsen!), **eller** så förvarnar man tydligt i Steg 7–10: *"Vi bygger en enkel provisorisk adresskarta först och städar upp den i Steg 11"* — och visar hur den befintliga inverterade `A15`-signalen på pin 3 i den *första* `74HC00`-kretsen redan räcker för EEPROM `/CE` i Steg 10 (då slipper man köpa krets nummer två helt!).

### C. Kravet på *två* Arduino Mega 2560 i Steg 10
Att kräva två stycken Arduino Mega 2560 dubblar kostnaden för projektets dyraste komponent, trots att programmeraren bara används några minuter i Steg 10–12.
* **Förslag:** Behåll gärna två-Arduino-flödet som det bekväma huvudspåret, men lägg till en liten tipsruta (*"Har du bara en Arduino Mega?"*) som förklarar att man kan spara sin koppling eller i Steg 12 (när datorns Arduino ändå har tagits bort!) använda samma Arduino Mega på ett litet separat kopplingsdäck för att bränna om EEPROM-kretsen. *(Bonusinsikt för avancerade läsare: W65C02S har pinnen `BE` [Bus Enable, pin 36] som helt kopplar loss processorn från bussarna när den dras LÅG — vilket i teorin tillåter programmering på plats).*

---

## 3. Vad saknas i projektet idag?

### 1. En inköpslista (BOM) och verktygslista på själva webbplatsen (`docs/index.md`)
I repots `README.md` finns en utmärkt komponenttabell för hela projektet, men för en besökare som går in på själva webbplatsen (`6502.smutje.se`, dvs. `docs/index.md`) **saknas en samlad inköpslista, verktygslista och stegöversikt**!
* En nybörjare som landar på startsidan vill direkt veta:
  - *Vad behöver jag köpa hem innan jag börjar?* (Kretsar, antal kopplingsdäck, kopplingstråd, $12\text{ V}$ DC-adapter, multimeter).
  - *Vilken mjukvara behöver jag installera?* (VS Code, PlatformIO, Python 3, `cc65` — idag dyker `cc65` upp som en överraskning först i Steg 8).
  - *Hur ser hela resan ut i 12 steg?*

### 2. Fysisk planering av kopplingsdäcken ("Kvarterskarta" i Steg 1)
Det vanligaste nybörjarfelet på breadboard-datorer är att man sätter CPU:n mitt på ett enda kopplingsdäck i Steg 1, och i Steg 7–10 upptäcker att det inte finns plats för VIA, SRAM, EEPROM och oscillator — varpå man måste riva hela bygget och börja om.
* **Saknas:** En enkel blockskiss i Steg 1 som visar hur man lägger ihop t.ex. **3 eller 4 stycken 830-håls kopplingsdäck** bredvid varandra och reserverar plats redan från start:
  - *Däck 1:* Klocka/Oscillator + W65C02S CPU
  - *Däck 2:* 62256 SRAM + AT28C256 EEPROM + 74HC00
  - *Däck 3:* W65C22 VIA + LCD 16x2 + knappar
  - *Bredvid:* Arduino Mega 2560

### 3. Input *till 6502-datorn* och hårdvaruavbrott (`/IRQ`) — ett naturligt Steg 13!
Fram till Steg 11 sitter tryckknapparna kopplade till *Arduinon* (för att stega klockan). När Arduinon kopplas bort i Steg 12 är den färdiga 6502-datorn helt envägs — den kan skriva till LCD:n, men användaren kan inte styra programmet alls. Dessutom hålls `/IRQ` bara passivt hög genom alla 12 steg.
* **Förslag på ett valfritt Steg 13 ("Knappar och avbrott med VIA"):**
  - Koppla två tryckknappar till lediga VIA-pinnar (t.ex. `PA4`/`PA5` eller `CA1` + VIA `/IRQ` -> CPU `/IRQ`).
  - Låt 6502-datorn räkna knapptryckningar, styra en liten meny på LCD:n eller köra ett litet reaktionsspel/stoppur i $1\text{ MHz}$.
  - Det knyter ihop hela berättelsen: plötsligt förstår nybörjaren *varför* vi satte ett $10\text{ k}\Omega$ pull-up-motstånd på `/IRQ` i Steg 1 och varför det finns en `IRQ`-vektor på `$FFFE` i länkskriptet!

### 4. De sista två kopplingsschemana (Steg 11 och Steg 12)
Som noterat i buggplanen har Steg 11 och Steg 12 just nu texten `"Schema kommer snart"`. Eftersom Steg 11 gör om adressavkodningen och Steg 12 lägger till två nya kretsar (`16 MHz`-oscillator + `74HC393`) är visuella scheman här avgörande för att nybörjaren ska våga slutföra bygget.

---

## 4. Hur gör man projektet ännu enklare och tydligare för en nybörjare?

### 1. Aktivera klickbara "Innan du slår på strömmen"-checklistor
I din `mkdocs.yml` har du redan aktiverat tillägget `pymdownx.tasklist` med `clickable_checkbox: true`, men det används inte på sidorna ännu! På kopplingsdäck älskar nybörjare att kunna bocka av fysiska kontroller i webbläsaren medan de bygger:
```markdown
### Kontrollista innan strömpåslag
- [ ] Halvmånen (jackmarkeringen) på W65C02S pekar åt vänster/uppåt enligt schemat
- [ ] Mät med multimeter: det är INTE kortslutning mellan `+5V` och `GND`
- [ ] `100 nF`-kondensatorn sitter så nära pin 8 (`VDD`) och pin 21 (`VSS`) som möjligt
- [ ] Alla 8 motstånd på `$100\text{ }\Omega$` sitter på databussen `D0–D7`
```

### 2. Varning för de två klassiska kopplingsdäcks-fällorna i Steg 1
Två fysiska fällor stoppar nästan hälften av alla nybörjare som bygger på breadboard:
1. **Delade strömskenor:** Många långa kopplingsdäck (BB830) har ett osynligt avbrott mitt på de röda/blå `+5V`/`GND`-skenorna (där den röda/blå linjen har ett litet mellanrum). Om man inte sätter små byglar över mitten får halva datorn ingen ström. En liten illustrationsbild på detta i Steg 1 sparar timmar av felsökning!
2. **Färgkodning av kablar:** Föreslå ett konsekvent färgschema redan i Steg 1–3 (t.ex. *Röd* = `+5V`, *Svart* = `GND`, *Gul* = Adressbuss `A0–A15`, *Blå* = Databuss `D0–D7`, *Grön/Vit* = Kontrollsignaler `PHI2`, `R/W`, `/RESET`). Ett färgkodat kopplingsdäck är tio gånger lättare att felsöka i Steg 9 än ett bygge med slumpmässiga kabelfärger.

### 3. Visuell "Statusmätare: Vad är äkta kisel just nu?" överst i varje steg
Nybörjare tappar ibland greppet om vad som just nu sköts av Arduino och vad som sköts av riktiga kretsar. En liten återkommande statusrad direkt under `## Mål` ger omedelbar orientering:
> **Datorns status i Steg 9:**
> **CPU:** W65C02S (Äkta) · **I/O:** W65C22 VIA (Äkta) · **RAM:** 62256 SRAM (Äkta — NYTT!) · **ROM:** Arduino · **Klocka:** Arduino ($500\text{ Hz}$)

I Steg 12 lyser hela raden grönt med enbart äkta hårdvara — en stark visuell röd tråd genom hela serien!

### 4. Ett inbyggt "Kabeltest-läge" i Arduinon (Steg 2 & 3)
När en nybörjare kopplar 16 adresskablar och 8 datakablar händer det väldigt ofta att två kablar hamnar i fel ordning (t.ex. `A4` och `A5` skiftade).
* Eftersom CPU:n i Steg 3 och Steg 6 räknar linjärt genom adresserna (`$8000, $8001, $8002, $8003, $8004...`) kan Arduinon med 10 rader kod i `setup()` automatiskt kontrollera om adresserna ökar med `+1` för varje `NOP` och skriva ut en supertydlig diagnos på svenska:
  > `"VARNING: Adressen hoppade från $8000 till $8002 istället för $8001 — kontrollera kabeln för A0 och A1!"`
* En sådan självkontroll förvandlar Arduinon till en personlig labbassistent.

### 5. Återinför "Prova själv!" och "Nästa steg" i slutet av varje kapitel
I den äldre HTML-analysen (`PEDAGOGIK.md`) fanns små experiment och framåtblickande avslut planerade, men dessa saknas i dagens `docs/*.md`.
* Ett litet `!!! tip "Prova själv innan du går vidare"` med 1–2 ofarliga mikro-experiment i slutet av varje steg (t.ex. i Steg 6: *"Ändra `INX` (`0xE8`) till `DEX` (`0xCA`) — vad händer med räknaren på LCD-skärmen?"*) förvandlar läsaren från passiv kabelkopplare till aktiv problemlösare.

---

## 5. Prioriteringsmatris (Insats vs. Effekt)

| Förbättring | Arbetsinsats | Effekt för nybörjare | Rekommendation |
| :--- | :--- | :--- | :--- |
| **Inköpslista (BOM), verktyg & stegkarta på `docs/index.md`** | Liten | Mycket hög | Gör direkt |
| **Klickbara kontrollistor (`- [ ]`) + varning för delade strömskenor i Steg 1** | Liten | Mycket hög | Gör direkt |
| **"Statusrad" (Äkta kisel vs. Arduino) överst i Steg 1–12** | Liten | Hög | Gör direkt |
| **"Prova själv"-ruta + "Vad händer härnäst?" i slutet av varje steg** | Medel | Hög | Gör snart |
| **Kopplingsdäcks-karta ("Kvarterskarta" över 3–4 breadboards)** | Medel | Mycket hög | Gör snart |
| **Färdigställ kopplingsscheman för Steg 11 och Steg 12** | Medel | Mycket hög | Gör snart |
| **Dela upp eller kasta om Steg 7/8 (LED på VIA först eller `ca65` före VIA)** | Medel/Stor | Hög | Överväg vid v2 |
| **Steg 13 — Fysiska knappar & `/IRQ`-avbrott på den fristående datorn** | Medel | Hög (knyter ihop allt) | Perfekt bonussteg |