# Design

## Context

This change adds two operations and one input to the benchmark. The benchmark is a set of specs, an
input list, a result schema and one script. It has no shared harness, so each tool author writes a
runner from the specs. See [Why](proposal.md#why) for the reason.

The benchmark already pins the set of constraints: RSLT-013 names one release of the constraint
manifest of `oscal-bindings-specs`, and RSLT-011 defines when an evaluation is `full`. The new
operations use that set, so #7 needs no other named set.

The change uses what the repository has: Markdown specs, JSON Schema draft-07, and Python 3.9 or
later with no packages. It adds no dependency.

## Goals / Non-Goals

**Goals:**

1. A tool that checks only the JSON Schema and a tool that also evaluates constraints each have an
   operation that shows their work.
2. A tool cannot get a time for a validation that it does not do.

**Non-Goals:**

1. A document with many constraint failures.
2. Models other than the catalog.
3. A change to `load` or `load-invalid`. They do not use the new input.

## Decisions

1. **Start with bytes.** Both bindings start from bytes, and all tools then get the same input
   (MEAS-003). A parsed document has a different form in each tool, so its rows would not show
   equal work. The time thus includes the parse.
2. **Two operations.** Most tools can check only the JSON Schema and cannot evaluate Metaschema
   constraints. The benchmark must show this difference. One operation `validate` with declared
   `checks` is the alternative. It puts two kinds of work under one name.
3. **A tool that cannot separate the two has a `validate-constraints` row only.** Its call evaluates
   the constraints, so the row is true. Its `checks` declare the schema check, and RSLT-008 keeps
   the row apart from a row with constraints alone. A `validate-schema` row would hold time for
   constraints, so VSCH-002 excludes it.
4. **Set the option that separates the two, when the tool has one.** The row then holds the work
   that the operation names. MEAS-012 permits an option that the spec of an operation requires.
5. **The new input has one digit changed in one link.** `catalog-invalid-constraint` changes the
   first link of `ac-1` from `#27847491-5ce1-4f6a-a1e4-9e483782f0ef` to
   `#37847491-5ce1-4f6a-a1e4-9e483782f0ef`. No resource has the new UUID. The entry
   `oscal-metadata-link-reference-index-back-matter-resource` of the pinned manifest fails for this
   link. The old resource keeps other links to it. The faults of the other invalid inputs are schema
   faults, so a tool with no constraints also rejects those inputs.
6. **Each row needs every correct answer** (VSCH-003, VCON-003). A tool that always gives the same
   answer then has no time. LOAD-005 gives the same protection with a second row. An answer needs no
   second row, because one function gives both answers. The runner makes the extra calls after the
   first call and before the samples, so MEAS-002 and MEAS-006 both hold.
7. **The declared level follows the operation.** In a row with the outcome `ok`, `constraints` is `none`
   for `validate-schema`, and `partial` or `full` for `validate-constraints`. The result schema enforces this, because
   it can see it in one row. The runner owns the check of the answers, because a result file does
   not hold them.
8. **An invalid answer has an error mode.** A function that stops at the first fault and a function
   that collects all faults do different work, also when both give only an answer. The result schema
   requires `errorMode` in each `ok` row of the two operations whose input is not `catalog`.
9. **Rows report memory.** The process holds no object model before the call, so the peak belongs to
   the operation, as in a `load` row.
10. **The version stays `0.2.0`.** The change moves no result of an existing row. `benchmarkCommit`
    separates rows of different commits.

11. **The yes/no function is the one to time** (VSCH-004, VCON-004). A tool can also have a function
    that collects errors, and the two can have very different times (#7). The runner uses the
    function that gives only the answer, and else the function that the tool gives to validate a
    document. To require the function that collects errors, or to let the runner choose, are the
    alternatives. The first measures more work than the answer needs. The second lets two runners
    publish different rows for one tool.

### New input entry

Add this entry after `catalog-invalid-many` in `inputs/inputs.json`. `scripts/inputs.py` needs no
change: `edited` applies the edit, and `changed` finds `("ac-1", "links")`.

```json
{
  "id": "catalog-invalid-constraint",
  "model": "catalog",
  "derivedFrom": "catalog",
  "expected": {
    "outcome": "rejected",
    "faults": {
      "member": "links",
      "controlIds": ["ac-1"]
    }
  },
  "files": {
    "json": {
      "bytes": 10448237,
      "sha256": "05e95ae9a0a7005c727f467ffda4abc4edf508ce8ecaf4b20f4819e1f6df40a2",
      "edit": { "offset": 16118, "from": "2", "to": "3" }
    },
    "xml": {
      "bytes": 5766532,
      "sha256": "7a84268d28d1c6f131fb150aac5e5540bcd41874a750f49bfeeafa8fab595d26",
      "edit": { "offset": 12747, "from": "2", "to": "3" }
    },
    "yaml": {
      "bytes": 7339945,
      "sha256": "d2575d2728896703941acdb33750661a44f04b775a38bb072a3ec49eabb85d55",
      "edit": { "offset": 11679, "from": "2", "to": "3" }
    }
  }
}
```

### Result schema

Add `validate-schema` and `validate-constraints` to the `operation` values of the definition
`result`. Add these items to its `allOf`:

```json
{
  "if": {
    "properties": {
      "operation": { "enum": ["validate-schema", "validate-constraints"] },
      "input": { "not": { "const": "catalog" } },
      "outcome": { "const": "ok" }
    }
  },
  "then": { "required": ["errorMode"] }
},
{
  "if": { "properties": { "operation": { "const": "validate-schema" }, "outcome": { "const": "ok" } } },
  "then": { "properties": { "checks": { "properties": { "constraints": { "const": "none" } } } } }
},
{
  "if": { "properties": { "operation": { "const": "validate-constraints" }, "outcome": { "const": "ok" } } },
  "then": { "properties": { "checks": { "properties": { "constraints": { "enum": ["partial", "full"] } } } } }
}
```

The existing rules already require `memory` in an `ok` row of each operation but `serialize`, and
`checksNote` for a `partial` value.

### Failures

1. `scripts/inputs.py` stops with exit status 1 when the edit, the size, the SHA-256 or the fault of
   the new entry is wrong. It names the input on standard error. The existing code does this.
2. A wrong answer gives the outcome `check-failed`, and the row holds no time and no memory value.
3. A tool with no applicable function gives the outcome `unsupported`, or its file has no such row.

## Risks / Trade-offs

1. A tool that evaluates only some kinds of constraint can miss the one fault. Its rows then have
   the outcome `check-failed`. → Accepted: without a correct rejection, nothing shows that the tool
   evaluates constraints.
2. Rows of tools that cannot separate the two do not compare with rows of constraints alone. →
   `checks` shows the reason (RSLT-009).
3. The time of the constraints alone is not visible for a tool that must first load the document. →
   Accepted: the operation starts with bytes, so the row shows the full cost for a user.
4. The check of `validate-schema` does not find a call that evaluates constraints (VSCH-002),
   because each input of VSCH-003 gives the same answer with and without them. A runner that does
   not set the option, or a tool that cannot separate the two, can get an `ok` row whose time holds
   constraint work, and the result file does not show it. → Accepted: VSCH-002 states the rule, and
   `catalog-invalid-constraint` is not an input of this check.
