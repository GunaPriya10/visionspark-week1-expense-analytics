
import pandas as pd

# Function to validate expense data
def validate_expenses(data):

    if data.empty:
        return "ERROR: The expense dataset is empty."

    amounts = pd.to_numeric(data["Amount"], errors="coerce")

    if amounts.isna().all():
        return "ERROR: All expense amounts are missing."

    expected_categories = ["Food", "Travel", "Stationery"]

    unexpected = set(data["Category"].dropna()) - set(expected_categories)

    if unexpected:
        return f"WARNING: Unexpected categories found: {unexpected}"

    return "VALID: Expense data is acceptable."


# TEST CASE 1: Empty dataset
empty_data = pd.DataFrame(columns=["Transaction_ID", "Category", "Amount"])

# TEST CASE 2: All amounts missing
missing_data = pd.DataFrame({
    "Transaction_ID": ["TXN101", "TXN102"],
    "Category": ["Food", "Travel"],
    "Amount": [None, None]
})

# TEST CASE 3: Unexpected category
unexpected_data = pd.DataFrame({
    "Transaction_ID": ["TXN103"],
    "Category": ["Entertainment"],
    "Amount": [200]
})

print("BOUNDARY TEST RESULTS")

print("\nTest 1 - Empty Dataset:")
print(validate_expenses(empty_data))

print("\nTest 2 - All Amounts Missing:")
print(validate_expenses(missing_data))

print("\nTest 3 - Unexpected Category:")
print(validate_expenses(unexpected_data))
