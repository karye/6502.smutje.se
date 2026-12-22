// ==============================================================
// Steg 10 — EEPROM-programmerare (andra Arduino Mega)
// ==============================================================
// Tar emot en .bin-fil över serieporten, bränner den på
// AT28C256, och låter Python-skriptet verifiera byte för byte.
// Körs EN gång i setup().
//
// Använd med: python3 scripts/upload_eeprom.py asm/program_step10.bin /dev/ttyACM0
// Detta är en separat Arduino — INTE samma som datorns klocka/diagnostik.
//
// Protokoll (från upload_eeprom.py):
//   'P' + page_index (0–127) + 256 bytes  → bränn en sida, svarar "OK <index>"
//   'R' + page_index (0–127)              → läs en sida, svarar 256 råa bytes
//   'D'                                   → klart

#include <Arduino.h>

// --- Pindefinitioner ---
#define WE 2       // Arduino D2 → AT28C256 /WE (pin 27)
#define OE 3       // Arduino D3 → AT28C256 /OE (pin 22)

#define EEPROM_SIZE 32768  // 32 KB = 32 768 bytes
#define PAGE_SIZE   256
#define PAGES_TOTAL (EEPROM_SIZE / PAGE_SIZE)  // 128 sidor

// --- Buffert för mottagen data ---
// Arduino Mega har 8 KB SRAM — för lite för hela 32 KB.
// Vi använder därför ett sid-indelat protokoll: 256 bytes åt gången.
uint8_t page[PAGE_SIZE];

// --- read_eeprom() — läs en byte från EEPROM ---
uint8_t read_eeprom(uint16_t addr) {
  // Sätt adress
  PORTF = addr & 0xFF;         // A0–A7  (PORTF = Arduino A0–A7)
  PORTK = (addr >> 8) & 0x7F;  // A8–A14 (PORTK = Arduino A8–A14, bit 7 oanvänd)

  DDRA = 0x00;                  // PORTA = INPUT (tri-state)
  digitalWrite(OE, LOW);        // /OE låg → EEPROM kör ut data
  delayMicroseconds(1);         // Vänta på utgångsdata
  uint8_t data = PINA;          // Läs D0–D7
  digitalWrite(OE, HIGH);       // /OE hög → EEPROM tri-state
  return data;
}

// --- write_eeprom() — bränn en byte till EEPROM ---
// Om byten redan har rätt värde hoppar vi över den direkt — det tar
// bara några mikrosekunder och gör att redan raderade 0xFF-celler
// (och oförändrade bytes) går blixtsnabbt.
// Annars pulsas /WE kort låg och vi pollar DATA tills byten är klar,
// med en säkerhets-timeout på 15 ms.
void write_eeprom(uint16_t addr, uint8_t data) {
  if (read_eeprom(addr) == data) {
    return;                       // Redan rätt värde — ingen bränning behövs
  }

  // Sätt adress
  PORTF = addr & 0xFF;
  PORTK = (addr >> 8) & 0x7F;

  // Sätt data
  DDRA = 0xFF;                  // PORTA = OUTPUT
  PORTA = data;                 // Lägg ut data på D0–D7
  digitalWrite(OE, HIGH);       // /OE hög — vi ska inte läsa nu

  // Bränn: kort /WE-puls (AT28C256 sköter själva skrivtiden internt)
  digitalWrite(WE, LOW);
  delayMicroseconds(1);
  digitalWrite(WE, HIGH);

  DDRA = 0x00;                  // Tri-state databussen

  // Polla DATA tills byten är klar (max 15 ms)
  unsigned long start = millis();
  while (read_eeprom(addr) != data) {
    if (millis() - start > 15) {
      break;                    // Timeout — Python-verifieringen rapporterar felet
    }
  }
}

// --- setup() — ta emot data, bränn, verifiera via Python ---
void setup() {
  Serial.begin(115200);
  pinMode(WE, OUTPUT);  digitalWrite(WE, HIGH);
  pinMode(OE, OUTPUT);  digitalWrite(OE, HIGH);
  DDRF = 0xFF;   // Adress A0–A7 = OUTPUT
  DDRK = 0xFF;   // Adress A8–A14 = OUTPUT
  DDRA = 0x00;   // Data = INPUT (tri-state från start)

  Serial.println("AT28C256 EEPROM-programmerare");
  Serial.println("Redo att ta emot .bin-fil...");
  Serial.println("Skicka data med: python3 scripts/upload_eeprom.py program.bin");

  while (true) {
    // Vänta på kommando från Python-skriptet
    while (Serial.available() < 1);
    char cmd = Serial.read();

    if (cmd == 'P') {
      // 'P' + sidindex + 256 bytes data
      while (Serial.available() < 1);
      uint8_t page_index = Serial.read();
      if (page_index >= PAGES_TOTAL) {
        Serial.println("FEL: ogiltigt sidindex");
        continue;
      }

      int bytes_read = Serial.readBytes((char*)page, PAGE_SIZE);
      if (bytes_read != PAGE_SIZE) {
        Serial.print("FEL: endast ");
        Serial.print(bytes_read);
        Serial.println(" bytes mottagna (väntade 256)");
        return;
      }

      uint16_t base_addr = (uint16_t)page_index * PAGE_SIZE;
      for (int i = 0; i < PAGE_SIZE; i++) {
        write_eeprom(base_addr + i, page[i]);
      }

      Serial.print("OK ");
      Serial.println(page_index);
    }
    else if (cmd == 'R') {
      // 'R' + sidindex → 256 råa bytes från EEPROM
      while (Serial.available() < 1);
      uint8_t page_index = Serial.read();
      if (page_index >= PAGES_TOTAL) {
        Serial.println("FEL: ogiltigt sidindex");
        continue;
      }

      uint16_t base_addr = (uint16_t)page_index * PAGE_SIZE;
      for (int i = 0; i < PAGE_SIZE; i++) {
        page[i] = read_eeprom(base_addr + i);
      }
      Serial.write(page, PAGE_SIZE);
    }
    else if (cmd == 'D') {
      // 'DONE' — alla sidor mottagna och verifierade av Python
      Serial.println("Alla sidor klara.");
      break;
    }
    else {
      Serial.print("Okänt kommando: ");
      Serial.println(cmd);
    }
  }

  Serial.println("KLAR");
}

void loop() {
  // Tom — allt sker i setup()
}
