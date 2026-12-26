# Security policy

## Report a vulnerability

Do not open a public issue for a security problem. Use the private report form of this repository:
[Report a vulnerability](https://github.com/cairn-proofs/oscal-perf-benchmark/security/advisories/new).

Include the commit, the steps that cause the problem, and what you saw. These problems are in scope:

1. `scripts/inputs.py` accepts a file that differs from `inputs/inputs.json`, or writes outside its directory.
2. A workflow of this repository can run code that a maintainer did not approve.

Report a vulnerability in a tool that the benchmark measures to the maintainers of that tool.

## Supported versions

The benchmark is a draft. Only the `main` branch receives fixes.
