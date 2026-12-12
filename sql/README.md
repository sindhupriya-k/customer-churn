# SQL Analysis

This folder contains SQL queries used to analyze customer churn patterns and answer business questions using SQLite.

## Business Questions Answered

1. What is the overall customer churn rate?
2. Which contract type has the highest churn rate?
3. Which payment method is associated with higher churn?
4. How does average tenure differ between churned and retained customers?
5. Which internet service type has the highest churn?
6. Does tech support availability affect churn?
7. Which customer segments have the highest historical churn rates?

## Key SQL Concepts

- Aggregate functions: `COUNT()`, `SUM()`, `AVG()`
- Conditional aggregation using `CASE WHEN`
- Grouping using `GROUP BY`
- Filtering grouped results using `HAVING`
- Sorting using `ORDER BY`
- Numeric formatting using `ROUND()`

## Database Setup

The project uses SQLite.

Run the following command from the project root to create the database and load the dataset:

```bash
python src/create_database.py
```

This creates:

```text
database/churn.db
```

The database contains a table named:

```text
customer_churn
```

## Running the SQL Queries

Open the SQLite database using an SQLite-compatible database browser or command-line client.

Run the queries in `churn_analysis.sql` to perform the customer churn analysis.

**Note:** The SQL analysis uses historical churn information to identify patterns and high-risk customer segments. Individual customer predictions are handled separately by the machine learning model.
