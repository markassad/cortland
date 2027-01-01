# Cortland - a tiny language model for the Apple IIgs.
#
# There are two models on the disk: tech (the machine, the 65816, Applesoft) and
# games.  KB=tech or KB=games picks one where a target is about one model.
#
#   make               assemble (Merlin32), export both models, build build/cortland.2mg and .po
#   make train         train both models again (about an hour each) -> model/tech.pt, model/games.pt
#   make test          boot the disk in MAME, chat with each model, compare with the Python reference
#                      (and the web page's JavaScript with it too, which needs node)
#   make run           boot the disk in MAME in a window
#   make chat KB=tech  talk to the Python reference in this terminal
#   make phrasing      how well each model copes with questions worded in unusual ways
#   make site          copy the models into docs/model/ for the web page (part of make)
#   make serve         show the web page at http://localhost:8000
#
# Needs: merlin32, python3; for training a venv with PyTorch (see README.md);
# for test/run MAME and the Apple IIgs ROM sets (ROMPATH, see tools/run_mame.sh).

PY      ?= .venv/bin/python
B       := build
KBS     := tech games
KB      ?= tech
CORPUS  := train/data.py train/corpus.py train/games_data.py train/iigs_facts.py $(wildcard train/kb_*.py)

all: $(B)/cortland.2mg site

# the web page in docs/ runs the same model files
site: $(foreach k,$(KBS),$(B)/$(k)/data0.bin) $(B)/splash.bin $(B)/ui_tech.bin
	@for k in $(KBS); do mkdir -p docs/model/$$k; cp $(B)/$$k/data0.bin $(B)/$$k/blob.bin $(B)/$$k/model.json docs/model/$$k/; done
	cp $(B)/splash.png docs/loading.png
	cp $(B)/ui.png docs/chat.png
	cp $(B)/ui_pick.png docs/pick.png

$(B)/%.bin: src/%.s
	@mkdir -p $(B)
	cd src && merlin32 -V . $*.s > ../$(B)/$*.log; \
	  if grep -q "Error" ../$(B)/$*.log; then grep -A6 "Error" ../$(B)/$*.log; rm -f $*.bin; exit 1; fi
	mv src/$*.bin $@
	@mv src/$*.bin_*.txt $(B)/ 2>/dev/null; rm -f src/_FileInformation.txt src/error_output.txt

$(B)/%/data0.bin: model/%.pt tools/export.py $(CORPUS)
	$(PY) tools/export.py model/$*.pt $(B)/$*

$(B)/splash.bin: tools/mksplash.py
	@mkdir -p $(B)
	$(PY) tools/mksplash.py $@ $(B)/splash.png

$(B)/ui_tech.bin: tools/mkui.py tools/mksplash.py tools/font8x8_basic.h
	@mkdir -p $(B)
	$(PY) tools/mkui.py $(B)/uidata.bin $(B)/ui_tech.bin $(B)/ui_games.bin $(B)/pick.bin $(B)/ui.png

$(B)/cortland.2mg: $(B)/boot.bin $(B)/cortland.bin $(B)/splash.bin $(B)/ui_tech.bin $(foreach k,$(KBS),$(B)/$(k)/data0.bin) tools/mkdisk.py
	python3 tools/mkdisk.py $(B) $(foreach k,$(KBS),$(B)/$(k)) $@ $(B)/cortland.po

train:
	@mkdir -p model
	cd train && for k in $(KBS); do CORTLAND_KB=$$k ../$(PY) train.py --out ../model/$$k.pt || exit 1; done

chat: $(B)/$(KB)/data0.bin
	$(PY) tools/infer.py $(B)/$(KB)

run: $(B)/cortland.2mg
	tools/run_mame.sh

# The IIgs (in MAME, sampling off) must say exactly what the Python reference says.
# For the second model the test presses Tab first, as you would.
MACHINE ?= apple2gsr1
test: $(B)/cortland.2mg site
	$(MAKE) -j2 $(foreach k,$(KBS),test-$(k))

# both at once: each MAME has its own settings folder.   CHAT_MODEL: which card to pick
test-tech: N := 1
test-games: N := 2
test-%:
	@mkdir -p $(B)/mame/$*
	$(PY) tools/check.py expect tools/test_$*.txt $(B)/$* > $(B)/expect_$*.txt
	CHAT_IN=$(CURDIR)/tools/test_$*.txt CHAT_OUT=$(CURDIR)/$(B)/got_$*.txt CHAT_GREEDY=1 CHAT_MODEL=$(N) MACHINE=$(MACHINE) \
	  tools/run_mame.sh -video none -nothrottle -seconds_to_run 1500 \
	  -cfg_directory $(CURDIR)/$(B)/mame/$* -nvram_directory $(CURDIR)/$(B)/mame/$* \
	  -autoboot_script $(CURDIR)/tools/mame_chat.lua > /dev/null
	$(PY) tools/check.py compare $(B)/expect_$*.txt $(B)/got_$*.txt
	node tools/check_js.mjs $*

# only the web page's JavaScript against the Python reference: needs no emulator
test-js: site
	@for k in $(KBS); do $(PY) tools/check.py expect tools/test_$$k.txt $(B)/$$k > $(B)/expect_$$k.txt && node tools/check_js.mjs $$k || exit 1; done

phrasing: $(foreach k,$(KBS),$(B)/$(k)/data0.bin)
	@for k in $(KBS); do echo "== $$k"; $(PY) tools/check.py phrasing tools/phrasing_$$k.txt $(B)/$$k; done

serve: site
	cd docs && python3 -m http.server 8000

clean:
	rm -rf $(B)

.PHONY: all site train chat run test test-js phrasing serve clean
.SECONDARY:
