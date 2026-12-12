# Customer Churn Prediction Using Machine Learning

An end-to-end machine learning project that predicts whether a telecom customer is likely to churn. The project covers data validation, exploratory data analysis, SQLite database creation, preprocessing pipelines, Logistic Regression training, model evaluation, feature analysis, and sample predictions.

## 1. Problem Statement

Customer churn occurs when a customer stops using a company's services. The objective is to identify customers who are more likely to leave so that businesses can prioritize customer retention efforts.

## 2. Dataset

**Dataset:** Telco Customer Churn

- Rows: 7,043
- Columns: 21
- Target column: `Churn`
- Churned customers: 1,869
- Overall churn rate: 26.54%

The dataset is not included in this repository.

Place the CSV file at:

```text
data/raw/customer_churn.csv
```

## 3. Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- SQLite
- Joblib
- Git and GitHub

## 4. Project Structure

```text
customer-churn/
│
├── data/
│   └── raw/
│
├── database/
│   └── churn.db
│
├── documents/
│   ├── customer_churn_ml_project_document.docx
│   └── customer_churn_ml_project_document.pdf
│
├── models/
│   └── churn_model.joblib
│
├── reports/
│   ├── figures/
│   ├── feature_importance.csv
│   ├── model_evaluation.md
│   └── model_metrics.json
│
├── src/
│   ├── check_data.py
│   ├── config.py
│   ├── create_database.py
│   ├── eda.py
│   ├── predict.py
│   └── train.py
│
├── requirements.txt
├── README.md
└── summary.md
```

## 5. Machine Learning Workflow

1. Loaded and inspected the telecom customer churn dataset.
2. Checked data types, missing values, and target distribution.
3. Converted `TotalCharges` from text to numeric.
4. Created a SQLite database to store the dataset.
5. Performed exploratory data analysis.
6. Split the data into training and testing sets using stratified sampling.
7. Separated numerical and categorical features.
8. Built preprocessing pipelines for missing value imputation, scaling, and one-hot encoding.
9. Trained a Logistic Regression model using balanced class weights.
10. Evaluated the model using classification metrics.
11. Saved the trained pipeline using Joblib.
12. Created a prediction script to evaluate a sample customer.

## 6. Exploratory Data Analysis

The analysis identified several patterns:

- The dataset has a churn rate of approximately 26.54%.
- Month-to-month contract customers show higher churn.
- Electronic check customers have higher churn compared with other payment methods.
- Customers with shorter tenure are more likely to churn.
- Higher monthly charges are associated with higher churn.
- Customers without tech support show higher churn.

### EDA Visualizations

**Customer Churn Distribution**

![Customer Churn Count](reports/figures/churn_count.png)

**Churn by Contract Type**

![Churn by Contract](reports/figures/churn_by_contract.png)

**Churn by Payment Method**

![Churn by Payment Method](reports/figures/churn_by_payment_method.png)

**Tenure Distribution by Churn**

![Tenure Distribution by Churn](reports/figures/tenure_distribution_by_churn.png)

## 7. Model Development

### Algorithm: Logistic Regression

Logistic Regression was selected as the baseline classification algorithm because:

- It is suitable for binary classification.
- It provides an interpretable baseline.
- Its coefficients help examine relationships between features and predicted churn.

### Preprocessing Pipeline

The Scikit-learn pipeline includes:

| Feature type | Preprocessing            |
| ------------ | ------------------------ |
| Numerical    | Median imputation        |
| Numerical    | Standard scaling         |
| Categorical  | Most-frequent imputation |
| Categorical  | One-hot encoding         |

The classifier uses `class_weight="balanced"` to account for the imbalance between churned and non-churned customers.

The preprocessing and classification steps are combined into a single pipeline to ensure consistent transformations during training and prediction.

## 8. Model Evaluation

The Logistic Regression model achieved the following results on the test dataset:

| Metric    | Result |
| --------- | -----: |
| Accuracy  | 73.81% |
| Precision | 50.43% |
| Recall    | 78.34% |
| F1-score  | 61.36% |
| ROC-AUC   | 84.13% |

### Interpretation

- **Accuracy:** The proportion of total predictions that were correct.
- **Precision:** How many customers predicted as churners actually churned.
- **Recall:** How many actual churners the model successfully identified.
- **F1-score:** The balance between precision and recall.
- **ROC-AUC:** How well the model distinguishes between churn and non-churn customers across classification thresholds.

Recall is particularly important in churn prediction because missing customers who are likely to leave can result in lost retention opportunities.

The model achieved 78.34% churn recall and an ROC-AUC of 84.13%.

Evaluation outputs are saved in:

```text
reports/
├── model_metrics.json
├── model_evaluation.md
└── feature_importance.csv
```

## 9. Feature Analysis

The project extracts Logistic Regression coefficients to examine how individual features influence the model's predictions.

Examples of observed relationships:

- Longer customer tenure has a negative coefficient.
- Month-to-month contracts have a positive coefficient.
- Two-year contracts have a negative coefficient.
- Fiber optic internet service has a positive coefficient.

These coefficients describe the model's learned relationships, not proven causes of customer churn.

The complete coefficient analysis is available in `reports/feature_importance.csv`.

## 10. Sample Customer Prediction

The prediction script loads the saved model and generates:

- Predicted churn class.
- Estimated churn probability.
- A human-readable prediction result.

Example output:

```text
Prediction: 1
Churn probability: 80.21%
Result: Customer is likely to churn
```

The probability is a model estimate, not a guarantee that the customer will leave.

## 11. Business Interpretation

The model can help businesses prioritize customers for retention campaigns instead of treating every customer as equally likely to churn.

Potential business actions include:

1. Reviewing retention strategies for month-to-month customers.
2. Improving onboarding and support for newer customers.
3. Evaluating personalized offers for customers with higher charges.
4. Considering additional support services for customers without tech support.

These are possible business recommendations based on the analysis, not automated actions implemented by the project.

## 12. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/sindhupriya-k/customer-churn.git
cd customer-churn
```

### Step 2: Create a virtual environment

```powershell
py -3.13 -m venv .venv
```

### Step 3: Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add the dataset

Place `customer_churn.csv` inside:

```text
data/raw/customer_churn.csv
```

### Step 6: Validate the dataset

```bash
python src/check_data.py
```

### Step 7: Create the SQLite database

```bash
python src/create_database.py
```

### Step 8: Run exploratory data analysis

```bash
python src/eda.py
```

### Step 9: Train and evaluate the model

```bash
python src/train.py
```

### Step 10: Run sample prediction

```bash
python src/predict.py
```

## 13. Resume Highlights

- Developed a telecom customer churn prediction model using Python, Pandas, and Scikit-learn.
- Built an end-to-end machine learning pipeline incorporating data preprocessing, missing value imputation, feature scaling, one-hot encoding, and Logistic Regression.
- Achieved 84.13% ROC-AUC and 78.34% recall for churned customers on the test dataset.
- Performed exploratory data analysis and extracted model coefficients to identify customer characteristics associated with churn.
- Used SQLite for dataset storage and Joblib for model persistence.

## 14. Future Improvements

- Experiment with Random Forest and Gradient Boosting classifiers.
- Perform hyperparameter tuning using cross-validation.
- Adjust classification thresholds to explore precision-recall trade-offs.
- Evaluate additional model interpretation techniques.
