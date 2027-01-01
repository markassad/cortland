* cortland.s - a tiny language model for the Apple IIgs.
*
* Loaded at $1000 by boot.s and entered in emulation mode.  It owns the whole
* machine: no ProDOS, no GS/OS, no toolbox.  The only firmware it calls is the
* block reader (readblk), and only while loading.
*
*   1. load the model (two files written by tools/export.py)
*   2. turn the three dense layers into 65816 code (see "codegen")
*   3. talk: read a line, turn it into features, then produce one word at a
*      time by running that code
*
* Assemble with Merlin32.  Memory map (bank 0):
*
*   $0800  boot block               $4000  model header, tables, vocabulary
*   $0E00  this program's direct page  $8000  network inputs and outputs
*   $1000  this program             $9000  work area for codegen
*
* Bank 2 up: the weights, then the generated code.

            typ   $06
            dsk   cortland.bin
            org   $1000
            mx    %11

* ---------------------------------------------------------------- hardware
KBD         =     $C000
KBDSTRB     =     $C010
SET80STORE  =     $C000               ; write: 80STORE off
SET80COL    =     $C00D
TBCOLOR     =     $C022
CLOCKCTL    =     $C034
SHADOW      =     $C035
CYAREG      =     $C036
SLTROMSEL   =     $C02D               ; which slots hold "Your Card" (bit 5: slot 5)
TXTSET      =     $C051
TXTPAGE1    =     $C054
PWREDUP     =     $03F4
DRVENTRY    =     $0FFE               ; ProDOS block driver of the boot slot, left by boot.s
DRVUNIT     =     $0FFD               ; its unit number
BOUNCE      =     $0800               ; a block lands here first (the boot block is done with)

* ---------------------------------------------------------------- fixed places
MYDP        =     $0E00               ; direct page
GREEDY      =     $0FF0               ; non-zero: always pick the most likely word
WAITING     =     $0FF1               ; non-zero while waiting for a key (for the tests)
MODEL       =     $0FF2               ; which of the two models is loaded: 0 or 1 (a word)
LINEBUF     =     $0F00               ; what the user typed

HDR         =     $4000               ; model header (tools/export.py: same layout)
H_MAGIC     =     HDR
H_D0BLKS    =     HDR+$02             ; blocks in this bank-0 file
H_BLOBBLK   =     HDR+$04             ; first block of the weights
H_BLOBN     =     HDR+$06             ; how many blocks
H_TOPBANK   =     HDR+$08             ; highest bank needed
H_NOUT      =     HDR+$0A             ; words that can be said
H_NVOCAB    =     HDR+$0C             ; words that are understood
H_INFO      =     HDR+$0E             ; address of the text shown at startup
H_MEMMSG    =     HDR+$2E             ; address of the not-enough-memory text
H_VOCPTR    =     HDR+$30             ; long: table of word addresses (same bank)
H_FPAIR     =     HDR+$34             ; first feature number of: word pairs,
H_FTRI      =     HDR+$36             ; letter triples,
H_FHIST     =     HDR+$38             ; words of the last reply;
H_FOOV      =     HDR+$3A             ; the features 'unknown word',
H_FMEM      =     HDR+$3C             ; 'a name is remembered'
H_FPREV     =     HDR+$3E             ; and 'there was a last reply'
H_NBOTH     =     HDR+$70             ; words below this number are said and asked
H_NGAP      =     HDR+$72             ; then this many that are only said (no input row)
H_DENSEN    =     HDR+$74             ; blocks of dense rows, after the blob on the disk
STAGE       =     $6000               ; bank 1: they pass through here, 32 blocks at a time
STAGE_END   =     $A000
H_EQPTR     =     HDR+$10             ; long: message-encoder rows
H_EMBPTR    =     HDR+$14             ; long: word embeddings
H_HQ2       =     HDR+$18             ; size of the message summary, in bytes
H_QSHIFT    =     HDR+$1A             ; bytes in an encoder row: low byte a shift, high byte 1 for times 3
H_SQ        =     HDR+$1C             ; shift after the encoder
H_NCTX      =     HDR+$1E             ; reply words the network looks back at
H_DEMB2     =     HDR+$20             ; bytes of one embedding, unpacked
H_EMBRB     =     HDR+$22             ; bytes of one embedding, packed
H_NPOS      =     HDR+$24             ; position inputs
H_XCTX      =     HDR+$26             ; address of the newest word's embedding
H_CTXMOVE   =     HDR+$28             ; bytes to move when a word is added
H_XPOS      =     HDR+$2A             ; address of the position inputs
H_CODEBANK  =     HDR+$2C             ; first bank for generated code
H_LAYERS    =     HDR+$40             ; 3 x 16 bytes, see L_ below
L_NIN       =     0
L_NOUT      =     2
L_INBASE    =     4
L_OUTBASE   =     6
L_SHIFT     =     8                   ; $FFFF: last layer, keep the raw sum
L_WPTR      =     10                  ; long
L_ROWBYTES  =     14

LOTBL       =     $4100               ; value of the low nibble of a byte (256 words)
HITBL       =     $4300               ; value of the high nibble
GUMBEL      =     $4500               ; noise for sampling (256 words)
BQ          =     $4700               ; encoder biases
TEXTS       =     $4900               ; the startup texts

XVEC        =     $8000               ; inputs of layer 1
TMP         =     $8300               ; scratch for the generated code
LOGITS      =     $4C00               ; one score per word (up to $8000)
QACC        =     $8E00               ; encoder sums
STRM        =     $9000               ; six code fragments, $280 apart
NORMBUF     =     $9F00               ; the message, tidied up

T_COPY      =     1                   ; say the unknown word of the message
T_NAME      =     2                   ; say the name we remember
T_NEW       =     3                   ; take the name from this message, and say it
NSPECIAL    =     4                   ; then . , ! ? and the words
SPLBLOCK    =     17                  ; the loading picture follows the program on disk
SPLBLKS     =     32                  ; (room for it; tools/mkdisk.py)
UIDBLOCK    =     SPLBLOCK+SPLBLKS    ; then the font (3 blocks, to $3800)
UIBLOCK     =     UIDBLOCK+3          ; the chat screen of each model (8 blocks each; the one in use is kept in bank 1)
PICKBLOCK   =     UIBLOCK+16          ; the screen that asks which model to load (10 blocks)
PICKADDR    =     $0C00               ; bank 1: it stays here, packed
SAVESCR     =     $2000               ; bank 1: the chat screen waits here while it is asked again (32K)
CARD1       =     58                  ; first line of each card (tools/mkui.py)
CARD2       =     108
CARD_H      =     42
BACK_Y      =     180
P_INPUT     =     2
P_SEL       =     4
P_DIM       =     5
P_HIDE      =     6
MODELTAB    =     $3DFC               ; end of the font's blocks: where each model starts on the disk (tools/mkdisk.py)
FONT        =     $3800               ; 96 characters, 8 rows each (tools/mkui.py)
FWIDTH      =     $3B00               ; how far each one moves the pen
XPAND       =     $3B60               ; every bit of a byte doubled: 2 bytes each
* the chat screen (the same numbers as tools/mkui.py)
CHAT_TOP    =     18                  ; chat lines, from
CHAT_BOT    =     170                 ; to (not included)
CHAT_LINES  =     CHAT_BOT-CHAT_TOP
INPUT_Y     =     181                 ; where typed text goes
INPUT_X     =     76
INPUT_MAX   =     520                 ; typed text is not drawn past this pixel
BOT_X0      =     12                  ; left edge of Cortland's replies, in bytes (4 pixels)
USER_XR     =     148                 ; right edge of your messages
MAXW        =     124                 ; widest message
UIADDR      =     $A000               ; bank 1: the packed chat screen waits here
P_BOT       =     0                   ; palettes
P_USER      =     1
NEWVIDEO    =     $C029               ; bit 7: Super Hi-Res on
BARADDR     =     $8734               ; $2000 + 165*160 + 20: the bar in the picture, line 165, pixel 40
MAXLINE     =     76
MAXREPLY    =     48

