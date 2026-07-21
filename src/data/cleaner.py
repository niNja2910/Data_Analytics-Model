"""
cleaner.py
---------------------------------------------------------
Data Cleaning Module

Responsibilities:
- Standardize column names
- Remove unwanted symbols
- Convert numeric values
- Handle missing values

Author: Lional Raja
Project: Sun Pharma Market Attractiveness Index
"""

import pandas as pd


class DataCleaner:
    """
    Cleans datasets before feature engineering.
    """

    @staticmethod
    def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardizes column names.

        Parameters
        ----------
        df : pd.DataFrame

        Returns
        -------
        pd.DataFrame
        """

        # Convert every column name to string
        df.columns = [str(col) for col in df.columns]

        # Standardize names
        df.columns = (
            pd.Index(df.columns)
            .str.strip()
            .str.lower()
            .str.replace(" ", "_", regex=False)
            .str.replace("(", "", regex=False)
            .str.replace(")", "", regex=False)
            .str.replace("%", "percent", regex=False)
            .str.replace("/", "_", regex=False)
            .str.replace("-", "_", regex=False)
            .str.replace(".", "", regex=False)
        )

        return df

    @staticmethod
    def clean_values(df: pd.DataFrame) -> pd.DataFrame:
        """
        Cleans cell values.

        Replaces:
        *, NA, N/A, -, blank

        Converts numeric columns automatically.
        """

        # Replace unwanted values
        df.replace(
            {
                "*": None,
                "NA": None,
                "N/A": None,
                "-": None,
                "": None
            },
            inplace=True
        )

        # Try converting every column to numeric
        for col in df.columns:

            try:
                df[col] = pd.to_numeric(df[col])

            except (ValueError, TypeError):
                # Leave text columns unchanged
                pass

        return df

    @staticmethod
    def remove_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
        """
        Removes rows that are completely empty.
        """

        df = df.dropna(how="all")

        return df

    @staticmethod
    def remove_duplicate_rows(df: pd.DataFrame) -> pd.DataFrame:
        """
        Removes duplicate rows.
        """

        df = df.drop_duplicates()

        return df

    @staticmethod
    def clean(df: pd.DataFrame) -> pd.DataFrame:
        """
        Complete cleaning pipeline.
        """

        df = DataCleaner.clean_columns(df)

        df = DataCleaner.clean_values(df)

        df = DataCleaner.remove_empty_rows(df)

        df = DataCleaner.remove_duplicate_rows(df)

        return df