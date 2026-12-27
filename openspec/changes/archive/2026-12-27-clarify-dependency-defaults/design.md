# Design

## Context

The change is to text and to the benchmark version. See [proposal.md](proposal.md#why). The result
file of `oscal-bindings` (Python) already names the PyYAML parser in `outcomeNote` of each YAML row.

## Goals / Non-Goals

**Goals:** two runners of one tool on one host measure the same parser and emitter.

**Non-Goals:** a rule that makes rows with different parsers not comparable. The parser that a user
gets is part of the tool.

## Decisions

### 1. The usual install on the host is the default

A user gets this build. Alternatives:

1. Require the slowest parser, which each host has. Most users do not get it.
2. Require the fastest parser. A runner then needs an extra step on some hosts, and the row shows a
   time that a user does not get.

### 2. The rules are new requirements

MEAS-012 covers the build and the settings of the tool, the compiler and the runtime. New
requirements keep each requirement below 500 characters.

### 3. `outcomeNote` holds the name, with no new field

The schema cannot tell which rows have a selection, so it cannot require a new field.

### 4. The version becomes `0.4.0`

[CONTRIBUTING.md](../../../../CONTRIBUTING.md#rules-for-a-change) rule 3 applies: a runner that
replaced the parser of its tool gets a different result.

## Risks / Trade-offs

1. No check finds a row that does not name its parser. → A reviewer of the result file checks it.
2. Rows from two installs of one host can use different parsers and still compare. → `outcomeNote`
   shows the difference.
