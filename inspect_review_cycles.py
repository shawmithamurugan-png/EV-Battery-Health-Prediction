import pandas as pd

data = pd.read_csv(
    "dataset/full_cycle_validation.csv"
)

review = data[
    data["Status"] == "Needs review"
].copy()

review["Missing_CC"] = review["CC_Rows"] == 0
review["Missing_CV"] = review["CV_Rows"] == 0
review["Missing_CV_End"] = review["CV_End_Rows"] == 0

print("TOTAL RECORDS NEEDING REVIEW:", len(review))

print("\nREVIEW DETAILS:")

print(
    review[[
        "Record_ID",
        "Source_File",
        "Local_Cycle",
        "CC_Rows",
        "CV_Rows",
        "CV_End_Rows",
        "Discharge_Rows",
        "Missing_CC",
        "Missing_CV",
        "Missing_CV_End"
    ]].to_string(index=False)
)

print("\nMISSING STAGE SUMMARY:")

print("Missing CC:", review["Missing_CC"].sum())
print("Missing CV:", review["Missing_CV"].sum())
print("Missing CV termination:", review["Missing_CV_End"].sum())