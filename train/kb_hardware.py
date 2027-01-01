"""
kb_hardware.py - what Cortland knows about the hardware of the Apple IIgs.

Each entry:  ways of asking (patterns, see corpus.py)  ->  one answer.
The answers keep to what the sources say.  "ROM 01" means the original 256K
logic board and "ROM 3" the 1 MB logic board of the Hardware Reference.

Sources, read January 2027:
  Apple IIGS Hardware Reference, second edition (Apple, 1989), full text:
    https://archive.org/details/Apple_IIgs_Hardware_Reference_HiRes
  Apple IIGS Firmware Reference (Apple, 1987), full text:
    https://archive.org/details/Apple_IIgs_Firmware_Reference_HiRes
  Apple IIGS Owner's Guide and Getting Started (Apple, 1986):
    https://apple2.callapple.org/manuals/gsowners/ (pages 2 to 175)
    https://apple2.callapple.org/manuals/gsgetstart/page14.html
  Wikipedia:
    https://en.wikipedia.org/wiki/Apple_IIGS
    https://en.wikipedia.org/wiki/WDC_65C816
    https://en.wikipedia.org/wiki/Mega_II
    https://en.wikipedia.org/wiki/Integrated_Woz_Machine
    https://en.wikipedia.org/wiki/Apple_Desktop_Bus
    https://en.wikipedia.org/wiki/Zilog_SCC
    https://en.wikipedia.org/wiki/LocalTalk
    https://en.wikipedia.org/wiki/Disk_II
    https://en.wikipedia.org/wiki/Apple_II_graphics
    https://en.wikipedia.org/wiki/Apple_II_accelerators
    https://en.wikipedia.org/wiki/Apple_II_sound_cards
  Jon Relay's Apple II Info Archives, I/O memory list:
    https://www.kreativekorp.com/miscpages/a2info/iomemory.shtml
  comp.sys.apple2 FAQs (Csa2):
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2SOUND.html
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2ERRLIST.html
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2POWER.html
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2ACCEL.html
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2HDNSCSI.html
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2FDRIVE.html
    https://www.apple2.org.za/gswv/a2zine/faqs/Csa2MONITOR.html
  ReActiveMicro wiki:
    https://wiki.reactivemicro.com/TransWarp_GS
    https://wiki.reactivemicro.com/GS-RAM_Plus
  Big Mess o' Wires:
    https://www.bigmessowires.com/2015/04/09/more-fun-with-apple-iigs-disks/
    https://www.bigmessowires.com/floppy-emu/
  https://www.classic-computers.org.nz/blog/2012-10-28-cffa3000.htm
  https://a2retrosystems.com/products.htm
  This project's own emulator tested code: src/cortland.s and src/boot.s.
"""
FACTS = []


def F(pats, answer):
    FACTS.append((pats, answer))


# ---- the processor and its speed --------------------------------------------
F(["what are the two speeds of the iigs", "what is fast mode and normal mode", "how fast is normal speed", "what speeds can the iigs run at",
   "what is the slow speed of the iigs", "how many mhz is the iigs in slow mode", "what is normal speed on the iigs"],
  "The IIgs runs at 2.8 MHz in fast mode. In normal mode it runs at 1.024 MHz, the speed of the older Apple II computers.")
F(["do programs in ram run at full speed", "why is ram slower than rom", "how fast do programs in ram run", "does ram refresh slow the iigs",
   "why is the real speed less than 2 8 mhz", "what is the real speed of the iigs", "how fast do programs in rom run"],
  "Programs in ROM run at the full 2.8 MHz. Programs in RAM run about 8 percent slower, because the fast memory needs refresh cycles.")
F(["what is emulation mode", "what mode does the 65c816 start in", "what is 6502 emulation mode", "how does the 65c816 run 6502 code",
   "can the 65c816 run 6502 programs", "what does the 65c816 do at reset"],
  "At reset the 65C816 starts in emulation mode, where it acts like the 8 bit 65C02. That lets it run old Apple II programs.")
F(["what is native mode", "what is 65c816 native mode", "how do you get to native mode", "what does native mode do",
   "how does the 65c816 get 16 bit registers", "what is 16 bit mode"],
  "In native mode the 65C816 turns on all its new features, like 16 bit registers and a 16 bit stack pointer.")
F(["what registers does the 65c816 have", "how many registers does the 65c816 have", "what are the registers of the iigs cpu",
   "tell me about the 65c816 registers", "list the 65c816 registers", "what registers does the iigs cpu have"],
  "The 65C816 has an accumulator, two index registers, a direct register, a stack pointer and a program counter, all 16 bit, and three 8 bit registers.")
F(["who is bill mensch", "who designed the 65816", "who created the 65c816", "when was the 65c816 designed", "when was the 65c816 finished",
   "how was the 65c816 developed", "why was the 65c816 made"],
  "Bill Mensch of the Western Design Center began the 65C816 in 1982, after talking with Apple about a new Apple II. It was finished in March 1984.")
F(["what does 65c816 mean", "why is it called the 65c816", "what does the 816 mean", "what does 816 stand for", "what does the name 65c816 mean",
   "where does the name 65816 come from"],
  "The 65 comes from its 65C02 mode. The 816 means that its registers can be 8 or 16 bits wide.")
F(["what else uses the 65c816", "which other computers use the 65c816", "does the super nintendo use the 65c816", "is the iigs cpu in the super nintendo",
   "what game console uses the 65816", "where else is the 65816 used"],
  "A modified 65C816 is the processor of the Super Nintendo Entertainment System.")

# ---- the custom chips -----------------------------------------------------------
F(["what chips are in the iigs", "what chips are on the iigs motherboard", "what are the main chips of the iigs", "list the iigs chips",
   "what custom chips does the iigs have", "what is on the iigs motherboard", "name the chips in the iigs"],
  "The main chips are the 65C816, the FPI, the Mega II, the VGC, the Ensoniq DOC, the IWM, the Zilog SCC and the ADB microcontroller.")
F(["what is {the fpi|the fpi chip|fpi}", "what does fpi stand for", "what does the fpi do", "fpi chip", "what is the fast processor interface",
   "which chip controls the fast memory", "tell me about the fpi"],
  "FPI stands for Fast Processor Interface. This custom chip controls the 65C816 and its fast memory, and links them to the slow Mega II side.")
F(["what is {the cya|the cya chip|cya}", "what does cya stand for", "cya chip", "what is control your apple", "tell me about the cya",
   "is the cya the same as the fpi"],
  "CYA stands for Control Your Apple. A IIgs has either an FPI chip or a CYA chip, and both do the same job.")
F(["what is inside the mega ii", "what does the mega ii replace", "which apple iie chips are in the mega ii", "what is in the mega ii chip",
   "does the mega ii have the iou and mmu", "what parts of the iie are in the mega ii"],
  "The Mega II holds the jobs of the IOU and MMU chips of the Apple IIe, plus its video and keyboard ROMs. It has no processor, RAM or ROM.")
F(["what does the mega ii control", "what is the mega ii responsible for", "what jobs does the mega ii do", "does the mega ii do the i o",
   "which chip has the soft switches", "which chip decodes the i o addresses"],
  "The Mega II decodes the I/O addresses, holds the soft switches, makes the old Apple II video modes and looks after its 128 kilobytes of slow memory.")
F(["what does the vgc do", "what jobs does the vgc do", "what is the video graphics controller", "does the vgc make all the video",
   "how do the vgc and mega ii share video", "which chip looks after the video memory"],
  "The VGC, or Video Graphics Controller, makes all the video output. The Mega II looks after the video memory in banks $E0 and $E1.")
F(["what is {the sound glu|the sound glu chip|sound glu}", "what does glu stand for", "what is a glu chip", "what is the general logic unit",
   "which chip connects the cpu to the doc", "how does the cpu talk to the sound chip"],
  "GLU stands for General Logic Unit. The Sound GLU sits between the 65C816, the Ensoniq DOC and the 64 kilobytes of sound RAM.")
