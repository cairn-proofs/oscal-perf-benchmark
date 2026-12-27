# Proposal

## Why

Some tools can validate a document without a load, and the benchmark has no operation for it
([#7](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/7), part of
[#1](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/1)). The Python and TypeScript
bindings time a validation in their own scripts, so their times do not compare.

## What Changes

1. A new operation, `validate-schema`. It starts with the bytes of a document and ends with the
   answer that the document conforms or does not conform to the OSCAL schema.
2. A new operation, `validate-constraints`. It starts with the bytes of a document and ends with the
   answer that the document satisfies or breaks the Metaschema constraints.
3. A new input, `catalog-invalid-constraint`. It conforms to the schema and breaks one constraint: a
   link of the control `ac-1` points to a resource that does not exist.
4. A validation row counts only when the tool gives the correct answer for the valid catalog and for
   each invalid input of the operation.
5. The rules for the memory, the error mode and the declared checks also cover an operation that
   ends with an answer.

## Capabilities

### New Capabilities

1. `validate-schema`: the operation, its timed region, the check of its answer and what its rows
   declare.
2. `validate-constraints`: the operation, its timed region, the check of its answer and what its
   rows declare.

### Modified Capabilities

1. `measurement`: the options that a runner can set (MEAS-012), the documents that the memory
   process holds (MEAS-013) and the outcome that it keeps for the memory peak (MEAS-014).
2. `results`: the error mode (RSLT-007) and the checks that ran (RSLT-012).

## Impact

1. `schema/result.schema.json`: the two operations, and the values that their rows need.
2. `inputs/inputs.json`: the new input in JSON, XML and YAML.
3. `BENCHMARK.md`: the operations and their steps.
4. `openspec/spec-ids.yaml`: the prefixes `VSCH` and `VCON`.
5. Result files of version `0.2.0` without the new rows stay valid.
