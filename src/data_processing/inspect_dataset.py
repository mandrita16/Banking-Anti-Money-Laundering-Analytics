
from pathlib import Path
import pandas as pd


# Locate project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Raw dataset directory
DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Main transaction dataset
DATASET_PATH = DATA_DIR / "HI-Small_Trans.csv"


def inspect_dataset():

    print("=" * 60)
    print("BANKING AML - DATASET INSPECTION")
    print("=" * 60)

    if not DATASET_PATH.exists():

        print("\nDataset not found!")
        print(f"Expected location: {DATASET_PATH}")

        return

    print("\nDataset found successfully.")

    print(
        f"File size: "
        f"{DATASET_PATH.stat().st_size / (1024 ** 2):.2f} MB"
    )

    # Read only a small sample
    df = pd.read_csv(DATASET_PATH, nrows=5)

    print("\nCOLUMN NAMES")
    print("-" * 60)

    for column in df.columns:
        print(column)

    print("\nSAMPLE RECORDS")
    print("-" * 60)

    print(df.to_string(index=False))

    print("\nDATA TYPES")
    print("-" * 60)

    print(df.dtypes)

    print("\nInspection completed.")


if __name__ == "__main__":
    inspect_dataset()