F(["what is {the adb microcontroller|the keyboard micro|the adb micro}", "which chip reads the keyboard", "what chip controls adb",
   "what is the m50740", "what is the keyboard microcontroller", "which chip runs the apple desktop bus"],
  "The ADB microcontroller is an M50740 chip with its own RAM and ROM. It runs the Apple Desktop Bus and reads the keyboard and the mouse.")
F(["who designed the iwm", "who made the iwm", "who is wendell sander", "who put the disk controller on one chip", "where did the iwm come from",
   "who integrated the woz machine"],
  "Wendell Sander put the whole Disk II controller of Steve Wozniak onto one chip, the IWM.")
F(["where is the iwm in memory", "what address is the iwm", "what are the iwm addresses", "what is at c0e0", "what are the iwm soft switches",
   "how do you program the iwm", "what is at c0e0 to c0ef"],
  "The IWM has soft switches from $C0E0 to $C0EF, the same addresses as in the Apple IIc. Apple says to use firmware calls for disks.")
F(["what is {the scc|the scc chip|the zilog scc}", "what is the zilog 8530", "what is the z8530", "what serial chip does the iigs have",
   "which chip controls the serial ports", "what does scc stand for", "what is the 8530"],
  "The Zilog 8530 SCC, or Serial Communications Controller, controls the two serial ports. It has two channels, A and B.")
F(["where is the scc in memory", "what are the scc addresses", "what address is the scc", "what is at c038", "what is at c039", "what is at c03a",
   "what is at c03b", "what are the scc registers"],
  "The SCC is at $C038 to $C03B. $C038 and $C039 are the command registers for channels B and A, and $C03A and $C03B are the data registers.")
F(["what is {the slotmaker|the slot maker|slotmaker|the slotmaker chip}", "what does the slotmaker do", "what is the slot maker chip",
   "which chip buffers the slots", "tell me about the slotmaker", "which chip makes the annunciators"],
  "The Slotmaker is a custom chip that buffers the clock signals for the slots. It also provides the four annunciator outputs.")
F(["what is the clock chip", "what clock chip does the iigs have", "which chip keeps the time", "is the iigs clock a macintosh chip",
   "tell me about the clock chip", "what is the rtc chip"],
  "The real time clock is a Macintosh clock chip. It keeps the date and time, and holds 256 bytes of RAM kept alive by the battery.")
F(["where is the clock in memory", "what are the clock registers", "how do you read the clock chip", "what is at c033", "what address is the clock",
   "how does the cpu talk to the clock chip", "what is the clock data register"],
  "The clock chip is reached one byte at a time through the data register at $C033 and the control register at $C034. Apple says to use the firmware.")
F(["what ram chips does the iigs use", "how many ram chips are on the motherboard", "what memory chips are in a rom 01", "what ram chips are in a rom 01",
   "how many ram chips does a rom 01 have", "what kind of ram is on the iigs motherboard"],
  "The ROM 01 board has ten RAM chips of 64K by 4 bits. Four are the slow memory, four are the fast memory and two are the sound RAM.")
F(["how many rom chips does the iigs have", "how many rom chips are in a rom 3", "is the rom one chip", "what rom chips does the iigs have",
   "how many rom chips are in a rom 01", "why does the rom 3 rom not fit a rom 01"],
  "The ROM 01 has its ROM in one chip. The ROM 3 has two ROM chips, which do not fit the older board.")

# ---- memory map -----------------------------------------------------------------
F(["what is a bank", "what is a memory bank", "how big is a bank", "how is iigs memory divided", "what are banks on the iigs",
   "how many bytes are in a bank", "how is memory addressed on the iigs"],
  "IIgs memory is addressed as banks of 64 kilobytes each. A bank number is the top 8 bits of a 24 bit address.")
F(["what is the iigs memory map", "what is the memory map", "tell me about the memory map", "how is the iigs memory laid out",
   "where is everything in memory", "show me the memory map", "what banks does the iigs have"],
  "Fast RAM starts at bank $00, and the slow Mega II memory is banks $E0 and $E1. ROM is at the top, ending at bank $FF.")
F(["what is in bank 00", "what is in banks 00 and 01", "what is bank 0", "what is bank 1", "what are banks 00 and 01", "what is bank 01 used for",
   "what is in bank 01"],
  "Banks $00 and $01 are fast RAM. They act as the main and auxiliary memory of an Apple II, with the video areas shadowed to banks $E0 and $E1.")
F(["what is in bank e0", "what is in bank e1", "what are banks e0 and e1", "what is bank e0", "what is bank e1", "what is in banks e0 and e1",
   "where is the mega ii memory"],
  "Banks $E0 and $E1 are the 128 kilobytes of slow memory controlled by the Mega II. They hold the display buffers, and can not be expanded.")
F(["what is slow ram", "what is slow memory", "why does the iigs have slow ram", "why is the mega ii memory slow", "what is fast ram",
   "what is fast memory", "what is the difference between fast and slow ram"],
  "Slow memory is the Mega II memory, which holds the display buffers and always runs at 1.024 MHz. The rest is fast memory, at 2.8 MHz.")
F(["how much fast ram is built in", "how much fast ram does a rom 01 have", "how much slow ram does the iigs have", "how is the 256k split",
   "how much ram is on the rom 01 board", "how is the built in memory split"],
  "A ROM 01 has 128 kilobytes of fast RAM and 128 kilobytes of slow RAM. A ROM 3 has 1 megabyte of fast RAM and the same slow RAM.")
F(["where is expansion ram in memory", "what banks are expansion ram", "where does the memory card appear", "what bank does expansion memory start at",
   "what is in bank 02", "where is extra ram in the memory map"],
  "On a ROM 01, expansion RAM starts at bank $02. On a ROM 3, banks $00 to $0F are built in and expansion RAM starts at bank $10.")
F(["where is the rom in memory", "what banks are rom", "what bank is the rom in", "what is in bank ff", "what is in bank fe", "where is the rom 01 rom",
   "what are banks fe and ff"],
  "The ROM is at the top of memory. A ROM 01 has ROM in banks $FE and $FF, and a ROM 3 in banks $FC to $FF.")
F(["where is expansion rom in memory", "what are banks f0 to fd", "can rom be expanded", "can a memory card have rom", "what is a rom disk",
   "what is in bank f0", "how much rom can the iigs have"],
  "Banks from $F0 up are set aside for ROM on a memory card, for a total of 1 megabyte of ROM. Part of it can hold a ROM disk.")
F(["where is the i o in memory", "what is at c000", "what is the i o space", "where are the soft switches", "what is at c000 to cfff",
   "what is the c000 page", "where is the i o area"],
  "All I/O is memory mapped at $C000 to $CFFF. These addresses can be reached through banks $00, $01, $E0 and $E1.")
F(["what is the language card", "what is the language card area", "what is bank switched memory", "what is at d000 to ffff", "what is at d000",
   "how does the language card work", "what is language card ram"],
  "The language card is the area from $D000 to $FFFF, which can switch between ROM and RAM. $D000 to $DFFF has two blocks of RAM to pick from.")
F(["what is memory shadowing", "what is shadowing", "what does shadowing do", "how does shadowing work", "what is video shadowing",
   "what does shadowed mean", "tell me about shadowing"],
  "With shadowing, a write to a video area in bank $00 or $01 also goes to the same place in bank $E0 or $E1, where the video chips read it.")
F(["why does the iigs use shadowing", "what is shadowing for", "why is shadowing needed", "does shadowing slow the iigs", "how fast are video writes",
   "what is the purpose of shadowing"],
  "Shadowing keeps the system fast. Reads come from the fast bank, and only writes to a shadowed video area slow down to 1.024 MHz.")
F(["what is {the shadow register|c035|the register at c035}", "what is at c035", "where is the shadow register", "what address is the shadow register",
   "what does c035 do", "shadow register"],
  "The Shadow register is at $C035. Each bit that is set turns off shadowing for one video area, and at reset all video areas are shadowed.")
F(["what are the bits of the shadow register", "what do the bits of c035 mean", "what bits are in c035", "shadow register bits",
   "which bit of c035 is super hi res", "which bit turns off super hi res shadowing", "what is bit 3 of c035"],
  "In $C035, bit 0 is text page 1, bits 1 and 2 are High Resolution pages 1 and 2, bit 3 is Super High Resolution and bit 4 auxiliary pages.")
