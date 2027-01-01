"""
iigs_facts.py - facts about the Apple IIgs, from Wikipedia's "Apple IIGS"
and "Apple GS/OS" articles (read January 2027).

Each entry:  ways of asking (patterns, see corpus.py)  ->  one answer.
The answers keep to what the articles say.  They are written without hyphens
and with "IIgs" spelled the way Cortland prints it.
"""

FACTS = []


def F(pats, answer):
    FACTS.append((pats, answer))


# ---- history ---------------------------------------------------------------
F(["when was the {apple iigs|iigs} released", "when did the {apple iigs|iigs} come out", "what is the release date of the {apple iigs|iigs}",
   "when was the {apple iigs|iigs} {introduced|launched|first sold}", "what year was the {apple iigs|iigs} released", "release date"],
  "The Apple IIgs was released on September 15, 1986.")
F(["when was the {apple iigs|iigs} discontinued", "when did apple stop making the {apple iigs|iigs}", "when did production of the iigs end",
   "when did the {apple iigs|iigs} end", "how long was the {apple iigs|iigs} made", "when did apple {kill|cancel|drop} the iigs"],
  "Apple stopped making the IIgs on December 4, 1992.")
F(["how much did the {apple iigs|iigs} cost", "what was the price of the {apple iigs|iigs}", "how much was {an apple iigs|the iigs|a iigs}",
   "what did the {apple iigs|iigs} cost", "{launch|introductory} price", "was the {apple iigs|iigs} expensive", "how much did you cost"],
  "The Apple IIgs cost 999 dollars at launch, without a monitor.")
F(["where does the iigs rank in the apple ii family", "which apple ii is the iigs", "is the iigs the last apple ii", "how many apple ii models were there",
   "is the iigs the most powerful apple ii", "what number apple ii is the iigs"],
  "The IIgs is the fifth and most powerful model of the Apple II family.")
F(["is the {apple iigs|iigs} compatible with the apple {ii|iie}", "can the {apple iigs|iigs} run apple {ii|iie} software", "does the iigs run old apple ii {software|programs|games}",
   "is the iigs backwards compatible", "how compatible is the iigs", "what compatibility did apple claim"],
  "Yes. Apple said the IIgs was more than 99 percent compatible with Apple II software of its time.")
F(["how fast does apple ii software run on the iigs", "does 8 bit software run faster on the iigs", "how fast is 8 bit software on the iigs",
   "is the iigs faster than the apple iie", "how much faster is the iigs than the iie"],
  "8 bit Apple II software runs nearly three times as fast on the IIgs.")
F(["which computers are like the iigs", "what computers were similar to the iigs", "what were the rivals of the iigs", "what did the iigs compete with",
   "how does the iigs compare to the amiga and atari st", "is the iigs like the amiga"],
  "The IIgs has resolution and color similar to the Amiga and the Atari ST.")
F(["was the iigs the first apple with a color gui", "did the iigs have color before the mac", "which apple computer first had a color {gui|desktop|interface}",
   "was the iigs the first color apple", "did the mac have color before the iigs"],
  "Yes. The IIgs was the first Apple computer with a color graphical interface. The Macintosh II got color six months later.")
F(["did apple make new iigs models", "why were there no new iigs models", "why was there no {apple iigs plus|iigs plus|new iigs}", "why did apple not update the iigs",
   "why did apple stop the iigs", "were there later iigs models"],
  "No new IIgs models were released, because Apple chose to focus on the Macintosh.")
F(["what were the code names of the {apple iigs|iigs}", "what was the {apple iigs|iigs} called before it was released", "what were the iigs code names",
   "what was the code name of the iigs", "iigs code names", "code name", "what is phoenix", "what is rambo", "what is gumby"],
  "The code names of the IIgs were Phoenix, Rambo, Gumby and Cortland.")
F(["what was the {iix|apple iix}", "what is the {iix|apple iix}", "tell me about the {iix|apple iix}", "what project came before the iigs", "why was the iix {canceled|cancelled}"],
  "The IIx was the first project for a 65816 Apple II. It was canceled, and a new project after it became the IIgs.")
F(["who designed the {apple iigs|iigs} case", "who did the design of the iigs", "what is snow white", "what is the snow white design", "who is frog design",
   "what design language does the iigs use", "who designed the look of the iigs"],
  "Apple worked with Frog Design on the IIgs. It began the Snow White design language.")
