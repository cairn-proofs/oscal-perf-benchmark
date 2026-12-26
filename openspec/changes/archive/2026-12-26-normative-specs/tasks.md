# Tasks

## 1. OpenSpec setup

- [x] 1.1 Link the shared preset with `openspec preset add cairn-spec-driven
  https://github.com/cairn-proofs/openspec`. Verify that `openspec instructions specs --change
  normative-specs --json` gives the identifier rules.
- [x] 1.2 Add the placement test of design decision 1 to `rules.specs` in `openspec/config.yaml`.
  Verify that the same command gives the rule.

## 2. Main specs

- [x] 2.1 Sync the five delta specs to `openspec/specs/`. Verify that `openspec validate --specs
  --strict` passes.
- [x] 2.2 In the same commit, add `openspec/spec-ids.yaml` with the five prefixes of design decision
  5 and the next free number of each. Verify that each identifier in `openspec/specs/` is unique,
  has the prefix of its capability and is below `next`.
- [x] 2.3 Compare each rule of the `BENCHMARK.md` on `main` with the specs. Verify that each rule
  has a requirement or is in the list of differences of the proposal, and list the pairs in the pull
  request.

## 3. Inputs

- [x] 3.1 Add `catalog-invalid-many` to `inputs/inputs.json` with the replacement rules of design
  decision 7. Add the sizes, the hashes and the identifiers of the 324 controls. Verify that the
  input has three formats.
- [x] 3.2 Add the totals of design decision 4 to the expected values of the catalog and the four
  profiles. Verify that they are equal to the table.
- [x] 3.3 Make `scripts/inputs.py` apply a replacement rule. Make it compare the number of
  replacements, the expected totals and the listed faults of all three invalid inputs. The
  comparison uses the JSON files and runs each time, also when the files are in the directory.
  Verify that it reports 24 correct inputs.
- [x] 3.4 In a copy of the repository, make each of these changes to the list: a wrong number of
  replacements, a wrong total of a profile, and a wrong control of a fault. Verify that the script
  fails and names the input each time. Do this with a full directory and with an empty directory.
- [x] 3.5 Add `tests/test_inputs.py`, which tests the failures of `scripts/inputs.py` with small
  inputs and no network. Verify that `python3 -m unittest discover tests` passes.

## 4. Guide

- [x] 4.1 Replace `BENCHMARK.md` with the guide of design decision 8. Verify that it holds no rule
  that a spec does not hold, and that each link and each anchor resolves.
- [x] 4.2 Change `README.md`: name `openspec/specs/` as the normative text in the contents table,
  describe `BENCHMARK.md` as the guide, and link step 2 of "Run it" to the specs. Verify that each
  link resolves.

## 5. Integration

- [x] 5.1 Run `python3 scripts/inputs.py` with an empty directory. Verify that it reports 24 correct
  inputs, that the size and the SHA-256 of each file of draft 0.1 are the same as on `main`, and
  that `git diff main` shows no change in `schema/`.

## Workflow follow-up

- Archive the change after the review. The main specs already hold the requirements.
