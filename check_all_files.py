import pandas as pd
from pathlib import Path

folder = Path("dataset")

files = sorted(folder.glob("*.xlsx"))

for file in files:
    print("\nFILE:", file.name)

    try:
        excel = pd.ExcelFile(file)

        print("Sheets:", excel.sheet_names)

        for sheet in excel.sheet_names:
            if sheet.startswith("Channel"):
                data = pd.read_excel(
                    file,
                    sheet_name=sheet
                )

                print("Channel sheet:", sheet)
                print("Rows and columns:", data.shape)

                if "Cycle_Index" in data.columns:
                    print(
                        "Cycle range:",
                        data["Cycle_Index"].min(),
                        "to",
                        data["Cycle_Index"].max()
                    )

    except Exception as e:
        print("Error:", e)