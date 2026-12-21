#!/usr/bin/env python3
"""upload_eeprom.py — skicka .bin-fil till AT28C256 EEPROM-programmerare.

Skickar en sida (256 bytes) i taget, hoppar som standard över sidor som
bara består av 0xFF (redan raderade), och verifierar därefter varje sida
byte för byte genom att läsa tillbaka den från EEPROM:et.

Användning:
    python3 scripts/upload_eeprom.py program_step10.bin /dev/ttyACM0 [--full]
"""

import argparse
import serial
import sys
import time

PAGE_SIZE = 256
EEPROM_SIZE = 32768
PAGES_TOTAL = EEPROM_SIZE // PAGE_SIZE


def write_command(ser, cmd):
    ser.write(cmd)
    ser.flush()


def read_ack(ser):
    """Läs en textrad från Arduinon."""
    line = ser.readline().decode(errors="replace").strip()
    return line


def read_exact(ser, count, timeout=5.0):
    """Läs exakt count bytes från serieporten."""
    buf = bytearray()
    deadline = time.time() + timeout
    while len(buf) < count and time.time() < deadline:
        chunk = ser.read(count - len(buf))
        if chunk:
            buf.extend(chunk)
    return bytes(buf)


def upload(bin_path, port, baud=115200, full=False):
    with open(bin_path, "rb") as f:
        data = f.read()

    if len(data) > EEPROM_SIZE:
        print(f"FEL: {bin_path} är {len(data)} bytes — max {EEPROM_SIZE}")
        sys.exit(1)

    # Padda till hela 32 KB med 0xFF (tom EEPROM-byte)
    if len(data) < EEPROM_SIZE:
        data = data + b"\xFF" * (EEPROM_SIZE - len(data))

    pages = [data[i * PAGE_SIZE:(i + 1) * PAGE_SIZE] for i in range(PAGES_TOTAL)]
    skipped_pages = [
        i for i, page in enumerate(pages)
        if not full and all(b == 0xFF for b in page)
    ]
    skipped_set = set(skipped_pages)
    pages_to_write = [i for i in range(PAGES_TOTAL) if i not in skipped_set]

    print(f"Öppnar {port}...")
    ser = serial.Serial(port, baud, timeout=5)
    time.sleep(2)  # Vänta på Arduino-reset
    ser.reset_input_buffer()

    try:
        print(f"Skickar {len(data)} bytes ({PAGES_TOTAL} sidor)...")
        if skipped_pages:
            print(f"Hoppar över {len(skipped_pages)} tomma 0xFF-sidor "
                  f"(använd --full för att skriva dem ändå).")

        for page_index in pages_to_write:
            page = pages[page_index]
            addr = page_index * PAGE_SIZE
            write_command(ser, b"P" + bytes([page_index]) + page)
            ack = read_ack(ser)
            if ack != f"OK {page_index}":
                print(f"FEL: sida {page_index + 1}/{PAGES_TOTAL} "
                      f"(adress ${addr:04X}) — oväntat svar: '{ack}'")
                sys.exit(1)
            print(f"Sida {page_index + 1}/{PAGES_TOTAL} "
                  f"(adress ${addr:04X}) ... OK")

        if skipped_pages:
            print(f"Skrev {len(pages_to_write)} sidor, "
                  f"hoppade över {len(skipped_pages)} tomma 0xFF-sidor.")
        else:
            print(f"Skrev {len(pages_to_write)} sidor.")

        # --- Verifiera byte för byte mot källfilen ---
        print(f"Verifierar {len(data)} bytes...")
        errors = 0
        error_lines = []
        skipped_mismatch = False

        for page_index in range(PAGES_TOTAL):
            write_command(ser, b"R" + bytes([page_index]))
            readback = read_exact(ser, PAGE_SIZE)
            addr = page_index * PAGE_SIZE
            if len(readback) != PAGE_SIZE:
                print(f"FEL: sida {page_index + 1}/{PAGES_TOTAL} "
                      f"(adress ${addr:04X}) — fick bara {len(readback)} bytes")
                sys.exit(1)

            expected = pages[page_index]
            for offset in range(PAGE_SIZE):
                if readback[offset] != expected[offset]:
                    errors += 1
                    if page_index in skipped_set:
                        skipped_mismatch = True
                    if len(error_lines) < 20:
                        error_lines.append(
                            f"  ${addr + offset:04X}: "
                            f"förväntade ${expected[offset]:02X}, "
                            f"läste ${readback[offset]:02X}"
                        )

        if errors:
            print(f"VERIFIERING MISSLYCKAD: {errors} avvikelser")
            for line in error_lines:
                print(line)
            if errors > len(error_lines):
                print(f"  ... och {errors - len(error_lines)} fler avvikelser")
            if skipped_mismatch:
                print("Tips: vissa överhoppade 0xFF-sidor innehöll gammal data — "
                      "kör med --full för att skriva om dem.")
            sys.exit(1)

        print(f"OK — {len(data)} bytes verifierade, 0 avvikelser.")

        # Signalera klart
        write_command(ser, b"D")
        while True:
            line = read_ack(ser)
            if not line:
                break
            print(line)
            if line == "KLAR":
                break
    finally:
        ser.close()

    print("Klart.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Skicka .bin-fil till AT28C256 EEPROM-programmerare."
    )
    parser.add_argument("bin_path", help="sökväg till .bin-filen")
    parser.add_argument("port", help="serieport, t.ex. /dev/ttyACM1")
    parser.add_argument("--baud", type=int, default=115200, help="baudhastighet")
    parser.add_argument("--full", action="store_true",
                        help="skriv även sidor som bara består av 0xFF")
    args = parser.parse_args()
    upload(args.bin_path, args.port, args.baud, args.full)
