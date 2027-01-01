* boot.s - block 0 of the Cortland disk.
*
* The IIgs firmware loads block 0 to $0800 and jumps to $0801 in 6502
* emulation mode, with X = slot * 16.  There is no operating system on the
* disk: this block asks the SmartPort firmware of the boot slot for the next
* PROGBLKS blocks, puts them at $1000 and jumps there.
*
* (The idea of booting straight from raw blocks is the one the game Alien
* Mind uses: see README.md.)

            typ   $06
            dsk   boot.bin
            org   $0800
            mx    %11

PROGBLKS    =     16                  ; blocks 1-16 hold cortland.bin ($1000-$2FFF)
PROGADDR    =     $1000
SPENTRY     =     $0FFE               ; SmartPort entry point, kept for the main program
PTR         =     $06
HOME        =     $FC58               ; monitor: clear the screen
COUT        =     $FDED               ; monitor: print a character

            dfb   $01                 ; firmware: "one block of boot code"

boot        txa                       ; X = slot * 16
            lsr
            lsr
            lsr
            lsr
            ora   #$C0
            sta   PTR+1               ; $Cn00
            sta   SPENTRY+1
            lda   #$FF
            sta   PTR
            ldy   #$00
            lda   (PTR),y             ; $CnFF: offset of the ProDOS entry
            clc
            adc   #$03                ; the SmartPort entry is 3 bytes after it
            sta   SPENTRY
            sta   call+1
            lda   SPENTRY+1
            sta   call+2

            jsr   HOME                ; something to look at straight away
            ldy   #0
msg         lda   text,y
            beq   next
            jsr   COUT
            iny
            bne   msg

next        lda   #5
            sta   tries
call        jsr   $0000               ; (patched) SmartPort
            dfb   $41                 ; extended READ BLOCK
            adrl  parms
            bcc   ok
            dec   tries
            bne   call
            brk   $00                 ; disk error: drop into the monitor
ok          inc   buf+1               ; next 512 bytes
            inc   buf+1
            inc   blk
            dec   count
            bne   next
            jmp   PROGADDR

parms       dfb   3                   ; parameter count
            dfb   1                   ; unit 1
buf         adrl  PROGADDR            ; where to
blk         adrl  1                   ; block number
count       dfb   PROGBLKS
tries       dfb   0
text        asc   "Loading Cortland...",00
