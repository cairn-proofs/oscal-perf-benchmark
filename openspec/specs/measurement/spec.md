# measurement Specification

## Purpose

Defines how a runner times an operation and measures its memory. These rules apply to every
operation of the benchmark, so that the spec of an operation states only what is special to it.

## Requirements

### Requirement: MEAS-001 A runner measures rows

A runner is the program that runs the operations of the benchmark with one tool. It SHALL measure
each row separately. A row is one operation, one input and one format. The format is JSON, XML or
YAML.

#### Scenario: MEAS-001.01 Two formats of one input

- **WHEN** a runner loads the catalog in JSON and in YAML
- **THEN** it reports two rows

### Requirement: MEAS-002 A runner checks the outcome before it reports a time

The spec of each operation defines a check of the outcome. A runner MUST do this check before it
takes a sample, outside the timed region. For an operation that the runner calls inside its own
process, the check MUST be in the process that takes the samples. When the check fails, the runner
MUST NOT report a time or a memory value for the row.

#### Scenario: MEAS-002.01 Correct outcome

- **WHEN** the check of a row passes
- **THEN** the runner takes the samples and reports them

#### Scenario: MEAS-002.02 Wrong outcome

- **WHEN** a tool loads the catalog and the object model holds too few controls
- **THEN** the row reports a failed check, and it holds no time and no memory value

### Requirement: MEAS-003 The timed region starts with bytes in memory

The timed region is the part of a run that the clock measures. Each OSCAL document that an operation
reads inside the timed region MUST be in memory as bytes before the region starts. The runner MUST
NOT read such a document from a file or a network inside the timed region. When a tool accepts only
text, the runner MUST decode the bytes inside the timed region.

#### Scenario: MEAS-003.01 Tool that accepts text only

- **WHEN** the load function of a tool takes a string
- **THEN** the time of the row includes the decode from UTF-8

#### Scenario: MEAS-003.02 Tool that reads from a path only

- **WHEN** a tool can load a document from a file path only
- **THEN** the runner reports the row as unsupported

#### Scenario: MEAS-003.03 Tool that reads its own files

- **WHEN** the first call of a tool reads a schema from the files of the tool
- **THEN** the time of the first call includes that read, and the row conforms to the benchmark

### Requirement: MEAS-004 The timed region includes deferred work

Some tools defer work until a caller reads a value. This rule applies when such a tool ends an
operation with an object model. The runner MUST visit every value of the object model inside the
timed region.

#### Scenario: MEAS-004.01 Tool that builds objects on access

- **WHEN** a tool returns from its load function before it builds the objects of the controls
- **THEN** the time of the row includes a visit to every value of the document

### Requirement: MEAS-015 Each call does the full work

A call MUST NOT use a result that an earlier call made from an OSCAL document. It can use the object
that the operation starts with, but nothing that an earlier call of the operation stored from a
document, in that object or elsewhere. When a tool keeps such results, the runner MUST prevent the
reuse. When the runner cannot prevent it, the runner reports the row as unsupported. A tool can keep
state that does not depend on the documents.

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

### Requirement: MEAS-005 Each in-process row runs in a fresh process

An in-process operation is an operation that the runner calls inside its own process. A runner MUST
measure each row of an in-process operation in a new process. Before the first call, that process
MUST NOT hold a loaded OSCAL document that the operation does not need.

#### Scenario: MEAS-005.01 Row after another row

- **WHEN** a runner measures the load of the catalog and then the resolution of a profile
- **THEN** each row runs in its own process

### Requirement: MEAS-006 The first call of an in-process operation is reported separately

A runner SHALL report the time of the first call of an in-process operation in the process. This
time MUST NOT be a sample. Before the first call, the process MUST NOT call the tool, except to make
and prepare the object that the operation starts with. When the tool needs a call that prepares it,
the time of the first call MUST include that call.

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

### Requirement: MEAS-007 A runner warms up an in-process operation

