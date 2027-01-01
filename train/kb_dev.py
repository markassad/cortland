"""
kb_dev.py - what Cortland knows about writing software for the Apple IIgs.

Each entry:  ways of asking (patterns, see corpus.py)  ->  one answer.
The answers keep to what the sources say.  Where an answer says "I", it is a
fact about this project's own program (src/cortland.s and src/boot.s).

Sources, read January 2027:
  https://en.wikipedia.org/wiki/WDC_65C816
  http://www.6502.org/tutorials/65c816opcodes.html
  https://www2.goldstarsoftware.com/applesite/Documentation/TechnicalIntroductionToTheAppleIIgs.PDF
      (Apple's "Technical Introduction to the Apple IIGS": modes, Toolbox, monitor,
       mini assembler, ProDOS 8 and 16, System Loader, APW, SmartPort, New Video register)
  https://www.kansasfest.org/wp-content/uploads/2009-sheppy-toolbox.pdf
      (Eric Shepherd, "Introduction to the Apple IIGS Toolbox", KansasFest 2009)
  https://www.kansasfest.org/wp-content/uploads/1991-lyons-toolbox.pdf
      (Dave Lyons, "Exploring the Toolbox Interactively with GSBug and Nifty List")
  https://a2infinitum.github.io/appleiigs-toolbox          (tool set and call numbers)
  https://raw.githubusercontent.com/fadden/6502bench/master/SourceGen/RuntimeData/Apple/IIgs-Toolbox.cs
  https://raw.githubusercontent.com/fadden/6502bench/master/SourceGen/RuntimeData/Apple/GSOS.cs
  https://apple2.gs/technotes/  and the IIgs notes 12, 71, 87, 90 and GS/OS note 5 there
  https://discmaster.textfiles.com/ ... /Essentials/Utilities/GSBug/Read.Me   (Apple's GSBug notes)
  https://en.wikipedia.org/wiki/Apple_GS/OS
  https://en.wikipedia.org/wiki/Apple_IIGS
  https://en.wikipedia.org/wiki/ProDOS
  https://prodos8.com/docs/techref/calls-to-the-mli/
  https://prodos8.com/docs/techref/writing-a-prodos-system-program/
  https://www.kreativekorp.com/miscpages/a2info/filetypes.shtml
  https://en.wikipedia.org/wiki/The_Byte_Works
  https://en.wikipedia.org/wiki/Merlin_(assembler)
  https://en.wikipedia.org/wiki/GNO/ME
  https://en.wikipedia.org/wiki/HyperCard
  https://en.wikipedia.org/wiki/MAME
  https://www.apple2history.org/history/ah17/               (languages chapter)
  https://www.callapple.org/programming/programming-on-the-apple-iigs/
  https://www.callapple.org/emulation/crossrunner-1-0-released-a-big-advancement-in-apple-iigs-emulation/
  https://mirror.cyberbits.eu/textfiles.com/apple/ADC/adv.900327   (Micol Advanced BASIC conference)
  https://juiced.gs/store/opus-ii-software/
  https://www.brutaldeluxe.fr/products/crossdevtools/merlin/
  https://www.brutaldeluxe.fr/products/crossdevtools/cadius/
  https://cc65.github.io/doc/ca65.html
  https://goldengate.gitlab.io/manual
  https://a2ciderpress.com/  and  https://ciderpress.sourceforge.net/features.htm
  https://applesaucefdc.com/woz/
  https://kegs.sourceforge.net/
  https://apple2.gs/plus/
  https://www.bigmessowires.com/floppy-emu/
  https://adtpro.com/
  web search result pages for Sweet16 (sheppyware.net, a2central.com), the CFFA3000
      (manuals.online, robohara.com) and disk image formats (AppleWin and CiderPress help)
"""
FACTS = []


def F(pats, answer):
    FACTS.append((pats, answer))


# ---- the 65816: modes and flags --------------------------------------------
F(["what does xce do", "what is xce", "xce instruction", "how do i switch to native mode", "how do i leave emulation mode", "how do i enter native mode",
   "how do you switch to native mode", "how do i get into native mode"],
  "XCE swaps the carry and emulation flags. CLC then XCE puts the 65816 in native mode.")
F(["how do i switch to emulation mode", "how do i go back to emulation mode", "how do i leave native mode", "how do i enter emulation mode",
   "how do you switch to emulation mode", "how do i get into emulation mode"],
  "SEC then XCE puts the 65816 back in emulation mode.")
F(["what is native mode", "what is 65816 native mode", "what does native mode do", "tell me about native mode", "what is native mode for",
   "why use native mode"],
  "In native mode the 65816 has all its new features, like 16 bit registers and a stack anywhere in bank $00.")
F(["what is emulation mode", "what is 6502 emulation mode", "what does emulation mode do", "tell me about emulation mode", "what is emulation mode for",
   "how does the 65816 act like a 6502"],
  "In emulation mode the 65816 acts like a 6502. The registers are 8 bits wide and the stack is 256 bytes long, at $0100.")
F(["what mode does the 65816 start in", "what mode is the cpu in at reset", "which mode does the 65816 start in", "does the 65816 start in native mode",
   "what mode does the iigs start in", "what mode is the cpu in at power on"],
  "The 65816 starts in emulation mode at reset.")
F(["what is the e flag", "what is the emulation flag", "what does the e flag do", "where is the e flag", "what is the emulation bit", "e flag"],
  "The e flag picks emulation mode or native mode. It is hidden, so XCE swaps it with the carry flag.")
F(["what is the m flag", "what does the m flag do", "what is the memory select flag", "m flag", "what sets the accumulator size",
   "what sets the size of the accumulator"],
  "The m flag sets the width of the accumulator and of memory. 0 is 16 bit and 1 is 8 bit.")
