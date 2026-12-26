# load Specification

## Purpose

Defines the operations that load an OSCAL document. It gives the timed region and the check of the
outcome. It also covers a document that the tool must reject.

## Requirements

### Requirement: LOAD-001 A load ends with the object model of the tool

The operation `load` SHALL start with the bytes of a valid document and end when the caller has the
object model of the tool. The timed region SHALL include every check that the tool does by default
when it loads a document.

#### Scenario: LOAD-001.01 Tool that checks constraints during a load

- **WHEN** the load function of a tool checks the schema and the constraints
- **THEN** the time of the row includes both checks

#### Scenario: LOAD-001.02 Tool with a separate check function

- **WHEN** a tool checks the schema only when the caller calls another function
- **THEN** the time of the row does not include the schema check, and `checks` declares what the
  load checks

### Requirement: LOAD-002 The check of a load compares counts

The operation `load` SHALL use the input `catalog`. The object model MUST give access to every value
of the document. The check passes when the object model holds the numbers of groups, controls,
params, parts, props, links and resources that the input list gives. Each number includes the items
at every depth of the document.

#### Scenario: LOAD-002.01 Control enhancements

- **WHEN** a tool counts the top-level controls of each group and not the controls inside a control
- **THEN** the count is too low, and the check fails

#### Scenario: LOAD-002.02 Tool that drops content

- **WHEN** the object model of a tool has the controls and does not have their props
- **THEN** the check fails

### Requirement: LOAD-003 A load of an invalid document ends with the error

The operation `load-invalid` SHALL start with the bytes of an invalid document and end when the
caller has the error. It SHALL use the same function and the same settings of the tool as `load`.

#### Scenario: LOAD-003.01 Error text that the tool builds on request

- **WHEN** a tool returns an error object and builds its text when the caller asks for it
- **THEN** the time of the row does not include the text

### Requirement: LOAD-004 The check of an invalid load needs a rejection

The operation `load-invalid` SHALL use the inputs `catalog-invalid-early`, `catalog-invalid-late`
and `catalog-invalid-many`. The check passes when the tool rejects the document. The number of
reported errors is not part of the check.

#### Scenario: LOAD-004.01 Several errors for one fault

- **WHEN** a validator reports three errors for the one fault of the document
- **THEN** the check passes

#### Scenario: LOAD-004.02 Tool that accepts the document

- **WHEN** a tool loads the invalid document with no error
- **THEN** the check fails

#### Scenario: LOAD-004.03 One error for many faults

- **WHEN** a tool stops at the first error of `catalog-invalid-many`
- **THEN** the check passes

### Requirement: LOAD-005 A rejection counts only when the valid document loads

A `load-invalid` row SHALL have the outcome `ok` only when the same result file has a `load` row
with the outcome `ok` for the same format. When it does not, the row SHALL have the outcome
`check-failed`, or `unsupported` when the tool cannot read the format.

#### Scenario: LOAD-005.01 Tool that rejects every document

- **WHEN** a tool rejects the valid YAML catalog and the invalid YAML catalogs
- **THEN** its `load-invalid` rows for YAML have the outcome `check-failed`, and they hold no time
