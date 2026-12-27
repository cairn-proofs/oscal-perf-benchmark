# validate-schema Specification

## Purpose

Defines the operation that checks a document against the OSCAL schema and gives only the answer,
valid or not valid. It gives the timed region, the check of the answer and what a row declares.

## Requirements

### Requirement: VSCH-001 A schema validation starts with bytes and ends with the answer

The operation `validate-schema` SHALL start with the bytes of a document. It SHALL end when the
caller has the answer that the document conforms or does not conform to the OSCAL schema. An error
or a list of errors that reports a fault of the document is the answer that it does not conform. A
tool whose only such function gives the caller an object model does not support the operation.

#### Scenario: VSCH-001.01 Function that takes a parsed document

- **WHEN** a caller parses the JSON text with one function and validates the result with another
  function
- **THEN** the time of the row includes both functions

#### Scenario: VSCH-001.02 Tool that validates only in its load

- **WHEN** the only function of a tool that checks the schema is its load function, which gives the
  object model
- **THEN** the row has the outcome `unsupported`

### Requirement: VSCH-002 A schema validation evaluates no constraints

The call SHALL NOT evaluate the constraints of [RSLT-013], except those that the schema itself
enforces. When the tool has an option that disables the constraints, the runner SHALL set it, which
[MEAS-012] permits. A `validate-schema` row with the
outcome `ok` SHALL declare `constraints` as `none`.

#### Scenario: VSCH-002.01 Option that selects the schema only

- **WHEN** the validate function of a tool checks the schema and the constraints by default, and an
  option limits it to the schema
- **THEN** the runner sets the option

#### Scenario: VSCH-002.02 Tool that cannot separate the two

- **WHEN** the validate function of a tool always checks the schema and the constraints
- **THEN** the row has the outcome `unsupported`

### Requirement: VSCH-003 The check of a schema validation needs every correct answer

The operation SHALL use the inputs `catalog`, `catalog-invalid-early`, `catalog-invalid-late` and
`catalog-invalid-many`. The correct answer is valid for `catalog` and not valid for the others. The
check of each row passes only when the tool gives the correct answer for all four inputs in the
format of the row. The number of reported errors is not part of the check.

#### Scenario: VSCH-003.01 Tool that accepts every document

- **WHEN** a tool gives the answer valid for the four JSON inputs
- **THEN** each of its JSON rows has the outcome `check-failed`, also the row of `catalog`

#### Scenario: VSCH-003.02 Tool that rejects every document

- **WHEN** a tool gives the answer not valid for the four YAML inputs
- **THEN** each of its YAML rows has the outcome `check-failed`

#### Scenario: VSCH-003.03 One error for many faults

- **WHEN** a tool stops at the first error of `catalog-invalid-many`, and its other answers are
  correct
- **THEN** the check passes

### Requirement: VSCH-004 A schema validation uses the function that gives only the answer

When a tool has a function for this operation that gives only the answer, the runner SHALL use it.
When it has none, the runner SHALL use the function that the tool gives to validate a document.

#### Scenario: VSCH-004.01 Tool with two functions

- **WHEN** a tool has a function that gives only the answer and a function that collects the errors
- **THEN** the runner measures the function that gives only the answer

[MEAS-012]: ../measurement/spec.md#requirement-meas-012-a-runner-uses-the-defaults-that-a-user-gets
[RSLT-013]: ../results/spec.md#requirement-rslt-013-one-manifest-release-defines-the-constraints