F(["what is the x flag", "what does the x flag do", "what is the index select flag", "x flag", "what sets the index register size",
   "what sets the size of the index registers"],
  "The x flag sets the width of the X and Y index registers. 0 is 16 bit and 1 is 8 bit.")
F(["what does {rep|the rep instruction} do", "what is the rep instruction", "rep instruction", "what does rep 30 do", "what is rep 30",
   "how do i make all registers 16 bit", "how do i get 16 bit registers"],
  "REP clears the flag bits that are 1 in its operand. REP #$30 makes the accumulator and index registers 16 bits wide.")
F(["what does {sep|the sep instruction} do", "what is the sep instruction", "sep instruction", "what does sep 20 do", "what is sep 20",
   "how do i make the accumulator 8 bit", "how do i get an 8 bit accumulator"],
  "SEP sets the flag bits that are 1 in its operand. SEP #$20 makes the accumulator 8 bits wide.")
# ---- the 65816: registers and memory ---------------------------------------
F(["what registers does the 65816 have", "what are the registers of the 65816", "65816 registers", "list the 65816 registers",
   "how many registers does the 65816 have", "what registers does the iigs cpu have"],
  "The 65816 has the accumulator, X, Y, the stack pointer, the direct page register, the data bank and program bank registers, and the flags.")
F(["what is the direct page", "what is the direct page register", "what does the direct page register do", "what is the d register",
   "direct page register", "what is direct page addressing", "what replaced the zero page"],
  "The direct page register D is 16 bits wide. It moves the direct page, the zero page of the 6502, anywhere in bank $00.")
F(["how do i set the direct page", "how do i move the direct page", "how do i change the direct page register", "how do i set the d register",
   "how do i load the direct page register"],
  "Load the address into the 16 bit accumulator and use TCD. I keep my own direct page at $0E00.")
F(["what is the data bank register", "what does the data bank register do", "what is the dbr", "data bank register", "what is the b register for data",
   "what is the data bank"],
  "The data bank register is 8 bits wide. It gives the top 8 bits of the address when a program reads or writes data.")
F(["what is the program bank register", "what does the program bank register do", "what is the pbr", "program bank register", "what is the k register",
   "what is the program bank"],
  "The program bank register K is 8 bits wide. It holds the bank of the code that is running.")
F(["what is a bank on the 65816", "what is a memory bank", "what are banks of memory", "how big is a bank of memory", "how many bytes are in a bank",
   "how is 65816 memory laid out"],
  "The 65816 has 24 bit addresses, so it can reach 16 megabytes. Memory is split into banks of 64 kilobytes.")
F(["what is long addressing", "what is a long address", "what is absolute long addressing", "how do i reach another bank",
   "how do i read memory in another bank", "long addressing"],
  "Long addressing puts a 24 bit address in the instruction, so it can reach any bank.")
F(["what is stack relative addressing", "what is stack relative", "stack relative addressing", "how do i read parameters on the stack",
   "what is the stack relative mode"],
  "Stack relative addressing finds data at an offset from the stack pointer. It helps to write code that is recursive or can be moved.")
F(["who designed the 65816", "who is bill mensch", "when was the 65816 designed", "when did the 65816 come out", "when was the 65816 released",
   "who invented the 65816"],
  "Bill Mensch designed the 65816 at the Western Design Center. The design was finished in 1984 and the chip was released in 1985.")
# ---- the 65816: new instructions --------------------------------------------
F(["what do mvn and mvp do", "what does mvn do", "what does mvp do", "what is mvn", "what is mvp", "mvn instruction", "what is a block move",
   "how do i copy memory", "how do i move a block of memory"],
  "MVN and MVP copy a block of memory. X holds the source address, Y the destination and the accumulator the number of bytes minus one.")
F(["what is the difference between mvn and mvp", "when do i use mvp", "when do i use mvn", "which block move should i use", "mvn or mvp"],
  "MVN copies from the lowest address up. MVP copies from the highest address down.")
F(["what does pea do", "what is pea", "pea instruction", "what is the pea instruction", "how do i push a constant", "how do i push a number on the stack"],
  "PEA pushes a 16 bit constant on the stack. It is often used to push the parameters of a tool call.")
F(["what does pei do", "what is pei", "pei instruction", "what is the pei instruction", "how do i push a direct page value"],
  "PEI pushes a 16 bit value from the direct page on the stack.")
F(["what does per do", "what is the per instruction", "per instruction", "what does the per instruction do", "how do i push a relative address"],
  "PER pushes a 16 bit address on the stack, worked out relative to the program counter.")
F(["what does brl do", "what is brl", "brl instruction", "what is the brl instruction", "what is a long branch", "how do i branch further than 127 bytes"],
  "BRL is a branch with a 16 bit offset, so it can reach anywhere in the current bank.")
F(["what does bra do", "what is the bra instruction", "bra instruction", "what does the bra instruction do", "what is branch always"],
  "BRA is a branch that is always taken.")
F(["what does jsl do", "what is jsl", "jsl instruction", "what does rtl do", "what is rtl", "rtl instruction", "how do i call a subroutine in another bank",
   "what is a long subroutine call"],
  "JSL calls a subroutine in any bank. It pushes the program bank and the return address, and RTL returns from it.")
F(["what does jml do", "what is jml", "jml instruction", "what is the jml instruction", "what is a long jump", "how do i jump to another bank"],
  "JML is a long jump. It jumps to a 24 bit address in any bank.")
