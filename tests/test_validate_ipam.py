import json
import unittest
from pathlib import Path

from scripts.validate_ipam import validate_ipam

IPAM_JSON = Path(__file__).resolve().parents[1] / "network" / "vlan-ipam.json"


class ValidateIpamTests(unittest.TestCase):
    def test_gis_lab_ipam_allocates_40_plus_workstations_without_overlap(self):
        report = validate_ipam(json.loads(IPAM_JSON.read_text(encoding="utf-8")))
        self.assertEqual(report["vlan_count"], 5)
        student_vlan = [v for v in report["vlans"] if v["vlan_id"] == 30][0]
        self.assertGreaterEqual(student_vlan["usable_hosts"], 40)

    def test_overlapping_subnets_fail_validation(self):
        with self.assertRaises(ValueError):
            validate_ipam({
                "vlans": [
                    {"vlan_id": 10, "name": "A", "cidr": "10.0.0.0/24", "gateway": "10.0.0.1", "required_hosts": 5},
                    {"vlan_id": 20, "name": "B", "cidr": "10.0.0.128/25", "gateway": "10.0.0.129", "required_hosts": 5},
                ]
            })


if __name__ == "__main__":
    unittest.main()
