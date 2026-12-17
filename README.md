# Expense Data Cleaning and Exploratory Analysis

## 1. Project Overview

This project focuses on cleaning and analysing a fictional college club expense dataset using Python.

The main objective is to identify duplicate transactions, handle missing expense amounts, calculate category-wise totals and visualize the results using a bar chart.

## 2. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

## 3. Dataset Description

The original dataset (`expenses.csv`) contains 12 fictional expense records across three categories:

- Food
- Travel
- Stationery

The dataset includes:
- One missing expense amount.
- One accidental duplicate transaction.
- Two different transactions with the same expense amount.

## 4. Data Cleaning Process

The following operations were performed:

1. Loaded the original CSV using Pandas.
2. Inspected the dataset and identified missing values.
3. Converted the Amount column into numeric format.
4. Identified duplicate transactions using Transaction_ID.
5. Removed the accidental duplicate while preserving valid transactions.
6. Replaced the missing amount with the median of the available amounts after duplicate removal.
7. Saved the cleaned dataset as `clean.csv`.

The median was selected because it is less sensitive to unusually high or low values.

Imputed amounts are estimates and should not be considered verified accounting values.

## 5. Analysis and Visualization

Category-wise expense totals were calculated using Pandas groupby.

The results are:

| Category | Total Amount |
|---|---:|
| Food | 670 |
| Travel | 770 |
| Stationery | 450 |

A labelled bar chart was generated using Matplotlib and saved as `category_expenses.png`.

## 6. Project Files

- `expenses.csv` - Original expense dataset.
- `clean.csv` - Cleaned expense dataset.
- `expense_analysis.py` - Main Python source code.
- `boundary_tests.py` - Boundary testing code.
- `category_totals.csv` - Category-wise expense totals.
- `category_expenses.png` - Generated bar chart.
- `TEST_REPORT.md` - Boundary testing results.
- `PLAN.md` - Implementation plan.
- `README.md` - Project documentation.
- `requirements.txt` - List of required Python libraries.

## 7. Installation and Execution

### Prerequisites

- Python 3 installed.
- VS Code installed.

### Install Required Libraries

Open the VS Code terminal and execute:

`python -m pip install pandas numpy matplotlib`

### Run the Main Program

Execute:

`python expense_analysis.py`

### Run Boundary Tests

Execute:

`python boundary_tests.py`

### Generated Outputs

After successful execution, the following files will be available in the project folder:

- clean.csv
- category_totals.csv
- category_expenses.png

## 8. Testing

Three boundary cases were tested:

1. Empty dataset - Correctly displayed an error message.
2. All expense amounts missing - Correctly displayed an error message.
3. Unexpected category - Correctly displayed a warning.

All three boundary tests produced the expected outputs.

## 9. Observations

- One accidental duplicate transaction was identified and removed.
- One missing expense amount was identified and replaced using the median.
- The final cleaned dataset contains 11 records.
- Travel has the highest total expense among the three categories.
- Stationery has the lowest total expense.

## 10. Limitations

- The dataset contains only fictional and limited expense records.
- The missing amount is imputed using the median and is not an actual verified expense.
- Only three predefined expense categories are expected.
- The analysis does not represent real financial transactions.

## 11. Conclusion

This project demonstrates basic data preprocessing, missing-value handling, duplicate detection, exploratory data analysis and data visualization using Python.

The project also includes boundary testing and documentation to support reproducibility.
