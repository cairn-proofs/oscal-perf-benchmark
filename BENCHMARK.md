# Guide to the benchmark, draft 0.4

This guide helps you implement the benchmark. The specs in [`openspec/specs/`](openspec/specs/) are
the normative text. When this guide and a spec disagree, the spec is correct.

## Scope

The draft has six operations: `load`, `load-invalid`, `resolve-profile`, `serialize`,
`validate-schema` and `validate-constraints`. Each operation is optional, and so is each format. The
draft covers libraries that a program can call. It does not cover command-line tools yet.

## Specs, in reading order

| Spec | What it defines |
|---|---|
| [`measurement`](openspec/specs/measurement/spec.md) | How a runner measures time and memory, for every operation |
| [`inputs`](openspec/specs/inputs/spec.md) | How the benchmark pins its documents and makes the invalid ones |
| [`load`](openspec/specs/load/spec.md) | The operations `load` and `load-invalid` |
| [`validate-schema`](openspec/specs/validate-schema/spec.md) | The operation `validate-schema` |
| [`validate-constraints`](openspec/specs/validate-constraints/spec.md) | The operation `validate-constraints` |
| [`profile-resolution`](openspec/specs/profile-resolution/spec.md) | The operation `resolve-profile` |
| [`serialize`](openspec/specs/serialize/spec.md) | The operation `serialize` |
| [`results`](openspec/specs/results/spec.md) | What a result file states, and when two rows compare |

To start, read `measurement` and the spec of one operation.

## Steps

1. Get the inputs with `python3 scripts/inputs.py`. The hashes and the expected values are in
   [`inputs/inputs.json`](inputs/inputs.json) ([INPUT-001] to [INPUT-006]).
2. Learn what a row is and where the timed region starts ([MEAS-001], [MEAS-003]).
3. Write the call that each operation times: [LOAD-001], [LOAD-003] and [PROF-001]. For
   `resolve-profile`, also read [PROF-002] and [PROF-003]. For `serialize`, read [SRZ-001] to
   [SRZ-003]. For `validate-schema`, read [VSCH-001], [VSCH-002] and [VSCH-004]. For
   `validate-constraints`, read [VCON-001], [VCON-002] and [VCON-004].
4. Write the check of each outcome ([MEAS-002]). The checks are in [LOAD-002], [LOAD-004],
   [LOAD-005], [PROF-004], [SRZ-004], [VSCH-003] and [VCON-003]. The check of a
   validation row uses each input of the operation. It runs after the first call ([MEAS-006]).
5. Make sure that each call does the full work ([MEAS-004], [MEAS-015]).
6. Use the default build and settings ([MEAS-012], [MEAS-016] to
   [MEAS-018]).
7. Start one process for each row, and take the times: [MEAS-005] to [MEAS-011].
8. Measure the memory in a separate process ([MEAS-013], [MEAS-014]).
   A `serialize` row has no memory values ([SRZ-006]). For a validation row, the memory process
   does not make the calls of the check ([MEAS-013]).
9. Declare what the tool checks and how it works: [RSLT-003] to [RSLT-005], [RSLT-007],
   [RSLT-011] to [RSLT-013], [PROF-005], [PROF-008], [SRZ-005], [SRZ-007], [SRZ-008],
   [VSCH-002] and [VCON-002].
10. Write a file that conforms to [`schema/result.schema.json`](schema/result.schema.json):
    [RSLT-001], [RSLT-002], [RSLT-006] and [PROF-007]. In `benchmarkCommit`, give the commit that
    `git rev-parse HEAD` shows in your copy of this repository.
11. Before you compare two tools, read [RSLT-008] to [RSLT-010], [SRZ-009] and [PROF-009].

## Not in this draft

These need a decision or an input first:

1. Command-line tools, which need a row that includes the start of the process.
2. Malformed documents, thousands of errors, a load that ends with a constraint failure and a failed
   profile resolution.
3. Large documents of other models. NIST publishes no large system security plan, so one must be
   generated.
