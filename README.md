# µShell baseline (Coyote v2)

This is the `baseline` branch of the µShell repository. It contains the
comparison baseline used to evaluate µShell: the same five end-to-end
applications (audio processing, digital signature, secure storage, signed
compression, speech recognition) written against an essentially unmodified
[Coyote](https://github.com/fpgasystems/Coyote) v2 FPGA shell.

µShell itself is on the
[`master` branch](https://github.com/TUM-DSE/microShell/tree/master) of
[TUM-DSE/microShell](https://github.com/TUM-DSE/microShell). The full
evaluation flow, including the steps that use this branch for the baseline
data points, is described in
[`REPRODUCE.md`](https://github.com/TUM-DSE/microShell/blob/master/REPRODUCE.md)
on `master`.

## What is here

### Applications

Each application exists as a hardware design under `examples_hw/apps/` and a
host program under `examples_sw/apps/`. The name in the first column is the
value passed to `-DEXAMPLE=` for both the hardware and the software build.

| `EXAMPLE` | Short alias | Description |
|---|---|---|
| `audio_processing` | `audio_direct` | FFT, quantize and RLE composed in one vFPGA |
| `digital_signature` | `digital_direct` | SHA-256 and RSA composed in one vFPGA |
| `secure_storage` | `secure_direct` | RLE and AES-CTR composed in one vFPGA |
| `signed_compression` | `signed_direct` | RLE and RSA composed in one vFPGA |
| `speech_recognition` | `speech_direct` | FFT and SVM composed in one vFPGA |
| `audio_processing_cpusync` | `audio_cpu` | FFT, quantize, RLE on three vFPGAs; the host CPU copies data between stages |
| `digital_signature_cpusync` | `digital_cpu` | SHA-256, RSA on two vFPGAs, CPU in between |
| `secure_storage_cpusync` | `secure_cpu` | RLE, AES-CTR on two vFPGAs, CPU in between |
| `signed_compression_cpusync` | `signed_cpu` | RLE, RSA on two vFPGAs, CPU in between |
| `speech_recognition_cpusync` | `speech_cpu` | FFT, SVM on two vFPGAs, CPU in between |

Further targets:

- Single modules (hardware and software): `aes_ctr`, `fft`, `quantize`, `rle`,
  `rsa`, `sha256`, `svm`. Sources are in `examples_hw/apps/modules/` and
  `examples_sw/apps/modules/`.
- `perf_fpga` (hardware and software): FPGA-initiated read/write benchmark.
- `perf_local` (software only): CPU-initiated read/write benchmark. Its
  hardware design `examples_hw/apps/perf_local` has no `EXAMPLE` target of its
  own; it is the vFPGA loaded by the hardware-only targets `static`, `1vfpga`,
  `2vfpga`, `4vfpga` and `8vfpga`.
- `resource_usage` (hardware only): all seven modules on separate vFPGAs in
  one shell, used for utilization reports.

The authoritative lists are [examples_hw/CMakeLists.txt](examples_hw/CMakeLists.txt)
and [examples_sw/CMakeLists.txt](examples_sw/CMakeLists.txt).

### Pre-built bitstreams

[`bitstreams/`](bitstreams/) holds pre-built U280 bitstreams (`.bit`) and
their debug probe files (`.ltx`) for the five applications, in a flat
directory:

| File stem | Built from |
|---|---|
| `audio_direct_top`, `digital_direct_top`, `secure_direct_top`, `signed_direct_top`, `speech_direct_top` | the composed targets (`audio_processing`, ...) |
| `audio_cpu_top`, `digital_cpu_top`, `secure_cpu_top`, `signed_cpu_top`, `speech_cpu_top` | the `_cpusync` targets |
| `audio_coyote_top`, `digital_coyote_top`, `secure_coyote_top`, `signed_coyote_top`, `speech_coyote_top` | copies of the corresponding `*_direct_top` files (byte-identical), under the name used by the end-to-end comparison scripts |

There are no pre-built bitstreams for the single modules, `perf_fpga`,
`static`, the `<n>vfpga` targets or `resource_usage`; these have to be built
from source.

### Repository layout

```
examples_hw/
├── CMakeLists.txt        # hardware EXAMPLE targets
└── apps/                 # vFPGA designs: five applications, modules/, perf_fpga, perf_local
examples_sw/
├── CMakeLists.txt        # software EXAMPLE targets
└── apps/                 # host programs: five applications, their _cpusync variants, modules/, perf_fpga, perf_local
sw/                       # Coyote host library (cThread, cSched, cRnfg, ...) and sw/util/hot_reset.sh
driver/                   # Coyote Linux kernel driver (coyote_drv)
hw/                       # Coyote shell HDL, IP, constraints, static checkpoints
cmake/, scripts/          # Coyote build flow (CMake modules, Vivado Tcl templates)
bitstreams/               # pre-built bitstreams, see above
evaluation/               # evaluation scripts, data and plots; overwritten from the master branch by a GitHub workflow, do not edit here
program_fpga.sh           # program a bitstream from bitstreams/ and load the driver
run_vivado.sh, auto_fpga.tcl   # helpers called by program_fpga.sh
shell.nix                 # Nix environment for host-side builds
```

## Requirements

- A Xilinx Alveo U280. The pre-built bitstreams and the commands below target
  this card (`-DFDEV_NAME=u280`).
- Linux with kernel headers for the running kernel, to build the driver.
- [Nix](https://nixos.org/download.html). `shell.nix` provides the host-side
  build environment (cmake, boost, ...).
- Vivado and Vitis HLS for building bitstreams, and Vivado (hardware manager)
  for programming over JTAG. `program_fpga.sh` and the commands below start
  Vivado through a wrapper command named `xilinx-shell`, which is not part of
  this repository; it has to exist on the host and put `vivado` on the `PATH`.

The evaluation in the paper was run on a host with two AMD EPYC 7413 CPUs,
Linux 6.9.0-rc7 (NixOS 23.11) and Vivado 2022.x.

## Build and run

The steps below use `audio_processing` and its pre-built bitstream. The other
applications work the same way with the names from the tables above.

### 1. Clone

```bash
git clone -b baseline https://github.com/TUM-DSE/microShell.git microShell-baseline
cd microShell-baseline
```

The `hw/services/network` submodule is only needed for builds with networking
enabled, which none of the `EXAMPLE` targets in this branch use.

### 2. Build the driver

```bash
cd driver
make
cd ..
```

This builds `driver/coyote_drv.ko` against the running kernel
(`/lib/modules/$(uname -r)/build`). If the kernel build tree is elsewhere, as
on NixOS, pass it explicitly:

```bash
make KERNELDIR=/path/to/kernel/build
```

No pre-compiled driver is included; `program_fpga.sh` expects
`driver/coyote_drv.ko` to exist.

### 3. Build the host program

```bash
nix-shell shell.nix
cd examples_sw && mkdir build_audio_processing && cd build_audio_processing
cmake ../ -DEXAMPLE=audio_processing
make
exit
```

The executable is always called `test` and is placed in
`examples_sw/build_audio_processing/bin/`.

### 4. Program the FPGA

`program_fpga.sh` takes the bitstream file stem, i.e. the file name in
`bitstreams/` without the `.bit` extension, and must be run from the
repository root:

```bash
sudo bash ./program_fpga.sh audio_direct_top
```

The script unloads `coyote_drv`, programs `bitstreams/<stem>.bit` over JTAG
(using `bitstreams/<stem>.ltx` if present), hot-resets the PCIe device,
loads `driver/coyote_drv.ko` and sets `vm.nr_hugepages=1024`. The PCI address
of the FPGA is hard-coded as `e1:00.0` in `program_fpga.sh`; change both
occurrences if your card is at a different address (see `lspci`).

### 5. Run

```bash
cd examples_sw/build_audio_processing/bin
sudo ./test                 # default size
sudo ./test -s 1048576      # explicit size
```

All application and module programs accept `-s <size>`; most also accept
`-r <reps>`. The size constraints differ per program (for example a multiple
of 32 or 64); see the option list at the top of `main()` in the respective
`examples_sw/apps/.../main.cpp`. For a `_cpusync` program, program the
matching `*_cpu_top` bitstream first.

## Building bitstreams from source

```bash
xilinx-shell
cd examples_hw && mkdir build_<example> && cd build_<example>
cmake ../ -DEXAMPLE=<name> -DFDEV_NAME=u280
make project
make bitgen
```

`<name>` is any hardware `EXAMPLE` target listed above. A build takes several
hours. The result is written to
`examples_hw/build_<example>/bitstreams/cyt_top.bit` (and `cyt_top.ltx`). To
program it with `program_fpga.sh`, copy it into the top-level `bitstreams/`
directory under a name of your choice and pass that name:

```bash
cp examples_hw/build_<example>/bitstreams/cyt_top.bit bitstreams/<stem>.bit
cp examples_hw/build_<example>/bitstreams/cyt_top.ltx bitstreams/<stem>.ltx
sudo bash ./program_fpga.sh <stem>
```

## Evaluation

The `evaluation/` directory is a copy of `evaluation/` on the `master` branch
and is kept in sync automatically, so changes made to it on this branch are
overwritten. The scripts that measure the baseline take the path to a checkout
of this branch as an argument. How to run them, and which figure or table each
one produces, is described in
[`REPRODUCE.md`](https://github.com/TUM-DSE/microShell/blob/master/REPRODUCE.md)
on `master`.

## Troubleshooting

- **`program_fpga.sh` fails at `insmod`**: `driver/coyote_drv.ko` has not been
  built (step 2), or was built for a different kernel than the one running.
- **`program_fpga.sh` reports "device ... not found"**: the hard-coded PCI
  address `e1:00.0` does not match your card.
- **Programming fails in Vivado**: check that `bitstreams/<stem>.bit` exists
  for the stem you passed, and that `xilinx-shell` is available to the user
  running the script.
- **Not enough hugepages**: `cat /proc/sys/vm/nr_hugepages` should report at
  least 1024; set it with `sudo sysctl -w vm.nr_hugepages=1024`.
- **Host program hangs**: kill it and program the FPGA again before retrying.

## License and attribution

This branch is a derivative of
[Coyote](https://github.com/fpgasystems/Coyote), developed by the Systems
Group at ETH Zurich. The shell, driver, host library and build flow are
Coyote's; the applications under `examples_hw/apps/` and `examples_sw/apps/`
were added for the µShell evaluation.

The code is released under the MIT license, see [LICENSE.md](LICENSE.md).
Files derived from Coyote keep their original copyright headers; the
corresponding third-party license text is reproduced in `LICENSE.md`.

## Citation

```bibtex
@inproceedings{ushell,
    author = {Jiyang Chen and Anubhav Panda and Harshavardhan Unnibhavi and Atsushi Koshiba and Pramod Bhatotia},
    title = {{µShell}: A Microkernel-based {FPGA} Shell Architecture},
    booktitle = {20th USENIX Symposium on Operating Systems Design and Implementation (OSDI 26)},
    year = {2026},
    isbn = {978-1-939133-55-7},
    address = {Seattle, WA},
    pages = {2103--2126},
    url = {https://www.usenix.org/conference/osdi26/presentation/chen-jiyang},
    publisher = {USENIX Association},
    month = jul
}
```
