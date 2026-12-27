# Tasks

## 1. Guide

- [x] 1.1 In `BENCHMARK.md`, add MEAS-017 and MEAS-018 to step 6, with their link definitions.
      Verify that each identifier in brackets has one link definition.

## 2. Version

- [x] 2.1 Set the version to `0.4.0` in the `const` of `benchmarkVersion` in
      `schema/result.schema.json`, in `inputs/inputs.json` and in `tests/test_result_schema.py`. Set
      `draft 0.4` in the title of the schema, the title of `BENCHMARK.md` and the status of
      `README.md`. Verify that `git grep -nE '0\.3\.0|draft 0\.3' -- README.md BENCHMARK.md schema
      inputs` finds nothing.

## 3. Checks

- [x] 3.1 Verify that `openspec validate --all --strict`,
      `python3 -m unittest discover tests` and `python3 scripts/inputs.py` pass.

## Workflow follow-up

- The commit that syncs the main specs puts MEAS-017 and MEAS-018 after MEAS-012, and sets `next`
  of `MEAS` to 19 in `openspec/spec-ids.yaml`. Then verify that each link of `BENCHMARK.md`
  resolves.
- The pull request closes #26.
- Report to `oscal-bindings` (Python): version `0.4.0`.
