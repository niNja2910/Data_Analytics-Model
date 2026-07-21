from pathlib import Path

from src.data.loader import DatasetLoader
from src.features.registry import FeatureRegistry

loader = DatasetLoader("data/raw")

datasets = loader.load_all()

registry = FeatureRegistry()

for dataset_name, workbook in datasets.items():

    if isinstance(workbook, dict):

        for sheet_name, dataframe in workbook.items():

            registry.register_sheet(
                dataset_name,
                sheet_name,
                dataframe
            )

registry.save(
    "config/feature_registry.csv"
)

print("\nFeature Registry Created Successfully!")