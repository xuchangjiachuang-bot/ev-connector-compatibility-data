import unittest
from ev_connector_lookup import filter_connectors, load_chademo_vehicles, load_connectors


class ConnectorDatasetTests(unittest.TestCase):
    def test_connectors_loaded_and_valid(self):
        rows = load_connectors()
        self.assertGreaterEqual(len(rows), 7)
        ids = {r["id"] for r in rows}
        self.assertTrue({"ccs2", "ccs1", "nacs", "chademo", "gbt_dc", "type2", "type1"}.issubset(ids))

    def test_filter_by_region_and_dc(self):
        eu_dc = filter_connectors(region="Europe", current_type="DC")
        eu_ids = {r["id"] for r in eu_dc}
        self.assertIn("ccs2", eu_ids)
        self.assertIn("chademo", eu_ids)

    def test_chademo_vehicles_present(self):
        vehicles = load_chademo_vehicles()
        self.assertGreaterEqual(len(vehicles), 6)
        self.assertTrue(any(v["make"] == "Nissan" and "LEAF" in v["model"] for v in vehicles))


if __name__ == "__main__":
    unittest.main()
