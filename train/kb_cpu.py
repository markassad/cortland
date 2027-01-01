"""
kb_cpu.py - what Cortland knows about the 65C816 and the Ensoniq 5503.
Sources, read January 2027:
  http://www.6502.org/tutorials/65c816opcodes.html  (Bruce Clark, 65C816 Opcodes)
  https://en.wikipedia.org/wiki/WDC_65C816
  https://www.westerndesigncenter.com/wdc/documentation/w65c816s.pdf  (W65C816S datasheet)
  https://en.wikipedia.org/wiki/Bob_Yannes
  https://en.wikipedia.org/wiki/Ensoniq_ESQ-1
  https://github.com/mamedev/mame/blob/master/src/devices/sound/es5503.cpp  (and es5503.h)
  https://git.applefritter.com/Apple-2-SW/ksherlock-iigs/wiki/Ensoniq-DOC  (text of the IIgs Hardware Reference, chapter 5)
  https://git.applefritter.com/Apple-2-SW/ksherlock-iigs/wiki/The-Sound-GLU  (same)
  https://git.applefritter.com/Apple-2-Tools/soundsmith/src/branch/master/docs/player.txt
  https://apple2.gs/technotes/tn/iigs/TN.IIGS.023.txt  (Apple IIgs Technical Note 23, Toolbox Use of DOC RAM)

Each entry:  ways of asking (patterns, see corpus.py)  ->  one answer.
Flags are written in lower case (the n flag), registers and mnemonics in capitals.
"""
FACTS = []


def F(pats, answer):
    FACTS.append((pats, answer))


# ---- the 65C816: history and overview ----------------------------------------
F(["who is bill mensch", "who is william mensch", "who is mensch", "which person designed the 65c816", "what is the name of the 65816 designer",
   "who was the designer of the {65816|65c816|iigs cpu}", "what did bill mensch {do|make|design}"],
  "Bill Mensch designed the 65C816. He is the founder of the Western Design Center.")
F(["when was the {65c816|65816} {made|released|introduced|designed|finished}", "what year is the {65c816|65816} from", "how old is the {65c816|65816}",
   "when did the {65c816|65816} come out", "what year was the {65c816|65816} {made|released}"],
  "The 65C816 was finished in March 1984 and released in 1985.")
F(["what does 65c816 {mean|stand for}", "what does 65816 {mean|stand for}", "why is it called the {65c816|65816}", "what does the 816 {mean|stand for}",
   "where does the name {65c816|65816} come from", "what does the name {65c816|65816} mean"],
  "The 65 comes from its 65C02 compatible mode. The 816 means that it has 8 bit and 16 bit register sizes.")
F(["what is the 65c02", "what is a 65c02", "what came before the {65c816|65816}", "what is the 65816 based on", "tell me about the 65c02",
   "is the {65c816|65816} a 65c02", "how is the 65816 related to the {6502|65c02}"],
  "The 65C816 is an enhanced version of the 65C02. The 65C02 is an 8 bit CMOS version of the 6502.")
F(["what is the 65802", "what is a 65802", "what is the 65c802", "tell me about the 65802", "can a 65816 fit in a 6502 socket",
   "is there a 65816 for 6502 sockets", "what is the difference between the 65802 and the 65816"],
  "The 65802 is a 65C816 with the pins of a 6502. It has only 16 address pins, so it can use just 64 kilobytes.")
F(["how many megabytes can the {65c816|65816} address", "what is the address space of the {65c816|65816}",
   "how big is the {65c816|65816} address space", "can the 65816 use 16 megabytes", "how many bits is a 65816 address",
   "what is the largest address on the 65816"],
  "The 65C816 has 24 bit addresses, so it can address 16 megabytes of memory.")
F(["what is a memory bank", "how big is a bank", "what is a bank on the {65c816|65816|iigs}", "how many bytes are in a bank",
   "what is a bank of memory", "what does bank mean on the 65816", "how big is a bank of memory"],
  "A bank is 64 kilobytes of memory. The top 8 bits of a 24 bit address are the bank.")
F(["what is a memory page", "what is a page of memory", "how big is a page", "how many bytes are in a page",
   "what is a page on the {65c816|65816|6502}", "what does page mean on the 6502"],
  "A page is 256 bytes of memory.")
F(["how does the {65c816|65816} put out the bank address", "how does the 65816 make a 24 bit address with 40 pins", "is the data bus multiplexed",
   "where does the bank address come out", "what is the bank address bus", "how do you latch the bank address", "what is on the data bus of the 65816"],
  "The bank address is on the data bus pins in the first half of a memory cycle. The data is there in the second half.")
F(["what machines use the {65c816|65816}", "what computers use the {65c816|65816}", "what else uses the {65c816|65816}",
   "where is the {65c816|65816} used", "which systems have a {65c816|65816}", "what uses a 65816"],
  "The 65C816 is used in the Apple IIgs, the Super Nintendo, the Acorn Communicator and the SuperCPU for the Commodore 64.")
F(["what cpu does the super nintendo {use|have}", "what is the 5a22", "what is the ricoh 5a22", "does the {super nintendo|snes} use a {65c816|65816}",
   "what cpu is in the snes", "is the snes cpu the same as the iigs cpu", "does the snes have the same cpu as the iigs"],
  "The Super Nintendo has a Ricoh 5A22 CPU, which is based on the 65C816.")
F(["how many opcodes does the {65c816|65816} have", "how many instructions does the {65c816|65816} have", "how many opcodes are there",
   "are all 256 opcodes used", "does the 65816 have unused opcodes", "how big is the 65816 instruction set", "how many mnemonics does the 65816 have"],
  "The 65C816 has 92 instructions that use all 256 opcodes.")
F(["how many addressing modes does the {65c816|65816} have", "how many addressing modes are there", "how many addressing modes",
   "what addressing modes does the {65c816|65816} have", "tell me about the 65816 addressing modes", "what are the addressing modes"],
  "The 65C816 has 24 addressing modes. 13 of them come from the 65C02.")
F(["is the {65c816|65816} little endian", "is the {65c816|65816} big endian", "what byte order does the {65c816|65816} use",
   "which byte comes first on the 65816", "what is the byte order", "is the iigs little endian", "how are 16 bit values stored in memory"],
  "The 65C816 is little endian. The low byte is at the lower address and the high byte is at the next address.")

# ---- modes -------------------------------------------------------------------
F(["what is emulation mode", "what does emulation mode do", "tell me about emulation mode", "what is 6502 emulation mode",
   "how does emulation mode work", "what changes in emulation mode", "what is the emulation mode of the {65c816|65816}"],
  "In emulation mode the 65C816 acts like a 65C02. The registers are 8 bits wide and the stack stays in page 1.")
F(["what is native mode", "what does native mode do", "tell me about native mode", "how does native mode work", "what changes in native mode",
   "what is the native mode of the {65c816|65816}", "what is 16 bit mode"],
  "In native mode the 65C816 can use 16 bit registers, and the stack can be anywhere in bank 0.")
F(["how do i {enter|switch to|get into|turn on} native mode", "how do you {enter|switch to} native mode", "how do i leave emulation mode",
   "how do i switch the 65816 to native mode", "how do i put the cpu in native mode", "what is clc xce"],
  "Use CLC and then XCE to enter native mode.")
F(["how do i {enter|switch to|get into|go back to} emulation mode", "how do you {enter|switch to} emulation mode", "how do i leave native mode",
   "how do i switch the 65816 to emulation mode", "how do i put the cpu in emulation mode", "what is sec xce"],
  "Use SEC and then XCE to go back to emulation mode.")
F(["what mode does the {65c816|65816} start in", "what happens when the {65c816|65816} is reset", "what does reset do to the {65c816|65816}",
   "what mode is the cpu in after reset", "does the 65816 start in emulation mode", "what happens at reset", "how does the 65816 start up"],
  "At reset the 65C816 starts in emulation mode. It loads the program counter from the reset vector at $FFFC.")
F(["what is decimal mode", "what does decimal mode do", "how does decimal mode work", "what is bcd mode", "how do i do bcd arithmetic",
   "tell me about decimal mode", "how do i turn on decimal mode"],
  "In decimal mode ADC and SBC do BCD arithmetic. SED turns it on and CLD turns it off.")

# ---- registers ---------------------------------------------------------------
F(["what registers does the {65c816|65816} have", "how many registers does the {65c816|65816} have", "what are the registers of the {65c816|65816}",
   "list the 65816 registers", "tell me about the 65816 registers", "what are the cpu registers", "how many registers are there"],
  "The 65C816 has 9 registers. They are A, X, Y, S, D, the data bank, the program bank, the program counter and P.")
F(["what is the accumulator", "what is the a register", "how big is the accumulator", "how wide is the accumulator", "tell me about the accumulator",
   "what is the c accumulator", "what is the c register", "how many bits is the accumulator"],
  "The accumulator is 16 bits wide. Its low byte is called A, its high byte is B, and all 16 bits together are C.")
F(["what is the b accumulator", "what is the b register", "what is the hidden b register", "what is the high byte of the accumulator called",
   "what is b on the 65816", "how do i use the b accumulator", "what is the hidden accumulator"],
  "B is the high byte of the accumulator. When the accumulator is 8 bits wide B is hidden, and XBA swaps it with A.")
F(["what is the x register", "what is the y register", "what are the index registers", "what are x and y", "how big are the index registers",
   "how wide are x and y", "tell me about the index registers", "what are the x and y registers"],
  "X and Y are the index registers. They are 16 bits wide when the x flag is 0, and 8 bits wide when it is 1.")
F(["what is the stack pointer", "what is the s register", "how big is the stack pointer", "how wide is the stack pointer",
   "tell me about the stack pointer", "where is the stack on the 65816", "how big can the stack be", "where is the stack"],
  "S is the stack pointer. It is 16 bits wide, and the stack is always in bank 0.")
F(["what is the d register", "what is the direct register", "what is the direct page register", "how big is the direct register",
   "what does the d register do", "tell me about the direct register", "what is dp on the 65816"],
  "D is the direct register. It is 16 bits wide, and it sets where the direct page is in bank 0.")
F(["what is the direct page", "what is the zero page", "what is page zero", "where is the direct page", "tell me about the direct page",
   "can the zero page be moved", "what happened to the zero page"],
  "The direct page is the zero page of the 6502, but it can be moved. The D register says where it starts in bank 0.")
F(["what is the data bank register", "what is the dbr", "what is the data bank", "what does the data bank register do",
   "how big is the data bank register", "tell me about the data bank register", "what is db on the 65816"],
  "The data bank register is 8 bits wide. It holds the bank for data that is read or written.")
F(["what is the program bank register", "what is the pbr", "what is the k register", "what is the program bank",
   "what does the program bank register do", "how big is the program bank register", "tell me about the program bank register"],
  "The program bank register is 8 bits wide. It holds the bank of the instructions being run, and is also called K.")
F(["what is the program counter", "what is the pc register", "how big is the program counter", "how wide is the program counter",
   "tell me about the program counter", "is the program counter 24 bits", "what is pc on the 65816"],
  "The program counter is 16 bits wide. It holds the address of the instruction being run, in the program bank.")
F(["what is the p register", "what is the status register", "what is the processor status register", "what is in the status register",
   "what flags are in p", "tell me about the status register", "how big is the status register"],
  "P is the processor status register. It is 8 bits wide and holds the flags n, v, m, x, d, i, z and c.")
F(["how do i change the data bank register", "how do i set the data bank", "how do i load the dbr", "how do i set the dbr",
   "how do you change the data bank", "which instruction sets the data bank register"],
  "PLB is the only instruction that loads the data bank register. MVN and MVP also change it.")

# ---- flags -------------------------------------------------------------------
F(["what flags does the {65c816|65816} have", "how many flags does the {65c816|65816} have", "what are the {cpu|65816|processor} flags",
   "list the {cpu|65816} flags", "what are the status flags", "tell me about the {cpu|65816} flags", "what flags are there on the 65816"],
  "The 65C816 has 10 flags. They are n, v, m, x, d, i, z, c, b and e.")
F(["what is the {n|negative} flag", "what does the {n|negative} flag {do|mean}", "which bit is the {n|negative} flag",
   "when is the {n|negative} flag {set|1}", "{n|negative} flag", "tell me about the {n|negative} flag"],
  "The n flag is bit 7 of P. It is 1 when the high bit of a result is 1, which means negative.")
F(["what is the {v|overflow} flag", "what does the {v|overflow} flag {do|mean}", "which bit is the {v|overflow} flag",
   "when is the {v|overflow} flag {set|1}", "{v|overflow} flag", "tell me about the {v|overflow} flag"],
  "The v flag is bit 6 of P. It is 1 when a signed arithmetic overflow occurs.")
