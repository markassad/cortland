"""
kb_applesoft.py - what Cortland knows about Applesoft BASIC.
Sources: https://en.wikipedia.org/wiki/Applesoft_BASIC ,
https://www.calormen.com/jsbasic/reference.html (Applesoft BASIC Quick Reference),
http://www.landsnail.com/a2ref.htm , http://www.landsnail.com/a2ref3.htm and
http://www.landsnail.com/a2ref4.htm (Apple II Programmer's Reference: Applesoft,
DOS 3.3 and ProDOS commands),
https://archive.org/stream/Applesoft_BASIC_Programming_Reference_Manual_Apple_Computer/Applesoft_BASIC_Programming_Reference_Manual_Apple_Computer_djvu.txt
(Apple's Applesoft II BASIC Programming Reference Manual, 1978) and
https://gunkies.org/wiki/Apple_II_Monitor , read January 2027.

Each entry:  ways of asking (patterns, see corpus.py)  ->  one answer.
Answers are written without hyphens, so a negative address such as CALL -151
is given as "minus 151" or as the equal positive address the sources list.
"""
FACTS = []


def F(pats, answer):
    FACTS.append((pats, answer))


# ---- history and character -------------------------------------------------
# ---- getting started (first, so these answers keep their questions; put together from the facts below) ----
F(["how would i learn applesoft", "how would i learn applesoft basic", "how do i learn applesoft", "how do i learn applesoft basic",
   "how do i learn basic", "how can i learn {applesoft|basic}", "how should i learn {applesoft|basic}", "i want to learn {applesoft|basic}",
   "teach me {applesoft|basic}", "can you teach me {applesoft|basic}", "where do i start with {applesoft|basic}",
   "how do i get started with {applesoft|basic}", "how do i start with {applesoft|basic}", "how do i start programming in {applesoft|basic}",
   "how do i start learning {applesoft|basic}", "what is the best way to learn {applesoft|basic}", "help me learn {applesoft|basic}",
   "how do i program in {applesoft|basic}", "how do i use {applesoft|basic}", "learn {applesoft|basic}", "learning {applesoft|basic}"],
  "Applesoft is in ROM. At the right bracket prompt, type a line with a line number to save it, "
  "then type RUN. Ask me about any statement, like PRINT or FOR.")
F(["how do i write a basic program", "how do i write a program in {applesoft|basic}", "how do i write an applesoft program",
   "how do i write my first program", "what is a good first program", "show me a basic program", "show me an applesoft program",
   "give me a basic program", "how do i make a program in {applesoft|basic}",
   "what does a basic program look like", "write me a basic program", "how do i type in a program"],
  "Type 10 HOME and press Return, then 20 PRINT 5 and press Return. Then type RUN. "
  "A line typed with a line number is saved for the RUN command.")
F(["how do i run a basic program", "how do i run my program", "how do i run a program in {applesoft|basic}", "how do i start my program",
   "how do i see my program", "how do i look at my program", "how do i change a line in my program", "how do i change my program"],
  "Type RUN to start the program and LIST to see it. Type a line number again with new text to change that line.")

F(["who wrote applesoft", "who wrote applesoft basic", "who made applesoft", "who made applesoft basic", "who {developed|created|programmed} applesoft",
   "where did applesoft come from", "who is the author of applesoft"],
  "Applesoft BASIC was supplied by Microsoft. Marc McDonald and Ric Weiland developed it.")
F(["why is it called applesoft", "where does the name applesoft come from", "what does the name applesoft mean", "what does applesoft stand for",
   "how did applesoft get its name", "why the name applesoft"],
  "The name Applesoft comes from the names of Apple and Microsoft.")
F(["when was applesoft released", "when did applesoft come out", "when was applesoft {written|made|first released}", "what year was applesoft released",
   "how old is applesoft", "when was the first version of applesoft"],
  "The first version of Applesoft was released in 1977 on cassette tape.")
F(["what is applesoft ii", "what is applesoft 2", "when was applesoft ii released", "what versions of applesoft are there", "what is the latest version of applesoft",
   "how many versions of applesoft are there", "tell me about applesoft ii"],
  "Applesoft II was released in 1978. It added high resolution graphics and is the version usually meant by Applesoft.")
F(["what did applesoft replace", "what came before applesoft", "what basic came before applesoft", "did applesoft replace integer basic",
   "what is the difference between applesoft and integer basic", "applesoft or integer basic", "applesoft and integer basic"],
  "Applesoft replaced Integer BASIC, which Steve Wozniak wrote for the first Apple II.")
F(["why did apple need applesoft", "why did apple {buy|license|get} applesoft", "why was applesoft made", "why did apple go to microsoft for basic",
   "why did wozniak not write applesoft", "why does applesoft exist"],
  "Integer BASIC had no floating point math, and Wozniak was busy with the disk drive, so Apple turned to Microsoft.")
F(["what is fp basic", "why is applesoft called fp basic", "what does fp mean in applesoft", "what is the fp command", "what does the fp command do",
   "how do i start applesoft from dos", "fp command"],
  "Applesoft is also called FP BASIC. FP is short for floating point, and the DOS command FP starts Applesoft.")
F(["which apple ii computers have applesoft", "which apple ii has applesoft in rom", "is applesoft in rom", "is applesoft in the rom", "where is applesoft stored",
   "do all apple ii computers have applesoft", "was applesoft in the first apple ii"],
  "Applesoft is the BASIC in ROM in all Apple II computers after the first Apple II model.")
F(["is applesoft {fast|slow}", "how fast is applesoft", "is applesoft slower than integer basic", "is applesoft faster than integer basic", "why is applesoft slow",
   "which is faster applesoft or integer basic", "how fast is applesoft basic"],
  "Applesoft is slower than Integer BASIC, because it uses floating point numbers for all math.")
F(["can applesoft use iigs graphics", "can applesoft use super hi res", "does applesoft support iigs graphics", "can applesoft use the iigs graphics modes",
   "can applesoft use double high resolution", "does applesoft support double hi res", "can applesoft draw in 320 by 200"],
  "No. Applesoft has no commands for the graphics modes of the IIgs or for double high resolution.")
F(["what is the applesoft prompt", "what is the prompt in applesoft", "what does the applesoft prompt look like", "what is the right bracket prompt",
   "what does the bracket prompt mean", "what prompt does applesoft show", "applesoft prompt"],
  "The Applesoft prompt character is a right bracket.")
F(["what features does applesoft have", "what can applesoft do", "what does applesoft add over integer basic", "what is good about applesoft",
   "what are the features of applesoft", "what did applesoft add", "features of applesoft"],
  "Applesoft has floating point numbers, strings, arrays, DATA statements, high resolution graphics commands and error trapping.")
F(["what is tokenized", "is applesoft tokenized", "what are tokens in applesoft", "how does applesoft store keywords", "what is a token in basic",
   "are applesoft programs tokenized", "how much memory does a keyword use"],
  "Applesoft tokenizes its reserved words, so each one takes up only one byte of program storage.")
