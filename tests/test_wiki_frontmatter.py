import json
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
BUNDLES = (REPO_ROOT / "wiki", REPO_ROOT / ".agent-system/local/wiki")


def unique_object(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"duplicate frontmatter key: {key!r}")
        fields[key] = value
    return fields


def reject_non_json_constant(value):
    raise ValueError(f"{value} is not valid JSON")


def require_string(fields, key):
    value = fields.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string")


def validate_frontmatter(text, filename, *, bundle_index=False):
    opening, _, remainder = text.partition("\n")
    if not bundle_index and filename in {"index.md", "log.md"}:
        if opening == "---":
            raise ValueError(f"{filename} must not have frontmatter")
        return

    if opening != "---":
        raise ValueError("frontmatter must start with an opening --- fence")
    lines = remainder.split("\n")
    try:
        closing = lines.index("---")
    except ValueError:
        raise ValueError("frontmatter is missing its closing --- fence") from None
    try:
        fields = json.loads(
            "\n".join(lines[:closing]),
            object_pairs_hook=unique_object,
            parse_constant=reject_non_json_constant,
        )
    except json.JSONDecodeError as error:
        raise ValueError(f"frontmatter must use JSON syntax: {error}") from None
    if not isinstance(fields, dict):
        raise ValueError("frontmatter must be a JSON object")

    if bundle_index:
        if fields.get("okf_version") != "0.3" or "type" in fields:
            raise ValueError('bundle index must declare "okf_version": "0.3" and no type')
        return

    require_string(fields, "type")
    generated = fields.get("generated")
    if not isinstance(generated, dict):
        raise ValueError("generated must be an object with by and at fields")
    for key in ("by", "at"):
        require_string(generated, key)
    if "stale_after" in fields:
        require_string(fields, "stale_after")


class WikiFrontmatterTests(unittest.TestCase):
    def test_all_wiki_documents_follow_frontmatter_contract(self):
        for bundle in BUNDLES:
            index = bundle / "index.md"
            self.assertTrue(index.is_file(), f"missing bundle index: {index}")
            for path in sorted(bundle.rglob("*.md")):
                with self.subTest(path=path.relative_to(REPO_ROOT)):
                    try:
                        validate_frontmatter(
                            path.read_text(encoding="utf-8"),
                            path.name,
                            bundle_index=path == index,
                        )
                    except ValueError as error:
                        self.fail(str(error))

    def test_rejects_malformed_or_drifting_frontmatter(self):
        cases = (
            ("concept.md", "---\ntype: Playbook\n---", False, "must use JSON syntax"),
            ("concept.md", '---\n{"type": "Playbook"}', False, "closing"),
            ("concept.md", "---\n[]\n---", False, "JSON object"),
            ("concept.md", '---\n{"type": true}\n---', False, "type must"),
            (
                "concept.md",
                '---\n{"type":"Playbook","generated":{"by":"a","by":"b","at":"c"}}\n---',
                False,
                "duplicate frontmatter key",
            ),
            ("concept.md", '---\n{"type": "Playbook", "x-score": NaN}\n---', False, "not valid JSON"),
            ("index.md", '---\n{"okf_version":0.3}\n---', True, "bundle index"),
            ("log.md", "---\n{}\n---", False, "must not have frontmatter"),
        )
        for filename, text, bundle_index, message in cases:
            with self.subTest(filename=filename, message=message):
                with self.assertRaisesRegex(ValueError, message):
                    validate_frontmatter(text, filename, bundle_index=bundle_index)
