import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
DRAFTER = ROOT / "skills/cover-letter-draft/scripts/build_letter.py"
AUDITOR = ROOT / "skills/cover-letter-evidence-audit/scripts/audit_letter.py"


def load_script(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


draft_script = load_script("build_letter", DRAFTER)
audit_script = load_script("audit_letter", AUDITOR)


class CoverLetterTests(unittest.TestCase):
    def setUp(self):
        self.brief = json.loads((EXAMPLES / "letter-brief.json").read_text(encoding="utf-8"))
        self.draft = json.loads((EXAMPLES / "draft-claims.json").read_text(encoding="utf-8"))

    def test_letter_cli_matches_example(self):
        actual = subprocess.check_output([sys.executable, "-B", str(DRAFTER), str(EXAMPLES / "letter-brief.json")])
        self.assertEqual(actual, (EXAMPLES / "cover-letter.md").read_bytes())

    def test_audit_cli_matches_example(self):
        actual = subprocess.check_output([
            sys.executable, "-B", str(AUDITOR), str(EXAMPLES / "letter-brief.json"), str(EXAMPLES / "draft-claims.json")
        ])
        self.assertEqual(actual, (EXAMPLES / "evidence-audit.md").read_bytes())

    def test_draft_keeps_evidence_order(self):
        self.brief["evidence"].reverse()
        letter, evidence_map = draft_script.prepare_letter(self.brief).split("\n---\n")
        first, second = [record["sentence"] for record in self.brief["evidence"]]
        self.assertLess(letter.index(first), letter.index(second))
        self.assertLess(evidence_map.index("F2"), evidence_map.index("F1"))

    def test_draft_keeps_source_locators_out_of_letter_body(self):
        letter, evidence_map = draft_script.prepare_letter(self.brief).split("\n---\n")
        for record in self.brief["evidence"]:
            self.assertNotIn(record["source"], letter)
            self.assertIn(record["source"], evidence_map)

    def test_draft_rejects_empty_evidence(self):
        self.brief["evidence"] = []
        with self.assertRaisesRegex(ValueError, "one to three"):
            draft_script.prepare_letter(self.brief)

    def test_draft_rejects_duplicate_evidence_ids(self):
        self.brief["evidence"].append(copy.deepcopy(self.brief["evidence"][0]))
        with self.assertRaisesRegex(ValueError, "repeated evidence ID"):
            draft_script.prepare_letter(self.brief)

    def test_draft_rejects_multiline_citations(self):
        self.brief["evidence"][0]["source"] = "Source one\nSource two"
        with self.assertRaisesRegex(ValueError, "single line"):
            draft_script.prepare_letter(self.brief)

    def test_audit_accepts_exact_approved_claim(self):
        self.draft["claims"] = self.draft["claims"][:1]
        self.assertIn("Review items · 0", audit_script.audit(self.brief, self.draft))

    def test_audit_flags_different_role_and_employer(self):
        self.draft["job"] = {"role": "Data Analyst", "employer": "Harbor Signal"}
        self.draft["claims"] = self.draft["claims"][:1]
        output = audit_script.audit(self.brief, self.draft)
        self.assertIn("Role · Review", output)
        self.assertIn("Employer · Review", output)
        self.assertIn("Review items · 2", output)

    def test_audit_flags_null_evidence_id(self):
        self.draft["claims"] = [{"sentence": "I led the annual audit.", "evidence_id": None}]
        output = audit_script.audit(self.brief, self.draft)
        self.assertIn("No evidence ID supplied.", output)
        self.assertIn("Review items · 1", output)

    def test_audit_rejects_an_empty_claim_inventory(self):
        self.draft["claims"] = []
        with self.assertRaisesRegex(ValueError, "factual sentences"):
            audit_script.audit(self.brief, self.draft)

    def test_cli_rejects_ambiguous_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ambiguous.json"
            path.write_text('{"job": {}, "job": {}}', encoding="utf-8")
            for command in ([DRAFTER, path], [AUDITOR, EXAMPLES / "letter-brief.json", path]):
                with self.subTest(script=command[0].name):
                    result = subprocess.run(
                        [sys.executable, "-B", *map(str, command)], capture_output=True, text=True, check=False
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("duplicate JSON key 'job'", result.stderr)


if __name__ == "__main__":
    unittest.main()
