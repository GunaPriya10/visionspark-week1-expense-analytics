import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the original expense dataset
df = pd.read_csv("expenses.csv")

# Display the original dataset
print("ORIGINAL EXPENSE DATA")
print(df)

# Display the number of records
print("\nTotal number of records:", len(df))

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Convert Amount column into numeric format
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

print("\nDATA TYPES AFTER CONVERSION:")
print(df.dtypes)

# Identify duplicate transactions using Transaction_ID
duplicates = df[df.duplicated(subset=["Transaction_ID"], keep="first")]

print("\nDUPLICATE TRANSACTIONS:")
print(duplicates)

print("\nNumber of duplicate transactions:", len(duplicates))

# Remove duplicate transactions
df = df.drop_duplicates(subset=["Transaction_ID"], keep="first")

print("\nDATA AFTER REMOVING DUPLICATES:")
print(df)

# Calculate median of available expense amounts
median_amount = np.nanmedian(df["Amount"].to_numpy())

print("\nMedian expense amount:", median_amount)

# Fill missing amounts using the median
df["Amount"] = df["Amount"].fillna(median_amount)

# Save the cleaned dataset
df.to_csv("clean.csv", index=False)

print("\nCLEANED DATASET:")
print(df)

# Verify the cleaned dataset
print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nFinal number of records:", len(df))

print("\nCleaned dataset saved successfully as clean.csv!")

# Calculate category-wise expense totals
category_totals = df.groupby("Category")["Amount"].sum()

print("\nCATEGORY-WISE EXPENSE TOTALS:")
print(category_totals)

# Save category totals into a CSV file
category_totals.to_csv("category_totals.csv", header=["Total_Amount"])

print("\nCategory totals saved successfully!")

# Create a category-wise expense bar chart
plt.figure(figsize=(8, 5))

plt.bar(
    category_totals.index,
    category_totals.values
)

# Add chart title and labels
plt.title("Category-wise Expense Analysis")
plt.xlabel("Expense Category")
plt.ylabel("Total Expense Amount (₹)")

# Display values above each bar
for i, value in enumerate(category_totals.values):
    plt.text(i, value + 10, f"₹{value}", ha="center")

plt.tight_layout()

# Save the chart
plt.savefig("category_expenses.png")

print("\nBar chart saved successfully!")

# Display the chart
plt.show()