F(["what color is the {apple iigs|iigs}", "what color is the iigs case", "what is platinum", "what color are you on the outside", "is the iigs beige", "what is the platinum color"],
  "The IIgs was the first Apple product in the warm gray color called Platinum.")
F(["what is the woz {limited edition|edition}", "what is the woz iigs", "what was the limited edition iigs", "tell me about the woz {limited edition|edition}",
   "did woz sign the iigs", "which iigs has the woz signature", "what is a woz edition"],
  "The Woz Limited Edition has a copy of the signature of Woz on the front of the case.")
F(["how many woz {limited edition|edition} {machines|computers|units} were made", "how many iigs were signed by woz", "how many limited edition iigs were made",
   "how many woz editions are there", "how rare is the woz edition"],
  "The first 50,000 IIgs machines made were the Woz Limited Edition.")
F(["why was the woz {limited edition|edition} made", "what did the limited edition celebrate", "why did woz sign the iigs", "what did woz edition owners get",
   "is a woz edition different inside"],
  "It marked ten years of the Apple II and of Apple. It is only different on the outside.")
F(["what did {woz|wozniak} say about the 65816", "what did {woz|wozniak} think of the 65816", "did woz like the 65816", "is the 65816 better than the 68000"],
  "In 1985 Woz said an 8 MHz 65816 would beat the pants off a 68000 in most uses.")
F(["how did john carmack start", "did john carmack {write|make} iigs {games|software}", "who is john carmack", "what did john carmack do on the iigs",
   "did the makers of doom start on the iigs", "who is john romero", "who is tom hall"],
  "John Carmack started out writing software for the Apple IIgs, with John Romero and Tom Hall.")
F(["what did naughty dog make for the iigs", "did naughty dog make iigs games", "who is naughty dog", "what is naughty dog"],
  "Naughty Dog made Dream Zone and Keef the Thief for the IIgs.")
F(["who is pangea software", "what is pangea software", "did pangea start on the iigs", "who is brian greenstone"],
  "Pangea Software started as an Apple IIgs game developer. It made Xenocide, Cosmocade and Grackle.")
F(["who is will harvey", "what did will harvey make", "which iigs games went to the sega genesis", "who made zany golf and the immortal"],
  "Will Harvey designed Zany Golf and The Immortal. Both began as IIgs games.")
F(["why did apple corps object to the iigs", "what did the beatles think of the iigs", "what is apple corps", "did the beatles sue apple over the iigs",
   "why was the sound chip a problem for apple"],
  "Apple Corps objected to the sound chip, because Apple had agreed not to make music products.")
F(["what is gus", "what was gus", "tell me about gus", "is there an apple iigs emulator from apple", "who made gus", "what is the gus emulator"],
  "Gus is a IIgs emulator made by Apple engineers Dave Lyons and Andy Nicholas. It ran only on the Power Macintosh.")
F(["what is the apple iie card", "what was the apple iie card", "what is a iie card"],
  "Apple designed the Apple IIe Card to move Apple IIe users to the Macintosh LC.")
F(["what is the mark twain", "what was the mark twain", "tell me about the mark twain", "what is the mark twain prototype", "what is rom 4", "what is rom 04",
   "was there a rom 4", "was there a iigs successor", "what was the next iigs going to be", "mark twain"],
  "The Mark Twain was a prototype of a new IIgs, expected to be ROM 04. It was never released.")
F(["what did the mark twain have", "what were the specs of the mark twain", "how fast was the mark twain", "what was in the mark twain prototype"],
  "The Mark Twain had an 8 MHz 65C816, a built in SuperDrive, 2 megabytes of memory and a hard drive.")
F(["what was the iigs plus", "what is the iigs plus", "was there a faster iigs", "what did john sculley say about the iigs", "who is john sculley"],
  "There was talk of a IIgs Plus with a faster CPU. John Sculley said the IIgs would get a new CPU in 1989, but it never did.")
F(["what did vtech announce", "was there a iigs clone", "were there iigs clones", "did anyone clone the iigs", "what is the vtech iigs"],
  "In 1988 VTech announced a IIgs compatible computer for under 600 dollars. It was never released.")
F(["what is the cirtech duet", "what was the duet", "could the iigs run mac software", "was there a mac card for the iigs"],
  "The Cirtech Duet was a Macintosh emulation card with a 68020. It was canceled because of its cost.")
