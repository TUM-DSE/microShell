# vFPGA-to-vFPGA pipeline bring-up

This bring-up test drives the on-chip ioSwitch to compose multi-vFPGA pipelines, either through the host or directly between vFPGAs, and reports the latency per transfer size. Exactly one of `EN_DIRECT_TESTS` (default), `EN_INTER_2_TESTS` or `EN_INTER_3_TESTS` in `main.cpp` selects the topology. `hMem` is the data buffer, `sg` is the struct that contains the transfer parameters, and `invoke` starts the transfer. This app is also the host side of the §6.3 capability/buffer-update measurement, see [REPRODUCE.md](../../../REPRODUCE.md).

Hint: Results of this benchmark are not checked for correctness.

## Parameters

- `[--bitstream | -b] <string>` Shell bitstream to load (shell reconfiguration) before the run (optional).
- `[--device | -d] <uint32_t>` Target device (default is 0).
- `[--regions | -g] <uint32_t>` How many vFPGAs to use (default is 2).
- `[--hugepages | -h] <bool>` If huge pages are used (default is true).
- `[--mapped | -m] <bool>` If the buffers are allocated and mapped through the driver (`getMem`) or allocated in user space (`mmap`/`malloc`) and page-faulted on first use (default is true).
- `[--stream | -t] <bool>` If the data is streamed from the host (true) or card (false) memory (default is host).
- `[--repst | -r] <uint32_t>` Number of repetitions for the throughput benchmarks (default is 1; the throughput pass is compiled out unless `EN_THR_TESTS` is defined in `main.cpp`).
- `[--repsl | -l] <uint32_t>` Number of repetitions for the latency benchmarks (default is 1).
- `[--min_size | -n] <uint32_t>` Starting transfer size in bytes (default is 1024).
- `[--max_size | -x] <uint32_t>` Ending transfer size in bytes (default is 1024).
