# Design

## Context

See [Why](proposal.md#why). This repository holds specs, a result schema, an input list and a Python
script that prepares the inputs. It has no runner, so the change is to text, to the schema and to
the tests of the schema. The `serialize` operation already describes its output and limits which
rows compare (SRZ-004, SRZ-005 and SRZ-009). This change uses the same pattern for
`resolve-profile`.

The technology stays the same: JSON Schema draft-07, and Python 3.9 or later with only its standard
library.

## Goals / Non-Goals

**Goals:**

1. A tool with the correct controls gets a time, and a reader sees what the controls hold.
2. The schema rejects a `resolve-profile` row that leaves out the numbers.

**Non-Goals:**

1. A change to the check of `load`, `validate-schema` or `validate-constraints`.
2. A rule about which links a resolved catalog holds.

## Decisions

### 1. PROF-006 is retired, and two new requirements replace it

The heading and the scenario PROF-006.01 of PROF-006 state the opposite of the new rule. The rules
of the project do not permit a change that renames or removes a scenario of a requirement that
stays. Thus PROF-006 is removed. PROF-008 and PROF-009 take the next free numbers of
`openspec/spec-ids.yaml`. PROF-004 does not change, because it already states the complete check.

The alternative is a modified PROF-006 with a new heading. Its identifier would then have two
opposite meanings in different versions.

### 2. The field is `controlContents`

`inputs/inputs.json` already uses this name, with the same four members and the same way to count. A
reader can compare the two objects directly. The alternative, `outputCounts`, has seven required
members and counts the whole document, so one name would have two meanings.

### 3. The schema requires the field in one case and forbids it in all others

In `schema/result.schema.json`, add this property to `definitions.result.properties`, after
`memory`:

```json
"controlContents": {
  "description": "The numbers of items inside the controls of the resolved catalog of a resolve-profile row.",
  "type": "object",
  "additionalProperties": false,
  "required": ["params", "parts", "props", "links"],
  "properties": {
    "params": { "$ref": "#/definitions/count" },
    "parts": { "$ref": "#/definitions/count" },
    "props": { "$ref": "#/definitions/count" },
    "links": { "$ref": "#/definitions/count" }
  }
}
```

Add this item to `definitions.result.allOf`, before the item with the `if` on `load-invalid`:

```json
{
  "if": { "properties": { "operation": { "const": "resolve-profile" }, "outcome": { "const": "ok" } } },
  "then": { "required": ["controlContents"] },
  "else": { "not": { "required": ["controlContents"] } }
}
```

The definition `count` permits each integer from 0. The value 0 is correct for controls with no
content (PROF-008.02). A `check-failed` or `unsupported` row has no `controlContents`, as a
`serialize` row with these outcomes has no output fields.

### 4. PROF-009 stays in `profile-resolution`

The project rule in `openspec/config.yaml` puts a requirement in the capability of an operation when
the requirement would not apply without that operation. SRZ-009 does the same for `serialize`.
RSLT-008 and RSLT-009 do not change. RSLT-009 already makes a report show each difference between
rows that do not compare.

### 5. The input list keeps its numbers

`controlContents` in `inputs/inputs.json` stays, and `scripts/inputs.py` still compares it with the
JSON catalog (INPUT-006). No check of an operation uses it. It lets a reader see how a tool departs
from the content of the input `catalog`, as `controlIdsSha256` of the input `catalog` does for a
`serialize` row.

### 6. The version becomes `0.3.0`

The change can move a result, so rule 3 of `CONTRIBUTING.md` applies. The last change that made
result files invalid went from `0.1.0` to `0.2.0`, so this one also raises the middle number. The
version is in five places: the title and the `const` of the schema, `inputs/inputs.json`, the title
of `BENCHMARK.md` and the status of `README.md`.

## Failures and who detects them

| Failure | Who detects it | Result |
|---|---|---|
| The number or the hash of the controls is wrong | The runner, before the samples (PROF-004, MEAS-002) | `check-failed`, no times and no `controlContents` |
| A number of items differs from the input list | Nobody rejects it | `ok`, with the numbers that the runner counted |
| An `ok` row has no `controlContents`, or a member is missing, negative or not an integer | The schema | The result file does not conform |
| `controlContents` is in a row of another operation or outcome | The schema | The result file does not conform |
| Two rows with different numbers are compared | The author of the report (PROF-009) | The report does not conform |

The schema sees one row at a time, so it cannot enforce PROF-009. No part of this repository writes
a log for these cases.

## Tests

The unit tests in `tests/test_result_schema.py` cover the rules of decision 3. They use the small
validator of that file, which already supports each keyword of the new parts. This repository cannot
test how a runner counts, because it has no runner.

## Risks / Trade-offs

1. A tool that drops much content still gets a time. → The row gives the numbers, and PROF-009 stops
   a comparison with a row that holds more. A reader who quotes only the time can still leave the
   numbers out.
2. Two resolved catalogs with equal numbers can hold different content. → Accepted. The numbers show
   a difference in the quantity of the content, not in its values. The removed check had the same
   limit.
