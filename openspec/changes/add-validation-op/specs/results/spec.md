# Spec Delta

## MODIFIED Requirements

### Requirement: RSLT-007 A row that ends with an error declares its error mode

A row with the outcome `ok` whose operation ends with an error, or with the answer that the document
is not valid, SHALL declare `errorMode`:

1. `first`: in every document, the kind of check that found the error stops at its first error.
2. `limit`: a limit on the number of errors stopped the tool before the end of the document.
3. `all`: each check that `checks` declares ran on the whole document, except for a part that makes
   the value `partial`, and no kind of check stopped at an error.

#### Scenario: RSLT-007.01 One fault

- **WHEN** a tool collects errors, and the document has one fault
- **THEN** `errorMode` is `all`

#### Scenario: RSLT-007.02 Limit that the document does not reach

- **WHEN** a tool stops at 1,000 errors, and it reports 324 errors for the document
- **THEN** `errorMode` is `all`

#### Scenario: RSLT-007.03 Limit that stops the tool

- **WHEN** a tool stops at 100 errors, and the document has 324 faults
- **THEN** `errorMode` is `limit`

#### Scenario: RSLT-007.04 Later checks do not start

- **WHEN** a tool collects all errors of its schema check and does not start the constraint checks
- **THEN** `errorMode` is `all`, and `constraints` is `none`

#### Scenario: RSLT-007.05 Answer without an error list

- **WHEN** a function gives only the answer that the document is not valid, and it stops at the
  first error of every document
- **THEN** `errorMode` is `first`

#### Scenario: RSLT-007.06 Answer after every check

- **WHEN** a function gives only the answer that the document is not valid, and it runs every check
  on the whole document
- **THEN** `errorMode` is `all`

### Requirement: RSLT-012 A row with an error declares the checks that ran

When an operation ends with an error, or with the answer that the document is not valid, `checks`
SHALL state what ran on that document:

1. A kind of check that did not start, because the tool found errors first, is `none`.
2. With the error mode `all`, a kind that skipped a part of the document is `partial`, and
   `checksNote` names the part.

A stop inside a kind of check does not change its value. The error mode states the stop.

#### Scenario: RSLT-012.01 Schema errors stop the constraint checks

- **WHEN** a tool collects all schema errors of `catalog-invalid-many` and then does not evaluate
  the constraints
- **THEN** the `load-invalid` row declares `constraints` as `none`, although the `load` row declares
  another value

#### Scenario: RSLT-012.02 Stop at the first error

- **WHEN** a tool stops at the first error of its datatype check
- **THEN** `datatypes` has the value of the full run of that check
