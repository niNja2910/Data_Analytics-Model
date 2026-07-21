"""
registry.py
-----------------------------------------
Creates a registry of all available features
from the uploaded datasets.

Author: Lional Raja
"""

from pathlib import Path
import pandas as pd


class FeatureRegistry:

    def __init__(self):

        self.registry = pd.DataFrame(
            columns=[
                "dataset",
                "sheet",
                "original_name",
                "standard_name",
                "pillar",
                "selected",
                "datatype"
            ]
        )

    def register_sheet(
        self,
        dataset_name,
        sheet_name,
        dataframe
    ):

        for column in dataframe.columns:

            dtype = str(dataframe[column].dtype)

            self.registry.loc[len(self.registry)] = [

                dataset_name,

                sheet_name,

                column,

                "",

                "",

                False,

                dtype

            ]

    def save(self, output_path):

        self.registry.to_csv(
            output_path,
            index=False
        )