F(["what is the {m|memory} flag", "what does the {m|memory} flag {do|mean}", "which bit is the {m|memory} flag", "when is the {m|memory} flag {set|1}",
   "{m|memory} flag", "tell me about the {m|memory} flag", "what is the accumulator width flag"],
  "The m flag is bit 5 of P. When it is 0 the accumulator is 16 bits wide, and when it is 1 it is 8 bits wide.")
F(["what is the {x|index} flag", "what does the {x|index} flag {do|mean}", "which bit is the {x|index} flag", "when is the {x|index} flag {set|1}",
   "{x|index} flag", "tell me about the {x|index} flag", "what is the index width flag"],
  "The x flag is bit 4 of P. When it is 0 the index registers are 16 bits wide, and when it is 1 they are 8 bits wide.")
F(["what is the {d|decimal} flag", "what does the {d|decimal} flag {do|mean}", "which bit is the {d|decimal} flag",
   "when is the {d|decimal} flag {set|1}", "{d|decimal} flag", "tell me about the {d|decimal} flag"],
  "The d flag is bit 3 of P. When it is 1, ADC and SBC use BCD arithmetic.")
F(["what is the {i|interrupt} flag", "what does the {i|interrupt} flag {do|mean}", "which bit is the {i|interrupt} flag",
   "when is the {i|interrupt} flag {set|1}", "{i|interrupt} flag", "tell me about the {i|interrupt} flag", "what is the interrupt disable flag"],
  "The i flag is bit 2 of P. When it is 1, IRQ interrupts are disabled.")
F(["what is the {z|zero} flag", "what does the {z|zero} flag {do|mean}", "which bit is the {z|zero} flag", "when is the {z|zero} flag {set|1}",
   "{z|zero} flag", "tell me about the {z|zero} flag"],
  "The z flag is bit 1 of P. It is 1 when a result is zero.")
F(["what is the {c|carry} flag", "what does the {c|carry} flag {do|mean}", "which bit is the {c|carry} flag", "when is the {c|carry} flag {set|1}",
   "{c|carry} flag", "tell me about the {c|carry} flag"],
  "The c flag is bit 0 of P. It is 1 when there is an arithmetic carry.")
F(["what is the {e|emulation} flag", "what does the {e|emulation} flag {do|mean}", "which bit is the {e|emulation} flag",
   "when is the {e|emulation} flag {set|1}", "{e|emulation} flag", "tell me about the {e|emulation} flag"],
  "The e flag is the emulation flag, and it is 1 in emulation mode. It is not in P, and the XCE instruction changes it.")
F(["what is the {b|break} flag", "what does the {b|break} flag {do|mean}", "which bit is the {b|break} flag", "when is the {b|break} flag {set|1}",
   "{b|break} flag", "tell me about the {b|break} flag"],
  "The b flag is the break flag. In emulation mode it is bit 4 of P, and it tells a BRK from an IRQ.")

# ---- interrupts, vectors and pins --------------------------------------------
F(["what interrupts does the {65c816|65816} have", "how many interrupts does the {65c816|65816} have", "what are the hardware interrupts",
   "what are the software interrupts", "tell me about 65816 interrupts", "what kinds of interrupt are there", "list the interrupts"],
  "The hardware interrupts are ABORT, IRQ, NMI and RESET. BRK and COP are software interrupts.")
F(["where is the irq vector", "what is the irq vector", "what address is the irq vector", "irq vector", "where does an irq jump to",
   "what is the native irq vector", "what is at ffee"],
  "The IRQ vector is at $FFEE in native mode and at $FFFE in emulation mode.")
F(["where is the nmi vector", "what is the nmi vector", "what address is the nmi vector", "nmi vector", "where does an nmi jump to",
   "what is the native nmi vector", "what is at ffea", "what is at fffa"],
  "The NMI vector is at $FFEA in native mode and at $FFFA in emulation mode.")
F(["where is the brk vector", "what is the brk vector", "what address is the brk vector", "brk vector", "where does brk jump to",
   "what is the native brk vector", "what is at ffe6", "what is at fffe"],
  "The BRK vector is at $FFE6 in native mode. In emulation mode BRK shares the vector at $FFFE with IRQ.")
F(["where is the cop vector", "what is the cop vector", "what address is the cop vector", "cop vector", "where does the cop instruction jump to",
   "what is the native cop vector", "what is at ffe4", "what is at fff4"],
  "The COP vector is at $FFE4 in native mode and at $FFF4 in emulation mode.")
F(["where is the abort vector", "what is the abort vector", "what address is the abort vector", "abort vector", "where does an abort jump to",
   "what is the native abort vector", "what is at ffe8", "what is at fff8"],
  "The ABORT vector is at $FFE8 in native mode and at $FFF8 in emulation mode.")
F(["where is the reset vector", "what is the reset vector", "what address is the reset vector", "reset vector", "where does reset jump to",
   "is there a native reset vector", "what is at fffc"],
  "The reset vector is at $FFFC. There is no native mode reset vector, because a reset puts the 65C816 in emulation mode.")
F(["where are the interrupt vectors", "what are the interrupt vectors", "where are the 65816 vectors", "what bank are the vectors in",
   "where must an interrupt handler be", "can an interrupt handler be in any bank", "how big is an interrupt vector"],
  "The interrupt vectors are 16 bit addresses near the top of bank 0. So an interrupt handler must start in bank 0.")
F(["what does an interrupt push", "what does an interrupt push on the stack", "how many bytes does an interrupt push", "what is pushed on an interrupt",
   "what happens on an interrupt", "how does the 65816 handle an interrupt", "what does an irq push"],
  "In native mode an interrupt pushes the program bank, the program counter and P, which is 4 bytes. In emulation mode it pushes 3 bytes.")
F(["what is the abort pin", "what does the abort pin do", "what is abort on the 65816", "what is the abort interrupt", "what is abortb",
   "how does abort work", "what is the abort signal for"],
  "The ABORT pin stops the current instruction from changing any register. Then an interrupt goes through the abort vector.")
F(["what are vda and vpa", "what is vda", "what is vpa", "what do vda and vpa {do|mean}", "what is the valid data address pin",
   "what is the valid program address pin", "what are the vda and vpa pins"],
  "VDA and VPA are output pins. They tell when the address bus holds a valid data address or a valid program address.")
F(["what is the mx pin", "what does the mx pin do", "what is mx on the 65816", "what is the m x pin", "what is the memory index select pin",
   "what does the mx output show"],
  "The MX pin is an output. It shows the m flag and the x flag in turn, on the two edges of the clock.")
F(["what is the e pin", "what does the e pin do", "what is the emulation pin", "what is the emulation status pin", "what does the e output show",
   "how can hardware tell the cpu mode"],
  "The E pin is an output that shows the state of the emulation flag.")

# ---- the instruction set -----------------------------------------------------
F(["what does {adc|the adc instruction|the adc opcode} do", "what is {adc|the adc instruction|the adc opcode}",
   "{adc|65816 adc|the adc} {instruction|opcode}", "explain {adc|the adc instruction}", "what does {adc|the adc instruction} {mean|stand for}",
   "tell me about {adc|the adc instruction}", "how does {adc|the adc instruction} work", "how do i add on the 65816",
   "how do i add two numbers in assembly"],
  "ADC stands for add with carry. It adds memory and the carry to the accumulator, and affects the n, v, z and c flags.")
F(["what does the and {instruction|opcode} do", "what is the and {instruction|opcode}", "{and|65816 and|the and} {instruction|opcode}",
   "explain the and {instruction|opcode}", "what does the and {instruction|opcode} {mean|stand for}", "tell me about the and {instruction|opcode}",
   "{how does the and instruction work|and in 65816 assembly|what does and do in assembly}", "how do i mask bits in assembly"],
  "AND does a bitwise AND of the accumulator with memory. The result goes in the accumulator, and it affects the n and z flags.")
F(["what does the asl {instruction|opcode} do", "what is the asl {instruction|opcode}", "{asl|65816 asl|the asl} {instruction|opcode}",
   "explain the asl {instruction|opcode}", "what does the asl {instruction|opcode} {mean|stand for}", "tell me about the asl {instruction|opcode}",
   "{how does the asl instruction work|asl in 65816 assembly|what does asl do in assembly}", "how do i shift left in assembly"],
  "ASL stands for arithmetic shift left. It shifts the bits left by one, with a zero into the low bit and the high bit into the carry.")
F(["what does the bcc {instruction|opcode} do", "what is the bcc {instruction|opcode}", "{bcc|65816 bcc|the bcc} {instruction|opcode}",
   "explain the bcc {instruction|opcode}", "what does the bcc {instruction|opcode} {mean|stand for}", "tell me about the bcc {instruction|opcode}",
   "{how does the bcc instruction work|bcc in 65816 assembly|what does bcc do in assembly}", "how do i branch if the carry is clear"],
  "BCC stands for branch if carry clear. It branches if the c flag is 0.")
F(["what does {bcs|the bcs instruction|the bcs opcode} do", "what is {bcs|the bcs instruction|the bcs opcode}",
   "{bcs|65816 bcs|the bcs} {instruction|opcode}", "explain {bcs|the bcs instruction}", "what does {bcs|the bcs instruction} {mean|stand for}",
   "tell me about {bcs|the bcs instruction}", "how does {bcs|the bcs instruction} work", "how do i branch if the carry is set"],
  "BCS stands for branch if carry set. It branches if the c flag is 1.")
F(["what does {beq|the beq instruction|the beq opcode} do", "what is {beq|the beq instruction|the beq opcode}",
   "{beq|65816 beq|the beq} {instruction|opcode}", "explain {beq|the beq instruction}", "what does {beq|the beq instruction} {mean|stand for}",
   "tell me about {beq|the beq instruction}", "how does {beq|the beq instruction} work", "how do i branch if equal", "how do i branch if zero"],
  "BEQ stands for branch if equal. It branches if the z flag is 1.")
F(["what does the bit {instruction|opcode} do", "what is the bit {instruction|opcode}", "{bit|65816 bit|the bit} {instruction|opcode}",
   "explain the bit {instruction|opcode}", "what does the bit {instruction|opcode} {mean|stand for}", "tell me about the bit {instruction|opcode}",
   "{how does the bit instruction work|bit in 65816 assembly|what does bit do in assembly}", "how do i test bits in assembly"],
  "BIT tests the bits of memory with the accumulator. It does an AND but only sets the flags, and the accumulator is not changed.")
F(["what does the bmi {instruction|opcode} do", "what is the bmi {instruction|opcode}", "{bmi|65816 bmi|the bmi} {instruction|opcode}",
   "explain the bmi {instruction|opcode}", "what does the bmi {instruction|opcode} {mean|stand for}", "tell me about the bmi {instruction|opcode}",
   "{how does the bmi instruction work|bmi in 65816 assembly|what does bmi do in assembly}", "how do i branch if negative"],
  "BMI stands for branch if minus. It branches if the n flag is 1.")
F(["what does {bne|the bne instruction|the bne opcode} do", "what is {bne|the bne instruction|the bne opcode}",
   "{bne|65816 bne|the bne} {instruction|opcode}", "explain {bne|the bne instruction}", "what does {bne|the bne instruction} {mean|stand for}",
   "tell me about {bne|the bne instruction}", "how does {bne|the bne instruction} work", "how do i branch if not equal", "how do i branch if not zero"],
  "BNE stands for branch if not equal. It branches if the z flag is 0.")
F(["what does {bpl|the bpl instruction|the bpl opcode} do", "what is {bpl|the bpl instruction|the bpl opcode}",
   "{bpl|65816 bpl|the bpl} {instruction|opcode}", "explain {bpl|the bpl instruction}", "what does {bpl|the bpl instruction} {mean|stand for}",
   "tell me about {bpl|the bpl instruction}", "how does {bpl|the bpl instruction} work", "how do i branch if positive"],
  "BPL stands for branch if plus. It branches if the n flag is 0.")
F(["what does the bra {instruction|opcode} do", "what is the bra {instruction|opcode}", "{bra|65816 bra|the bra} {instruction|opcode}",
   "explain the bra {instruction|opcode}", "what does the bra {instruction|opcode} {mean|stand for}", "tell me about the bra {instruction|opcode}",
   "{how does the bra instruction work|bra in 65816 assembly|what does bra do in assembly}", "how do i branch always"],
  "BRA stands for branch always. It always branches, and does not affect any flags.")
F(["what does {brk|the brk instruction|the brk opcode} do", "what is {brk|the brk instruction|the brk opcode}",
   "{brk|65816 brk|the brk} {instruction|opcode}", "explain {brk|the brk instruction}", "what does {brk|the brk instruction} {mean|stand for}",
   "tell me about {brk|the brk instruction}", "how does {brk|the brk instruction} work", "what is a breakpoint instruction"],
  "BRK stands for breakpoint. It is a software interrupt that jumps through the BRK vector.")
