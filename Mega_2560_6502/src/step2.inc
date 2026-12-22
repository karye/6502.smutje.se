// ==============================================================
// Steg 2 — Adressbuss och reset-sekvens
// ==============================================================
// CPU:ns 16 adresslinjer (A0–A15) kopplas till Arduinons analoga
// portar. Efter kontrollerad reset läser CPU:n alltid från
// $FFFC och $FFFD — reset-vektorn — oavsett vad som finns där.

#include <Arduino.h>

// --- Pindefinitioner ---
#define PHI2 2   // Arduino D2 → CPU pin 37 (klocka)
#define RESB 4   // Arduino D4 → CPU pin 40 (reset, aktiv låg)

#define CLOCK_HZ 500                         // Klockfrekvens i Hz
#define CLOCK_DELAY (1000 / (CLOCK_HZ * 2))  // ms per klockfas

// --- pulse() — en komplett klockcykel ---
// PHI2 växlar LÅG→HÖG→LÅG. CPU:n lägger ut nästa adress
// på stigande flank och håller den stabil under hela höga fasen.
void pulse() {
  digitalWrite(PHI2, LOW);
  delay(CLOCK_DELAY);         // Låg fas — CPU:n förbereder nästa adress
  digitalWrite(PHI2, HIGH);
  delay(CLOCK_DELAY);         // Hög fas — adressen är giltig
}

// --- Kabeltest: hjälpfunktioner ---
uint8_t count_bits(uint16_t value) {
  uint8_t count = 0;
  while (value) {
    count += value & 1;
    value >>= 1;
  }
  return count;
}

uint8_t addr_pin(uint8_t bit) {
  static const uint8_t pins[16] = {
    9, 10, 11, 12, 13, 14, 15, 16,
    17, 18, 19, 20, 22, 23, 24, 25
  };
  return pins[bit & 0x0F];
}

void print_addr_diff(uint16_t diff) {
  bool first = true;
  for (uint8_t bit = 0; bit < 16; bit++) {
    if (diff & (1u << bit)) {
      if (!first) Serial.print(", ");
      Serial.print("A");
      Serial.print(bit);
      Serial.print(" (CPU pin ");
      Serial.print(addr_pin(bit));
      Serial.print(" -> Arduino A");
      Serial.print(bit);
      Serial.print(")");
      first = false;
    }
  }
}

// --- kabeltest_reset() — kontrollera $FFFC -> $FFFD i startsekvensen ---
void kabeltest_reset(uint16_t *addrs, int count) {
  int fffc_index = -1;
  for (int i = 0; i < count; i++) {
    if (addrs[i] == 0xFFFC) {
      fffc_index = i;
      break;
    }
  }

  if (fffc_index >= 0 && fffc_index + 1 < count && addrs[fffc_index + 1] == 0xFFFD) {
    Serial.println("[OK] Kabeltest: Reset-vektorn $FFFC -> $FFFD hittades! Alla 16 adresslinjer ser friska ut.");
    return;
  }

  bool still = true;
  for (int i = 0; i < count; i++) {
    if (addrs[i] != 0x0000 && addrs[i] != 0xFFFF) {
      still = false;
      break;
    }
  }
  if (still) {
    Serial.println("[TIPS] Kabeltest: Adressbussen står stilla — kontrollera att BE (pin 36) har +5V och att /RESET (pin 40) går till D4.");
    return;
  }

  if (fffc_index >= 0 && fffc_index + 1 < count) {
    uint16_t diff = addrs[fffc_index + 1] ^ 0xFFFD;
    Serial.print("[TIPS] Kabeltest: Förväntade $FFFD efter $FFFC — kontrollera adresskabel ");
    print_addr_diff(diff);
    Serial.println("!");
    return;
  }

  for (int i = 0; i < count; i++) {
    if (count_bits(addrs[i] ^ 0xFFFC) <= 3) {
      uint16_t diff = addrs[i] ^ 0xFFFC;
      Serial.print("[TIPS] Kabeltest: Förväntade $FFFC men läste $");
      Serial.print(addrs[i], HEX);
      Serial.print(" — kontrollera adresskabel ");
      print_addr_diff(diff);
      Serial.println("!");
      return;
    }
  }

  Serial.println("[TIPS] Kabeltest: Reset-vektorn $FFFC -> $FFFD hittades inte — kontrollera adressbuss, BE (pin 36) och /RESET (pin 40).");
}

// --- setup() — konfigurera och kör reset-sekvens ---
void setup() {
  Serial.begin(115200);
  pinMode(PHI2, OUTPUT);       // Arduino driver klockan
  pinMode(RESB, OUTPUT);       // Arduino styr reset

  // Portregister — läs 8 bitar åt gången (mycket snabbare än digitalRead!)
  DDRK = 0x00;                 // PORTK (A8–A15) = INPUT, läser CPU A8–A15
  DDRF = 0x00;                 // PORTF (A0–A7)  = INPUT, läser CPU A0–A7

  Serial.println("Steg 2 — Adressbuss och reset");

  // --- Reset-sekvens ---
  // W65C02S kräver minst 2 klockcykler med RESB låg. Vi kör 5.
  digitalWrite(RESB, LOW);     // Håll CPU i reset
  for (int i = 0; i < 5; i++) pulse();
  digitalWrite(RESB, HIGH);    // Släpp reset — CPU:n startar!

  // CPU:n läser nu automatiskt reset-vektorn $FFFC/$FFFD.
  // Vi fångar de första adresserna och låter kabeltestet analysera dem.
  uint16_t boot_addrs[10];
  for (int i = 0; i < 10; i++) {
    digitalWrite(PHI2, LOW);
    delay(CLOCK_DELAY);
    boot_addrs[i] = (PINF << 0) | (PINK << 8);
    Serial.print("R $");
    Serial.println(boot_addrs[i], HEX);
    digitalWrite(PHI2, HIGH);
    delay(CLOCK_DELAY);
  }
  kabeltest_reset(boot_addrs, 10);
  Serial.println("Klar — nu loopar vi:");
}

// --- loop() — läs och skriv ut adressbussen i varje cykel ---
void loop() {
  digitalWrite(PHI2, LOW);
  delay(CLOCK_DELAY);

  // Läs adressbussen medan PHI2 är låg — adressen är redan giltig
  uint16_t addr = (PINF << 0) | (PINK << 8);
  // PINF = CPU A0–A7  (låg byte)
  // PINK = CPU A8–A15 (hög byte)

  digitalWrite(PHI2, HIGH);
  delay(CLOCK_DELAY);

  // Skriv ut till serieövervakaren
  Serial.print("R $");          // R = Read (CPU:n läser alltid i steg 2)
  Serial.println(addr, HEX);   // Adress i hexadecimalt format
}