F(["what is bit 5 of c035", "is text page 2 shadowed", "what is text page 2 shadowing", "does the rom 3 shadow text page 2",
   "what is alternate display mode", "why is there an alternate display mode"],
  "On a ROM 3, bit 5 of $C035 controls shadowing of text page 2. A ROM 01 uses a desk accessory called Alternate Display Mode for that.")
F(["what is {the speed register|c036|the register at c036}", "what is at c036", "where is the speed register", "what address is the speed register",
   "what does c036 do", "what is the cya register", "speed register"],
  "The Speed register is at $C036. Bit 7 picks the speed, where 1 is 2.8 MHz and 0 is 1.024 MHz.")
F(["how do i change the speed in a program", "which bit sets the speed", "how does a program slow the iigs", "how do i set fast mode in assembly",
   "what is bit 7 of c036", "how do i switch to 1 mhz in code"],
  "Set bit 7 of $C036 for 2.8 MHz, or clear it for 1.024 MHz. Change only that bit, and leave the others as they are.")
F(["what is {the state register|c068|the register at c068}", "what is at c068", "where is the state register", "what address is the state register",
   "what does c068 do", "state register"],
  "The State register at $C068 holds eight Apple II soft switches in one byte, so an interrupt routine can save and put them back fast.")
F(["what is {the new video register|c029|the register at c029}", "what is at c029", "where is the new video register",
   "what address is the new video register", "what does c029 do", "new video register"],
  "The New Video register is at $C029. Bit 7 turns on Super High Resolution, and bit 6 makes the video memory one linear block.")
F(["how do i turn on super hi res", "how do you turn on super high resolution", "how do i switch to super hi res", "how do i enable shr",
   "how does a program turn on super hi res", "which bit turns on super hi res", "what is bit 7 of c029"],
  "Set bit 7 of the New Video register at $C029 to turn on Super High Resolution. Clear it to go back to the Apple II video modes.")
F(["what is {the screen color register|c022|the register at c022}", "what is at c022", "where is the text color register",
   "what address sets the text color", "how do i set the text color in a program", "what does c022 do", "how do i change the background color in code"],
  "The Screen Color register is at $C022. The high 4 bits are the text color and the low 4 bits are the background color.")
F(["what is {the border color register|c034|the register at c034}", "what is at c034", "where is the border color register",
   "what address sets the border color", "how do i set the border color in a program", "what does c034 do", "how do i change the border in code"],
  "The Border Color register is at $C034. Its low 4 bits are the border color, and its high 4 bits control the clock chip, so leave those alone.")
F(["what is {the monochrome register|c021|the register at c021}", "what is at c021", "how do i turn off color in a program",
   "what address sets monochrome", "what does c021 do", "how do i get black and white video"],
  "The Monochrome/Color register is at $C021. Set bit 7 for black and white composite video, or clear it for color.")
F(["what is {the slot register|c02d|the register at c02d}", "what is at c02d", "where is the slot register", "what address is the slot register",
   "what does c02d do", "how does the iigs pick a port or a card"],
  "The Slot register is at $C02D. A 1 in the bit for a slot picks the card in that slot, and a 0 picks the built in device.")
F(["what is at c019", "how do i wait for vertical blanking", "how do i read vbl", "where is the vbl flag", "how can a program sync to the screen",
   "what is rdvbl", "how do i check for vertical blank"],
  "Read bit 7 of $C019 to see if the display is in vertical blanking. On the IIgs the bit has the opposite sense to the Apple IIe.")
F(["what is at c02e", "what is at c02f", "what are the video counters", "how do i read the scan line number", "where are the vertical and horizontal counters",
   "what is vertcnt", "what is horizcnt", "how do i know which line is being drawn"],
  "$C02E and $C02F hold the bits of the vertical and horizontal video counters, so a program can tell where the display beam is.")
F(["what is 80store", "what is at c001", "what does 80store do", "what is the 80store switch", "how do i write to auxiliary text memory",
   "how do i reach the other half of the 80 column screen"],
  "A write to $C001 turns 80STORE on and a write to $C000 turns it off. With 80STORE on, the PAGE2 switch picks main or auxiliary display memory.")
F(["what is at c00c", "what is at c00d", "how do i turn on 80 columns in a program", "which soft switch is 80 columns", "what is set80vid",
   "how do i switch to 40 columns in code"],
  "A write to $C00D turns on the 80 column display, and a write to $C00C goes back to 40 columns.")
F(["what is at c050", "what is at c051", "what is the text soft switch", "how do i switch to text mode in a program", "what are txtclr and txtset",
   "which soft switch picks graphics or text"],
  "$C050 picks graphics and $C051 picks text. These two soft switches work on a read or a write.")
F(["what is at c054", "what is at c055", "what is the page2 switch", "what is page2", "how do i show page 2", "which soft switch picks the display page"],
  "$C054 picks display page 1 and $C055 picks page 2. With 80STORE on, $C055 picks the auxiliary half of page 1.")
F(["what is at c056", "what is at c057", "what is the hires switch", "how do i switch to hi res in a program", "which soft switch is hi res",
   "which soft switch is lo res"],
  "$C056 picks low resolution graphics and $C057 picks high resolution graphics.")
F(["what is an3", "what is at c05e", "what is at c05f", "what is annunciator 3", "how do i turn on double hi res in a program",
   "which soft switch is double hi res"],
  "AN3 is annunciator 3, at $C05E and $C05F. It is also the switch for double High Resolution, along with the 80 column and High Resolution switches.")
F(["where is the keyboard in memory", "what address is the keyboard", "how do i read a key in assembly", "how do i read the keyboard in a program",
   "what is the keyboard data register", "how does a program read a key"],
  "The last key pressed is read at $C000. Bit 7 is set when a new key is waiting, and the low 7 bits are its ASCII code.")
F(["what is at c025", "what is the modifier key register", "how do i read the shift key", "how do i read the open apple key in a program",
   "how can a program tell if control is down", "where are the modifier keys in memory"],
  "The Modifier Key register is at $C025. Bit 0 is Shift, bit 1 Control, bit 2 Caps Lock, bit 4 the keypad, bit 6 Option and bit 7 Open Apple.")
F(["where is text page 1", "where is the text screen in memory", "what address is the text screen", "what is at 0400", "where is the 40 column screen",
   "where is text page 2", "what is at 0800"],
  "Text page 1 is at $0400 to $07FF and text page 2 is at $0800 to $0BFF. Low resolution graphics use the same memory.")
F(["where is the 80 column screen in memory", "how is 80 column text stored", "where are the 80 columns kept", "how does 80 column memory work",
   "which columns are in auxiliary memory", "where is the 80 column text"],
  "80 column text uses $0400 to $07FF in both main and auxiliary memory, banks $E0 and $E1. Of each pair, the auxiliary byte is shown first.")
F(["where is hi res page 1", "where is the hi res screen in memory", "what address is hi res", "where is hi res page 2", "what is at 4000",
   "how big is a hi res page", "where is the high resolution screen"],
  "High Resolution page 1 is at $2000 to $3FFF and page 2 is at $4000 to $5FFF. Each page is 8192 bytes.")
F(["what are the slot i o addresses", "what is at c090", "where is slot i o in memory", "what addresses does a slot use", "what is devsel",
   "how many i o addresses does a slot have"],
  "Each slot has 16 I/O addresses of its own, starting at $C090 for slot 1 and ending at $C0FF for slot 7.")
F(["where is the slot rom", "what is at c100", "what is at cn00", "what is slot rom space", "where is the rom of a card", "what is at c600",
   "how much rom does a card have"],
  "Each slot has one page of 256 bytes for ROM at $Cn00, where n is the slot number. Slot 6 is at $C600.")

# ---- video in depth ---------------------------------------------------------------
F(["where is the super hi res screen in memory", "what address is the super high resolution screen", "where is shr memory", "what is at e1 2000",
   "where does the shr screen start", "how big is the super hi res buffer", "where is the super hi res buffer"],
  "The Super High Resolution buffer is 32 kilobytes in bank $E1, from $2000 to $9FFF. It holds pixels, control bytes and palettes.")