F(["what does {brl|the brl instruction|the brl opcode} do", "what is {brl|the brl instruction|the brl opcode}",
   "{brl|65816 brl|the brl} {instruction|opcode}", "explain {brl|the brl instruction}", "what does {brl|the brl instruction} {mean|stand for}",
   "tell me about {brl|the brl instruction}", "how does {brl|the brl instruction} work", "how do i branch further than 127 bytes"],
  "BRL stands for branch long. It always branches, with a 16 bit distance, so it can reach anywhere in the current bank.")
F(["what does {bvc|the bvc instruction|the bvc opcode} do", "what is {bvc|the bvc instruction|the bvc opcode}",
   "{bvc|65816 bvc|the bvc} {instruction|opcode}", "explain {bvc|the bvc instruction}", "what does {bvc|the bvc instruction} {mean|stand for}",
   "tell me about {bvc|the bvc instruction}", "how does {bvc|the bvc instruction} work", "how do i branch if overflow is clear"],
  "BVC stands for branch if overflow clear. It branches if the v flag is 0.")
F(["what does {bvs|the bvs instruction|the bvs opcode} do", "what is {bvs|the bvs instruction|the bvs opcode}",
   "{bvs|65816 bvs|the bvs} {instruction|opcode}", "explain {bvs|the bvs instruction}", "what does {bvs|the bvs instruction} {mean|stand for}",
   "tell me about {bvs|the bvs instruction}", "how does {bvs|the bvs instruction} work", "how do i branch if overflow is set",
   "how do i branch on overflow"],
  "BVS stands for branch if overflow set. It branches if the v flag is 1.")
F(["what does {clc|the clc instruction|the clc opcode} do", "what is {clc|the clc instruction|the clc opcode}",
   "{clc|65816 clc|the clc} {instruction|opcode}", "explain {clc|the clc instruction}", "what does {clc|the clc instruction} {mean|stand for}",
   "tell me about {clc|the clc instruction}", "how does {clc|the clc instruction} work", "how do i clear the carry {flag|}"],
  "CLC stands for clear carry. It sets the c flag to 0.")
F(["what does {cld|the cld instruction|the cld opcode} do", "what is {cld|the cld instruction|the cld opcode}",
   "{cld|65816 cld|the cld} {instruction|opcode}", "explain {cld|the cld instruction}", "what does {cld|the cld instruction} {mean|stand for}",
   "tell me about {cld|the cld instruction}", "how does {cld|the cld instruction} work", "how do i clear the decimal flag",
   "how do i turn off decimal mode"],
  "CLD stands for clear decimal mode. It sets the d flag to 0.")
F(["what does the cli {instruction|opcode} do", "what is the cli {instruction|opcode}", "{cli|65816 cli|the cli} {instruction|opcode}",
   "explain the cli {instruction|opcode}", "what does the cli {instruction|opcode} {mean|stand for}", "tell me about the cli {instruction|opcode}",
   "{how does the cli instruction work|cli in 65816 assembly|what does cli do in assembly}", "how do i enable interrupts"],
  "CLI stands for clear interrupt disable. It sets the i flag to 0, so IRQ interrupts are enabled.")
F(["what does {clv|the clv instruction|the clv opcode} do", "what is {clv|the clv instruction|the clv opcode}",
   "{clv|65816 clv|the clv} {instruction|opcode}", "explain {clv|the clv instruction}", "what does {clv|the clv instruction} {mean|stand for}",
   "tell me about {clv|the clv instruction}", "how does {clv|the clv instruction} work", "how do i clear the overflow flag"],
  "CLV stands for clear overflow. It sets the v flag to 0.")
F(["what does {cmp|the cmp instruction|the cmp opcode} do", "what is {cmp|the cmp instruction|the cmp opcode}",
   "{cmp|65816 cmp|the cmp} {instruction|opcode}", "explain {cmp|the cmp instruction}", "what does {cmp|the cmp instruction} {mean|stand for}",
   "tell me about {cmp|the cmp instruction}", "how does {cmp|the cmp instruction} work", "how do i compare two numbers in assembly",
   "how do i compare the accumulator"],
  "CMP compares the accumulator with memory. It subtracts without storing the result, and affects the n, z and c flags.")
F(["what does the cop {instruction|opcode} do", "what is the cop {instruction|opcode}", "{cop|65816 cop|the cop} {instruction|opcode}",
   "explain the cop {instruction|opcode}", "what does the cop {instruction|opcode} {mean|stand for}", "tell me about the cop {instruction|opcode}",
   "{how does the cop instruction work|cop in 65816 assembly|what does cop do in assembly}"],
  "COP stands for coprocessor. It is a software interrupt that jumps through the COP vector.")
F(["what does {cpx|the cpx instruction|the cpx opcode} do", "what is {cpx|the cpx instruction|the cpx opcode}",
   "{cpx|65816 cpx|the cpx} {instruction|opcode}", "explain {cpx|the cpx instruction}", "what does {cpx|the cpx instruction} {mean|stand for}",
   "tell me about {cpx|the cpx instruction}", "how does {cpx|the cpx instruction} work", "how do i compare x", "how do i compare the x register"],
  "CPX compares the X register with memory. It affects the n, z and c flags.")
F(["what does {cpy|the cpy instruction|the cpy opcode} do", "what is {cpy|the cpy instruction|the cpy opcode}",
   "{cpy|65816 cpy|the cpy} {instruction|opcode}", "explain {cpy|the cpy instruction}", "what does {cpy|the cpy instruction} {mean|stand for}",
   "tell me about {cpy|the cpy instruction}", "how does {cpy|the cpy instruction} work", "how do i compare y", "how do i compare the y register"],
  "CPY compares the Y register with memory. It affects the n, z and c flags.")
F(["what does the dec {instruction|opcode} do", "what is the dec {instruction|opcode}", "{dec|65816 dec|the dec} {instruction|opcode}",
   "explain the dec {instruction|opcode}", "what does the dec {instruction|opcode} {mean|stand for}", "tell me about the dec {instruction|opcode}",
   "{how does the dec instruction work|dec in 65816 assembly|what does dec do in assembly}", "how do i subtract 1 from the accumulator"],
  "DEC stands for decrement. It subtracts 1 from the accumulator or from memory, and affects the n and z flags.")
F(["what does {dex|the dex instruction|the dex opcode} do", "what is {dex|the dex instruction|the dex opcode}",
   "{dex|65816 dex|the dex} {instruction|opcode}", "explain {dex|the dex instruction}", "what does {dex|the dex instruction} {mean|stand for}",
   "tell me about {dex|the dex instruction}", "how does {dex|the dex instruction} work", "how do i decrement x", "how do i subtract 1 from x"],
  "DEX subtracts 1 from the X register. It affects the n and z flags.")
F(["what does {dey|the dey instruction|the dey opcode} do", "what is {dey|the dey instruction|the dey opcode}",
   "{dey|65816 dey|the dey} {instruction|opcode}", "explain {dey|the dey instruction}", "what does {dey|the dey instruction} {mean|stand for}",
   "tell me about {dey|the dey instruction}", "how does {dey|the dey instruction} work", "how do i decrement y", "how do i subtract 1 from y"],
  "DEY subtracts 1 from the Y register. It affects the n and z flags.")
F(["what does {eor|the eor instruction|the eor opcode} do", "what is {eor|the eor instruction|the eor opcode}",
   "{eor|65816 eor|the eor} {instruction|opcode}", "explain {eor|the eor instruction}", "what does {eor|the eor instruction} {mean|stand for}",
   "tell me about {eor|the eor instruction}", "how does {eor|the eor instruction} work", "how do i xor in assembly", "how do i flip bits in assembly"],
  "EOR stands for exclusive OR. It does a bitwise exclusive OR of the accumulator with memory, and affects the n and z flags.")
F(["what does the inc {instruction|opcode} do", "what is the inc {instruction|opcode}", "{inc|65816 inc|the inc} {instruction|opcode}",
   "explain the inc {instruction|opcode}", "what does the inc {instruction|opcode} {mean|stand for}", "tell me about the inc {instruction|opcode}",
   "{how does the inc instruction work|inc in 65816 assembly|what does inc do in assembly}", "how do i add 1 to the accumulator"],
  "INC stands for increment. It adds 1 to the accumulator or to memory, and affects the n and z flags.")
F(["what does {inx|the inx instruction|the inx opcode} do", "what is {inx|the inx instruction|the inx opcode}",
   "{inx|65816 inx|the inx} {instruction|opcode}", "explain {inx|the inx instruction}", "what does {inx|the inx instruction} {mean|stand for}",
   "tell me about {inx|the inx instruction}", "how does {inx|the inx instruction} work", "how do i increment x", "how do i add 1 to x"],
  "INX adds 1 to the X register. It affects the n and z flags.")
F(["what does {iny|the iny instruction|the iny opcode} do", "what is {iny|the iny instruction|the iny opcode}",
   "{iny|65816 iny|the iny} {instruction|opcode}", "explain {iny|the iny instruction}", "what does {iny|the iny instruction} {mean|stand for}",
   "tell me about {iny|the iny instruction}", "how does {iny|the iny instruction} work", "how do i increment y", "how do i add 1 to y"],
  "INY adds 1 to the Y register. It affects the n and z flags.")
F(["what does {jmp|the jmp instruction|the jmp opcode} do", "what is {jmp|the jmp instruction|the jmp opcode}",
   "{jmp|65816 jmp|the jmp} {instruction|opcode}", "explain {jmp|the jmp instruction}", "what does {jmp|the jmp instruction} {mean|stand for}",
   "tell me about {jmp|the jmp instruction}", "how does {jmp|the jmp instruction} work", "how do i jump in assembly"],
  "JMP stands for jump. It jumps to the address given, and does not affect any flags.")
F(["what does {jml|the jml instruction|the jml opcode} do", "what is {jml|the jml instruction|the jml opcode}",
   "{jml|65816 jml|the jml} {instruction|opcode}", "explain {jml|the jml instruction}", "what does {jml|the jml instruction} {mean|stand for}",
   "tell me about {jml|the jml instruction}", "how does {jml|the jml instruction} work", "how do i jump to any bank", "how do i do a long jump"],
  "JML stands for jump long. It is a JMP with a 24 bit address, so it can jump to any bank.")
F(["what does {jsr|the jsr instruction|the jsr opcode} do", "what is {jsr|the jsr instruction|the jsr opcode}",
   "{jsr|65816 jsr|the jsr} {instruction|opcode}", "explain {jsr|the jsr instruction}", "what does {jsr|the jsr instruction} {mean|stand for}",
   "tell me about {jsr|the jsr instruction}", "how does {jsr|the jsr instruction} work", "how do i call a subroutine"],
  "JSR stands for jump to subroutine. It pushes the return address as 2 bytes, and jumps within the current bank.")
F(["what does {jsl|the jsl instruction|the jsl opcode} do", "what is {jsl|the jsl instruction|the jsl opcode}",
   "{jsl|65816 jsl|the jsl} {instruction|opcode}", "explain {jsl|the jsl instruction}", "what does {jsl|the jsl instruction} {mean|stand for}",
   "tell me about {jsl|the jsl instruction}", "how does {jsl|the jsl instruction} work", "how do i call a subroutine in another bank",
   "how do i do a long call"],
  "JSL stands for jump to subroutine long. It pushes the program bank and the return address, 3 bytes, and jumps to a 24 bit address.")
F(["what does {lda|the lda instruction|the lda opcode} do", "what is {lda|the lda instruction|the lda opcode}",
   "{lda|65816 lda|the lda} {instruction|opcode}", "explain {lda|the lda instruction}", "what does {lda|the lda instruction} {mean|stand for}",
   "tell me about {lda|the lda instruction}", "how does {lda|the lda instruction} work", "how do i load the accumulator"],
  "LDA stands for load accumulator. It copies memory to the accumulator, and affects the n and z flags.")
F(["what does {ldx|the ldx instruction|the ldx opcode} do", "what is {ldx|the ldx instruction|the ldx opcode}",
   "{ldx|65816 ldx|the ldx} {instruction|opcode}", "explain {ldx|the ldx instruction}", "what does {ldx|the ldx instruction} {mean|stand for}",
   "tell me about {ldx|the ldx instruction}", "how does {ldx|the ldx instruction} work", "how do i load x", "how do i load the x register"],
  "LDX stands for load X register. It copies memory to the X register, and affects the n and z flags.")