* ---------------------------------------------------------------- direct page
ptr         =     $00                 ; long
ptr2        =     $04
ptr3        =     $06
cx          =     $08
cy          =     $0A
tmp         =     $0C
ft          =     $0E                 ; long
linelen     =     $12
normlen     =     $14
wstart      =     $16
wl          =     $18
wptr        =     $1A
lid         =     $1C
vl          =     $1E
curid       =     $20
previd      =     $22
hasoov      =     $24
hasname     =     $26
prevlen     =     $28
h           =     $2A
seed        =     $2C
blink       =     $2E
tpos        =     $30
tok         =     $32
bestv       =     $34
besti       =     $36
cand        =     $38
sentstart   =     $3A
first       =     $3C
m1          =     $3E
blkcount    =     $40
bartotal    =     $42
baracc      =     $44
barpos      =     $46
barcol      =     $48
vix         =     $74                 ; long: table of word addresses
vp          =     $78                 ; long: a vocabulary word
wend        =     $7C
haslast     =     $7E
pp          =     $80                 ; long: the word being printed
gpos        =     $84                 ; loading picture: steps of the bar done (of 80)
gfill       =     $86                 ; bytes of the bar filled (of 120)
gtgt        =     $88
cyc         =     $8A                 ; counts steps, for the moving lights
cycmask     =     $8C
gsave       =     $8E                 ; NEWVIDEO as we found it
gcnt        =     $90
gy          =     $92                 ; chat screen: where the next bubble starts
bx0         =     $94                 ; the bubble being written: left edge (bytes)
btop        =     $96                 ; its first line
by          =     $98                 ; first line of its current row of text
bpen        =     $9A                 ; pen position (pixels)
bcur        =     $9C                 ; how far the current row is filled (bytes)
bwrap       =     $9E                 ; more than one row
bfirst      =     $A0                 ; nothing on this row yet
bpal        =     $A2
gspace      =     $A4                 ; a space came before the word being collected
gcap        =     $A6                 ; putc also feeds the bubble
glen        =     $A8                 ; letters collected
gfy         =     $AA                 ; gfillr: first line, lines, from byte, to byte, value
gfn         =     $AC
gfb0        =     $AE
gfb1        =     $B0
gfv         =     $B2
gx          =     $B4                 ; gglyph: pixel, line, colour pattern
gyy         =     $B6
gcpat       =     $B8
gm0         =     $BA
gm1         =     $BC
gm2         =     $BE
gsub        =     $C0
growto      =     $C2
gtmp        =     $C4
gtmp2       =     $C6
gpen        =     $C8                 ; pen in the input field
gcaret      =     $CA                 ; caret showing
ggl         =     $CC
ggl2        =     $CE
gw          =     $D0
gcnt2       =     $D2
gstart      =     $D4                 ; the conversation has started
bind        =     $D6                 ; where text starts inside the message (bytes)
* codegen
src         =     $50                 ; long: packed weights
dst         =     $54                 ; long: where code goes
nin         =     $58
nout        =     $5A
inbase      =     $5C
outbase     =     $5E
shift       =     $60
rowbytes    =     $62
ni          =     $64
bias        =     $66
left        =     $68
pgaddr      =     $6A
instr       =     $6C
sww1        =     $6E
curbyte     =     $70
layer       =     $72
strp        =     $E0                 ; six fragment pointers

* ================================================================ start
start       clc
            xce
            sei
            rep   #$30
            mx    %00
            lda   #MYDP
            tcd
            sep   #$20
            mx    %10
            inc   PWREDUP             ; reset reboots
            lda   CYAREG
            ora   #$80                ; 2.8 MHz
            sta   CYAREG
            stz   GREEDY
            stz   WAITING
            stz   MODEL
            stz   MODEL+1
            rep   #$20
            mx    %00
            stz   hasname
            lda   #$2A6D
            sta   seed
            tsc
            sta   stk0
            lda   NEWVIDEO
            sta   gsave               ; to get back to the text screen later
            jsr   scrinit
            jsr   loadpick
            lda   MODELTAB+2
            beq   restart             ; only one model on this disk
            lda   #0
            jsr   picker              ; which one?
            sta   MODEL
restart     stz   prevlen             ; (and here again when another model is picked later)
            stz   bartotal
            jsr   scrinit
            jsr   splash              ; the picture, while everything loads

            ldx   #msg_title
            jsr   puts

            ldx   #msg_load
            jsr   puts
            lda   #HDR                ; first block of the bank-0 file
            sta   spbuf
            stz   spbuf+2
            lda   MODEL
            asl
            tax
            lda   MODELTAB,x
            sta   spblk
            lda   #1
            jsr   loadblocks
            lda   H_MAGIC
            cmp   #$4C43              ; "CL"
            beq   :magic
            ldx   #msg_bad
            jmp   fatal
:magic      lda   #3                  ; the lights move every 4 blocks
            sta   cycmask
            lda   H_D0BLKS
            dec
            clc
            adc   H_BLOBN
            jsr   barinit             ; everything still to read
            lda   H_D0BLKS
            dec
            jsr   loadblocks          ; the rest of it

            jsr   memcheck

            stz   spbuf               ; the weights go to bank 2 up
            lda   #$0002
            sta   spbuf+2
            lda   H_BLOBN             ; (it follows the bank-0 file on the disk)
            jsr   loadblocks
            ldx   #msg_ok
            jsr   puts

            ldx   #msg_gen
            jsr   puts
            lda   H_LAYERS+L_NOUT
            clc
            adc   H_LAYERS+16+L_NOUT
            clc
            adc   H_LAYERS+32+L_NOUT
            clc
            adc   H_DENSEN
            jsr   barinit             ; one step for each output, and each block read
            lda   #63                 ; the lights move every 64 outputs
            sta   cycmask
            jsr   codegen
            ldx   #msg_ok
            jsr   puts
            jsr   chatscreen          ; the chat screen replaces the loading picture

            ldx   H_INFO
            jsr   puts
            ldx   #msg_ready
            jsr   puts

* ================================================================ the conversation
chat        jsr   readline
            jsr   guser               ; your bubble, then an empty one for the reply
            jsr   encode
            jsr   generate
            jsr   gbotend
            bra   chat

fatal       phx
            jsr   textmode
            plx
            jsr   puts
:hang       bra   :hang

* ================================================================ loading picture
* The picture is a whole Super Hi-Res screen (320 x 200, 16 colours a line from
* 16 palettes), run-length packed by tools/mksplash.py.  It is read to $4000,
* unpacked straight into the screen memory at $E1/2000, and switched on.
* While the model loads, the bar in the picture fills up and six colours of
* every palette rotate, which makes light run along the lines of the network.

splash      stz   gpos
            stz   gfill
            stz   cyc
            stz   cycmask
            lda   #HDR
            sta   spbuf
            stz   spbuf+2
            lda   #SPLBLOCK
            sta   spblk
            lda   #1
            jsr   loadblocks          ; its first block says how long it is
            lda   HDR
            beq   :none
            cmp   #SPLBLKS+1
            bcs   :none
            dec
            jsr   loadblocks
            sep   #$20
            mx    %10
            lda   gsave
            ora   #$40                ; screen memory in one piece, before we fill it
            sta   NEWVIDEO
            rep   #$20
            mx    %00
            lda   #0                  ; from bank 0
            ldx   #HDR+2
            jsr   unpack
            sep   #$20
            mx    %10
            lda   gsave
            ora   #$C0                ; Super Hi-Res on
            sta   NEWVIDEO
            rep   #$20
            mx    %00
:none       lda   MODEL               ; this model's chat screen, for later
            asl
            asl
            asl
            clc
            adc   #UIBLOCK
            sta   spblk
            lda   #UIADDR
            sta   spbuf
            lda   #$0001
            sta   spbuf+2
            lda   #8
            jsr   loadblocks
            rts

* ================================================================ which model?
* the font (its last bytes say where the models are) and the picker's picture
loadpick    lda   #FONT
            sta   spbuf
            stz   spbuf+2
            lda   #UIDBLOCK
            sta   spblk
            lda   #3
            jsr   loadblocks
            lda   #PICKBLOCK
            sta   spblk
            lda   #PICKADDR
            sta   spbuf
            lda   #$0001
            sta   spbuf+2
            lda   #10
            jmp   loadblocks

* ask which model to talk to.  A = 1 if there is a chat to go back to.  Returns
* the number of the model, or $FFFF for "back to the chat".  The screen stays up.
picker      sta   pback
            lda   MODEL
            sta   psel
            sep   #$20
            mx    %10
            lda   gsave
            ora   #$40                ; screen memory in one piece
            sta   NEWVIDEO
            rep   #$20
            mx    %00
            lda   #$0001
            ldx   #PICKADDR+2
            jsr   unpack
            lda   pback
            beq   :noback
            lda   #$80+P_INPUT        ; show the line about Escape
            sta   gfv
            ldx   #9
            lda   #BACK_Y
            jsr   setscb
:noback     jsr   showsel
            sep   #$20
            mx    %10
            lda   gsave
            ora   #$C0
            sta   NEWVIDEO
            lda   #2
            sta   WAITING             ; (for the tests: 2 = asking)
            rep   #$20
            mx    %00
:wait       inc   seed
            sep   #$20
            mx    %10
            lda   KBD
            bmi   :got
            rep   #$20
            mx    %00
            bra   :wait
            mx    %10
:got        sta   KBDSTRB
            rep   #$20
            mx    %00
            and   #$007F
            cmp   #'1'
            beq   :one
            cmp   #'2'
            beq   :two
            cmp   #$000D
            beq   :take
            cmp   #$001B
            beq   :back
            cmp   #$0009
            beq   :other
            cmp   #$000A              ; down and right: the second; up and left: the first
            beq   :down
            cmp   #$0015
            beq   :down
            cmp   #$000B
            beq   :up
            cmp   #$0008
            bne   :wait
:up         stz   psel
            bra   :show
:down       lda   #1
            sta   psel
            bra   :show
:other      lda   psel
            eor   #1
            sta   psel
:show       jsr   showsel
            bra   :wait
:back       lda   pback
            beq   :wait
            lda   #$FFFF
            bra   :done
:one        stz   psel
            bra   :take
:two        lda   #1
            sta   psel
:take       jsr   showsel
            lda   psel
:done       sep   #$20
            mx    %10
            stz   WAITING
            rep   #$20
            mx    %00
            rts