F(["what does phb do", "what does plb do", "what is phb", "what is plb", "phb instruction", "plb instruction", "how do i save the data bank register",
   "how do i set the data bank register"],
  "PHB pushes the data bank register on the stack and PLB pulls it.")
F(["what does phd do", "what does pld do", "what is phd", "what is pld", "phd instruction", "pld instruction", "how do i save the direct page register"],
  "PHD pushes the direct page register on the stack and PLD pulls it.")
F(["what does phk do", "what is phk", "phk instruction", "what is the phk instruction", "how do i push the program bank"],
  "PHK pushes the program bank register on the stack.")
F(["what does tcd do", "what does tdc do", "what is tcd", "what is tdc", "tcd instruction", "tdc instruction"],
  "TCD copies the 16 bit accumulator to the direct page register. TDC copies the direct page register to the accumulator.")
F(["what does tcs do", "what does tsc do", "what is tcs", "what is tsc", "tcs instruction", "tsc instruction", "how do i set the stack pointer"],
  "TCS copies the 16 bit accumulator to the stack pointer. TSC copies the stack pointer to the accumulator.")
F(["what does xba do", "what is xba", "xba instruction", "what is the xba instruction", "how do i swap the bytes of the accumulator",
   "how do i get the high byte of the accumulator"],
  "XBA swaps the high and low bytes of the accumulator.")
F(["what does stz do", "what is stz", "stz instruction", "what is the stz instruction", "how do i store zero"],
  "STZ stores zero in memory. It changes no registers and no flags.")
F(["what do trb and tsb do", "what does trb do", "what does tsb do", "what is trb", "what is tsb", "trb instruction", "tsb instruction"],
  "TSB sets the bits in memory that are 1 in the accumulator, and TRB clears them.")
F(["what does cop do", "what is the cop instruction", "cop instruction", "what does the cop instruction do", "what is the coprocessor instruction"],
  "COP is a software interrupt with its own vector. It was meant for a coprocessor.")
F(["what does wdm do", "what is wdm", "wdm instruction", "what is the wdm instruction", "what does wdm stand for", "why is it called wdm"],
  "WDM is reserved for future use and acts as a 2 byte NOP. Its name is the initials of Bill Mensch, who designed the 65816.")
F(["what does stp do", "what is stp", "stp instruction", "what is the stp instruction", "how do i stop the cpu"],
  "STP stops the clock of the processor until a reset.")
F(["what does wai do", "what is wai", "wai instruction", "what is the wai instruction", "how do i wait for an interrupt"],
  "WAI puts the processor to sleep until an interrupt comes.")
F(["what does brk do", "what is brk", "brk instruction", "what is the brk instruction", "what is a software interrupt", "where is the brk vector"],
  "BRK is a software interrupt. In native mode its vector is at $FFE6 in bank $00.")

# ---- the 65816: interrupts ----------------------------------------------------
F(["what are the native mode interrupt vectors", "where are the native mode vectors", "where is the irq vector in native mode",
   "where is the nmi vector in native mode", "what are the 65816 interrupt vectors", "native mode vectors"],
  "In native mode the vectors are COP at $FFE4, BRK at $FFE6, ABORT at $FFE8, NMI at $FFEA and IRQ at $FFEE.")
F(["what are the emulation mode interrupt vectors", "where are the emulation mode vectors", "where is the irq vector in emulation mode",
   "where is the reset vector", "where is the nmi vector in emulation mode", "emulation mode vectors"],
  "In emulation mode the vectors are NMI at $FFFA, RESET at $FFFC, and IRQ or BRK at $FFFE.")
# ---- tools on the IIgs itself: APW and ORCA -----------------------------------
F(["what is in apw", "what does apw include", "what comes with apw", "what are the parts of apw", "what programs are in apw", "what tools does apw have"],
  "APW has a shell, an editor, an assembler, a linker, a debugger and utilities. Its high level language is C.")
F(["who wrote apw", "who made apw", "when was apw released", "when did apw come out", "where did apw come from", "how was apw made"],
  "Apple hired The Byte Works to make APW from ORCA/M. It was released for the IIgs in September 1986.")
F(["who wrote orca m", "when was orca m made", "when was orca m written", "who is phil montoya", "when did orca m come out", "how old is orca m"],
  "Mike Westerfield created ORCA/M in 1979, with Phil Montoya. It was the first product of The Byte Works.")
F(["what are the orca languages", "what orca languages are there", "list the orca languages", "which languages does orca have",
   "how many orca languages are there", "what compilers did the byte works make"],
  "The ORCA languages are ORCA/M, ORCA/C, ORCA/Pascal, ORCA/Modula 2 and ORCA/Integer BASIC.")
F(["what is orca c", "tell me about orca c", "who made orca c", "is orca c ansi c", "what c compiler should i use", "what is the best c compiler for the iigs"],
  "ORCA/C is an ANSI C compiler for the IIgs from The Byte Works. Its source is now free on GitHub.")
F(["what is orca pascal", "tell me about orca pascal", "who made orca pascal", "is there pascal for the iigs", "can you program the iigs in pascal",
   "is there a pascal compiler for the iigs"],
  "ORCA/Pascal is a Pascal compiler for the IIgs from The Byte Works. It follows the ISO Pascal standard, with some extensions.")
F(["what is opus ii", "what is opus 2", "where can i buy orca", "where do i get orca c", "where can i get orca m", "can i still buy orca",
   "where can i get the orca languages"],
  "Opus II is a collection of every Apple II program from The Byte Works, with all the ORCA languages. Juiced.GS sells it.")
F(["what is gsoft basic", "what is gsoft", "tell me about gsoft basic", "who made gsoft basic", "when did gsoft basic come out"],
  "GSoft BASIC is a BASIC from The Byte Works, released in the mid 1990s.")
