import pandas as pd
from pathlib import Path

print("WELCOME TO STAYSIGNAL!")
print("Customer Retention & Churn Intelligence")
print("----------------------------------------")

# Find the Data folder automatically
project_folder = Path.cwd()
data_folder = project_folder / "Data"

# Search for the CSV file inside Data and its subfolders
csv_files = list(data_folder.rglob("customer_churn.csv"))

if csv_files:
    csv_path = csv_files[0]

    data = pd.read_csv(csv_path)
    print("\nACTUAL COLUMN NAMES:")
    print(data.columns.tolist())

    print("\nDataset Loaded Successfully!")
    print("File location:", csv_path)

    print("\nCustomer Records:")
    print(data.to_string(index=False))

    print("\nTotal Customers:", len(data))
    # Customer Churn Analysis

    total_customers = len(data)

    churned_customers = (
    data["Churn"].astype(str).str.strip().str.lower() == "yes"
     ).sum()

    retained_customers = total_customers - churned_customers

    churn_percentage = (churned_customers / total_customers) * 100

    retention_percentage = (retained_customers / total_customers) * 100

    print("\n----- CUSTOMER CHURN ANALYSIS -----")
    print("Total Customers:", total_customers)
    print("Churned Customers:", churned_customers)
    print("Retained Customers:", retained_customers)
    print("Churn Percentage:", round(churn_percentage, 2), "%")
    print("Retention Percentage:", round(retention_percentage, 2), "%")
    # Churn Analysis by Contract

    data["Churn_Flag"] = (
        data["Churn"].astype(str).str.strip().str.lower() == "yes"
    )

    contract_analysis = data.groupby("Contract").agg(
        Total_Customers=("Churn_Flag", "size"),
        Churned_Customers=("Churn_Flag", "sum")
    )

    contract_analysis["Churn_Percentage"] = (
        contract_analysis["Churned_Customers"]
        / contract_analysis["Total_Customers"] * 100
    ).round(2)

    print("\n----- CHURN BY CONTRACT -----")
    print(contract_analysis)
    # Customer Churn Visualization

    import matplotlib.pyplot as plt

    plt.figure(figsize=(8, 5))

    contract_analysis["Churn_Percentage"].plot(
        kind="bar",
        title="Customer Churn Percentage by Contract"
    )

    plt.xlabel("Contract Type")
    plt.ylabel("Churn Percentage (%)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        project_folder / "Outputs" / "contract_churn.png"
    )

    plt.show()

    print("\nChurn graph saved successfully!")
    # Customer Churn by Age and Tenure

    data["Age"] = pd.to_numeric(data["Age"], errors="coerce")
    data["Tenure"] = pd.to_numeric(data["Tenure"], errors="coerce")

    data["Age_Group"] = pd.cut(
        data["Age"],
        bins=[0, 25, 35, 45, 55, 100],
        labels=["18-25", "26-35", "36-45", "46-55", "56+"]
    )

    data["Tenure_Group"] = pd.cut(
        data["Tenure"],
        bins=[-1, 6, 12, 24, 48, 1000],
        labels=["0-6 months", "7-12 months",
                "13-24 months", "25-48 months", "48+ months"]
    )

    print("\n----- CHURN BY AGE GROUP -----")
    print(data.groupby("Age_Group", observed=True)["Churn_Flag"].mean().mul(100).round(2))

    print("\n----- CHURN BY TENURE GROUP -----")
    print(data.groupby("Tenure_Group", observed=True)["Churn_Flag"].mean().mul(100).round(2))
    # Save Analysis Results

    contract_analysis.to_csv(
    project_folder / "Outputs" / "contract_analysis.csv"
    )

    age_analysis = data.groupby(
    "Age_Group", observed=True
    )["Churn_Flag"].mean().mul(100).round(2)

    tenure_analysis = data.groupby(
    "Tenure_Group", observed=True
    )["Churn_Flag"].mean().mul(100).round(2)

    age_analysis.to_csv(
    project_folder / "Outputs" / "age_analysis.csv"
    )

    tenure_analysis.to_csv(
    project_folder / "Outputs" / "tenure_analysis.csv"
)

    print("\nAnalysis files saved successfully!")
    print("\nStaySignal is running successfully!")

else:
    print("\nERROR: Customer CSV file not found.") 
    print("Please check the Data folder.")
    # ==========================================
# SAVE CUSTOMER CHURN ANALYSIS CSV FILES
# ==========================================

from pathlib import Path

# Find the main StaySignal project folder
project_folder = Path(__file__).resolve().parent.parent
output_folder = project_folder / "outputs"
output_folder.mkdir(exist_ok=True)

# Convert churn flag into 1 and 0
data["Churn_Flag"] = data["Churn_Flag"].astype(int)

# 1. Contract Analysis
contract_analysis = data.groupby("Contract").agg(
    Total_Customers=("CustomerID", "count"),
    Churned_Customers=("Churn_Flag", "sum")
).reset_index()

contract_analysis["Churn_Percentage"] = (
    contract_analysis["Churned_Customers"] /
    contract_analysis["Total_Customers"] * 100
)

contract_analysis.to_csv(
    output_folder / "contract_analysis.csv",
    index=False
)

# 2. Age Analysis
data["Age_Group"] = pd.cut(
    data["Age"],
    bins=[0, 29, 39, 49, float("inf")],
    labels=["18-29", "30-39", "40-49", "50+"]
)

age_analysis = data.groupby(
    "Age_Group", observed=False
).agg(
    Total_Customers=("CustomerID", "count"),
    Churned_Customers=("Churn_Flag", "sum")
).reset_index()

age_analysis["Churn_Percentage"] = (
    age_analysis["Churned_Customers"] /
    age_analysis["Total_Customers"].replace(0, pd.NA) * 100
).fillna(0)

age_analysis.to_csv(
    output_folder / "age_analysis.csv",
    index=False
)

# 3. Tenure Analysis
data["Tenure_Group"] = pd.cut(
    data["Tenure"],
    bins=[-1, 6, 12, 24, float("inf")],
    labels=["0-6 Months", "7-12 Months",
            "13-24 Months", "Above 24 Months"]
)

tenure_analysis = data.groupby(
    "Tenure_Group", observed=False
).agg(
    Total_Customers=("CustomerID", "count"),
    Churned_Customers=("Churn_Flag", "sum")
).reset_index()

tenure_analysis["Churn_Percentage"] = (
    tenure_analysis["Churned_Customers"] /
    tenure_analysis["Total_Customers"].replace(0, pd.NA) * 100
).fillna(0)

tenure_analysis.to_csv(
    output_folder / "tenure_analysis.csv",
    index=False
)

print("\nCSV FILES SAVED SUCCESSFULLY!")
print("contract_analysis.csv")
print("age_analysis.csv")
print("tenure_analysis.csv")