* light the chosen card: its lines get the bright palette, the other's the dim one
showsel     lda   #$80+P_SEL
            ldx   psel
            beq   :first
            lda   #$80+P_DIM
:first      sta   gfv
            ldx   #CARD_H
            lda   #CARD1
            jsr   setscb
            lda   gfv
            eor   #P_SEL!P_DIM        ; the other of the two
            sta   gfv
            ldx   #CARD_H
            lda   #CARD2
            jmp   setscb

* keep the chat screen in bank 1, and bring it back
savescr     ldx   #$2000
            ldy   #SAVESCR
            lda   #$7FFF
            phb
            dfb   $54,$01,$E1         ; mvn: from $E1 to $01
            plb
            rts
restscr     ldx   #SAVESCR
            ldy   #$2000
            lda   #$7FFF
            phb
            dfb   $54,$E1,$01
            plb
            rts

* Tab: ask which model again.  Comes back with the chat as it was, or starts
* over with the other model.
askagain    lda   MODELTAB+2
            beq   :ret                ; (there is only one on this disk)
            jsr   savescr
            lda   NEWVIDEO
            sta   pvid
            lda   #1
            jsr   picker
            cmp   #$FFFF
            beq   :stay
            cmp   MODEL
            beq   :stay               ; this one: nothing to load
            sta   MODEL
            lda   stk0
            tcs
            jmp   restart
:stay       jsr   restscr
            sep   #$20
            mx    %10
            lda   pvid
            sta   NEWVIDEO
            lda   #1
            sta   WAITING
            rep   #$20
            mx    %00
:ret        rts

psel        ds    2
pback       ds    2
pvid        ds    2

* unpack a picture from bank A, address X, to $E1/2000-9FFF
unpack      stz   ptr
            ldy   #$00E1
            sty   ptr+2
            ldy   #$2000
            phb
            sep   #$20
            mx    %10
            pha
            plb                       ; read from that bank
:next       lda   |0,x
            inx
            cmp   #$80
            bcs   :run
            sta   gcnt                ; 0-127: that many + 1 bytes as they are
:lit        lda   |0,x
            inx
            sta   [ptr],y
            iny
            dec   gcnt
            bpl   :lit
            bra   :chk
:run        and   #$7F                ; 128-255: the next byte, 1-128 times
            sta   gcnt
            lda   |0,x
            inx
:rep        sta   [ptr],y
            iny
            dec   gcnt
            bpl   :rep
:chk        cpy   #$A000
            bcc   :next
            plb
            rep   #$20
            mx    %00
            rts

textmode    sep   #$20
            mx    %10
            lda   gsave
            sta   NEWVIDEO
            rep   #$20
            mx    %00
            rts

* one more step of the bar in the picture: 80 steps of 3 pixels, 7 lines high
gbar        lda   gpos
            cmp   #80
            bcs   :done
            inc   gpos
            lda   gpos
            asl
            clc
            adc   gpos
            lsr
            sta   gtgt                ; bytes that should be filled now
            lda   #BARADDR
            sta   ptr
            lda   #$00E1
            sta   ptr+2
            ldx   #7
:row        ldy   gfill
            sep   #$20
            mx    %10
            lda   #$66                ; two green pixels
:byte       cpy   gtgt
            bcs   :rend
            sta   [ptr],y
            iny
            bra   :byte
:rend       rep   #$20
            mx    %00
            lda   ptr
            clc
            adc   #160
            sta   ptr
            dex
            bne   :row
            lda   gtgt
            sta   gfill
:done       rts

* rotate colours 10-15 of all 16 palettes by one place
cycle       lda   #$9E00
            sta   ptr
            lda   #$00E1
            sta   ptr+2
            ldx   #16
:pal        ldy   #30
            lda   [ptr],y
            pha
:shift      dey
            dey
            lda   [ptr],y
            iny
            iny
            sta   [ptr],y
            dey
            dey
            cpy   #20
            bne   :shift
            pla
            sta   [ptr],y
            lda   ptr
            clc
            adc   #32
            sta   ptr
            dex
            bne   :pal
            rts

msg_title   asc   'CORTLAND - a tiny language model for the Apple IIgs',0D,0D,00
msg_load    asc   'Loading weights   ',00
msg_gen     asc   'Building network  ',00
msg_ok      asc   ' ok',0D,00
msg_ready   asc   0D,'Type a message and press Return.',0D,00
msg_bad     asc   0D,'This is not a Cortland disk.',00
msg_disk    asc   0D,'Disk error.',00

* ================================================================ screen
* 80 column text, written straight to the screen memory in banks $E0/$E1.

rowtab      da    $0400,$0480,$0500,$0580,$0600,$0680,$0700,$0780
            da    $0428,$04A8,$0528,$05A8,$0628,$06A8,$0728,$07A8
            da    $0450,$04D0,$0550,$05D0,$0650,$06D0,$0750,$07D0

            mx    %00
scrinit     sep   #$20
            mx    %10
            sta   SET80STORE
            sta   SET80COL
            sta   TXTSET
            sta   TXTPAGE1
            lda   #$C0                ; green on black
            sta   TBCOLOR
            lda   CLOCKCTL
            and   #$F0                ; black border
            sta   CLOCKCTL
            rep   #$20
            mx    %00
            stz   cy
:row        jsr   clearrow
            inc   cy
            lda   cy
            cmp   #24
            bcc   :row
            stz   cx
            stz   cy
            rts

* blank row cy
clearrow    stz   cx
            jsr   calcptr             ; even column: bank $E1
            ldy   #39
            sep   #$20
            mx    %10
            lda   #$A0
:c1         sta   [ptr],y
            dey
            bpl   :c1
            dec   ptr+2               ; bank $E0
            ldy   #39
:c2         sta   [ptr],y
            dey
            bpl   :c2
            rep   #$20
            mx    %00
            rts

* ptr = screen address of (cx, cy)
calcptr     lda   cx
            and   #$0001
            eor   #$00E1              ; even columns are in bank $E1
            sta   ptr+2
            lda   cy
            asl
            tax
            lda   cx
            lsr
            clc
            adc   rowtab,x
            sta   ptr
            rts

* print the character in A (return = new line)
putc        phx
            phy
            and   #$007F
            ldx   gcap
            beq   :nog
            jsr   gputc               ; the reply also goes into its bubble
:nog
            cmp   #$000D
            beq   :nl
            ora   #$0080
            pha
            jsr   calcptr
            pla
            sep   #$20
            mx    %10
            sta   [ptr]
            rep   #$20
            mx    %00
            inc   cx
            lda   cx
            cmp   #80
            bcc   :done
:nl         jsr   newline
:done       ply
            plx
            rts

newline     stz   cx
            inc   cy
            lda   cy
            cmp   #24
            bcc   :done
            lda   #23
            sta   cy
            jsr   scroll
:done       rts

scroll      phb
            stz   tmp
:row        ldx   tmp
            lda   rowtab,x
            tay
            lda   rowtab+2,x
            tax
            lda   #39
            mvn   $E00000,$E00000
            plb
            phb
            ldx   tmp
            lda   rowtab,x
            tay
            lda   rowtab+2,x
            tax
            lda   #39
            mvn   $E10000,$E10000
            plb
            phb
            inc   tmp
            inc   tmp
            lda   tmp
            cmp   #46
            bcc   :row
            plb
            lda   cx
            pha
            jsr   clearrow            ; cy is 23
            pla
            sta   cx
            rts

* print the zero-terminated text at X
puts        lda   |0,x
            and   #$00FF
            beq   :done
            jsr   putc
            inx
            bra   puts
:done       rts

* show (A = $20) or hide (A = $A0) the cursor
cursor      pha
            jsr   calcptr
            pla
            sep   #$20
            mx    %10
            sta   [ptr]
            rep   #$20
            mx    %00
            rts

* ---------------------------------------------------------------- progress bar
* barinit: draw an empty bar of 40 cells that will be full after A steps.
* barstep: one step done.
BARW        =     40

barinit     sta   bartotal
            stz   baracc
            stz   barpos
            lda   #'['
            jsr   putc
            lda   cx
            sta   barcol
            ldx   #BARW
:dot        lda   #'.'
            jsr   putc
            dex
            bne   :dot
            lda   #']'
            jsr   putc
            rts

barstep     lda   bartotal
            beq   :done
            inc   cyc
            lda   cyc
            and   cycmask
            bne   :nocyc
            phx
            phy
            jsr   cycle
            ply
            plx
:nocyc
            lda   baracc
            clc
            adc   #BARW
            sta   baracc
:more       lda   baracc
            cmp   bartotal
            bcc   :done
            sbc   bartotal
            sta   baracc
            lda   barpos
            cmp   #BARW
            bcs   :more
            lda   cx
            pha
            lda   barcol
            clc
            adc   barpos
            sta   cx
            lda   #$0020              ; a solid block
            phx
            phy
            jsr   cursor
            jsr   gbar
            ply
            plx
            pla
            sta   cx
            inc   barpos
            bra   :more
:done       rts

