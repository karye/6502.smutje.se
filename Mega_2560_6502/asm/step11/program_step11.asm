; ================================================================
; 6502-program för steg 11 — VIA LCD på städad adressrymd
; ================================================================
; Det här programmet körs på 6502-processorn, inte på Arduino!
; Processorn pratar direkt med W65C22 VIA-kretsen som i sin tur
; styr LCD-displayen.
;
; Minneskarta för steg 11:
;   $0000–$7FFF = SRAM (32 KB)
;   $8000–$BFFF = VIA I/O-fönster (register speglas var 16:e byte)
;   $C000–$FFFF = AT28C256 EEPROM (program + vektorer)
;
; VIA-register:
;   $8000 = PORTB — skickar data till LCD (8 bitar: DB0–DB7)
;   $8001 = PORTA — styr LCD (bit 0 = RS, bit 2 = E)
;   $8002 = DDRB  — styr riktning på port B ($FF = alla utgång)
;   $8003 = DDRA  — styr riktning på port A

VIA_ORB  = $8000    ; PORTB — LCD:ns 8 datapinnar
VIA_ORA  = $8001    ; PORTA — bit 0 = RS (Register Select)
                     ;         bit 2 = E  (Enable)
VIA_DDRB = $8002    ; Data Direction Register för port B
VIA_DDRA = $8003    ; Data Direction Register för port A

; --- Programmet börjar här ($C000) ---
.segment "CODE"
.org $C000           ; Placera koden från adress $C000

; ================================================================
; RESET — hit hoppar processorn när den startar
; ================================================================
reset:
    ; --- Steg 1: Gör VIA-portarna till utgångar ---
    lda #$FF          ; Ladda talet 255 (binärt: 11111111)
    sta VIA_DDRB      ; Alla 8 pinnar på port B = UTGÅNG
    sta VIA_DDRA      ; Alla 8 pinnar på port A = UTGÅNG

    ; --- Steg 2: Initiera LCD-displayen ---
    ; En LCD måste få en specifik sekvens av kommandon för att
    ; vakna i rätt läge. Det här är standard för HD44780.

    ; $30 × 3 — tvinga LCD till 8-bitarsläge
    lda #$30
    jsr lcd_command
    lda #$30
    jsr lcd_command
    lda #$30
    jsr lcd_command

    ; $38 — Function set: 8-bit data, 2 displayrader, 5×8 tecken
    lda #$38
    jsr lcd_command

    ; $0C — Display ON/OFF: skärm på, markör av, blink av
    lda #$0C
    jsr lcd_command

    ; $01 — Clear display: töm skärmen, markören till hemposition
    lda #$01
    jsr lcd_command

    ; $06 — Entry mode: flytta markören åt höger efter varje tecken
    lda #$06
    jsr lcd_command

; ================================================================
; HUVUDLOOP — skriv text, rensa, börja om
; ================================================================
hello:
    ; --- Rad 1: "= 6502 VIA LCD =" ---
    lda #$80          ; Sätt DDRAM-adress = 0 (rad 1, position 0)
    jsr lcd_command
    lda #$01          ; RS = 1 = dataläge
    sta VIA_ORA
    ldx #0
@l1:
    lda line1,x
    beq @l1_done
    jsr lcd_data
    inx
    jmp @l1
@l1_done:

    ; --- Rad 2: "Hello, W65C02S!" ---
    lda #$C0          ; DDRAM-adress $40 → rad 2, position 0
    jsr lcd_command
    lda #$01
    sta VIA_ORA
    ldx #0
@l2:
    lda line2,x
    beq @l2_done
    jsr lcd_data
    inx
    jmp @l2
@l2_done:

    ; --- Rad 3: "Arduino = RAM + CLK" (syns bara på 20×4-displayer) ---
    lda #$94          ; DDRAM-adress $14 → rad 3, position 0
    jsr lcd_command
    lda #$01
    sta VIA_ORA
    ldx #0
@l3:
    lda line3,x
    beq @l3_done
    jsr lcd_data
    inx
    jmp @l3
@l3_done:

    ; --- Rad 4: "smutje.se 2026" (syns bara på 20×4-displayer) ---
    lda #$D4          ; DDRAM-adress $54 → rad 4, position 0
    jsr lcd_command
    lda #$01
    sta VIA_ORA
    ldx #0
@l4:
    lda line4,x
    beq @l4_done
    jsr lcd_data
    inx
    jmp @l4
@l4_done:

    ; --- Rensa skärmen och börja om ---
    lda #$01          ; Clear display
    jsr lcd_command
    jmp hello         ; Hoppa tillbaka till hello — oändlig loop!

; ================================================================
; SUBRUTIN: lcd_command — skicka ett kommando till LCD
; ================================================================
lcd_command:
    sta VIA_ORB       ; Steg 1: A-registret → PORTB (LCD data)
    lda #$04          ; Steg 2: PA2=E=1, PA0=RS=0
    sta VIA_ORA
    lda #$00          ; Steg 3: E=0 (fallande flank!)
    sta VIA_ORA
    rts

; ================================================================
; SUBRUTIN: lcd_data — skicka teckendata (ASCII) till LCD
; ================================================================
lcd_data:
    sta VIA_ORB       ; ASCII-tecknet → PORTB
    lda #$05          ; PA2=E=1, PA0=RS=1 (data!)
    sta VIA_ORA
    lda #$01          ; E=0, RS=1 (fallande flank)
    sta VIA_ORA
    rts

; ================================================================
; STRÄNGDATA — texten som ska visas
; ================================================================
; Rad 1 och rad 2 är högst 16 tecken och syns på både 16×2 och 20×4.
; Rad 3 och rad 4 syns enbart på 20×4-displayer.
line1: .byte "= 6502 VIA LCD =", 0
line2: .byte "Hello, W65C02S!", 0
line3: .byte "Arduino = RAM + CLK", 0
line4: .byte "smutje.se 2026", 0

; ================================================================
; RESET-VEKTOR — processorns startadress
; ================================================================
.segment "VECTORS"
.org $FFFA
    .word $0000       ; NMI   — används inte
    .word reset       ; RESET — här börjar programmet ($C000)
    .word $0000       ; IRQ   — används inte
