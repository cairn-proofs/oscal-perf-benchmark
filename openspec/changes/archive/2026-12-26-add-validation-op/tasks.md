# Tasks

## 1. Input

- [x] 1.1 Add the entry `catalog-invalid-constraint` to `inputs/inputs.json` after
      `catalog-invalid-many`, as [New input entry](design.md#new-input-entry) gives it. Verify that
      `python3 scripts/inputs.py` ends with exit status 0 and prints `24 inputs are correct`.

## 2. Result schema

- [x] 2.1 In `schema/result.schema.json`, add the two operations and the three `allOf` items that
      [Result schema](design.md#result-schema) gives. Verify with a JSON Schema validator, outside
      the repository, that these rows with the outcome `ok` pass:
      1. `validate-schema` on `catalog`, with `constraints` as `none` and no `errorMode`.
      2. `validate-schema` on `catalog-invalid-early`, with `constraints` as `none` and an
         `errorMode`.
      3. `validate-constraints` on `catalog`, with `constraints` as `full` and no `errorMode`.
      4. `validate-constraints` on `catalog-invalid-constraint`, with `constraints` as `partial`, a
         `checksNote` and an `errorMode`.
      5. `load` on `catalog`, as before the change.

      Verify that these rows with the outcome `ok` fail:
      1. `validate-schema` with `constraints` as `full`.
      2. `validate-constraints` with `constraints` as `none`.
      3. Each of the two operations on an invalid input with no `errorMode`.
      4. `validate-schema` with no `memory`.

## 3. Guide

- [x] 3.1 In `BENCHMARK.md`, change "Scope" to six operations and name the two new ones. Add the
      specs `validate-schema` and `validate-constraints` to the table, after `load`. Verify that the
      table has eight specs.
- [x] 3.2 In "Steps" of `BENCHMARK.md`, add VSCH-001, VSCH-002,
      VSCH-004, VCON-001, VCON-002 and VCON-004 to step 3.
      Add VSCH-003 and VCON-003 to step 4. State there that the check of a validation row uses each
      input of the operation, and that it runs after the first call (MEAS-006). Add VSCH-002 and
      VCON-002 to step 9. State in step 8 that the memory process does not make the calls of the
      check (MEAS-013). Add a link definition for each new identifier, also for MEAS-006. Each new
      link has the form `openspec/specs/<capability>/spec.md#<anchor>`, and it resolves after the
      archive. Verify that each identifier in brackets in `BENCHMARK.md` has one link definition.
- [x] 3.3 In "Not in this draft" of `BENCHMARK.md`, remove item 1 and number the other items again.
      In the item about malformed documents, replace "constraint failures" with "a load that ends
      with a constraint failure". Verify that the list has five items.

## 4. Checks

- [x] 4.1 Verify that `openspec validate --all --strict` passes.

## Workflow follow-up

- Archive the change in the same pull request. In `openspec/spec-ids.yaml`, add the prefix `VSCH`
  with the capability `validate-schema` and the prefix `VCON` with the capability
  `validate-constraints`, each with `next: 5`. Then verify that each link of `BENCHMARK.md` and of
  the new specs resolves.
- The pull request closes #7.
