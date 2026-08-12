# Customer Transactions Report

**File:** `<FILENAME>`
**Date Range:** `<EARLIEST_DATE>` → `<LATEST_DATE>`
**Total Records:** `<ROW_COUNT>`
**Unique Customers:** `<UNIQUE_CUSTOMER_COUNT>`

---

## Overview

| Metric | Value |
|---|---|
| Total Revenue | `<TOTAL_REVENUE>` |
| Average Transaction | `<AVG_AMOUNT>` |
| Median Transaction | `<MEDIAN_AMOUNT>` |
| Minimum Transaction | `<MIN_AMOUNT>` |
| Maximum Transaction | `<MAX_AMOUNT>` |

---

## Transaction Status

| Status | Count | % of Total |
|---|---|---|
| Completed | `<COMPLETED_COUNT>` | `<COMPLETED_PCT>` |
| Pending | `<PENDING_COUNT>` | `<PENDING_PCT>` |
| Failed | `<FAILED_COUNT>` | `<FAILED_PCT>` |

---

## Transactions by Category

| Category | Count | Avg Amount | Notes |
|---|---|---|---|
| `<CAT_1>` | `<CAT_1_COUNT>` | `<CAT_1_AVG>` | Highest avg spend |
| `<CAT_2>` | `<CAT_2_COUNT>` | `<CAT_2_AVG>` | |
| `<CAT_3>` | `<CAT_3_COUNT>` | `<CAT_3_AVG>` | |
| `<CAT_4>` | `<CAT_4_COUNT>` | `<CAT_4_AVG>` | |
| `<CAT_5>` | `<CAT_5_COUNT>` | `<CAT_5_AVG>` | |
| `<CAT_6>` | `<CAT_6_COUNT>` | `<CAT_6_AVG>` | Lowest avg spend |
| `<CAT_7>` | `<CAT_7_COUNT>` | `<CAT_7_AVG>` | Fewest transactions |

---

## Payment Methods

| Method | Count | % of Total |
|---|---|---|
| Credit Card | `<CC_COUNT>` | `<CC_PCT>` |
| Debit Card | `<DC_COUNT>` | `<DC_PCT>` |
| PayPal | `<PP_COUNT>` | `<PP_PCT>` |
| Apple Pay | `<AP_COUNT>` | `<AP_PCT>` |
| Bank Transfer | `<BT_COUNT>` | `<BT_PCT>` |

`<MOST_POPULAR_PAYMENT>` is the most popular payment method, used in `<MOST_POPULAR_PCT>` of transactions.

---

## Top Customers by Total Spend

| Customer | Transactions | Total Spent |
|---|---|---|
| `<TOP1_NAME>` | `<TOP1_TXN>` | `<TOP1_SPEND>` |
| `<TOP2_NAME>` | `<TOP2_TXN>` | `<TOP2_SPEND>` |
| `<TOP3_NAME>` | `<TOP3_TXN>` | `<TOP3_SPEND>` |
| `<TOP4_NAME>` | `<TOP4_TXN>` | `<TOP4_SPEND>` |
| `<TOP5_NAME>` | `<TOP5_TXN>` | `<TOP5_SPEND>` |

---

## Key Observations

- **`<HIGH_SPEND_CAT_1>` and `<HIGH_SPEND_CAT_2>`** dominate revenue, accounting for the two highest average transaction values.
- **`<LOW_SPEND_CAT>`** transactions are frequent but low-value.
- **`<TOP_PAYMENT_METHOD>`** is the preferred payment method at `<TOP_PAYMENT_PCT>` of all transactions.
- The transaction failure rate is **`<FAILURE_RATE>`** (`<FAILED_COUNT>` of `<ROW_COUNT>` transactions).
- Customers repeat on average **`<AVG_TXN_PER_CUSTOMER>`** transactions each over the recorded period.