F(["do orca and apw have tool macros", "how do i make tool calls in orca m", "are there macros for tool calls", "what are the tool macros",
   "how do i call a tool by name in assembly"],
  "APW and ORCA/M come with a macro for each tool call, so you write the call by its name.")
F(["how do i make a tool call in c", "how do i call the toolbox from c", "how do i use the toolbox in orca c", "what does a tool call look like in c",
   "can orca c call the toolbox"],
  "In ORCA/C a tool call is written like a C function call, for example TaskMaster or NewWindow2.")
# ---- tools on the IIgs itself: Merlin and others ------------------------------
F(["what is the merlin assembler", "what is merlin for the apple ii", "who wrote merlin", "who made the merlin assembler", "who is glen bredon",
   "tell me about the merlin assembler", "who sold merlin"],
  "Merlin is a macro assembler by Glen Bredon. It was sold by Southwestern Data Systems, later called Roger Wagner Publishing.")
F(["what is merlin 16", "what is merlin 16 plus", "tell me about merlin 16", "is there merlin for the iigs", "what is the iigs version of merlin",
   "what is merlin 816"],
  "Merlin 16 is the 16 bit version of Merlin for the IIgs. In its later days it was sold as Merlin 16 Plus.")
F(["what is tml pascal", "tell me about tml pascal", "who made tml pascal", "when did tml pascal come out", "what is tml systems"],
  "TML Pascal is a Pascal compiler for the IIgs from TML Systems, first released in 1987. It later became Complete Pascal.")
F(["what is micol advanced basic", "what is micol basic", "tell me about micol advanced basic", "who made micol advanced basic", "what is micol",
   "is there a basic compiler for the iigs"],
  "Micol Advanced BASIC is a BASIC compiler from Micol Systems. The IIgs version makes GS/OS programs and has commands for windows, menus and the mouse.")
F(["what is hypertalk", "what language does hypercard use", "what is the hypercard language", "tell me about hypertalk", "how do i script hypercard",
   "what is the scripting language of hypercard"],
  "HyperTalk is the scripting language of HyperCard. Its syntax looks like plain English.")
F(["what languages can i use on the iigs", "what programming languages does the iigs have", "what languages are there for the iigs",
   "which language should i use on the iigs", "what can i program the iigs in", "what languages run on the iigs"],
  "You can use 65816 assembly, C with ORCA/C, Pascal with ORCA/Pascal or TML Pascal, or BASIC with Applesoft, Micol or GSoft.")
# ---- the monitor and debuggers -------------------------------------------------
F(["how do i get into the monitor", "how do i enter the monitor", "how do i start the monitor", "what is call 151", "what does call 151 do",
   "how do i get to the monitor from basic", "what is the monitor prompt"],
  "From Applesoft, type CALL with the number minus 151. The monitor prompt is an asterisk.")
F(["how do i leave the monitor", "how do i exit the monitor", "how do i get out of the monitor", "how do i get back to basic from the monitor",
   "how do i quit the monitor"],
  "Press Control C or Control Reset to go from the monitor back to Applesoft.")
F(["what can the monitor do", "what can the iigs monitor do", "what are the monitor commands", "what is new in the iigs monitor",
   "what is the machine language monitor for", "iigs monitor commands"],
  "The IIgs monitor can show and change memory, list code, search and fill memory, and make tool calls. It knows 24 bit addresses.")
F(["what is the mini assembler", "what is the miniassembler", "tell me about the mini assembler", "does the iigs have a built in assembler",
   "is there an assembler in the rom", "what is the mini assembler prompt"],
  "The mini assembler is part of the monitor. You type 65816 instructions one line at a time, and its prompt is an exclamation point.")
F(["how do i disassemble code", "what is the disassembler", "does the iigs have a disassembler", "how do i list machine code",
   "what does the monitor list command do", "how do i disassemble memory"],
  "The List command of the monitor is the disassembler. It turns the bytes in memory back into instruction names, one screen at a time.")
F(["what is gsbug", "what is gs bug", "tell me about gsbug", "who made gsbug", "is there a debugger for the iigs", "what debugger does the iigs have",
   "how do i get into gsbug"],
  "GSBug is the IIgs debugger from Apple. It loads as an init at boot, and Apple Option Control Escape enters it.")
F(["what can gsbug do", "how do i step through code", "how do i set a breakpoint", "can gsbug break on a tool call", "how do i debug a iigs program",
   "how do i trace a program"],
  "GSBug can step through code one instruction or one tool call at a time, and break when a chosen tool call or GS/OS call is made.")
F(["what is nifty list", "tell me about nifty list", "who made nifty list", "who wrote nifty list", "what does nifty list do"],
  "Nifty List is a classic desk accessory by Dave Lyons. It lists the tool sets and their calls, and lets you make tool calls by hand.")

# ---- cross development: Merlin 32 ---------------------------------------------
F(["what is merlin 32", "what is merlin32", "tell me about merlin 32", "what does merlin 32 run on", "what is the brutal deluxe assembler",
   "is there a cross assembler for the iigs"],
  "Merlin 32 is a cross assembler from Brutal Deluxe for the 6502, 65C02 and 65816. It runs on Windows, Linux and Mac OS X.")
F(["who wrote merlin 32", "who made merlin 32", "who is brutal deluxe", "what is brutal deluxe", "who is antoine vignau", "who is olivier zardini"],
  "Antoine Vignau and Olivier Zardini of Brutal Deluxe wrote Merlin 32.")
