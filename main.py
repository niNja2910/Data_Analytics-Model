import os
import pandas as pd

from src.data.loader import DatasetLoader
from src.data.cleaner import DataCleaner
from src.models.scoring import MAIScorer

print("=" * 70)
print("SUN PHARMA MARKET ATTRACTIVENESS INDEX")
print("=" * 70)

# -------------------------------------------------
# Load datasets
# -------------------------------------------------

loader = DatasetLoader("data/raw")
datasets = loader.load_all()

cleaned_data = {}

for dataset_name, workbook in datasets.items():

    if isinstance(workbook, dict):

        cleaned_data[dataset_name] = {}

        for sheet_name, dataframe in workbook.items():

            cleaned_data[dataset_name][sheet_name] = DataCleaner.clean(dataframe)

# -------------------------------------------------
# Save cleaned NFHS
# -------------------------------------------------

os.makedirs("data/processed", exist_ok=True)

nfhs = cleaned_data["NFHS5_District_Data"]["Sheet1"]

clean_path = "data/processed/cleaned_nfhs.csv"

nfhs.to_csv(clean_path, index=False)

print("\nCleaned NFHS saved.")

# -------------------------------------------------
# Calculate Scores
# -------------------------------------------------

df = pd.read_csv(clean_path)

scorer = MAIScorer(df)

results = scorer.run()

# -------------------------------------------------
# Sort & Save
# -------------------------------------------------

results = results.sort_values(
    "Overall_MAI",
    ascending=False
)

output = "data/processed/district_scores.csv"

results.to_csv(
    output,
    index=False
)

print("\nResults saved to:")
print(output)

print("\nTop 10 Districts\n")

print(

    results[
    [
        "district_names",
        "state_ut",
        "Chronic_MAI",
        "Acute_MAI",
        "Healthcare_Access",
        "Overall_MAI",
        "Rank"
    ]
    ].head(10)
    
)

print("\nDone!")