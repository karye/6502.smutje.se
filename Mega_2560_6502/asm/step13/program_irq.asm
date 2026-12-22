; ================================================================
; Steg 13 — Knappar och hårdvaruavbrott (/IRQ)
; ================================================================
; En fristående 1 MHz W65C02-dator med två knappar på W65C22 VIA:
;
;   Knapp 1: VIA CA1 (pin 40) -> fallande flank -> VIA /IRQ -> CPU /IRQ
;            Varje tryck ökar en räknare via en interrupt service routine!
;   Knapp 2: VIA PA7 (pin 9)  -> läses med polling i huvudloopen
;            Nollställer räknaren.
;
; Minneskarta (samma som steg 11/12):
;   $0000–$7FFF = 62256 SRAM (32 KB)
;   $8000–$BFFF = W65C22 VIA (I/O-fönster)
;   $C000–$FFFF = AT28C256 EEPROM (program + vektorer)
;
; VIA-register (W65C22 på $8000):
;   $8000 = ORB   (PORTB — LCD:ns 8 datapinnar)
;   $8001 = ORA   (PORTA — bit 0 = RS, bit 2 = E, bit 7 = Knapp 2)
;   $8002 = DDRB  (datariktningsregister B)
;   $8003 = DDRA  (datariktningsregister A)
;   $800C = PCR   (Peripheral Control Register — CA1-kant)
;   $800D = IFR   (Interrupt Flag Register — visar vad som hände)
;   $800E = IER   (Interrupt Enable Register — slår på CA1-avbrott)

VIA_ORB  = $8000    ; PORTB — LCD:ns 8 datapinnar
VIA_ORA  = $8001    ; PORTA — LCD RS/E + Knapp 2 på PA7
VIA_DDRB = $8002    ; Data Direction Register för port B
VIA_DDRA = $8003    ; Data Direction Register för port A
VIA_PCR  = $800C    ; Peripheral Control Register
VIA_IFR  = $800D    ; Interrupt Flag Register
VIA_IER  = $800E    ; Interrupt Enable Register

; --- Zero page-variabler (ligger i 62256 SRAM) ---
CLICK_CNT    = $00  ; Antal knapptryck via /IRQ (0–255)
NEED_REDRAW  = $01  ; Flagga: 1 = skriv om "Tryck: N" på rad 2
SPINNER_IDX  = $02  ; 0..3 för den lilla snurrande symbolen på rad 1
PTR_LO       = $03  ; Strängpekare låg byte
PTR_HI       = $04  ; Strängpekare hög byte
NUM_TMP      = $05  ; Temporärt tal i show_num
PRINTED      = $06  ; Flagga: har vi skrivit hundratal/tiotal?
DELAY_TMP    = $10  ; Temporär räknare i delay_ms

.segment "CODE"
.org $C000

; ================================================================
; RESET — processorns startpunkt
; ================================================================
reset:
    sei                 ; Stäng av avbrott under uppstarten
    ldx #$FF            ; Initiera stackpekaren till $01FF
    txs

    ; --- Gör VIA-portarna till utgångar (PA7 blir ingång för Knapp 2) ---
    lda #$FF
    sta VIA_DDRB        ; Alla 8 pinnar på port B = utgång
    lda #$7F            ; PA0–PA6 = utgång, PA7 = ingång
    sta VIA_DDRA

    ; --- LCD-initiering (8-bitarsläge, samma som steg 12) ---
    lda #$30
    jsr lcd_cmd
    lda #$30
    jsr lcd_cmd
    lda #$30
    jsr lcd_cmd
    lda #$38            ; Function set: 8-bit, 2 rader, 5x8
    jsr lcd_cmd
    lda #$0C            ; Display ON, cursor OFF
    jsr lcd_cmd
    lda #$01            ; Clear display
    jsr lcd_cmd
    lda #$06            ; Entry mode: höger, inget skift
    jsr lcd_cmd

    ; --- Nollställ variabler ---
    lda #0
    sta CLICK_CNT
    sta NEED_REDRAW
    sta SPINNER_IDX

    ; --- Rad 1: "1 MHz IRQ-DATOR " (plats 16 används av spinnern) ---
    lda #$80            ; DDRAM-adress 0 (rad 1)
    jsr lcd_cmd
    lda #$01            ; RS = 1 (dataläge)
    sta VIA_ORA
    lda #<msg_rad1
    sta PTR_LO
    lda #>msg_rad1
    sta PTR_HI
    jsr print_str

    ; --- Rad 2: "Tryck: 0" ---
    jsr redraw_count

    ; --- Konfigurera VIA-avbrott på CA1 ---
    lda #$00            ; PCR bit 0 = 0: aktiv på fallande flank
    sta VIA_PCR
    lda #$82            ; IER: bit 7 = sätt bitar, bit 1 = CA1-avbrott
    sta VIA_IER
    lda VIA_ORA         ; Läs en gång för att rensa ev. gammal flagga

    cli                 ; Släpp avbrotten — nu lyssnar CPU:n på /IRQ!
    jmp main_loop

; ================================================================
; HUVUDLOOP — snurrar i bakgrunden och väntar på Knapp 2
; ================================================================
main_loop:
    ; --- Uppdatera spinnern på rad 1, position 16 ($8F) ---
    lda #$8F
    jsr lcd_cmd
    lda #$01
    sta VIA_ORA
    ldx SPINNER_IDX
    lda spinner_chars,x
    jsr lcd_data
    inx
    txa
    and #$03
    sta SPINNER_IDX

    ; --- Läs Knapp 2 (PA7): LÅG = tryckt -> nollställ räknaren ---
    lda VIA_ORA
    and #$80
    bne no_button2
    lda #$00
    sta CLICK_CNT
    lda #$01
    sta NEED_REDRAW