F(["what files does merlin 32 make", "what does merlin 32 output", "can merlin 32 make omf files", "can merlin 32 make a gs os application",
   "can merlin 32 make relocatable code"],
  "Merlin 32 makes fixed address binary files, or relocatable OMF files for ProDOS 16 and GS/OS.")
F(["what does the mx directive do", "what is mx in merlin", "what is the mx directive", "mx directive", "what does mx 00 mean", "what does mx 11 mean",
   "how do i tell merlin the register size"],
  "MX tells Merlin how wide the registers are, and changes no code. MX %00 is 16 bit and MX %11 is 8 bit.")
F(["what does the org directive do", "what is org in merlin", "what is the org directive", "org directive", "how do i set the start address",
   "what is the default org in merlin 32"],
  "ORG sets the address the code is assembled for. With no ORG, Merlin 32 uses $8000.")
F(["what do typ and dsk do in merlin", "what is the dsk directive", "what is the typ directive", "how do i name the output file in merlin",
   "how do i set the file type in merlin", "typ directive"],
  "In Merlin 32, DSK names the output file and TYP sets its file type. Types $B2 to $BD make an OMF file.")
F(["what assembler should i use", "which assembler should i use", "which assembler is best", "what is the best assembler for the iigs",
   "what assembler do you recommend", "what assembler were you made with"],
  "I was assembled with Merlin 32 from Brutal Deluxe. On the IIgs itself you can use ORCA/M or Merlin 16 Plus.")

# ---- cross development: ca65, Golden Gate, disk tools -------------------------
F(["what is ca65", "what is cc65", "tell me about ca65", "can ca65 do 65816", "does cc65 support the 65816", "who wrote ca65"],
  "ca65 is the macro assembler of the cc65 suite, by Ullrich von Bassewitz. It supports the 6502, 65C02 and 65816.")
F(["what is golden gate", "what is goldengate", "tell me about golden gate", "who made golden gate", "who is kelvin sherlock",
   "can i run orca on a modern computer", "how do i run orca on a mac"],
  "Golden Gate by Kelvin Sherlock runs the ORCA shell programs on a modern computer, as if they were native command line tools.")
F(["what is cadius", "tell me about cadius", "who made cadius", "what does cadius do", "how do i make a prodos disk image",
   "how do i put a file on a disk image"],
  "Cadius is a command line tool from Brutal Deluxe. It makes ProDOS disk images and adds or extracts files.")
F(["what is ciderpress", "tell me about ciderpress", "who made ciderpress", "who is andy mcfadden", "is ciderpress free", "what does ciderpress do"],
  "CiderPress is a Windows program by Andy McFadden for Apple II disk images and ShrinkIt archives. It has been free since 2007.")
# ---- cross development: disk images --------------------------------------------
F(["what is a 2mg file", "what is a 2mg disk image", "what is 2mg", "what is a 2img file", "what is the 2mg format", "what is a universal disk image"],
  "A 2mg file is a universal disk image. It wraps the disk data with a header.")
F(["what is a po file", "what is a po disk image", "what is the po format", "what is prodos order", "what does po stand for"],
  "A po file is a plain disk image with no header. Its blocks are in ProDOS order.")
F(["what is a dsk file", "what is a dsk disk image", "what is the dsk format", "what is dos order", "what is a do file"],
  "A dsk file is a plain disk image, most often with the sectors in DOS 3.3 order.")
F(["what is a woz file", "what is a woz disk image", "what is the woz format", "what is applesauce", "what disk image keeps copy protection"],
  "A woz file is a disk image from the Applesauce project. It can hold every detail of a disk, so even copy protected software works.")
F(["what disk image formats are there", "what disk image should i use", "what are the apple ii disk image formats", "which disk image format is best",
   "what image format should i use for the iigs", "what format is a iigs disk image"],
  "The common disk image formats are dsk, po, 2mg, hdv and woz. For an 800 kilobyte IIgs disk use po or 2mg.")

# ---- cross development: emulators ----------------------------------------------
F(["what iigs emulators are there", "what emulators run iigs software", "which emulator should i use", "is there an emulator for the iigs",
   "what is the best iigs emulator", "can i emulate the iigs", "what emulators are there"],
  "MAME, KEGS, GSplus, GSport, Crossrunner and Sweet16 all emulate the Apple IIgs.")
F(["what is kegs", "tell me about kegs", "who made kegs", "what does kegs stand for", "what does kegs run on"],
  "KEGS is Kent's Emulated GS, a IIgs emulator for Mac OS X, Linux and Windows. It needs a ROM image.")
F(["what is gsplus", "tell me about gsplus", "who made gsplus", "what is gs plus the emulator", "does gsplus have a debugger"],
  "GSplus is a free IIgs emulator based on KEGS and SDL. It has a built in 65816 debugger.")
F(["what is crossrunner", "tell me about crossrunner", "when did crossrunner come out", "what is the crossrunner emulator",
   "which emulator has a source level debugger"],
  "Crossrunner is a IIgs emulator for Windows, released in 2023. It has a source level debugger and can compile ORCA/C and ORCA/Pascal code.")
F(["what is sweet16", "what is sweet 16", "tell me about sweet16", "who made sweet16", "is there a iigs emulator for the mac", "what is bernie ii the rescue"],
  "Sweet16 is a IIgs emulator for Mac OS X by Eric Shepherd. It is based on Bernie II The Rescue.")
F(["what is mame", "can mame emulate the iigs", "does mame run iigs software", "tell me about mame", "who made mame", "does mame need a rom"],
  "MAME is a free emulator begun by Nicola Salmoria. It emulates arcade games and old computers like the IIgs, and needs their ROM files.")