F(["where are the super hi res pixels", "where is the shr pixel data", "what is at 2000 to 9cff", "how many bytes is a super hi res line",
   "how many bytes per scan line", "how is the shr pixel data laid out", "how big is the shr pixel area"],
  "The pixels are at $2000 to $9CFF, in order from the top left of the screen. Each of the 200 lines takes 160 bytes.")
F(["what is a scan line control byte", "what is an scb", "what are the scbs", "where are the scan line control bytes", "what is at 9d00",
   "where are the scbs", "what is at 9d00 to 9dc7"],
  "There are 200 scan line control bytes at $9D00 to $9DC7 in bank $E1, one for each line. The byte for a line sets its mode and palette.")
F(["what are the bits of a scan line control byte", "what do the scb bits mean", "what bits are in an scb", "scb bits",
   "what does each bit of the scb do", "how do i set 640 mode for a line", "which scb bit is 640 mode"],
  "In a control byte, bit 7 picks 640 pixels, bit 6 turns on the interrupt, bit 5 turns on fill mode and bits 0 to 3 pick the palette.")
F(["where are the palettes", "where are the super hi res palettes", "what is at 9e00", "where is the palette memory", "what is at 9e00 to 9fff",
   "how big is a palette", "how many palettes are there"],
  "The 16 palettes are at $9E00 to $9FFF in bank $E1. Each palette is 32 bytes, with 16 colors of 2 bytes each.")
F(["how is a palette color stored", "what is the palette format", "how is a color stored", "what is the format of a palette entry",
   "how do i set a palette color", "which byte is red", "how are red green and blue stored"],
  "A palette color takes 2 bytes. The first byte has green in its high 4 bits and blue in its low 4 bits, and the second byte has red.")
F(["how many bits is a pixel in 320 mode", "how are pixels stored in 320 mode", "how many pixels in a byte in 320 mode", "what is the 320 pixel format",
   "how does 320 mode store pixels", "how many bits per pixel in 320 mode"],
  "In 320 mode a pixel is 4 bits, so a byte holds two pixels. Each pixel can be any of the 16 colors in the palette of its line.")
F(["how many bits is a pixel in 640 mode", "how are pixels stored in 640 mode", "how many pixels in a byte in 640 mode", "what is the 640 pixel format",
   "how does 640 mode store pixels", "how many bits per pixel in 640 mode"],
  "In 640 mode a pixel is 2 bits, so a byte holds four pixels. Each pixel can be one of only 4 colors.")
F(["which palette colors does 640 mode use", "how does 640 mode pick colors", "how are the 16 colors used in 640 mode", "what are the color groups in 640 mode",
   "why do 640 mode pixels use different colors", "how does the palette work in 640 mode"],
  "In 640 mode the four pixels of a byte use different palette colors, first 8 to 11, then 12 to 15, then 0 to 3, then 4 to 7.")
F(["how does dithering work", "how does 640 mode get 16 colors", "how do you dither in 640 mode", "how does the iigs mix colors in 640 mode",
   "why does 640 mode look like it has more colors", "how do i get orange in 640 mode"],
  "Two pixels next to each other in different colors mix on the screen into a third color, so red next to yellow looks orange. That gives up to 16 colors.")
F(["what does color 0 do in fill mode", "how many colors in fill mode", "how do i use fill mode", "what is color fill mode", "color fill",
   "what is the rule for fill mode", "how does color fill work"],
  "In fill mode a pixel of color 0 takes the color of the pixel to its left. That leaves 15 colors, and the first pixel must not be 0.")
F(["what is a scan line interrupt", "what is the scan line interrupt", "how do scan line interrupts work", "when does the scan line interrupt happen",
   "can i get an interrupt on a screen line", "how do i split the screen with an interrupt"],
  "A scan line interrupt happens at the start of a line whose control byte has bit 6 set. It only works in Super High Resolution.")
F(["what is {the vgc interrupt register|c023|the register at c023}", "what is at c023", "where is the vgc interrupt register", "what does c023 do",
   "how do i turn on scan line interrupts", "what are the bits of c023"],
  "The VGC Interrupt register is at $C023. Bit 1 enables the scan line interrupt and bit 2 the one second interrupt, and bits 5 to 7 show the status.")
F(["what are the 16 apple ii colors", "what are the 16 colors", "name the 16 colors", "what are the text color names", "list the apple ii colors",
   "what colors can the border be", "what are the lo res colors"],
  "From 0 to 15 they are black, deep red, dark blue, purple, dark green, dark gray, medium blue, light blue, brown, orange, light gray, pink, light green, yellow, aquamarine, white.")
F(["what are the standard text colors", "what color is the text at startup", "what are the default screen colors", "what is the normal text color",
   "why is the iigs screen blue", "what color is the background at startup"],
  "The standard text display is white on a medium blue background. You can change the colors in the Control Panel.")
F(["what is the border", "what is the screen border", "does the iigs screen have a border", "where is the border", "what is the border area",
   "can a program change the border"],
  "The border is the colored area around the display. It can be any of the 16 Apple II colors, set in the Control Panel or at $C034.")
F(["what characters can the iigs show", "how many characters does the iigs have", "what is mousetext", "what are mousetext characters",
   "does the iigs have mousetext", "what is in the character set"],
  "The IIgs shows 96 ASCII characters in upper and lower case, and 32 graphics characters called MouseText.")
F(["how are the hi res colors made", "what are the hi res colors", "what are the six hi res colors", "how does hi res color work",
   "why does hi res have only six colors", "what colors does hi res have"],
  "The High Resolution colors are black, white, purple, green, orange and blue. The top bit of each byte picks purple and green, or blue and orange.")
F(["where is the composite video output", "what is the rca jack for", "what kind of connector is composite video", "how do i connect a composite monitor",
   "is the composite output an rca jack", "what is the composite video port"],
  "Composite video comes out of an RCA jack on the back. It is NTSC color video, and it drives a composite monitor.")
F(["can i read 80 columns on a tv", "does 80 column text work on a tv", "why is 80 column text blurry", "what monitor do i need for 80 columns",
   "is 80 column text clear on composite", "can a television show 80 columns"],
  "On a television set, 80 column text is too blurry to read, so use 40 columns. Clear 80 column text needs a monitor with 7 MHz of bandwidth or more.")
F(["what is the rgb connector", "what kind of connector is the rgb port", "how many pins does the rgb port have", "what is the 15 pin video port",
   "what is the da 15 connector", "tell me about the rgb port"],
  "The RGB port is a 15 pin DA 15 connector on the back. It is for a monitor with analog RGB inputs.")
F(["can the iigs do 50 hertz", "how do i set 50 hertz", "is the iigs 50 or 60 hertz", "does the iigs work at 50 hz", "how do i pick 50 or 60 hertz",
   "what is the screen refresh rate", "what is the hertz setting"],
  "The display is 60 hertz as standard. The Control Panel can switch it to 50 hertz for countries that use it.")
F(["what is the video overlay card", "what is the apple ii video overlay card", "what does the video overlay card do", "what is a voc",
   "can the iigs overlay video", "tell me about the video overlay card"],
  "The Apple II Video Overlay Card lays the Apple II screen image over a video feed. It has its own Mega II chip.")

# ---- sound in depth ---------------------------------------------------------------
F(["how does the ensoniq make sound", "how does the doc work", "how do the oscillators work", "what is an oscillator in the doc",
   "how does the sound chip play a sample", "how does wavetable sound work on the iigs"],
  "A DOC oscillator does not make a tone itself. It steps through bytes in the sound RAM, and each byte is turned into a voltage for the speaker.")
F(["what is a wavetable", "what are wavetables", "what is in the sound ram", "how is a sound stored", "what is wavetable data",
   "where are the samples kept"],
  "A wavetable is a run of sample bytes in the sound RAM. Its values give the shape of the sound, and the speed it is read at gives the pitch.")
