# Design

## Context

See [proposal.md](proposal.md) for the reason. `BENCHMARK.md` has eight sections. Sections 3 to 7
hold the rules, and section 2 describes the data in `inputs/inputs.json`. No tool has run the
benchmark, and no result file exists. So the text can move with no migration.

An identifier holds the prefix of its capability. A requirement that moves to another capability
therefore gets a new identifier, and each citation of the old one breaks. The set of capabilities
must stay stable when the benchmark gets more operations.

## Goals / Non-Goals

**Goals:**

1. A new operation adds a spec and moves no requirement.
2. Each rule and each data value has one home.

**Non-Goals:**

1. New operations or formats, and inputs other than `catalog-invalid-many`.
2. A shared harness, or a program that checks a result file.

## Decisions

### 1. One capability for each operation, and three shared capabilities

The operations are the part that grows. `load` and `profile-resolution` hold what is special to an
operation: its timed region, its check and its failure cases. `measurement`, `inputs` and `results`
hold the rules that every operation shares.

One test decides where a requirement goes: if the operation did not exist, would the rule still
apply? If yes, it goes in a shared capability. The test moves three rules of the draft away from the
load operation: the input as bytes ([MEAS-003]), the visit of deferred values ([MEAS-004]) and the
error mode ([RSLT-007]). The first two also apply to a profile resolution. The error mode applies to
every operation that ends with an error.

Alternatives:

1. One `operations` capability. It would need a split when it grows, and a split changes
   identifiers.
2. A capability for each format or each OSCAL model. The rules are almost equal for each of them, so
   most requirements would repeat. The format is a part of a row ([MEAS-001]).
3. A capability for failure cases. `load-invalid` has the same start and the same function as
   `load`, so both change together.

### 2. Rules about the process apply to in-process operations

[MEAS-005] to [MEAS-008], [MEAS-013] and [MEAS-014] apply to an operation that the runner calls in
its own process. An operation that starts a command-line tool has no warm process. It can get its
own capability, and these rules do not need an exception.

### 3. The specs hold rules, and the data files hold data

`inputs/inputs.json` keeps the hashes, the sizes and the expected values.
`schema/result.schema.json` keeps the shape of a result file. The specs state the meaning and link
to the files. They do not copy a value, because two copies can differ.

### 4. The check of a resolution uses counts that NIST content confirms

The four baseline profiles select controls and change nothing in them. So each control of the
resolved catalog has the same params, parts, props and links as in the catalog. The resolved
catalogs that NIST publishes at the same commit confirm this for every control. `scripts/inputs.py`
can thus calculate the totals of a profile from its controls in the catalog. The totals for
`inputs/inputs.json` are:

| Input | params | parts | props | links |
|---|---|---|---|---|
| `catalog`, whole document | 1600 | 12735 | 20303 | 8989 |
| `profile-low` | 445 | 3058 | 4424 | 3401 |
| `profile-moderate` | 643 | 4701 | 6906 | 4574 |
| `profile-high` | 767 | 5594 | 8333 | 5026 |
| `profile-privacy` | 259 | 2082 | 2896 | 2108 |

The counts do not include the metadata and the back matter of a resolved catalog, because tools
write different content there. The counts cannot find a changed text. A full comparison needs a
canonical form, and that costs each implementer more than it protects.

### 5. Identifiers follow the shared preset

| Prefix | Capability |
|---|---|
| `MEAS` | `measurement` |
| `INPUT` | `inputs` |
| `RSLT` | `results` |
| `LOAD` | `load` |
| `PROF` | `profile-resolution` |

The `cairn-spec-driven` preset holds the identifier rules. `openspec/spec-ids.yaml` records each
prefix and the next free number. The other cairn-proofs projects do not use these prefixes.

`openspec/config.yaml` also gets one rule of this project: the test of decision 1. Each later change
then uses the same test.

### 6. A batch is necessary for a call of less than 50 ms

The draft says that a sample is one call or a batch that takes at least 50 ms. It does not say when
a batch is necessary. [MEAS-008] requires a batch when one call takes less than 50 ms, because the
clock and the scheduler disturb a short sample more.

### 7. `catalog-invalid-many` uses one replacement rule

The rule changes the `class` of each control that has the value `SP800-53` to `5P800-53`. This is
the edit of the other invalid inputs, applied to 324 controls. It keeps the size of each file.
Nothing refers to the value, so each control has one fault.

`inputs/inputs.json` holds the rule as a replacement of text, and the number of replacements:

| Format | Old text | New text | Replacements |
|---|---|---|---|
| JSON | `"class": "SP800-53"` | `"class": "5P800-53"` | 324 |
| XML | `<control class="SP800-53"` | `<control class="5P800-53"` | 324 |
| YAML | `class: SP800-53` and a line feed | `class: 5P800-53` and a line feed | 324 |

`scripts/inputs.py` applies the rule and fails when the number differs. The three rules change the
same 324 controls. The JSON Schema of OSCAL 1.2.3 reports 324 `pattern` errors for the JSON file.

Alternative: a generated document with thousands of faults. It needs a generator or a new file to
publish. The 324 faults show the difference between the error modes with neither.

### 8. `BENCHMARK.md` becomes a guide

It keeps its path, because the README and
[#1](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/1) link to it. It holds:

1. The scope and the status of the draft.
2. A table of the specs, in the order to read them.
3. The steps to implement the benchmark, with a link to the requirements of each step.
4. The list of what the draft does not cover.

## Risks / Trade-offs

1. [A declaration can be false, for example `checks` or `errorMode`] → The rows name the tool and
   its version, so another person can repeat the run.
2. [No program checks the identifiers in this repository] → A reviewer compares the specs with
   `openspec/spec-ids.yaml`. The first version has 44 requirements in five files.
3. [The guide and the specs can disagree] → The guide states no rule. It says that the specs win.
4. [A reader from outside must open several files] → The guide gives the order. `measurement` and
   one operation are enough to start.

[MEAS-001]: specs/measurement/spec.md
[MEAS-003]: specs/measurement/spec.md
[MEAS-004]: specs/measurement/spec.md
[MEAS-005]: specs/measurement/spec.md
[MEAS-008]: specs/measurement/spec.md
[MEAS-013]: specs/measurement/spec.md
[MEAS-014]: specs/measurement/spec.md
[RSLT-007]: specs/results/spec.md