F(["how do i test my program", "how do i try my program", "how do i run my program in an emulator", "how do i test iigs software",
   "how do i test without a real iigs"],
  "Assemble it, put it on a disk image, and boot that image in an emulator such as MAME or KEGS.")

# ---- cross development: real hardware ------------------------------------------
F(["how do i get software onto a real iigs", "how do i move files to a real iigs", "how do i get a disk image onto a iigs",
   "how do i run my program on a real iigs", "how do i transfer software to the iigs", "how do i copy a program to my iigs"],
  "Use a Floppy Emu or a CFFA3000 with disk images, or send the disks over a serial cable with ADTPro.")
F(["what is a floppy emu", "what is the floppy emu", "tell me about the floppy emu", "who makes the floppy emu", "what is bmow",
   "what is a disk emulator"],
  "Floppy Emu from BMOW plugs into the disk port and acts as a floppy drive or a hard drive. It reads disk images from an SD card.")
F(["what is the cffa3000", "what is a cffa3000", "tell me about the cffa3000", "what is a cffa card", "what does the cffa3000 do"],
  "The CFFA3000 is a card for a slot. It reads disk images from a CompactFlash card or a USB drive.")
F(["what is adtpro", "what is adt pro", "tell me about adtpro", "what does adtpro stand for", "who made adtpro", "what does adtpro do"],
  "ADTPro is Apple Disk Transfer ProDOS, by David Schmidt. It sends disks and disk images between an Apple II and a modern computer.")
# ---- the Toolbox ----------------------------------------------------------------
F(["what is the toolbox", "what is the iigs toolbox", "what is the apple iigs toolbox", "tell me about the toolbox", "what does the toolbox do",
   "what is the toolbox for"],
  "The Toolbox is a set of routines that programs can call, built into the system. It supports the desktop and the new hardware.")
F(["what is a tool set", "what are tool sets", "what is a toolset", "how is the toolbox organized", "what is a tool call", "what are the tool sets"],
  "The Toolbox is split into tool sets. Each tool set has the routines for one area, like windows, menus or sound.")
F(["how do i make a tool call", "how do i call the toolbox", "how is a tool call made", "how do you make a tool call", "how do i call a tool",
   "how do toolbox calls work", "how do i make a toolbox call in assembly"],
  "Push space for the result, push the parameters, load X with the tool number and JSL to $E10000. Then pull the result.")
F(["what is a tool number", "how are tool calls numbered", "what goes in x for a tool call", "what is the function number of a tool call",
   "what does 0902 mean", "how do tool numbers work"],
  "The low byte of the tool number is the tool set and the high byte is the function. $0902 is NewHandle, function 9 of tool set 2.")
F(["what is e10000", "what is at e10000", "what is the tool dispatcher", "what is jsl e10000", "where is the tool dispatcher",
   "what does jsl e10000 do"],
  "$E10000 is the entry point of the tool dispatcher. A tool call is a JSL to it with the tool number in X.")
F(["can i make tool calls in emulation mode", "can 8 bit programs call the toolbox", "do tool calls need native mode",
   "can a prodos 8 program use the toolbox", "can i call the toolbox from emulation mode"],
  "The tool sets run in native mode. A program in emulation mode must switch to native mode for a tool call, then switch back.")
F(["what is the tool locator", "what does the tool locator do", "tell me about the tool locator", "what is tool set 1", "what is tlstartup"],
  "The Tool Locator is tool set 1. It dispatches the tool calls, and it must be started before any other tool set.")
F(["what is the memory manager", "what does the memory manager do", "tell me about the memory manager", "what is tool set 2",
   "how does the iigs manage memory", "who hands out memory on the iigs"],
  "The Memory Manager is tool set 2. It hands out memory, so that programs and desk accessories do not clobber each other.")
F(["what is a handle in the memory manager", "what is a memory handle", "what is newhandle", "what does newhandle do", "how do i allocate memory",
   "how do i get more memory"],
  "NewHandle asks the Memory Manager for a block of memory and returns a handle. You dereference the handle to get the address of the block.")
F(["what is the miscellaneous tool set", "what are the miscellaneous tools", "what does the miscellaneous tool set do", "what is tool set 3",
   "what are misc tools"],
  "The Miscellaneous Tool Set is tool set 3. It has calls for the clock, the battery RAM, interrupts and the mouse.")
F(["what is quickdraw ii", "what is quickdraw", "what does quickdraw ii do", "tell me about quickdraw ii", "what is tool set 4",
   "what draws the graphics on the iigs"],
  "QuickDraw II is tool set 4. It draws lines, rectangles, ovals, polygons, regions, pictures and text on the Super High Resolution screen.")
F(["what is the event manager", "what does the event manager do", "tell me about the event manager", "what is tool set 6", "what is an event"],
  "The Event Manager is tool set 6. It reports key presses, mouse clicks and other events to the main loop of a program.")
F(["what is the window manager", "what does the window manager do", "tell me about the window manager", "what is tool set 14",
   "how do i open a window", "how do i make a window"],
  "The Window Manager is tool set 14. A program calls it to create, move, size and close windows.")
F(["what is taskmaster", "what does taskmaster do", "tell me about taskmaster", "what is the taskmaster call", "what is a taskmaster loop"],
  "TaskMaster is a Window Manager call. It gets the next event and handles many of them itself, like clicks in menus and windows.")
F(["what is the menu manager", "what does the menu manager do", "tell me about the menu manager", "what is tool set 15", "how do i make a menu",
   "how do i make a menu bar"],
  "The Menu Manager is tool set 15. A program calls it to set up the menu bar and to find out which command was picked.")
