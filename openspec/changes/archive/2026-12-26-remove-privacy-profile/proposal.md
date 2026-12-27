# Proposal

## Why

A tool that follows the NIST profile resolution specification fails the check of `profile-privacy`
([#14](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/14)). The tool includes the parent
controls and gives 102 controls. The input list expects 96.
[usnistgov/OSCAL#1816](https://github.com/usnistgov/OSCAL/issues/1816) is open on this point.

## What Changes

1. **BREAKING**: Remove the input `profile-privacy` from `inputs/inputs.json`.
2. Remove `profile-privacy` from the inputs of PROF-004.

The benchmark version stays `0.1.0`. The change moves no result of another row
([CONTRIBUTING.md](../../../CONTRIBUTING.md#rules-for-a-change)).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

1. `profile-resolution`: PROF-004 names three profiles.

## Impact

1. A result file has no `resolve-profile` row for `profile-privacy`.
2. `profile-low`, `profile-moderate` and `profile-high` do not change.