F(["can applesoft do sound", "does applesoft have sound commands", "how do i make sound in applesoft", "how do i play music in applesoft",
   "can applesoft play music", "applesoft sound", "sound in applesoft"],
  "Applesoft has no sound commands. A program can PRINT the bell character to beep, or PEEK to click the speaker.")
F(["how can applesoft be extended", "how do i extend applesoft", "how do i add commands to applesoft", "can i add commands to applesoft",
   "how does applesoft call machine language", "can applesoft use machine language", "can applesoft call assembly"],
  "Applesoft can be extended with the ampersand command and the USR function, which call machine language routines.")
F(["does applesoft have disk commands", "can applesoft use disks", "does applesoft have file commands", "how does applesoft use files",
   "can applesoft read files", "how does applesoft use the disk", "applesoft disk commands"],
  "Applesoft has no disk commands of its own, only cassette tape commands. DOS adds the disk commands.")
F(["does applesoft have mod", "is there a mod operator in applesoft", "how do i get a remainder in applesoft", "does applesoft have a remainder operator",
   "mod in applesoft", "applesoft mod operator"],
  "No. Applesoft lacks the MOD operator that Integer BASIC has.")
F(["can i use lowercase in applesoft", "does applesoft allow lowercase", "can applesoft programs be in lower case", "does applesoft need capital letters",
   "must applesoft commands be in capitals", "lowercase in applesoft"],
  "Early Apple II models did not allow lowercase letters in Applesoft programs, except in strings.")
# ---- numbers, variables and lines ------------------------------------------
F(["how are numbers stored in applesoft", "how does applesoft store numbers", "how many bytes is an applesoft number", "how big is a variable in applesoft",
   "what is the number format of applesoft", "how many bits is an applesoft number", "is applesoft floating point"],
  "Applesoft numbers are stored as 40 bit floating point. Each number variable uses five bytes of memory.")
F(["how many digits of precision does applesoft have", "how accurate is applesoft", "how many digits does applesoft print", "what is the precision of applesoft",
   "how precise are applesoft numbers", "how many digits can applesoft show"],
  "Applesoft stores numbers to over nine digits of accuracy. When a number is printed, only nine digits are shown.")
F(["what is the largest number in applesoft", "what is the biggest number applesoft can hold", "what is the range of numbers in applesoft",
   "how big can a number be in applesoft", "what is the number range of applesoft", "what causes an overflow error in applesoft"],
  "Applesoft real numbers must be in the range from minus 1E38 to 1E38, or you get an overflow error.")
F(["what is an integer variable in applesoft", "how do i make an integer variable", "what does the percent sign mean in applesoft",
   "what is the range of an integer in applesoft", "how big can an integer be in applesoft", "does applesoft have integers", "applesoft integer variables"],
  "A variable name followed by a percent sign is an integer. Integers must be in the range minus 32767 to 32767.")
F(["what is a string variable in applesoft", "how do i make a string variable", "what does the dollar sign mean in applesoft", "how long can a string be in applesoft",
   "what is the maximum string length in applesoft", "how many characters can a string hold in applesoft", "applesoft string length"],
  "A variable name followed by a dollar sign is a string. A string holds from 0 to 255 characters.")
F(["how long can a variable name be in applesoft", "how many characters of a variable name count", "what are the rules for variable names in applesoft",
   "how many letters of a variable name does applesoft use", "applesoft variable names", "why are two of my variables the same in applesoft"],
  "Applesoft uses only the first two characters of a variable name, so LOW and LOSS are the same variable.")
F(["why can i not call a variable score in applesoft", "why does my variable name give a syntax error", "can a variable name contain a reserved word",
   "what is a reserved word in applesoft", "what are reserved words in basic", "why is score a bad variable name in applesoft"],
  "A variable name must not contain a reserved word. The name SCORE is read as SC OR E.")
F(["what is the largest line number in applesoft", "what is the highest line number in applesoft", "what is the range of line numbers in applesoft",
   "how big can a line number be in applesoft", "what line numbers can i use in applesoft", "applesoft line numbers", "what is the maximum line number in basic"],
  "A line number is an integer from 0 to 63999.")
F(["how long can a line be in applesoft", "how long can a program line be in basic", "what is the maximum line length in applesoft",
   "how many characters can a line have in applesoft", "applesoft line length"],
  "A program line may have up to 239 characters.")
F(["how do i put two statements on one line in applesoft", "what does the colon do in applesoft", "what is the colon for in basic",
   "how do i put multiple statements on one line in basic", "can i put two commands on one line in applesoft", "colon in applesoft"],
  "A colon separates multiple statements on the same line.")
F(["what is immediate mode in applesoft", "what is deferred mode in applesoft", "what happens if i type a line without a line number in basic",
   "what is immediate execution in basic", "how do i write a program in applesoft", "how do i enter a program in basic", "how do i write a basic program"],
  "A line typed without a line number is executed immediately. A line typed with a line number is saved for the RUN command.")
F(["what is the question mark for in applesoft", "what is the shorthand for print in applesoft", "what does a question mark do in basic",
   "is there a short way to type print in applesoft", "can i type a question mark for print in basic"],
  "A question mark is shorthand for PRINT. It appears as PRINT when the program is listed.")

# ---- system commands -------------------------------------------------------
F(["what does the new command do", "what is the new command", "new in {applesoft|basic}", "applesoft new command", "what does new do in {applesoft|basic}",
   "how do i erase a program in {applesoft|basic}", "how do i clear a program from memory in basic", "how do i start a new program in basic"],
  "NEW deletes the current program and all variables.")
F(["what does the run command do", "what is the run command", "run in {applesoft|basic}", "applesoft run command", "what does run do in {applesoft|basic}",
   "how do i run a program in {applesoft|basic}", "how do i start a program in {applesoft|basic}", "how do i run a basic program"],
  "RUN clears all variables and starts the program at its lowest line number. RUN 500 starts at line 500.")
F(["what does the list command do", "what is the list command", "list in {applesoft|basic}", "applesoft list command", "what does list do in {applesoft|basic}",
   "how do i list a program in {applesoft|basic}", "how do i see my program in {applesoft|basic}", "how do i list part of a program in basic"],
  "LIST displays the whole program. LIST 200,300 displays only lines 200 through 300.")
F(["what does the del command do", "what is the del command", "del in {applesoft|basic}", "applesoft del command",
   "how do i delete lines in {applesoft|basic}", "how do i remove a range of lines in basic"],
  "DEL removes a range of lines from the program. DEL 23,56 removes lines 23 through 56.")
F(["how do i delete a line in {applesoft|basic}", "how do i delete one line in {applesoft|basic}", "how do i remove a line from a basic program",
   "how do i erase a line in {applesoft|basic}", "how do i get rid of a line in basic"],
  "Type the line number alone and press Return to delete that line.")
