# serialize Specification

## Purpose

Defines the operation that writes the object model of a tool as an OSCAL document. It gives the timed
region, the form of the output, the check and what a row declares.

## Requirements

### Requirement: SRZ-001 A serialization starts with an object model and ends with bytes

The operation `serialize` SHALL use the input `catalog`. It SHALL start with the object model that
the tool loaded from the format of the row, and end when the caller has the output as bytes in
memory. The load is outside the timed region. When the tool gives text, the encode to UTF-8 is inside
it. Before the first call, the runner SHALL visit every value of the object model.

#### Scenario: SRZ-001.01 Tool that gives text

- **WHEN** the serialize function of a tool returns a string
- **THEN** the time of the row includes the encode to UTF-8

#### Scenario: SRZ-001.02 Tool that writes to a path only

- **WHEN** a tool can write a document to a file path only
- **THEN** the row has the outcome `unsupported`

#### Scenario: SRZ-001.03 Tool that builds objects on access

- **WHEN** a tool builds the objects of the controls when a caller reads them
- **THEN** the runner reads them before the first call, outside the timed region

### Requirement: SRZ-002 Each call writes the output from the object model

Each call SHALL build the output from the values of the object model. It MUST NOT copy the text that
the tool read during the load.

#### Scenario: SRZ-002.01 Tool that keeps the source text

- **WHEN** a tool keeps the bytes of the load and returns them for an unchanged object model
- **THEN** the runner prevents this, or the row has the outcome `unsupported`

### Requirement: SRZ-003 The runner asks for one form for each format

When the tool has an option for this form, the runner SHALL set it, which [MEAS-012] permits:

1. JSON: no whitespace between tokens. A line end after the document is permitted.
2. XML: no text that is only whitespace and has a line feed.
3. YAML: block style for each object and array that is not empty.

#### Scenario: SRZ-003.01 Tool that indents by default

- **WHEN** the default output of a tool is indented JSON, and an option makes it compact
- **THEN** the runner sets the option

#### Scenario: SRZ-003.02 Tool with no compact form

- **WHEN** a tool can write indented JSON only
- **THEN** the runner measures the row, and the row states that the output is indented

### Requirement: SRZ-004 The check of a serialization needs output

The check SHALL pass when the call ends with no error and gives output that is not empty. The content
and the form of the output are not part of the check.

#### Scenario: SRZ-004.01 Output that misses content

- **WHEN** the output does not hold one prop of one control
- **THEN** the check passes, and the row states the number of props

#### Scenario: SRZ-004.02 Failed call

- **WHEN** the serialize call ends with an error
- **THEN** the check fails

### Requirement: SRZ-005 A serialization row describes its output

A `serialize` row with the outcome `ok` SHALL give:

1. `outputBytes`: the size of the output.
2. `outputForm`: `compact` or `indented` for JSON and XML, and `block` or `flow` for YAML. The value
   is `compact` or `block` only when the output has the form of [SRZ-003].
3. `outputCounts`: the numbers of items, counted as [LOAD-002] states.
4. `outputControlIdsSha256`: the hash of the control identifiers, made as [PROF-004] states. The input
   list gives the hash of the input.

#### Scenario: SRZ-005.01 Output that a parser cannot read

- **WHEN** a parser of the format cannot read the output
- **THEN** the row has no `outputForm`, counts or hash, and `outcomeNote` states the reason

#### Scenario: SRZ-005.02 One flow array

- **WHEN** a YAML output has one array in flow style that is not empty
- **THEN** `outputForm` is `flow`

### Requirement: SRZ-007 The parser of the description is not part of the tool

The runner SHALL take the values of `outputForm`, `outputCounts` and `outputControlIdsSha256` with a
parser that is not part of the tool, outside the timed region.

#### Scenario: SRZ-007.01 Tool that reads its own output

- **WHEN** a tool can read the output that it wrote
- **THEN** the runner still uses another parser

### Requirement: SRZ-008 A serialization row declares what the call checks

In a `serialize` row, `checks` SHALL state what the serialize call checks, not what the load checks.
`duplicateKeys` is `not-applicable`, because the call reads no document.

#### Scenario: SRZ-008.01 Tool that does not check

- **WHEN** a tool checks the schema during a load and checks nothing during a serialization
- **THEN** `structure` of the `serialize` row is `none`

### Requirement: SRZ-006 A serialization row reports no memory

A `serialize` row SHALL report no memory values. The peak of its process includes the load that
makes the object model. [MEAS-013] permits this.

#### Scenario: SRZ-006.01 Row with the outcome `ok`

- **WHEN** a runner writes a `serialize` row
- **THEN** the row has times and no `memory`

### Requirement: SRZ-009 Rows with different output forms do not compare

Two `serialize` rows SHALL compare only when both have an `outputForm` and the values are equal, in
addition to what [RSLT-008] requires.

#### Scenario: SRZ-009.01 Compact and indented output

- **WHEN** one row has compact output and the other has indented output
- **THEN** the rows do not compare

#### Scenario: SRZ-009.02 Output that a parser cannot read

- **WHEN** two rows have no `outputForm`
- **THEN** the rows do not compare

[LOAD-002]: ../load/spec.md#requirement-load-002-the-check-of-a-load-compares-counts
[MEAS-012]: ../measurement/spec.md#requirement-meas-012-a-runner-uses-the-defaults-that-a-user-gets
[PROF-004]: ../profile-resolution/spec.md#requirement-prof-004-the-check-of-a-resolution-compares-control-identifiers
[MEAS-013]: ../measurement/spec.md#requirement-meas-013-memory-comes-from-a-process-of-its-own
[RSLT-008]: ../results/spec.md#requirement-rslt-008-two-rows-compare-only-when-the-work-and-the-host-are-equal
[SRZ-003]: #requirement-srz-003-the-runner-asks-for-one-form-for-each-format
