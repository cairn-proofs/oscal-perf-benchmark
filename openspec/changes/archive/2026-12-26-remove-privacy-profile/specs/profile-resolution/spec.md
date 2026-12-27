# Spec Delta

## MODIFIED Requirements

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

