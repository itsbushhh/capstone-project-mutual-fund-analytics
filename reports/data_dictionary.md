# Bluestock Mutual Fund Analytics

## Data Dictionary

This document describes the 10 SQLite database tables, their columns, data types and purposes.

## aum_by_fund_house

Assets Under Management by fund house.

**Total records:** 90

| Column | Data Type | Primary Key |
|---|---|---|
| date | TEXT | Yes |
| fund_house | TEXT | Yes |
| aum_lakh_crore | REAL | No |
| aum_crore | INTEGER | No |
| num_schemes | INTEGER | No |

## benchmark_indices

Historical benchmark index closing values.

**Total records:** 8050

| Column | Data Type | Primary Key |
|---|---|---|
| date | TEXT | Yes |
| index_name | TEXT | Yes |
| close_value | REAL | No |

## category_inflows

Category-wise monthly net mutual fund inflows.

**Total records:** 144

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| category | TEXT | Yes |
| net_inflow_crore | REAL | No |

## fund_master

Master information about mutual fund schemes.

**Total records:** 40

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| fund_house | TEXT | No |
| scheme_name | TEXT | No |
| category | TEXT | No |
| sub_category | TEXT | No |
| plan | TEXT | No |
| launch_date | TEXT | No |
| benchmark | TEXT | No |
| expense_ratio_pct | REAL | No |
| exit_load_pct | REAL | No |
| min_sip_amount | INTEGER | No |
| min_lumpsum_amount | INTEGER | No |
| fund_manager | TEXT | No |
| risk_category | TEXT | No |
| sebi_category_code | TEXT | No |

## industry_folio_count

Mutual fund industry folio statistics.

**Total records:** 21

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| total_folios_crore | REAL | No |
| equity_folios_crore | REAL | No |
| debt_folios_crore | REAL | No |
| hybrid_folios_crore | REAL | No |
| others_folios_crore | REAL | No |

## investor_transactions

Investor SIP, lump sum and redemption transactions.

**Total records:** 32778

| Column | Data Type | Primary Key |
|---|---|---|
| transaction_id | INTEGER | Yes |
| investor_id | TEXT | No |
| transaction_date | TEXT | No |
| amfi_code | INTEGER | No |
| transaction_type | TEXT | No |
| amount_inr | INTEGER | No |
| state | TEXT | No |
| city | TEXT | No |
| city_tier | TEXT | No |
| age_group | TEXT | No |
| gender | TEXT | No |
| annual_income_lakh | REAL | No |
| payment_mode | TEXT | No |
| kyc_status | TEXT | No |

## monthly_sip_inflows

Monthly SIP inflows and account statistics.

**Total records:** 48

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| sip_inflow_crore | INTEGER | No |
| active_sip_accounts_crore | REAL | No |
| new_sip_accounts_lakh | REAL | No |
| sip_aum_lakh_crore | REAL | No |
| yoy_growth_pct | REAL | No |

## nav_history

Historical Net Asset Value records for schemes.

**Total records:** 46000

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| date | TEXT | Yes |
| nav | REAL | No |

## portfolio_holdings

Stocks and sector allocations held by schemes.

**Total records:** 322

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| stock_symbol | TEXT | Yes |
| stock_name | TEXT | No |
| sector | TEXT | No |
| weight_pct | REAL | No |
| market_value_cr | REAL | No |
| current_price_inr | REAL | No |
| portfolio_date | TEXT | Yes |

## scheme_performance

Returns, risk indicators and ratings of schemes.

**Total records:** 40

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| scheme_name | TEXT | No |
| fund_house | TEXT | No |
| category | TEXT | No |
| plan | TEXT | No |
| return_1yr_pct | REAL | No |
| return_3yr_pct | REAL | No |
| return_5yr_pct | REAL | No |
| benchmark_3yr_pct | REAL | No |
| alpha | REAL | No |
| beta | REAL | No |
| sharpe_ratio | REAL | No |
| sortino_ratio | REAL | No |
| std_dev_ann_pct | REAL | No |
| max_drawdown_pct | REAL | No |
| aum_crore | INTEGER | No |
| expense_ratio_pct | REAL | No |
| morningstar_rating | INTEGER | No |
| risk_grade | TEXT | No |
