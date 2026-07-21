from src.data.loader import DatasetLoader

loader = DatasetLoader("data/raw")
datasets = loader.load_all()

nfhs = datasets["NFHS5_District_Data"]["Sheet1"]

for i, col in enumerate(nfhs.columns):
    print(f"{i:3d}: {col}")