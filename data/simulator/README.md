# Simulatorns datamodell

Här samlas den datadrivna delen av kopplingsdäckssimulatorn. Målet är att
placering av kretsar, vilka kablar som finns och hur de dras ska kunna läsas
och kontrolleras utan att gräva i `simulator.html`.

## Filer

| Fil | Innehåll | Fas |
|---|---|---|
| `schema.json` | JSON Schema för modellen nedan | 0 (klar) |
| `boards.json` | Brädornas fasta fysik (däck, kolumner, rader) | 1 |
| `component-types.json` | Krets- och komponenttyper med pinout | 1 |
| `placements.json` | Placering per steg (däck, kolumn, frånSteg) | 1 |
| `nets.json` | Logiska kablar med pinreferenser, nät, text och kategori | 2 |
| `routes.json` | Kabelgator och ruttregler (spår, kanalrader) | 3 |

`scripts/build_simulator_data.py` (fas 1) läser JSON-filerna, validerar dem mot
schemat och skriver `docs/assets/simulator-data.js` (`window.SIMULATOR_DATA`),
som checkas in och laddas med `<script src>` av simulatorn. Inga `fetch`-anrop,
så allt fungerar även lokalt via `file://`.

## Skilj på tre lager

1. **Placering** – var en krets sitter (`placements.json`). Ändra här för att flytta något.
2. **Nät** – vad som är kopplat till vad (`nets.json`). Använder `krets.pinN` eller `{deck, col, row}`.
3. **Rutt** – hur kabeln ritas (`routes.json`). Får ändras fritt utan att kopplingarna ändras.

## Kontroll och snapshots

`scripts/simulator-check.js` kör simulatorns SVG-generering i en Node-sandbox
utan webbläsare och kan:

```bash
node scripts/simulator-check.js --verify           # kontrollera snapshots och layout (CI)
node scripts/simulator-check.js --dump /tmp/snap   # skriv ut <steg>.svg för visuell diff
node scripts/simulator-check.js --layout           # skriv layoutrapport som JSON
node scripts/simulator-check.js --update-baseline  # uppdatera baslinjer medvetet
```

- `tests/simulator-svg-hashes.json` – SHA-256 för den renderade SVG:n per steg.
  Ändras utseendet oavsiktligt fångas det av `--verify`.
- `tests/simulator-layout-baseline.json` – kända korsningar mellan kablar och
  kretskroppar samt antal kablar som delar lodrät kanal. Nya korsningar eller
  fler delade kanaler får kontrollen att falla. Målet är att baslinjen så
  småningom ska vara tom.