F(["how big can a wavetable be", "what sizes can a wavetable be", "how long can a sample be", "what is the biggest wavetable",
   "what is the smallest wavetable", "where must a wavetable start"],
  "A wavetable can be from 256 bytes to 32 kilobytes, in eight sizes. It must start on a page boundary.")
F(["what are the oscillator modes", "what modes do the oscillators have", "what are the doc modes", "list the oscillator modes",
   "how many modes does an oscillator have", "what modes does the ensoniq have"],
  "Each oscillator has four modes, called free run, one shot, sync and swap.")
F(["what is free run mode", "what is free run", "what does free run mode do", "how do i loop a sound", "which mode repeats a sound",
   "how does the doc loop a sample"],
  "In free run mode the oscillator plays its wavetable again and again, until it is halted or meets a 0 in the data.")
F(["what is one shot mode", "what is one shot", "what does one shot mode do", "how do i play a sound once", "which mode plays a sound once",
   "how does the doc play a sample once"],
  "In one shot mode the oscillator plays its wavetable once and stops at the end.")
F(["what does a zero do in a wavetable", "why can a sample not have a zero", "what stops an oscillator", "what ends a sample",
   "why does a 0 stop the sound", "how do i mark the end of a sample"],
  "A byte of 0 in a wavetable halts the oscillator. So sample data must not hold a 0, and unused space should start with eight of them.")
F(["how is the volume of an oscillator set", "what is the volume register", "does each oscillator have its own volume", "how does the doc set volume",
   "how many volume levels does an oscillator have", "how do i set the volume of a voice"],
  "Each oscillator has an 8 bit volume register. Each sample byte is multiplied by it to give the output level.")
F(["how many oscillators can be on", "how do i turn on oscillators", "what is the oscillator enable register", "can i use fewer oscillators",
   "how do i set the number of oscillators", "how many oscillators are on at reset"],
  "The Oscillator Enable register sets how many oscillators run, from 1 to 32. You write the number times 2, and at reset only one is on.")
F(["why is the iigs called a 15 voice system", "why 15 voices", "does the iigs have 15 voices", "what is a generator", "what are generators",
   "which oscillators are reserved", "why are oscillators 30 and 31 reserved"],
  "A generator is a pair of oscillators. One of the 16, oscillators 30 and 31, is kept as a timer for the system, which leaves 15 voices.")
F(["can the iigs record sound", "can the iigs digitize sound", "does the iigs have a sound input", "what is the a d converter",
   "does the doc have an analog to digital converter", "how do i sample sound on the iigs"],
  "The DOC has an analog to digital converter. Its input is pin 1 of the sound connector on the motherboard, and a conversion takes 31 microseconds.")
F(["how many sound channels does the iigs have", "how many output channels does the doc have", "what are the sound channels", "what is a sound channel",
   "how many speaker channels", "can the iigs drive 16 speakers"],
  "Each oscillator is sent to one of 16 output channels. The sound connector only carries 3 of the 4 channel bits, so a card can split out 8.")
F(["how do stereo cards work", "how does a stereo card work", "how is stereo made on the iigs", "how does a stereo card split left and right",
   "which channels are left and right", "how does a stereo board get two channels"],
  "A stereo card plugs into the sound connector. Most use only the lowest channel bit to sort the oscillators into left and right.")
F(["why is the built in sound mono", "does the motherboard mix the channels", "why do i only hear mono", "where do the channels go without a card",
   "is the sound jack really mono", "is the audio jack stereo"],
  "The motherboard ignores the channel numbers and mixes every oscillator into the speaker and the audio jack. So both sides of the jack are the same.")
F(["what is j25", "what is the j25 connector", "what is the sound connector", "what is the molex connector", "what is the sound expansion connector",
   "where do stereo cards plug in", "what is the 7 pin connector"],
  "J25 is a 7 pin Molex connector on the motherboard for sound in and out. Stereo cards and sound digitizers plug in there.")
F(["what is the j25 pinout", "what pins are on j25", "what signals are on the sound connector", "what are the pins of the sound connector",
   "what is on pin 1 of j25", "what is on pin 3 of j25"],
  "On J25, pin 1 is the analog input, pin 2 ground, pin 3 the sound output, pins 4, 5 and 7 the channel number and pin 6 the strobe.")
F(["what is the sonic blaster", "what is the ae sonic blaster", "tell me about the sonic blaster", "who made the sonic blaster",
   "what stereo cards are there", "name a stereo card"],
  "The Sonic Blaster from Applied Engineering is a stereo card. It can also record 8 bit sound, at up to 15,184 hertz in stereo.")
F(["what are the sound glu registers", "what is at c03c", "what are c03c to c03f", "where is the sound chip in memory", "what address is the sound chip",
   "how do i program the doc", "what are the sound registers"],
  "The Sound GLU has four registers. $C03C is the control register, $C03D is the data register, and $C03E and $C03F are the low and high address pointer.")
F(["what are the bits of c03c", "what is the sound control register", "what do the bits of the sound control register mean", "sound control register bits",
   "where is the system volume", "which register sets the volume"],
  "In $C03C, bits 0 to 3 are the volume, bit 5 is auto increment of the pointer, bit 6 picks sound RAM or the DOC and bit 7 is busy.")
F(["what is at c03d", "what is the sound data register", "how do i write to the sound ram", "how do i load a sample into the doc",
   "how do i fill the sound ram", "how do i write a doc register"],
  "Set the pointer at $C03E and $C03F, then write bytes to the data register at $C03D. Bit 6 of $C03C sends them to sound RAM or to the DOC.")
F(["can a program reach the sound ram directly", "is the sound ram in the memory map", "can the cpu address the sound ram", "where is the sound ram",
   "is the sound ram in a bank", "how do i get at the sound ram"],
  "The sound RAM is not in the memory map of the 65C816. It can only be reached through the Sound GLU registers.")
F(["what is at c030", "how does the old apple ii speaker work", "what is the speaker soft switch", "how do i click the speaker", "how do i beep in assembly",
   "what is old apple sound", "how does 1 bit sound work"],
  "Each read of $C030 flips the speaker once and makes a click. Old Apple II programs make tones by doing that in a timed loop.")
F(["does the iigs have a speaker", "does the iigs have a built in speaker", "where is the speaker in the iigs", "what plays the sound in the iigs",
   "what does the internal speaker play", "is there a speaker inside the iigs"],
  "Yes. The IIgs has a built in speaker in its base, which plays both the old Apple II sound and the sound of the Ensoniq chip.")
F(["does the rom 3 have better sound", "does the rom 01 have noisy sound", "is there noise in the iigs sound", "why is my iigs sound noisy",
   "did apple fix the sound noise", "which iigs has cleaner sound"],
  "The ROM 3 board fixed audio noise that got into the Ensoniq sound on the older board.")

# ---- Apple Desktop Bus, keyboard, mouse ---------------------------------------------
F(["what connector does adb use", "what kind of plug is adb", "how many pins does adb have", "what is the adb connector", "is adb a mini din",
   "what does an adb plug look like"],
  "ADB uses a 4 pin mini DIN connector, the same kind as S Video. The four pins are data, power on, 5 volts and ground.")
F(["how many adb devices can i connect", "how many devices can adb have", "how many devices on the apple desktop bus", "how many adb addresses are there",
   "can i connect two mice", "how many keyboards can the iigs have"],
  "Each ADB device has a 4 bit address, so there are 16 addresses. The host moves a device to a new address if two of them clash.")
F(["what can i connect to adb", "what devices use adb", "what adb devices are there", "can i use a trackball on the iigs",
   "can i use a graphics tablet on the iigs", "can i use an adb joystick"],
  "ADB takes keyboards, mouse devices, trackballs, joysticks and graphics tablets.")
F(["how many adb ports does the iigs have", "where is the adb port", "is there more than one adb port", "how many adb connectors are on the back",
   "where do i plug in the keyboard", "where does the keyboard plug in"],
  "The IIgs has one ADB port on the back, a 4 pin mini DIN. The keyboard and the mouse connect through it.")
F(["is the iigs keyboard detached", "does the iigs keyboard have a numeric keypad", "what keys does the iigs keyboard have",
   "does the iigs have a separate keyboard", "does the keyboard have a keypad", "what is the iigs keyboard like"],
  "The IIgs keyboard is detached from the computer and has a numeric keypad.")
