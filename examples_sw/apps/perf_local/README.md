# Latency benchmark for CPU-initiated transfers chained across two vFPGAs

This performance benchmark measures the latency of CPU-initiated local transfers through the chained `perf_local` kernel: vFPGA 0 writes to the host, the host polls the buffer, then vFPGA 1 reads the data back (ul0 -> host -> ul1), using one `cThread` per vFPGA. `hMem` is the data buffer, `sg` is the struct that contains the transfer parameters, and `invoke` starts the transfer. The transfer size is doubled from the starting to the ending size.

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
- `[--max_size | -x] <uint32_t>` Ending transfer size in bytes (default is 1024 * 1024).