* ================================================================ chat screen
* A Super Hi-Res screen that mixes both modes: the header lines are 320 pixels
* wide with 16 colours, the rest 640 wide with 4 colours a line.  Each line
* picks its palette, so a grey bubble and a blue one are the same pixel values
* on lines with different palettes.  The font is proportional.
* tools/mkui.py draws the empty screen, and holds the same bubble code in
* Python as the specification of what is below.
*
* The text terminal is still kept up to date underneath: Escape shows it.

chatscreen  lda   #$0001              ; the picture was kept in bank 1
            ldx   #UIADDR+2
            jsr   unpack
            lda   #CHAT_TOP+2
            sta   gy
            lda   #INPUT_X
            sta   gpen
            stz   gcaret
            stz   gcap
            stz   gstart
            rts

msg_place   asc   'Ask anything',00

* A = line: ptr = its address, $E1/2000 + 160 * line
lineptr     asl
            asl
            asl
            asl
            asl
            sta   ptr
            asl
            asl
            clc
            adc   ptr
            adc   #$2000
            sta   ptr
            lda   #$00E1
            sta   ptr+2
            rts

* gfillr: fill gfn lines from line gfy, bytes gfb0 up to gfb1, with the byte gfv
gfillr      lda   gfb0
            cmp   gfb1
            bcs   :done
            lda   gfn
            beq   :done
            sta   gcnt2
            lda   gfy
            jsr   lineptr
:line       ldy   gfb0
            sep   #$20
            mx    %10
            lda   gfv
:byte       sta   [ptr],y
            iny
            cpy   gfb1
            bcc   :byte
            rep   #$20
            mx    %00
            lda   ptr
            clc
            adc   #160
            sta   ptr
            dec   gcnt2
            bne   :line
:done       rts

frows       sta   gfy                 ; A = first line, X = lines
            stx   gfn
            jmp   gfillr

* set X control bytes from line A to the byte gfv
setscb      clc
            adc   #$9D00
            sta   ptr
            lda   #$00E1
            sta   ptr+2
            ldy   #0
            sep   #$20
            mx    %10
            lda   gfv
:l          sta   [ptr],y
            iny
            dex
            bne   :l
            rep   #$20
            mx    %00
            rts

* scroll the chat up by A lines
gscroll     sta   gtmp
            lda   #CHAT_LINES
            sec
            sbc   gtmp
            sta   gtmp2               ; lines that stay
            jsr   lineptr
            lda   ptr
            sec
            sbc   #$2001              ; their bytes, less one
            pha
            lda   #CHAT_TOP
            clc
            adc   gtmp
            jsr   lineptr
            ldx   ptr                 ; from
            lda   #CHAT_TOP
            jsr   lineptr
            ldy   ptr                 ; to
            pla
            phb
            dfb   $54,$E1,$E1         ; mvn, bank $E1 to bank $E1
            lda   #$9D00+CHAT_TOP     ; the control bytes move too
            tay
            clc
            adc   gtmp
            tax
            lda   gtmp2
            dec
            dfb   $54,$E1,$E1
            plb
            lda   #CHAT_BOT           ; empty lines at the bottom
            sec
            sbc   gtmp
            sta   gfy
            lda   gtmp
            sta   gfn
            stz   gfb0
            lda   #160
            sta   gfb1
            stz   gfv
            jsr   gfillr
            lda   #$0080+P_BOT
            sta   gfv
            lda   gfy
            ldx   gtmp
            jmp   setscb

* the bubble needs A lines from its top: scroll if they are not there, and
* give them the bubble's palette
need        pha
            clc
            adc   btop
            sec
            sbc   #CHAT_BOT
            bmi   :fits
            beq   :fits
            pha
            jsr   gscroll
            pla
            sta   gtmp
            lda   btop
            sec
            sbc   gtmp
            sta   btop
            lda   by
            sec
            sbc   gtmp
            sta   by
:fits       lda   bpal
            ora   #$0080              ; 640 mode
            sta   gfv
            plx
            lda   btop
            jmp   setscb

* start a message: A = palette, X = left edge.  Yours is a bubble; Cortland's
* is plain text behind its mark (the last character of the font).
bubbegin    sta   bpal
            stx   bx0
            lda   gy
            sta   btop
            clc
            adc   #3
            sta   by
            lda   #15
            jsr   need
            lda   bx0
            sta   bcur
            lda   #2
            sta   bind
            lda   bpal
            cmp   #P_USER
            beq   :pen
            lda   #6
            sta   bind
            lda   #$00AA              ; the mark, in orange
            sta   gcpat
            lda   by
            sta   gyy
            lda   bx0
            inc
            asl
            asl
            sta   gx
            lda   #127
            jsr   gglyph
:pen        lda   bx0
            clc
            adc   bind
            asl
            asl
            sta   bpen
            stz   bwrap
            lda   #1
            sta   bfirst
            stz   glen
            stz   gspace
            rts

bubend      jsr   gflush
            lda   by
            clc
            adc   #16
            sta   gy
            rts

* fill the current row out to byte A, with the rounded edge below it (and
* above it, while it is the only row)
grow        sta   growto
            cmp   bcur
            bcc   :done
            beq   :done
            lda   bpal
            cmp   #P_USER
            bne   :set                ; only your messages have a bubble
            lda   #$0055              ; colour 1
            sta   gfv
            lda   bcur
            sta   gfb0
            lda   growto
            sta   gfb1
            lda   by
            ldx   #9
            jsr   frows
            lda   bwrap
            bne   :nt
            lda   by
            sec
            sbc   #2
            ldx   #2
            jsr   frows
:nt         lda   by
            clc
            adc   #9
            ldx   #2
            jsr   frows
            lda   bcur                ; the outer lines are 4 pixels shorter at each end
            dec
            sta   gfb0
            lda   bx0
            inc
            cmp   gfb0
            bcc   :keep
            sta   gfb0
:keep       dec   gfb1
            lda   bwrap
            bne   :nt2
            lda   by
            sec
            sbc   #3
            ldx   #1
            jsr   frows
:nt2        lda   by
            clc
            adc   #11
            ldx   #1
            jsr   frows
:set        lda   growto
            sta   bcur
:done       rts

* putc's side door: collect the letters of a word; a space ends it
gputc       pha
            cmp   #' '
            bne   :letter
            jsr   gflush
            lda   #1
            sta   gspace
            pla
            rts
:letter     bcc   :out                ; (control characters)
            ldx   glen
            cpx   #60
            bcs   :out
            sep   #$20
            mx    %10
            sta   WORDBUF,x
            rep   #$20
            mx    %00
            inc   glen
:out        pla
            rts

* put the collected word into the bubble: on a new row if it does not fit
gflush      lda   glen
            bne   :go
            rts
:go         stz   gw
            ldx   #0
:w          lda   WORDBUF,x
            and   #$00FF
            tay
            lda   FWIDTH-32,y
            and   #$00FF
            clc
            adc   gw
            sta   gw
            inx
            cpx   glen
            bcc   :w
            stz   gtmp                ; the space before it
            lda   bfirst
            bne   :nogap
            lda   gspace
            beq   :nogap
            lda   #4
            sta   gtmp
:nogap      lda   bx0
            clc
            adc   #MAXW-2
            asl
            asl
            sta   gtmp2               ; as far right as text may go
            lda   bpen
            clc
            adc   gtmp
            adc   gw
            cmp   gtmp2
            bcc   :fit
            beq   :fit
            lda   bfirst
            bne   :fit
            lda   gspace              ; (punctuation stays with its word)
            beq   :fit
            lda   bx0                 ; a new row: the bubble becomes full width
            clc
            adc   #MAXW
            jsr   grow
            lda   #1
            sta   bwrap
            lda   by
            sec
            sbc   btop
            clc
            adc   #21
            jsr   need
            lda   by
            clc
            adc   #9
            sta   by
            lda   bx0
            sta   bcur
            clc
            adc   #MAXW
            jsr   grow
            lda   bx0
            clc
            adc   bind
            asl
            asl
            sta   bpen
            lda   #1
            sta   bfirst
            stz   gtmp
:fit        lda   bpen
            clc
            adc   gtmp
            sta   bpen
            clc
            adc   gw
            adc   #3
            lsr
            lsr
            clc
            adc   #2
            sta   gtmp2
            lda   bx0
            clc
            adc   #MAXW
            cmp   gtmp2
            bcc   :edge
            lda   gtmp2
:edge       jsr   grow
            lda   #$00FF              ; white
            sta   gcpat
            lda   by
            sta   gyy
            lda   bpen
            sta   gx
            ldx   #0
:ch         phx
            lda   WORDBUF,x
            and   #$00FF
            jsr   gglyph
            plx
            inx
            cpx   glen
            bcc   :ch
            lda   gx
            sta   bpen
            stz   bfirst
            stz   glen
            stz   gspace
            rts

WORDBUF     ds    64
INX         ds    MAXLINE*2+2         ; where each typed character starts

* draw character A at pixel gx on lines gyy to gyy+7 in the colour gcpat
* ($FF, $AA, $55 or $00), and move gx on by its width
gglyph      sec
            sbc   #32
            sta   ggl
            asl
            asl
            asl
            clc
            adc   #FONT
            sta   ggl2
            lda   gx
            and   #$0003
            sta   gsub
            lda   gyy
            jsr   lineptr
            lda   gx
            lsr
            lsr
            clc
            adc   ptr
            sta   ptr
            ldy   #0