F(["what did {reviews|magazines|people|byte} say about the iigs", "was the iigs well received", "what did byte say about the iigs", "how was the iigs reviewed",
   "did people like the iigs", "was the iigs a success", "what did reviewers think of the iigs"],
  "BYTE said the IIgs comes close to the Macintosh, Amiga and Atari ST, but does not match them.")
F(["what did nibble say about the iigs", "what did nibble think of the iigs", "who liked the iigs", "what was the best review of the iigs"],
  "Nibble called the IIgs an incredibly fine computer and its price fantastic.")
F(["what did compute say about the iigs", "what did compute think of the iigs", "was the iigs slow", "did people think the iigs was slow", "was the iigs too slow"],
  "Compute called the IIgs two machines in one. Later it said the IIgs is slow and urged Apple to make it faster.")

# ---- CPU and memory ---------------------------------------------------------
F(["who made the 65c816", "who makes the 65816", "who designed the 65c816", "what company made the iigs cpu", "what does wdc stand for", "who is wdc"],
  "The 65C816 was made by the Western Design Center. It was a new 16 bit microprocessor at the time.")
F(["how fast could the 65c816 go", "what speed was the 65c816 certified for", "could the iigs cpu run faster", "were faster 65816 chips available",
   "why is the iigs only 2.8 mhz", "why did apple not make the iigs faster", "did apple ever speed up the iigs"],
  "The 65C816 in the IIgs was certified for 4 MHz, and faster ones were made. Apple kept the IIgs at 2.8 MHz to the end.")
F(["how many address bits does the 65c816 have", "how much memory can the 65c816 address", "what is 24 bit addressing", "how wide is the address bus",
   "how wide is the data bus of the 65c816", "is the 65c816 really 16 bit"],
  "The 65C816 has an 8 bit data bus, 16 bit registers and 24 bit addressing, so it can use much more memory.")
F(["how much {memory|ram} did the {apple iigs|iigs} {come|ship} with", "how much {memory|ram} did the first iigs have", "how much {memory|ram} does {a|an apple|the} iigs have",
   "how much ram is standard on the iigs", "what is the standard memory of the iigs"],
  "The IIgs shipped with 256 kilobytes, 512 kilobytes or 1 megabyte of memory, depending on the year.")
F(["what is the maximum {memory|ram} of the {apple iigs|iigs}", "how much {memory|ram} can {the|a|an apple} iigs {have|hold|take|use}", "what is the most memory a iigs can have",
   "how far can the iigs memory be expanded", "can the iigs have 8 megabytes"],
  "The IIgs can be expanded to 8 megabytes of memory.")
F(["how much rom does the {apple iigs|iigs} have", "how big is the iigs rom", "what is the rom size of the iigs", "how many kilobytes of rom"],
  "The IIgs has 128 kilobytes of ROM, or 256 kilobytes in the ROM 3.")
F(["what is in the iigs rom", "what is built into the iigs rom", "what language is built into the iigs", "does the iigs have basic in rom", "is basic built in",
   "can the iigs run without a disk", "can the iigs run with no operating system"],
  "The ROM holds Applesoft BASIC and a machine language monitor, so the IIgs can run with no disk at all.")
F(["what is the mega ii", "what does the mega ii chip do", "what is the mega ii chip", "how does the iigs emulate the apple iie", "which chip emulates the apple ii"],
  "The Mega II is a custom chip that acts as an Apple IIe on a chip.")
F(["what is the iwm", "what does iwm stand for", "what chip controls the disk drives", "what is the integrated woz machine"],
  "IWM stands for Integrated Woz Machine. It is the chip that controls the floppy drives.")
F(["what is the real time clock", "does the iigs have a clock", "does the iigs have a battery", "what battery does the iigs use", "what is the clock battery",
   "how is the clock powered", "can i replace the iigs battery"],
  "The IIgs has a real time clock kept by a battery. At first it was a 3.6 volt lithium battery that could not be replaced.")

# ---- graphics ---------------------------------------------------------------
F(["what is the vgc", "what is the video graphics chip", "which chip makes the iigs video", "what does vgc stand for", "what video chip does the iigs have"],
  "The VGC, or Video Graphics Chip, makes the video of the IIgs and its Super High Resolution mode.")
