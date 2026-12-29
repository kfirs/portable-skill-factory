import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/project-bootstrap/scripts/inspect_project.py"


def make_skill(root, client_path, package, name=None):
    dest = root / client_path / package
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "SKILL.md").write_text(f"---\nname: {name or package}\ndescription: synthetic test only\n---\nPreserve.\n")


def snapshot(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and not p.is_symlink()}


class BootstrapInventory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo = self.root / "project"
        self.home = self.root / "home"
        self.repo.mkdir()
        self.home.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def run_plan(self, intents=("orientation",), clients=("codex",), home=True):
        args = [sys.executable, str(SCRIPT), "--repo", str(self.repo)]
        for value in intents:
            args += ["--intent", value]
        for value in clients:
            args += ["--client", value]
        if home:
            args += ["--home", str(self.home)]
        return json.loads(subprocess.check_output(args, text=True))

    def test_fresh_minimal_no_unneeded_skill(self):
        before = snapshot(self.root)
        result = self.run_plan()
        self.assertEqual(result["selected_shared_candidates"], ["okf-capabilities"])
        self.assertEqual(result["writes"], [])
        self.assertEqual(result, self.run_plan())
        self.assertEqual(before, snapshot(self.root))
        self.assertNotIn("repo-index-factory", result["selected_shared_candidates"])

    def test_partial_preserved_and_no_factory_duplicate(self):
        (self.repo / "AGENTS.md").write_text("User-owned instruction\n")
        (self.repo / ".repo-index.toml").write_text("Existing index config")
        (self.repo / "agents-output/capabilities").mkdir(parents=True)
        (self.repo / "agents-output/capabilities/index.md").write_text("Existing wiki")
        make_skill(self.repo, ".agents/skills", "okf-capabilities")
        before = snapshot(self.root)
        result = self.run_plan(("orientation","index","risk"))
        self.assertEqual(result["index"], "reuse-or-review-partial")
        self.assertEqual(result["selected_shared_candidates"], ["okf-capabilities"])
        self.assertIn("reuse", result["clients"]["codex"]["decisions"]["okf-capabilities"])
        self.assertIn("risk", result["project_templates"])
        self.assertEqual(before, snapshot(self.root))

    def test_multi_client_global_vs_project(self):
        make_skill(self.home, ".agents/skills", "okf-capabilities")
        make_skill(self.repo, ".cursor/skills", "okf-capabilities")
        make_skill(self.repo, ".claude/skills", "performance-journey-validation")
        result = self.run_plan(("orientation","performance"),("codex","cursor","claude"))
        self.assertIn("reuse", result["clients"]["codex"]["decisions"]["okf-capabilities"])
        self.assertIn("reuse", result["clients"]["cursor"]["decisions"]["okf-capabilities"])
        self.assertIn("reuse", result["clients"]["claude"]["decisions"]["performance-journey-validation"])
        self.assertIn("missing",result["clients"]["claude"]["decisions"]["okf-capabilities"])
        self.assertEqual(result["discovery"],"static paths only; invoke actual client to verify")

    def test_cloud_scope_unverified(self):
        result = self.run_plan(home=False)
        self.assertIn("unverified",result["clients"]["codex"]["decisions"]["okf-capabilities"])
        self.assertEqual(result["clients"]["codex"]["user_scope"],"unverified")

    def test_duplicate_frontmatter_name_never_overwrite(self):
        make_skill(self.home, ".agents/skills", "okf-capabilities")
        make_skill(self.repo, ".agents/skills", "project-knowledge","okf-capabilities")
        before = snapshot(self.root)
        result = self.run_plan()
        self.assertIn("duplicate",result["clients"]["codex"]["decisions"]["okf-capabilities"])
        self.assertEqual(before,snapshot(self.root))

    def test_destination_collision(self):
        make_skill(self.repo, ".agents/skills", "okf-capabilities", "specialized-other")
        self.assertIn("conflict",self.run_plan()["clients"]["codex"]["decisions"]["okf-capabilities"])

    def test_symlink_no_outside_read(self):
        outside=self.root/"outside"
        make_skill(outside, ".", "okf-capabilities")
        (self.repo/".agents").mkdir()
        try:(self.repo/".agents/skills").symlink_to(outside, target_is_directory=True)
        except (OSError,NotImplementedError):self.skipTest("symlink unsupported")
        result=self.run_plan()
        self.assertEqual(result["clients"]["codex"]["project_scope"],"symlink-uninspected")
        self.assertEqual(result["clients"]["codex"]["skills"],[])
        self.assertIn("unverified",result["clients"]["codex"]["decisions"]["okf-capabilities"])

    def test_malformed_and_duplicate_name_metadata_unverified(self):
        make_skill(self.repo, ".agents/skills", "unrelated-folder", "okf-capabilities")
        skill = self.repo / ".agents/skills/unrelated-folder/SKILL.md"
        for header in (
            "name: okf-capabilities\nname: invalid extra value",
            "name: okf-capabilities\n' name': other\nname: other",
            "name: okf-capabilities\n'name': other",
            "name: okf-capabilities\nname:",
            "name: okf-capabilities\nname = other",
            "name: 'okf-capabilities",
            "name: okf-capabilities\n<<: *alias",
        ):
            with self.subTest(header=header):
                skill.write_text("---\n"+header+"\n---\n")
                before = snapshot(self.root)
                result = self.run_plan()["clients"]["codex"]
                self.assertEqual(result["skills"][0]["state"], "invalid-or-uninspected")
                self.assertNotIn("name", result["skills"][0])
                self.assertIn("unverified", result["decisions"]["okf-capabilities"])
                self.assertEqual(before, snapshot(self.root))

    def test_simple_quoted_name_and_indented_description(self):
        make_skill(self.repo, ".agents/skills", "unrelated-folder", "okf-capabilities")
        skill = self.repo / ".agents/skills/unrelated-folder/SKILL.md"
        skill.write_text("---\n'name': \"okf-capabilities\"\ndescription: >-\n  name: descriptive text not field\n---\n")
        result=self.run_plan()["clients"]["codex"]
        self.assertIn("reuse", result["decisions"]["okf-capabilities"])
        self.assertEqual(result["skills"][0]["name"], "okf-capabilities")

    def test_only_requested_performance_and_index(self):
        result=self.run_plan(("performance","index"))
        self.assertEqual(result["selected_shared_candidates"],["performance-journey-validation","repo-index-factory"])
        self.assertFalse(result["project_templates"])


if __name__ == "__main__":
    unittest.main()
