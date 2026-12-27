# results Specification

## Purpose

Defines what a result file states about a tool and its rows. It also defines when two rows compare,
so that a reader does not compare times of different work.

## Requirements

### Requirement: RSLT-001 A result file conforms to the result schema

A result file SHALL be a JSON document that conforms to
[`schema/result.schema.json`](../../../schema/result.schema.json). It holds the benchmark version,
the benchmark commit, one tool, its runtime, the host and the rows. The benchmark commit is the full
hash of the commit of the benchmark repository that the run used. The run MUST use the files of
that commit without changes.

#### Scenario: RSLT-001.01 Two tools

- **WHEN** a person measures two tools on one host
- **THEN** the person writes two result files

#### Scenario: RSLT-001.02 Result file with no commit

- **WHEN** a result file gives the benchmark version and no benchmark commit
- **THEN** the file does not conform to the benchmark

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

### Requirement: RSLT-013 One manifest release defines the constraints

The constraints of the benchmark SHALL be the entries of
[`constraints.json`](https://github.com/cairn-proofs/oscal-bindings-specs/blob/v0.14.0%2Boscal.1.2.3/manifest/1.2.3/constraints.json)
of `oscal-bindings-specs`, release `v0.14.0+oscal.1.2.3`. Each entry is evaluated as the
`constraint-validation` spec of that release defines. A tool can do this with any code.

#### Scenario: RSLT-013.01 Open list of values

- **WHEN** a value is in a list with `allow-other` true and not in a closed list for the same node
- **THEN** the value is not a failure

### Requirement: RSLT-011 A full check covers each entry that can fail

`constraints` SHALL be `full` only when the tool evaluates each entry of [RSLT-013] that can select
a node in a document of a model that `checks` covers, and that is one of these:

1. An entry with `reportable` true.
2. An `allowed-values` entry with `allow-other` false.

#### Scenario: RSLT-011.01 Warning constraint

- **WHEN** a tool evaluates each of these entries and no constraint of level `WARNING`
- **THEN** `constraints` is `full`

#### Scenario: RSLT-011.02 Constraint that the manifest leaves out

- **WHEN** a tool does not evaluate a constraint of NIST that the manifest leaves out as defective
- **THEN** that constraint does not make `constraints` `partial`

#### Scenario: RSLT-011.03 One entry is missing

- **WHEN** a tool evaluates each of these entries but one
- **THEN** `constraints` is `partial`

#### Scenario: RSLT-011.04 Entry of another model

- **WHEN** a catalog load evaluates no entry that selects nodes only in a system security plan
- **THEN** those entries do not make `constraints` `partial`

#### Scenario: RSLT-011.05 List that the JSON Schema enforces

- **WHEN** a tool does not use the JSON Schema and accepts a value outside a closed list
- **THEN** `constraints` is `partial`

### Requirement: RSLT-005 Each row declares deferred work and threads

A row with the outcome `ok` SHALL state in `lazy` if the tool defers work until a caller reads a
value. It SHALL state in `threads` the highest number of threads that the operation uses. This
number does not include a thread that does only the work of the runtime, such as garbage collection
or compilation.

#### Scenario: RSLT-005.01 Parallel checks

- **WHEN** a tool checks a document with 8 threads
- **THEN** `threads` is 8

#### Scenario: RSLT-005.02 Threads of the garbage collector

- **WHEN** a tool runs on one thread, and the runtime collects garbage on other threads
- **THEN** `threads` is 1

### Requirement: RSLT-006 Each row holds every sample

A row with the outcome `ok` SHALL hold every sample in the order of the run. The statistic of a row
is the median of its samples.

#### Scenario: RSLT-006.01 Sample that is much slower

- **WHEN** one sample is three times as long as the others
- **THEN** the row holds that sample, and the median includes it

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

### Requirement: RSLT-008 Two rows compare only when the work and the host are equal

Two rows compare only when all of these are equal:

1. The benchmark version.
2. The host, with nothing else busy on it.
3. The operation, the input and the format.
4. `checks`. For a partial check, the notes name the same missing checks and skipped parts.
   The words can differ.
5. `errorMode`, when the rows have one. Rows with the mode `limit` do not compare.
6. The benchmark commit.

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

#### Scenario: RSLT-008.05 Different commits

- **WHEN** two result files give the same benchmark version and different benchmark commits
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

[RSLT-013]: #requirement-rslt-013-one-manifest-release-defines-the-constraints
