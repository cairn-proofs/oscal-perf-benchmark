# Tasks

## 1. Result schema

- [x] 1.1 In `schema/result.schema.json`, add the property `controlContents` and the `allOf` item
      that [decision 3](design.md#3-the-schema-requires-the-field-in-one-case-and-forbids-it-in-all-others)
      gives. In `tests/test_result_schema.py`, add tests for PROF-008 and change the first line of
      the docstring so that it also names the resolution rows. These `resolve-profile` rows on
      `profile-low` pass:
      1. `ok` with the four numbers.
      2. `ok` with each number 0 (PROF-008.02).
      3. `check-failed` and `unsupported` with no `controlContents`.

      These rows fail:
      1. `ok` with no `controlContents`.
      2. `ok` with one of the four numbers missing, for each number.
      3. `ok` with another member in `controlContents`, such as `controls`.
      4. `ok` with a number that is negative or not an integer.
      5. `check-failed` and `unsupported` with `controlContents`.
      6. `ok` rows of `load`, `validate-schema` and `validate-constraints` with `controlContents`.

      Verify that `python3 -m unittest discover -s tests -p test_result_schema.py` passes.

## 2. Guide

- [x] 2.1 In "Steps" of `BENCHMARK.md`, remove PROF-006 from step 4. Add PROF-008 to step 9, after
      PROF-005. Add PROF-009 to step 11. Remove the link definition of PROF-006. Add these two after
      the definition of PROF-007:

      ```markdown
      [PROF-008]: openspec/specs/profile-resolution/spec.md#requirement-prof-008-a-resolution-row-gives-the-contents-of-its-controls
      [PROF-009]: openspec/specs/profile-resolution/spec.md#requirement-prof-009-rows-with-different-contents-do-not-compare
      ```

      Verify that `grep -c 'PROF-006' BENCHMARK.md` prints 0, and that each identifier in brackets
      in `BENCHMARK.md` has one link definition.

## 3. Version

- [x] 3.1 Set the version to `0.3.0` in the `const` of `benchmarkVersion` in
      `schema/result.schema.json` and in `inputs/inputs.json`. Set `draft 0.3` in the title of the
      schema, the title of `BENCHMARK.md` and the status of `README.md`. Verify that
      `git grep -nE '0\.2\.0|draft 0\.2' -- README.md BENCHMARK.md schema inputs` finds nothing,
      that `git grep -nE '0\.3\.0|draft 0\.3' -- README.md BENCHMARK.md schema inputs` finds five
      lines, and that `python3 scripts/inputs.py` prints `24 inputs are correct`.

## 4. Checks

- [x] 4.1 Verify that `openspec validate --all --strict` passes.

## Workflow follow-up

- The commit that syncs the main specs puts PROF-008 after PROF-004, in the place of PROF-006, and
  PROF-009 after PROF-007.
- The same commit updates `openspec/spec-ids.yaml`. It sets `next` of `PROF` to 10. It adds a
  `retired` entry for PROF-006 with the reason and with `replaced_by` PROF-008.
- After the sync, each link of `BENCHMARK.md` and of the `profile-resolution` spec resolves.
- The pull request closes #24.