:row        phy
            lda   (ggl2),y
            and   #$00FF
            beq   :next
            asl
            tax
            sep   #$20
            mx    %10
            lda   XPAND,x             ; two bits for every pixel
            sta   gm0
            lda   XPAND+1,x
            sta   gm1
            stz   gm2
            ldx   gsub
            beq   :draw
:shift      lsr   gm0
            ror   gm1
            ror   gm2
            lsr   gm0
            ror   gm1
            ror   gm2
            dex
            bne   :shift
:draw       ldy   #0
            lda   [ptr],y
            eor   gcpat
            and   gm0
            eor   [ptr],y
            sta   [ptr],y
            iny
            lda   [ptr],y
            eor   gcpat
            and   gm1
            eor   [ptr],y
            sta   [ptr],y
            iny
            lda   [ptr],y
            eor   gcpat
            and   gm2
            eor   [ptr],y
            sta   [ptr],y
            rep   #$20
            mx    %00
:next       lda   ptr
            clc
            adc   #160
            sta   ptr
            ply
            iny
            cpy   #8
            bcc   :row
            ldy   ggl
            lda   FWIDTH,y
            and   #$00FF
            clc
            adc   gx
            sta   gx
            rts

* the caret in the input field: a thin bar, switched by flipping pixels
gcaron      lda   gcaret
            beq   gcarflip
            rts
gcaroff     lda   gcaret
            bne   gcarflip
            rts
gcarflip    lda   #INPUT_Y-1
            jsr   lineptr
            lda   gpen
            inc
            lsr
            lsr
            tay
            lda   gpen
            inc
            and   #$0002
            beq   :left
            lda   #$000A
            bra   :mask
:left       lda   #$00A0
:mask       sta   gtmp
            ldx   #10
:line       sep   #$20
            mx    %10
            lda   [ptr],y
            eor   gtmp
            sta   [ptr],y
            rep   #$20
            mx    %00
            lda   ptr
            clc
            adc   #160
            sta   ptr
            dex
            bne   :line
            lda   gcaret
            eor   #1
            sta   gcaret
            rts

* the input field, empty: A = how many bytes of it to clear
gclear      sta   gfb1
            lda   #INPUT_X/4-1
            sta   gfb0
            lda   #$0055
            sta   gfv
            lda   #INPUT_Y-1
            ldx   #10
            jmp   frows

gplace      lda   #$00AA              ; the hint, in grey
            sta   gcpat
            lda   #INPUT_Y
            sta   gyy
            lda   #INPUT_X+6          ; (the caret stands in front of it)
            sta   gx
            ldx   #0
:c          lda   msg_place,x
            and   #$00FF
            beq   :done
            phx
            jsr   gglyph
            plx
            inx
            bra   :c
:done       rts

* a character was typed (linelen counts it already)
ginchar     pha
            jsr   gcaroff
            lda   linelen
            cmp   #1
            bne   :notfirst
            lda   #INPUT_X/4+30       ; the hint goes
            jsr   gclear
:notfirst   lda   linelen
            dec
            asl
            tax
            lda   gpen
            sta   INX,x
            cmp   #INPUT_MAX          ; (no room left to show it)
            bcs   :skip
            sta   gx
            lda   #INPUT_Y
            sta   gyy
            lda   #$00FF
            sta   gcpat
            pla
            jsr   gglyph
            lda   gx
            sta   gpen
            jmp   gcaron
:skip       pla
            jmp   gcaron

* the last character was deleted (linelen no longer counts it)
ginback     jsr   gcaroff
            lda   linelen
            asl
            tax
            lda   INX,x
            sta   gpen
            cmp   #INPUT_MAX
            bcs   :gone
            sta   gx
            lda   #INPUT_Y
            sta   gyy
            lda   #$0055              ; paint it out
            sta   gcpat
            ldx   linelen
            lda   LINEBUF,x
            and   #$007F
            jsr   gglyph
:gone       lda   linelen
            bne   :some
            jsr   gplace
:some       jmp   gcaron

* Return was pressed: the line becomes your bubble, the field empties, and
* a bubble is opened for the reply
guser       jsr   gcaroff
            lda   gstart
            bne   :started
            inc   gstart              ; the first message: the heading goes
            lda   #CHAT_TOP
            sta   gfy
            lda   #CHAT_LINES
            sta   gfn
            stz   gfb0
            lda   #160
            sta   gfb1
            stz   gfv
            jsr   gfillr
            lda   #$0080+P_BOT
            sta   gfv
            lda   #CHAT_TOP
            ldx   #CHAT_LINES
            jsr   setscb
:started    stz   gw
            ldx   #0
:w          lda   LINEBUF,x
            and   #$007F
            tay
            lda   FWIDTH-32,y
            and   #$00FF
            clc
            adc   gw
            sta   gw
            inx
            cpx   linelen
            bcc   :w
            lda   gw
            cmp   #481
            bcc   :hug
            ldx   #USER_XR-MAXW       ; long: full width
            bra   :open
:hug        clc                       ; short: against the right edge
            adc   #3
            lsr
            lsr
            clc
            adc   #4
            sta   gtmp
            lda   #USER_XR
            sec
            sbc   gtmp
            tax
:open       lda   #P_USER
            jsr   bubbegin
            ldx   #0
:feed       phx
            lda   LINEBUF,x
            and   #$007F
            jsr   gputc
            plx
            inx
            cpx   linelen
            bcc   :feed
            jsr   bubend
            lda   #INPUT_MAX/4+3
            jsr   gclear
            jsr   gplace
            lda   #INPUT_X
            sta   gpen
            lda   #P_BOT
            ldx   #BOT_X0
            jsr   bubbegin
            lda   #1
            sta   gcap
            rts

gbotend     stz   gcap
            jmp   bubend

* ================================================================ keyboard
* Read a line into LINEBUF (linelen characters).  Empty lines are ignored.

readline    lda   #'>'
            jsr   putc
            lda   #' '
            jsr   putc
            stz   linelen
:show       jsr   gcaron
            lda   #$0020              ; inverse space
            jsr   cursor
            stz   blink
            sep   #$20
            mx    %10
            lda   #1
            sta   WAITING
            rep   #$20
            mx    %00
:wait       inc   seed                ; time between keys makes the dice random
            inc   blink
            lda   blink
            bne   :poll
            jsr   gcaron
            lda   #$0020
            jsr   cursor
:poll       lda   blink
            cmp   #$8000
            bne   :key
            jsr   gcaroff
            lda   #$00A0
            jsr   cursor
:key        sep   #$20
            mx    %10
            lda   KBD
            bmi   :got
            jmp   :none
:got
            sta   KBDSTRB
            rep   #$20
            mx    %00
            and   #$007F
            cmp   #$000D
            bne   :notret
            jmp   :ret
:notret
            cmp   #$0008
            beq   :del
            cmp   #$007F
            beq   :del
            cmp   #$001B              ; Escape: the chat screen or the plain terminal
            bne   :notesc
            sep   #$20
            mx    %10
            lda   NEWVIDEO
            eor   #$80
            sta   NEWVIDEO
            rep   #$20
            mx    %00
            bra   :towait
:notesc     cmp   #$0009              ; Tab: ask which model again
            bne   :nottab
            jsr   askagain
            jmp   :wait
:nottab     cmp   #$0020
            bcc   :towait
            ldx   linelen
            cpx   #MAXLINE
            bcs   :towait
            sep   #$20
            mx    %10
            sta   LINEBUF,x
            rep   #$20
            mx    %00
            inc   linelen
            pha
            jsr   putc
            pla
            jsr   ginchar
            jmp   :show
            mx    %10
:none       rep   #$20
            mx    %00
            jmp   :wait
:towait     jmp   :wait
:del        lda   linelen
            beq   :towait
            lda   #$00A0
            jsr   cursor
            dec   linelen
            dec   cx
            jsr   ginback
            jmp   :show
:ret        lda   linelen
            beq   :towait
            sep   #$20
            mx    %10
            stz   WAITING
            rep   #$20
            mx    %00
            lda   #$00A0
            jsr   cursor
            jsr   newline
            lda   seed
            bne   :ok
            inc   seed
:ok         rts

* ================================================================ disk
* loadblocks: read A blocks, starting at block spblk, to the long address
* spbuf.  Both move on, so calls can follow one another.

loadblocks  sta   blkcount
            lda   blkcount
            bne   :loop
            rts
:loop       jsr   readblk
            inc   spblk
            lda   spbuf+1             ; add $200 to a 24-bit address
            clc
            adc   #$0002
            sta   spbuf+1
            jsr   barstep
            dec   blkcount
            bne   :loop
            rts

* There are two ways to read a block.  Every card that can start a disk has a
* ProDOS block driver, so that is the one to rely on.  It only knows bank 0: a
* block is read to BOUNCE and copied to where it belongs.  On a 3.5 inch disk that
* takes just long enough to miss the next block as it comes round, so for the
* IIgs's own disk port, and nothing else, the SmartPort call that reads straight
* to any bank is used.  (A Booti does not know that call, and crashes.)
readblk     lda   #5
            sta   sptries
            lda   DRVUNIT
            and   #$00FF
            cmp   #$0050              ; slot 5,
            bne   :card
            lda   SLTROMSEL
            and   #$0020              ; and no card in charge of it?
            beq   :own