F(["how do i restart the iigs", "how do i reset the iigs", "what is control open apple reset", "how do i reboot the iigs", "what keys restart the computer",
   "what does control open apple reset do", "how do i do a warm start"],
  "Press Control, Open Apple and Reset together to restart the IIgs. Reset is the key with the triangle on it.")
F(["what keys open the control panel", "what is control open apple escape", "what does open apple control escape do", "how do i get the desk accessories menu",
   "how do i get to the control panel from a program", "what is the desk accessories menu"],
  "Press Open Apple, Control and Escape together to get the Desk Accessories menu. Pick Control Panel there, and when you quit you are back in your program.")
F(["what does option control reset do", "what is option control reset", "how do i get the control panel at startup", "what does holding option at power on do",
   "how do i get to the control panel with no program", "what is the startup menu"],
  "Press Option, Control and Reset, or hold Option while you turn the power on. On the menu that comes up, press 1 to enter the Control Panel.")
F(["what is the open apple key", "what is the command key on the iigs", "is open apple the command key", "what is the apple key",
   "what is the option key", "what was the solid apple key", "what are the open apple and option keys"],
  "The Open Apple key is also called the Command key. Open Apple and Option can also be read as game switches 0 and 1.")
F(["does the iigs keyboard repeat", "what is auto repeat", "how do i change the key repeat speed", "how do i change the repeat delay",
   "can i make keys repeat faster", "what is key repeat"],
  "Keys repeat when you hold them down. The repeat speed and the delay before it starts are set in the Control Panel.")
F(["can the iigs use a dvorak keyboard", "does the iigs have dvorak", "how do i set the keyboard layout", "what keyboard layouts are there",
   "can i change the keyboard language", "what international keyboards are there"],
  "The Control Panel offers the standard layout, the Dvorak layout and eight international layouts.")
F(["what are sticky keys", "does the iigs have sticky keys", "what is keypad mouse", "can i move the mouse with the keyboard",
   "what is adb mouse emulation", "what did the rom 3 add to the keyboard"],
  "The ROM 3 has a new ADB microcontroller with sticky keys, and a way to move the mouse pointer with the numeric keypad.")

# ---- serial ports ------------------------------------------------------------------
F(["what connector do the serial ports use", "what kind of plug is the printer port", "how many pins does the serial port have",
   "what is the serial connector", "are the serial ports mini din 8", "what does the modem port look like"],
  "The two serial ports use 8 pin mini DIN connectors. Both ports have the same pins.")
F(["how fast are the serial ports", "what baud rates does the iigs have", "what is the fastest baud rate", "what baud does the iigs support",
   "how many bits per second can the iigs send", "what speeds do the serial ports run at"],
  "With the built in firmware the serial ports run from 50 to 19,200 bits per second.")
F(["what can i connect to the serial ports", "what are the serial ports used for", "what plugs into the printer port", "what plugs into the modem port",
   "can i use a plotter", "can i connect two printers"],
  "Each serial port can drive a printer, a modem, a plotter or another serial device, or be the AppleTalk network port.")
F(["how do i set up the printer port", "how do i set the baud rate", "where do i set the serial port settings", "how do i set up the modem port",
   "how do i set parity", "where is the baud setting"],
  "The Control Panel has a Printer Port and a Modem Port menu. There you set the baud, data bits, stop bits and parity.")
F(["can the iigs use appletalk", "does the iigs have appletalk", "how do i connect to appletalk", "what is localtalk", "can the iigs go on a network",
   "does the iigs have networking built in", "which port is for appletalk"],
  "Yes, AppleTalk is built in. The network cable plugs into the printer port or the modem port, and the firmware treats it as slot 7.")
F(["how fast is localtalk", "how fast is appletalk on the iigs", "what speed is localtalk", "how many bits per second is localtalk",
   "what cable does localtalk use", "how fast is the apple network"],
  "LocalTalk runs at 230.4 kilobits per second over shielded twisted pair cable.")
F(["can the iigs boot from a network", "can the iigs start up from appletalk", "can the iigs boot from appleshare", "what is network booting on the iigs",
   "can the iigs start with no disk from a server", "does the iigs netboot"],
  "Yes. The IIgs can start up from an AppleShare server over AppleTalk, with the startup slot set to slot 7.")

# ---- disk port and drives -------------------------------------------------------------
F(["what is the disk port", "what is the disk drive port", "what connector is the disk port", "how many pins does the disk port have",
   "what is the 19 pin port", "what is the db 19 port", "where do the floppy drives plug in"],
  "The disk drive port is a 19 pin connector on the back. Both 3.5 inch and 5.25 inch drives plug into it, in a daisy chain.")
F(["how many drives can i connect", "how many floppy drives can the iigs have", "how many drives on the disk port", "how many drives can be daisy chained",
   "can i connect four drives", "what is the limit of drives"],
  "You can daisy chain up to four drives on the disk port, but no more than two Apple 3.5 Drives and two Apple 5.25 Drives.")
F(["what order do the drives go in", "what is the daisy chain order", "which drive goes first", "do 3 5 drives go before 5 25 drives",
   "how do i chain 3 5 and 5 25 drives", "where does the 5 25 drive go in the chain"],
  "The 3.5 inch drives must come first in the chain, closest to the computer. The 5.25 inch drives go after them.")
F(["what is smartport", "what is the smartport", "what is a smart port", "what does smartport do", "tell me about smartport",
   "how many devices can smartport have", "what is port 5"],
  "SmartPort is the firmware for slot 5. It controls the 3.5 inch drives, the RAM disk and the ROM disk, and can handle up to 127 devices.")
F(["what is the apple 3 5 drive", "how much does a 3 5 disk hold", "how big is a 3 5 inch disk", "how many kilobytes is a 3 5 disk",
   "tell me about the apple 3 5 drive", "what is an 800k disk"],
  "The Apple 3.5 Drive came out with the IIgs. It is Platinum in color, and its disks hold 800 kilobytes.")
F(["what is the apple 5 25 drive", "how much does a 5 25 disk hold", "how big is a 5 25 inch disk", "how many kilobytes is a 5 25 disk",
   "tell me about the apple 5 25 drive", "what is a 140k disk"],
  "The Apple 5.25 Drive is the Platinum version of the UniDisk, made for the IIgs. Its disks hold 140 kilobytes, on 35 tracks of 16 sectors.")
F(["what is a unidisk", "what is the unidisk 3 5", "what is a unidisk 3 5", "can i use a unidisk on the iigs", "what is an intelligent drive",
   "how is a unidisk different from an apple 3 5 drive", "how do i tell a unidisk from an apple 3 5 drive"],
  "The UniDisk 3.5 is an older 800 kilobyte drive with its own processor inside. It is white, and it works on the IIgs too.")
F(["which 5 25 drives work on a rom 3", "does a duodisk work on a rom 3", "can i use a unidisk 5 25 on a rom 3", "what 5 25 drive does the rom 3 need",
   "do old 5 25 drives work on a rom 3", "does a rom 3 need an apple 5 25 drive"],
  "Because of small electrical differences, only the Apple 5.25 Drive can be used on the disk port of a ROM 3.")
F(["what is a ram disk", "what is the ram disk", "does the iigs have a ram disk", "how do i make a ram disk", "how do i set the ram disk size",
   "what is ram5", "how big can the ram disk be"],
  "A RAM disk is memory that acts like a disk drive. You set its smallest and largest size in the Control Panel, in steps of 32 kilobytes.")

# ---- game port ------------------------------------------------------------------------
F(["what is the game port", "what is the joystick port", "what connector is the joystick port", "how many pins does the game port have",
   "where do i plug in a joystick", "what is the 9 pin port", "what is the game i o port"],
  "The game port is a 9 pin connector on the back for a joystick or hand controls. The same signals are on a 16 pin socket inside.")
F(["what is the internal game connector", "what is the 16 pin game socket", "what is j21", "is there a game socket inside the iigs",
   "what is the 16 pin dip socket", "where is the internal game port"],
  "The internal game connector is a 16 pin socket on the motherboard, below slot 4. Only it has the four annunciator outputs.")
