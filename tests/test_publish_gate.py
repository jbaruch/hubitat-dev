"""Tests for .github/publish-gate.sh against throwaway git repositories."""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

GATE = Path(__file__).resolve().parent.parent / ".github" / "publish-gate.sh"


class PublishGateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.repo = root / "repo"
        self.bin = root / "bin"
        self.repo.mkdir()
        self.bin.mkdir()
        # Stub gh: `gh release view <tag>` succeeds only for tags listed in RELEASES.
        gh = self.bin / "gh"
        gh.write_text('#!/usr/bin/env bash\n[[ " ${RELEASES:-} " == *" $3 "* ]]\n')
        gh.chmod(0o755)
        self.git("init", "-q")
        self.write("agent-plugin.yaml", "schemaVersion: 1\nversion: 1.0.0\n")
        self.write("rules/r.md", "# R\n")
        self.write("README.md", "readme\n")
        self.commit("initial")
        self.git("tag", "v1.0.0")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
                       cwd=self.repo, check=True, capture_output=True)

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def gate(self, releases=""):
        env = {**os.environ, "PATH": f"{self.bin}:{os.environ['PATH']}", "RELEASES": releases}
        env.pop("GITHUB_OUTPUT", None)
        return subprocess.run(["bash", str(GATE), str(self.repo)], env=env,
                              capture_output=True, text=True)

    def test_new_version_publishes(self):
        self.write("agent-plugin.yaml", "schemaVersion: 1\nversion: 1.0.1\n")
        self.commit("bump")
        result = self.gate()
        self.assertEqual((result.returncode, result.stdout.strip()), (0, "publish=true"))

    def test_tag_on_this_commit_retries(self):
        result = self.gate()
        self.assertEqual((result.returncode, result.stdout.strip()), (0, "publish=true"))

    def test_docs_only_change_after_a_release_skips(self):
        self.write("README.md", "new readme\n")
        self.commit("docs")
        result = self.gate(releases="v1.0.0")
        self.assertEqual((result.returncode, result.stdout.strip()), (0, "publish=false"))

    def test_package_change_without_bump_fails(self):
        self.write("rules/r.md", "# R changed\n")
        self.commit("rule")
        result = self.gate(releases="v1.0.0")
        self.assertEqual(result.returncode, 1)
        self.assertIn("without a version bump", result.stderr)

    def test_unchanged_package_on_an_orphan_tag_fails(self):
        self.write("README.md", "new readme\n")
        self.commit("docs")
        result = self.gate(releases="")
        self.assertEqual(result.returncode, 1)
        self.assertIn("has no release", result.stderr)


if __name__ == "__main__":
    unittest.main()
