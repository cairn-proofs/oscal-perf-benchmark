# Spec Delta

## MODIFIED Requirements

### Requirement: MEAS-012 A runner uses the defaults that a user gets

A runner MUST use the build of the tool that a user gets by default. The settings of the tool, the
compiler and the runtime MUST be the defaults. There are two exceptions. The runner can set:

1. An option that only lets it start a garbage collection.
2. An option that the spec of an operation requires.

#### Scenario: MEAS-012.01 Debug build

- **WHEN** the maintainers of a tool publish release builds
- **THEN** a row that comes from a debug build does not conform to the benchmark

#### Scenario: MEAS-012.02 Check that is on by default

- **WHEN** a tool checks constraints by default, and a runner sets an option that disables this
  check
- **THEN** the row does not conform to the benchmark

#### Scenario: MEAS-012.03 Larger heap

- **WHEN** a runner sets a larger heap than the default of the runtime
- **THEN** the row does not conform to the benchmark

#### Scenario: MEAS-012.04 Option that permits a collection

- **WHEN** a runner starts Node.js with `--expose-gc`
- **THEN** the row conforms to the benchmark

#### Scenario: MEAS-012.05 Option that an operation requires

- **WHEN** the spec of an operation requires compact output, and a runner sets the option that gives
  it
- **THEN** the row conforms to the benchmark

### Requirement: MEAS-015 Each call does the full work

A call MUST NOT use a result that an earlier call made from an OSCAL document. It can use the
object that the operation starts with, but nothing that an earlier call of the operation stored from
a document, in that object or elsewhere. When a tool keeps such results, the runner MUST prevent the reuse. When the runner cannot prevent it, the runner
reports the row as unsupported. A tool can keep state that does not depend on the documents.

#### Scenario: MEAS-015.01 Tool that keeps loaded documents

- **WHEN** a tool returns the same object model for the same bytes
- **THEN** the runner disables or empties the cache, so that each call loads the document

#### Scenario: MEAS-015.02 Catalog that a profile resolution loads

- **WHEN** a tool keeps the catalog that it loaded for an earlier profile resolution
- **THEN** the runner prevents the reuse, so that each call loads the catalog

#### Scenario: MEAS-015.03 Compiled validator

- **WHEN** a tool compiles its schema in the first call and keeps the validator
- **THEN** later calls can use the validator

#### Scenario: MEAS-015.04 Tool that keeps its output

- **WHEN** a tool keeps the output of the first serialization of an object model
- **THEN** the runner prevents the reuse, so that each call builds the output

### Requirement: MEAS-006 The first call of an in-process operation is reported separately

A runner SHALL report the time of the first call of an in-process operation in the process. This
time MUST NOT be a sample. Before the first call, the process MUST NOT call the tool, except to make and
prepare the object that the operation starts with. When the tool needs a call that prepares it, the time of
the first call MUST include that call.

#### Scenario: MEAS-006.01 Slow first call

- **WHEN** the first call takes 170 ms because the tool compiles its validators, and later calls
  take 2 ms
- **THEN** the row reports 170 ms as the first call, and no sample holds that time

#### Scenario: MEAS-006.02 Separate call that prepares the tool

- **WHEN** a caller must compile a schema with one function before it loads a document with another
  function
- **THEN** the time of the first call includes both functions

#### Scenario: MEAS-006.03 Object model that the runner visits

- **WHEN** an operation starts with an object model that the runner visits before the first call
- **THEN** the row conforms to the benchmark

### Requirement: MEAS-013 Memory comes from a process of its own

A runner SHALL measure the memory of an in-process operation in a new process that makes one call,
unless the spec of the operation states that its rows report no memory.
It SHALL report two values in bytes:

1. The resident memory of the process when the inputs are in memory, before the call.
2. The peak resident memory of the process, after the call.

#### Scenario: MEAS-013.01 Memory of a load

- **WHEN** a runner measures the memory of a load
- **THEN** the process makes no warm-up call and takes no sample

#### Scenario: MEAS-013.02 Operation with no memory values

- **WHEN** the spec of an operation states that its rows report no memory
- **THEN** the runner starts no memory process for those rows

[MEAS-004]: #requirement-meas-004-the-timed-region-includes-deferred-work