F(["what does the clear command do", "what is the clear command", "clear in {applesoft|basic}", "applesoft clear command", "what does clear do in {applesoft|basic}",
   "how do i clear all variables in {applesoft|basic}", "how do i reset the variables in basic"],
  "CLEAR sets all variables to zero and all strings to null.")
F(["what does the stop command do", "what is the stop command", "stop in {applesoft|basic}", "applesoft stop command", "what does stop do in {applesoft|basic}",
   "what does the stop statement do", "what does break in mean in applesoft"],
  "STOP halts the program and displays a message telling which line number contained the STOP.")
F(["what does the end command do", "what is the end command", "end in {applesoft|basic}", "applesoft end command", "what does end do in {applesoft|basic}",
   "what does the end statement do", "how do i end a program in {applesoft|basic}"],
  "END halts the program and returns control to the user. No message is printed.")
F(["what does the cont command do", "what is the cont command", "cont in {applesoft|basic}", "applesoft cont command",
   "how do i continue a stopped program in basic", "how do i continue a program in applesoft", "how do i resume a program after control c"],
  "CONT resumes a program that was halted by STOP, END or Control C, at the next instruction.")
F(["how do i stop a program in {applesoft|basic}", "how do i stop a running program in {applesoft|basic}", "how do i break out of a basic program",
   "how do i interrupt a program in {applesoft|basic}", "what does control c do in {applesoft|basic}", "how do i stop a listing in applesoft"],
  "Press Control C to interrupt a running program or a listing.")
F(["what does the trace command do", "what is the trace command", "trace in {applesoft|basic}", "applesoft trace command",
   "how do i debug a basic program", "how do i debug in applesoft", "how do i see which line is running in basic"],
  "TRACE displays the line number of each statement as it is executed. NOTRACE turns it off.")
F(["what does notrace do", "what is notrace", "notrace command", "what does the notrace command do", "how do i use notrace", "applesoft notrace",
   "how do i turn off trace in {applesoft|basic}"],
  "NOTRACE turns off the TRACE mode.")
F(["what does the load command do", "what is the load command", "load in {applesoft|basic}", "applesoft load command", "what does load do in {applesoft|basic}",
   "how do i load a program in {applesoft|basic}", "how do i load a basic program from disk", "how do i load a program from tape in applesoft"],
  "LOAD reads a program from cassette tape. With DOS or ProDOS, LOAD with a name loads that program from disk.")
F(["what does the save command do", "what is the save command", "save in {applesoft|basic}", "applesoft save command", "what does save do in {applesoft|basic}",
   "how do i save a program in {applesoft|basic}", "how do i save a basic program to disk", "how do i save a program to tape in applesoft"],
  "SAVE stores the program on cassette tape. With DOS or ProDOS, SAVE with a name saves the program on disk.")
F(["what does himem do", "what is himem", "himem command", "what does the himem command do", "how do i use himem", "applesoft himem",
   "how do i protect memory from basic", "how do i reserve memory in applesoft"],
  "HIMEM: sets the highest memory address available to a BASIC program. It protects the memory above it for data or machine language routines.")
F(["what does lomem do", "what is lomem", "lomem command", "what does the lomem command do", "how do i use lomem", "applesoft lomem"],
  "LOMEM: sets the lowest memory address available to a BASIC program, usually where the first variable is stored.")
F(["what does peek do", "what is peek", "peek command", "what does the peek function do", "how do i use peek", "applesoft peek",
   "how do i read memory in {applesoft|basic}", "how do i read a byte of memory in basic"],
  "PEEK returns the value, in decimal, of the byte at a memory address. PEEK(37) reads location 37.")
F(["what does poke do", "what is poke", "poke command", "what does the poke command do", "how do i use poke", "applesoft poke",
   "how do i write to memory in {applesoft|basic}", "how do i change a byte of memory in basic"],
  "POKE sets a memory location to a value. The form is POKE address, value.")
F(["what does the call command do", "what is the call command", "call in {applesoft|basic}", "applesoft call command", "what does call do in {applesoft|basic}",
   "how do i run machine language from {applesoft|basic}", "how do i call a machine language routine from basic", "what does the call statement do"],
  "CALL executes a machine language routine at the memory address given in decimal.")
F(["what does usr do", "what is usr", "usr function", "what does the usr function do", "how do i use usr", "applesoft usr", "usr command"],
  "USR passes its argument to a machine language routine and returns a value. Location 10 must hold a JMP to the routine.")
F(["what does the ampersand do in applesoft", "what is the ampersand command", "ampersand command", "what does the ampersand command do",
   "how do i use the ampersand in applesoft", "applesoft ampersand", "what is an ampersand routine"],
  "The ampersand command jumps to a machine language routine at a predefined address. It is shorthand for CALL.")
F(["what does the wait command do", "what is the wait command", "wait in {applesoft|basic}", "applesoft wait command", "what does wait do in {applesoft|basic}",
   "how do i use the wait command", "what does the wait statement do"],
  "WAIT pauses the program until certain bits at a memory address are on or off. The form is WAIT address, mask.")
F(["what does fre do", "what is fre", "fre function", "what does the fre function do", "how do i use fre", "applesoft fre",
   "how much memory is free in {applesoft|basic}", "how do i see free memory in {applesoft|basic}"],
  "PRINT FRE(0) shows the amount of memory, in bytes, still available to the user.")
F(["what does rem do", "what is rem", "rem command", "what does the rem statement do", "how do i use rem", "applesoft rem",
   "how do i write a comment in {applesoft|basic}", "how do i add a remark in basic"],
  "REM allows a remark to be put in a program. The rest of the line is skipped.")

# ---- monitor and well known addresses --------------------------------------
F(["how do i enter the monitor", "how do i get to the monitor from {applesoft|basic}", "what does call 151 do", "what is call 151", "call 151",
   "how do i get into the monitor", "how do i start the monitor from basic"],
  "Type CALL minus 151 to enter the monitor. The monitor prompt is an asterisk.")
F(["how do i leave the monitor", "how do i get back to basic from the monitor", "how do i exit the monitor", "how do i return to applesoft from the monitor",
   "how do i get out of the monitor", "how do i go from the monitor to basic"],
  "In the monitor, press Control C and then Return to go back to BASIC. The program in memory is kept.")
F(["what does call 936 do", "what is call 936", "call 936", "what does call 64600 do", "what call clears the screen", "what is the call for home"],
  "CALL minus 936 clears the text window, the same as HOME. CALL 64600 is identical.")
F(["what does peek 16384 do", "what is peek 16384", "what does peek 49152 do", "how do i read the keyboard in {applesoft|basic}",
   "how do i check for a key without waiting in {applesoft|basic}", "how do i read a key without stopping in basic", "what address is the keyboard in basic"],
  "PEEK(49152) reads the keyboard without stopping the program. A value greater than 127 means a key has been pressed.")
