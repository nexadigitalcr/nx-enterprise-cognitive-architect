import json
import tempfile
import unittest
from pathlib import Path

from nxeca.decision_engine import decide_capability
from nxeca.generator import generate_company_system
from nxeca.validation import validate_generated_system


REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURES = {
    "hotel": REPO_ROOT / "examples" / "fictional" / "cloud-hotel.json",
    "clinic": REPO_ROOT / "examples" / "fictional" / "community-clinic.json",
    "manufacturer": REPO_ROOT / "examples" / "fictional" / "precision-manufacturer.json",
    "agency": REPO_ROOT / "examples" / "fictional" / "creative-agency.json",
    "nxcrea": REPO_ROOT / "examples" / "pilots" / "nxcrea-sanitized.json",
}


class ControlledPilotTests(unittest.TestCase):
    def test_all_controlled_companies_generate_valid_isolated_systems(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            for name, fixture in FIXTURES.items():
                with self.subTest(name=name):
                    model = json.loads(fixture.read_text(encoding="utf-8"))
                    output = base / f"{name}-system"
                    generate_company_system(
                        model,
                        output,
                        core_root=REPO_ROOT,
                        approved=True,
                        platform="codex",
                    )
                    self.assertEqual(validate_generated_system(output), [])
                    self.assertTrue(output.is_relative_to(base))

    def test_fixture_risk_profiles_produce_different_architectures(self):
        clinic = json.loads(FIXTURES["clinic"].read_text(encoding="utf-8"))
        manufacturer = json.loads(
            FIXTURES["manufacturer"].read_text(encoding="utf-8")
        )
        agency = json.loads(FIXTURES["agency"].read_text(encoding="utf-8"))

        clinic_decision = decide_capability(clinic["capabilities"][0])
        manufacturer_decision = decide_capability(manufacturer["capabilities"][0])
        agency_decision = decide_capability(agency["capabilities"][0])

        self.assertEqual(clinic_decision["primary_component"], "human_only")
        self.assertIn("automation", manufacturer_decision["components"])
        self.assertEqual(agency_decision["primary_component"], "skill")
        self.assertNotIn("specialized_agent", agency_decision["components"])

    def test_sanitized_nxcrea_fixture_contains_no_real_client_documents(self):
        model = json.loads(FIXTURES["nxcrea"].read_text(encoding="utf-8"))

        self.assertEqual(model["company"]["id"], "nxcrea-sanitized-pilot")
        self.assertTrue(all(document.get("fictional", False) for document in model["documents"]))


if __name__ == "__main__":
    unittest.main()
