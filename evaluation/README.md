# Evaluation

Scripts, collected data and plots for the paper's evaluation. The step-by-step
flow is in [REPRODUCE.md](https://github.com/TUM-DSE/microShell/blob/master/REPRODUCE.md); see also [scripts/](scripts/README.md)
and [plots/](plots/README.md).

## Results at a glance

Measured on an Alveo U280; the full methodology is in [REPRODUCE.md](https://github.com/TUM-DSE/microShell/blob/master/REPRODUCE.md).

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
  <img src="plots/e2e_6.1/e2e.png" width="95%"/>
  <br/>
  <em>End-to-end throughput of five composed applications: µShell, a monolithic variant, and the Coyote baseline.</em>
</div>

<br/>

<div align="center">
  <img src="plots/deployment_6.3/reconfig_overhead.png" width="50%"/>
  <br/>
  <em>Deploying an accelerator of 1–4 components: µShell capability and buffer updates vs. partial reconfiguration.</em>
</div>

<br/>

<div align="center">
  <img src="plots/scheduling_6.2/sched.png" width="95%"/>
  <br/>
  <em>Component-aware scheduling vs. FIFO.</em>
</div>
