import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from scripts.check_inventory_quality import validate_inventory


VALID_ROW = {
    "product_id": "P001",
    "branch_id": "DEL001",
    "warehouse_bin": "A01",
    "opening_stock": 8,
    "reorder_level": 3,
    "safety_stock": 2,
    "max_stock": 10,
    "current_stock": 7,
}


class InventoryQualityTests(unittest.TestCase):
    def validate_rows(self, rows):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "inventory.csv"
            pd.DataFrame(rows).to_csv(path, index=False)
            return validate_inventory(path)

    def test_valid_inventory_passes(self):
        self.assertEqual(self.validate_rows([VALID_ROW]), [])

    def test_duplicate_location_is_reported(self):
        errors = self.validate_rows([VALID_ROW, VALID_ROW])
        self.assertTrue(
            any("duplicate a product/branch/bin key" in error for error in errors)
        )

    def test_stock_above_capacity_is_reported(self):
        row = {**VALID_ROW, "current_stock": 11}
        errors = self.validate_rows([row])
        self.assertTrue(
            any("current_stock above max_stock" in error for error in errors)
        )


if __name__ == "__main__":
    unittest.main()
