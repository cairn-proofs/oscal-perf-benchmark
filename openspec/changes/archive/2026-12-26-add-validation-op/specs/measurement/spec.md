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

- **WHEN** a tool checks constraints by default, the spec of the operation does not require an
  option that disables this check, and a runner sets that option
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

### Requirement: MEAS-013 Memory comes from a process of its own

A runner SHALL measure the memory of an in-process operation in a new process that makes one call,
unless the spec of the operation states that its rows report no memory.
The process MUST NOT hold an OSCAL document that the call does not read.
It SHALL report two values in bytes:

1. The resident memory of the process when the inputs are in memory, before the call.
2. The peak resident memory of the process, after the call.

#### Scenario: MEAS-013.01 Memory of a load

- **WHEN** a runner measures the memory of a load
- **THEN** the process makes no warm-up call and takes no sample

#### Scenario: MEAS-013.02 Operation with no memory values

- **WHEN** the spec of an operation states that its rows report no memory
- **THEN** the runner starts no memory process for those rows

### Requirement: MEAS-014 The complete outcome is in memory when the runner reads the peak

The outcome of a call is the object model, the error or the answer of a validation. When a runner
measures memory, the process MUST keep the outcome until the runner reads the peak. When [MEAS-004]
applies to the operation, the process MUST visit every value of the object model before the runner
reads the peak.

#### Scenario: MEAS-014.01 Error that holds a copy of the document

- **WHEN** the error of a rejected document holds a copy of that document
- **THEN** the peak includes the memory of the copy

#### Scenario: MEAS-014.02 Tool that builds objects on access

- **WHEN** a tool builds the objects of the controls when a caller reads them
- **THEN** the peak includes the memory of those objects

[MEAS-004]: #requirement-meas-004-the-timed-region-includes-deferred-work
