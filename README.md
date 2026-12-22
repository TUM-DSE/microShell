<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/ushell_logo_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="img/ushell_logo_light.svg">
  <img src="img/ushell_logo_light.svg" alt="µShell" width="340">
</picture>
</p>

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.md)
[![Paper: OSDI '26](https://img.shields.io/badge/Paper-OSDI%20'26-b45c12.svg)](https://www.usenix.org/conference/osdi26/presentation/chen-jiyang)

# _A microkernel for FPGAs_

µShell is an open-source FPGA shell that applies the microkernel principle to
hardware acceleration. Instead of synthesising an accelerator as one monolithic
bitstream, µShell deploys small, single-purpose hardware modules (FFT, AES,
SHA-256, RSA, ...) into separate, isolated vFPGAs and composes them into
end-to-end accelerators at run time. µShell is a spin-off of
[Coyote](https://github.com/fpgasystems/Coyote), the FPGA operating system
from the Systems Group at ETH Zurich, and builds on its vFPGAs, memory
management, driver and build flow.

µShell was published at [OSDI '26](https://www.usenix.org/conference/osdi26/presentation/chen-jiyang),
where it received the Distinguished Artifact Award.

## Motivation

FPGA shells made accelerators multi-tenant, but inside its region each
accelerator is still a monolith. Two pipelines that both need an FFT each carry
their own copy, each is placed and routed as a unit for hours, and switching
between them costs a partial reconfiguration. Split the stages across regions
instead, and their data has to bounce through the host CPU.

Operating systems answered the same problem with the microkernel: keep the
trusted core small, split everything else into isolated components, and make
communication between them fast and explicitly authorised. µShell brings that
structure to the FPGA. A module is built once and reused by every application
that needs it; connecting two modules is a register write rather than a new
bitstream; and a module cannot choose where its output goes or which memory it
touches — the shell decides, and checks in hardware.

## Features

- Composable hardware modules, one per vFPGA, reusable across applications
- Run-time programmable on-chip routing between vFPGAs, with no
  reconfiguration to change a pipeline
- Per-vFPGA capability enforcement and a default-deny memory gateway
- C++ dataflow-graph API with a delegable, revocable capability tree
- Component-aware scheduling that reuses modules which are already loaded
- Seven ready-made modules and five composed applications, each with a
  monolithic variant for comparison
- Coyote's flow underneath: RTL and HLS user logic, partial reconfiguration,
  CMake-driven builds, a Linux driver

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/ushell_ov_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="img/ushell_ov_light.svg">
  <img src="img/ushell_ov_light.svg" alt="µShell as the path of one request: data from the host enters the stream switch, passes through one module per vFPGA with a capability check on every hop, and returns to the host only after the last module. The layer underneath comes from Coyote." width="860">
</picture>
</p>

# Documentation & Examples

- [Getting started](docs/getting-started.md) — build the driver and a host
  application, program the FPGA, run, and build bitstreams from source
- [Modules and applications](docs/examples.md) — what ships with µShell and a
  complete dataflow example
- [Design](docs/design.md) — the stream switch, capability enforcement, the
  memory gateway, and the project's status and roadmap
- [Evaluation](evaluation/README.md) and [REPRODUCE.md](REPRODUCE.md) —
  results, and how to regenerate every figure of the paper

The Coyote baseline that µShell is compared against is on the
[`baseline` branch](https://github.com/TUM-DSE/microShell/tree/baseline).

# Getting started

## Prerequisites

- **FPGA**: AMD Alveo U280
- **Vivado**: developed with 2022.1
- **Linux**: developed on Linux 6.9
- **CMake** ≥ 3.5, a C++17 compiler and Boost; a [`shell.nix`](shell.nix) with
  all host-side dependencies is provided

## Download

```bash
git clone https://github.com/TUM-DSE/microShell
```

## Getting-started example

With the driver and a host application built, a pre-built bitstream gets a
two-module accelerator running in two commands:

```bash
sudo bash ./program_fpga.sh digital_ushell_top
sudo ./build_sw/bin/test
```

The full walk-through is in [docs/getting-started.md](docs/getting-started.md).

# Contributing & Discussions

µShell is a research system under active development, and the
[roadmap](docs/design.md#status-and-roadmap) lists where help is most useful.
Questions, bug reports and ideas are welcome through
[issues](https://github.com/TUM-DSE/microShell/issues), and so are pull
requests against `master`.

# Citation

If you use µShell, please cite:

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

µShell builds on Coyote; if you use it, please also cite:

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
