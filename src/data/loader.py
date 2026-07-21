"""
loader.py
-----------------------------------
Loads all datasets from the raw data folder.

Author: Lional Raja
Project: Sun Pharma District Market Attractiveness Index
"""

from pathlib import Path
import logging
import pandas as pd

# ==========================================================
# Logging Configuration
# ==========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ==========================================================
# Supported File Types
# ==========================================================

SUPPORTED_EXTENSIONS = [
    ".xlsx",
    ".xls",
    ".csv"
]


# ==========================================================
# Dataset Loader
# ==========================================================

class DatasetLoader:
    """
    Loads all datasets from the raw data directory.
    """

    def __init__(self, raw_data_path: str):

        self.raw_data_path = Path(raw_data_path)

        if not self.raw_data_path.exists():
            raise FileNotFoundError(
                f"{self.raw_data_path} does not exist."
            )

    # ------------------------------------------------------

    def discover_files(self):
        """
        Finds all supported files inside data/raw
        """

        files = []

        for file in self.raw_data_path.iterdir():

            if file.suffix.lower() in SUPPORTED_EXTENSIONS:
                files.append(file)

        logger.info(f"{len(files)} dataset(s) discovered.")

        return files

    # ------------------------------------------------------

    def load_excel(self, file_path: Path):
        """
        Loads every sheet of an Excel workbook.
        """

        logger.info(f"Loading {file_path.name}")

        workbook = pd.read_excel(
            file_path,
            sheet_name=None
        )

        return workbook

    # ------------------------------------------------------

    def load_csv(self, file_path: Path):

        logger.info(f"Loading {file_path.name}")

        return pd.read_csv(file_path)

    # ------------------------------------------------------

    def load_all(self):
        """
        Loads every dataset into a dictionary.
        """

        datasets = {}

        files = self.discover_files()

        for file in files:

            try:

                if file.suffix in [".xlsx", ".xls"]:

                    datasets[file.stem] = self.load_excel(file)

                elif file.suffix == ".csv":

                    datasets[file.stem] = self.load_csv(file)

            except Exception as e:

                logger.error(
                    f"Could not load {file.name}"
                )

                logger.error(e)

        logger.info("Finished loading datasets.")

        return datasets


# ==========================================================
# Dataset Summary
# ==========================================================

def summarize_datasets(datasets):
    """
    Prints summary of every loaded dataset.
    """

    print("\n")
    print("=" * 70)
    print("DATASET SUMMARY")
    print("=" * 70)

    for dataset_name, workbook in datasets.items():

        print(f"\nDataset : {dataset_name}")

        if isinstance(workbook, dict):

            for sheet_name, df in workbook.items():

                print(
                    f"  Sheet : {sheet_name}"
                )

                print(
                    f"     Rows    : {df.shape[0]}"
                )

                print(
                    f"     Columns : {df.shape[1]}"
                )

        else:

            print(
                f"Rows : {workbook.shape[0]}"
            )

            print(
                f"Columns : {workbook.shape[1]}"
            )


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    loader = DatasetLoader("data/raw")

    datasets = loader.load_all()

    summarize_datasets(datasets)
