#!/bin/sh
# Run the Cortland disk in MAME.
#
#   tools/run_mame.sh                   ROM 01 machine, in a window (never full screen)
#   MACHINE=apple2gs tools/run_mame.sh  ROM 3 machine
#   RAM=1M tools/run_mame.sh            memory size (default 2M)
#   SOUND=auto tools/run_mame.sh        with sound (off by default: Cortland is silent, and on
#                                       some Macs MAME waits a minute for audio that never starts)
#   tools/run_mame.sh -debug            any more MAME options
#
# MAME needs the Apple IIgs ROM sets: put apple2gs.zip / apple2gsr1.zip (or
# folders) in a folder named roms/ here, or name another with ROMPATH.
ROOT=$(cd "$(dirname "$0")/.." && pwd)
ROMPATH=${ROMPATH:-$ROOT/roms}
mkdir -p "$ROOT/build/mame"
cd "$ROOT/build/mame" || exit 1
exec mame "${MACHINE:-apple2gsr1}" -rompath "$ROMPATH" -ramsize "${RAM:-2M}" -window -sound "${SOUND:-none}" \
  -flop3 "${DISK:-$ROOT/build/cortland.2mg}" \
  -skip_gameinfo -snapshot_directory "$ROOT/build/mame/snap" \
  -cfg_directory "$ROOT/build/mame/cfg" -nvram_directory "$ROOT/build/mame/nvram" "$@"