F(["what is the control manager", "what does the control manager do", "tell me about the control manager", "what is tool set 16",
   "how do i make a button", "what is a control"],
  "The Control Manager is tool set 16. It handles controls such as buttons, check boxes and scroll bars.")
F(["what is the sound tool set", "what does the sound tool set do", "what is the sound manager", "what is tool set 8", "how do i play a sound",
   "how do i make sound in a program"],
  "The Sound Tool Set is tool set 8. It starts and stops the oscillators of the sound chip and moves sound data to and from the sound RAM.")
F(["what is the note synthesizer", "what is the note sequencer", "what is tool set 25", "what tool sets make music", "how do i play music in a program"],
  "The Note Synthesizer is tool set 25 and the Note Sequencer is tool set 26.")
F(["what is integer math", "what is the integer math tool set", "what does integer math do", "what is tool set 11", "how do i multiply on the iigs",
   "how do i turn a number into text"],
  "Integer Math is tool set 11. It can multiply, divide, take square roots and convert between numbers and text.")
F(["what is sane", "what does sane stand for", "what is the sane tool set", "what is tool set 10", "how do i do floating point",
   "does the iigs have floating point"],
  "SANE is tool set 10, the Standard Apple Numerics Environment. It does IEEE floating point math with 32, 64 and 80 bit numbers.")
F(["what order do i start the tool sets in", "which tool set do i start first", "what is the tool startup order", "how do i start the tool sets",
   "what tools do i start first"],
  "Start the Tool Locator first, then the Memory Manager, then the Miscellaneous Tool Set, then QuickDraw II and the Event Manager.")
F(["what is a startup call", "do i have to start a tool set", "what is a shutdown call", "what calls does every tool set have",
   "do i have to shut down the tool sets", "what are startup and shutdown"],
  "Every tool set has a StartUp and a ShutDown call. Start a tool set before you use it, and shut it down when you are done.")
F(["where is the toolbox documented", "what books should i read", "what manuals are there for iigs programmers", "what is the toolbox reference",
   "where can i learn the tool calls", "what is the firmware reference"],
  "The Apple IIgs Toolbox Reference covers the tool calls. The Firmware Reference covers the monitor and SmartPort.")
# ---- desktop applications -----------------------------------------------------
F(["how do i write a desktop application", "how do i write a desktop program", "how do i make a gs os application", "how do i write a program with windows",
   "how do i write a gui program", "how do i make a desktop program"],
  "Start the tool sets, make a menu bar and a window, then loop on TaskMaster and act on each event until the user quits.")
F(["what is an event loop", "what is the main loop of a program", "how does an event loop work", "what is event driven programming",
   "what is the main event loop"],
  "An event loop asks the Toolbox if anything happened, acts on it, and goes around again until it is time to quit.")
# ---- GS/OS, ProDOS and files ------------------------------------------------------
F(["how do i make a gs os call", "how do i call gs os", "how is a gs os call made", "what is e100a8", "what is jsl e100a8", "how do i call prodos 16",
   "how do i open a file in gs os"],
  "Do a JSL to $E100A8, then a 2 byte call number and the 4 byte address of a parameter block. Carry is set on an error.")
F(["how do i make a prodos 8 call", "how do i call prodos 8", "how do i call the mli", "what is bf00", "what is jsr bf00", "what is the mli",
   "what is the prodos mli"],
  "The MLI is the entry point of ProDOS 8. Do a JSR to $BF00, then a 1 byte call number and the 2 byte address of a parameter list.")
F(["how do i quit a prodos 8 program", "what is the prodos quit call", "how do i exit to prodos", "what is mli call 65", "how does a system program quit"],
  "Call the MLI with call number $65, the QUIT call. ProDOS then loads the next system program.")
F(["what is a system program", "what is a prodos 8 system program", "what is a system file", "where is a system program loaded",
   "what is a file that ends in system", "what does prodos 8 run at boot"],
  "A ProDOS 8 system program has file type $FF and is loaded at $2000. At boot ProDOS runs the first one whose name ends in .SYSTEM.")
F(["what is the difference between prodos 8 and prodos 16", "how is prodos 16 different from prodos 8", "prodos 8 or prodos 16",
   "which prodos should i use", "how do prodos 8 and prodos 16 differ"],
  "ProDOS 8 runs 8 bit programs in emulation mode and is called with JSR. ProDOS 16 runs native mode programs and is called with JSL.")
F(["how does the iigs pick prodos 8 or prodos 16", "how does the iigs know which prodos to load", "what is a sys16 file", "what does sys16 mean",
   "what file does the iigs boot"],
  "At boot the IIgs looks for a system file whose name ends in .SYS16 and loads ProDOS 16 for it. If there is none it uses ProDOS 8.")
F(["what is a file system translator", "what is an fst", "what are fsts", "what does fst stand for", "what disk formats can gs os read",
   "can gs os read mac disks", "can gs os read ms dos disks"],
  "A file system translator, or FST, lets GS/OS use another disk format. There are FSTs for ProDOS, HFS, MS DOS, ISO 9660, DOS 3.3 and Pascal.")
F(["what is a prodos file type", "what are file types", "what is an auxiliary type", "how does prodos know what a file is", "what is an aux type",
   "what is the file type for"],
  "Every ProDOS file has an 8 bit file type and a 16 bit auxiliary type that say what kind of file it is.")
F(["what is file type b3", "what is an s16 file", "what is s16", "what file type is a iigs application", "what file type is a gs os program",
   "what type is a iigs program"],
  "File type $B3, S16, is a IIgs application. ProDOS 16 and GS/OS start programs of this type.")
F(["what is file type ff", "what is a sys file", "what file type is a prodos 8 program", "what is the sys file type", "what type is a system file"],
  "File type $FF, SYS, is a ProDOS 8 system file.")
