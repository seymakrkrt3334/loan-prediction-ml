# Loan Prediction – End-to-End Machine Learning

## Project Overview

This project aims to predict whether a loan application will be approved or rejected using machine learning classification algorithms. The project covers the complete machine learning workflow, from exploratory data analysis to model training, evaluation, and prediction.

## Dataset

The Loan Prediction Dataset was obtained from Kaggle.

- Labeled dataset: 614 records
- Training set: 491 records
- Holdout test set: 123 records
- External Kaggle test set: 367 records
- Target variable: `Loan_Status`
- Problem type: Binary Classification

The target variable contains two classes:

- Y: Loan Approved
- N: Loan Rejected

## Project Workflow

1. Problem Definition
2. Data Loading and Understanding
3. Data Cleaning
4. Exploratory Data Analysis (EDA)
5. Feature Engineering
6. Data Preprocessing
7. Train-Test Split
8. Model Training
9. Cross-Validation
10. Hyperparameter Optimization
11. Model Evaluation
12. Feature Importance and Error Analysis
13. Model Saving
14. External Test Dataset Predictions

## Machine Learning Algorithms

The following classification algorithms were evaluated:

- Logistic Regression
- K-Nearest Neighbors
- Decision Tree
- Random Forest
- Support Vector Machine
- Gradient Boosting
- Dummy Classifier (Baseline)

## Model Evaluation Results

Logistic Regression was selected as the best-performing model according to the model selection procedure.

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 86.18% |
| Balanced Accuracy | 78.36% |
| Precision | 84.00% |
| Recall | 98.82% |
| F1-Score | 90.81% |
| ROC-AUC | 84.67% |
| Average Precision | 90.10% |

## Technologies and Libraries

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SciPy
- Joblib
- Visual Studio Code

## Project Structure

- `data/` – Training and external test datasets
- `loan_outputs/` – Evaluation results, predictions and trained model
- `loan_features.py` – Feature engineering functions
- `Loan_Prediction_End_to_End.ipynb` – Main machine learning notebook
- `requirements.txt` – Required Python libraries
- `README.md` – Project documentation

## Installation

Install the required Python libraries:

`pip install -r requirements.txt`

Launch Jupyter Notebook:

`jupyter notebook`

Open `Loan_Prediction_End_to_End.ipynb` and execute all cells in order.

## External Dataset Predictions

The trained model generated predictions for 367 previously unlabeled loan applications. The predictions were saved in `loan_outputs/kaggle_predictions.csv`.

Since the external dataset does not contain actual target labels, its prediction accuracy cannot be calculated.

## Conclusion

Logistic Regression achieved an accuracy of 86.18% and an F1-score of 90.81% on the holdout test dataset.

The high recall indicates that the model successfully identifies most approved loan applications. However, the lower balanced accuracy indicates that predicting rejected applications remains more challenging.

Future improvements may include larger datasets, external validation, probability calibration, and additional fairness analysis.

This project was developed for educational and research purposes and is not intended for real-world automated lending decisions.

## References

- Kaggle – Loan Prediction Dataset
- Analytics Vidhya – Loan Prediction Practice Problem
- Scikit-learn Documentation
- Pandas Documentation