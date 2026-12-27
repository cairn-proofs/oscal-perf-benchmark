# Proposal

## Why

A `resolve-profile` row gets no time when the resolved controls hold another number of links than
the input list gives ([#24](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/24)). That
number depends on a choice about correct OSCAL, and the benchmark does not need that choice to
measure speed. All 9 rows of `oscal` 4.4.0 ended as `check-failed` for this reason, although each
row had the correct controls.

## What Changes

1. **BREAKING**: The check of a resolution uses only the number of controls and the hash of their
   identifiers (PROF-004). The content of the controls does not stop a time.
2. **BREAKING**: Each `resolve-profile` row with the outcome `ok` gives the numbers of params,
   parts, props and links inside its controls.
3. Two `resolve-profile` rows compare only when these four numbers are equal. A report then shows
   each difference next to the times, as RSLT-009 already requires.
4. **BREAKING**: The benchmark version becomes `0.3.0`.

These rules apply to every tool.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

1. `profile-resolution`: PROF-006 is removed. PROF-008 describes the content of the controls, and
   PROF-009 limits which rows compare.

## Impact

1. `schema/result.schema.json`: the field `controlContents` and the new version.
2. `tests/test_result_schema.py`: tests of the field.
3. `BENCHMARK.md`: the steps that name PROF-006, and the version.
4. `README.md` and `inputs/inputs.json`: the version. The expected values do not change.
5. A result file of version `0.2.0` does not conform to the new schema. Its rows do not compare with
   rows of version `0.3.0`, so each tool must run again.
