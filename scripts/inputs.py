# Copyright 2026 Always August, LLC
# SPDX-License-Identifier: Apache-2.0
"""Download the benchmark inputs, check them and make the invalid variants.

Usage: python3 scripts/inputs.py [--dir DIR]

Each file of inputs/inputs.json goes to DIR (default: cache/). A file that is
there with the right SHA-256 is kept. The script also checks the expected
values of the JSON inputs. It fails on the first difference.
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


def change_byte(data, edit):
    offset = edit["offset"]
    old, new = edit["from"].encode(), edit["to"].encode()
    require(data[offset : offset + len(old)] == old, f"no {edit['from']!r} at byte {offset}")
    return data[:offset] + new + data[offset + len(old) :]


def count(catalog):
    totals = {"groups": 0, "controls": 0, "params": 0, "parts": 0, "resources": 0}

    def walk(node):
        for name in ("groups", "controls", "params", "parts"):
            for child in node.get(name, []):
                totals[name] += 1
                walk(child)

    walk(catalog)
    totals["resources"] = len(catalog.get("back-matter", {}).get("resources", []))
    return totals


def control_ids(profile):
    return {
        identifier
        for item in profile["imports"]
        for selection in item.get("include-controls", [])
        for identifier in selection.get("with-ids", [])
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dir", type=Path, default=ROOT / "cache")
    directory = parser.parse_args().dir
    directory.mkdir(parents=True, exist_ok=True)
    listing = json.loads((ROOT / "inputs" / "inputs.json").read_text(encoding="utf-8"))

    content = {}
    for item in listing["inputs"]:
        for form, entry in item["files"].items():
            if "derivedFrom" in item:
                base = content[item["derivedFrom"], form]
                make = lambda base=base, entry=entry: change_byte(base, entry["edit"])
            else:
                make = lambda entry=entry: download(listing["source"]["baseUrl"] + entry["path"])
            name = f"{item['id']}.{form}"
            content[item["id"], form] = obtain(directory, name, entry, make)

        expected = item["expected"]
        if "counts" in expected:
            catalog = json.loads(content[item["id"], "json"])["catalog"]
            require(count(catalog) == expected["counts"], f"{item['id']}: the counts differ")
        if "controls" in expected:
            # Each profile selects by identifier only, so its list is the expected result.
            found = control_ids(json.loads(content[item["id"], "json"])["profile"])
            text = "".join(identifier + "\n" for identifier in sorted(found))
            require(len(found) == expected["controls"], f"{item['id']}: the number of controls differs")
            require(sha256(text.encode()) == expected["controlIdsSha256"], f"{item['id']}: the identifiers differ")
    print(f"{len(content)} inputs are correct in {directory}")


if __name__ == "__main__":
    main()