F(["what does {ldy|the ldy instruction|the ldy opcode} do", "what is {ldy|the ldy instruction|the ldy opcode}",
   "{ldy|65816 ldy|the ldy} {instruction|opcode}", "explain {ldy|the ldy instruction}", "what does {ldy|the ldy instruction} {mean|stand for}",
   "tell me about {ldy|the ldy instruction}", "how does {ldy|the ldy instruction} work", "how do i load y", "how do i load the y register"],
  "LDY stands for load Y register. It copies memory to the Y register, and affects the n and z flags.")
F(["what does {lsr|the lsr instruction|the lsr opcode} do", "what is {lsr|the lsr instruction|the lsr opcode}",
   "{lsr|65816 lsr|the lsr} {instruction|opcode}", "explain {lsr|the lsr instruction}", "what does {lsr|the lsr instruction} {mean|stand for}",
   "tell me about {lsr|the lsr instruction}", "how does {lsr|the lsr instruction} work", "how do i shift right in assembly"],
  "LSR stands for logical shift right. It shifts the bits right by one, with a zero into the high bit and the low bit into the carry.")
F(["what does {mvn|the mvn instruction|the mvn opcode} do", "what is {mvn|the mvn instruction|the mvn opcode}",
   "{mvn|65816 mvn|the mvn} {instruction|opcode}", "explain {mvn|the mvn instruction}", "what does {mvn|the mvn instruction} {mean|stand for}",
   "tell me about {mvn|the mvn instruction}", "how does {mvn|the mvn instruction} work", "how do i copy memory on the 65816",
   "how do i copy a block of memory"],
  "MVN stands for move memory negative. It copies a block of memory, and X and Y point to the start of the block and count up.")
F(["what does the mvp {instruction|opcode} do", "what is the mvp {instruction|opcode}", "{mvp|65816 mvp|the mvp} {instruction|opcode}",
   "explain the mvp {instruction|opcode}", "what does the mvp {instruction|opcode} {mean|stand for}", "tell me about the mvp {instruction|opcode}",
   "{how does the mvp instruction work|mvp in 65816 assembly|what does mvp do in assembly}"],
  "MVP stands for move memory positive. It copies a block of memory, and X and Y point to the end of the block and count down.")
F(["what does the nop {instruction|opcode} do", "what is the nop {instruction|opcode}", "{nop|65816 nop|the nop} {instruction|opcode}",
   "explain the nop {instruction|opcode}", "what does the nop {instruction|opcode} {mean|stand for}", "tell me about the nop {instruction|opcode}",
   "{how does the nop instruction work|nop in 65816 assembly|what does nop do in assembly}"],
  "NOP stands for no operation. It does nothing for 2 cycles, and affects no flags or registers.")
F(["what does {ora|the ora instruction|the ora opcode} do", "what is {ora|the ora instruction|the ora opcode}",
   "{ora|65816 ora|the ora} {instruction|opcode}", "explain {ora|the ora instruction}", "what does {ora|the ora instruction} {mean|stand for}",
   "tell me about {ora|the ora instruction}", "how does {ora|the ora instruction} work", "how do i set bits in the accumulator",
   "how do i or in assembly"],
  "ORA stands for OR accumulator. It does a bitwise OR of the accumulator with memory, and affects the n and z flags.")
F(["what does the pea {instruction|opcode} do", "what is the pea {instruction|opcode}", "{pea|65816 pea|the pea} {instruction|opcode}",
   "explain the pea {instruction|opcode}", "what does the pea {instruction|opcode} {mean|stand for}", "tell me about the pea {instruction|opcode}",
   "{how does the pea instruction work|pea in 65816 assembly|what does pea do in assembly}"],
  "PEA stands for push effective address. It pushes a 16 bit value from the instruction itself onto the stack.")
F(["what does {pei|the pei instruction|the pei opcode} do", "what is {pei|the pei instruction|the pei opcode}",
   "{pei|65816 pei|the pei} {instruction|opcode}", "explain {pei|the pei instruction}", "what does {pei|the pei instruction} {mean|stand for}",
   "tell me about {pei|the pei instruction}", "how does {pei|the pei instruction} work", "how do i push a direct page value"],
  "PEI stands for push effective indirect address. It pushes a 16 bit value from the direct page onto the stack.")
F(["what does the per {instruction|opcode} do", "what is the per {instruction|opcode}", "{per|65816 per|the per} {instruction|opcode}",
   "explain the per {instruction|opcode}", "what does the per {instruction|opcode} {mean|stand for}", "tell me about the per {instruction|opcode}",
   "{how does the per instruction work|per in 65816 assembly|what does per do in assembly}"],
  "PER stands for push effective relative address. It adds a 16 bit value to the address of the next instruction and pushes the result.")
F(["what does {pha|the pha instruction|the pha opcode} do", "what is {pha|the pha instruction|the pha opcode}",
   "{pha|65816 pha|the pha} {instruction|opcode}", "explain {pha|the pha instruction}", "what does {pha|the pha instruction} {mean|stand for}",
   "tell me about {pha|the pha instruction}", "how does {pha|the pha instruction} work", "how do i push the accumulator",
   "how do i save the accumulator"],
  "PHA pushes the accumulator onto the stack. It pushes 1 byte when the m flag is 1, and 2 bytes when it is 0.")
F(["what does {phb|the phb instruction|the phb opcode} do", "what is {phb|the phb instruction|the phb opcode}",
   "{phb|65816 phb|the phb} {instruction|opcode}", "explain {phb|the phb instruction}", "what does {phb|the phb instruction} {mean|stand for}",
   "tell me about {phb|the phb instruction}", "how does {phb|the phb instruction} work", "how do i push the data bank",
   "how do i save the data bank register"],
  "PHB pushes the data bank register onto the stack. It pushes 1 byte.")
F(["what does the phd {instruction|opcode} do", "what is the phd {instruction|opcode}", "{phd|65816 phd|the phd} {instruction|opcode}",
   "explain the phd {instruction|opcode}", "what does the phd {instruction|opcode} {mean|stand for}", "tell me about the phd {instruction|opcode}",
   "{how does the phd instruction work|phd in 65816 assembly|what does phd do in assembly}", "how do i push the direct register"],
  "PHD pushes the direct register onto the stack. It pushes 2 bytes.")
F(["what does {phk|the phk instruction|the phk opcode} do", "what is {phk|the phk instruction|the phk opcode}",
   "{phk|65816 phk|the phk} {instruction|opcode}", "explain {phk|the phk instruction}", "what does {phk|the phk instruction} {mean|stand for}",
   "tell me about {phk|the phk instruction}", "how does {phk|the phk instruction} work", "how do i push the program bank"],
  "PHK pushes the program bank register onto the stack. It pushes 1 byte.")
F(["what does the php {instruction|opcode} do", "what is the php {instruction|opcode}", "{php|65816 php|the php} {instruction|opcode}",
   "explain the php {instruction|opcode}", "what does the php {instruction|opcode} {mean|stand for}", "tell me about the php {instruction|opcode}",
   "{how does the php instruction work|php in 65816 assembly|what does php do in assembly}", "how do i push the flags"],
  "PHP pushes the processor status register P onto the stack. It pushes 1 byte.")
F(["what does {phx|the phx instruction|the phx opcode} do", "what is {phx|the phx instruction|the phx opcode}",
   "{phx|65816 phx|the phx} {instruction|opcode}", "explain {phx|the phx instruction}", "what does {phx|the phx instruction} {mean|stand for}",
   "tell me about {phx|the phx instruction}", "how does {phx|the phx instruction} work", "how do i push x", "how do i save the x register"],
  "PHX pushes the X register onto the stack. It pushes 1 byte when the x flag is 1, and 2 bytes when it is 0.")
F(["what does {phy|the phy instruction|the phy opcode} do", "what is {phy|the phy instruction|the phy opcode}",
   "{phy|65816 phy|the phy} {instruction|opcode}", "explain {phy|the phy instruction}", "what does {phy|the phy instruction} {mean|stand for}",
   "tell me about {phy|the phy instruction}", "how does {phy|the phy instruction} work", "how do i push y", "how do i save the y register"],
  "PHY pushes the Y register onto the stack. It pushes 1 byte when the x flag is 1, and 2 bytes when it is 0.")
F(["what does the pla {instruction|opcode} do", "what is the pla {instruction|opcode}", "{pla|65816 pla|the pla} {instruction|opcode}",
   "explain the pla {instruction|opcode}", "what does the pla {instruction|opcode} {mean|stand for}", "tell me about the pla {instruction|opcode}",
   "{how does the pla instruction work|pla in 65816 assembly|what does pla do in assembly}", "how do i pull the accumulator"],
  "PLA pulls the accumulator from the stack. It affects the n and z flags.")
F(["what does {plb|the plb instruction|the plb opcode} do", "what is {plb|the plb instruction|the plb opcode}",
   "{plb|65816 plb|the plb} {instruction|opcode}", "explain {plb|the plb instruction}", "what does {plb|the plb instruction} {mean|stand for}",
   "tell me about {plb|the plb instruction}", "how does {plb|the plb instruction} work", "how do i pull the data bank"],
  "PLB pulls the data bank register from the stack. It affects the n and z flags.")
F(["what does {pld|the pld instruction|the pld opcode} do", "what is {pld|the pld instruction|the pld opcode}",
   "{pld|65816 pld|the pld} {instruction|opcode}", "explain {pld|the pld instruction}", "what does {pld|the pld instruction} {mean|stand for}",
   "tell me about {pld|the pld instruction}", "how does {pld|the pld instruction} work", "how do i pull the direct register"],
  "PLD pulls the direct register from the stack, which is 2 bytes. It affects the n and z flags.")
F(["what does {plp|the plp instruction|the plp opcode} do", "what is {plp|the plp instruction|the plp opcode}",
   "{plp|65816 plp|the plp} {instruction|opcode}", "explain {plp|the plp instruction}", "what does {plp|the plp instruction} {mean|stand for}",
   "tell me about {plp|the plp instruction}", "how does {plp|the plp instruction} work", "how do i pull the flags", "how do i restore the flags"],
  "PLP pulls the processor status register P from the stack. So it sets all the flags.")
F(["what does {plx|the plx instruction|the plx opcode} do", "what is {plx|the plx instruction|the plx opcode}",
   "{plx|65816 plx|the plx} {instruction|opcode}", "explain {plx|the plx instruction}", "what does {plx|the plx instruction} {mean|stand for}",
   "tell me about {plx|the plx instruction}", "how does {plx|the plx instruction} work", "how do i pull x", "how do i restore the x register"],
  "PLX pulls the X register from the stack. It affects the n and z flags.")
F(["what does {ply|the ply instruction|the ply opcode} do", "what is {ply|the ply instruction|the ply opcode}",
   "{ply|65816 ply|the ply} {instruction|opcode}", "explain {ply|the ply instruction}", "what does {ply|the ply instruction} {mean|stand for}",
   "tell me about {ply|the ply instruction}", "how does {ply|the ply instruction} work", "how do i pull y", "how do i restore the y register"],
  "PLY pulls the Y register from the stack. It affects the n and z flags.")
F(["what does the rep {instruction|opcode} do", "what is the rep {instruction|opcode}", "{rep|65816 rep|the rep} {instruction|opcode}",
   "explain the rep {instruction|opcode}", "what does the rep {instruction|opcode} {mean|stand for}", "tell me about the rep {instruction|opcode}",
   "{how does the rep instruction work|rep in 65816 assembly|what does rep do in assembly}"],
  "REP stands for reset processor status bits. It clears the bits of P that are ones in its operand.")
F(["what does {rol|the rol instruction|the rol opcode} do", "what is {rol|the rol instruction|the rol opcode}",
   "{rol|65816 rol|the rol} {instruction|opcode}", "explain {rol|the rol instruction}", "what does {rol|the rol instruction} {mean|stand for}",
   "tell me about {rol|the rol instruction}", "how does {rol|the rol instruction} work", "how do i rotate left"],
  "ROL stands for rotate left. It shifts the bits left by one, with the carry into the low bit and the high bit into the carry.")
F(["what does {ror|the ror instruction|the ror opcode} do", "what is {ror|the ror instruction|the ror opcode}",
   "{ror|65816 ror|the ror} {instruction|opcode}", "explain {ror|the ror instruction}", "what does {ror|the ror instruction} {mean|stand for}",
   "tell me about {ror|the ror instruction}", "how does {ror|the ror instruction} work", "how do i rotate right"],
  "ROR stands for rotate right. It shifts the bits right by one, with the carry into the high bit and the low bit into the carry.")
F(["what does {rti|the rti instruction|the rti opcode} do", "what is {rti|the rti instruction|the rti opcode}",
   "{rti|65816 rti|the rti} {instruction|opcode}", "explain {rti|the rti instruction}", "what does {rti|the rti instruction} {mean|stand for}",
   "tell me about {rti|the rti instruction}", "how does {rti|the rti instruction} work", "how do i return from an interrupt"],
  "RTI stands for return from interrupt. It pulls P and the program counter from the stack, and in native mode the program bank too.")