:card       lda   DRVENTRY
            sta   spcall+1
spagain     phd
            lda   #$0000
            tcd
            lda   DRVUNIT-1           ; (the unit comes in the high byte)
            and   #$FF00
            ora   #$0001              ; read
            sta   $42
            lda   #BOUNCE
            sta   $44
            lda   spblk
            sta   $46
            sec
            xce
            mx    %11
spcall      jsr   $0000               ; (patched) the driver
            php
            clc
            xce
            plp
            rep   #$30
            mx    %00
            pld
            bcc   spdone
            dec   sptries
            bne   spagain
sperror     ldx   #msg_disk
            jmp   fatal

:own        lda   DRVENTRY
            clc
            adc   #3                  ; SmartPort is 3 bytes after the driver
            sta   xpcall+1
xpagain     phd
            lda   #$0000
            tcd
            sec
            xce
            mx    %11
xpcall      jsr   $0000               ; (patched) SmartPort
            dfb   $41                 ; extended READ BLOCK
            adrl  spparm
            php
            clc
            xce
            plp
            rep   #$30
            mx    %00
            pld
            bcc   :ok
            dec   sptries
            bne   xpagain
            bra   sperror
:ok         rts

spdone      sep   #$20
            mx    %10
            lda   spbuf+2
            sta   spmove+1
            rep   #$20
            mx    %00
            phb
            ldx   #BOUNCE
            ldy   spbuf
            lda   #$01FF
spmove      dfb   $54,$00,$00         ; mvn from bank 0 to (patched) bank
            plb
            rts

spparm      dfb   3                   ; parameter count
            dfb   1                   ; unit
spbuf       adrl  0                   ; where to
spblk       adrl  0                   ; block
sptries     dw    0

* every bank up to H_TOPBANK must be RAM
memcheck    lda   #$8000
            sta   ptr
            lda   #$0002
            sta   ptr+2
:w          lda   ptr+2
            eor   #$A55A
            sta   [ptr]
            inc   ptr+2
            lda   H_TOPBANK
            cmp   ptr+2
            bcs   :w
            lda   #$0002
            sta   ptr+2
:r          lda   ptr+2
            eor   #$A55A
            cmp   [ptr]
            bne   :bad
            inc   ptr+2
            lda   H_TOPBANK
            cmp   ptr+2
            bcs   :r
            rts
:bad        ldx   H_MEMMSG
            jmp   fatal

* ================================================================ codegen
* A dense layer is: for every output, add up weight * input over all inputs.
* The weights are 4-bit (sign and a size of 0-7) and the inputs are 0-15, so
* instead of multiplying, each output gets its own straight-line code:
*
*     lda #0            the inputs with a negative weight ...
*     clc
*     pea page / pld    (direct page = where the inputs are)
*     adc in_a          ... those whose size has the 4 bit set
*     asl
*     adc in_b          ... the 2 bit
*     asl
*     adc in_c          ... the 1 bit
*     sta TMP
*     lda #0            the same again for the positive weights
*     ...
*     adc #bias
*     sec
*     sbc TMP           positive - negative; carry clear = below zero
*     (shift right, clamp to 0..15)
*     sta out
*
* Nothing can overflow (280 inputs * 15 * 7 < 65536) so the carry never has
* to be cleared between additions: one input costs one 2-byte, 4-cycle ADC.
* A zero weight costs nothing at all.

strbase     da    STRM,STRM+$280,STRM+$500,STRM+$780,STRM+$A00,STRM+$C80

codegen     lda   H_CODEBANK
            sta   dst+2
            stz   dst
            lda   #STAGE_END          ; nothing read yet
            sta   src
            lda   #$0001
            sta   src+2
            lda   H_DENSEN
            sta   denseleft
            stz   layer
:layer      lda   layer               ; * 16
            asl
            asl
            asl
            asl
            tax
            lda   H_LAYERS+L_NIN,x
            sta   nin
            lda   H_LAYERS+L_NOUT,x
            sta   nout
            lda   H_LAYERS+L_INBASE,x
            sta   inbase
            lda   H_LAYERS+L_OUTBASE,x
            sta   outbase
            lda   H_LAYERS+L_SHIFT,x
            sta   shift
            lda   H_LAYERS+L_ROWBYTES,x
            sta   rowbytes
            lda   layer               ; remember where this layer's code starts
            asl
            asl
            tax
            lda   dst
            sta   entry,x
            lda   dst+2
            sta   entry+2,x
            lda   nin                 ; 128 inputs or fewer: they are all in one direct
            cmp   #129                ; page, so set it once for the whole layer
            bcs   :multi
            lda   #$00F4              ; pea inbase
            sta   [dst]
            inc   dst
            inc   dst
            lda   inbase
            xba
            and   #$00FF
            ora   #$2B00              ; (its high byte), pld
            sta   [dst]
            inc   dst
            inc   dst
:multi      stz   ni
:neuron     jsr   genneuron
            jsr   barstep
            inc   ni
            lda   ni
            cmp   nout
            bcc   :neuron
            lda   #$006B              ; rtl
            sta   [dst]
            inc   dst
            inc   layer
            lda   layer
            cmp   #3
            bcc   :layer
            rts

entry       ds    12                  ; long address of each layer's code
stk0        ds    2                   ; the stack pointer at the start
denseleft   ds    2                   ; blocks of dense rows still on the disk

genneuron   lda   src                 ; a row never crosses a chunk (export.py: same rule)
            clc
            adc   rowbytes
            cmp   #STAGE_END+1
            bcc   :fits
            lda   #STAGE              ; read the next chunk from the disk
            sta   spbuf
            sta   src
            lda   #$0001
            sta   spbuf+2
            lda   denseleft
            cmp   #33
            bcc   :last
            lda   #32
:last       pha
            eor   #$FFFF
            sec
            adc   denseleft
            sta   denseleft
            pla
            jsr   loadblocks
:fits       lda   dst
            cmp   #$F000
            bcc   :room
            sep   #$20                ; jml to the start of the next bank
            mx    %10
            lda   #$5C
            sta   [dst]
            ldy   #1
            lda   #$00
            sta   [dst],y
            iny
            sta   [dst],y
            iny
            lda   dst+2
            inc
            sta   [dst],y
            sta   dst+2
            rep   #$20
            mx    %00
            stz   dst
:room       sep   #$20
            mx    %10
            lda   dst+2
            sta   mvnop+1             ; destination bank of the copies
            rep   #$20
            mx    %00
            lda   [src]
            sta   bias
            ldx   #10
:init       lda   strbase,x
            sta   strp,x
            dex
            dex
            bpl   :init

            lda   nin                 ; sort the row into six fragments
            lsr
            sta   left                ; bytes to go
            lda   inbase
            sta   pgaddr
            ldy   #2
:page       lda   nin
            cmp   #129
            bcc   :nosw               ; (set once for the layer, in codegen)
            lda   pgaddr              ; every 128 inputs: move the direct page
            xba
            and   #$00FF
            ora   #$2B00              ; (address high byte), pld
            sta   sww1
            ldx   #10
:sw         lda   #$00F4              ; pea (address low byte is 0)
            sta   (strp,x)
            inc   strp,x
            inc   strp,x
            lda   sww1
            sta   (strp,x)
            inc   strp,x
            inc   strp,x
            dex
            dex
            bpl   :sw
:nosw       lda   #$0065              ; adc <0
            sta   instr
:byte       lda   [src],y
            iny
            sta   curbyte
            and   #$000F
            beq   :lo0
            asl
            tax
            jsr   (nibtab,x)
:lo0        lda   instr               ; next input: operand + 2
            clc
            adc   #$0200
            sta   instr
            lda   curbyte
            and   #$00F0
            beq   :hi0
            lsr
            lsr
            lsr
            tax
            jsr   (nibtab,x)
:hi0        dec   left
            beq   :scanned
            lda   instr
            clc
            adc   #$0200
            sta   instr
            bcc   :byte               ; carry: 128 inputs done
            lda   pgaddr
            clc
            adc   #$0100
            sta   pgaddr
            bra   :page
:scanned
            ldy   #0                  ; put the code together
            lda   #$00A9              ; lda #0
            jsr   emit16
            lda   #$1800              ; (high byte of the 0), clc
            jsr   emit16
            ldx   #6
            jsr   copystr
            lda   #$000A              ; asl
            jsr   emit8
            ldx   #8
            jsr   copystr
            lda   #$000A
            jsr   emit8
            ldx   #10
            jsr   copystr
            lda   bias
            bpl   :nb
            lda   #$0069              ; adc #-bias
            jsr   emit8
            lda   #$0000
            sec
            sbc   bias
            jsr   emit16
:nb         lda   #$008D              ; sta TMP
            jsr   emit8
            lda   #TMP
            jsr   emit16
            lda   #$00A9              ; lda #0
            jsr   emit16
            lda   #$0000
            jsr   emit8
            ldx   #0
            jsr   copystr
            lda   #$000A
            jsr   emit8
            ldx   #2
            jsr   copystr
            lda   #$000A
            jsr   emit8
            ldx   #4
            jsr   copystr
            lda   bias
            bmi   :pb
            beq   :pb
            lda   #$0069              ; adc #bias
            jsr   emit8
            lda   bias
            jsr   emit16
