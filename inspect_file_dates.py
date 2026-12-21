import pandas as pd
from pathlib import Path

folder = Path("dataset")
files = sorted(folder.glob("*.xlsx"))

for file in files:
    data = pd.read_excel(
        file,
        sheet_name="Channel_1-006"
    )

    data["Date_Time"] = pd.to_datetime(
        data["Date_Time"],
        errors="coerce"
    )

    print("\nFile:", file.name)
    print("Rows:", len(data))
    print("First recording:", data["Date_Time"].min())
    print("Last recording:", data["Date_Time"].max())
    print("Cycles:", data["Cycle_Index"].nunique())