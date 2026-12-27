# Tasks

## 1. Result schema

- [x] 1.1 In `schema/result.schema.json`, add `serialize` to `operation`. Add `outputBytes`,
      `outputForm`, `outputCounts` and `outputControlIdsSha256`, as SRZ-005 states. Require them
      (all but `outputBytes` only when the output can be read) for a `serialize` row with the
      outcome `ok`, and forbid them in each other row. Do not require `memory` for a `serialize`
      row, and forbid it. Require `checks.duplicateKeys` to be `not-applicable` in a `serialize`
      row. Verify with a JSON Schema validator, outside the repository, that sample rows pass and
      fail as these rules state, and that a result file without `serialize` rows passes.

- [x] 1.2 Add `controlIdsSha256` to the expected values of `catalog` in `inputs/inputs.json`. Make
      `scripts/inputs.py` compare it with the JSON catalog, and add a test for a wrong hash. Verify
      that the tests and the script pass.

## 2. Guide

- [x] 2.1 In `BENCHMARK.md`, add `serialize` to "Scope" (four operations) and add the spec to the
      table. Add SRZ-001 to SRZ-003 to step 3, SRZ-004 to step 4, SRZ-006 to step 8, SRZ-005,
      SRZ-007 and SRZ-008 to step 9, SRZ-009 to step 11, with link definitions. Change item 1 of "Not in this draft" to
      "Validation as an operation of its own". Verify the text against this task.

## 3. Checks

- [x] 3.1 Verify that `openspec validate --all --strict`, `python3 -m unittest discover tests` and
      `python3 scripts/inputs.py` pass.

## Workflow follow-up

- Archive the change in the same pull request. In `openspec/spec-ids.yaml`, add the prefix `SRZ`
   with the capability `serialize` and `next: 10`. Then verify that each link of `BENCHMARK.md` and
   of the new spec resolves.
- The pull request closes #6.
