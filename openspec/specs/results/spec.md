# results Specification

## Purpose

Defines what a result file states about a tool and its rows. It also defines when two rows compare,
so that a reader does not compare times of different work.

## Requirements

### Requirement: RSLT-001 A result file conforms to the result schema

A result file SHALL be a JSON document that conforms to
[`schema/result.schema.json`](../../../schema/result.schema.json). It holds the benchmark version,
one tool, its runtime, the host and the rows.

#### Scenario: RSLT-001.01 Two tools

- **WHEN** a person measures two tools on one host
- **THEN** the person writes two result files

### Requirement: RSLT-002 Each row states its outcome

The `outcome` of a row SHALL be one of these values:

1. `ok`: the check of the operation passed.
2. `check-failed`: the tool ran the operation, and the check failed.
3. `unsupported`: the tool cannot run the operation, or cannot read the format.

A result file can leave out an unsupported row.

#### Scenario: RSLT-002.01 Tool without YAML

- **WHEN** a tool cannot read YAML
- **THEN** a YAML row has the outcome `unsupported`, or the file has no YAML row

#### Scenario: RSLT-002.02 Tool that accepts an invalid document

- **WHEN** a tool does not check datatypes and accepts an invalid catalog
- **THEN** the row has the outcome `check-failed`

### Requirement: RSLT-003 Each row declares what the tool checked

A row with the outcome `ok` SHALL declare in `checks` how much of each kind the operation checks:

1. `duplicateKeys`: an object that has a key twice.
2. `structure`: unknown, missing and repeated members, and value types.
3. `datatypes`: the patterns of the OSCAL datatypes.
4. `constraints`: the Metaschema constraints.

The value is `none`, `partial` or `full`. For XML, `duplicateKeys` is `not-applicable`.

#### Scenario: RSLT-003.01 Tool that does not evaluate constraints

- **WHEN** a load checks the document against the JSON Schema only
- **THEN** `constraints` is `none`

### Requirement: RSLT-004 A partial check has a note

When a value of `checks` is `partial`, the row SHALL state in `checksNote` what the tool does not
check.

#### Scenario: RSLT-004.01 Tool that checks one kind of constraint

- **WHEN** a tool evaluates the `allowed-values` constraints only
- **THEN** `constraints` is `partial`, and `checksNote` states that the tool does not check the
  other kinds

### Requirement: RSLT-005 Each row declares deferred work and threads

A row with the outcome `ok` SHALL state in `lazy` if the tool defers work until a caller reads a
value. It SHALL state in `threads` the highest number of threads that the operation uses.

#### Scenario: RSLT-005.01 Parallel checks

- **WHEN** a tool checks a document with 8 threads
- **THEN** `threads` is 8

### Requirement: RSLT-006 Each row holds every sample

A row with the outcome `ok` SHALL hold every sample in the order of the run. The statistic of a row
is the median of its samples.

#### Scenario: RSLT-006.01 Sample that is much slower

- **WHEN** one sample is three times as long as the others
- **THEN** the row holds that sample, and the median includes it

### Requirement: RSLT-007 A row that ends with an error declares its error mode

A row with the outcome `ok` whose operation ends with an error SHALL declare `errorMode`:

1. `first`: the tool stops at the first error of every document.
2. `limit`: a limit on the number of errors stopped the tool before the end of the document.
3. `all`: the tool checked the whole document and collected the errors.

#### Scenario: RSLT-007.01 One fault

- **WHEN** a tool collects errors, and the document has one fault
- **THEN** `errorMode` is `all`

#### Scenario: RSLT-007.02 Limit that the document does not reach

- **WHEN** a tool stops at 1,000 errors, and it reports 324 errors for the document
- **THEN** `errorMode` is `all`

#### Scenario: RSLT-007.03 Limit that stops the tool

- **WHEN** a tool stops at 100 errors, and the document has 324 faults
- **THEN** `errorMode` is `limit`

### Requirement: RSLT-008 Two rows compare only when the work and the host are equal

Two rows compare only when all of these are equal:

1. The benchmark version.
2. The host, with nothing else busy on it.
3. The operation, the input and the format.
4. `checks`. For a partial check, the notes name the same missing checks. The words can differ.
5. `errorMode`, when the rows have one. Rows with the mode `limit` do not compare.

A report MUST NOT state that one tool is faster, or uses less memory, from two rows that do not
compare.

#### Scenario: RSLT-008.01 Different checks

- **WHEN** one tool declares `constraints` as `full` and the other as `none`
- **THEN** the rows do not compare

#### Scenario: RSLT-008.02 Different hosts

- **WHEN** two result files come from different hosts
- **THEN** their rows do not compare

#### Scenario: RSLT-008.03 Partial checks

- **WHEN** two rows declare `constraints` as `partial`, and their notes name different missing
  checks
- **THEN** the rows do not compare

#### Scenario: RSLT-008.04 Different error modes

- **WHEN** one tool stops at the first error and another tool collects the errors
- **THEN** their rows do not compare

### Requirement: RSLT-009 A report shows the difference between rows that do not compare

When a report shows rows that do not compare next to each other, it MUST show each difference
between them next to the times.

#### Scenario: RSLT-009.01 Table with different checks

- **WHEN** a table shows a tool that checks constraints and a tool that does not
- **THEN** the table shows the `constraints` value of each tool

### Requirement: RSLT-010 A report has no combined score

A report MUST NOT combine rows of the benchmark into one score or one rank.

#### Scenario: RSLT-010.01 Average over operations

- **WHEN** a report gives the average of the load time and the profile resolution time as one number
- **THEN** the report does not conform to the benchmark