F(["what is super high resolution", "what is super hi res", "what is shr", "what resolution is super high resolution", "what is the resolution of the {apple iigs|iigs}",
   "what resolution does the iigs have", "what graphics modes does the iigs have", "what are the iigs graphics modes", "tell me about iigs graphics", "what is the iigs screen resolution"],
  "Super High Resolution has 200 lines, with either 320 or 640 pixels across.")
F(["how many colors does the {apple iigs|iigs} have", "how many colors can the iigs {show|display}", "what is the iigs palette", "how many colors are in the palette",
   "how big is the color palette", "is it 4096 colors", "how many bits of color"],
  "The IIgs has a 12 bit palette of 4,096 colors.")
F(["how many colors can be on screen at once", "how many colors at once", "how many colors per line", "how many colors on one line", "how many colors on the screen"],
  "From 4 to 3,200 colors can be on screen at once, but no more than 16 on one line.")
F(["how does the iigs show 3200 colors", "what is 3200 color mode", "what is the 3200 color mode", "how do 3200 color pictures work", "what are 3200 color pictures"],
  "Each line can have its own palette of 16 colors. With 200 lines that allows 3,200 colors on screen.")
F(["how many colors in 320 mode", "how many colors in 320 by 200", "what is 320 mode", "tell me about 320 mode", "how many colors with 16 palettes"],
  "The 320 by 200 mode shows 16 colors with one palette, and up to 256 with 16 palettes.")
F(["how many colors in 640 mode", "how many colors in 640 by 200", "what is 640 mode", "tell me about 640 mode", "what is dithered mode", "what is dithering on the iigs"],
  "The 640 by 200 mode shows 4 pure colors a line, or 16 dithered colors.")
F(["what is fill mode", "what does fill mode do", "how does fill mode work", "tell me about fill mode"],
  "In fill mode a pixel's color is repeated to the right until another color comes. It only works in 320 mode.")
F(["what is mixed mode", "can the iigs mix 320 and 640", "can each line have its own resolution"],
  "In mixed mode every line can pick 320 or 640 pixels by itself.")
F(["what are the text colors of the iigs", "how many text colors does the iigs have", "can the iigs change the text color", "what is the border color",
   "how many colors does text mode have", "can text be in color"],
  "The 40 and 80 column text can have 16 colors for the text, the background and the border.")
F(["what is low resolution", "what is lo res", "what is low res", "what is the low resolution mode", "what is double low resolution"],
  "Low resolution is 40 by 48 pixels with 16 colors. Double low resolution is 80 by 48.")
F(["what is high resolution", "what is hi res", "what is high res", "what is the high resolution mode", "what is double high resolution", "what is double hi res"],
  "High resolution is 280 by 192 pixels with 6 colors. Double high resolution is 560 by 192 with 16 colors.")
F(["how many lines of text does the iigs show", "how many columns of text", "how many lines of text", "what is 80 column text", "how big is the text screen"],
  "The text screen shows 24 lines of 40 or 80 columns.")
F(["what was wrong with the first vgc chips", "what is the pink bug", "what was the vgc bug", "did early iigs have problems", "what was wrong with early iigs computers"],
  "Early VGC chips made pink bits flicker in 80 column text. Apple swapped the chip for free.")
F(["what video output does the iigs have", "does the iigs have composite video", "does the iigs have rgb", "what monitor does the iigs use",
   "can i use a tv with the iigs", "does the iigs work with pal", "what is the video connector"],
  "The IIgs has analog RGB on a 15 pin connector, and composite video that is NTSC only.")

# ---- sound ------------------------------------------------------------------
F(["what sound chip does the {apple iigs|iigs} {have|use}", "what is the sound chip", "what is the ensoniq", "what is the ensoniq chip", "what is the doc",
   "what is the 5503", "what is the ensoniq 5503", "tell me about the sound chip", "tell me about iigs sound", "what kind of sound does the iigs have"],
  "The IIgs has an Ensoniq 5503 DOC, a wavetable synthesizer chip.")
F(["who designed the sound chip", "who designed the ensoniq", "who made the ensoniq chip", "who is bob yannes", "who designed the ensoniq 5503"],
  "Bob Yannes designed the Ensoniq chip. He also created the SID chip of the Commodore 64.")
F(["what else uses the ensoniq chip", "which synthesizers use the same chip", "what is the ensoniq mirage", "is the iigs sound chip in a synthesizer"],
  "The same chip is used in the Ensoniq Mirage and ESQ 1 synthesizers.")