:pb         lda   #$ED38              ; sec, sbc TMP
            jsr   emit16
            lda   #TMP
            jsr   emit16
            lda   shift
            bmi   :store              ; last layer: keep the sum
            lda   #$05B0              ; bcs +5
            jsr   emit16
            lda   #$00A9              ; lda #0
            jsr   emit16
            lda   #$8000              ; (high byte), bra
            jsr   emit16
            lda   shift
            clc
            adc   #10
            jsr   emit8               ; ... to the store
            lda   #$00C9              ; cmp #16<<shift
            jsr   emit8
            lda   #16
            ldx   shift
            beq   :c0
:cs         asl
            dex
            bne   :cs
:c0         jsr   emit16
            lda   #$0590              ; bcc +5
            jsr   emit16
            lda   #$0FA9              ; lda #15
            jsr   emit16
            lda   #$8000              ; (high byte), bra
            jsr   emit16
            lda   shift
            jsr   emit8               ; ... over the shifts
            ldx   shift
            beq   :store
:ls         lda   #$004A              ; lsr
            jsr   emit8
            dex
            bne   :ls
:store      lda   #$008D              ; sta out
            jsr   emit8
            lda   ni
            asl
            clc
            adc   outbase
            jsr   emit16
            tya
            clc
            adc   dst
            sta   dst
            lda   src
            clc
            adc   rowbytes
            sta   src
            rts

emit8       sep   #$20
            mx    %10
            sta   [dst],y
            rep   #$20
            mx    %00
            iny
            rts

emit16      sta   [dst],y
            iny
            iny
            rts

* append fragment X/2 to the code
copystr     lda   strp,x
            sec
            sbc   strbase,x
            bne   :some               ; (a one-page layer's fragment can be empty)
            rts
:some       dec
            pha
            lda   strbase,x
            pha
            tya
            clc
            adc   dst
            tay
            plx
            pla
            phb
mvnop       mvn   $000000,$000000     ; (destination bank patched)
            plb
            tya
            sec
            sbc   dst
            tay
            rts

* One routine per weight value: put "adc input" into the fragment of every
* bit that is set in the weight's size.  Fragments 0-2 are the 4, 2 and 1 bits
* of positive weights, 3-5 those of negative weights.
EMIT        mac
            sta   (]1)
            inc   ]1
            inc   ]1
            <<<

nibtab      da    nb_none,nb_p1,nb_p2,nb_p3,nb_p4,nb_p5,nb_p6,nb_p7
            da    nb_none,nb_n1,nb_n2,nb_n3,nb_n4,nb_n5,nb_n6,nb_n7

nb_p7       lda   instr
            EMIT  strp
            EMIT  strp+2
            EMIT  strp+4
nb_none     rts
nb_p6       lda   instr
            EMIT  strp
            EMIT  strp+2
            rts
nb_p5       lda   instr
            EMIT  strp
            EMIT  strp+4
            rts
nb_p4       lda   instr
            EMIT  strp
            rts
nb_p3       lda   instr
            EMIT  strp+2
            EMIT  strp+4
            rts
nb_p2       lda   instr
            EMIT  strp+2
            rts
nb_p1       lda   instr
            EMIT  strp+4
            rts
nb_n7       lda   instr
            EMIT  strp+6
            EMIT  strp+8
            EMIT  strp+10
            rts
nb_n6       lda   instr
            EMIT  strp+6
            EMIT  strp+8
            rts
nb_n5       lda   instr
            EMIT  strp+6
            EMIT  strp+10
            rts
nb_n4       lda   instr
            EMIT  strp+6
            rts
nb_n3       lda   instr
            EMIT  strp+8
            EMIT  strp+10
            rts
nb_n2       lda   instr
            EMIT  strp+8
            rts
nb_n1       lda   instr
            EMIT  strp+10
            rts

* run layer X/4 (0, 4, 8)
runlayer    lda   entry,x
            sta   :go+1
            lda   entry+1,x
            sta   :go+2
            phd
:go         jsl   $000000
            pld
            rts

* ================================================================ encode
* Turn the line into the message summary: the first HQ inputs of layer 1.
* Every feature of the message selects one row of 4-bit numbers; the rows are
* added up, shifted and clamped to 0..15.

encode      ldx   #0                  ; sums start at the biases
:bq         lda   BQ,x
            sta   QACC,x
            inx
            inx
            cpx   H_HQ2
            bcc   :bq

            sep   #$20                ; tidy the line up: " word word ? "
            mx    %10
            ldx   #0
            ldy   #1
            lda   #' '
            sta   NORMBUF
:norm       cpx   linelen
            bcs   :nend
            lda   LINEBUF,x
            inx
            cmp   #$27                ; apostrophes vanish
            beq   :norm
            cmp   #'A'
            bcc   :low
            cmp   #'Z'+1
            bcs   :low
            ora   #$20
:low        cmp   #'a'
            bcc   :dig
            cmp   #'z'+1
            bcc   :keep
:dig        cmp   #'0'
            bcc   :other
            cmp   #'9'+1
            bcs   :other
:keep       sta   NORMBUF,y
            iny
            bra   :norm
:other      pha
            jsr   normsp
            pla
            cmp   #'?'
            beq   :sym
            cmp   #'+'
            bne   :norm
:sym        sta   NORMBUF,y
            iny
            lda   #' '
            sta   NORMBUF,y
            iny
            bra   :norm
:nend       jsr   normsp
            rep   #$20
            mx    %00
            sty   normlen

            stz   previd              ; word by word
            stz   hasoov
            stz   haslast
            lda   H_VOCPTR
            sta   vix
            lda   H_VOCPTR+2
            sta   vix+2
            sta   vp+2
            ldx   #1
:word       cpx   normlen
            bcs   :wdone
            stx   wstart
            sep   #$20
            mx    %10
:scan       lda   NORMBUF,x
            cmp   #' '
            beq   :got
            inx
            bra   :scan
:got        rep   #$20
            mx    %00
            phx
            stx   wend
            txa
            sec
            sbc   wstart
            sta   wl
            lda   wstart
            clc
            adc   #NORMBUF
            sta   wptr
            lda   (wptr)              ; the last real word may be a name
            and   #$00FF
            cmp   #'?'
            beq   :look
            cmp   #'+'
            beq   :look
            ldx   #LASTBUF
            jsr   saveword
            lda   #1
            sta   haslast
:look       jsr   lookup
            sta   curid
            cmp   #T_COPY
            bne   :known
            ldx   #OOVBUF
            jsr   saveword
            lda   #1
            sta   hasoov
            bra   :pair
:known      cmp   H_NBOTH             ; the word's input row
            bcc   :row
            sec
            sbc   H_NGAP
:row        jsr   addfeat
:pair       lda   previd
            jsr   rotl5
            eor   curid
            jsr   fin
            clc
            adc   H_FPAIR
            jsr   addfeat
            lda   curid
            sta   previd
            plx
            inx
            bra   :word
:wdone      lda   previd
            jsr   rotl5
            jsr   fin
            clc
            adc   H_FPAIR
            jsr   addfeat

            ldx   #0                  ; every three characters in a row
:tri        txa
            clc
            adc   #2
            cmp   normlen
            bcs   :tdone
            lda   NORMBUF,x
            and   #$00FF
            jsr   rotl5
            sta   h
            lda   NORMBUF+1,x
            and   #$00FF
            eor   h
            jsr   rotl5
            sta   h
            lda   NORMBUF+2,x
            and   #$00FF
            eor   h
            jsr   fin
            clc
            adc   H_FTRI
            jsr   addfeat
            inx
            bra   :tri

:tdone      lda   hasoov
            beq   :f1
            lda   H_FOOV
            jsr   addfeat
:f1         lda   hasname
            beq   :f2
            lda   H_FMEM
            jsr   addfeat
:f2         lda   prevlen             ; what Cortland said last
            beq   :f3
            lda   H_FPREV
            jsr   addfeat
            ldx   #0
:hist       lda   PREVBUF,x
            and   #$003F
            clc
            adc   H_FHIST
            jsr   addfeat
            inx
            inx
            txa
            lsr
            cmp   prevlen
            bcc   :hist

:f3         ldy   #0                  ; shift and clamp
:q          lda   QACC,y
            bmi   :zero
            ldx   H_SQ
            beq   :clamp
:qs         lsr
            dex
            bne   :qs
:clamp      cmp   #16
            bcc   :put
            lda   #15
            bra   :put
:zero       lda   #0
:put        sta   XVEC,y
            iny
            iny
            cpy   H_HQ2
            bcc   :q
            rts

* make sure the tidy line ends with one space (8-bit A)
            mx    %10
normsp      lda   NORMBUF-1,y
            cmp   #' '
            beq   :no
            lda   #' '
            sta   NORMBUF,y
            iny
:no         rts
            mx    %00

rotl5       asl
            adc   #0
            asl
            adc   #0
            asl
            adc   #0
            asl
            adc   #0
            asl
            adc   #0
            rts

