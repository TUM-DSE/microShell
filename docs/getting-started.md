# Getting started

## Prerequisites

- **FPGA**: AMD Alveo U280. The build flow inherits Coyote's other devices,
  but µShell has been developed and evaluated on the U280 only.
- **Vivado** and Vitis HLS: developed with 2022.1.
- **Linux**: developed and tested on Linux 6.9 only.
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
make                         # needs the headers of the running kernel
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

A successful run ends with `SIGNATURE MATCH`.

Run the script from the repository root with a JTAG cable attached and
`vivado` on the `PATH`. It assumes the card is at PCI address `e1:00.0`; set
`FPGA_BDF` if yours differs (`lspci -d 10ee:`). If Vivado needs a wrapper
command, set `VIVADO_WRAPPER`.

## Build a bitstream from source

Source Vivado's `settings64.sh` first.

```bash
mkdir build_hw && cd build_hw
cmake ../examples_hw -DEXAMPLE=digital_signature -DFDEV_NAME=u280
make project
make bitgen                  # several hours
```

The result is `build_hw/bitstreams/cyt_top.bit`; copy it (and `cyt_top.ltx`)
to `bitstreams/<name>.bit` to load it with `program_fpga.sh <name>`. All
hardware targets are listed in
[`examples_hw/CMakeLists.txt`](../examples_hw/CMakeLists.txt).

## Next steps

- [Modules and applications](examples.md)
- [Design](design.md)
- [Reproducing the paper](../REPRODUCE.md)
