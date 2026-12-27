# Copyright 2026 Always August, LLC
# SPDX-License-Identifier: Apache-2.0
"""Tests of the validation and resolution rows in schema/result.schema.json and of the validation inputs.
They use no network.

Usage: python3 -m unittest discover tests
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schema" / "result.schema.json").read_text(encoding="utf-8"))

TYPES = {"object": dict, "array": list, "string": str, "boolean": bool, "integer": int, "number": (int, float)}
NOTES = {"$schema", "title", "description", "definitions", "format", "then", "else"}


def valid(value, schema):
    """Apply the draft-07 keywords that a result row uses. Fail on any other keyword."""
    for key, rule in schema.items():
        if key in NOTES:
            continue
        if key == "$ref":
            ok = valid(value, SCHEMA["definitions"][rule.rsplit("/", 1)[1]])
        elif key == "type":
            ok = isinstance(value, TYPES[rule]) and (rule == "boolean" or not isinstance(value, bool))
        elif key == "const":
            ok = value == rule
        elif key == "enum":
            ok = value in rule
        elif key == "required":
            ok = not isinstance(value, dict) or all(name in value for name in rule)
        elif key == "properties":
            ok = not isinstance(value, dict) or all(valid(value[n], s) for n, s in rule.items() if n in value)
        elif key == "additionalProperties" and rule is False:
            ok = not isinstance(value, dict) or set(value) <= set(schema["properties"])
        elif key == "items":
            ok = not isinstance(value, list) or all(valid(item, rule) for item in value)
        elif key == "minItems":
            ok = not isinstance(value, list) or len(value) >= rule
        elif key == "minLength":
            ok = not isinstance(value, str) or len(value) >= rule
        elif key == "pattern":
            ok = not isinstance(value, str) or re.search(rule, value) is not None
        elif key == "minimum":
            ok = not isinstance(value, (int, float)) or value >= rule
        elif key == "exclusiveMinimum":
            ok = not isinstance(value, (int, float)) or value > rule
        elif key == "allOf":
            ok = all(valid(value, item) for item in rule)
        elif key == "anyOf":
            ok = any(valid(value, item) for item in rule)
        elif key == "oneOf":
            ok = sum(valid(value, item) for item in rule) == 1
        elif key == "not":
            ok = not valid(value, rule)
        elif key == "if":
            ok = valid(value, schema.get("then" if valid(value, rule) else "else", {}))
        else:
            raise AssertionError(f"the test does not know the keyword {key!r}")
        if not ok:
            return False
    return True


OPERATIONS = ("validate-schema", "validate-constraints")
INVALID = {
    "validate-schema": ("catalog-invalid-early", "catalog-invalid-late", "catalog-invalid-many"),
    "validate-constraints": ("catalog-invalid-constraint",),
}
# A controlContents value with four different numbers. The numbers match no input.
CONTENTS = {"params": 1, "parts": 2, "props": 3, "links": 4}


def row(operation, name="catalog", constraints=None, **members):
    """Return an ok row. A row of an invalid input has no errorMode until the caller gives one."""
    if constraints is None:
        constraints = "full" if operation == "validate-constraints" else "none"
    checks = {"duplicateKeys": "full", "structure": "full", "datatypes": "full", "constraints": constraints}
    return {
        "operation": operation,
        "input": name,
        "format": "json",
        "inputSha256": "0" * 64,
        "outcome": "ok",
        "checks": checks,
        "lazy": False,
        "threads": 1,
        "firstCallMs": 1.5,
        "batchSize": 1,
        "samplesMs": [1.5] * 10,
        "medianMs": 1.5,
        "memory": {"beforeBytes": 1, "peakBytes": 2},
        **members,
    }


class ResultSchemaTest(unittest.TestCase):
    def check(self, item, expected=True):
        self.assertEqual(valid(item, SCHEMA["definitions"]["result"]), expected, item)

    def test_schema_row_on_the_valid_catalog(self):  # VSCH-002
        self.check(row("validate-schema"))

    def test_schema_row_declares_no_constraints(self):  # VSCH-002
        for level in ("partial", "full"):
            self.check(row("validate-schema", constraints=level, checksNote="note"), False)

    def test_constraint_row_declares_constraints(self):  # VCON-002, VCON-002.03
        self.check(row("validate-constraints"))
        self.check(row("validate-constraints", constraints="none"), False)

    def test_constraint_row_without_a_schema_check(self):  # VCON-002.02
        item = row("validate-constraints")
        item["checks"].update(structure="none", datatypes="none")
        self.check(item)

    def test_partial_constraints_need_a_note(self):  # VCON-002
        self.check(row("validate-constraints", constraints="partial", checksNote="note"))
        self.check(row("validate-constraints", constraints="partial"), False)

    def test_answer_not_valid_needs_an_error_mode(self):  # RSLT-007.05, RSLT-007.06
        for operation in OPERATIONS:
            for name in INVALID[operation]:
                self.check(row(operation, name), False)
                for mode in ("first", "limit", "all"):
                    self.check(row(operation, name, errorMode=mode))

    def test_ok_row_needs_memory(self):  # MEAS-014
        for operation in OPERATIONS:
            item = row(operation)
            del item["memory"]
            self.check(item, False)

    def test_row_with_no_correct_answer_holds_no_measurement(self):  # VSCH-003.01, VCON-003.02, VCON-001.02
        for operation in OPERATIONS:
            for outcome in ("check-failed", "unsupported"):
                for name in ("catalog",) + INVALID[operation]:
                    item = {"operation": operation, "input": name, "format": "yaml", "outcome": outcome}
                    self.check(item)
                    for member in ("firstCallMs", "samplesMs", "medianMs", "memory"):
                        self.check({**item, member: row(operation)[member]}, False)

    def test_only_the_two_new_operation_names(self):
        self.check({**row("validate-schema"), "operation": "validate"}, False)

    def test_load_row_is_still_valid(self):
        self.check(row("load", constraints="none"))
        self.check(row("load", constraints="full"))

    def resolution(self, **members):
        """Return an ok resolve-profile row. It has no controlContents until the caller gives one."""
        return row("resolve-profile", "profile-low", constraints="none", **members)

    def test_resolution_row_gives_the_contents(self):  # PROF-008, PROF-008.02
        """An ok row is valid with the four numbers, and each number can be 0."""
        self.check(self.resolution(controlContents=CONTENTS))
        self.check(self.resolution(controlContents=dict.fromkeys(CONTENTS, 0)))

    def test_resolution_row_needs_each_number(self):  # PROF-008
        """An ok row is not valid without controlContents or without one of its members."""
        self.check(self.resolution(), False)
        for name in CONTENTS:
            partial = {key: value for key, value in CONTENTS.items() if key != name}
            self.check(self.resolution(controlContents=partial), False)

    def test_contents_hold_only_the_four_counts(self):  # PROF-008
        """controlContents permits no other member, and each number is an integer from 0."""
        self.check(self.resolution(controlContents={**CONTENTS, "controls": 1}), False)
        for name in CONTENTS:
            for number in (-1, 1.5):
                self.check(self.resolution(controlContents={**CONTENTS, name: number}), False)

    def test_contents_are_an_object(self):  # PROF-008
        """controlContents is not valid as a value of another type."""
        for value in (None, 0, "1", [1, 2, 3, 4]):
            self.check(self.resolution(controlContents=value), False)

    def test_resolution_row_with_no_correct_answer_has_no_contents(self):  # PROF-008
        """A check-failed or unsupported row is valid only without controlContents."""
        for outcome in ("check-failed", "unsupported"):
            item = {"operation": "resolve-profile", "input": "profile-low", "format": "json", "outcome": outcome}
            self.check(item)
            self.check({**item, "controlContents": CONTENTS}, False)

    def test_only_a_resolution_row_has_contents(self):  # PROF-008
        """An ok row of another operation is not valid with controlContents."""
        for operation in ("load", *OPERATIONS):
            self.check(row(operation, controlContents=CONTENTS), False)


class VersionTest(unittest.TestCase):
    def test_only_version_0_4_0_conforms(self):
        """The schema rejects a result file of an earlier version, and the input list has the same version."""
        rule = SCHEMA["properties"]["benchmarkVersion"]
        listing = json.loads((ROOT / "inputs" / "inputs.json").read_text(encoding="utf-8"))
        self.assertTrue(valid("0.4.0", rule))
        self.assertFalse(valid("0.3.0", rule))
        self.assertEqual(listing["benchmarkVersion"], "0.4.0")


class ValidationInputsTest(unittest.TestCase):
    def test_inputs_of_each_check_are_listed_in_each_format(self):  # VSCH-003, VCON-003
        listing = json.loads((ROOT / "inputs" / "inputs.json").read_text(encoding="utf-8"))
        items = {item["id"]: item for item in listing["inputs"]}
        for name in {"catalog"}.union(*INVALID.values()):
            self.assertEqual(set(items[name]["files"]), {"json", "xml", "yaml"}, name)
            if name != "catalog":
                self.assertEqual(items[name]["derivedFrom"], "catalog", name)
                self.assertEqual(items[name]["expected"]["outcome"], "rejected", name)


if __name__ == "__main__":
    unittest.main()
