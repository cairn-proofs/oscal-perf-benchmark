# OSCAL performance benchmark

A common way to measure the speed and memory use of any [OSCAL](https://pages.nist.gov/OSCAL/) library or tool, in any
language, so that results can be compared.

Status: **draft 0.2**. The benchmark can change without notice until 1.0.

This is a performance benchmark. It is not a security configuration benchmark, such as a CIS Benchmark.

## Contents

| Path | What it holds |
|---|---|
| [openspec/specs/](openspec/specs/) | The specs: the normative text of the benchmark |
| [BENCHMARK.md](BENCHMARK.md) | The guide: which spec to read, and the steps to implement the benchmark |
| [inputs/inputs.json](inputs/inputs.json) | Each input: URL, size, SHA-256 and expected values |
| [schema/result.schema.json](schema/result.schema.json) | JSON Schema of a result file |
| [scripts/inputs.py](scripts/inputs.py) | Downloads the inputs, checks them and makes the invalid variants |
| [tests/](tests/) | Tests of the script. Run them with `python3 -m unittest discover tests` |

## Run it

1. Get the inputs. The script needs Python 3.9 or later and no packages. It writes to `cache/`.

   ```sh
   python3 scripts/inputs.py
   ```

2. Write a program that runs the operations of the [specs](openspec/specs/) with your tool. It can support any subset.
   [BENCHMARK.md](BENCHMARK.md) gives the steps.
3. Write a result file that conforms to the [schema](schema/result.schema.json).

There is no shared harness yet. Two tools should run the draft first, to show what a harness needs.

## Use the specs in your OpenSpec project

This repository is an [OpenSpec store](https://github.com/Fission-AI/OpenSpec/blob/main/docs/stores-beta/user-guide.md).
A project that uses OpenSpec can read the specs while it plans its runner. You do not need OpenSpec to run the benchmark.

1. Clone the repository and register the clone. Each person does this once on each machine.

   ```sh
   git clone https://github.com/cairn-proofs/oscal-perf-benchmark.git ~/openspec/oscal-perf-benchmark
   openspec store register ~/openspec/oscal-perf-benchmark
   ```

2. Add the store to `openspec/config.yaml` of your project:

   ```yaml
   references:
     - id: oscal-perf-benchmark
       remote: https://github.com/cairn-proofs/oscal-perf-benchmark.git
   ```

3. Run `openspec doctor` in your project. It reports a reference that it cannot find.

A reference cannot name a version. Your project reads the commit that the clone has checked out, so update the clone
with `git pull`, and record the commit that you implement.

## Principles

1. **Neutral.** The benchmark depends on the NIST OSCAL release, the inputs and one release of
   [oscal-bindings-specs](https://github.com/cairn-proofs/oscal-bindings-specs), which cairn-proofs publishes, for its
   constraint manifest and the rules that evaluate it. It needs no particular library.
2. **Correct first.** A time counts only when the output passes a check.
3. **Same work.** Results compare only when the tools did the same work on the same machine.
4. **No score.** There is no overall score, ranking or pass mark.

## Who maintains it

The maintainers of [cairn-proofs](https://github.com/cairn-proofs) decide on changes for now. They also maintain OSCAL
bindings that the benchmark will measure, so these rules apply:

1. Each change to the benchmark goes through an issue or a pull request that states the reason.
2. No rule or input favors one tool. A change that helps one tool only is not accepted.
3. A change that can move a result raises the benchmark version. Results of different versions do not compare.

[CONTRIBUTING.md](CONTRIBUTING.md) tells how to report a problem or propose a change.

## Plan

1. The cairn-proofs bindings run the draft first and fix what is unclear.
2. At least one tool from outside cairn-proofs runs it before 1.0.
3. Maintainers of other OSCAL tools, and NIST, are asked to review the draft before 1.0.

## License

[Apache-2.0](LICENSE). See [NOTICE](NOTICE) for the NIST content.
