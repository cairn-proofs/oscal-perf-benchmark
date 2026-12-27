# Design

## Context

The changes are to text and to the result schema. No shared harness exists. The one implementation is
`oscal-bindings` (TypeScript), which has its own runner and a result file of version `0.1.0`. See [proposal.md](proposal.md#why).

## Goals / Non-Goals

**Goals:** each of the five issues has one answer that a tool author can apply.

**Non-Goals:** a shared harness, and a rule that names the missing checks of a partial row by
manifest identifier.

## Decisions

### 1. The constraint manifest is pinned by release, not copied

The NIST Metaschema is ambiguous or contradicts itself in several places, so "each constraint of
NIST" is not one set. The manifest of `oscal-bindings-specs` settles these places. RSLT-013 names
one release of it, as `inputs.json` names one commit of the NIST content. A move to a later release
is a change of the benchmark, and
[CONTRIBUTING.md](../../../../CONTRIBUTING.md#rules-for-a-change) rule 3 applies.

Alternative: a list of departures from NIST in this repository. The same maintainers would write it
from the same ledger, so it is not more neutral, and it is a second list to keep.

`README.md` principle 1 becomes:

> **Neutral.** The benchmark depends on the NIST OSCAL release, the inputs and one release of
> [oscal-bindings-specs](https://github.com/cairn-proofs/oscal-bindings-specs), which cairn-proofs
> publishes, for its constraint manifest and the rules that evaluate it. It needs no particular
> library.

The entry list alone is not sufficient: an entry with `allow-other` true is not reportable, but it
changes which values a closed entry rejects.

### 2. `checks` states the difference in work, not a new error mode

Issue [#18](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/18): a tool that skips the
constraint stage does less work than a tool that runs it. `checks` and RSLT-008 already separate
such rows. Alternative: an error mode `stage`. Each tool draws its stages differently, so the value
would not have one meaning.

### 3. The commit is a separate field

`benchmarkCommit` is required, with the pattern `^[0-9a-f]{40}$`. Issue
[#19](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/19) approves this. Alternative: a
new `benchmarkVersion` for each change of a rule, input or schema. A person can forget that step.

### 4. The full set follows the models of the row

A catalog row does not need the entries of other models. The set also holds each closed
`allowed-values` entry that is not reportable because the JSON Schema enforces it. A tool that does
not use the JSON Schema can accept a wrong value there.

### 5. The version becomes `0.2.0`

[CONTRIBUTING.md](../../../../CONTRIBUTING.md#rules-for-a-change) rule 3 applies, because the change
affects which rows compare.

## Risks / Trade-offs

1. Each commit, also a change of the documentation only, stops the comparison with earlier rows. →
   A group that compares tools runs them at one commit.
2. An author from outside cairn-proofs can disagree with a manifest entry. → They report it, and a
   later release can change the pin.
3. The manifest marks some entries as not reportable because a rule of `oscal-bindings-specs` is
   stricter than NIST. No tool must evaluate them for `full`, unless they are closed lists.
4. RSLT-012 depends on the design of the tool. A single-pass tool that stops at the first error can
   start the constraint checks, and a tool with stages does not. Their rows then do not compare,
   although their work is almost the same. → Accepted: the rows are kept apart, not compared in error.