A runner MUST make warm-up calls of an in-process operation between the first call and the first
sample. It MUST make at least 3 warm-up calls, and they MUST take at least 1 second in total.

#### Scenario: MEAS-007.01 Fast operation

- **WHEN** one call takes 1 ms
- **THEN** the runner makes warm-up calls for at least 1 second

#### Scenario: MEAS-007.02 Slow operation

- **WHEN** one call takes 5 seconds
- **THEN** the runner makes at least 3 warm-up calls

### Requirement: MEAS-008 A row has at least 10 samples

A runner MUST take at least 10 samples of an in-process operation. A sample is the time of one call.
When one call takes less than 50 ms, the runner MUST time a batch of calls that takes at least 50
ms. The sample is then the time of the batch divided by its number of calls.

#### Scenario: MEAS-008.01 Slow call

- **WHEN** one call takes 200 ms
- **THEN** each sample is the time of one call

#### Scenario: MEAS-008.02 Fast call

- **WHEN** one call takes 1 ms
- **THEN** each sample is the time of a batch of 50 calls or more, divided by the number of calls

### Requirement: MEAS-009 A runner collects garbage between samples only

Some runtimes have a garbage collector that a program can start. With such a runtime, the runner
MUST start a full collection before each sample, outside the timed region. The collector MUST keep
its default settings during the sample.

#### Scenario: MEAS-009.01 Collector that is disabled during a sample

- **WHEN** a runner disables the garbage collector while it takes the samples
- **THEN** the row does not conform to the benchmark

### Requirement: MEAS-010 Nothing else of the benchmark runs during a timed region

During a timed region, a runner MUST NOT run another part of the benchmark. The tool can use more
than one thread inside a timed region.

#### Scenario: MEAS-010.01 Two rows

- **WHEN** a runner has two rows to measure
- **THEN** the second row starts after the first row ends

#### Scenario: MEAS-010.02 Memory process of another row

- **WHEN** a runner takes samples of one row
- **THEN** it does not measure the memory of another row at the same time

### Requirement: MEAS-011 A runner uses a monotonic clock

A runner MUST measure time with a clock that a change of the system time does not affect.

#### Scenario: MEAS-011.01 System time changes during a sample

- **WHEN** the system time moves back by one second during a sample
- **THEN** the sample does not change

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

### Requirement: MEAS-017 A runner uses the dependencies that a user gets

A runner MUST use each dependency build that the usual install of the tool puts on the host. The
usual install has no extra step. When a tool selects a parser or an emitter from
what is installed, the runner MUST NOT replace that selection.

#### Scenario: MEAS-017.01 Package with a native parser

- **WHEN** the installed dependency holds a native parser and a slower parser
- **AND** the tool selects the native parser
- **THEN** the runner measures the native parser

#### Scenario: MEAS-017.02 Host with no native parser

- **WHEN** the usual install on a host gives a dependency with no native parser
- **THEN** the runner measures the parser that the tool selects, and adds no native parser

#### Scenario: MEAS-017.03 Runner that selects the parser

- **WHEN** a runner makes the tool use a parser that the tool does not select on that host
- **THEN** the row does not conform to the benchmark

### Requirement: MEAS-018 A row names a parser that depends on the install

A tool can select its parser or emitter from what is installed. Each `ok` row that uses such a
parser or emitter SHALL name it in `outcomeNote`.

#### Scenario: MEAS-018.01 YAML load

- **WHEN** a tool can read YAML with two parsers of one dependency, and a YAML load row has the
  outcome `ok`
- **THEN** `outcomeNote` names the parser that the row used

### Requirement: MEAS-016 No build is tuned with the inputs

A build of the tool or of the runner MUST NOT use a profile that comes from a run on the inputs of
the benchmark.

#### Scenario: MEAS-016.01 Optimization with a profile

- **WHEN** a person runs the tool on the catalog of the benchmark, and compiles the tool with the
  profile of that run
- **THEN** a row that comes from this build does not conform to the benchmark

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
