
# Week 1 - Expense Data Analytics

## 1. Input
The input is expenses.csv, containing 12 fictional expense records across Food, Travel and Stationery categories.

It includes:
- One missing expense amount.
- One accidental duplicate transaction ID.
- Two different transactions with the same amount.

## 2. Expected Outputs
- clean.csv - Cleaned expense dataset.
- category_totals.csv - Category-wise expense totals.
- category_expenses.png - Labelled bar chart.
- Test report - Results of normal and boundary tests.

## 3. Data Cleaning Method
- Read the original CSV using Pandas.
- Identify missing values.
- Convert Amount into numeric format.
- Identify duplicate transactions using Transaction_ID.
- Remove only the accidental duplicate.
- Replace the missing amount with the median of valid amounts after duplicate removal.

## 4. Execution Order
1. Load the original dataset.
2. Inspect the data.
3. Convert amounts to numeric.
4. Remove accidental duplicates.
5. Handle missing amounts.
6. Save the cleaned dataset.
7. Calculate category-wise totals.
8. Generate the bar chart.
9. Perform boundary testing.

## 5. Dependencies
- Python
- Pandas
- NumPy
- Matplotlib

## 6. Limitations
The dataset is fictional and small. Imputed amounts are estimates, not verified accounting values.