F(["how many voices does the {apple iigs|iigs} have", "how many oscillators does the sound chip have", "how many voices does the sound chip have", "how many sounds at once",
   "how many voices", "how many oscillators", "does the iigs have 32 voices", "can software use all 32 voices"],
  "The sound chip has 32 oscillators. The firmware pairs them for 16 voices, but software can use all 32.")
F(["how much sound {memory|ram} does the iigs have", "how much ram does the sound chip have", "what is doc ram", "how big is the sound ram", "how many bits is iigs sound",
   "what is the audio resolution"],
  "The sound chip has its own 64 kilobytes of memory, and 8 bit sound.")
F(["is the {apple iigs|iigs} sound stereo", "does the iigs have stereo", "does the iigs have stereo sound", "how do i get stereo on the iigs", "what is a stereo card",
   "is the iigs mono", "what does the audio jack do", "does the iigs have a headphone jack"],
  "The audio jack on the back is mono. For stereo you need a card from another company.")
F(["what speakers did apple sell for the iigs", "did apple sell speakers", "what are the bose speakers", "what speakers go with the iigs"],
  "At launch Apple sold Bose RoomMate speakers in the same Platinum color.")
F(["what is midisynth", "how many voices does midisynth have", "what is the midi synth tool"],
  "MIDISynth is an Apple tool set that uses four oscillators a voice, so it has seven voices.")

# ---- ports, slots, keyboard -------------------------------------------------
F(["how many slots does the {apple iigs|iigs} have", "how many expansion slots", "does the iigs have slots", "what slots does the iigs have", "tell me about the slots",
   "can the iigs use apple ii cards", "do apple iie cards work in the iigs"],
  "The IIgs has seven slots that take Apple II cards, and one slot for memory.")
F(["what is the memory expansion slot", "what is the memory slot", "how do i add memory to the iigs", "how do you add ram to the iigs", "where does the memory card go",
   "what is a memory card"],
  "The memory expansion slot takes a card with up to 8 megabytes of memory.")
F(["what ports does the {apple iigs|iigs} have", "what is on the back of the iigs", "what connectors does the iigs have", "what can i plug into the iigs", "tell me about the ports",
   "how many ports does the iigs have"],
  "The IIgs has two serial ports, a disk port, RGB and composite video, a joystick port, an audio jack and the Apple Desktop Bus.")
F(["how many serial ports does the iigs have", "does the iigs have serial ports", "what are the serial ports for", "how do i connect a printer", "how do i connect a modem",
   "what is the printer port", "what is the modem port"],
  "The IIgs has two serial ports, for things like a printer and a modem.")
F(["what is the apple desktop bus", "what is adb", "what does adb stand for", "did the iigs have adb first", "where did adb first appear", "what is the adb port",
   "how do the keyboard and mouse connect"],
  "The Apple Desktop Bus connects the keyboard and mouse. It first appeared on the IIgs, and later became standard on the Macintosh.")
F(["did the {apple iigs|iigs} come with a mouse", "does the iigs have a mouse", "was a mouse included with the iigs", "what came with the iigs"],
  "Yes. The IIgs came with a mouse.")
F(["what disk drives does the {apple iigs|iigs} use", "what disks does the iigs use", "does the iigs use 3.5 inch disks", "does the iigs use 5.25 inch disks",
   "what floppy drives work with the iigs", "what kind of floppy does the iigs use", "can the iigs use 5.25 disks"],
  "The IIgs works with both 5.25 inch and 3.5 inch floppy disks.")
F(["can the iigs use a hard drive", "can the iigs use scsi", "does the iigs have scsi", "can i add a hard disk to the iigs", "can the iigs use a cd rom",
   "what is a scsi card", "can the iigs use ide"],
  "Yes. Cards in the slots can add SCSI for hard drives and CD ROM drives.")
F(["what is an accelerator card", "can the iigs be made faster", "how do i make the iigs faster", "what is an accelerator", "can i speed up the iigs",
   "are there accelerators for the iigs"],
  "An accelerator card replaces the processor with a faster one.")
F(["what is special about the iigs keyboard", "tell me about the iigs keyboard", "what keyboard does the iigs have", "what are dual speed arrow keys"],
  "The IIgs keyboard connects by the Apple Desktop Bus, and its arrow keys have two speeds.")