F(["what does {rtl|the rtl instruction|the rtl opcode} do", "what is {rtl|the rtl instruction|the rtl opcode}",
   "{rtl|65816 rtl|the rtl} {instruction|opcode}", "explain {rtl|the rtl instruction}", "what does {rtl|the rtl instruction} {mean|stand for}",
   "tell me about {rtl|the rtl instruction}", "how does {rtl|the rtl instruction} work", "how do i return from a long call",
   "how do i return from a jsl"],
  "RTL stands for return from subroutine long. It pulls the program counter and the program bank, and returns from a JSL.")
F(["what does {rts|the rts instruction|the rts opcode} do", "what is {rts|the rts instruction|the rts opcode}",
   "{rts|65816 rts|the rts} {instruction|opcode}", "explain {rts|the rts instruction}", "what does {rts|the rts instruction} {mean|stand for}",
   "tell me about {rts|the rts instruction}", "how does {rts|the rts instruction} work", "how do i return from a subroutine",
   "how do i return from a jsr"],
  "RTS stands for return from subroutine. It pulls the program counter from the stack, adds 1 and returns from a JSR.")
F(["what does {sbc|the sbc instruction|the sbc opcode} do", "what is {sbc|the sbc instruction|the sbc opcode}",
   "{sbc|65816 sbc|the sbc} {instruction|opcode}", "explain {sbc|the sbc instruction}", "what does {sbc|the sbc instruction} {mean|stand for}",
   "tell me about {sbc|the sbc instruction}", "how does {sbc|the sbc instruction} work", "how do i subtract on the 65816",
   "how do i subtract two numbers in assembly"],
  "SBC stands for subtract with carry. It subtracts memory from the accumulator, and affects the n, v, z and c flags.")
F(["what does the sec {instruction|opcode} do", "what is the sec {instruction|opcode}", "{sec|65816 sec|the sec} {instruction|opcode}",
   "explain the sec {instruction|opcode}", "what does the sec {instruction|opcode} {mean|stand for}", "tell me about the sec {instruction|opcode}",
   "{how does the sec instruction work|sec in 65816 assembly|what does sec do in assembly}", "how do i set the carry {flag|}"],
  "SEC stands for set carry. It sets the c flag to 1.")
F(["what does the sed {instruction|opcode} do", "what is the sed {instruction|opcode}", "{sed|65816 sed|the sed} {instruction|opcode}",
   "explain the sed {instruction|opcode}", "what does the sed {instruction|opcode} {mean|stand for}", "tell me about the sed {instruction|opcode}",
   "{how does the sed instruction work|sed in 65816 assembly|what does sed do in assembly}", "how do i set the decimal flag"],
  "SED stands for set decimal mode. It sets the d flag to 1.")
F(["what does {sei|the sei instruction|the sei opcode} do", "what is {sei|the sei instruction|the sei opcode}",
   "{sei|65816 sei|the sei} {instruction|opcode}", "explain {sei|the sei instruction}", "what does {sei|the sei instruction} {mean|stand for}",
   "tell me about {sei|the sei instruction}", "how does {sei|the sei instruction} work", "how do i disable interrupts", "how do i turn off interrupts"],
  "SEI stands for set interrupt disable. It sets the i flag to 1, so IRQ interrupts are disabled.")
F(["what does the sep {instruction|opcode} do", "what is the sep {instruction|opcode}", "{sep|65816 sep|the sep} {instruction|opcode}",
   "explain the sep {instruction|opcode}", "what does the sep {instruction|opcode} {mean|stand for}", "tell me about the sep {instruction|opcode}",
   "{how does the sep instruction work|sep in 65816 assembly|what does sep do in assembly}"],
  "SEP stands for set processor status bits. It sets the bits of P that are ones in its operand.")
F(["what does {sta|the sta instruction|the sta opcode} do", "what is {sta|the sta instruction|the sta opcode}",
   "{sta|65816 sta|the sta} {instruction|opcode}", "explain {sta|the sta instruction}", "what does {sta|the sta instruction} {mean|stand for}",
   "tell me about {sta|the sta instruction}", "how does {sta|the sta instruction} work", "how do i store the accumulator"],
  "STA stands for store accumulator. It copies the accumulator to memory, and does not affect any flags.")
F(["what does {stp|the stp instruction|the stp opcode} do", "what is {stp|the stp instruction|the stp opcode}",
   "{stp|65816 stp|the stp} {instruction|opcode}", "explain {stp|the stp instruction}", "what does {stp|the stp instruction} {mean|stand for}",
   "tell me about {stp|the stp instruction}", "how does {stp|the stp instruction} work", "how do i stop the cpu"],
  "STP stands for stop the clock. It shuts the 65C816 down in a low power state until a reset.")
F(["what does {stx|the stx instruction|the stx opcode} do", "what is {stx|the stx instruction|the stx opcode}",
   "{stx|65816 stx|the stx} {instruction|opcode}", "explain {stx|the stx instruction}", "what does {stx|the stx instruction} {mean|stand for}",
   "tell me about {stx|the stx instruction}", "how does {stx|the stx instruction} work", "how do i store x"],
  "STX stands for store X register. It copies the X register to memory, and does not affect any flags.")
F(["what does {sty|the sty instruction|the sty opcode} do", "what is {sty|the sty instruction|the sty opcode}",
   "{sty|65816 sty|the sty} {instruction|opcode}", "explain {sty|the sty instruction}", "what does {sty|the sty instruction} {mean|stand for}",
   "tell me about {sty|the sty instruction}", "how does {sty|the sty instruction} work", "how do i store y"],
  "STY stands for store Y register. It copies the Y register to memory, and does not affect any flags.")
F(["what does {stz|the stz instruction|the stz opcode} do", "what is {stz|the stz instruction|the stz opcode}",
   "{stz|65816 stz|the stz} {instruction|opcode}", "explain {stz|the stz instruction}", "what does {stz|the stz instruction} {mean|stand for}",
   "tell me about {stz|the stz instruction}", "how does {stz|the stz instruction} work", "how do i store zero", "how do i clear a byte of memory"],
  "STZ stands for store zero. It writes a zero to memory, and does not affect any registers or flags.")
F(["what does the tax {instruction|opcode} do", "what is the tax {instruction|opcode}", "{tax|65816 tax|the tax} {instruction|opcode}",
   "explain the tax {instruction|opcode}", "what does the tax {instruction|opcode} {mean|stand for}", "tell me about the tax {instruction|opcode}",
   "{how does the tax instruction work|tax in 65816 assembly|what does tax do in assembly}"],
  "TAX copies the accumulator to the X register. It affects the n and z flags.")
F(["what does {tay|the tay instruction|the tay opcode} do", "what is {tay|the tay instruction|the tay opcode}",
   "{tay|65816 tay|the tay} {instruction|opcode}", "explain {tay|the tay instruction}", "what does {tay|the tay instruction} {mean|stand for}",
   "tell me about {tay|the tay instruction}", "how does {tay|the tay instruction} work", "how do i copy a to y"],
  "TAY copies the accumulator to the Y register. It affects the n and z flags.")
F(["what does {tcd|the tcd instruction|the tcd opcode} do", "what is {tcd|the tcd instruction|the tcd opcode}",
   "{tcd|65816 tcd|the tcd} {instruction|opcode}", "explain {tcd|the tcd instruction}", "what does {tcd|the tcd instruction} {mean|stand for}",
   "tell me about {tcd|the tcd instruction}", "how does {tcd|the tcd instruction} work"],
  "TCD copies the 16 bit accumulator C to the direct register D. It affects the n and z flags.")
F(["what does {tcs|the tcs instruction|the tcs opcode} do", "what is {tcs|the tcs instruction|the tcs opcode}",
   "{tcs|65816 tcs|the tcs} {instruction|opcode}", "explain {tcs|the tcs instruction}", "what does {tcs|the tcs instruction} {mean|stand for}",
   "tell me about {tcs|the tcs instruction}", "how does {tcs|the tcs instruction} work", "how do i set the stack pointer"],
  "TCS copies the 16 bit accumulator C to the stack pointer. It does not affect any flags.")
F(["what does {tdc|the tdc instruction|the tdc opcode} do", "what is {tdc|the tdc instruction|the tdc opcode}",
   "{tdc|65816 tdc|the tdc} {instruction|opcode}", "explain {tdc|the tdc instruction}", "what does {tdc|the tdc instruction} {mean|stand for}",
   "tell me about {tdc|the tdc instruction}", "how does {tdc|the tdc instruction} work", "how do i read the direct register"],
  "TDC copies the direct register D to the 16 bit accumulator C. It affects the n and z flags.")
F(["what does {trb|the trb instruction|the trb opcode} do", "what is {trb|the trb instruction|the trb opcode}",
   "{trb|65816 trb|the trb} {instruction|opcode}", "explain {trb|the trb instruction}", "what does {trb|the trb instruction} {mean|stand for}",
   "tell me about {trb|the trb instruction}", "how does {trb|the trb instruction} work", "how do i clear bits in memory"],
  "TRB stands for test and reset bits. It clears the bits of memory that are ones in the accumulator, and affects the z flag.")
F(["what does {tsb|the tsb instruction|the tsb opcode} do", "what is {tsb|the tsb instruction|the tsb opcode}",
   "{tsb|65816 tsb|the tsb} {instruction|opcode}", "explain {tsb|the tsb instruction}", "what does {tsb|the tsb instruction} {mean|stand for}",
   "tell me about {tsb|the tsb instruction}", "how does {tsb|the tsb instruction} work", "how do i set bits in memory"],
  "TSB stands for test and set bits. It sets the bits of memory that are ones in the accumulator, and affects the z flag.")
F(["what does {tsc|the tsc instruction|the tsc opcode} do", "what is {tsc|the tsc instruction|the tsc opcode}",
   "{tsc|65816 tsc|the tsc} {instruction|opcode}", "explain {tsc|the tsc instruction}", "what does {tsc|the tsc instruction} {mean|stand for}",
   "tell me about {tsc|the tsc instruction}", "how does {tsc|the tsc instruction} work", "how do i read the stack pointer"],
  "TSC copies the stack pointer to the 16 bit accumulator C. It affects the n and z flags.")
F(["what does {tsx|the tsx instruction|the tsx opcode} do", "what is {tsx|the tsx instruction|the tsx opcode}",
   "{tsx|65816 tsx|the tsx} {instruction|opcode}", "explain {tsx|the tsx instruction}", "what does {tsx|the tsx instruction} {mean|stand for}",
   "tell me about {tsx|the tsx instruction}", "how does {tsx|the tsx instruction} work", "how do i copy the stack pointer to x"],
  "TSX copies the stack pointer to the X register. It affects the n and z flags.")
F(["what does {txa|the txa instruction|the txa opcode} do", "what is {txa|the txa instruction|the txa opcode}",
   "{txa|65816 txa|the txa} {instruction|opcode}", "explain {txa|the txa instruction}", "what does {txa|the txa instruction} {mean|stand for}",
   "tell me about {txa|the txa instruction}", "how does {txa|the txa instruction} work", "how do i copy x to a"],
  "TXA copies the X register to the accumulator. It affects the n and z flags.")
F(["what does {txs|the txs instruction|the txs opcode} do", "what is {txs|the txs instruction|the txs opcode}",
   "{txs|65816 txs|the txs} {instruction|opcode}", "explain {txs|the txs instruction}", "what does {txs|the txs instruction} {mean|stand for}",
   "tell me about {txs|the txs instruction}", "how does {txs|the txs instruction} work", "how do i copy x to the stack pointer"],
  "TXS copies the X register to the stack pointer. It does not affect any flags.")
F(["what does {txy|the txy instruction|the txy opcode} do", "what is {txy|the txy instruction|the txy opcode}",
   "{txy|65816 txy|the txy} {instruction|opcode}", "explain {txy|the txy instruction}", "what does {txy|the txy instruction} {mean|stand for}",
   "tell me about {txy|the txy instruction}", "how does {txy|the txy instruction} work", "how do i copy x to y"],
  "TXY copies the X register to the Y register. It affects the n and z flags.")
F(["what does {tya|the tya instruction|the tya opcode} do", "what is {tya|the tya instruction|the tya opcode}",
   "{tya|65816 tya|the tya} {instruction|opcode}", "explain {tya|the tya instruction}", "what does {tya|the tya instruction} {mean|stand for}",
   "tell me about {tya|the tya instruction}", "how does {tya|the tya instruction} work", "how do i copy y to a"],
  "TYA copies the Y register to the accumulator. It affects the n and z flags.")