fin         sta   tmp
            asl
            asl
            asl
            clc
            adc   tmp
            sta   tmp
            xba
            and   #$00FF
            eor   tmp
            and   #$03FF                ; 1024 buckets
            rts

* add row A of the encoder to the sums
addfeat     phx
            phy
            sta   ft
            stz   ft+2
            lda   H_QSHIFT            ; a row is 32, 48 or 64 bytes: (1 or 3) << shift
            and   #$FF00
            beq   :pow
            lda   ft                  ; times 3
            asl
            clc
            adc   ft
            sta   ft
:pow        lda   H_QSHIFT
            and   #$00FF
            tax
:sh         asl   ft
            rol   ft+2
            dex
            bne   :sh
            lda   ft
            clc
            adc   H_EQPTR
            sta   ptr
            lda   ft+2
            adc   H_EQPTR+2
            sta   ptr+2
            ldy   #0
:loop       lda   [ptr]
            inc   ptr
            bne   :nc
            inc   ptr+2               ; (a 48-byte row can cross a bank)
:nc         and   #$00FF
            asl
            tax
            lda   LOTBL,x
            clc
            adc   QACC,y
            sta   QACC,y
            lda   HITBL,x
            clc
            adc   QACC+2,y
            sta   QACC+2,y
            iny
            iny
            iny
            iny
            cpy   H_HQ2
            bcc   :loop
            ply
            plx
            rts

* find the word NORMBUF[wstart..wend) in the vocabulary: A = its number, or
* T_COPY when it is not there.  Capitals and apostrophes in the vocabulary
* do not count; of two words that differ only in those, the first wins.
lookup      lda   #NSPECIAL
            sta   lid
:try        lda   lid
            cmp   H_NVOCAB
            bcs   :oov
            asl
            tay
            lda   [vix],y
            sta   vp
            sep   #$20
            mx    %10
            lda   [vp]
            sta   vl
            ldy   #1
            ldx   wstart
:cmp        lda   vl
            beq   :endv
            dec   vl
            lda   [vp],y
            iny
            cmp   #$27
            beq   :cmp
            cmp   #'A'
            bcc   :c2
            cmp   #'Z'+1
            bcs   :c2
            ora   #$20
:c2         cpx   wend
            bcs   :fail
            cmp   NORMBUF,x
            bne   :fail
            inx
            bra   :cmp
:endv       cpx   wend
            bne   :fail
            rep   #$20
            mx    %00
            lda   lid
            cmp   H_NBOTH
            bcc   :found
            cmp   H_NOUT              ; a word that is only ever said is not known
            bcc   :oov
:found      rts
            mx    %10
:fail       rep   #$20
            mx    %00
            inc   lid
            bra   :try
:oov        lda   #T_COPY
            rts

* keep the word at wptr (up to 20 of its wl letters) in the buffer at X
saveword    stx   ptr3
            lda   wl
            cmp   #21
            bcc   :len
            lda   #20
:len        tay
            sep   #$20
            mx    %10
            sta   (ptr3)
:c          dey
            bmi   :done
            lda   (wptr),y
            iny
            sta   (ptr3),y
            dey
            bra   :c
:done       rep   #$20
            mx    %00
            rts

OOVBUF      ds    22                  ; length, letters: the last unknown word
LASTBUF     ds    22                  ; the last word
NAMEBUF     ds    22
PREVBUF     ds    MAXREPLY*2          ; the words of the last reply

* ================================================================ generate
generate    lda   H_NCTX              ; start: "nothing said yet" in every slot
            sta   tmp
:init       jsr   shiftctx
            lda   #0
            jsr   setctx
            dec   tmp
            bne   :init
            stz   tpos
            lda   #1
            sta   sentstart
            sta   first

:next       lda   H_XPOS              ; position inputs: 15 for each word so far
            sta   ptr2
            ldx   #0
            ldy   #0
:pos        lda   #15
            cpx   tpos
            bcc   :p1
            lda   #0
:p1         sta   (ptr2),y
            iny
            iny
            inx
            cpx   H_NPOS
            bcc   :pos

            ldx   #0
            jsr   runlayer
            ldx   #4
            jsr   runlayer
            ldx   #8
            jsr   runlayer

            jsr   sample
            lda   tok
            beq   :end
            lda   tpos
            asl
            tax
            lda   tok
            sta   PREVBUF,x
            jsr   printtok
            jsr   gflush              ; show the word in the bubble
            jsr   shiftctx
            lda   tok
            jsr   setctx
            inc   tpos
            lda   tpos
            cmp   #MAXREPLY
            bcc   :next
:end        lda   tpos
            sta   prevlen
            jsr   newline
            rts

* make room for a new word in the context
shiftctx    lda   H_XCTX
            sta   ptr2
            clc
            adc   H_DEMB2
            sta   ptr3
            ldy   H_CTXMOVE
:l          dey
            dey
            lda   (ptr2),y
            sta   (ptr3),y
            cpy   #0
            bne   :l
            rts

* unpack the embedding of word A into the newest context slot
setctx      sta   m1
            lda   #0
            ldx   H_EMBRB
:m          clc
            adc   m1
            dex
            bne   :m
            clc
            adc   H_EMBPTR
            sta   ptr
            lda   H_EMBPTR+2
            adc   #0                  ; (the table may run into the next bank)
            sta   ptr+2
            lda   H_XCTX
            sta   ptr2
            ldy   #0
:u          lda   [ptr]
            inc   ptr
            pha
            and   #$000F
            sta   (ptr2),y
            iny
            iny
            pla
            lsr
            lsr
            lsr
            lsr
            and   #$000F
            sta   (ptr2),y
            iny
            iny
            cpy   H_DEMB2
            bcc   :u
            rts

* pick the next word: the highest score, after adding noise to each one
* (the "Gumbel trick": the same as rolling dice by the model's probabilities).
sample      lda   #$8000
            sta   bestv
            stz   besti
            ldx   #0                  ; word number
            ldy   #0
:loop       lda   LOGITS,y
            sta   cand
            lda   GREEDY
            and   #$00FF
            bne   :cmp
            phx
            jsr   rand
            and   #$00FF
            asl
            tax
            lda   GUMBEL,x
            plx
            clc
            adc   cand
            sta   cand
:cmp        lda   cand
            sec
            sbc   bestv
            bvc   :nv
            eor   #$8000
:nv         bmi   :no
            beq   :no
            lda   cand
            sta   bestv
            stx   besti
:no         iny
            iny
            inx
            cpx   H_NOUT
            bcc   :loop
            lda   besti
            sta   tok
            rts

rand        lda   seed
            asl
            asl
            asl
            asl
            asl
            asl
            asl
            eor   seed
            sta   seed
            xba
            and   #$00FF
            lsr
            eor   seed
            sta   seed
            xba
            and   #$FF00
            eor   seed
            sta   seed
            rts

* print word tok: a space before words, none before punctuation, a capital
* at the start of a sentence, and no word split across two lines
printtok    stz   pp+2
            lda   tok
            cmp   #NSPECIAL
            bcs   :voc
            cmp   #T_COPY
            beq   :copy
            cmp   #T_NEW
            bne   :name
            ldx   #OOVBUF             ; <new>: the unknown word is the name,
            lda   hasoov
            bne   :keep
            ldx   #LASTBUF            ; or else the last word
            lda   haslast
            beq   :name
:keep       stx   ptr3
            ldy   #20
:cp         lda   (ptr3),y
            sta   NAMEBUF,y
            dey
            dey
            bpl   :cp
            lda   #1
            sta   hasname
:name       ldx   #NAMEBUF
            lda   hasname
            bne   :word
            ldx   #str_friend
            bra   :word
:copy       ldx   #OOVBUF             ; <copy>: say the unknown word
            lda   hasoov
            bne   :word
            ldx   #str_that
            bra   :word
:voc        asl
            tay
            lda   [vix],y
            tax
            lda   vix+2
            sta   pp+2
            lda   tok
            cmp   #NSPECIAL+4
            bcs   :word
            stx   pp                  ; . , ! ?
            ldy   #1
            lda   [pp],y
            and   #$00FF
            pha
            jsr   putc
            pla
            cmp   #$2C
            beq   :pdone
            lda   #1
            sta   sentstart
:pdone      rts
:word       stx   pp                  ; length byte, then letters
            lda   tok                 ; a word the user typed gets a capital
            cmp   #NSPECIAL
            bcs   :len
            lda   #1
            sta   sentstart
:len        lda   [pp]
            and   #$00FF
            sta   m1
            lda   first
            bne   :nosp
            lda   cx
            sec                       ; the space too
            adc   m1
            cmp   #80
            bcc   :sp
            jsr   newline
            lda   #1                  ; (the bubble still wants its space)
            sta   gspace
            bra   :nosp
:sp         lda   #' '
            jsr   putc
:nosp       stz   first
            ldy   #1
:ch         lda   [pp],y
            and   #$00FF
            ldx   sentstart
            beq   :out
            stz   sentstart
            cmp   #'a'
            bcc   :out
            cmp   #'z'+1
            bcs   :out
            and   #$00DF
:out        jsr   putc
            iny
            dec   m1
            bne   :ch
            rts

str_friend  dfb   6
            asc   'friend'
str_that    dfb   4
            asc   'that'
