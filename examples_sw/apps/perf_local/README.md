# Read/write benchmark for operations initiated by the CPU

This performance benchmark measures the throughput and latency of the CPU-initiated read and write transfers. `hMem` is the data buffer, `sg` is the struct that contains the transfer parameters, and `invoke` starts the transfer. `hMem` contains random data, the data is read and directly written back into that buffer.

Hint: Results of this benchmark are not checked for correctness.

## Build

From the repository root:

```bash
nix-shell shell.nix
cd examples_sw && mkdir build_perf_local && cd build_perf_local
cmake ../ -DEXAMPLE=perf_local
make
```

The executable is `examples_sw/build_perf_local/bin/test`. It expects a shell whose vFPGAs run the `examples_hw/apps/perf_local` design, i.e. one built from the hardware targets `static`, `1vfpga`, `2vfpga`, `4vfpga` or `8vfpga` in `examples_hw/CMakeLists.txt`. No pre-built bitstream for these targets is included in `bitstreams/`. Pass `-g` to match the number of vFPGAs in the loaded shell.

## Parameters

- `[--bitstream | -b] <string>` Path to a shell bitstream to load through shell reconfiguration before the benchmark (optional).
- `[--device | -d] <uint32_t>` Target FPGA device index (default is 0).
- `[--regions | -g] <uint32_t>` How many vFPGAs to use (default is 4).
- `[--hugepages | -h] <bool>` If huge pages are used (default is true).
- `[--mapped | -m] <bool>` If pages are mapped (default is true).
- `[--stream | -t] <bool>` If the data is streamed from the host (true) or card (false) memory (default is host).
- `[--repst | -r] <uint32_t>` Number of repetitions for the throughput benchmarks (default is 10000).
- `[--repsl | -l] <uint32_t>` Number of repetitions for the latency benchmarks (default is 100).
- `[--min_size | -n] <uint32_t>` Starting transfer size in bytes (default is 1024).
- `[--max_size | -x] <uint32_t>` Ending transfer size in bytes (default is 1024 * 1024).