F(["what does poke 16368 do", "what is poke 16368", "what does poke 49168 do", "how do i clear the keyboard strobe", "how do i reset the keyboard strobe",
   "what is the keyboard strobe in basic", "how do i clear the key in applesoft"],
  "POKE 49168,0 clears the keyboard strobe so that the next key can be read. Do it right after reading the keyboard.")
F(["what does peek 16336 do", "what is peek 16336", "what does peek 49200 do", "how do i click the speaker in {applesoft|basic}",
   "how do i make a click in {applesoft|basic}", "what address is the speaker in basic"],
  "X = PEEK(49200) toggles the speaker once, which makes a click.")
F(["how do i beep in {applesoft|basic}", "how do i make a beep in {applesoft|basic}", "how do i ring the bell in {applesoft|basic}",
   "what does chr 7 do", "what is chr 7", "how do i make the computer beep from basic"],
  "PRINT CHR$(7) makes a beep. CHR$(7) is the bell character.")
F(["what does peek 222 do", "what is peek 222", "how do i get the error code in {applesoft|basic}", "how do i find out which error happened in basic",
   "where is the error code in applesoft", "how do i read the error number in applesoft"],
  "PEEK(222) returns the code of the last error, for use in an ONERR GOTO routine.")
F(["what does poke 16302 do", "what is poke 16302", "what does poke 49234 do", "how do i get full screen graphics in {applesoft|basic}",
   "how do i remove the text lines under the graphics", "how do i hide the text window in graphics mode"],
  "POKE 49234,0 switches from graphics with four lines of text to full screen graphics.")
# ---- text output and input -------------------------------------------------
F(["what does the print command do", "what is the print command", "print in {applesoft|basic}", "applesoft print command", "what does print do in {applesoft|basic}",
   "what does the print statement do", "how do i print text in {applesoft|basic}", "how do i show text on the screen in basic"],
  "PRINT displays text and values on the screen. PRINT alone moves to a new line.")
F(["how do i print without a new line in {applesoft|basic}", "how do i stay on the same line after print in basic", "how do i print with no line feed in applesoft",
   "what does a semicolon at the end of print do", "how do i stop print from going to a new line in basic"],
  "End the PRINT statement with a semicolon. The next PRINT then continues on the same line.")
F(["what does a comma do in a print statement", "what does a semicolon do in a print statement", "what is the difference between comma and semicolon in print",
   "how do i print in columns in {applesoft|basic}", "how do i print two things next to each other in basic", "comma in print statement"],
  "A comma in a PRINT statement moves to the next tab field. A semicolon prints items right next to each other.")
F(["what does the input command do", "what is the input command", "input in {applesoft|basic}", "applesoft input command", "what does input do in {applesoft|basic}",
   "what does the input statement do", "how do i ask the user a question in {applesoft|basic}", "how do i read a number from the user in basic"],
  "INPUT prints a question mark and waits for the user to type a value. It can print a prompt string of your own instead.")
F(["what does the get command do", "what is the get command", "get in {applesoft|basic}", "applesoft get command", "what does get do in {applesoft|basic}",
   "what does the get statement do", "how do i read a key in {applesoft|basic}", "how do i read one key in {applesoft|basic}"],
  "GET reads a single character from the keyboard without showing it and without waiting for Return, as in GET A$.")
F(["what does the home command do", "what is the home command", "home in {applesoft|basic}", "applesoft home command", "what does home do in {applesoft|basic}",
   "how do i clear the screen in {applesoft|basic}", "how do i clear the text screen in {applesoft|basic}", "how do i erase the screen in basic"],
  "HOME clears all text in the text window and moves the cursor to the upper left.")
F(["what does htab do", "what is htab", "htab command", "what does the htab command do", "how do i use htab", "applesoft htab",
   "how do i move the cursor to a column in {applesoft|basic}"],
  "HTAB moves the cursor to a column from 1 to 40 on the current line.")
F(["what does vtab do", "what is vtab", "vtab command", "what does the vtab command do", "how do i use vtab", "applesoft vtab",
   "how do i move the cursor to a line in {applesoft|basic}", "how do i move the cursor up or down in basic"],
  "VTAB moves the cursor to a line from 1 to 24. The top line is line 1.")
F(["how do i move the cursor in {applesoft|basic}", "how do i position the cursor in {applesoft|basic}", "how do i print at a position in {applesoft|basic}",
   "how do i put text anywhere on the screen in basic", "how do i set the cursor position in applesoft"],
  "Use VTAB for the line, from 1 to 24, and HTAB for the column, from 1 to 40.")
F(["what does the text command do", "what is the text command", "text in {applesoft|basic}", "applesoft text command", "what does text do in {applesoft|basic}",
   "how do i get back to text mode in {applesoft|basic}", "how do i leave graphics mode in {applesoft|basic}", "how do i turn off graphics in basic"],
  "TEXT sets the screen to text mode, with 40 characters per line and 24 lines.")
F(["what does the inverse command do", "what is the inverse command", "inverse in {applesoft|basic}", "applesoft inverse command",
   "how do i print inverse text in {applesoft|basic}", "how do i print black on white in {applesoft|basic}", "what does inverse do in {applesoft|basic}"],
  "INVERSE makes the computer print black letters on a white background. Use NORMAL to return to white letters on black.")
F(["what does the flash command do", "what is the flash command", "flash in {applesoft|basic}", "applesoft flash command",
   "how do i make text flash in {applesoft|basic}", "how do i print flashing text in {applesoft|basic}", "what does flash do in {applesoft|basic}"],
  "FLASH makes the computer print flashing text. Use NORMAL to return to white letters on a black background.")
F(["what does the normal command do", "what is the normal command", "normal in {applesoft|basic}", "applesoft normal command",
   "how do i turn off inverse in {applesoft|basic}", "how do i turn off flash in {applesoft|basic}", "what does normal do in {applesoft|basic}"],
  "NORMAL sets the usual white letters on a black background.")
F(["what does the speed command do", "what is the speed command", "speed in {applesoft|basic}", "applesoft speed command", "what does speed do in {applesoft|basic}",
   "how do i slow down printing in {applesoft|basic}", "how do i make text print slowly in basic"],
  "SPEED= sets the rate at which characters are sent to the screen. The slowest rate is 0 and the fastest is 255.")
F(["what does the tab function do", "what is the tab function", "tab in {applesoft|basic}", "applesoft tab function", "what does tab do in {applesoft|basic}",
   "how do i use the tab function", "tab in a print statement"],
  "TAB is used in a PRINT statement. It moves the cursor to the given position, counting from the left edge.")
F(["what does spc do", "what is spc", "spc function", "what does the spc function do", "how do i use spc", "applesoft spc",
   "how do i print spaces in {applesoft|basic}"],
  "SPC is used in a PRINT statement. It prints the given number of spaces.")