F(["what signals does the game port have", "what inputs does the game port have", "how many paddles can the iigs read", "how many buttons does the game port have",
   "what are the game port inputs", "what are pdl0 to pdl3"],
  "The game port has four switch inputs and four analog paddle inputs. The fourth switch input is new in the IIgs.")
F(["how do i read a paddle", "how do i read the joystick in assembly", "what is at c064", "what is at c070", "how do the paddles work",
   "how does the joystick get read", "what are c064 to c067"],
  "A read of $C070 starts the paddle timers. Bit 7 of $C064 to $C067 then stays high for a time that depends on each paddle.")
F(["what is an annunciator", "what are the annunciators", "what are an0 to an3", "what are annunciator outputs", "what are the game port outputs",
   "can the game port switch things on"],
  "The annunciators are four 1 bit outputs, AN0 to AN3, that a program can turn on and off with soft switches.")

# ---- slots ------------------------------------------------------------------------------
F(["what kind of connector is a slot", "how many pins does a slot have", "what are the slot connectors", "how many pins is an apple ii card",
   "what is a 50 pin slot", "how are the slots numbered"],
  "The seven slots are 50 pin card edge connectors, numbered 1 to 7.")
F(["what is each slot for", "what is built into each slot", "what are the built in slot devices", "which port is which slot", "what do the slots map to",
   "what device is in each slot", "how do ports map to slots"],
  "Slot 1 is the printer port, 2 the modem port, 3 the 80 column display, 4 the mouse, 5 the 3.5 inch drives, 6 the 5.25 inch drives, 7 AppleTalk.")
F(["what is slot 1", "what is in slot 1", "what is slot 1 for", "which slot is the printer", "what slot is the printer port", "what does slot 1 do"],
  "Slot 1 is the printer port, unless you set it to Your Card.")
F(["what is slot 2", "what is in slot 2", "what is slot 2 for", "which slot is the modem", "what slot is the modem port", "what does slot 2 do"],
  "Slot 2 is the modem port, unless you set it to Your Card.")
F(["what is slot 3", "what is in slot 3", "what is slot 3 for", "which slot is the 80 column card", "what slot is the text display", "what does slot 3 do"],
  "Slot 3 is the built in 80 column text display. A card there can still use the I/O signals, even when the built in firmware is on.")
F(["what is slot 4", "what is in slot 4", "what is slot 4 for", "which slot is the mouse", "what slot is the mouse port", "what does slot 4 do"],
  "Slot 4 is the built in mouse port, unless you set it to Your Card.")
F(["what is slot 5", "what is in slot 5", "what is slot 5 for", "which slot is the 3 5 drive", "what slot are the 3 5 drives", "what does slot 5 do"],
  "Slot 5 is SmartPort. The 3.5 inch drives on the disk port show up there, and so does the RAM disk.")
F(["what is slot 6", "what is in slot 6", "what is slot 6 for", "which slot is the 5 25 drive", "what slot are the 5 25 drives", "what does slot 6 do"],
  "Slot 6 is the disk port for 5.25 inch drives, unless you set it to Your Card.")
F(["what is slot 7", "what is in slot 7", "what is slot 7 for", "which slot is appletalk", "what slot is appletalk", "what does slot 7 do"],
  "Slot 7 is set to Your Card as standard. It can be set to the built in AppleTalk instead.")
F(["what is your card", "what does your card mean", "how do i turn on a slot", "how do i use a card in a slot", "how do i activate a card",
   "how do i switch a slot to my card", "why does my card not work"],
  "Each slot is either its built in port or the card in it, never both. In the Slots menu of the Control Panel, set the slot to Your Card.")
F(["when do slot changes take effect", "do i need to restart after changing a slot", "why did my slot change not work", "when does your card take effect",
   "do control panel slot changes need a restart", "how do i make a slot change take effect"],
  "Changes to the slot settings do not take effect until you restart the computer.")
F(["what is the startup slot", "how does the iigs pick a startup disk", "what is scan in the control panel", "how does the iigs scan the slots",
   "which slot does the iigs boot from", "how do i change the startup slot", "how do i boot from slot 5"],
  "With the startup slot set to Scan, the IIgs looks for a disk from slot 7 down. You can also pick one slot, the RAM disk or the ROM disk.")
F(["do all apple ii cards work in the iigs", "which cards do not work in the iigs", "why does my old card not work in the iigs", "do old ram cards work in the iigs",
   "are iie cards compatible with the iigs", "what cards have trouble in the iigs"],
  "Most Apple II I/O cards work. Cards that decode the whole address by themselves, like many old RAM cards, may not, since a slot only gets 16 address lines.")
F(["how many pins does the memory slot have", "what connector is the memory slot", "what is the 44 pin slot", "how big is the memory expansion slot",
   "what kind of slot is the memory slot", "memory slot pins"],
  "The memory expansion slot is a 44 pin card edge connector.")
F(["why are memory cards over 4 megabytes a problem", "does apple support 8 megabytes", "how much memory did apple design for",
   "can a card over 4 megabytes use dma", "what is the limit for dma memory", "why did apple say 4 megabytes"],
  "The slot has address lines for 8 megabytes, but Apple only planned for cards of up to 4. Memory past 4 megabytes can not be reached by DMA cards.")

# ---- power, battery, case ------------------------------------------------------------------
F(["what power supply does the iigs have", "tell me about the iigs power supply", "what kind of power supply is in the iigs", "how does the iigs power supply work",
   "is the iigs power supply a switching supply", "what is the power supply"],
  "The IIgs has a switching power supply. It gives plus 5, plus 12, minus 5 and minus 12 volts to the motherboard through a 6 pin connector.")
F(["what voltages does the power supply give", "how many amps is the iigs power supply", "how much current does the power supply give",
   "what are the power supply ratings", "how many amps at 5 volts", "what are the power supply outputs"],
  "The power supply gives up to 4 amps at plus 5 volts, 1 amp at plus 12 volts, and a quarter amp each at minus 5 and minus 12.")
F(["how much power does the iigs use", "how many watts does the iigs use", "should i turn the iigs off", "can i leave the iigs on",
   "does the iigs use a lot of power", "how much electricity does the iigs use"],
  "The IIgs uses less power than a 100 watt light bulb, so you do not need to turn it off between work sessions.")
F(["what mains voltage does the iigs use", "does the iigs work on 220 volts", "what voltage does the iigs need", "is the iigs 110 or 220 volts",
   "can i use a us iigs in europe", "what power supply do iigs have outside america"],
  "In North America the IIgs runs on 120 volts. Outside North America it shipped with a 220 volt power supply that clips in.")
F(["why is the power supply chirping", "why does my iigs power supply click", "what does a chirping power supply mean", "why will my iigs not turn on",
   "what protects the power supply", "what happens if there is a short"],
  "If the power supply finds a short or no load, it shuts off its voltages and chirps twice a second until you turn it off.")
F(["does the iigs have a fan", "is there a fan in the iigs", "does the iigs need a fan", "can i add a fan to the iigs", "is the iigs quiet",
   "where is the fan connector", "what is the system saver iigs"],
  "Few IIgs power supplies have a fan. The motherboard has a two pin 12 volt fan connector, and most users cool the computer with a System Saver IIgs.")
F(["what kind of battery is in a rom 01", "is the rom 01 battery soldered", "can i change the battery in a rom 01", "where is the battery in a rom 01",
   "what is the 3 6 volt battery", "is the battery soldered"],
  "A ROM 01 has a 3.6 volt lithium battery that is not made to be replaced.")
F(["what kind of battery is in a rom 3", "can i change the battery in a rom 3", "is the rom 3 battery in a socket", "where is the battery in a rom 3",
   "how do i replace a rom 3 battery", "is the rom 3 battery removable"],
  "In a ROM 3 the clock battery sits in a socket, so the user can take it out and replace it.")
F(["what does the battery do", "what is the battery for", "what happens when the battery dies", "why does the iigs forget its settings",
   "why does my iigs forget the time", "what does the battery keep"],
  "The battery keeps the clock running and keeps the Control Panel settings in the Battery RAM while the power is off.")
