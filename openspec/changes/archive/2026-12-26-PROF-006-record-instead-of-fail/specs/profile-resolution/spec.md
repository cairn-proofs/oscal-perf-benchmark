# Spec Delta

## ADDED Requirements

### Requirement: PROF-008 A resolution row gives the contents of its controls

A `resolve-profile` row with the outcome `ok` SHALL give in `controlContents` the numbers of params,
parts, props and links in the resolved catalog. Each number includes the items at every depth inside
the controls. It does not include the items outside the controls. These numbers are not part of the
check of [PROF-004]. The input list gives the numbers that the selected controls have in the input
`catalog`.

#### Scenario: PROF-008.01 Tool that removes links

- **WHEN** a resolved catalog holds the listed controls and fewer links than the input list gives
- **THEN** the check passes, and the row gives the number of links that the resolved catalog holds

#### Scenario: PROF-008.02 Controls with no content

- **WHEN** a tool gives a catalog that holds only the identifiers and the titles of the listed
  controls
- **THEN** the check passes, and each of the four numbers is 0

#### Scenario: PROF-008.03 Properties that the tool adds to the metadata

- **WHEN** a tool writes a property into the metadata of the resolved catalog
- **THEN** the number of props does not include it, because the property is outside the controls

### Requirement: PROF-009 Rows with different contents do not compare

Two `resolve-profile` rows SHALL compare only when each number of [PROF-008] is equal, in addition
to what [RSLT-008] requires.

#### Scenario: PROF-009.01 Different numbers of links

- **WHEN** two rows give the same numbers of params, parts and props, and different numbers of links
- **THEN** the rows do not compare

#### Scenario: PROF-009.02 Equal numbers that differ from the input list

- **WHEN** two rows give the same four numbers, which differ from the input list, and conform to
  [RSLT-008]
- **THEN** the rows compare

#### Scenario: PROF-009.03 Report with different numbers of links

- **WHEN** a report shows two rows with different numbers of links next to each other
- **THEN** it shows the two numbers of links next to the times, as [RSLT-009] requires

[PROF-004]: #requirement-prof-004-the-check-of-a-resolution-compares-control-identifiers
[PROF-008]: #requirement-prof-008-a-resolution-row-gives-the-contents-of-its-controls
[RSLT-008]: ../results/spec.md#requirement-rslt-008-two-rows-compare-only-when-the-work-and-the-host-are-equal
[RSLT-009]: ../results/spec.md#requirement-rslt-009-a-report-shows-the-difference-between-rows-that-do-not-compare

## REMOVED Requirements

### Requirement: PROF-006 The check of a resolution compares the content of the controls

**Reason**: The content of the controls depends on a choice about correct OSCAL. The benchmark
measures speed and does not make that choice.

**Migration**: Write the numbers into `controlContents`, as PROF-008 states. Compare rows as
PROF-009 states.
