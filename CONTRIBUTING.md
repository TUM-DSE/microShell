# Contributing to µShell

µShell is a research system and contributions are welcome.

## Issues

Found a bug or have a question? Open a
[GitHub issue](https://github.com/TUM-DSE/microShell/issues) using the
template, with enough detail to reproduce it (board, Vivado version, kernel,
the `EXAMPLE` you built, and the output you saw).

µShell is a fork of [Coyote](https://github.com/fpgasystems/Coyote). If the
problem is in a part µShell inherits unchanged (static layer, build flow,
driver core), it may be worth checking upstream as well.

## Pull requests

- Open pull requests against `master`.
- Describe what changed and how you tested it (simulation, hardware, or
  compile only).
- New functionality should come with an example under `examples_hw/` or
  `examples_sw/`, and an update to the docs if it changes how µShell is used.
- The [roadmap](docs/design.md#status-and-roadmap) lists where help is most
  useful.

Contributions are accepted under the licence of the component they touch; see
[LICENSE](LICENSE) and [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