no_button2:
    ; --- Skriv om rad 2 om ett avbrott (eller Knapp 2) begärt det ---
    lda NEED_REDRAW
    beq skip_redraw
    lda #$00
    sta NEED_REDRAW
    jsr redraw_count

skip_redraw:
    lda #150            ; Vänta ~150 ms så spinnern rör sig lagom långsamt
    jsr delay_ms
    jmp main_loop

; ================================================================
; AVBROTTSRUTIN (ISR) — körs varje gång Knapp 1 trycks ned
; ================================================================
irq_handler:
    pha                 ; Spara A på stacken — ISR får inte störa huvudloopen
    txa
    pha                 ; Spara X
    tya
    pha                 ; Spara Y

    ; --- Kvittera CA1-flaggan i VIA:IFR (skriv 1 till bit 1) ---
    lda #$02
    sta VIA_IFR

    ; --- Öka räknaren och be huvudloopen rita om skärmen ---
    inc CLICK_CNT
    lda #$01
    sta NEED_REDRAW

    ; --- Enkel kontaktstuds-dämpning (~20 ms) med X/Y, utan zero page ---
    ldx #16
@debounce_outer:
    ldy #250
@debounce_inner:
    dey
    bne @debounce_inner
    dex
    bne @debounce_outer

    ; --- Rensa eventuella studsflaggor som hann sätta CA1 igen ---
    lda #$02
    sta VIA_IFR

    pla                 ; Återställ Y
    tay
    pla                 ; Återställ X
    tax
    pla                 ; Återställ A
    rti                 ; Return from Interrupt — hämta PC och status från stacken

; ================================================================
; SUBRUTIN: redraw_count — skriv "Tryck: N" på rad 2
; ================================================================
redraw_count:
    lda #$C0            ; DDRAM-adress $40 (rad 2)
    jsr lcd_cmd
    lda #$01            ; RS = 1
    sta VIA_ORA
    lda #<msg_tryck
    sta PTR_LO
    lda #>msg_tryck
    sta PTR_HI
    jsr print_str
    lda CLICK_CNT
    jsr show_num
    lda #' '            ; Tre mellanslag suddar gamla siffror
    jsr lcd_data
    jsr lcd_data
    jsr lcd_data
    rts

; ================================================================
; SUBRUTIN: print_str — skriv nollterminerad sträng via (PTR_LO),Y
; ================================================================
print_str:
    ldy #0
@loop:
    lda (PTR_LO),y
    beq @done
    jsr lcd_data
    iny
    bne @loop           ; Max 255 tecken
@done:
    rts

; ================================================================
; SUBRUTIN: show_num — skriv A som decimaltal (0–255) utan ledande nollor
; ================================================================
show_num:
    sta NUM_TMP
    lda #0
    sta PRINTED

    ; --- Hundratal ---
    ldx #0
@hund:
    lda NUM_TMP
    cmp #100
    bcc @hund_done
    sbc #100
    sta NUM_TMP
    inx
    bne @hund
@hund_done:
    txa
    beq @skip_hund
    clc
    adc #'0'
    jsr lcd_data
    lda #1
    sta PRINTED
@skip_hund:

    ; --- Tiotal ---
    ldx #0
@tiotal:
    lda NUM_TMP
    cmp #10
    bcc @tiotal_done
    sbc #10
    sta NUM_TMP
    inx
    bne @tiotal
@tiotal_done:
    txa
    bne @print_tiotal
    lda PRINTED
    beq @skip_tiotal
@print_tiotal:
    txa
    clc
    adc #'0'
    jsr lcd_data
    lda #1
    sta PRINTED
@skip_tiotal:

    ; --- Ental ---
    lda NUM_TMP
    clc
    adc #'0'
    jsr lcd_data
    rts

; ================================================================
; SUBRUTIN: lcd_cmd — skicka kommando (RS=0) med väntan
; ================================================================
lcd_cmd:
    sta VIA_ORB
    lda #$04            ; RS=0, E=1
    sta VIA_ORA
    lda #$00            ; E=0 — fallande flank
    sta VIA_ORA
    lda #2
    jsr delay_ms        ; ~2 ms
    rts

; ================================================================
; SUBRUTIN: lcd_data — skicka tecken (RS=1) med väntan
; ================================================================
lcd_data:
    sta VIA_ORB
    lda #$05            ; RS=1, E=1
    sta VIA_ORA
    lda #$01            ; RS=1, E=0 — fallande flank
    sta VIA_ORA
    lda #1
    jsr delay_ms        ; ~1 ms
    rts

; ================================================================
; SUBRUTIN: delay_ms — vänta ungefär A millisekunder vid 1 MHz
; ================================================================
delay_ms:
    sta DELAY_TMP
@outer:
    lda #250
@inner:
    sec
    sbc #1
    bne @inner
    dec DELAY_TMP
    bne @outer
    rts

; ================================================================
; Strängdata och spinnersymboler (ren ASCII — HD44780 har inga å/ä/ö)
; ================================================================
msg_rad1: .byte "1 MHz IRQ-DATOR ", 0
msg_tryck: .byte "Tryck: ", 0
spinner_chars: .byte "|/-+", 0

; ================================================================
; VEKTORER — NMI, RESET och IRQ på $FFFA–$FFFF
; ================================================================
.segment "VECTORS"
.org $FFFA
    .word $0000         ; NMI — oanvänd
    .word reset         ; RESET → $C000
    .word irq_handler   ; IRQ   → avbrottsrutinen (används äntligen!)
