# Latency benchmark using the µShell hardware perf counter

This bring-up benchmark drives the µShell hardware perf-counter wrapper end-to-end. Two vFPGAs are routed through the on-chip ioSwitch so that the output of vFPGA 0 is consumed by vFPGA 1; the cycle counter captured by the hardware wrapper is read back and reported as latency. `hMem` is the data buffer, `sg` is the struct that contains the transfer parameters, and `invoke` starts the transfer. The matching hardware targets are `counter_dtu` and `counter_hbm` in `examples_hw/CMakeLists.txt`.

Hint: Results of this benchmark are not checked for correctness.

## Parameters

- `[--bitstream | -b] <string>` Shell bitstream to load (shell reconfiguration) before the run (optional).
- `[--device | -d] <uint32_t>` Target device (default is 0).
- `[--regions | -g] <uint32_t>` How many vFPGAs to use (default is 2).
- `[--hugepages | -h] <bool>` If huge pages are used (default is true).
- `[--mapped | -m] <bool>` If the buffers are allocated and mapped through the driver (`getMem`) or allocated in user space (`mmap`/`malloc`) and page-faulted on first use (default is true).
- `[--stream | -t] <bool>` If the data is streamed from the host (true) or card (false) memory (default is host).
- `[--repst | -r] <uint32_t>` Number of repetitions for the throughput benchmarks (default is 1; the throughput pass is compiled out unless `EN_THR_TESTS` is defined in `main.cpp`).
- `[--repsl | -l] <uint32_t>` Number of repetitions for the latency benchmarks (default is 5).
- `[--min_size | -n] <uint32_t>` Starting transfer size in bytes (default is 64).
- `[--max_size | -x] <uint32_t>` Ending transfer size in bytes (default is 64).
