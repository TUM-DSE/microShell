# µShell design

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../img/ushell_ov_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../img/ushell_ov_light.svg">
  <img src="../img/ushell_ov_light.svg" alt="µShell as the path of one request: data from the host enters the stream switch, passes through one module per vFPGA with a capability check on every hop, and returns to the host only after the last module. The layer underneath comes from Coyote." width="860">
</picture>
</p>

## Mechanisms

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

## Where things live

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

## Status and roadmap

µShell is a research system, and we would rather tell you where the edges are
than have you find them. The shell mechanisms — the stream switch, the CEU and
the memory gateway — are implemented in RTL and are what the evaluation
measures. The following are open, and are good places to contribute:

- **Wiring the Dataflow API through to the shell registers.** Routes and memory
  capabilities are programmed with `cThread::ioSwitch()` and
  `cThread::memCap()`; see [`examples_sw/apps/pipeline`](../examples_sw/apps/pipeline/main.cpp)
  for the reference. `Dataflow` does not yet issue these calls itself, and its
  capability tree is not yet mirrored into the hardware capability registers.
- **Tighter hardware capabilities.** Per-buffer memory capabilities instead of
  one range per vFPGA, sender authentication at the receiving CEU, and
  violation reporting to the host.
- **The scheduler as a runtime service.** Component-aware scheduling currently
  lives in an example application ([`examples_sw/apps/scheduler`](../examples_sw/apps/scheduler))
  rather than in the runtime.
- **Card memory and networking.** Coyote's HBM/DDR and RDMA/TCP services are
  not yet carried through the CEU path.
- **More devices and newer tools.** Anything beyond the U280 and Vivado 2022.1.
- **More modules.** The library is seven modules; every new one makes every
  application cheaper to build.
