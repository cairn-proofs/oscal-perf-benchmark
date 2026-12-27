# Proposal

## Why

[MEAS-012](../../../specs/measurement/spec.md#requirement-meas-012-a-runner-uses-the-defaults-that-a-user-gets)
tells a runner to use the defaults that a user gets. It does not say what the default is when a
tool can use one of two parsers, such as the two parsers of PyYAML
([#26](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/26)). Two runners of one tool can
thus measure different parsers, and their rows do not show it.

## What Changes

1. A run uses the dependencies that the usual install of the tool puts on the host. The person
   who runs it adds no step.
2. The tool selects its parser or emitter as it usually does. The runner does not replace the
   selection.
3. A row names the parser or emitter in `outcomeNote` when the selection depends on what is
   installed.
4. **BREAKING**: The benchmark version becomes `0.4.0`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

1. `measurement`: the dependencies of a run, and the name of the selected parser or emitter.

## Impact

1. `schema/result.schema.json`, `inputs/inputs.json` and `tests/test_result_schema.py`: the version.
2. `README.md` and `BENCHMARK.md`: the version and two new identifiers.
3. A result file of an earlier version does not conform to the new schema. `oscal-bindings`
   (Python) must run again.
