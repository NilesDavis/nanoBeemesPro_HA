#!/usr/bin/env python3
"""Check that all translation files share the same key structure.

en.json is the required, complete fallback for custom integrations; every
other language file must cover exactly the same keys (no missing, no extra).
"""

from __future__ import annotations

import json
import pathlib
import sys

TRANSLATIONS_DIR = (
    pathlib.Path(__file__).resolve().parent.parent
    / "custom_components"
    / "nanobeemespro_reader"
    / "translations"
)


def flatten(obj: dict, prefix: str = "") -> set[str]:
    keys: set[str] = set()
    for key, value in obj.items():
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            keys |= flatten(value, path)
        else:
            keys.add(path)
    return keys


def main() -> int:
    files = sorted(TRANSLATIONS_DIR.glob("*.json"))
    if not files:
        print(f"ERROR: no translation files found in {TRANSLATIONS_DIR}")
        return 1

    parsed = {}
    for path in files:
        try:
            parsed[path.stem] = flatten(json.loads(path.read_text(encoding="utf-8")))
        except json.JSONDecodeError as err:
            print(f"ERROR: {path.name} is not valid JSON: {err}")
            return 1

    if "en" not in parsed:
        print("ERROR: en.json is missing (required fallback language)")
        return 1

    reference = parsed["en"]
    ok = True
    for name, keys in parsed.items():
        for missing in sorted(reference - keys):
            print(f"ERROR: {name}.json is missing key: {missing}")
            ok = False
        for extra in sorted(keys - reference):
            print(f"ERROR: {name}.json has extra key: {extra}")
            ok = False

    if ok:
        print(f"OK: {len(parsed)} translation file(s), {len(reference)} keys each, in sync.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
