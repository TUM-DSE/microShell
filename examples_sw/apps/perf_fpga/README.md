# Example benchmarking base read and write operations initiated by the FPGA

This performance benchmark measures the throughput and latency of the FPGA initiated read and write transfers. 

The results should (hopefully) point to the advantage the FPGA initiated transfers have over their CPU initiated counterparts. As all user logic in `Coyote` is virtualized, these transfers can use the same virtual address ranges available in the user space.

## Build

Hardware and software both use the target name `perf_fpga` (see `examples_hw/CMakeLists.txt` and `examples_sw/CMakeLists.txt`). No pre-built `perf_fpga` bitstream is included in `bitstreams/`, so the hardware has to be built first. From the repository root:

```bash
# hardware (inside the Vivado environment)
cd examples_hw && mkdir build_perf_fpga && cd build_perf_fpga
cmake ../ -DEXAMPLE=perf_fpga -DFDEV_NAME=u280
make project
make bitgen

# software
nix-shell shell.nix
cd examples_sw && mkdir build_perf_fpga && cd build_perf_fpga
cmake ../ -DEXAMPLE=perf_fpga
make
```

The executable is `examples_sw/build_perf_fpga/bin/test`. It takes no command-line options.

## Note

On Alveo platforms completion events fired by XDMA signal only the completion within the DMA engine (weird design choice within an XDMA core...). This doesn't measure the time it takes to actually write the data. To measure this, writeback memory should be polled. For this reason, the results will show a much smaller latency for write operations.

This is not the case in Enzian where measurements are actually measuring the correct completion.

## TODO

* Poll on writeback
* Printout results
