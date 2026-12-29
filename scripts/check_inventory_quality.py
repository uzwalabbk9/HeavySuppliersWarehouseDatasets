from pathlib import Path
import sys

import numpy as np
import pandas as pd

INVENTORY_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "raw" / "inventory_master.csv"
)
REQUIRED_COLUMNS = {
    "product_id",
    "branch_id",
    "warehouse_bin",
    "opening_stock",
    "reorder_level",
    "safety_stock",
    "max_stock",
    "current_stock",
}
KEY_COLUMNS = ("product_id", "branch_id", "warehouse_bin")
STOCK_COLUMNS = (
    "opening_stock",
    "reorder_level",
    "safety_stock",
    "max_stock",
    "current_stock",
)


def validate_inventory(path: Path) -> list[str]:
    inventory = pd.read_csv(path)
    missing_columns = REQUIRED_COLUMNS.difference(inventory.columns)
    if missing_columns:
        return [f"Missing required columns: {', '.join(sorted(missing_columns))}"]

    errors = []
    if inventory.empty:
        errors.append("Inventory file has no data rows.")

    keys = inventory[list(KEY_COLUMNS)].astype("string")
    keys = keys.apply(lambda column: column.str.strip().str.upper())
    missing_keys = keys.isna().any(axis=1) | keys.eq("").fillna(False).any(axis=1)
    if missing_keys.any():
        errors.append(f"{int(missing_keys.sum())} rows have missing location keys.")

    duplicate_keys = keys.duplicated()
    if duplicate_keys.any():
        errors.append(
            f"{int(duplicate_keys.sum())} rows duplicate a product/branch/bin key."
        )

    stock = inventory[list(STOCK_COLUMNS)].apply(pd.to_numeric, errors="coerce")
    finite_stock = np.isfinite(stock.to_numpy(dtype=float)).all(axis=1)
    if (~finite_stock).any():
        errors.append(
            f"{int((~finite_stock).sum())} rows have missing or non-numeric stock values."
        )

    negative_stock = stock.lt(0).any(axis=1)
    if negative_stock.any():
        errors.append(f"{int(negative_stock.sum())} rows have negative stock values.")

    invalid_capacity = stock["max_stock"].le(0)
    if invalid_capacity.any():
        errors.append(
            f"{int(invalid_capacity.sum())} rows have a non-positive max_stock."
        )

    over_capacity = stock["current_stock"].gt(stock["max_stock"])
    if over_capacity.any():
        errors.append(
            f"{int(over_capacity.sum())} rows have current_stock above max_stock."
        )

    return errors


def main() -> int:
    errors = validate_inventory(INVENTORY_PATH)
    if errors:
        print("Inventory data quality check failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Inventory data quality check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
