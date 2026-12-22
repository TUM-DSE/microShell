# Getting started

## Prerequisites

- **FPGA**: AMD Alveo U280. The build flow inherits Coyote's device list
  (U55C, U200, U250, U280, VCU118, Enzian), but µShell has been developed and
  evaluated on the U280 only.
- **Vivado**: developed with 2022.1.
- **Linux**: developed on Linux 6.9.
- **CMake** ≥ 3.5 with a C++17 compiler and Boost. A [`shell.nix`](../shell.nix)
  with all host-side dependencies is provided.

## Download

```bash
git clone https://github.com/TUM-DSE/microShell
cd microShell
```

## Build the driver

```bash
cd driver
make KERNELDIR=/lib/modules/$(uname -r)/build
cd ..
```

## Build a host application

```bash
nix-shell shell.nix          # or bring your own cmake, gcc and boost
mkdir build_sw && cd build_sw
cmake ../examples_sw -DEXAMPLE=digital_signature
make
cd ..
```

The binary is `build_sw/bin/test`. All `EXAMPLE` targets are listed in
[`examples_sw/CMakeLists.txt`](../examples_sw/CMakeLists.txt).

## Program the FPGA and run

Pre-built U280 bitstreams are in [`bitstreams/`](../bitstreams/).
`program_fpga.sh` takes a bitstream name without its extension, loads it with
Vivado, re-scans PCIe, inserts the driver and reserves huge pages:

```bash
sudo bash ./program_fpga.sh digital_ushell_top
sudo ./build_sw/bin/test
```

The script assumes the card is at PCI address `e1:00.0` and that Vivado is
reachable through an `xilinx-shell` wrapper; adjust both for your machine.

## Build a bitstream from source

```bash
mkdir build_hw && cd build_hw
cmake ../examples_hw -DEXAMPLE=digital_signature -DFDEV_NAME=u280
make project
make bitgen                  # several hours
```

The result is `build_hw/bitstreams/cyt_top.bit`. All hardware targets are
listed in [`examples_hw/CMakeLists.txt`](../examples_hw/CMakeLists.txt).

## Next steps

- [Modules and applications](examples.md)
- [Design](design.md)
- [Reproducing the paper](../REPRODUCE.md)
