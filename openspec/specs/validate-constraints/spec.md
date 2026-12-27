# validate-constraints Specification

## Purpose

Defines the operation that evaluates the Metaschema constraints on a document and gives only the
answer, valid or not valid. It gives the timed region, the check of the answer and what a row
declares.

## Requirements

### Requirement: VCON-001 A constraint validation starts with bytes and ends with the answer

The operation `validate-constraints` SHALL start with the bytes of a document. It SHALL end when the
caller has the answer that the document satisfies or breaks the constraints that the tool evaluates.
An error or a list of errors that reports a fault of the document is the answer that it breaks them.
A tool whose only such function gives the caller an object model does not support the operation.

#### Scenario: VCON-001.01 Function that takes a loaded document

- **WHEN** a caller loads the document with one function and evaluates the constraints on the object
  model with another function
- **THEN** the time of the row includes both functions

#### Scenario: VCON-001.02 Tool that evaluates only in its load

- **WHEN** the only function of a tool that evaluates constraints is its load function, which gives
  the object model
- **THEN** the row has the outcome `unsupported`

### Requirement: VCON-002 A constraint validation evaluates constraints

The call SHALL evaluate constraints of [RSLT-013]. When the tool has an option that enables the
constraints or disables the schema check, the runner SHALL set it, which [MEAS-012] permits. When
the tool cannot disable the schema check, the call includes it, and `checks` declares it. A
`validate-constraints` row with the outcome `ok` SHALL declare `constraints` as `partial` or `full`.

#### Scenario: VCON-002.01 Tool that cannot separate the two

- **WHEN** the validate function of a tool always checks the schema and the constraints
- **THEN** the runner measures the row, and `structure` and `datatypes` state what the function
  checks

#### Scenario: VCON-002.02 Tool that evaluates the constraints alone

- **WHEN** a tool parses the bytes and evaluates the constraints with no schema check
- **THEN** `structure` is `none`, and the row does not compare with the row of a tool that also
  checks the schema

#### Scenario: VCON-002.03 Tool with a schema check only

- **WHEN** a tool checks documents against the JSON Schema and evaluates no other constraint
- **THEN** the row has the outcome `unsupported`

### Requirement: VCON-003 The check of a constraint validation needs both correct answers

The operation SHALL use the inputs `catalog` and `catalog-invalid-constraint`. The correct answer is
valid for `catalog` and not valid for `catalog-invalid-constraint`. The check of each row passes
only when the tool gives the correct answer for both inputs in the format of the row. The number of
reported errors is not part of the check.

#### Scenario: VCON-003.01 Tool that does not evaluate the constraint of the fault

- **WHEN** a tool evaluates only the `allowed-values` constraints, and gives the answer valid for
  both JSON inputs
- **THEN** each of its JSON rows has the outcome `check-failed`, also the row of `catalog`

#### Scenario: VCON-003.02 Tool that rejects every document

- **WHEN** a tool gives the answer not valid for both YAML inputs
- **THEN** each of its YAML rows has the outcome `check-failed`

### Requirement: VCON-004 A constraint validation uses the function that gives only the answer

When a tool has a function for this operation that gives only the answer, the runner SHALL use it.
When it has none, the runner SHALL use the function that the tool gives to validate a document.

#### Scenario: VCON-004.01 Tool with two functions

- **WHEN** a tool has a function that gives only the answer and a function that collects the errors
- **THEN** the runner measures the function that gives only the answer

[MEAS-012]: ../measurement/spec.md#requirement-meas-012-a-runner-uses-the-defaults-that-a-user-gets
[RSLT-013]: ../results/spec.md#requirement-rslt-013-one-manifest-release-defines-the-constraints