F(["what does {tyx|the tyx instruction|the tyx opcode} do", "what is {tyx|the tyx instruction|the tyx opcode}",
   "{tyx|65816 tyx|the tyx} {instruction|opcode}", "explain {tyx|the tyx instruction}", "what does {tyx|the tyx instruction} {mean|stand for}",
   "tell me about {tyx|the tyx instruction}", "how does {tyx|the tyx instruction} work", "how do i copy y to x"],
  "TYX copies the Y register to the X register. It affects the n and z flags.")
F(["what does the wai {instruction|opcode} do", "what is the wai {instruction|opcode}", "{wai|65816 wai|the wai} {instruction|opcode}",
   "explain the wai {instruction|opcode}", "what does the wai {instruction|opcode} {mean|stand for}", "tell me about the wai {instruction|opcode}",
   "{how does the wai instruction work|wai in 65816 assembly|what does wai do in assembly}"],
  "WAI stands for wait for interrupt. It puts the 65C816 in a low power sleep until a hardware interrupt occurs.")
F(["what does {wdm|the wdm instruction|the wdm opcode} do", "what is {wdm|the wdm instruction|the wdm opcode}",
   "{wdm|65816 wdm|the wdm} {instruction|opcode}", "explain {wdm|the wdm instruction}", "what does {wdm|the wdm instruction} {mean|stand for}",
   "tell me about {wdm|the wdm instruction}", "how does {wdm|the wdm instruction} work", "why is there a wdm opcode"],
  "WDM is reserved for future use and acts like a 2 byte NOP. The letters are the initials of Bill Mensch.")
F(["what does {xba|the xba instruction|the xba opcode} do", "what is {xba|the xba instruction|the xba opcode}",
   "{xba|65816 xba|the xba} {instruction|opcode}", "explain {xba|the xba instruction}", "what does {xba|the xba instruction} {mean|stand for}",
   "tell me about {xba|the xba instruction}", "how does {xba|the xba instruction} work", "how do i swap the bytes of the accumulator",
   "how do i get the high byte of the accumulator"],
  "XBA stands for exchange B and A. It swaps the high byte and the low byte of the accumulator.")
F(["what does {xce|the xce instruction|the xce opcode} do", "what is {xce|the xce instruction|the xce opcode}",
   "{xce|65816 xce|the xce} {instruction|opcode}", "explain {xce|the xce instruction}", "what does {xce|the xce instruction} {mean|stand for}",
   "tell me about {xce|the xce instruction}", "how does {xce|the xce instruction} work"],
  "XCE stands for exchange carry and emulation. It swaps the c flag and the e flag, and that is how the mode is changed.")

# ---- more about some instructions --------------------------------------------
F(["how does adc use the carry", "what is the formula for adc", "does adc add the carry", "do i need clc before adc", "why clc before adc",
   "what does adc add"],
  "ADC gives the accumulator plus the data plus the carry. So clear the carry with CLC to add just the two numbers.")
F(["how does sbc use the carry", "what is the formula for sbc", "does sbc use the carry", "do i need sec before sbc", "why sec before sbc",
   "what does sbc subtract"],
  "When the carry is 1, SBC gives the accumulator minus the data. When the carry is 0 it subtracts one more.")
F(["what does cmp do to the carry", "what is the carry after cmp", "how do i test greater or equal", "how do i test less than in assembly",
   "what does the carry mean after a compare", "how do i use the carry after cmp"],
  "After CMP the c flag is 1 when the accumulator is greater than or equal to the data, and 0 when it is less.")
F(["what is bge", "what is blt", "what are bge and blt", "what does bge do", "what does blt do", "is there a branch if less than",
   "is there a branch if greater or equal"],
  "In some assemblers BGE is another name for BCS, and BLT is another name for BCC.")
F(["how far can a branch go", "what is the range of a branch", "how far can bne branch", "how many bytes can a branch jump", "what is the branch range",
   "how far can a short branch reach"],
  "A branch can go 128 bytes back or 127 bytes forward, counted from the next instruction.")
F(["what is the difference between jsr and jsl", "should i use jsr or jsl", "what is the difference between rts and rtl", "should i use rts or rtl",
   "which return goes with jsl", "which return goes with jsr", "how many bytes does jsr push"],
  "JSR pushes 2 bytes and is matched with RTS. JSL pushes 3 bytes and is matched with RTL.")
F(["what is the brk signature byte", "how long is the brk instruction", "is brk one byte or two", "how many bytes is brk", "what is a signature byte",
   "what comes after a brk opcode", "does brk skip a byte"],
  "BRK is really a two byte instruction. The byte after the opcode is a signature byte, and RTI returns past it.")
F(["how do i use mvn", "how do i set up mvn", "what registers does mvn use", "what goes in a x and y for mvn", "how do i set up a block move",
   "what registers does mvp use", "how do i use mvp"],
  "Put the number of bytes minus 1 in the accumulator, the source address in X and the destination address in Y.")
F(["what do the transfer instructions do", "how are the transfer instructions named", "what does the t in tax mean",
   "how do i copy one register to another", "how do transfer opcodes work", "which transfer instructions are there"],
  "A transfer instruction copies one register to another. The second letter is the register it copies from, and the third is the one it copies to.")

# ---- addressing modes --------------------------------------------------------
F(["what is {immediate addressing|immediate mode|the immediate addressing mode}", "how does immediate addressing work",
   "how is immediate addressing written", "explain immediate addressing", "immediate {addressing|addressing mode}"],
  "Immediate addressing puts the data in the instruction itself. It is written with a number sign before the value.")
F(["what is {absolute addressing|absolute mode|the absolute addressing mode}", "how does absolute addressing work",
   "how is absolute addressing written", "explain absolute addressing", "absolute {addressing|addressing mode}"],
  "Absolute addressing has a 16 bit address in the instruction, and the data bank register gives the bank. The instruction is 3 bytes long.")
F(["what is {absolute long addressing|absolute long mode|the absolute long addressing mode}", "how does absolute long addressing work",
   "how is absolute long addressing written", "explain absolute long addressing", "absolute long {addressing|addressing mode}",
   "what is {long addressing|long mode|the long addressing mode}"],
  "Absolute long addressing has a full 24 bit address in the instruction. The instruction is 4 bytes long.")
F(["what is {direct page addressing|direct page mode|the direct page addressing mode}", "how does direct page addressing work",
   "how is direct page addressing written", "explain direct page addressing", "direct page {addressing|addressing mode}",
   "what is {direct addressing|direct mode|the direct addressing mode}", "what is {zero page addressing|zero page mode|the zero page addressing mode}"],
  "Direct addressing has an 8 bit address that is added to the D register. The data is always in bank 0.")
F(["what is {direct indirect addressing|direct indirect mode|the direct indirect addressing mode}", "how does direct indirect addressing work",
   "how is direct indirect addressing written", "explain direct indirect addressing", "direct indirect {addressing|addressing mode}",
   "what is {direct page indirect addressing|direct page indirect mode|the direct page indirect addressing mode}"],
  "Direct indirect addressing reads a 16 bit pointer from the direct page. It is written with the address in round brackets.")
F(["what is {direct indirect long addressing|direct indirect long mode|the direct indirect long addressing mode}",
   "how does direct indirect long addressing work", "how is direct indirect long addressing written", "explain direct indirect long addressing",
   "direct indirect long {addressing|addressing mode}",
   "what is {direct page indirect long addressing|direct page indirect long mode|the direct page indirect long addressing mode}",
   "what is {indirect long addressing|indirect long mode|the indirect long addressing mode}"],
  "Direct indirect long addressing reads a 24 bit pointer from the direct page. It is written with the address in square brackets.")
F(["what is {absolute indexed x addressing|absolute indexed x mode|the absolute indexed x addressing mode}",
   "how does absolute indexed x addressing work", "how is absolute indexed x addressing written", "explain absolute indexed x addressing",
   "absolute indexed x {addressing|addressing mode}", "what is {absolute x addressing|absolute x mode|the absolute x addressing mode}",
   "what is {absolute indexed addressing|absolute indexed mode|the absolute indexed addressing mode}"],
  "Absolute indexed X addressing adds the X register to a 16 bit address. It is written as the address, a comma and X.")
F(["what is {absolute indexed y addressing|absolute indexed y mode|the absolute indexed y addressing mode}",
   "how does absolute indexed y addressing work", "how is absolute indexed y addressing written", "explain absolute indexed y addressing",
   "absolute indexed y {addressing|addressing mode}", "what is {absolute y addressing|absolute y mode|the absolute y addressing mode}"],
  "Absolute indexed Y addressing adds the Y register to a 16 bit address. It is written as the address, a comma and Y.")
F(["what is {absolute long indexed addressing|absolute long indexed mode|the absolute long indexed addressing mode}",
   "how does absolute long indexed addressing work", "how is absolute long indexed addressing written", "explain absolute long indexed addressing",
   "absolute long indexed {addressing|addressing mode}",
   "what is {absolute long indexed x addressing|absolute long indexed x mode|the absolute long indexed x addressing mode}",
   "what is {long indexed addressing|long indexed mode|the long indexed addressing mode}",
   "what is {long x addressing|long x mode|the long x addressing mode}"],
  "Absolute long indexed addressing adds the X register to a 24 bit address. The instruction is 4 bytes long.")
F(["what is {direct indexed addressing|direct indexed mode|the direct indexed addressing mode}", "how does direct indexed addressing work",
   "how is direct indexed addressing written", "explain direct indexed addressing", "direct indexed {addressing|addressing mode}",
   "what is {direct page indexed addressing|direct page indexed mode|the direct page indexed addressing mode}",
   "what is {direct x addressing|direct x mode|the direct x addressing mode}",
   "what is {direct y addressing|direct y mode|the direct y addressing mode}"],
  "Direct indexed addressing adds the X or Y register to a direct page address. The data is always in bank 0.")
F(["what is {direct indexed indirect addressing|direct indexed indirect mode|the direct indexed indirect addressing mode}",
   "how does direct indexed indirect addressing work", "how is direct indexed indirect addressing written",
   "explain direct indexed indirect addressing", "direct indexed indirect {addressing|addressing mode}",
   "what is {indexed indirect addressing|indexed indirect mode|the indexed indirect addressing mode}",
   "what is {indirect x addressing|indirect x mode|the indirect x addressing mode}"],
  "Direct indexed indirect addressing adds X to a direct page address and reads a 16 bit pointer there. It is also called indirect X addressing.")
F(["what is {direct indirect indexed addressing|direct indirect indexed mode|the direct indirect indexed addressing mode}",
   "how does direct indirect indexed addressing work", "how is direct indirect indexed addressing written",
   "explain direct indirect indexed addressing", "direct indirect indexed {addressing|addressing mode}",
   "what is {indirect indexed addressing|indirect indexed mode|the indirect indexed addressing mode}",
   "what is {indirect y addressing|indirect y mode|the indirect y addressing mode}"],
  "Direct indirect indexed addressing reads a 16 bit pointer from the direct page and then adds Y. It is also called indirect Y addressing.")
F(["what is {direct indirect long indexed addressing|direct indirect long indexed mode|the direct indirect long indexed addressing mode}",
   "how does direct indirect long indexed addressing work", "how is direct indirect long indexed addressing written",
   "explain direct indirect long indexed addressing", "direct indirect long indexed {addressing|addressing mode}",
   "what is {indirect long indexed addressing|indirect long indexed mode|the indirect long indexed addressing mode}",
   "what is {indirect long y addressing|indirect long y mode|the indirect long y addressing mode}"],
  "Direct indirect long indexed addressing reads a 24 bit pointer from the direct page and then adds Y to it.")
F(["what is {stack relative addressing|stack relative mode|the stack relative addressing mode}", "how does stack relative addressing work",
   "how is stack relative addressing written", "explain stack relative addressing", "stack relative {addressing|addressing mode}",
   "what is {stack s addressing|stack s mode|the stack s addressing mode}", "how do i read a value on the stack"],
  "Stack relative addressing adds an 8 bit value to the stack pointer to find the data. It is written as the value, a comma and S.")
F(["what is {stack relative indirect indexed addressing|stack relative indirect indexed mode|the stack relative indirect indexed addressing mode}",
   "how does stack relative indirect indexed addressing work", "how is stack relative indirect indexed addressing written",
   "explain stack relative indirect indexed addressing", "stack relative indirect indexed {addressing|addressing mode}",
   "what is {stack indirect indexed addressing|stack indirect indexed mode|the stack indirect indexed addressing mode}"],
  "Stack relative indirect indexed addressing adds a value to the stack pointer, reads a 16 bit pointer there and then adds Y.")
F(["what is {accumulator addressing|accumulator mode|the accumulator addressing mode}", "how does accumulator addressing work",
   "how is accumulator addressing written", "explain accumulator addressing", "accumulator {addressing|addressing mode}"],
  "Accumulator addressing means the instruction works on the accumulator and not on memory. ASL, DEC, INC, LSR, ROL and ROR have it.")
