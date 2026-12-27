# profile-resolution Specification

## Purpose

Defines the operation that resolves an OSCAL profile against a catalog. It gives the timed region,
the source of the catalog and the check of the resolved catalog.

## Requirements

### Requirement: PROF-001 A resolution starts with a loaded profile

The operation `resolve-profile` SHALL start with a profile that the tool loaded and with the bytes
of the catalog. It SHALL end when the caller has the resolved catalog in the object model of the
tool. The load of the profile is outside the timed region. The load of the catalog is inside it.

#### Scenario: PROF-001.01 Tool that resolves in two steps

- **WHEN** a caller loads the catalog with one function and resolves the profile with another
  function
- **THEN** the time of the row includes both functions

### Requirement: PROF-002 The runner gives the catalog from memory

The runner SHALL give the tool the bytes of the input `catalog` for each link to the catalog that
the tool follows. The bytes SHALL be in the format of the row. Before the timed region, the runner
can remove the links to the other formats from the loaded profile.

#### Scenario: PROF-002.01 Tool that follows the first link

- **WHEN** a tool follows the first link of the profile, which names the XML catalog, and the row is
  a JSON row
- **THEN** the runner removes the links to XML and YAML, and the tool gets the JSON catalog

#### Scenario: PROF-002.02 Tool with no hook for the catalog

- **WHEN** a tool reads an imported catalog from a file or the network only
- **THEN** the row has the outcome `unsupported`

### Requirement: PROF-003 The timestamp of the result is fixed when the tool permits it

When a tool lets the caller set the time that it writes into the resolved catalog, the runner SHALL
set `2026-01-01T00:00:00Z`.

#### Scenario: PROF-003.01 Tool that uses the system time

- **WHEN** a tool always writes the current time
- **THEN** the row still conforms to the benchmark

### Requirement: PROF-004 The check of a resolution compares control identifiers

The operation SHALL use the inputs `profile-low`, `profile-moderate` and `profile-high`. The check
compares the resolved catalog with the input list. It passes when the number of controls and the
SHA-256 of their identifiers are equal. The hashed text is the unique identifiers, sorted by code
point, each with a line feed after it, in UTF-8.

#### Scenario: PROF-004.01 Other order of controls

- **WHEN** a tool gives the listed controls in another order than the catalog
- **THEN** the check passes

#### Scenario: PROF-004.02 Control that the profile does not select

- **WHEN** the resolved catalog holds one control that the profile does not select
- **THEN** the check fails

### Requirement: PROF-006 The check of a resolution compares the content of the controls

The controls of the resolved catalog MUST also hold the listed numbers of params, parts, props and
links. If they do not, the check of [PROF-004] fails. Each number includes the items at every depth
inside the controls. It does not include the items outside the controls.

#### Scenario: PROF-006.01 Controls with no content

- **WHEN** a tool gives a catalog that holds only the identifiers and the titles of the controls
- **THEN** the check fails

#### Scenario: PROF-006.02 Properties that the tool adds to the metadata

- **WHEN** a tool writes a property into the metadata of the resolved catalog
- **THEN** the check passes, because the property is outside the controls

### Requirement: PROF-005 The declared checks cover the catalog and the result

For a `resolve-profile` row, `checks` SHALL cover the catalog that the tool loads and the resolved
catalog together. A value is `full` only when the tool does the full check on both. When the tool
checks the two in different ways, `checksNote` SHALL name the difference. A resolved catalog that
the tool never reads as text cannot hold a key twice, so it needs no check for `duplicateKeys`.

#### Scenario: PROF-005.01 Tool that does not check its result

- **WHEN** a tool checks the full schema of the catalog and does not check the resolved catalog
- **THEN** `structure` is `partial`, and `checksNote` states that the tool does not check the result

#### Scenario: PROF-005.02 Result that is never text

- **WHEN** a tool does the full duplicate key check on the catalog text, and builds the resolved
  catalog as objects in memory
- **THEN** `duplicateKeys` is `full`

### Requirement: PROF-007 A resolution row gives the hash of the profile

The `inputSha256` of a `resolve-profile` row SHALL be the SHA-256 of the profile. The catalog is the
input `catalog` in the format of the row.

#### Scenario: PROF-007.01 JSON row

- **WHEN** a runner resolves the LOW baseline in JSON
- **THEN** `inputSha256` is the SHA-256 that the input list gives for `profile-low` in JSON

[PROF-004]: #requirement-prof-004-the-check-of-a-resolution-compares-control-identifiers
