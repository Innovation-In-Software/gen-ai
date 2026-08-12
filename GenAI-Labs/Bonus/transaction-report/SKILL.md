---
name: transaction-report
description: 'Generate a customer transactions report from a CSV file. Use when analyzing transaction data, summarizing sales, reporting on customer spend, or producing a stats report from a transactions CSV. Produces a standardized markdown report with totals, averages, category breakdown, payment method split, top customers, and key observations.'
argument-hint: 'Path to the transactions CSV file (default: transactions.csv)'
---

# Transaction Report Generator

## When to Use
- User has a CSV file of customer transactions and wants a stats summary or report.
- User asks for averages, totals, breakdowns, or insights from transaction data.
- User wants to reproduce the same report format consistently across different CSV files.

## Required CSV Columns

The CSV must contain these columns (order does not matter):

| Column | Description |
|---|---|
| `transaction_id` | Unique transaction identifier |
| `customer_id` | Customer identifier |
| `customer_name` | Full name of the customer |
| `date` | Date of the transaction (YYYY-MM-DD) |
| `amount` | Transaction amount (numeric) |
| `category` | Spend category (e.g. Groceries, Electronics) |
| `payment_method` | How payment was made |
| `status` | Completed / Pending / Failed |
| `merchant` | Merchant name |

## Procedure

1. **Read the CSV file** — load all rows from the file the user specifies (default: `transactions.csv`).

2. **Compute statistics** — calculate the following directly from the data without running scripts:

   - **Overview**: total revenue, average amount, median amount, min amount, max amount
   - **Date range**: earliest and latest `date` values; count of total rows; count of unique `customer_name` values
   - **Status counts**: number and percentage of Completed / Pending / Failed rows
   - **Category breakdown**: for each unique `category`, count rows and compute average `amount`; sort by average amount descending; annotate highest avg, lowest avg, and fewest transactions
   - **Payment method counts**: count and percentage for each unique `payment_method`; name the most popular
   - **Top 5 customers**: group by `customer_name`, sum `amount` and count transactions, sort descending
   - **Key observations**: identify the two highest-avg-spend categories, lowest-avg-spend category, most used payment method, failure rate, and average transactions per customer

3. **Fill in the template** — load [report-template.md](./assets/report-template.md) and replace every `<PLACEHOLDER>` with the computed value. Format currency as `$X,XXX.XX` and percentages as whole numbers with `%`.

4. **Write the report** — save the completed report to `<csv_basename>_report.md` in the same directory as the CSV (e.g. `transactions.csv` → `transactions_report.md`). If a file already exists, overwrite it.

5. **Confirm** — tell the user the output file path and a one-line summary (total records, total revenue, date range).

## Output Format Rules

- All currency values: `$` prefix, two decimal places, comma thousands separator (e.g. `$1,234.56`)
- All percentages: rounded to nearest whole number with `%` suffix
- Category table: sorted by average amount descending
- Top customers table: sorted by total spent descending
- Report filename: `<source_csv_basename>_report.md` in the same folder as the source CSV

## Example Invocation

```
/transaction-report transactions.csv
/transaction-report sales_q1.csv
```
