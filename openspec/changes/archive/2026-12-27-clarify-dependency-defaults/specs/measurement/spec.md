# Spec Delta

## ADDED Requirements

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
