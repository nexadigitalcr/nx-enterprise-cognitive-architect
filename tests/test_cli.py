import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURE = REPO_ROOT / "examples" / "fictional" / "cloud-hotel.json"


def run_cli(*arguments: str) -> subprocess.CompletedProcess[str]:
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(REPO_ROOT / "src")
    return subprocess.run(
        [sys.executable, "-m", "nxeca", *arguments],
        cwd=REPO_ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )


class CommandLineTests(unittest.TestCase):
    def test_plugin_wrapper_runs_without_package_installation(self):
        wrapper = (
            REPO_ROOT
            / "skills"
            / "nx-enterprise-cognitive-architect"
            / "scripts"
            / "nxeca.py"
        )

        result = subprocess.run(
            [sys.executable, str(wrapper), "--version"],
            cwd=REPO_ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "nxeca 0.1.0")

    def test_repository_verifier_reports_clean_structural_baseline(self):
        verifier = REPO_ROOT / "scripts" / "verify_repository.py"

        result = subprocess.run(
            [sys.executable, str(verifier), "--quick"],
            cwd=REPO_ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["issues"], [])
        self.assertGreaterEqual(payload["skills_validated"], 6)

    def test_inspect_reports_environment_without_modifying_it(self):
        result = run_cli("inspect", "--path", str(REPO_ROOT))

        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["mode"], "read_only")
        self.assertTrue(payload["capabilities"]["filesystem_read"])

    def test_generate_then_validate_external_company_package(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "cloud-hotel-system"
            generated = run_cli(
                "generate",
                "--input",
                str(FIXTURE),
                "--output",
                str(output),
                "--core-root",
                str(REPO_ROOT),
                "--platform",
                "codex",
                "--approved",
            )
            validated = run_cli("validate", "--path", str(output))

            self.assertEqual(generated.returncode, 0, generated.stderr)
            self.assertEqual(validated.returncode, 0, validated.stderr)
            self.assertEqual(json.loads(validated.stdout)["issues"], [])

    def test_generation_without_approval_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_cli(
                "generate",
                "--input",
                str(FIXTURE),
                "--output",
                str(Path(temp) / "system"),
                "--core-root",
                str(REPO_ROOT),
                "--platform",
                "codex",
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("approval", result.stderr.lower())


if __name__ == "__main__":
    unittest.main()
