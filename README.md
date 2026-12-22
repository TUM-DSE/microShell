# µShell

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.md)

# _A microkernel for FPGAs_

µShell is an open-source FPGA shell that applies the microkernel principle to
hardware acceleration. Instead of synthesising an accelerator as one monolithic
bitstream, µShell deploys small, single-purpose hardware modules (FFT, AES,
SHA-256, RSA, ...) into separate, isolated vFPGAs and composes them into
end-to-end accelerators at run time. Modules talk to each other directly on the
chip through a programmable stream switch, every module is confined by
hardware-checked capabilities, and the host describes the whole accelerator as
a dataflow graph in a few lines of C++.

µShell is a spin-off of [Coyote](https://github.com/fpgasystems/Coyote), the
FPGA operating system from the Systems Group at ETH Zurich. Coyote provides the
foundation — vFPGAs, the memory-management unit, the host driver and the build
flow — and µShell rethinks what runs on top of it. See
[Relationship to Coyote](#relationship-to-coyote).

## Motivation

FPGA shells such as Coyote made accelerators multi-tenant: several applications
share one device, each in its own reconfigurable region. But inside a region,
an accelerator is still a monolith. A speech-recognition pipeline and an
audio-compression pipeline both contain an FFT, yet each carries its own copy,
each is placed and routed as a unit for hours, and swapping one for the other
means a partial reconfiguration that takes tens of milliseconds. The moment
two stages live in different regions, their data has to bounce through the host
CPU, which costs most of the performance that the FPGA was bought for.

Operating systems met the same problem decades ago and answered it with the
microkernel: keep the trusted core minimal, split everything else into small
isolated components, and make communication between components fast and
explicitly authorised. µShell brings that structure to the FPGA:

- **Components instead of monoliths.** A hardware module is built once and
  reused by every application that needs it.
- **Composition instead of synthesis.** Connecting module A to module B is a
  register write that takes microseconds, not a new bitstream.
- **Authority instead of trust.** A module cannot choose where its output goes
  or which memory it touches; the shell decides, and checks in hardware.

## Design

```
            host application
        ┌───────────────────────┐
        │  Dataflow graph (C++) │   tasks, buffers, edges, capabilities
        └──────────┬────────────┘
                   │ driver / config registers
  ─────────────────┼──────────────────────────────────────────── FPGA
                   ▼
        ┌─────────────────────────────────────────────┐
        │            on-chip stream switch            │◄──► host streams
        └───▲──────────────▲──────────────▲───────────┘
            │              │              │
        ┌───┴────┐     ┌───┴────┐     ┌───┴────┐
        │  CEU   │     │  CEU   │     │  CEU   │   capability enforcement
        ├────────┤     ├────────┤     ├────────┤
        │ vFPGA0 │     │ vFPGA1 │     │ vFPGA2 │   one module each
        │ sha256 │     │  rsa   │     │  ...   │
        └───┬────┘     └───┬────┘     └───┬────┘
        ┌───┴──────────────┴──────────────┴───┐
        │   memory gateway  →  TLB / MMU      │   bounds + rights per vFPGA
        └─────────────────────────────────────┘
```

**Modules.** A module is an ordinary Coyote-style user design (RTL or HLS)
with AXI4-Stream in and out. It contains no µShell-specific logic, so existing
kernels can be reused as they are. Each module occupies its own vFPGA.

**Dynamic IPC.** All vFPGA streams and host streams meet in an on-chip
AXI4-Stream crossbar. Where a module's output goes — to another module or back
to the host — is decided by a route held in a shell register, so a pipeline is
rewired at run time without touching the bitstream. Stages chained on the chip
skip host memory entirely.

**Capability enforcement.** Each vFPGA sits behind a capability enforcement
unit (CEU) that owns the route on the module's behalf: user logic has no signal
with which to pick its own destination. On the memory side, every DMA request
a vFPGA issues passes through a default-deny memory gateway that checks it
against a base/bound/rights capability before it reaches the TLB; a request
outside the capability is dropped.

**Dataflow API.** On the host, an accelerator is a graph of tasks and buffers.
The `ushell::Dataflow` API builds it, validates it, and carries a capability
tree with delegation, revocation and expiry for the objects in the graph.

**Component-aware scheduling.** Because applications are made of shared
modules, a scheduler can prefer the waiting application whose modules are
already loaded, and reconfigure only what is missing.

## What it looks like

A digital-signature accelerator — SHA-256 feeding RSA, each in its own vFPGA —
from [`examples_sw/apps/digital_signature`](examples_sw/apps/digital_signature/main.cpp):

```cpp
#include "ushell.hpp"
using namespace ushell;

Dataflow sign("digital_signature");

Task& sha256 = sign.add_task("sha256_task", "processing");
Task& rsa    = sign.add_task("rsa_task",    "processing");

Buffer& input     = sign.add_buffer(max_size,             "input_buffer");
Buffer& hash      = sign.add_buffer(SHA256_DIGEST_LENGTH, "hash_buffer");
Buffer& signature = sign.add_buffer(RSA_OUTPUT_SIZE,      "signature_buffer");

sign.to(input, sha256.in)
    .to(sha256.out, hash)
    .to(hash, rsa.in)
    .to(rsa.out, signature);

if (!sign.check()) return EXIT_FAILURE;
sign.execute(size);
```

## Features

- Composable hardware modules, one per vFPGA, reusable across applications
- Run-time programmable on-chip routing between vFPGAs — no reconfiguration
  to change a pipeline
- Per-vFPGA capability enforcement unit and default-deny memory gateway in the
  shell
- C++ dataflow-graph API with a delegable, revocable capability tree
- Seven ready-made modules and five composed applications
- Monolithic variants of every application for side-by-side comparison
- Shells with 2, 3, 4, 6 and 8 vFPGAs
- Everything Coyote's flow already gives you: RTL and HLS user logic, partial
  reconfiguration, a CMake-driven build, a Linux driver

## Results at a glance

Measured on an Alveo U280; the full methodology is in [REPRODUCE.md](REPRODUCE.md).

- **Composition is orders of magnitude cheaper than reconfiguration.**
  Installing a component's capabilities takes a few microseconds and
  allocating its buffers a few hundred, against roughly 58 ms for a partial
  reconfiguration.
- **Modularity costs little.** Composed µShell pipelines run at 94–98 % of the
  throughput of the same application on the Coyote baseline.
- **Module reuse pays off in scheduling.** In our scheduling experiment the
  component-aware policy needs 3–5× fewer reconfigurations than FIFO on mixed
  workloads, and completes them 22–31 % sooner.
- **Less host code to get wrong.** Host programs written against the dataflow
  API have 30–50 % lower cyclomatic complexity than their Coyote equivalents.

<div align="center">
  <img src="evaluation/plots/e2e_6.1/e2e.png" width="95%"/>
  <br/>
  <em>End-to-end throughput of five composed applications: µShell, a monolithic variant, and the Coyote baseline.</em>
</div>

<br/>

<div align="center">
  <img src="evaluation/plots/deployment_6.3/reconfig_overhead.png" width="50%"/>
  <br/>
  <em>Deploying an accelerator of 1–4 components: µShell capability and buffer updates vs. partial reconfiguration.</em>
</div>

<br/>

<div align="center">
  <img src="evaluation/plots/scheduling_6.2/sched.png" width="95%"/>
  <br/>
  <em>Component-aware scheduling vs. FIFO.</em>
</div>

## Modules and applications

Modules live in [`examples_hw/apps/modules`](examples_hw/apps/modules):
`aes-ctr`, `fft`, `quantize`, `rle`, `rsa`, `sha256`, `svm`.

| Application          | Modules chained        | `EXAMPLE` target      | Pre-built bitstream  |
|----------------------|------------------------|-----------------------|----------------------|
| Audio processing     | fft → quantize → rle   | `audio_processing`    | `audio_ushell_top`   |
| Digital signature    | sha256 → rsa           | `digital_signature`   | `digital_ushell_top` |
| Secure storage       | aes-ctr, rle           | `secure_storage`      | `secure_ushell_top`  |
| Signed compression   | rle → rsa              | `signed_compression`  | `signed_ushell_top`  |
| Speech recognition   | fft → svm              | `speech_recognition`  | `speech_ushell_top`  |

Each application also has a `<name>_monolithic` target (bitstreams
`*_mono_top`), and [`bitstreams/`](bitstreams/) carries the corresponding
Coyote-baseline builds (`*_coyote_top`). The baseline sources are on the
[`baseline` branch](https://github.com/TUM-DSE/microShell/tree/baseline).

# Getting started

## Prerequisites

- **FPGA**: AMD Alveo U280. The build flow inherits Coyote's device list
  (U55C, U200, U250, U280, VCU118, Enzian), but µShell has been developed and
  evaluated on the U280 only.
- **Vivado**: developed with 2022.1.
- **Linux**: developed on Linux 6.9.
- **CMake** ≥ 3.5 with a C++17 compiler and Boost. A [`shell.nix`](shell.nix)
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
[`examples_sw/CMakeLists.txt`](examples_sw/CMakeLists.txt).

## Program the FPGA and run

Pre-built U280 bitstreams are in [`bitstreams/`](bitstreams/).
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
listed in [`examples_hw/CMakeLists.txt`](examples_hw/CMakeLists.txt).

# Repository layout

```
microShell/
├── hw/                   # the shell
│   ├── hdl/dtu/          #   capability enforcement unit, route gates
│   ├── hdl/mmu/          #   stream switch, memory gateway, MMU
│   └── hdl/shell/        #   config registers
├── sw/{include,src}/     # host runtime: ushell.hpp (Dataflow), dfg.hpp, cThread
├── driver/               # Linux kernel driver
├── examples_hw/apps/     # modules/ and composed applications
├── examples_sw/apps/     # host programs, mirroring examples_hw
├── scripts/, cmake/      # build flow
├── bitstreams/           # pre-built U280 bitstreams
├── evaluation/           # scripts, data and plots for the paper
└── REPRODUCE.md          # step-by-step paper reproduction
```

# Project status and roadmap

µShell is a research system, and we would rather tell you where the edges are
than have you find them. The shell mechanisms — the stream switch, the CEU and
the memory gateway — are implemented in RTL and are what the evaluation
measures. The following are open, and are good places to contribute:

- **Wiring the Dataflow API through to the shell registers.** Routes and memory
  capabilities are programmed with `cThread::ioSwitch()` and
  `cThread::memCap()`; see [`examples_sw/apps/pipeline`](examples_sw/apps/pipeline/main.cpp)
  for the reference. `Dataflow` does not yet issue these calls itself, and its
  capability tree is not yet mirrored into the hardware capability registers.
- **Tighter hardware capabilities.** Per-buffer memory capabilities instead of
  one range per vFPGA, sender authentication at the receiving CEU, and
  violation reporting to the host.
- **The scheduler as a runtime service.** Component-aware scheduling currently
  lives in an example application ([`examples_sw/apps/scheduler`](examples_sw/apps/scheduler))
  rather than in the runtime.
- **Card memory and networking.** Coyote's HBM/DDR and RDMA/TCP services are
  not yet carried through the CEU path.
- **More devices and newer tools.** Anything beyond the U280 and Vivado 2022.1.
- **More modules.** The library is seven modules; every new one makes every
  application cheaper to build.

# Reproducing the paper

All figures and tables of the evaluation can be regenerated from the data in
[`evaluation/data`](evaluation/data), or re-measured from scratch. The
step-by-step flow is in [REPRODUCE.md](REPRODUCE.md); the Coyote baseline it
compares against is on the
[`baseline` branch](https://github.com/TUM-DSE/microShell/tree/baseline).

# Contributing and discussion

Questions, bug reports and ideas are welcome through
[issues](https://github.com/TUM-DSE/microShell/issues), and pull requests
against `master` are welcome too. If you are building something on µShell, or
have a module that others could reuse, we would like to hear about it.

# Relationship to Coyote

µShell started as a fork of [Coyote](https://github.com/fpgasystems/Coyote)
and would not exist without it. The vFPGA abstraction, the MMU and TLBs, the
driver, the build flow and much of the host runtime are Coyote's work; µShell
adds the stream switch, the capability enforcement unit, the memory gateway and
the dataflow API on top. If you need a mature, general-purpose FPGA shell with
networking, card memory, GPU integration and a Python runtime, use Coyote. If
you want to build accelerators out of small, isolated, reusable components,
that is what µShell is for.

# Citation

A paper describing µShell is in preparation; a reference will be added here
once it is available. As µShell builds on Coyote, please also cite:

```bibtex
@inproceedings{coyote_v2,
    author = {Ramhorst, Benjamin and Korolija, Dario and Heer, Maximilian Jakob and Dann, Jonas and Liu, Luhao and Alonso, Gustavo},
    title = {Coyote v2: Raising the Level of Abstraction for Data Center FPGAs},
    year = {2025},
    publisher = {Association for Computing Machinery},
    doi = {10.1145/3731569.3764845},
    booktitle = {Proceedings of the ACM SIGOPS 31st Symposium on Operating Systems Principles},
    series = {SOSP '25}
}

@inproceedings{coyote,
    author = {Dario Korolija and Timothy Roscoe and Gustavo Alonso},
    title = {Do {OS} abstractions make sense on FPGAs?},
    booktitle = {14th {USENIX} Symposium on Operating Systems Design and Implementation ({OSDI} 20)},
    year = {2020},
    pages = {991--1010},
    publisher = {{USENIX} Association}
}
```

# License

µShell is released under the MIT License; see [LICENSE.md](LICENSE.md).
Portions derived from Coyote keep their original copyright headers and licence
terms, which are reproduced in the same file.
