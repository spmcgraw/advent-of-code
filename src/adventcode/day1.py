from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[2]

df = pd.read_csv(PROJECT_DIR / "data" / "day1" / "input.txt", header=None, names=["value"])

# ID top 3 recurring values
top_3 = df["value"].value_counts().head(3)

# multiply them together
result = top_3.index.to_series().prod()
print(f"Final result: {result}")