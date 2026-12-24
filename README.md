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

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/ushell_ov_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="img/ushell_ov_light.svg">
  <img src="img/ushell_ov_light.svg" alt="µShell as the path of one request: on the host, an application is a dataflow graph of modules and µShell OS handles capabilities, IPC and scheduling; on the FPGA the request enters through the PCIe bridge and the secure data interconnect carries it from module to module, one per vFPGA, through a capability check on every hop, returning to the host only after the last one. The layer underneath comes from Coyote." width="860">
</picture>
</p>

## Why µShell?

<table>
<tr>
<td width="50%" valign="top">

### 🧩 Build once, reuse everywhere
Each hardware module lives in its own vFPGA. Every application that needs
an FFT or an AES core shares the one that is already there.

</td>
<td width="50%" valign="top">

### 🔀 Compose at run time
Modules are wired together by an on-chip interconnect. A new pipeline is a
register write, not a new bitstream.

</td>
</tr>
<tr>
<td valign="top">

### 🔒 Isolated in hardware
Every hop is checked against a capability. A module cannot choose where its
output goes or which memory it touches.

</td>
<td valign="top">

### ✍️ A few lines of C++
Describe an accelerator as a dataflow graph of tasks and buffers; µShell
takes care of the wiring and the permissions.

</td>
</tr>
<tr>
<td valign="top">

### ⏱️ Fewer reconfigurations
The scheduler knows which modules are loaded and reuses them instead of
reprogramming the FPGA.

</td>
<td valign="top">

### 🚀 Ready to run
Seven modules, five composed applications and pre-built bitstreams for the
Alveo U280, on top of Coyote's driver and build flow.

</td>
</tr>
</table>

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