F(["what is the control panel", "does the iigs have a control panel", "how do i change the iigs settings", "how do i open the control panel", "what can the control panel do",
   "how do i slow down the iigs", "can i slow the iigs down", "how do i change the speed"],
  "The IIgs has a built in control panel for its settings. There you can turn down the speed of the processor.")

# ---- IIe upgrade ------------------------------------------------------------
F(["could an apple iie be upgraded to a iigs", "what is the iie upgrade", "what was the iie to iigs upgrade", "can i turn my iie into a iigs", "what is the iigs upgrade kit",
   "did apple sell a iie upgrade", "tell me about the iie upgrade"],
  "Yes. Apple sold a kit that replaced the motherboard of an Apple IIe with a IIgs one.")
F(["how much did the iie upgrade cost", "what was the price of the iie upgrade", "how much was the upgrade kit"],
  "The upgrade cost 500 dollars, plus the old Apple IIe motherboard.")
F(["was the iie upgrade worth it", "did the upgrade save money", "what was wrong with the iie upgrade", "was the upgrade a good deal"],
  "Most users found it saved little money once they bought a 3.5 inch drive, an RGB monitor and a mouse.")

# ---- ROM versions -----------------------------------------------------------
F(["what rom versions are there", "how many rom versions are there", "what are the iigs rom versions", "what versions of the iigs are there", "tell me about the rom versions",
   "what is the difference between the roms", "which iigs models are there", "what models of iigs were made"],
  "There are three. ROM 00 shipped in 1986, ROM 01 came in August 1987 and ROM 3 in August 1989.")
F(["what is rom 00", "what is a rom 00", "what is rom 0", "tell me about rom 00", "what was the first rom", "what is the original rom"],
  "ROM 00 is the first firmware, almost a beta. It does not work with most IIgs software written after late 1987.")
F(["what is rom 01", "what is a rom 01", "what is rom 1", "tell me about rom 01", "when was rom 01 released", "what did rom 01 add"],
  "ROM 01 came in August 1987, free to owners. It fixed bugs, and GS/OS needs it.")
F(["what is rom 3", "what is a rom 3", "what is rom 03", "tell me about rom 3", "when was rom 3 released", "what did rom 3 add", "what is a rom 3 iigs"],
  "ROM 3 came in August 1989 with 1.125 megabytes of memory and 256 kilobytes of ROM.")
F(["why is it called rom 3", "why is there no rom 2", "what happened to rom 2", "is there a rom 2"],
  "Users called it ROM 3 because no newer firmware ever came out for it.")
F(["is rom 3 better than rom 01", "what is better rom 01 or rom 3", "what is new in rom 3", "how is rom 3 different", "is rom 3 faster"],
  "ROM 3 has System 5 tools built in, which made it up to 10 percent faster, and a clock battery you can replace.")
F(["could a rom 01 be upgraded to rom 3", "can i upgrade to rom 3", "did apple offer a rom 3 upgrade", "can i put rom 3 in a rom 01"],
  "No. The ROM 3 upgrade was not offered to owners, and its ROM does not fit the old motherboard.")
F(["when did the iigs get 512 kilobytes", "when did the iigs ship with 512k", "when did standard memory go up", "when did the iigs get 1 megabyte"],
  "The IIgs shipped with 512 kilobytes from March 1988, and with 1 megabyte from August 1989.")
F(["what does the startup screen show", "what is on the boot screen", "what does the iigs show when it starts", "what does it say when you turn it on"],
  "The first startup screen only says Apple IIgs at the top. From ROM 01 on it also shows the ROM version.")

# ---- system software --------------------------------------------------------
F(["what is gs os", "what is gsos", "tell me about gs os", "what is the iigs operating system", "what operating system does the iigs use", "what os does the iigs run",
   "what is the operating system of the iigs"],
  "GS/OS is the 16 bit operating system of the IIgs. It came with System Software 4.0 in 1988.")
F(["what is prodos 16", "tell me about prodos 16", "what came before gs os", "what was the first iigs operating system", "what is prodos"],
  "ProDOS 16 was the first IIgs operating system. It was mostly 8 bit code, and GS/OS replaced it.")
F(["what is system 6", "what is system 6.0.1", "what is the last version of gs os", "what is the latest system software", "what is the newest gs os",
   "what was the final system software", "what is the last system version", "when did system 6 come out"],
  "System 6.0.1 from 1993 was the last official system software. System 6.0 came out in 1992.")
