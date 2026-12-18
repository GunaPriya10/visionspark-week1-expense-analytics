
# Week 2 - Study-Time Statistics

## 1. Project Overview

This project explores basic mathematical and statistical concepts used in Machine Learning.

It analyses eight fictional daily study-hour values and corresponding quiz marks using Python and NumPy.

The project also demonstrates outlier analysis, correlation, covariance and gradient descent with different learning rates.

## 2. Technologies Used

- Python
- NumPy
- Matplotlib
- VS Code

## 3. Project Files

- `PLAN.md` - Implementation plan.
- `lesson.py` - Original NumPy and gradient descent walkthrough.
- `statistics_workshop.py` - Statistics walkthrough.
- `learn_one_weight.py` - Single-weight gradient descent walkthrough.
- `study_time_analysis.py` - Independent study-time statistical analysis.
- `gradient_descent.py` - Learning-rate comparison and loss visualization.
- `TEST_REPORT.md` - Testing results and observations.
- `gradient_descent_loss.png` - Generated loss comparison graph.
- `README.md` - Project documentation.
- `requirements.txt` - Required Python libraries.

## 4. Installation

Install Python first.

Open the terminal inside this project folder and run:

```bash
python -m pip install -r requirements.txt
```

## 5. Execution Instructions

Run the programs in this order:

```bash
python lesson.py
python statistics_workshop.py
python learn_one_weight.py
python study_time_analysis.py
python gradient_descent.py
```

The gradient descent program generates `gradient_descent_loss.png`.

## 6. Dataset Information

The dataset consists of eight fictional study-hour values and eight corresponding quiz marks.

Data provenance: Self-created synthetic data for educational purposes. No external dataset was used.

## 7. Key Observations

1. The mean study time was 2.8125 hours, and the median was 2.75 hours.
2. The correlation between study hours and quiz marks was approximately 0.995, indicating a strong positive linear association in this small sample.
3. An extreme outlier increased the mean and variance considerably, while the median remained unchanged.
4. A constant vector produced zero variance and undefined correlation.
5. A learning rate of 0.3 caused gradient descent to diverge, while smaller tested rates reduced the loss.

## 8. Limitations

- The dataset contains only eight fictional observations.
- Correlation does not prove causation.
- The outlier is intentionally unrealistic and used for testing.
- Results from a small synthetic dataset cannot represent actual student performance.

## 9. Conclusion

This project demonstrates descriptive statistics, vector operations, covariance, correlation, outlier analysis and gradient descent using Python and NumPy.

It also demonstrates the importance of selecting an appropriate learning rate in Machine Learning.
## 10. Testing Evidence

The project was tested using:

- Normal study-time data.
- Outlier analysis.
- Constant-vector boundary testing.
- Gradient descent with four different learning rates.
- Manual verification of the first gradient-descent update.

The loss history for each learning rate is printed in the terminal.

The generated graph is saved as gradient_descent_loss.png.

Refer to TEST_REPORT.md for the detailed testing observations.

## 11. Data and Experiment Limitations

All study hours and quiz marks are fictional.

The sample contains only eight observations, so the results
are intended for educational demonstration and not for
making conclusions about actual student performance.