F(["what does the pos function do", "what is the pos function", "pos in {applesoft|basic}", "applesoft pos function", "what does pos do in {applesoft|basic}",
   "how do i find the cursor column in {applesoft|basic}", "how do i use the pos function"],
  "POS(0) returns the horizontal position of the cursor, from 0 at the left margin to 39 at the right margin.")
F(["what does pr do", "what is pr", "pr command", "what does the pr command do", "how do i use pr", "applesoft pr",
   "how do i send output to a slot", "how do i send output to a card"],
  "PR# sends output to the card in a slot from 1 to 7. PR#0 returns output to the screen.")
F(["what does the in command do", "what is the in command", "applesoft in command", "what does the in statement do", "how do i take input from a slot",
   "how do i get input from a card", "in slot command"],
  "IN# takes input from the card in a slot from 1 to 7. IN#0 returns input to the keyboard.")
F(["what does pr 3 do", "what is pr 3", "pr 3", "how do i get 80 columns in {applesoft|basic}", "how do i turn on 80 columns",
   "how do i switch to 80 column text", "how do i get 80 column mode"],
  "PR#3 switches to 80 column text, as the 80 column card is usually in slot 3.")
F(["what does pr 6 do", "what is pr 6", "pr 6", "how do i boot a disk from {applesoft|basic}", "how do i boot the disk drive from basic",
   "how do i start a disk from the basic prompt", "how do i reboot from basic"],
  "PR#6 boots the disk drive, which is usually in slot 6.")
F(["how do i print to a printer in {applesoft|basic}", "how do i use a printer from {applesoft|basic}", "how do i print a listing on paper",
   "how do i list a program to the printer", "how do i send output to the printer", "how do i print my program on a printer"],
  "Use PR# with the slot number of the printer card. PR# with that slot and then LIST prints the program listing.")
# ---- low resolution graphics -----------------------------------------------
F(["what does gr do", "what is gr", "gr command", "what does the gr command do", "how do i use gr", "applesoft gr",
   "how do i turn on low resolution graphics", "how do i start lores graphics", "how do i use low resolution graphics in basic"],
  "GR sets low resolution graphics mode, 40 by 40, with four lines of text at the bottom. It clears the screen to black.")
F(["what is the low resolution screen size", "how big is the lores screen", "what is the resolution of lores graphics", "what is low resolution on the apple ii",
   "how many dots is low resolution graphics", "what is the size of the gr screen", "how many colors does lores have"],
  "Low resolution graphics are 40 by 48 in full screen, or 40 by 40 with four text lines, in 16 colors.")
F(["what does the color command do", "what is the color command", "color in {applesoft|basic}", "applesoft color command", "what does color do in {applesoft|basic}",
   "how do i set the color in low resolution graphics", "how do i change the lores color", "how do i pick a color in basic"],
  "COLOR= sets the color for plotting in low resolution graphics, from 0 to 15. GR sets it to 0, black.")
F(["what are the low resolution colors", "what are the lores colors", "what are the lores color numbers", "list the lores colors",
   "what are the color numbers in applesoft", "what colors does the color command have", "what are lores colors 0 to 7"],
  "Low resolution colors 0 to 7 are black, magenta, dark blue, purple, dark green, grey, medium blue and light blue.")
F(["what are lores colors 8 to 15", "what are the other lores colors", "what are the rest of the lores colors", "what are the high lores color numbers",
   "what is lores color 15", "what number is white in lores", "what number is orange in lores"],
  "Low resolution colors 8 to 15 are brown, orange, grey, pink, green, yellow, aqua and white.")
F(["what does the plot command do", "what is the plot command", "plot in {applesoft|basic}", "applesoft plot command", "what does plot do in {applesoft|basic}",
   "how do i plot a point in low resolution", "how do i draw a dot in lores", "how do i plot a lores point"],
  "PLOT X,Y places a low resolution dot at X, Y in the current color. X is 0 to 39 and Y is 0 to 47.")
F(["what does hlin do", "what is hlin", "hlin command", "what does the hlin command do", "how do i use hlin", "applesoft hlin",
   "how do i draw a horizontal line in {lores|low resolution}"],
  "HLIN draws a horizontal line in low resolution graphics. HLIN 10,20 AT 30 draws from X 10 to X 20 at Y 30.")
F(["what does vlin do", "what is vlin", "vlin command", "what does the vlin command do", "how do i use vlin", "applesoft vlin",
   "how do i draw a vertical line in {lores|low resolution}"],
  "VLIN draws a vertical line in low resolution graphics. VLIN 10,20 AT 30 draws from Y 10 to Y 20 at X 30.")
F(["what does scrn do", "what is scrn", "scrn function", "what does the scrn function do", "how do i use scrn", "applesoft scrn",
   "how do i read the color of a lores dot", "how do i read a point on the lores screen"],
  "SCRN(X,Y) returns the color number of the low resolution dot at X, Y.")
# ---- high resolution graphics ----------------------------------------------
F(["what does hgr do", "what is hgr", "hgr command", "what does the hgr command do", "how do i use hgr", "applesoft hgr",
   "how do i turn on high resolution graphics", "how do i start hires graphics", "how do i use high resolution graphics in basic"],
  "HGR sets high resolution graphics mode, 280 by 160, with four lines of text at the bottom. It clears the screen to black.")
F(["what does hgr2 do", "what is hgr2", "hgr2 command", "what does the hgr2 command do", "how do i use hgr2", "applesoft hgr2",
   "how do i get full screen hires graphics", "what is the difference between hgr and hgr2"],
  "HGR2 sets full screen high resolution graphics mode, 280 by 192. It clears the screen to black and displays page 2.")
F(["what is the high resolution screen size", "how big is the hires screen", "what is the resolution of hires graphics", "what is high resolution on the apple ii",
   "how many dots is high resolution graphics", "what is the size of the hgr screen", "what is the resolution of applesoft graphics"],
  "High resolution graphics are 280 by 192 dots, or 280 by 160 with four lines of text at the bottom.")
F(["what does hcolor do", "what is hcolor", "hcolor command", "what does the hcolor command do", "how do i use hcolor", "applesoft hcolor",
   "how do i set the color in high resolution graphics", "how do i change the hires color"],
  "HCOLOR= sets the color for high resolution graphics, from 0 to 7.")
F(["what are the high resolution colors", "what are the hires colors", "what are the hcolor numbers", "list the hires colors", "what are the hcolor values",
   "how many colors does hires have", "what number is white in hires"],
  "The HCOLOR= numbers are 0 black, 1 green, 2 blue, 3 white, 4 black and 7 white. Colors 1, 2, 5 and 6 depend on the TV.")
F(["what does hplot do", "what is hplot", "hplot command", "what does the hplot command do", "how do i use hplot", "applesoft hplot",
   "how do i plot a point in high resolution", "how do i draw a dot in hires"],
  "HPLOT plots dots and lines in high resolution graphics. HPLOT 10,20 plots a dot. X is 0 to 279 and Y is 0 to 191.")
