# Copyright 2026 Always August, LLC
# SPDX-License-Identifier: Apache-2.0
"""Download the benchmark inputs, check them and make the invalid variants.

Usage: python3 scripts/inputs.py [--dir DIR]

Each file of inputs/inputs.json goes to DIR (default: cache/). A file that is
there with the right SHA-256 is kept. Each run also compares the expected
values, the edits and the faults of the list with the JSON files. The script
fails on the first difference.
"""

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        sys.exit("error: " + message)


def obtain(directory, name, entry, make):
    """Return the bytes of one input, from the directory or from make()."""
    path = directory / name
    if path.is_file():
        data = path.read_bytes()
        if sha256(data) == entry["sha256"]:
            return data
    data = make()
    require(len(data) == entry["bytes"], f"{name}: {len(data)} bytes, expected {entry['bytes']}")
    require(sha256(data) == entry["sha256"], f"{name}: the SHA-256 differs")
    path.write_bytes(data)
    print("wrote", path)
    return data


def download(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def edited(name, data, entry):
    """Return data with the edit or the replacement rule of an invalid input."""
    if "edit" in entry:
        offset = entry["edit"]["offset"]
        old, new = entry["edit"]["from"].encode(), entry["edit"]["to"].encode()
        require(data[offset : offset + len(old)] == old, f"{name}: the old text is not at byte {offset}")
        return data[:offset] + new + data[offset + len(old) :]
    rule = entry["replace"]
    old, new = rule["from"].encode(), rule["to"].encode()
    found = data.count(old)
    require(found == rule["count"], f"{name}: {found} replacements, expected {rule['count']}")
    return data.replace(old, new)


CONTENTS = ("params", "parts", "props", "links")


def count(node, names, skip=()):
    """Count the items of each named array at every depth, outside the skipped members."""
    totals = dict.fromkeys(names, 0)

    def walk(value):
        if isinstance(value, dict):
            for name, member in value.items():
                if name in skip:
                    continue
                if name in totals:
                    totals[name] += len(member)
                walk(member)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(node)
    return totals


def controls(node):
    """Give each control of a catalog, also the controls inside a control."""
    for group in node.get("groups", []):
        yield from controls(group)
    for control in node.get("controls", []):
        yield control
        yield from controls(control)


def contents(catalog, identifiers):
    """Add the contents of the selected controls. An inner control counts only when it is selected."""
    totals = dict.fromkeys(CONTENTS, 0)
    for control in controls(catalog):
        if control["id"] in identifiers:
            for name, number in count(control, CONTENTS, skip=("controls",)).items():
                totals[name] += number
    return totals


def changed(before, after):
    """Give (control identifier, member) for each control member that differs."""
    return [
        (old["id"], name)
        for old, new in zip(controls(before), controls(after))
        for name in old
        if name != "controls" and old[name] != new.get(name)
    ]


def control_ids(profile):
    return {
        identifier
        for item in profile["imports"]
        for selection in item.get("include-controls", [])
        for identifier in selection.get("with-ids", [])
    }


def identifiers_sha256(identifiers):
    """Hash the identifiers, sorted by code point, each with a line feed after it."""
    return sha256("".join(identifier + "\n" for identifier in sorted(identifiers)).encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dir", type=Path, default=ROOT / "cache")
    directory = parser.parse_args().dir
    directory.mkdir(parents=True, exist_ok=True)
    listing = json.loads((ROOT / "inputs" / "inputs.json").read_text(encoding="utf-8"))

    content = {}
    for item in listing["inputs"]:
        for form, entry in item["files"].items():
            name = f"{item['id']}.{form}"
            if "derivedFrom" in item:
                # The edit runs each time, so a wrong rule also fails when the file is there.
                data = edited(name, content[item["derivedFrom"], form], entry)
                make = lambda data=data: data
            else:
                make = lambda entry=entry: download(listing["source"]["baseUrl"] + entry["path"])
            content[item["id"], form] = obtain(directory, name, entry, make)

    catalogs = {}
    for item in listing["inputs"]:
        name, expected = item["id"], item["expected"]
        document = json.loads(content[name, "json"])[item["model"]]
        if item["model"] == "catalog":
            catalogs[name] = document
            if "controlIdsSha256" in expected:
                found = {control["id"] for control in controls(document)}
                require(identifiers_sha256(found) == expected["controlIdsSha256"], f"{name}: the identifiers differ")
        if "counts" in expected:
            require(count(document, expected["counts"]) == expected["counts"], f"{name}: the counts differ")
        if "controls" in expected:
            # Each profile selects by identifier only, so its list is the expected result.
            found = control_ids(document)
            require(len(found) == expected["controls"], f"{name}: the number of controls differs")
            require(identifiers_sha256(found) == expected["controlIdsSha256"], f"{name}: the identifiers differ")
            totals = contents(catalogs["catalog"], found)
            require(totals == expected["controlContents"], f"{name}: the contents of the controls differ")
        if "faults" in expected:
            faults = expected["faults"]
            listed = [(identifier, faults["member"]) for identifier in faults["controlIds"]]
            require(changed(catalogs[item["derivedFrom"]], document) == listed, f"{name}: the faults differ")
            edits = item["files"]["json"].get("replace", {"count": 1})["count"]
            require(len(listed) == edits, f"{name}: {edits} edits, but {len(listed)} faults")
            require(expected["outcome"] == "rejected", f"{name}: the outcome of an invalid input is 'rejected'")
    print(f"{len(content)} inputs are correct in {directory}")


if __name__ == "__main__":
    main()
