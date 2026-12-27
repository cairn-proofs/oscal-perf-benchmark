# Copyright 2026 Always August, LLC
# SPDX-License-Identifier: Apache-2.0
"""Tests of scripts/inputs.py with small inputs. They use no network.

Usage: python3 -m unittest discover tests
"""

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "inputs.py"


def entry(data, **members):
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), **members}


class InputsTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in ("scripts", "inputs", "upstream"):
            (self.root / name).mkdir()
        shutil.copy(SCRIPT, self.root / "scripts")

        prop = {"name": "label", "value": "x"}
        inner = {"id": "a-1.1", "class": "inner", "props": [prop]}
        first = {"id": "a-1", "class": "SP", "props": [prop], "parts": [{"props": [prop]}], "controls": [inner]}
        second = {"id": "a-2", "class": "SP", "links": [{"href": "#x"}]}
        catalog = json.dumps({"catalog": {"groups": [{"controls": [first, second]}]}}).encode()
        selection = {"include-controls": [{"with-ids": ["a-1"]}]}
        profile = json.dumps({"profile": {"imports": [selection]}}).encode()
        (self.root / "upstream" / "catalog.json").write_bytes(catalog)
        (self.root / "upstream" / "profile.json").write_bytes(profile)

        offset = catalog.index(b'"SP"') + 1
        one = catalog[:offset] + b"5" + catalog[offset + 1 :]
        many = catalog.replace(b'"SP"', b'"5P"')
        edit = {"offset": offset, "from": "S", "to": "5"}
        rule = {"from": '"SP"', "to": '"5P"', "count": 2}

        def invalid(name, data, identifiers, **change):
            faults = {"member": "class", "controlIds": identifiers}
            return {
                "id": name,
                "model": "catalog",
                "derivedFrom": "catalog",
                "expected": {"outcome": "rejected", "faults": faults},
                "files": {"json": entry(data, **change)},
            }

        self.listing = {
            "source": {"baseUrl": (self.root / "upstream").as_uri() + "/"},
            "inputs": [
                {
                    "id": "catalog",
                    "model": "catalog",
                    "expected": {
                        "counts": {"groups": 1, "controls": 3, "parts": 1, "props": 3, "links": 1},
                        "controlIdsSha256": hashlib.sha256(b"a-1\na-1.1\na-2\n").hexdigest(),
                    },
                    "files": {"json": entry(catalog, path="catalog.json")},
                },
                {
                    "id": "profile",
                    "model": "profile",
                    "expected": {
                        "controls": 1,
                        "controlIdsSha256": hashlib.sha256(b"a-1\n").hexdigest(),
                        # The inner control is not selected, so its prop does not count.
                        "controlContents": {"params": 0, "parts": 1, "props": 2, "links": 0},
                    },
                    "files": {"json": entry(profile, path="profile.json")},
                },
                invalid("one", one, ["a-1"], edit=edit),
                invalid("many", many, ["a-1", "a-2"], replace=rule),
            ],
        }

    def run_script(self):
        (self.root / "inputs" / "inputs.json").write_text(json.dumps(self.listing), encoding="utf-8")
        command = [sys.executable, str(self.root / "scripts" / "inputs.py")]
        return subprocess.run(command, capture_output=True, text=True)

    def item(self, name):
        return next(item for item in self.listing["inputs"] if item["id"] == name)

    def check_failure(self, name, text):
        """The script fails and names the input, also when no file is in the directory."""
        for _ in range(2):
            result = self.run_script()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(name, result.stderr)
            self.assertIn(text, result.stderr)
            shutil.rmtree(self.root / "cache", ignore_errors=True)

    def prepare(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_correct_inputs(self):
        self.prepare()
        self.assertIn("4 inputs are correct", self.run_script().stdout)

    def test_damaged_file_is_replaced(self):
        self.prepare()
        path = self.root / "cache" / "one.json"
        before = path.read_bytes()
        path.write_bytes(before + b"x")
        self.prepare()
        self.assertEqual(path.read_bytes(), before)

    def test_damaged_download(self):  # INPUT-006.01
        path = self.root / "upstream" / "catalog.json"
        path.write_bytes(path.read_bytes().replace(b"a-2", b"a-3"))
        self.check_failure("catalog.json", "the SHA-256 differs")

    def test_wrong_count(self):  # INPUT-006.02
        self.prepare()
        self.item("catalog")["expected"]["counts"]["controls"] = 4
        self.check_failure("catalog", "the counts differ")

    def test_wrong_identifiers_of_a_catalog(self):  # INPUT-006.02
        self.prepare()
        self.item("catalog")["expected"]["controlIdsSha256"] = "0" * 64
        self.check_failure("catalog", "the identifiers differ")

    def test_wrong_contents_of_a_profile(self):  # INPUT-006.02
        self.prepare()
        self.item("profile")["expected"]["controlContents"]["props"] = 3
        self.check_failure("profile", "the contents of the controls differ")

    def test_wrong_number_of_replacements(self):
        self.prepare()
        self.item("many")["files"]["json"]["replace"]["count"] = 1
        self.check_failure("many", "2 replacements, expected 1")

    def test_wrong_control_for_a_fault(self):  # INPUT-006.03
        self.prepare()
        self.item("one")["expected"]["faults"]["controlIds"] = ["a-2"]
        self.check_failure("one", "the faults differ")

    def test_fault_that_the_list_does_not_have(self):  # INPUT-004.03
        self.prepare()
        self.item("many")["expected"]["faults"]["controlIds"].pop()
        self.check_failure("many", "the faults differ")

    def test_count_leaves_out_what_is_outside_the_controls(self):  # PROF-008.03
        spec = importlib.util.spec_from_file_location("inputs_script", SCRIPT)
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        prop = [{"name": "label", "value": "x"}]
        control = {"id": "a-1", "props": prop}
        catalog = {"metadata": {"props": prop}, "groups": [{"props": prop, "controls": [control]}]}
        expected = {"params": 0, "parts": 0, "props": 1, "links": 0}
        self.assertEqual(script.contents(catalog, {"a-1"}), expected)


if __name__ == "__main__":
    unittest.main()
