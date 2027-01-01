* boot.s - block 0 of the Cortland disk.
*
* The IIgs firmware loads block 0 to $0800 and jumps to $0801 in 6502
* emulation mode, with X = slot * 16.  There is no operating system on the
* disk: this block asks the boot slot for the next PROGBLKS blocks, puts them
* at $1000 and jumps there.
*
* It asks through the ProDOS block driver ($Cn00 + the byte at $CnFF), which
* every card that can start a disk must have.  SmartPort calls would do for the
* built-in drives, but cards such as the Booti do not take all of them.
*
* (The idea of booting straight from raw blocks is the one the game Alien
* Mind uses: see README.md.)

            typ   $06
            dsk   boot.bin
            org   $0800
            mx    %11

PROGBLKS    =     16                  ; blocks 1-16 hold cortland.bin ($1000-$2FFF)
PROGADDR    =     $1000
DRVENTRY    =     $0FFE               ; the driver's entry point, kept for the main program
DRVUNIT     =     $0FFD               ; and the unit: slot * 16, drive 1
CMD         =     $42                 ; what the driver is asked: 1 = read
UNIT        =     $43
BUF         =     $44
BLK         =     $46
PTR         =     $06
HOME        =     $FC58               ; monitor: clear the screen
COUT        =     $FDED               ; monitor: print a character
PRBYTE      =     $FDDA               ; monitor: print A in hex

            dfb   $01                 ; firmware: "one block of boot code"

boot        txa                       ; X = slot * 16
            and   #$70
            sta   DRVUNIT
            lsr
            lsr
            lsr
            lsr
            ora   #$C0
            sta   PTR+1               ; $Cn00
            sta   DRVENTRY+1
            sta   call+2
            lda   #$FF
            sta   PTR
            ldy   #$00
            lda   (PTR),y             ; $CnFF: offset of the driver
            sta   DRVENTRY
            sta   call+1

            jsr   HOME                ; something to look at straight away
            ldx   #0
            jsr   print

next        lda   #5
            sta   tries
again       lda   #1                  ; (all of it again each time: the driver may change these)
            sta   CMD
            lda   DRVUNIT
            sta   UNIT
            lda   #$00
            sta   BUF
            sta   BLK+1
            lda   page
            sta   BUF+1
            lda   block
            sta   BLK
call        jsr   $0000               ; (patched) the driver
            bcc   ok
            dec   tries
            bne   again
            pha                       ; the error number
            ldx   #errtext-text
            jsr   print
            pla
            jsr   PRBYTE
stop        jmp   stop
ok          inc   page                ; next 512 bytes
            inc   page
            inc   block
            lda   block
            cmp   #PROGBLKS+1
            bne   next
            jmp   PROGADDR

print       lda   text,x
            beq   :done
            jsr   COUT
            inx
            bne   print
:done       rts

page        dfb   >PROGADDR           ; where the next block goes
block       dfb   1                   ; and which it is
tries       dfb   0
text        asc   "Loading Cortland...",00
errtext     dfb   $8D
            asc   "Disk error $",00