F(["how do i draw a line in {applesoft|basic}", "how do i draw a line in {hires|high resolution}", "how do i draw a line on the screen in basic",
   "how do i draw lines in {applesoft|basic}", "how do i use hplot to draw a line", "what does hplot to do"],
  "HPLOT 30,40 TO 50,60 draws a high resolution line between those two dots. HPLOT TO 70,80 continues the line from the last dot.")
F(["how do i plot a point in {applesoft|basic}", "how do i draw a dot in {applesoft|basic}", "how do i draw a point on the screen in basic",
   "how do i plot a dot in {applesoft|basic}", "how do i draw a pixel in {applesoft|basic}"],
  "Use GR and then PLOT X,Y for low resolution. Use HGR, set HCOLOR= and then HPLOT X,Y for high resolution.")
F(["what is a shape table", "what are shape tables", "what is an applesoft shape table", "how do i draw shapes in {applesoft|basic}",
   "what are shapes in applesoft", "how do i use a shape table", "tell me about shape tables"],
  "A shape table holds vector shapes. DRAW and XDRAW can draw them scaled and rotated in high resolution graphics.")
F(["what does the draw command do", "what is the draw command", "draw in {applesoft|basic}", "applesoft draw command", "what does draw do in {applesoft|basic}",
   "how do i use the draw command", "how do i draw a shape from a shape table in basic"],
  "DRAW draws a shape from a shape table in high resolution graphics. DRAW 4 AT 50,100 draws shape 4 at X 50, Y 100.")
F(["what does xdraw do", "what is xdraw", "xdraw command", "what does the xdraw command do", "how do i use xdraw", "applesoft xdraw",
   "how do i erase a shape in {applesoft|basic}"],
  "XDRAW draws a shape in the complement of the color already on the screen. XDRAW the same shape again to erase it.")
F(["what does the rot command do", "what is the rot command", "rot in {applesoft|basic}", "applesoft rot command", "what does rot do in {applesoft|basic}",
   "how do i rotate a shape in {applesoft|basic}", "how do i use rot in applesoft"],
  "ROT= sets the rotation for DRAW and XDRAW, from 0 to 63. ROT=16 is rotated 90 degrees clockwise.")
F(["what does the scale command do", "what is the scale command", "scale in {applesoft|basic}", "applesoft scale command", "what does scale do in {applesoft|basic}",
   "how do i make a shape bigger in {applesoft|basic}", "how do i set the size of a shape in basic"],
  "SCALE= sets the size for DRAW and XDRAW, from 1 to 255. SCALE=1 draws the shape point for point.")
F(["what does shload do", "what is shload", "shload command", "what does the shload command do", "how do i use shload", "applesoft shload",
   "how do i load a shape table from tape"],
  "SHLOAD loads a shape table from cassette tape. The table is loaded just below HIMEM:.")

# ---- flow of control -------------------------------------------------------
F(["what does the for command do", "what is the for statement", "for in {applesoft|basic}", "applesoft for statement", "what does for do in {applesoft|basic}",
   "how do i make a loop in {applesoft|basic}", "how do i write a loop in {applesoft|basic}", "how do i repeat something in {applesoft|basic}",
   "what is a for next loop"],
  "FOR starts a loop with a counter variable, as in FOR I = 1 TO 10. NEXT marks the end of the loop.")
F(["what does the next command do", "what is the next statement", "next in {applesoft|basic}", "applesoft next statement", "what does next do in {applesoft|basic}",
   "how do i end a loop in {applesoft|basic}", "what does the next statement do"],
  "NEXT marks the bottom of a FOR loop. It repeats the loop for the next value of the counter.")
F(["what does the step command do", "what is the step statement", "step in {applesoft|basic}", "applesoft step statement", "what does step do in {applesoft|basic}",
   "how do i count by two in a basic loop", "how do i count down in a basic loop", "how do i count backwards in a for loop in basic"],
  "STEP sets how much the FOR counter changes each time around the loop. If STEP is left out, 1 is used.")
F(["does a for loop always run once in {applesoft|basic}", "when does a for loop check its limit in basic", "does applesoft check the loop at the end",
   "why did my for loop run once in {applesoft|basic}", "can a for loop run zero times in basic"],
  "The check takes place at the end of the loop, so the statements in a FOR loop are always executed at least once.")
F(["what does the if command do", "what is the if statement", "if in {applesoft|basic}", "applesoft if statement", "what does if do in {applesoft|basic}",
   "how do i test a condition in {applesoft|basic}", "how do i make a decision in {applesoft|basic}", "what does if then do in basic"],
  "IF tests an expression. If it is true, the statements after THEN on the same line are executed.")
F(["what does the then command do", "what is the then statement", "then in {applesoft|basic}", "applesoft then statement", "what does then do in {applesoft|basic}",
   "what comes after if in basic", "what happens when an if is false in basic"],
  "THEN follows IF. If the IF expression is false, the rest of the line is skipped.")
F(["what does goto do", "what is goto", "goto command", "what does the goto statement do", "how do i use goto", "applesoft goto",
   "how do i jump to a line in {applesoft|basic}"],
  "GOTO makes the program branch to the given line number, as in GOTO 250.")
F(["what does gosub do", "what is gosub", "gosub command", "what does the gosub statement do", "how do i use gosub", "applesoft gosub",
   "how do i call a subroutine in {applesoft|basic}", "how do i make a subroutine in {applesoft|basic}"],
  "GOSUB branches to a subroutine at the given line number. RETURN comes back to the statement after the GOSUB.")
F(["what does the return command do", "what is the return statement", "return in {applesoft|basic}", "applesoft return statement",
   "what does return do in {applesoft|basic}", "how do i end a subroutine in {applesoft|basic}", "how do i come back from a gosub"],
  "RETURN branches to the statement after the most recently executed GOSUB.")
F(["what does on goto do", "what is on goto", "on goto command", "what does the on goto statement do", "how do i use on goto", "applesoft on goto",
   "how do i branch on a value in {applesoft|basic}"],
  "ON X GOTO 100, 200, 300 branches to line 100 if X is 1, line 200 if X is 2, and so on.")
F(["what does on gosub do", "what is on gosub", "on gosub command", "what does the on gosub statement do", "how do i use on gosub", "applesoft on gosub"],
  "ON X GOSUB 100, 200, 300 calls the subroutine at line 100 if X is 1, line 200 if X is 2, and so on.")
F(["what does onerr do", "what is onerr", "onerr command", "what does onerr goto do", "how do i use onerr", "applesoft onerr",
   "how do i trap errors in {applesoft|basic}", "how do i catch an error in {applesoft|basic}", "how do i handle errors in {applesoft|basic}"],
  "ONERR GOTO sets the line number the program branches to when an error occurs, instead of halting with an error message.")
