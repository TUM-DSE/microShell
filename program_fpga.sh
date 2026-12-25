#!/usr/bin/env bash
# Program the FPGA with bitstreams/<label>.bit, re-enumerate the card and load the driver.
#
#   sudo bash ./program_fpga.sh <label> [repo-root]
#
#   FPGA_BDF        PCI address of the card (default e1:00.0; find yours with `lspci -d 10ee:`)
#   VIVADO_WRAPPER  command that runs a script with Vivado on PATH
#                   (default: xilinx-shell if installed, otherwise none)
set -e

if [ -z "$1" ]; then
  echo "usage: $0 <label> [repo-root]" >&2
  exit 1
fi
if [ -n "$2" ]; then
  cd "$2"
fi
BDF="${FPGA_BDF:-e1:00.0}"
if [ -z "${VIVADO_WRAPPER+x}" ] && command -v xilinx-shell >/dev/null; then
  VIVADO_WRAPPER=xilinx-shell
fi
if [ ! -f "bitstreams/$1.bit" ]; then
  echo "$PWD/bitstreams/$1.bit not found" >&2
  exit 1
fi

echo "programming $1 from $PWD"
sudo rmmod coyote_drv 2>/dev/null || true
sudo bash sw/util/hot_reset.sh "$BDF" || true   # the card may not be on the bus yet

if [ -n "$VIVADO_WRAPPER" ]; then
  $VIVADO_WRAPPER ./run_vivado.sh "$1"
else
  bash ./run_vivado.sh "$1"
fi

sudo bash sw/util/hot_reset.sh "$BDF"
sudo insmod driver/coyote_drv.ko
sudo sysctl -w vm.nr_hugepages=1024