F(["what is different about the rom 3 motherboard", "how is the rom 3 board different", "what changed on the rom 3 board",
   "what is the difference between the rom 01 and rom 3 boards", "what did the new motherboard change", "what is the 1 megabyte logic board"],
  "The ROM 3 board has 1 megabyte of fast RAM, two ROM chips, a battery in a socket and a new ADB microcontroller. It draws less power.")
F(["can the control panel be locked", "how do i lock the control panel", "is there a jumper to lock the control panel", "can schools lock the control panel",
   "how do i stop people changing the settings", "what is the control panel jumper"],
  "The ROM 3 board has a place for a jumper that locks out the text Control Panel. It was mainly meant for schools.")

# ---- expansion hardware -------------------------------------------------------------------
F(["what is the apple iigs memory expansion card", "what is the apple memory card", "how much memory is on the apple memory card",
   "what memory card did apple make", "tell me about the apple memory expansion card", "how did the iigs get 512 kilobytes"],
  "The Apple IIgs Memory Expansion Card has 256 kilobytes on it, with empty sockets for more. From March 1988 Apple put one in each new IIgs.")
F(["what is the gs ram plus", "what is gs ram", "what is the gs ram", "who made the gs ram plus", "what memory cards did applied engineering make",
   "how much memory is on a gs ram plus"],
  "The GS RAM Plus is a memory card from Applied Engineering. It holds up to 6 megabytes, or 8 with a piggyback card.")
F(["what is the transwarp gs", "what is a transwarp gs", "what is transwarp", "tell me about the transwarp gs", "who made the transwarp gs",
   "how fast is a transwarp gs", "what is a twgs"],
  "The TransWarp GS is an accelerator card from Applied Engineering. It first ran at 7 MHz with an 8 kilobyte cache, and later at 8 MHz with 32 kilobytes.")
F(["what is the zipgs", "what is a zipgs", "what is the zip gs", "what is the zip gsx", "tell me about the zipgs", "who made the zipgs", "how fast is a zipgs"],
  "The ZipGS is an accelerator card from Zip Technologies. It runs a 65C816 at 7 to 15 MHz with a cache, for about 4 times the speed.")
F(["what is the ramfast", "what is a ramfast", "what is the ramfast scsi card", "what is the best scsi card", "who made the ramfast",
   "tell me about the ramfast", "which scsi card should i get"],
  "The RamFAST from Sequential Systems is the most liked SCSI card for the IIgs. Its drivers are in a ROM on the card, and it is fast in ProDOS.")
F(["what is the apple high speed scsi card", "what is the apple scsi card", "did apple make a scsi card", "tell me about the apple scsi card",
   "what is the high speed scsi card", "how many devices can the apple scsi card have"],
  "The Apple II High Speed SCSI Card is the SCSI card from Apple. It takes up to 7 devices, and its drivers are loaded from disk.")
F(["what is the cffa3000", "what is a cffa3000", "what is the cffa", "tell me about the cffa3000", "can the iigs use compact flash",
   "can the iigs use a usb stick", "how do i use disk images on a real iigs"],
  "The CFFA3000 is a modern card that acts as disk drives from disk images. The images are kept on a CompactFlash card or a USB stick.")
F(["what is the floppy emu", "what is a floppy emu", "tell me about the floppy emu", "can the iigs use an sd card", "what is a disk emulator",
   "who makes the floppy emu", "what is big mess o wires"],
  "The Floppy Emu from Big Mess o' Wires plugs into the disk port. It uses an SD card to act as a floppy drive or a SmartPort hard disk.")
F(["what is the uthernet", "what is the uthernet ii", "what is an uthernet", "can the iigs use ethernet", "is there an ethernet card for the iigs",
   "how do i get the iigs on the internet", "what network card works in the iigs"],
  "The Uthernet II is an Ethernet card for the Apple IIe and IIgs from a2RetroSystems. It is built on the Wiznet W5100 chip.")

# ---- Control Panel, Battery RAM, self test ---------------------------------------------------
F(["what is battery ram", "what is the battery ram", "what is parameter ram", "what is bram", "how big is the battery ram",
   "how many bytes is the battery ram", "where are the settings kept"],
  "The Battery RAM is 256 bytes of memory in the clock chip, kept alive by the battery. It holds the Control Panel settings.")
F(["what happens if the battery ram is bad", "what if the battery ram is wrong", "how does the iigs check the battery ram", "what is the battery ram checksum",
   "why did my settings go back to standard", "what happens at power up with a dead battery"],
  "At power up the Battery RAM is checked with a checksum. If it fails, the IIgs uses the standard United States settings.")
F(["what is in the control panel", "what menus does the control panel have", "what settings does the control panel have", "what are the control panel options",
   "what can i set in the control panel", "list the control panel menus"],
  "The Control Panel has menus for Display, Sound, System Speed, Clock, Options, Slots, Printer Port, Modem Port and RAM Disk.")
F(["how do i restore the standard settings", "how do i reset the control panel", "how do i get the default settings back", "how do i fix unreadable screen colors",
   "how do i reset the battery ram", "how do i undo my control panel changes"],
  "Press Option, Control and Reset together, then press 2. That puts back the standard Control Panel settings.")
F(["what does the display menu do", "what is in the display menu", "how do i change the screen colors", "how do i change to 40 columns",
   "how do i pick color or monochrome", "where do i set the text color"],
  "The Display menu sets color or monochrome, 40 or 80 columns, and the colors of the text, the background and the border.")
F(["what does the sound menu do", "how do i change the volume", "how do i make the iigs quieter", "how do i change the beep", "where is the volume setting",
   "how do i turn the sound down"],
  "The Sound menu of the Control Panel sets the volume and the pitch of the beep.")
F(["what does the options menu do", "what is in the options menu", "what are the advanced features", "what is high speed mouse",
   "what is the dual speed keys option", "what is shift caps lowercase"],
  "The Options menu sets the keyboard layout, the display language, key repeat, and extras like dual speed keys and high speed mouse.")
F(["what is the system speed setting", "what does the system speed menu do", "what is normal and fast in the control panel",
   "when should i use normal speed", "why would i slow the iigs down", "which speed is standard"],
  "System Speed can be Fast, the standard setting, or Normal, which is 1 MHz. Use Normal only when Fast upsets the timing of an old program.")
F(["what is the self test", "how do i run the self test", "how do i start the self test", "how do i test my iigs", "does the iigs have a self test",
   "what is the diagnostic self test", "how do i run the diagnostics"],
  "To run the self test, hold Open Apple and Option and press Control and Reset. Or hold Open Apple and Option while you turn the power on.")
F(["what does system good mean", "what happens when the self test passes", "what is system good", "how do i know the self test passed",
   "what does the self test show", "why does the iigs beep after the self test"],
  "During the self test the test number is shown at the bottom of the screen. When all tests pass you hear a beep and see System Good.")
F(["what does system bad mean", "what is system bad", "what is a system bad code", "what happens when the self test fails",
   "what is a self test error code", "how do i read a system bad number"],
  "If a test fails the screen shows System Bad and a code of eight hex digits. The first two digits are the number of the test that failed.")
F(["what are the self test numbers", "what tests does the self test run", "list the self test tests", "what does each self test number mean",
   "what is self test 01", "what do the first tests check"],
  "Self tests 01 to 06 are the ROM, the RAM, the soft switches, the RAM addresses, the FPI speed and the serial chip.")
F(["what is self test 07", "what is self test 08", "what is self test 09", "what is self test 0a", "what is self test 0b", "what is self test 0c",
   "what do the last self tests check"],
  "Self tests 07 to 0C are the clock, the Battery RAM, the ADB, the Shadow register, the interrupts and the sound.")
F(["what is system bad 05", "what is self test 05", "why does my accelerator fail the self test", "what is the speed test",
   "does a zipgs fail the self test", "what does stuck fast mean"],
  "Test 05 is the speed test of the FPI. A IIgs with a ZipGS or TransWarp GS can fail it, and that does not mean anything is broken.")