F(["what does the resume command do", "what is the resume command", "resume in {applesoft|basic}", "applesoft resume command",
   "what does resume do in {applesoft|basic}", "how do i return from an error routine in basic", "what does the resume statement do"],
  "RESUME, at the end of an error routine, executes again the statement in which the error occurred.")
F(["what does the pop command do", "what is the pop command", "pop in {applesoft|basic}", "applesoft pop command", "what does pop do in {applesoft|basic}",
   "how do i leave a subroutine without return in basic", "what does the pop statement do"],
  "POP removes one RETURN address from the stack. It turns the last GOSUB into a GOTO.")

# ---- variables and data ----------------------------------------------------
F(["what does the let command do", "what is the let statement", "let in {applesoft|basic}", "applesoft let statement", "what does let do in {applesoft|basic}",
   "how do i set a variable in {applesoft|basic}", "how do i assign a variable in {applesoft|basic}", "do i need let in basic"],
  "LET assigns a value to a variable, as in LET A = 5. The word LET is optional.")
F(["what does dim do", "what is dim", "dim command", "what does the dim statement do", "how do i use dim", "applesoft dim",
   "how do i make an array in {applesoft|basic}", "how do i define an array in {applesoft|basic}"],
  "DIM sets aside space for an array. DIM A(20) makes 21 elements, numbered 0 through 20.")
F(["how big can an array be in {applesoft|basic}", "does applesoft have arrays", "can applesoft arrays have more than one dimension",
   "does applesoft have string arrays", "does applesoft have two dimensional arrays", "what kinds of arrays does applesoft have"],
  "Applesoft has arrays of numbers or strings with one or more dimensions. The size is limited only by the available memory.")
F(["what does the data command do", "what is the data statement", "data in {applesoft|basic}", "applesoft data statement", "what does data do in {applesoft|basic}",
   "how do i store a list of values in a basic program", "what does the data statement do"],
  "DATA creates a list of values in the program that READ statements can use.")
F(["what does the read command do", "what is the read statement", "read in {applesoft|basic}", "applesoft read statement", "what does read do in {applesoft|basic}",
   "how do i read data statements in {applesoft|basic}", "what does the read statement do"],
  "READ assigns the next values from the DATA statements to its variables, as in READ A, B.")
F(["what does the restore command do", "what is the restore statement", "restore in {applesoft|basic}", "applesoft restore statement",
   "what does restore do in {applesoft|basic}", "how do i read the data again in {applesoft|basic}", "how do i go back to the first data item in basic"],
  "RESTORE makes the next READ start again from the first DATA value.")
F(["what does def fn do", "what is def fn", "def fn command", "what does the def fn statement do", "how do i use def fn", "applesoft def fn",
   "how do i define a function in {applesoft|basic}", "how do i make my own function in {applesoft|basic}"],
  "DEF FN defines a one line function with a single parameter. Use it later in the program as FN with its name.")
F(["what does the store command do", "what is the store command", "store in {applesoft|basic}", "applesoft store command", "what does store do in {applesoft|basic}",
   "how do i save an array to tape", "how do i save variables to tape in applesoft"],
  "STORE records an array of numbers on cassette tape. RECALL reads it back.")
F(["what does the recall command do", "what is the recall command", "recall in {applesoft|basic}", "applesoft recall command",
   "what does recall do in {applesoft|basic}", "how do i load an array from tape", "how do i load variables from tape in applesoft"],
  "RECALL reads an array of numbers from cassette tape that was saved with STORE.")

# ---- operators -------------------------------------------------------------
F(["what does the and operator do", "what is the and operator", "and in {applesoft|basic}", "applesoft and operator", "what does and do in {applesoft|basic}",
   "how do i test two conditions in {applesoft|basic}", "and operator"],
  "AND is true when both expressions are true.")
F(["what does the or operator do", "what is the or operator", "or in {applesoft|basic}", "applesoft or operator", "what does or do in {applesoft|basic}",
   "how do i test either of two conditions in {applesoft|basic}", "or operator"],
  "OR is true when either one or both expressions are true.")
F(["what does the not operator do", "what is the not operator", "not in {applesoft|basic}", "applesoft not operator", "what does not do in {applesoft|basic}",
   "how do i reverse a condition in {applesoft|basic}", "not operator"],
  "NOT is true when the expression is false.")
F(["what math can applesoft do", "what are the arithmetic operators in {applesoft|basic}", "what are the math operators in {applesoft|basic}",
   "can applesoft multiply and divide", "how do i do math in {applesoft|basic}", "can applesoft raise to a power"],
  "Applesoft has operators for addition, subtraction, multiplication, division and raising a number to a power.")
F(["what are the comparison operators in {applesoft|basic}", "how do i compare two numbers in {applesoft|basic}", "what are the relational operators in basic",
   "how do i test if two things are equal in basic", "can applesoft compare strings", "how do i compare in {applesoft|basic}"],
  "The comparison operators test for equal to, not equal to, less than and greater than. Strings are compared by alphabetic ranking.")
F(["what is the order of operations in {applesoft|basic}", "what is operator precedence in {applesoft|basic}", "which operator is done first in applesoft",
   "is and done before or in {applesoft|basic}", "what is the precedence of and or not in basic", "does applesoft multiply before it adds"],
  "Multiplication and division are done before addition and subtraction. NOT is done before AND, and AND is done before OR.")
F(["how do i join two strings in {applesoft|basic}", "how do i add strings together in {applesoft|basic}", "how do i concatenate strings in {applesoft|basic}",
   "what does the plus sign do with strings in basic", "how do i combine strings in {applesoft|basic}"],
  "The plus sign joins two strings together. The result can have at most 255 characters.")
# ---- math functions --------------------------------------------------------
F(["what does abs do", "what is abs", "abs function", "what does the abs function do", "how do i use abs", "applesoft abs",
   "how do i get the absolute value in {applesoft|basic}"],
  "ABS returns the absolute value of a number.")
F(["what does atn do", "what is atn", "atn function", "what does the atn function do", "how do i use atn", "applesoft atn",
   "how do i get the arctangent in {applesoft|basic}"],
  "ATN returns the arctangent of a number, in radians.")
F(["what does cos do", "what is cos", "cos function", "what does the cos function do", "how do i use cos", "applesoft cos",
   "how do i get the cosine in {applesoft|basic}"],
  "COS returns the cosine of a number, which must be in radians.")
F(["what does the sin function do in basic", "what is sin in basic", "sin function", "what does the sin function do", "how do i use the sin function", "applesoft sin",
   "how do i get the sine in {applesoft|basic}"],
  "SIN returns the sine of a number, which must be in radians.")
F(["what does the tan function do", "what is the tan function", "tan function", "tan in {applesoft|basic}", "how do i use the tan function", "applesoft tan",
   "how do i get the tangent in {applesoft|basic}"],
  "TAN returns the tangent of a number, which must be in radians.")
F(["what does exp do", "what is exp", "exp function", "what does the exp function do", "how do i use exp", "applesoft exp",
   "how do i raise e to a power in {applesoft|basic}"],
  "EXP returns the value of e raised to the power of a number.")
