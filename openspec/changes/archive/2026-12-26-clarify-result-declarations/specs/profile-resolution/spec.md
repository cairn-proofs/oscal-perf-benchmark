# Spec Delta

## MODIFIED Requirements

### Requirement: PROF-005 The declared checks cover the catalog and the result

For a `resolve-profile` row, `checks` SHALL cover the catalog that the tool loads and the resolved
catalog together. A value is `full` only when the tool does the full check on both. When the tool
checks the two in different ways, `checksNote` SHALL name the difference. A resolved catalog that
the tool never reads as text cannot hold a key twice, so it needs no check for `duplicateKeys`.

#### Scenario: PROF-005.01 Tool that does not check its result

- **WHEN** a tool checks the full schema of the catalog and does not check the resolved catalog
- **THEN** `structure` is `partial`, and `checksNote` states that the tool does not check the result

#### Scenario: PROF-005.02 Result that is never text

- **WHEN** a tool does the full duplicate key check on the catalog text, and builds the resolved
  catalog as objects in memory
- **THEN** `duplicateKeys` is `full`