F(["what is {implied addressing|implied mode|the implied addressing mode}", "how does implied addressing work", "how is implied addressing written",
   "explain implied addressing", "implied {addressing|addressing mode}"],
  "Implied addressing means the instruction has no operand. CLC is an example.")
F(["what is {relative addressing|relative mode|the relative addressing mode}", "how does relative addressing work",
   "how is relative addressing written", "explain relative addressing", "relative {addressing|addressing mode}",
   "what is {program counter relative addressing|program counter relative mode|the program counter relative addressing mode}"],
  "Relative addressing is used by the branches. The instruction holds a signed 8 bit distance from the next instruction.")
F(["what is {relative long addressing|relative long mode|the relative long addressing mode}", "how does relative long addressing work",
   "how is relative long addressing written", "explain relative long addressing", "relative long {addressing|addressing mode}",
   "what is {program counter relative long addressing|program counter relative long mode|the program counter relative long addressing mode}"],
  "Relative long addressing holds a signed 16 bit distance from the next instruction. BRL uses it.")
F(["what is {absolute indirect addressing|absolute indirect mode|the absolute indirect addressing mode}", "how does absolute indirect addressing work",
   "how is absolute indirect addressing written", "explain absolute indirect addressing", "absolute indirect {addressing|addressing mode}"],
  "Absolute indirect addressing reads a 16 bit pointer from a 16 bit address in bank 0. Only JMP uses it.")
F(["what is {absolute indexed indirect addressing|absolute indexed indirect mode|the absolute indexed indirect addressing mode}",
   "how does absolute indexed indirect addressing work", "how is absolute indexed indirect addressing written",
   "explain absolute indexed indirect addressing", "absolute indexed indirect {addressing|addressing mode}"],
  "Absolute indexed indirect addressing adds X to a 16 bit address and reads a 16 bit pointer there, in the program bank. Only JMP and JSR use it.")
F(["what is {absolute indirect long addressing|absolute indirect long mode|the absolute indirect long addressing mode}",
   "how does absolute indirect long addressing work", "how is absolute indirect long addressing written", "explain absolute indirect long addressing",
   "absolute indirect long {addressing|addressing mode}"],
  "Absolute indirect long addressing reads a 24 bit pointer from a 16 bit address in bank 0. Only JMP uses it, with square brackets.")
F(["what is {block move addressing|block move mode|the block move addressing mode}", "how does block move addressing work",
   "how is block move addressing written", "explain block move addressing", "block move {addressing|addressing mode}",
   "what is {source destination addressing|source destination mode|the source destination addressing mode}"],
  "Block move addressing is used by MVN and MVP. The operand gives the source bank and the destination bank.")
F(["what do square brackets mean", "what do round brackets mean", "what do brackets mean in 65816 assembly", "what do parentheses mean in assembly",
   "what is the difference between round and square brackets", "how do i write a 24 bit pointer", "what do square brackets mean in assembly"],
  "Round brackets mean a 16 bit pointer. Square brackets mean a 24 bit pointer.")

# ---- things a programmer should know -----------------------------------------
F(["what does rep 30 do", "what is rep 30", "how do i get 16 bit registers", "how do i switch to 16 bit mode", "how do i set 16 bit mode on the 65816",
   "how do i make all registers 16 bit", "how do i make a x and y 16 bit"],
  "REP with the value $30 clears the m and x flags. That makes the accumulator and the index registers 16 bits wide.")
F(["what does sep 30 do", "what is sep 30", "how do i get 8 bit registers", "how do i switch to 8 bit mode", "how do i set 8 bit mode on the 65816",
   "how do i make all registers 8 bit", "how do i make a x and y 8 bit"],
  "SEP with the value $30 sets the m and x flags. That makes the accumulator and the index registers 8 bits wide.")
F(["what does rep 20 do", "what does sep 20 do", "how do i make the accumulator 16 bit", "how do i make the accumulator 8 bit",
   "how do i change the accumulator size", "how do i set the m flag", "how do i clear the m flag"],
  "REP with the value $20 makes the accumulator 16 bits wide. SEP with $20 makes it 8 bits wide.")
F(["what does rep 10 do", "what does sep 10 do", "how do i make the index registers 16 bit", "how do i make the index registers 8 bit",
   "how do i make x and y 16 bit", "how do i make x and y 8 bit", "how do i set the x flag", "how do i clear the x flag"],
  "REP with the value $10 makes the X and Y registers 16 bits wide. SEP with $10 makes them 8 bits wide.")
F(["what happens to the high byte of x", "what happens to x when i switch to 8 bit", "do x and y keep their high byte", "is the high byte of x lost",
   "what happens to the index registers in 8 bit mode", "what happens to the high byte of y", "does sep 10 clear x"],
  "When the x flag becomes 1, the high bytes of X and Y are forced to zero. So save X and Y first if you need them.")
F(["what happens to the high byte of a", "what happens to b when i switch to 8 bit", "does the accumulator keep its high byte",
   "is the high byte of the accumulator lost", "does sep 20 clear b", "what happens to the accumulator in 8 bit mode"],
  "The high byte of the accumulator is not lost when the m flag becomes 1. B keeps its value.")
F(["do rep and sep work in emulation mode", "can i use rep in emulation mode", "can i have 16 bit registers in emulation mode",
   "what does rep do in emulation mode", "why does rep 30 not work", "why are my registers still 8 bit"],
  "In emulation mode the m and x flags are forced to 1. So the registers stay 8 bits wide, whatever REP does.")
F(["why must the assembler know the register size", "how does the assembler know the size of immediate data", "how long is lda immediate",
   "how many bytes is lda immediate", "why does my 65816 code crash after rep", "what is the problem with immediate data on the 65816"],
  "The same opcode is used for 8 bit and 16 bit data. So the assembler must be told the width, or the next opcode is read wrong.")
F(["what does the direct page cost", "when is the direct page slower", "does the d register slow things down", "is direct page addressing fast",
   "what is the direct page penalty", "should the direct page start on a page boundary", "why should d end in 00"],
  "Direct page addressing takes one more cycle when the low byte of the D register is not zero.")
F(["what happens at the end of a bank", "does the program counter wrap", "can code cross a bank boundary", "what happens when pc reaches ffff",
   "does code wrap at a bank boundary", "can a program be bigger than one bank", "how does bank wrapping work"],
  "The program counter wraps at the end of a bank. After $12FFFF the next instruction is at $120000, so code cannot cross banks.")
F(["do the direct page and stack wrap", "does the stack wrap", "does the direct page wrap at a bank", "what bank is the stack in",
   "what bank is the direct page in", "can the stack be in another bank", "can the direct page be in another bank"],
  "The direct page and the stack are always in bank 0, and they wrap at the end of bank 0.")

# ---- opcode bytes and cycle counts -------------------------------------------
F(["what is the opcode {for|of} nop", "what is the {hex|byte|hex code|opcode byte|opcode number} for nop", "what byte is nop", "opcode {for|of} nop",
   "nop {opcode byte|hex code|in hex}", "what is nop in hex", "which {byte|opcode} is nop"],
  "The opcode for NOP is $EA.")
F(["what is the opcode {for|of} rts", "what is the {hex|byte|hex code|opcode byte|opcode number} for rts", "what byte is rts", "opcode {for|of} rts",
   "rts {opcode byte|hex code|in hex}", "what is rts in hex", "which {byte|opcode} is rts"],
  "The opcode for RTS is $60.")
F(["what is the opcode {for|of} rtl", "what is the {hex|byte|hex code|opcode byte|opcode number} for rtl", "what byte is rtl", "opcode {for|of} rtl",
   "rtl {opcode byte|hex code|in hex}", "what is rtl in hex", "which {byte|opcode} is rtl"],
  "The opcode for RTL is $6B.")
F(["what is the opcode {for|of} jsl", "what is the {hex|byte|hex code|opcode byte|opcode number} for jsl", "what byte is jsl", "opcode {for|of} jsl",
   "jsl {opcode byte|hex code|in hex}", "what is jsl in hex", "which {byte|opcode} is jsl"],
  "The opcode for JSL is $22.")
F(["what is the opcode {for|of} jml", "what is the {hex|byte|hex code|opcode byte|opcode number} for jml", "what byte is jml", "opcode {for|of} jml",
   "jml {opcode byte|hex code|in hex}", "what is jml in hex", "which {byte|opcode} is jml"],
  "The opcode for JML with a 24 bit address is $5C.")
F(["what is the opcode {for|of} brk", "what is the {hex|byte|hex code|opcode byte|opcode number} for brk", "what byte is brk", "opcode {for|of} brk",
   "brk {opcode byte|hex code|in hex}", "what is brk in hex", "which {byte|opcode} is brk"],
  "The opcode for BRK is $00.")
F(["what is the opcode {for|of} xce", "what is the {hex|byte|hex code|opcode byte|opcode number} for xce", "what byte is xce", "opcode {for|of} xce",
   "xce {opcode byte|hex code|in hex}", "what is xce in hex", "which {byte|opcode} is xce"],
  "The opcode for XCE is $FB.")
F(["what is the opcode {for|of} rep", "what is the {hex|byte|hex code|opcode byte|opcode number} for rep", "what byte is rep", "opcode {for|of} rep",
   "rep {opcode byte|hex code|in hex}", "what is rep in hex", "which {byte|opcode} is rep"],
  "The opcode for REP is $C2.")
F(["what is the opcode {for|of} sep", "what is the {hex|byte|hex code|opcode byte|opcode number} for sep", "what byte is sep", "opcode {for|of} sep",
   "sep {opcode byte|hex code|in hex}", "what is sep in hex", "which {byte|opcode} is sep"],
  "The opcode for SEP is $E2.")
F(["how many cycles does nop take", "how long does nop take", "how many cycles is nop", "nop cycles", "how fast is nop",
   "what is the cycle count of nop"],
  "NOP takes 2 cycles to do nothing.")
F(["how many cycles does jsr take", "how many cycles does rts take", "how long does jsr take", "how long does a subroutine call take", "jsr cycles",
   "rts cycles", "what is the cycle count of jsr"],
  "JSR takes 6 cycles and RTS takes 6 cycles.")
F(["how many cycles does jsl take", "how many cycles does rtl take", "how long does jsl take", "how long does a long call take", "jsl cycles",
   "rtl cycles", "what is the cycle count of jsl"],
  "JSL takes 8 cycles and RTL takes 6 cycles.")
F(["how many cycles does a branch take", "how long does a branch take", "branch cycles", "how many cycles does bne take",
   "how many cycles does beq take", "how many cycles is a branch taken", "what is the cycle count of a branch"],
  "A branch takes 2 cycles if it is not taken and 3 cycles if it is taken.")
F(["how many cycles does lda take", "how long does lda take", "lda cycles", "how many cycles is lda absolute", "how many cycles is lda immediate",
   "what is the cycle count of lda"],
  "With an 8 bit accumulator LDA takes 2 cycles for immediate data and 4 for an absolute address. With 16 bits it takes one more.")
F(["how many cycles does mvn take", "how many cycles does mvp take", "how fast is mvn", "how fast is a block move", "mvn cycles",
   "how many cycles a byte is mvn", "how long does mvn take"],
  "MVN and MVP take 7 cycles for each byte moved.")

# ---- the Ensoniq 5503 DOC ----------------------------------------------------
F(["what does doc stand for", "what does doc mean", "what is a digital oscillator chip", "what does the name doc mean",
   "why is the sound chip called doc", "what is the full name of the doc"],
  "DOC stands for Digital Oscillator Chip. It is the name of the Ensoniq 5503.")
F(["what is the sq 80", "what is the ensoniq sq 80", "does the sq 80 use the 5503", "what is the esq 1", "what is the ensoniq esq 1",
   "which ensoniq synthesizers have the 5503"],
  "The Ensoniq Mirage sampler, the ESQ 1 and its successor the SQ 80 all use the 5503 DOC.")
F(["what registers does the {doc|5503|sound chip} have", "how many registers does each oscillator have", "what are the doc registers",
   "what are the registers of the {doc|5503}", "list the doc registers", "tell me about the doc registers"],
  "Each oscillator has 7 registers: frequency low, frequency high, volume, data, wavetable pointer, control and wavetable size.")
F(["where are the frequency registers", "what are the frequency registers", "what is the frequency low register", "what is the frequency high register",
   "what is doc register 00", "what is doc register 20", "where is the frequency register of the doc"],
  "The frequency low registers are at $00 to $1F and the frequency high registers at $20 to $3F, one for each oscillator.")