F(["what does the log function do", "what is the log function", "log in {applesoft|basic}", "applesoft log function", "what does log do in {applesoft|basic}",
   "how do i get a logarithm in {applesoft|basic}", "how do i get the natural log in {applesoft|basic}"],
  "LOG returns the natural logarithm of a number.")
F(["what does the int function do", "what is the int function", "int in {applesoft|basic}", "applesoft int function", "what does int do in {applesoft|basic}",
   "how do i round down in {applesoft|basic}", "how do i get a whole number in {applesoft|basic}"],
  "INT returns the largest integer less than or equal to a number.")
F(["what does rnd do", "what is rnd", "rnd function", "what does the rnd function do", "how do i use rnd", "applesoft rnd",
   "how do i get a random number in {applesoft|basic}", "how do i make a random number in {applesoft|basic}", "what does rnd 1 do"],
  "RND(1) returns a random number greater than or equal to 0 and less than 1.")
F(["what does rnd 0 do", "what is rnd 0", "what does rnd of zero do", "what does rnd with a negative number do", "how do i repeat a random sequence in basic",
   "how do i seed the random numbers in {applesoft|basic}"],
  "RND(0) returns the most recently generated random number. RND with a negative number begins a new sequence that can be repeated.")
F(["what does sgn do", "what is sgn", "sgn function", "what does the sgn function do", "how do i use sgn", "applesoft sgn",
   "how do i get the sign of a number in {applesoft|basic}"],
  "SGN returns minus 1 if the number is negative, 0 if it is 0, and 1 if it is positive.")
F(["what does sqr do", "what is sqr", "sqr function", "what does the sqr function do", "how do i use sqr", "applesoft sqr",
   "how do i get a square root in {applesoft|basic}"],
  "SQR returns the positive square root of a number.")

# ---- string functions ------------------------------------------------------
F(["what does the len function do", "what is the len function", "len in {applesoft|basic}", "applesoft len function", "what does len do in {applesoft|basic}",
   "how do i get the length of a string in {applesoft|basic}", "how do i count the characters in a string in basic"],
  "LEN returns the number of characters in a string, from 0 to 255.")
F(["what does the left function do", "what is the left function", "left in {applesoft|basic}", "applesoft left function", "what does left do in {applesoft|basic}",
   "how do i get the first characters of a string in {applesoft|basic}", "how do i get the start of a string in basic"],
  "LEFT$(A$,5) returns the leftmost 5 characters of the string A$.")
F(["what does the right function do", "what is the right function", "right in {applesoft|basic}", "applesoft right function",
   "what does right do in {applesoft|basic}", "how do i get the last characters of a string in {applesoft|basic}", "how do i get the end of a string in basic"],
  "RIGHT$(A$,5) returns the rightmost 5 characters of the string A$.")
F(["what does the mid function do", "what is the mid function", "mid in {applesoft|basic}", "applesoft mid function", "what does mid do in {applesoft|basic}",
   "how do i get part of a string in {applesoft|basic}", "how do i get the middle of a string in basic", "how do i get a substring in {applesoft|basic}"],
  "MID$(A$,4,9) returns 9 characters of A$, beginning with character 4. Without the 9, it returns the rest of the string.")
F(["what does str do", "what is str", "str function", "what does the str function do", "how do i use str", "applesoft str",
   "how do i turn a number into a string in {applesoft|basic}", "how do i convert a number to a string in basic"],
  "STR$ returns a string that represents the value of a number.")
F(["what does the val function do", "what is the val function", "val in {applesoft|basic}", "applesoft val function", "what does val do in {applesoft|basic}",
   "how do i turn a string into a number in {applesoft|basic}", "how do i convert a string to a number in basic"],
  "VAL returns the number at the start of a string. If the string does not start with a number, it returns 0.")
F(["what does asc do", "what is asc", "asc function", "what does the asc function do", "how do i use asc", "applesoft asc",
   "how do i get the ascii code of a character in {applesoft|basic}"],
  "ASC returns the ASCII code for the first character of a string.")
F(["what does chr do", "what is chr", "chr function", "what does the chr function do", "how do i use chr", "applesoft chr",
   "how do i print a character from its ascii code in basic", "how do i turn a code into a character in basic"],
  "CHR$ returns the character with the given ASCII code, from 0 to 255. PRINT CHR$(65) prints the letter A.")
F(["what does pdl do", "what is pdl", "pdl function", "what does the pdl function do", "how do i use pdl", "applesoft pdl",
   "how do i read a paddle in {applesoft|basic}", "how do i read the joystick in {applesoft|basic}"],
  "PDL returns the value, from 0 to 255, of a game paddle. The paddles are numbered 0 to 3.")

# ---- DOS 3.3 and ProDOS commands used from BASIC ---------------------------
F(["what does the catalog command do", "what is the catalog command", "catalog in {applesoft|basic}", "applesoft catalog command", "dos catalog command",
   "how do i see the files on a disk", "how do i list the files on a disk", "how do i get a directory of the disk"],
  "CATALOG displays the contents of the current disk directory.")
F(["what does brun do", "what is brun", "brun command", "what does the brun command do", "how do i use brun", "how do i run a binary file",
   "how do i run a machine language program from disk"],
  "BRUN with a name executes that binary file from disk.")
F(["what does bload do", "what is bload", "bload command", "what does the bload command do", "how do i use bload", "how do i load a binary file"],
  "BLOAD with a name loads that binary file from disk.")
F(["what does bsave do", "what is bsave", "bsave command", "what does the bsave command do", "how do i use bsave", "how do i save a binary file",
   "how do i save memory to disk"],
  "BSAVE saves memory to disk as a binary file. The form is BSAVE name, A address, L length.")
F(["how do i delete a file from basic", "what does the delete command do", "what is the delete command", "dos delete command", "how do i delete a file on disk",
   "how do i remove a file from a disk"],
  "DELETE with a name removes that file from the disk.")
F(["how do i rename a file from basic", "what does the rename command do", "what is the rename command", "dos rename command", "how do i rename a file on disk",
   "how do i change the name of a file"],
  "RENAME with the old name, a comma and the new name changes the name of a disk file.")
F(["how do i use a dos command in a basic program", "how do i use dos commands from a program", "what does chr 4 do", "what is chr 4",
   "how do i print a dos command", "what is control d for in basic"],
  "In a PRINT statement, CHR$(4) is the prefix that marks a DOS command.")
# ---- more how to -----------------------------------------------------------
F(["how do i make a delay in {applesoft|basic}", "how do i pause a program in {applesoft|basic}", "how do i slow down a basic program",
   "how do i wait a moment in {applesoft|basic}", "what is a delay loop", "how do i make a basic program wait"],
  "Use a delay loop, such as FOR PAUSE = 1 TO 1500: NEXT PAUSE.")
