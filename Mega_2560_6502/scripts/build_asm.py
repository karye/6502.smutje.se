# Byggscript för PlatformIO — anropas före C++-kompilering
# Kör ca65 + ld65 för att assemblera 6502-programmen:
#   asm/*.asm                      → asm/*.bin + src/*.h (steg 8–9, PROGMEM)
#   asm/program_hello.o            → asm/program_step10.bin (steg 10, 32 KB)
#   asm/step11/program_step11.asm  → asm/step11/program_step11.bin (steg 11, 32 KB)
#   asm/standalone/program_standalone.asm → asm/standalone/program_standalone.bin (steg 12, 32 KB)
#   asm/step13/program_irq.asm           → asm/step13/program_irq.bin (steg 13, 32 KB)
# Inkluderas via platformio.ini: extra_scripts = pre:scripts/build_asm.py

Import("env")
import subprocess
import os

# Array-namn i genererade headers. program_hello.h behåller det historiska
# namnet PROGRAM[]; övriga får PROGRAM_<NAMN>[] (t.ex. PROGRAM_FIB[]).
ARRAY_NAMES = {
    "program_hello": "PROGRAM",
}

# Förväntade binärstorlekar (bytes) för de färdiga EEPROM-bilderna.
EXPECTED_EEPROM_BINS = {
    "program_step10": 32768,
    "program_step11": 32768,
    "program_standalone": 32768,
    "program_irq": 32768,
}


def _run(cmd, label):
    """Kör ett kommando och skriv ut eventuella fel."""
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[build_asm] {label} FAILED:")
        print(result.stderr)
    return result.returncode


def _assemble(asm_path, obj_path):
    """ca65: assembler → objektfil."""
    print(f"[build_asm] Assemblerar {asm_path} …")
    return _run(["ca65", "-o", obj_path, asm_path], "ca65")


def _link(cfg_path, obj_path, bin_path):
    """ld65: länka objektfil → binär."""
    return _run(["ld65", "-C", cfg_path, "-o", bin_path, obj_path], "ld65")


def _check_size(bin_path, expected, label):
    """Verifiera att binären har exakt förväntad storlek."""
    size = os.path.getsize(bin_path)
    if expected is not None and size != expected:
        print(f"[build_asm] FEL — {label} blev {size} bytes, väntade {expected}")
        return 1
    print(f"[build_asm] OK — {label}: {size} bytes")
    return 0


def build_asm(target, source, env):
    """Assemblera alla 6502-program → binärer och C-headers via ca65/ld65/bin2h.py."""
    src_dir = os.path.join(env.subst("$PROJECT_DIR"), "src")
    asm_dir = os.path.join(env.subst("$PROJECT_DIR"), "asm")
    script_dir = os.path.join(env.subst("$PROJECT_DIR"), "scripts")
    cfg_path = os.path.join(asm_dir, "program.cfg")
    step10_cfg = os.path.join(asm_dir, "program_step10.cfg")
    bin2h = os.path.join(script_dir, "bin2h.py")

    asm_files = sorted(f for f in os.listdir(asm_dir) if f.endswith(".asm"))
    if not asm_files:
        print("[build_asm] Inga .asm-filer i asm/ — hoppar över")
        return 0

    # --- Steg 8–9: asm/*.asm → asm/*.bin + src/*.h (PROGMEM) ---
    for asm_file in asm_files:
        base = os.path.splitext(asm_file)[0]
        asm_path = os.path.join(asm_dir, asm_file)
        obj_path = os.path.join(asm_dir, base + ".o")
        bin_path = os.path.join(asm_dir, base + ".bin")
        h_path = os.path.join(src_dir, base + ".h")
        arr_name = ARRAY_NAMES.get(base, "PROGRAM_" + base.upper())

        rc = _assemble(asm_path, obj_path)
        if rc != 0:
            return rc

        rc = _link(cfg_path, obj_path, bin_path)
        if rc != 0:
            return rc

        rc = _run(["python3", bin2h, bin_path, h_path, arr_name], "bin2h")
        if rc != 0:
            return rc

        print(f"[build_asm] OK — {os.path.getsize(bin_path)} bytes → {h_path} ({arr_name}[])")

    # --- Steg 10: program_hello.o → 32 KB EEPROM-bild ---
    hello_obj = os.path.join(asm_dir, "program_hello.o")
    step10_bin = os.path.join(asm_dir, "program_step10.bin")
    if os.path.exists(hello_obj):
        rc = _link(step10_cfg, hello_obj, step10_bin)
        if rc != 0:
            return rc
        rc = _check_size(step10_bin, EXPECTED_EEPROM_BINS["program_step10"], "asm/program_step10.bin")
        if rc != 0:
            return rc
    else:
        print("[build_asm] program_hello.o saknas — hoppar över program_step10.bin")

    # --- Steg 11 och steg 12: egna underkataloger med egna länkskript ---
    extra_targets = [
        ("step11", "program_step11"),
        ("standalone", "program_standalone"),
        ("step13", "program_irq"),
    ]
    for subdir, base in extra_targets:
        sub_dir = os.path.join(asm_dir, subdir)
        asm_path = os.path.join(sub_dir, base + ".asm")
        obj_path = os.path.join(sub_dir, base + ".o")
        bin_path = os.path.join(sub_dir, base + ".bin")
        cfg_path = os.path.join(sub_dir, base + ".cfg")

        if not os.path.exists(asm_path):
            print(f"[build_asm] {asm_path} saknas — hoppar över")
            continue

        rc = _assemble(asm_path, obj_path)
        if rc != 0:
            return rc

        rc = _link(cfg_path, obj_path, bin_path)
        if rc != 0:
            return rc

        rc = _check_size(bin_path, EXPECTED_EEPROM_BINS.get(base), f"asm/{subdir}/{base}.bin")
        if rc != 0:
            return rc

    return 0


# Registrera som pre-build hook
env.AddPreAction("buildprog", build_asm)
