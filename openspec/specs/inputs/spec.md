# inputs Specification

## Purpose

Defines how the benchmark pins its input documents and derives invalid documents from them. It also
defines the expected values that the checks use. Every tool gets the same bytes.

## Requirements

### Requirement: INPUT-001 One list names every input

The benchmark SHALL name each input in [`inputs/inputs.json`](../../../inputs/inputs.json). An entry
SHALL hold:

1. An identifier that no other input has.
2. The OSCAL model of the document.
3. The expected values that the checks of the operations use.
4. For each format, the size in bytes and the SHA-256 of the file.

#### Scenario: INPUT-001.01 Catalog in three formats

- **WHEN** a person reads the entry of the catalog
- **THEN** it gives one size and one SHA-256 for each of JSON, XML and YAML

### Requirement: INPUT-002 Published content is pinned to a commit

For an input that another project publishes, the list SHALL give the repository, the full commit
hash and the path of the file.

#### Scenario: INPUT-002.01 New upstream release

- **WHEN** NIST publishes new content under the same path
- **THEN** the list still names the same bytes

### Requirement: INPUT-003 A run uses the bytes of the list

A row MUST use a file whose SHA-256 is the one that the list gives.

#### Scenario: INPUT-003.01 File with other line ends

- **WHEN** a copy of the catalog has other line ends than the listed file
- **THEN** a row that uses the copy does not conform to the benchmark

### Requirement: INPUT-004 The list identifies every fault of an invalid input

A fault is one place where a document breaks a rule of its format or of the OSCAL model of its
release. An invalid input SHALL be a listed valid input with one or more edits. The list SHALL
identify every fault that the edits cause. A valid input is an input with no known fault.

#### Scenario: INPUT-004.01 One fault

- **WHEN** an edit changes the `class` of one control from `SP800-53` to `5P800-53`, and nothing
  refers to that value
- **THEN** the list identifies one fault, because a token cannot start with a digit

#### Scenario: INPUT-004.02 Many faults

- **WHEN** edits make the `class` of 300 controls invalid
- **THEN** the list identifies 300 faults

#### Scenario: INPUT-004.03 Fault that the list does not identify

- **WHEN** an edit makes a control identifier invalid, a link refers to that identifier, and the
  list identifies only the identifier
- **THEN** the document cannot be an input, because the broken link is a second fault

### Requirement: INPUT-005 The list describes the edits of an invalid input

The entry of an invalid input SHALL give the identifier of the valid input. It SHALL also give each
edit, or one rule that gives every edit. An edit is a byte offset, the old text and the new text.

#### Scenario: INPUT-005.01 Person who makes the invalid input

- **WHEN** a person applies the edits to the valid input
- **THEN** the result has the SHA-256 of the invalid input

### Requirement: INPUT-006 The benchmark ships a program that prepares the inputs

The benchmark SHALL ship a program that gets each input and makes each invalid input. The program
MUST fail when a size or a SHA-256 differs from the list. It MUST also compare each expected value
and each listed fault with the JSON file of the input, and fail when one differs.

#### Scenario: INPUT-006.01 Damaged download

- **WHEN** a downloaded file has another SHA-256 than the list
- **THEN** the program fails and names the input

#### Scenario: INPUT-006.02 Wrong expected value

- **WHEN** the list gives a number of controls that the catalog does not hold
- **THEN** the program fails and names the input

#### Scenario: INPUT-006.03 Wrong control for a fault

- **WHEN** the list names the control `ac-2` for a fault that is in `ac-1`
- **THEN** the program fails and names the input