F(["what is file type 06", "what is a bin file", "what is the bin file type", "what file type is a binary file", "what type were you saved as"],
  "File type $06, BIN, is a binary file. ProDOS 8 programs use it, and I am built as one.")
F(["what is file type fc", "what is a bas file", "what is the bas file type", "what file type is an applesoft program", "what type is a basic program"],
  "File type $FC, BAS, is an Applesoft BASIC program.")
F(["what is file type 04", "what is a txt file", "what is the txt file type", "what file type is a text file", "what type is a text file"],
  "File type $04, TXT, is an ASCII text file.")
F(["what is file type b8", "what is file type b9", "what file type is a desk accessory", "what type is an nda", "what type is a cda"],
  "File type $B8 is a new desk accessory and $B9 is a classic desk accessory.")
# ---- OMF, the loader, memory ---------------------------------------------------
F(["what is omf", "what is the object module format", "what does omf stand for", "what format are iigs programs in", "what is an omf file",
   "what is the format of a iigs application"],
  "OMF is the Object Module Format. It is the format of IIgs object files, library files and load files.")
F(["how is a iigs program built", "what are the steps to build a program", "what is an object file", "what is a load file",
   "how do i turn source code into a program", "what does a compiler make"],
  "The assembler or compiler makes object files. The linker joins them into a load file, and the System Loader loads that into memory.")
F(["what is the system loader", "what does the system loader do", "tell me about the system loader", "what is tool set 17",
   "what loads a program into memory", "how is a iigs program loaded"],
  "The System Loader is tool set 17. It gets memory from the Memory Manager, loads the segments of a program and relocates them.")
# ---- desk accessories, inits, resources, Finder ------------------------------------
F(["what is an nda", "what is a new desk accessory", "what does nda stand for", "tell me about ndas", "how does an nda work"],
  "An NDA is a new desk accessory. It runs in a window and works only in desktop programs.")
F(["what is a cda", "what is a classic desk accessory", "what does cda stand for", "tell me about cdas", "how do i open the cda menu",
   "what is the cda menu"],
  "A CDA is a classic desk accessory, which works even with old Apple II programs. Apple Control Escape opens the CDA menu.")
F(["where do desk accessories go", "how do i install a desk accessory", "what is the desk accs folder", "where do i put an nda",
   "where do i put a cda"],
  "Desk accessories go in the Desk.Accs folder, inside the System folder of the boot disk.")
F(["what is an init file", "what is a iigs init", "what are inits", "where do inits go", "what is the system setup folder", "how do i install an init"],
  "An init is a small file that is loaded when the system boots. Inits go in the System.Setup folder, inside the System folder.")
F(["what is a resource fork", "what are resources in gs os", "what is the resource manager", "what does the resource manager do",
   "what is a resource in a iigs program", "when did the iigs get resources"],
  "A resource fork holds data such as menus and windows apart from the code. The Resource Manager came with System 5.")
# ---- SmartPort and booting -------------------------------------------------------
F(["what is smartport", "what is the smartport", "what does smartport do", "tell me about smartport", "what is a block device",
   "what is the smartport firmware"],
  "SmartPort is the firmware for block devices such as disk drives. A program can ask it to read, write or format blocks, or for status.")
F(["how do i call smartport", "how do i read a block from disk", "how do you read the disk", "how do i read a disk without an operating system",
   "what is the smartport read block call"],
  "I call SmartPort with a JSR, then a command byte and the address of a parameter list. Command $41 is the extended read block.")
F(["how does the iigs boot", "how does booting work", "what is the boot block", "what is block 0", "where is the boot block loaded",
   "what happens when the iigs boots a disk"],
  "The firmware loads block 0 of the disk to $0800 and jumps to $0801 in emulation mode, with the slot times 16 in X.")
F(["can a program boot without gs os", "do i need an operating system", "can i write a program with no operating system",
   "do you call gs os", "do you need prodos to run", "do you use the toolbox"],
  "I use no operating system and no Toolbox. My boot block loads the rest of me from the disk with SmartPort.")

# ---- how to: bare metal ---------------------------------------------------------
F(["how do i start programming the iigs", "how do i learn to program the iigs", "how do i write software for the iigs",
   "where do i start with iigs programming", "how do i get started with iigs programming", "how do i become a iigs programmer"],
  "Get an emulator and a cross assembler like Merlin 32, learn the 65816 and start with small programs. Then learn the Toolbox.")
F(["how do i read the keyboard", "how do i read a key", "how do i check for a key press", "how do you read the keyboard",
   "what is c000", "what is c010", "how do i read the keyboard in assembly"],
  "If bit 7 of $C000 is set a key is waiting, and the low 7 bits are its code. Then write to $C010 to clear it.")
F(["how do i draw on the super hi res screen", "how do i turn on super hi res", "how do i use super high resolution", "where is the super hi res screen",
   "where is super hi res memory", "how do i plot a pixel", "how do you draw your loading screen"],
  "Set bit 7 of $C029 to turn on Super High Resolution. The pixels are at $2000 to $9FFF in bank $E1.")
F(["how are super hi res pixels stored", "how many bytes is a super hi res line", "how many pixels are in a byte", "how is the 320 mode screen laid out",
   "how big is one line of the super hi res screen"],
  "In 320 mode each line is 160 bytes, and each byte holds two pixels of 4 bits.")
F(["how do i print a character", "how do i print text in assembly", "what is cout", "what is fded", "how do i clear the text screen in assembly",
   "what is fc58"],
  "In emulation mode, call COUT at $FDED to print the character in the accumulator. HOME at $FC58 clears the screen.")
