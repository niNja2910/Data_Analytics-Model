"""
=========================================================
SUN PHARMA
Market Attractiveness Index (MAI)

Calculates

1. Chronic Therapy MAI
2. Acute Therapy MAI
3. Overall MAI

=========================================================
"""

import pandas as pd


class MAIScorer:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    # --------------------------------------------------
    # Min-Max Normalization
    # --------------------------------------------------

    def minmax(self, series):

        minimum = series.min()

        maximum = series.max()

        if maximum == minimum:
            return series * 0

        return (series - minimum) / (maximum - minimum)

    # --------------------------------------------------
    # Chronic Therapy Score
    # --------------------------------------------------

    def chronic_score(self):

        chronic = {

            16:5,      # Insurance

            83:10,     # Obesity

            92:15,     # Female Diabetes

            95:15,     # Male Diabetes

            98:15,     # Female Hypertension

            101:15,    # Male Hypertension

            105:5,     # Female Tobacco

            106:5,     # Male Tobacco

            107:5,     # Female Alcohol

            108:10     # Male Alcohol

        }

        score = 0

        total = sum(chronic.values())

        for column, weight in chronic.items():

            values = pd.to_numeric(

                self.df.iloc[:, column],

                errors="coerce"

            ).fillna(0)

            score += self.minmax(values) * weight

        self.df["Chronic_MAI"] = (score / total) * 100

    # --------------------------------------------------
    # Acute Therapy Score
    # --------------------------------------------------

    def acute_score(self):

        acute = {

            46:20,     # Institutional Births

            53:20,     # Vaccination

            65:20,     # Diarrhoea

            66:10,     # ORS

            69:20,     # ARI

            70:10      # ARI Treatment

        }

        score = 0

        total = sum(acute.values())

        for column, weight in acute.items():

            values = pd.to_numeric(

                self.df.iloc[:, column],

                errors="coerce"

            ).fillna(0)

            score += self.minmax(values) * weight

        self.df["Acute_MAI"] = (score / total) * 100
        # --------------------------------------------------
    # Healthcare Access Score
    # --------------------------------------------------

    def healthcare_score(self):

        access = {

            11:20,     # Electricity
            12:20,     # Drinking Water
            13:20,     # Sanitation
            14:15,     # Clean Fuel
            16:10,     # Health Insurance
            18:15      # Women's Literacy

        }

        score = 0

        total = sum(access.values())

        for column, weight in access.items():

            values = pd.to_numeric(
                self.df.iloc[:, column],
                errors="coerce"
            ).fillna(0)

            score += self.minmax(values) * weight

        self.df["Healthcare_Access"] = (score / total) * 100

    # --------------------------------------------------
    # Overall Market Attractiveness Index
    # --------------------------------------------------

    def overall_score(self):

        self.df["Overall_MAI"] = (

            self.df["Chronic_MAI"] * 0.50 +

            self.df["Acute_MAI"] * 0.30 +

            self.df["Healthcare_Access"] * 0.20

        )

        self.df["Rank"] = (

            self.df["Overall_MAI"]

            .rank(
                ascending=False,
                method="dense"
            )

            .astype(int)

        )

    # --------------------------------------------------
    # Execute Complete Pipeline
    # --------------------------------------------------

    def run(self):

        print("Calculating Chronic Therapy MAI...")
        self.chronic_score()

        print("Calculating Acute Therapy MAI...")
        self.acute_score()

        print("Calculating Healthcare Access...")
        self.healthcare_score()

        print("Calculating Overall MAI...")
        self.overall_score()

        return self.df