F(["what is system 5", "when did system 5 come out", "tell me about system 5", "what is system 5.0.4"],
  "System 5.0 came out in 1989. The last of that line was 5.0.4 in 1991.")
F(["what is system 4", "when did system 4 come out", "when did gs os come out", "what was the first gs os"],
  "System 4.0 came out in 1988. It was the first with GS/OS.")
F(["what is system 6.0.4", "is there a newer system than 6.0.1", "what is system 6.0.2", "are there unofficial system versions", "is gs os still updated"],
  "A French group released an unofficial System 6.0.2 in 2015. 6.0.3 and 6.0.4 came after it.")
F(["what older operating systems run on the iigs", "can the iigs run prodos 8", "can the iigs run dos 3.3", "does the iigs run apple dos", "can the iigs run apple pascal"],
  "The IIgs can run all the older Apple II operating systems, like Apple DOS, ProDOS 8 and Apple Pascal.")
F(["does the iigs have a gui", "does the iigs have a desktop", "does the iigs have windows", "is the iigs like a mac", "does the iigs look like a macintosh",
   "what is the finder", "does the iigs have a finder", "what does gs os look like"],
  "Yes. The IIgs has a desktop with a mouse and a Finder, very much like the Macintosh.")
F(["can the iigs multitask", "does the iigs multitask", "can the iigs run two programs at once", "what are desk accessories", "what is a desk accessory"],
  "Only one big program runs at a time, but desk accessories can run next to it.")
F(["what is gno me", "what is gno", "tell me about gno me", "is there unix for the iigs", "can the iigs run unix", "what is gnome"],
  "GNO/ME is a UNIX like system for the IIgs with real multitasking. It was sold from 1991 to 1996.")
F(["what is the manager", "what was the manager", "who made the manager", "is there multifinder for the iigs"],
  "The Manager by Brainstorm Software let programs run side by side, like MultiFinder. It was sold from 1993 to 1995.")
F(["what is apw", "what is the apple programmers workshop", "what does apw stand for", "how do you program the iigs", "what tools are there for programming the iigs"],
  "APW is the Apple Programmer's Workshop, a command line system for writing IIgs programs. It came from ORCA/M.")
F(["what is orca m", "what is orca", "who made orca", "who is mike westerfield", "what is the orca assembler"],
  "ORCA/M is an assembler by Mike Westerfield. It later became the Apple Programmer's Workshop.")
F(["what is applesoft basic", "what is applesoft", "does the iigs have applesoft", "what basic does the iigs have"],
  "Applesoft BASIC is the BASIC that is built into the ROM of the IIgs.")
F(["what is appleworks", "tell me about appleworks", "does appleworks run on the iigs", "who made appleworks", "what is appleworks 2.0"],
  "AppleWorks is an office program by Rupert Lissner. Version 2.0 came out with the IIgs in 1986.")
F(["what is appleworks gs", "tell me about appleworks gs", "who made appleworks gs", "what is gs works", "when did appleworks gs come out"],
  "AppleWorks GS is an office program from Claris, from 1988. It began as GS Works by StyleWare.")
F(["what is hyperstudio", "tell me about hyperstudio", "who made hyperstudio", "when did hyperstudio come out", "who is roger wagner"],
  "HyperStudio is a hypermedia program that Roger Wagner made for the IIgs in 1989.")
F(["what is hypercard iigs", "what is hypercard", "tell me about hypercard", "is there hypercard for the iigs", "when did hypercard iigs come out"],
  "HyperCard IIgs came from Apple in 1991. It is like HyperCard on the Macintosh, with color.")
F(["what software came with the iigs", "what software is there for the iigs", "what programs are there for the iigs", "what can you run on a iigs",
   "what software do you know", "what programs do you know", "name some iigs software", "what is good iigs software", "what applications are there"],
  "I know of AppleWorks GS, HyperStudio, HyperCard IIgs, GNO/ME and the ORCA languages, and a few hundred games.")
F(["how many developers made iigs software", "how many companies made iigs software", "was there much iigs software", "why was there so little iigs software",
   "did many people write iigs software"],
  "In 1986 well over one hundred outside developers were making IIgs software. Later many put the IIe and IIc first.")
F(["what is megamax c", "is there a c compiler for the iigs", "can you program the iigs in c", "tell me about megamax c"],
  "Megamax C is a C compiler that was ported to the IIgs from the Macintosh.")
