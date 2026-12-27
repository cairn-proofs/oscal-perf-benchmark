# Tasks

## 1. Result schema

- [x] 1.1 Add the required field `benchmarkCommit` (pattern `^[0-9a-f]{40}$`) to
      `schema/result.schema.json`. Verify with a JSON Schema validator, outside the repository, that a
      sample result passes, and fails without the field or with a short hash.
- [x] 1.2 Change the description of `threads` in the schema to agree with RSLT-005. Verify that the
      file parses as JSON.

- [x] 1.3 Set the version to `0.2.0` in the schema (`const` and title) and in `inputs/inputs.json`.
      Verify that `git grep -n '0\.1\.0' -- schema inputs` finds nothing.

## 2. Documents

- [x] 2.1 In `README.md`, replace principle 1 with the text of design decision 1. Set the status to
      draft 0.2 and remove "There are no results yet". Verify that the link opens.
- [x] 2.2 In `BENCHMARK.md`, set the title to draft 0.2. Add RSLT-011 to RSLT-013 to step 9. Tell
      in step 10 how to get the commit (`git rev-parse HEAD`). Change item 6 of "Not in this draft"
      to "A rule that names the missing checks of a partial row, so that they are easier to
      compare". Verify the title, the steps and item 6 against this task.

## 3. Checks

- [x] 3.1 Verify that `openspec validate --all --strict`, `python3 -m unittest discover tests` and
      `python3 scripts/inputs.py` pass.

## Workflow follow-up

- Archive the change in the same pull request. In the main spec, put RSLT-013 and RSLT-011 after
  RSLT-004, and RSLT-012 after RSLT-007. Set `next` of `RSLT` to 14 in `openspec/spec-ids.yaml`.
  Then verify that each link of `BENCHMARK.md` resolves.
- The pull request closes #15, #16, #17, #18 and #19.
- Report to `oscal-bindings` (TypeScript): version `0.2.0`, `benchmarkCommit`, manifest release
  `0.14.0` and new declarations for each row.
