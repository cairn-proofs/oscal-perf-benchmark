# Proposal

## Why

Libraries commonly write documents, and the benchmark has no operation for it
([#6](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/6), part of
[#1](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/1)). The Python and TypeScript
bindings time serialization in their own scripts, so their times do not compare.

## What Changes

1. A new operation, `serialize`. It starts with the object model of the input `catalog` and ends
   with the output as bytes in memory.
2. JSON and XML output is compact. YAML output is in block style.
3. The only check is that the call gives output. No property of the output stops a time.
4. A `serialize` row declares in `checks` what the tool checks when it serializes.
5. A `serialize` row describes its output: size, form, item counts and a hash of the control
   identifiers. Two rows compare only when their forms are equal.
6. A `serialize` row reports no memory.
7. Measurement rules change so that they permit this operation.

## Capabilities

### New Capabilities

1. `serialize`: the operation, its timed region, the form of its output, its check and what its rows
   declare.

### Modified Capabilities

1. `measurement`: the first call (MEAS-006), defaults (MEAS-012), memory (MEAS-013) and full work
   (MEAS-015).

## Impact

1. `schema/result.schema.json`: the operation `serialize`, the four output fields, and no `memory`
   in a `serialize` row.
2. `BENCHMARK.md`: the operation and its steps.
3. `inputs/inputs.json`, `scripts/inputs.py` and its tests: the hash of the control identifiers of
   the catalog.
4. `openspec/spec-ids.yaml`: the prefix `SRZ`.
5. Result files of version `0.2.0` without `serialize` rows stay valid.
