# Cortland

![The chat screen](docs/chat.png)

A small language model that boots from a 3.5" disk on an Apple IIgs. The chat screen is
laid out like a present-day assistant (dark page, message bubbles, a box to type in), drawn
in Super Hi-Res with 320 and 640 mode lines mixed. It can hold a simple conversation, and it
knows the Apple IIgs: its 259 released and 69 unreleased games, its hardware, the 65C816 and
its instruction set, the Ensoniq sound chip, how to write software for it, and Applesoft BASIC
(866 facts in all).

It follows the ideas of *Sweep*, a 4-bit language model for the Microbee: whole words as
tokens, 4-bit weights, whole-number arithmetic only.

| | |
|---|---|
| Models | two on one disk: Tech (the machine, 65816, sound chip, Applesoft) and Games; a screen at the start asks which, and Tab brings it back |
| Weights | Tech 885,808, Games 515,408, of 4 bits |
| Words known | Tech 3,407, Games 3,340 |
| Program | 5.6 KB of 65816 assembly (Merlin32) |
| Disk space used | 795 KB of 800 KB |
| Memory needed | 1.25 MB on a ROM 01 (a 1 MB card), 1 MB on a ROM 3 |
| Boot to prompt | Tech 49 s on a ROM 01, 43 s on a ROM 3; Games 32 s on a ROM 01 (MAME), behind a Super Hi-Res loading picture |
| Speed | Tech about 2 words a second, Games about 4, at 2.8 MHz |

How it works is explained in `docs/index.html`, which is also the GitHub Pages site (see below).

## Try it

Download the finished disk, `cortland.2mg` or `cortland.po`, from the
[latest release](../../releases/latest). Nothing has to be built.

- **On a real Apple IIgs:** write `cortland.po` (or `.2mg`) to an 800K disk, or use a Floppy Emu
  or similar, and boot from slot 5. The disk has no file system; it only boots. It has been
  tested in MAME, and runs on a real IIgs from a Booti card.
- **In MAME:** put the Apple IIgs ROM sets, `apple2gsr1.zip` and `apple2gs.zip`, in a folder named
  `roms/`. They are Apple's and are not included. Then:

      mame apple2gsr1 -rompath roms -ramsize 1280K -window -flop3 cortland.2mg

- **Without either:** the web page in `docs/` runs the same two models in JavaScript:

      python3 -m http.server -d docs      # then open http://localhost:8000

Choose a model with the arrow keys and Return. Tab brings that choice back, and Escape switches
between the chat screen and a plain 80-column text terminal.

## Build and test

Needs `merlin32` and `python3`, a Python venv with PyTorch and NumPy, and for the tests MAME (with
the ROMs, as above) and `node`:

    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

    make          # assemble, export the models, build build/cortland.2mg and .po, update docs/model
    make run      # boot it in MAME, in a window
    make test     # boot in MAME, chat with both models, compare every reply with the Python reference
    make phrasing # unusually worded questions: Tech answers 66 of 73, Games 33 of 36
    make chat KB=tech   # talk to the Python reference in this terminal (or KB=games)
    make train    # train both models again, then run make
    make serve    # the web page at http://localhost:8000

`tools/run_mame.sh` takes `MACHINE=apple2gs` (ROM 3; the default is `apple2gsr1`, ROM 01),
`RAM=1280K`, `ROMPATH=...` and `SOUND=auto` (sound is off by default).

### Releases

GitHub Actions (`.github/workflows/disk.yml`) builds the disk on every push to `main`. Pushing a
version tag also publishes a release with the disk attached:

    git tag v1.0 && git push origin v1.0

It cannot boot the disk, because that needs Apple's ROM, so run `make test` before making a tag.

## Training on a Linux machine

`train/` also runs on an NVIDIA GPU. `pixi.toml` describes the environment. In a clone of this
repository on that machine:

    pixi run gpu                  # does PyTorch see the GPU?
    pixi run train-tech           # or train-games; writes build/model_tech.pt

Copy the result to `model/tech.pt` (or `games.pt`), bring it back through git, and run `make`. The
model has to be trained on the same `train/` files that `make` then uses.

## The questions Claude wrote

`train/kb_questions.json` holds about 20,000 ways of asking for the 866 facts that Tech knows.
Claude wrote them from our answers; the answers themselves are untouched. One question for each
fact is never trained on:

    .venv/bin/python tools/heldout.py build/tech -v     # 53% answered exactly right; lists misses

To write them again after changing the facts (this costs money: about $3 for all of them in
January 2027), use `tools/paraphrase.py`, which needs the `ant` command, signed in:

    ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart

## The web page

`docs/` is a complete static site. The terminal at the top runs the same two model files
the IIgs loads (`data0.bin` and `blob.bin` in `docs/model/tech` and `docs/model/games`), which `make` copies there. To
publish it, push the repository to GitHub and choose *Settings > Pages > Deploy from a
branch > main, /docs*.

## Files

    src/boot.s            block 0: loads the program from the boot slot
    src/cortland.s        the program: screen, keyboard, disk, code generator, encoder, word loop
    train/corpus.py       the conversation: what it says, and the ways of asking
    train/iigs_facts.py   facts about the Apple IIgs
    train/kb_*.py         hardware, the 65C816 and the sound chip, programming, Applesoft BASIC
    train/kb_questions.json   more ways to ask for each fact, written by Claude
    train/games_data.py   the list of games
    train/data.py         tokenizer, features, training examples (the 65816 code follows this)
    train/train.py        quantization-aware training
    tools/export.py       trained model -> the two files on the disk
    tools/infer.py        the model in plain Python integers, reading those two files
    tools/mksplash.py     draws and packs the 320x200 loading picture
    tools/mkui.py         the chat screen: font, picture, and the layout written out in Python
    tools/test_*.txt, tools/phrasing_*.txt   test questions for each model
    tools/heldout.py      asks Tech the questions that were kept out of its training
    tools/paraphrase.py   has Claude write the extra questions
    tools/mkdisk.py       builds the disk image
    tools/mame_chat.lua   types messages into the emulated IIgs and records the replies
    model/tech.pt, model/games.pt   the trained models

Changing what Cortland says (anything in `train/`) changes its word list, so the model has
to be trained again: `make train && make`.

## Sources

The facts about the IIgs and the list of games come from Wikipedia's "Apple IIGS",
"Apple GS/OS" and "List of Apple IIGS games" articles (CC BY-SA 4.0), read in January 2027.
Cortland knows the games on that list and no others. The other facts were put into new
words from the sources listed at the top of each `train/kb_*.py` file. The chat screen's font
is font8x8 by Daniel Hepper (public domain).

Cortland was designed, written and trained with Claude (Anthropic). Apple IIgs is a trademark of
Apple Inc., which has nothing to do with this project.

## Licence

- The code is under the MIT licence: see `LICENSE`.
- What Cortland knows is adapted in part from Wikipedia, so the facts, the list of games and the
  questions in `train/` (`corpus.py`, `iigs_facts.py`, `games_data.py`, `kb_*`), the models made from them
  (`model/`, `docs/model/`) and the disk images are under CC BY-SA 4.0: see `LICENSE-DATA`.
