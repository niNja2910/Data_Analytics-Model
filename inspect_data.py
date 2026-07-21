from src.data.loader import DatasetLoader

# Load all datasets
loader = DatasetLoader("data/raw")
datasets = loader.load_all()

# We only want these two datasets
datasets_to_check = [
    "NFHS5_District_Data",
    "Census_Population"
]

for dataset_name, workbook in datasets.items():

    if dataset_name not in datasets_to_check:
        continue

    print("\n" + "=" * 80)
    print(f"DATASET: {dataset_name}")
    print("=" * 80)

    if isinstance(workbook, dict):

        for sheet_name, df in workbook.items():

            print(f"\nSheet: {sheet_name}")
            print(f"Shape: {df.shape}")

            print("\nFirst 20 Columns:")
            for i, col in enumerate(df.columns[:20]):
                print(f"{i:2d}: {col}")

            print("\nFirst 5 Rows:")
            print(df.head())

            print("\n" + "-" * 80)