F(["what does the frequency register do", "how is the frequency set", "how do i set the pitch of an oscillator", "how wide is the frequency value",
   "how do i change the pitch", "what does the doc frequency value mean"],
  "The frequency high and low registers make a 16 bit value. It sets how fast the oscillator steps through its wavetable.")
F(["where are the volume registers", "what is the volume register", "what is doc register 40", "how do i set the volume of an oscillator",
   "what does the volume register do", "how wide is the volume register", "where is the volume register of the doc"],
  "The volume registers are at $40 to $5F. The wave data byte is multiplied by this 8 bit value to get the output level.")
F(["where are the data registers", "what is the data register of the doc", "what is doc register 60", "what is the oscillator data register",
   "what does the doc data register hold", "can i write the doc data register", "how do i read the last sample"],
  "The data registers are at $60 to $7F. They are read only, and hold the last byte the oscillator read from its wavetable.")
F(["where are the wavetable pointer registers", "what is the wavetable pointer register", "what is doc register 80", "what is the wavetable pointer",
   "how do i set where a wave starts", "what does the wavetable pointer do", "where is the address register of an oscillator"],
  "The wavetable pointer registers are at $80 to $9F. Each holds the high byte of the address where the wavetable starts.")
F(["where are the control registers", "what is the oscillator control register", "what is doc register a0", "what is the control register of the doc",
   "where is the control register of an oscillator", "what does the oscillator control register do", "what is the doc control register"],
  "The oscillator control registers are at $A0 to $BF. They set the mode, the halt bit, the interrupt enable and the channel.")
F(["what are the bits of the control register", "what bits are in the oscillator control register", "what is the layout of the control register",
   "which bits set the oscillator mode", "what do the control register bits mean", "which bit is the halt bit"],
  "Bit 0 is the halt bit, bits 1 and 2 are the mode, bit 3 is the interrupt enable and bits 4 to 7 are the channel.")
F(["what is the halt bit", "what does the halt bit do", "how do i stop an oscillator", "how do i start an oscillator", "how do i halt an oscillator",
   "how do i turn an oscillator on", "how do i turn an oscillator off"],
  "Bit 0 of the control register is the halt bit. Set it to 1 to stop the oscillator, and to 0 to start it.")
F(["what modes does an oscillator have", "what are the oscillator modes", "what are the modes of the {doc|5503}", "how many oscillator modes are there",
   "what are the four oscillator modes", "list the oscillator modes", "what are the mode numbers of the doc"],
  "There are four oscillator modes. Mode 0 is free run, 1 is one shot, 2 is sync and 3 is swap.")
F(["what is free run mode", "what does free run mode do", "what is free run", "how do i loop a sound", "how does free run mode work",
   "which mode loops a wave"],
  "In free run mode the oscillator repeats its wavetable again and again. It halts when the halt bit is set or when it reads a zero.")
F(["what is one shot mode", "what does one shot mode do", "what is one shot", "how do i play a sound once", "how does one shot mode work",
   "which mode plays a wave once"],
  "In one shot mode the oscillator steps through its wavetable once and stops at the end.")
F(["what is sync mode", "what does sync mode do", "how does sync mode work", "what is sync on the doc", "what is oscillator sync",
   "how do i sync two oscillators"],
  "Sync mode uses an even and odd pair of oscillators. When the even one starts its wavetable, the odd one starts its own at the same time.")
F(["what is swap mode", "what does swap mode do", "how does swap mode work", "what is swap on the doc", "how do i chain two waves",
   "how do i play a long sample with two oscillators"],
  "Swap mode uses a pair of oscillators. When one reaches the end of its wavetable it halts, and starts its mate.")
F(["what is am mode", "what is am on the doc", "does the doc have amplitude modulation", "what does mode 2 do on an odd oscillator",
   "how does am mode work", "can one oscillator set the volume of another"],
  "Mode 2 on an odd oscillator is AM. The oscillator plays nothing itself, and its wave data sets the volume of the next oscillator up.")
F(["what does a zero byte do in a sample", "what does a zero in the wave data do", "why can a sample not have zeros", "can wave data contain zero",
   "how do i end a sample", "what stops an oscillator", "what value ends a wave"],
  "A zero byte in the wave data halts the oscillator. So a sample must not have a zero in the middle of it.")
F(["what kind of samples does the doc play", "are doc samples signed", "what is the format of doc wave data", "what value is silence",
   "what is the center value of a sample", "are iigs samples signed or unsigned"],
  "The wave data is 8 bit, and the value $80 is the center line.")
F(["what is the interrupt enable bit", "how do i get an interrupt from an oscillator", "when does an oscillator make an interrupt",
   "what is bit 3 of the control register", "how do oscillator interrupts work", "what is an oscillator interrupt"],
  "When bit 3 of the control register is set, the oscillator makes an interrupt when it reaches the end of its wavetable.")
F(["what are the channel bits", "what is the channel address", "what do bits 4 to 7 of the control register do", "how do i pick the output channel",
   "how does the doc do stereo", "what is the doc channel"],
  "Bits 4 to 7 of the control register are the channel address. They tell outside hardware which output channel the oscillator uses.")
F(["where are the wavetable size registers", "what is the wavetable size register", "what is doc register c0",
   "what does the wavetable size register do", "what bits are in the wavetable size register", "where do i set the wavetable size",
   "what is the resolution register"],
  "The wavetable size registers are at $C0 to $DF. Bits 3 to 5 set the table size and bits 0 to 2 the address resolution.")
F(["how big can a wavetable be", "what wavetable sizes are there", "what is the largest wavetable", "what is the smallest wavetable",
   "how long can a sample be", "what sizes can a wave be", "how many wavetable sizes are there"],
  "A wavetable can be from 256 bytes to 32768 bytes long. There are eight sizes, and each is twice the one before.")
F(["what is doc register e0", "what is the oscillator interrupt register", "how do i know which oscillator made an interrupt",
   "which oscillator made the interrupt", "what is register e0 of the {doc|5503}", "where is the oscillator interrupt register"],
  "Register $E0 is the oscillator interrupt register. Bits 1 to 5 hold the number of the oscillator that made the interrupt.")
F(["what is doc register e1", "what is the oscillator enable register", "how do i set the number of oscillators",
   "what is register e1 of the {doc|5503}", "where is the oscillator enable register", "how many oscillators are on after reset",
   "how do i enable oscillators"],
  "Register $E1 is the oscillator enable register. It sets how many oscillators run, and at least one is always enabled.")
F(["what is doc register e2", "what is the a d converter", "what is the a d converter register", "does the iigs have an analog input",
   "can the iigs sample sound", "what is register e2 of the {doc|5503}", "does the doc have an adc"],
  "Register $E2 is the A/D converter register. Reading it starts a new conversion of the analog input, which takes 31 microseconds.")
F(["what is the sample rate of the {doc|5503|iigs}", "how is the sample rate worked out", "what is the sample rate formula", "what is the scan rate",
   "how do i work out the sample rate", "what sets the sample rate of the doc"],
  "The sample rate is 894.886 kHz divided by the number of enabled oscillators plus 2.")
F(["what is the sample rate with 32 oscillators", "what is the normal sample rate of the iigs", "how many khz is iigs sound",
   "what is the playback rate of the iigs", "what sample rate do the tool sets use", "is iigs sound 26 khz"],
  "With all 32 oscillators enabled the sample rate is about 26.3 kHz.")
F(["why plus 2 in the sample rate", "why does the doc add 2 to the oscillators", "what are the two extra slots for",
   "how does the doc scan its oscillators", "how long is an oscillator slot", "how is the doc ram refreshed"],
  "Each oscillator gets a slot of 8 clocks in turn. After the last one come 2 more slots to refresh the sound RAM.")
F(["what is the output frequency formula", "how do i work out the frequency value", "what is the formula for the doc frequency",
   "how do i get a note from the doc", "what frequency does an oscillator play", "how is the output frequency worked out"],
  "The output frequency is the sample rate times the frequency value, divided by 2 to the power of 17 plus the resolution.")
F(["why can i not use oscillators 30 and 31", "what are oscillators 30 and 31 for", "can i use oscillator 31", "which oscillators are reserved",
   "can i use all the oscillators", "which oscillators does the system use", "what is oscillator 30 used for"],
  "Oscillators 30 and 31 are reserved for system use. A program that uses them may crash the system.")

# ---- the Sound GLU of the Apple IIgs -----------------------------------------
F(["what is the sound glu", "what does the sound glu do", "tell me about the sound glu", "how does the cpu talk to the doc", "how do i access the doc",
   "how do i program the sound chip", "where are the sound registers"],
  "The Sound GLU sits between the CPU, the DOC and the sound RAM. Its four registers are at $C03C to $C03F.")
F(["what is c03c", "what is at c03c", "what does c03c do", "what is the sound control register", "what is {address|register|location} c03c",
   "what bits are in c03c", "where is the sound control register"],
  "$C03C is the sound control register. It holds the volume, the auto increment bit, the RAM select bit and the busy bit.")
F(["what is c03d", "what is at c03d", "what does c03d do", "what is the sound data register", "what is {address|register|location} c03d",
   "where is the sound data register"],
  "$C03D is the sound data register. A byte written there goes to the DOC register or sound RAM address in the address pointer.")
F(["what is c03e", "what is c03f", "what is at c03e", "what is at c03f", "what is the sound address pointer", "where is the sound address pointer",
   "what is {address|register|location} c03e", "what is {address|register|location} c03f"],
  "$C03E is the low byte and $C03F is the high byte of the sound address pointer.")
F(["how do i set the master volume", "where is the master volume", "how do i change the volume in assembly", "what is the master volume",
   "which bits set the volume", "how many volume levels does the iigs have", "how do i set the volume of the iigs"],
  "The low 4 bits of $C03C set the volume, from 0 for low to 15 for high.")
F(["what is the auto increment bit", "what is bit 5 of c03c", "what does auto increment do", "how do i turn on auto increment",
   "how does the address pointer auto increment", "what is sound auto increment"],
  "Bit 5 of $C03C turns on auto increment. Then the address pointer goes up by one after each access of the data register.")
F(["what is bit 6 of c03c", "how do i select doc ram", "how do i pick ram or doc", "what is the ram select bit",
   "how do i choose sound ram or doc registers", "which bit selects the sound ram"],
  "Bit 6 of $C03C selects what is accessed. 1 means the sound RAM and 0 means the DOC registers.")
F(["what is bit 7 of c03c", "what is the doc busy bit", "what is the busy bit", "how do i know the doc is busy", "how do i wait for the doc",
   "is the doc busy"],
  "Bit 7 of $C03C is the busy bit. Loop until it is 0 before you use the DOC.")
F(["how do i write a doc register", "how do i write to the doc", "how do i set a doc register", "how do i write to the 5503",
   "how do i change a doc register in assembly", "how do you write a doc register"],
  "Clear bit 6 of $C03C, put the register number in $C03E, and then write the value to $C03D.")
F(["how do i write to {sound|doc} ram", "how do i load a sample into {sound|doc} ram", "how do i put a wave in sound ram", "how do i load a wavetable",
   "how do i copy a sound to the doc", "how do you fill doc ram"],
  "Set bit 6 of $C03C, put the address in $C03E and $C03F, and then write the bytes to $C03D.")
F(["how do i read {sound|doc} ram", "why is the first byte wrong when i read doc ram", "how do i read back a sample",
   "what is the read lag of the sound glu", "why does reading sound ram lag", "how do i read from the sound data register"],
  "Reading lags by one read. So read the data register one extra time, and throw the first byte away.")
F(["how does the note synthesizer keep time", "what is the note synthesizer timer", "which oscillator is the timer",
   "how does the note synthesizer use the doc", "what does the note synthesizer use an oscillator for", "what is the timer oscillator"],
  "The Note Synthesizer uses an oscillator as a timer. It plays the first page of DOC RAM at zero volume, and interrupts at the end.")
F(["can i use the first page of doc ram", "what is in the first page of doc ram", "why must i not put zeros in doc ram",
   "what is special about doc ram page 0", "can i store data in the first page of sound ram", "what is the rule for the first page of doc ram"],
  "Do not store zero bytes in the first 256 bytes of DOC RAM when the Note Synthesizer is used. It can hang the system.")
F(["how does the midi tool set use the doc", "what is midi time stamping", "does the midi tool set use doc ram", "what does midi use the doc for",
   "can i use doc ram with the midi tool set", "what does the midi tool set need"],
  "The MIDI Tool Set uses the first page of DOC RAM for time stamping. So do not use that page if you want time stamps.")
F(["which tool sets use the doc", "what tools use the sound chip", "what is the note synthesizer", "what is the note sequencer",
   "which iigs tools make sound", "what sound tool sets are there"],
  "The Note Synthesizer, the Note Sequencer and the MIDI Tool Set are tool sets that use the DOC.")
