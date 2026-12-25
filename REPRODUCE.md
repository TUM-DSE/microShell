# Reproducing the µShell paper

Detailed instructions to rebuild the artifacts behind every figure and table
in §6 (Evaluation) of the paper.

The µShell repository (this branch) holds the modular shell, runtime, and
example apps. The Coyote v2 baseline lives on the
[`baseline` branch](https://github.com/TUM-DSE/microShell/tree/baseline) and is
referenced below as `/path/to/baseline`. A checkout of this branch is
referenced as `/path/to/microShell`.

## Contents

- [Build environment](#build-environment)
- [Building from source](#building-from-source)
  - [Hardware bitstreams](#hardware-bitstreams)
  - [Host software](#host-software)
- [Pre-built bitstreams](#pre-built-bitstreams)
- §6.1 [End-to-end performance — Figure 11](#61-end-to-end-performance--figure-11)
- §6.2 [Scheduling improvements — Figure 12](#62-scheduling-improvements--figure-12)
- §6.3 [Application-deployment overheads — Figure 13](#63-application-deployment-overheads--figure-13)
- §6.4 [Programmability — Table 5](#64-programmability--table-5)
- §6.5 [Resource overheads — Figures 4–5, Table 6](#65-resource-overheads--figures-45-table-6)
- [Artifact claims](#artifact-claims)

## Build environment

All host-side commands run inside `nix-shell shell.nix`. Vivado bitstream
generation runs inside `xilinx-shell`. Bitstream generation and FPGA tests
can run on the same host or be split across a build host and an FPGA host;
the per-section steps below assume the latter, with bitstream files copied
between hosts as needed.

The plot and extract scripts under [`evaluation/scripts/`](evaluation/scripts/)
use paths relative to that directory, so run them with
`evaluation/scripts/` as the working directory
(e.g. `cd evaluation/scripts && python3 e2e_6.1/plot_e2e.py`).

## Building from source

### Hardware bitstreams

```bash
xilinx-shell
cd examples_hw && mkdir build_<example> && cd build_<example>
cmake ../ -DEXAMPLE=<name> -DFDEV_NAME=u280
make project
make bitgen     # 3–4 h on U280
```

`EXAMPLE` targets — see [examples_hw/CMakeLists.txt](examples_hw/CMakeLists.txt):

- Composed apps: `audio_processing`, `digital_signature`, `secure_storage`, `signed_compression`, `speech_recognition` (each with a `_monolithic` variant)
- Single modules: `aes_ctr`, `fft`, `quantize`, `rle`, `rsa`, `sha256`, `svm`
- Scalability sweep (baseline only): `1vfpga`, `2vfpga`, `4vfpga`, `8vfpga`
- µShell shell variants: `dtu`, `dtu_3`, `ceu_3`, `ceu_4`, `ceu_6`
- Scheduler experiments: `schedule_6`, `schedule_8`
- Bring-ups: `static`, `perf_local_2`, `perf_fpga`, `counter_dtu`, `counter_hbm`

The bitstream lands at `examples_hw/build_<example>/bitstreams/cyt_top.bit`.

> Note: the parallel bitgen launchers and staging helpers used in the sections
> below (`e2e_6.1/compile_hw_*.sh`, `e2e_6.1/stage_bitstreams_e2e.sh`,
> `effectiveness_2/compile_bitgen_effectiveness.sh`,
> `effectiveness_2/stage_bitstreams_effectiveness.sh`,
> `scalability_2/compile_scalability.sh`) currently ship with an `exit 0` guard
> at the top and do nothing until it is removed. The pre-built bitstreams are
> the default path.

### Host software

```bash
nix-shell shell.nix
cd examples_sw && mkdir build_<example> && cd build_<example>
cmake ../ -DEXAMPLE=<name>
make
./bin/test                    # default size
./bin/test -s 1048576         # 1 MB transfer (examples that take -s)
```

Available SW `EXAMPLE` targets: see [examples_sw/CMakeLists.txt](examples_sw/CMakeLists.txt).

## Pre-built bitstreams

If a Vivado run fails or you want to skip the 3–4 h bitgen step, the
[`bitstreams/`](bitstreams/) directory ships known-good bitstreams from the
paper run, as flat labelled files:

```
bitstreams/
├── audio_ushell_top.{bit,ltx}     audio_mono_top.{bit,ltx}     audio_coyote_top.{bit,ltx}
├── digital_ushell_top.{bit,ltx}   digital_mono_top.{bit,ltx}   digital_coyote_top.{bit,ltx}
├── secure_ushell_top.{bit,ltx}    secure_mono_top.{bit,ltx}    secure_coyote_top.{bit,ltx}
├── signed_ushell_top.{bit,ltx}    signed_mono_top.{bit,ltx}    signed_coyote_top.{bit,ltx}
├── speech_ushell_top.{bit,ltx}    speech_mono_top.{bit,ltx}    speech_coyote_top.{bit,ltx}
├── perf_local.{bit,ltx}           # known-good image, also used to reset the FPGA between §6.1 runs
├── 6_2_sched.{bit,ltx}            # §6.2 scheduling
├── 6_3_cap.{bit,ltx}              # §6.3 capability/buffer updates
├── 6_3_pr.{bit,ltx}               # §6.3 partial reconfiguration
└── cyt_top_pr_time_3_0807/        # §6.3 partial bitstreams: shell_top.bin, config_<n>/vfpga_c<n>_0.bin
```

`<app>_ushell_top` is the composed pipeline on µShell, `<app>_mono_top` the
monolithic variant on µShell, and `<app>_coyote_top` the Coyote baseline
(§6.1). `6_3_pr.bit` is the same image as `cyt_top_pr_time_3_0807/cyt_top.bit`.

To program a pre-built bitstream, pass its label (file name without
extension) from the repository root:

```bash
sudo bash ./program_fpga.sh <label>      # e.g. perf_local, audio_ushell_top, 6_2_sched
```

`program_fpga.sh` resolves `<label>` to `bitstreams/<label>.bit` (plus
`bitstreams/<label>.ltx` if present), hot-resets the card, loads
`driver/coyote_drv.ko` (build the driver first), and sets
`vm.nr_hugepages=1024`. The FPGA's PCI address defaults to `e1:00.0`; set
`FPGA_BDF` if yours differs.

The §6.1 driver script [`evaluation/scripts/e2e_6.1/run_e2e.sh`](evaluation/scripts/e2e_6.1/run_e2e.sh)
picks up the labelled bitstreams in `bitstreams/` on its own, so no copying
is needed.

---

## §6.1 End-to-end performance — Figure 11

Compares throughput and latency of the five composed applications across
three configurations: Coyote v2 baseline, µShell, and a single-binary
monolithic variant on µShell.

### Step 1 — bitstreams (build host)

```bash
cd evaluation/scripts
bash e2e_6.1/compile_hw_ushell.sh   /path/to/microShell   # composed + monolithic
bash e2e_6.1/compile_hw_baseline.sh /path/to/baseline     # composed only

# after reviewing the timing reports, promote cyt_top.{bit,ltx} to the labelled names:
bash e2e_6.1/stage_bitstreams_e2e.sh /path/to/baseline /path/to/microShell
```

Builds run in parallel tmux sessions; attach with `tmux attach -t bitgen_<short>_<system>`
(e.g. `bitgen_audio_ushell`, `bitgen_audio_mono`, `bitgen_audio_coyote`).

The pre-built `<app>_{ushell,mono,coyote}_top` bitstreams in
[`bitstreams/`](bitstreams/) cover this step, so it can be skipped.

### Step 2 — measure on the FPGA host

```bash
cd evaluation/scripts
bash e2e_6.1/run_e2e.sh /path/to/baseline /path/to/microShell
# optional: --sizes 8192,262144,1048576   (default: 8 KB, 256 KB, 1 MB)
```

The script enters `nix-shell` at the baseline root on its own. For each
(app, system) pair it programs the labelled bitstream, builds the host
software (incremental), runs `./test` once per transfer size, and appends one
row tagged `source=measured`. Run it several times for averaged numbers and
error bars.

> Note: the script currently drives the monolithic bitstream and host
> application for both the `ushell` and `ushell_mono` systems.

CSV:
- `evaluation/data/e2e_6.1/e2e.csv`

Columns: `app, system, size_bytes, throughput_MBps, latency_ns, n_reps, stddev_MBps, source, timestamp`.
Failure and timeout logs land in `evaluation/data/e2e_6.1/e2e_logs/`.

### Step 3 — plot

```bash
python3 e2e_6.1/plot_e2e.py
# → evaluation/plots/e2e_6.1/e2e.{png,pdf}
```

> Note: `e2e.csv` ships pre-populated with `source=paper` rows, so the plot
> renders before any measurement. Measured rows take precedence per cell;
> cells with no measurement fall back to the paper row.

---

## §6.2 Scheduling improvements — Figure 12

Compares µShell's component-aware scheduler against Coyote's FIFO scheduler
on three component-shared applications (digital signature, signed compression,
audio processing). Five sub-plots: end-to-end latency, reconfiguration count,
average response time, 95% tail response time, deadline misses.

### Step 1 — collect data

Program the pre-built `6_2_sched` bitstream
([`bitstreams/6_2_sched.bit`](bitstreams/)) from the repository root:

```bash
sudo bash ./program_fpga.sh 6_2_sched
```

The scheduler experiment lives in
[`examples_sw/apps/scheduler/`](examples_sw/apps/scheduler/). Build it like
any other example:

```bash
cd examples_sw && mkdir build_scheduler && cd build_scheduler
cmake ../ -DEXAMPLE=scheduler
make
cp ../../evaluation/scripts/scheduling_6.2/run_*.sh .
bash ./run_coyote.sh    # FIFO policy          (./bin/test -p 0 -t {8,12,16})
bash ./run_ushell.sh    # component-aware one  (./bin/test -p 1 -t {8,12,16})
```

The runs deploy 8, 12, and 16 application instances every 20 ms. Each run
ends by printing the five metrics (`Experiment finished duration (ms)`,
`Reconfiguration count`, `Average response time`, `Response time (95%)`,
`Deadline misses`).

The plot reads one row per run, `<tasks>,<value>,<Coyote|uShell>`, from the
`sched_*.csv` files in `evaluation/data/scheduling_6.2/`; the paper-run data
is shipped there.

> Note: the scheduler client on this branch only prints the metrics; it does
> not append them to the `sched_*.csv` files (the `master-legacy` version
> did). Add new rows by hand. `scheduling_6.2/init_csv.sh` creates
> header-only CSVs in the current directory — do not copy those over the
> shipped data.

### Step 2 — plot

```bash
cd evaluation/scripts
python3 scheduling_6.2/plot_sched.py
# Reads: evaluation/data/scheduling_6.2/sched_{latency,reconfig,resp_avg,resp_95,deadline}.csv
# → evaluation/plots/scheduling_6.2/sched.{png,pdf}
```

---

## §6.3 Application-deployment overheads — Figure 13

Measures the cost of deploying multi-component accelerators: µShell's
capability/buffer updates vs. Coyote's partial-reconfiguration cost, for
configurations of 1–4 user-logic components. Two separate bitstreams feed
the figure — one for the capability/buffer path, one for partial
reconfiguration.

### Step 1 — collect capability/buffer-update timings

Program the pre-built `6_3_cap` bitstream
([`bitstreams/6_3_cap.bit`](bitstreams/)) and run the
[`pipeline`](examples_sw/apps/pipeline) host app, which exercises capability
and buffer updates. From the repository root:

```bash
sudo bash ./program_fpga.sh 6_3_cap
mkdir build_pipe_sw && cd build_pipe_sw
cmake ../examples_sw/ -DEXAMPLE=pipeline -DCMAKE_POLICY_VERSION_MINIMUM=3.5
make

sudo ./bin/test >> reconfig_cap.log
cp reconfig_cap.log ../evaluation/data/deployment_6.3/
```

### Step 2 — collect partial-reconfiguration timings

Program a second bitstream, the pre-built `6_3_pr`
([`bitstreams/6_3_pr.bit`](bitstreams/)), and drive it with the
[`perf_service`](examples_sw/apps/perf_service) server + client. The server
publishes a perf_local accelerator; the client sequentially reconfigures
1–4 components and triggers each with `-1 true`. The server loads
`shell_top.bin` and `vfpga_c<n>_0.bin` from its working directory; these
partial bitstreams ship in
[`bitstreams/cyt_top_pr_time_3_0807/`](bitstreams/cyt_top_pr_time_3_0807/).
Open two terminals on the FPGA host, both starting at the repository root:

```bash
# Terminal 1 — server
sudo bash ./program_fpga.sh 6_3_pr
mkdir build_perf_server_sw && cd build_perf_server_sw
cp ../bitstreams/cyt_top_pr_time_3_0807/shell_top.bin .
cp ../bitstreams/cyt_top_pr_time_3_0807/config_*/*.bin .
cmake ../examples_sw/ -DEXAMPLE=perf_server -DCMAKE_POLICY_VERSION_MINIMUM=3.5
make
sudo ./bin/test
```

```bash
# Terminal 2 — client
mkdir build_perf_client_sw && cd build_perf_client_sw
cmake ../examples_sw/ -DEXAMPLE=perf_client -DCMAKE_POLICY_VERSION_MINIMUM=3.5
make
sudo ./bin/test -1 true
```

The PR timings land in the system journal. Capture them:

```bash
journalctl -n 100 > reconfig_pr.log
cp reconfig_pr.log ../evaluation/data/deployment_6.3/
```

The server keeps running as a daemon; kill its `test` process before
programming another bitstream, otherwise the driver cannot be unloaded.

### Step 3 — extract and plot

`extract_reconfig.py` parses both logs and writes a merged
`reconfig_times.csv`; `plot_reconfig_overhead.py` consumes that CSV.

```bash
cd evaluation/scripts
python3 deployment_6.3/extract_reconfig.py
# Reads:  evaluation/data/deployment_6.3/reconfig_{cap,pr}.log
# Writes: evaluation/data/deployment_6.3/reconfig_times.csv
python3 deployment_6.3/plot_reconfig_overhead.py
# → evaluation/plots/deployment_6.3/reconfig_overhead.{png,pdf}

python3 reconfig_2/plot_reconf_analysis.py    # supplementary breakdown (Figure 6)
# → evaluation/plots/reconfig_2/reconf_analysis.{png,pdf}
```

> Note: `extract_reconfig.py` looks for the lines `Mem allocation done in`,
> `Object capability done in`, `Memory capability done in` (in
> `reconfig_cap.log`) and `Reconfiguration done in` (in `reconfig_pr.log`).
> The shipped paper-run logs contain them, but the `pipeline` app and the
> runtime scheduler on this branch no longer print them (the `master-legacy`
> versions did). Do not overwrite the shipped logs with a capture that lacks
> these lines — the extraction fails on an empty match.

---

## §6.4 Programmability — Table 5

Source lines of code (SLoC) and cyclomatic complexity (CC) of the host
applications, baseline vs. µShell. Table 5 in the paper; this repo also
produces a grouped bar chart of the same data.

### Step 1 — measure

Requires `scc` and `jq`. Both are available via Nix:
`nix-shell -p scc jq`.

```bash
cd evaluation/scripts
bash complexity_6.4/measure_complexity_baseline.sh /path/to/baseline
bash complexity_6.4/measure_complexity_ushell.sh   /path/to/microShell
```

CSVs:
- `/path/to/baseline/evaluation/data/complexity_6.4/complexity_baseline_results.csv`
- `/path/to/microShell/evaluation/data/complexity_6.4/complexity_ushell_results.csv`

Columns: `app_name, variant, files, lines, blanks, comments, code, complexity, timestamp`.
The µShell CSV has two rows per app (`composed` and `monolithic`).

### Step 2 — plot

```bash
python3 complexity_6.4/extract_complexity.py \
    --baseline-csv /path/to/baseline/evaluation/data/complexity_6.4/complexity_baseline_results.csv \
    --ushell-csv   /path/to/microShell/evaluation/data/complexity_6.4/complexity_ushell_results.csv
# Prints the Table 5 rows to stdout

python3 complexity_6.4/plot_complexity.py \
    --baseline-csv /path/to/baseline/evaluation/data/complexity_6.4/complexity_baseline_results.csv \
    --ushell-csv   /path/to/microShell/evaluation/data/complexity_6.4/complexity_ushell_results.csv
# → evaluation/plots/complexity_6.4/complexity.{png,pdf}
```

Both scripts default to the two CSVs shipped in this repo's
`evaluation/data/complexity_6.4/` when the flags are omitted.

> `modularity_2/plot_app_modularity.py` is unrelated supplementary material
> (Figure 1) — it draws a literature-survey breakdown of accelerator module
> categories with hardcoded counts from the paper, not from these CSVs.

---

## §6.5 Resource overheads — Figures 4–5, Table 6

Three sub-experiments: the per-vFPGA resource budget under different
scalability targets (Figure 4), resource-usage breakdown across components
(Figure 5, Table 6), and the FPGA-acceleration-effectiveness comparison
(direct on-FPGA chaining vs. CPU-orchestrated chaining).

### Scalability — Figure 4

```bash
cd evaluation/scripts
bash scalability_2/compile_scalability.sh /path/to/baseline
# Builds 1vfpga, 2vfpga, 4vfpga, 8vfpga bitstreams in
# /path/to/baseline/examples_hw/<n>vfpga/.

# On the build host, dump the per-hierarchy utilization of each routed
# checkpoint (repeat for n = 1, 2, 4, 8):
cd /path/to/baseline/examples_hw
xilinx-shell
vivado -mode tcl -source /path/to/microShell/evaluation/scripts/extract_util.tcl -tclargs <n>vfpga
# opens  <n>vfpga/checkpoints/shell_routed.dcp
# writes <n>vfpga/util_<n>vfpga.csv

cd /path/to/microShell/evaluation/scripts
python3 scalability_2/plot_scalability.py --baseline /path/to/baseline
# → evaluation/plots/scalability_2/scalability_analysis.{png,pdf}
```

`plot_scalability.py` reads the merged
`evaluation/data/scalability_2/scalability.csv` (shipped). Only when that
file is absent does it rebuild it from the four `util_<n>vfpga.csv` dumps, so
remove it to plot from fresh builds.

Resource per vFPGA:

```
per_vfpga = (U280_total - (inst_shell - inst_user_wrapper)) / num_vFPGAs
```

U280 reference: 1,303,680 LUTs · 2,607,360 FFs · 2,016 BRAM (36Kb) · 960 URAM · 9,024 DSP.

### Resource efficiency — Figure 5, Table 6

```bash
cd evaluation/scripts
python3 resource_usage_6.5/extract_util.py       # prints the Table 6 rows
python3 resource_usage_6.5/extract_modules.py    # prints the per-module footprints
python3 resource_usage_6.5/plot_resource_usage.py
# → evaluation/plots/resource_usage_6.5/resource_usage.{png,pdf}
```

The numbers behind Table 6 come from Vivado hierarchical utilization reports
(same `extract_util.tcl` flow as the scalability experiment), shipped under
`evaluation/data/resource_usage_6.5/`.

### FPGA acceleration effectiveness

Compares CPU-orchestrated chaining (`cpu_sync`: one module per vFPGA, the
host CPU shuttles data between stages) against direct on-FPGA chaining
(`direct`: composed apps). Both modes run on the baseline.

```bash
cd evaluation/scripts
bash effectiveness_2/compile_bitgen_effectiveness.sh /path/to/baseline
# Builds 10 bitstreams: 5 direct + 5 cpu_sync
bash effectiveness_2/stage_bitstreams_effectiveness.sh /path/to/baseline
# → /path/to/baseline/bitstreams/<short>_{direct,cpu}_top.{bit,ltx}

bash effectiveness_2/run_effectiveness.sh /path/to/baseline
# Appends one row per (app, mode) to evaluation/data/effectiveness_2/effectiveness.csv

python3 effectiveness_2/plot_effectiveness.py
# → evaluation/plots/effectiveness_2/direct_comm_effectiveness.{png,pdf}
```

The `<short>_{direct,cpu}_top` bitstreams are pre-built on the `baseline`
branch. `effectiveness.csv` ships with `source=paper` rows as the fallback
for cells without a measurement. Component mapping:

| App                  | Components              |
|----------------------|-------------------------|
| Audio Processing     | fft + quantize + rle    |
| Digital Signature    | sha256 + rsa            |
| Secure Storage       | rle + aes_ctr           |
| Signed Compression   | rle + rsa               |
| Speech Recognition   | fft + svm               |

---

## Artifact claims

All figures and tables in §6 of the paper can be regenerated from the shipped
data with the commands above; re-measuring §6.2 and §6.3 needs the host
applications on the `master-legacy` branch (see the notes in those sections). Numbers may differ from the paper run depending on system state
(driver version, FPGA temperature, hugepage availability, transient queueing
under Vivado-PR). Pre-built bitstreams under [`bitstreams/`](bitstreams/) let
you reproduce the host-side measurements without re-running Vivado.

Most plotting scripts read the CSVs under `evaluation/data/` directly
(`plot_e2e.py`, `plot_sched.py`, `plot_reconfig_overhead.py`,
`plot_complexity.py`, `plot_scalability.py`, `plot_effectiveness.py`); the
`e2e`, `effectiveness` and `scalability` ones fall back to paper-run values
for cells with no measurement. `plot_resource_usage.py`,
`plot_reconf_analysis.py` and `plot_app_modularity.py` embed paper-run
numbers.