4. One shape at several sizes, to show how the cost grows.
5. A rule that names the missing checks of a partial row, so that they are easier to compare.

[INPUT-001]: openspec/specs/inputs/spec.md#requirement-input-001-one-list-names-every-input
[INPUT-006]: openspec/specs/inputs/spec.md#requirement-input-006-the-benchmark-ships-a-program-that-prepares-the-inputs
[LOAD-001]: openspec/specs/load/spec.md#requirement-load-001-a-load-ends-with-the-object-model-of-the-tool
[LOAD-002]: openspec/specs/load/spec.md#requirement-load-002-the-check-of-a-load-compares-counts
[LOAD-003]: openspec/specs/load/spec.md#requirement-load-003-a-load-of-an-invalid-document-ends-with-the-error
[LOAD-004]: openspec/specs/load/spec.md#requirement-load-004-the-check-of-an-invalid-load-needs-a-rejection
[LOAD-005]: openspec/specs/load/spec.md#requirement-load-005-a-rejection-counts-only-when-the-valid-document-loads
[MEAS-001]: openspec/specs/measurement/spec.md#requirement-meas-001-a-runner-measures-rows
[MEAS-002]: openspec/specs/measurement/spec.md#requirement-meas-002-a-runner-checks-the-outcome-before-it-reports-a-time
[MEAS-003]: openspec/specs/measurement/spec.md#requirement-meas-003-the-timed-region-starts-with-bytes-in-memory
[MEAS-004]: openspec/specs/measurement/spec.md#requirement-meas-004-the-timed-region-includes-deferred-work
[MEAS-005]: openspec/specs/measurement/spec.md#requirement-meas-005-each-in-process-row-runs-in-a-fresh-process
[MEAS-006]: openspec/specs/measurement/spec.md#requirement-meas-006-the-first-call-of-an-in-process-operation-is-reported-separately
[MEAS-011]: openspec/specs/measurement/spec.md#requirement-meas-011-a-runner-uses-a-monotonic-clock
[MEAS-012]: openspec/specs/measurement/spec.md#requirement-meas-012-a-runner-uses-the-defaults-that-a-user-gets
[MEAS-013]: openspec/specs/measurement/spec.md#requirement-meas-013-memory-comes-from-a-process-of-its-own
[MEAS-014]: openspec/specs/measurement/spec.md#requirement-meas-014-the-complete-outcome-is-in-memory-when-the-runner-reads-the-peak
[MEAS-015]: openspec/specs/measurement/spec.md#requirement-meas-015-each-call-does-the-full-work
[MEAS-016]: openspec/specs/measurement/spec.md#requirement-meas-016-no-build-is-tuned-with-the-inputs
[MEAS-017]: openspec/specs/measurement/spec.md#requirement-meas-017-a-runner-uses-the-dependencies-that-a-user-gets
[MEAS-018]: openspec/specs/measurement/spec.md#requirement-meas-018-a-row-names-a-parser-that-depends-on-the-install
[PROF-001]: openspec/specs/profile-resolution/spec.md#requirement-prof-001-a-resolution-starts-with-a-loaded-profile
[PROF-002]: openspec/specs/profile-resolution/spec.md#requirement-prof-002-the-runner-gives-the-catalog-from-memory
[PROF-003]: openspec/specs/profile-resolution/spec.md#requirement-prof-003-the-timestamp-of-the-result-is-fixed-when-the-tool-permits-it
[PROF-004]: openspec/specs/profile-resolution/spec.md#requirement-prof-004-the-check-of-a-resolution-compares-control-identifiers
[PROF-005]: openspec/specs/profile-resolution/spec.md#requirement-prof-005-the-declared-checks-cover-the-catalog-and-the-result
[PROF-007]: openspec/specs/profile-resolution/spec.md#requirement-prof-007-a-resolution-row-gives-the-hash-of-the-profile
[PROF-008]: openspec/specs/profile-resolution/spec.md#requirement-prof-008-a-resolution-row-gives-the-contents-of-its-controls
[PROF-009]: openspec/specs/profile-resolution/spec.md#requirement-prof-009-rows-with-different-contents-do-not-compare
[RSLT-001]: openspec/specs/results/spec.md#requirement-rslt-001-a-result-file-conforms-to-the-result-schema
[RSLT-002]: openspec/specs/results/spec.md#requirement-rslt-002-each-row-states-its-outcome
[RSLT-003]: openspec/specs/results/spec.md#requirement-rslt-003-each-row-declares-what-the-tool-checked
[RSLT-005]: openspec/specs/results/spec.md#requirement-rslt-005-each-row-declares-deferred-work-and-threads
[RSLT-006]: openspec/specs/results/spec.md#requirement-rslt-006-each-row-holds-every-sample
[RSLT-007]: openspec/specs/results/spec.md#requirement-rslt-007-a-row-that-ends-with-an-error-declares-its-error-mode
[RSLT-008]: openspec/specs/results/spec.md#requirement-rslt-008-two-rows-compare-only-when-the-work-and-the-host-are-equal
[RSLT-010]: openspec/specs/results/spec.md#requirement-rslt-010-a-report-has-no-combined-score
[RSLT-011]: openspec/specs/results/spec.md#requirement-rslt-011-a-full-check-covers-each-entry-that-can-fail
[RSLT-012]: openspec/specs/results/spec.md#requirement-rslt-012-a-row-with-an-error-declares-the-checks-that-ran
[RSLT-013]: openspec/specs/results/spec.md#requirement-rslt-013-one-manifest-release-defines-the-constraints
[SRZ-001]: openspec/specs/serialize/spec.md#requirement-srz-001-a-serialization-starts-with-an-object-model-and-ends-with-bytes
[SRZ-002]: openspec/specs/serialize/spec.md#requirement-srz-002-each-call-writes-the-output-from-the-object-model
[SRZ-003]: openspec/specs/serialize/spec.md#requirement-srz-003-the-runner-asks-for-one-form-for-each-format
[SRZ-004]: openspec/specs/serialize/spec.md#requirement-srz-004-the-check-of-a-serialization-needs-output
[SRZ-005]: openspec/specs/serialize/spec.md#requirement-srz-005-a-serialization-row-describes-its-output
[SRZ-006]: openspec/specs/serialize/spec.md#requirement-srz-006-a-serialization-row-reports-no-memory
[SRZ-007]: openspec/specs/serialize/spec.md#requirement-srz-007-the-parser-of-the-description-is-not-part-of-the-tool
[SRZ-008]: openspec/specs/serialize/spec.md#requirement-srz-008-a-serialization-row-declares-what-the-call-checks
[SRZ-009]: openspec/specs/serialize/spec.md#requirement-srz-009-rows-with-different-output-forms-do-not-compare
[VCON-001]: openspec/specs/validate-constraints/spec.md#requirement-vcon-001-a-constraint-validation-starts-with-bytes-and-ends-with-the-answer
[VCON-002]: openspec/specs/validate-constraints/spec.md#requirement-vcon-002-a-constraint-validation-evaluates-constraints
[VCON-003]: openspec/specs/validate-constraints/spec.md#requirement-vcon-003-the-check-of-a-constraint-validation-needs-both-correct-answers
[VCON-004]: openspec/specs/validate-constraints/spec.md#requirement-vcon-004-a-constraint-validation-uses-the-function-that-gives-only-the-answer
[VSCH-001]: openspec/specs/validate-schema/spec.md#requirement-vsch-001-a-schema-validation-starts-with-bytes-and-ends-with-the-answer
[VSCH-002]: openspec/specs/validate-schema/spec.md#requirement-vsch-002-a-schema-validation-evaluates-no-constraints
[VSCH-003]: openspec/specs/validate-schema/spec.md#requirement-vsch-003-the-check-of-a-schema-validation-needs-every-correct-answer
[VSCH-004]: openspec/specs/validate-schema/spec.md#requirement-vsch-004-a-schema-validation-uses-the-function-that-gives-only-the-answer
