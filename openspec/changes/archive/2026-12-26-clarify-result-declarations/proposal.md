# Proposal

## Why

The first implementation found four rules that a tool can read in two ways, and one missing fact in
the result file ([#15](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/15),
[#16](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/16),
[#17](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/17),
[#18](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/18),
[#19](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/19)). Because of them, rows can
compare when the tools did different work. One implementation has results.

## What Changes

1. A resolved catalog that is never text needs no check for duplicate keys (#15).
2. The constraint manifest of `oscal-bindings-specs`, at release `v0.14.0+oscal.1.2.3`, and the
   evaluation rules of that release define the constraints. `full` needs each entry that applies to
   the models that the row checks and that a document can break (#16).
3. `README.md` principle 1 names this manifest as a dependency, and states that cairn-proofs
   publishes it (#16).
4. `threads` does not count the threads that the runtime starts for its own work (#17).
5. In a row that ends with an error, `checks` states what ran on the document of that row. The
   definition of the error mode `all` uses those checks (#18).
6. **BREAKING**: A result file must give `benchmarkCommit`, and two rows compare only when it is
   equal (#19).

7. **BREAKING**: The benchmark version becomes `0.2.0`. The change affects which rows compare.
   `oscal-bindings` (TypeScript) has a committed result file of version `0.1.0`, which does not
   conform to the new schema.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

1. `results`: the benchmark commit, the set of constraints, the threads, the checks of a row that
   ends with an error, the error mode `all` and the comparison of rows.
2. `profile-resolution`: duplicate keys in a resolved catalog that is never text (PROF-005).

## Impact

1. `schema/result.schema.json`: a new required field and the new version.
2. `README.md`, `BENCHMARK.md` and `inputs/inputs.json`.
3. The benchmark gets a dependency on one release of `oscal-bindings-specs`. A tool does not need that
   project or its libraries to run.
4. `oscal-bindings` (TypeScript) must run again and declare each row again. It pins release
   `0.13.0` of the manifest and must move to `0.14.0` before it declares `full`.
