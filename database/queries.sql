
-- BLUESTOCK MUTUAL FUND ANALYTICS
-- 10 Business Intelligence SQL Queries

-- QUERY 1: Top 10 Mutual Funds by 3-Year Returns
SELECT
    scheme_name,
    fund_house,
    category,
    return_3yr_pct,
    sharpe_ratio,
    risk_grade
FROM scheme_performance
ORDER BY return_3yr_pct DESC
LIMIT 10;


-- QUERY 2: Fund House AUM Comparison (Latest Available Date)
SELECT
    date,
    fund_house,
    aum_lakh_crore,
    aum_crore,
    num_schemes
FROM aum_by_fund_house
WHERE date = (
    SELECT MAX(date)
    FROM aum_by_fund_house
)
ORDER BY aum_crore DESC;


-- QUERY 3: Monthly SIP Inflow Trends
SELECT
    month,
    sip_inflow_crore,
    active_sip_accounts_crore,
    new_sip_accounts_lakh,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- QUERY 4: Investor Transaction Analysis
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM investor_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- QUERY 5: Category-Wise Net Inflows
SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow_crore,
    ROUND(AVG(net_inflow_crore), 2) AS average_monthly_inflow_crore
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow_crore DESC;


-- QUERY 6: Latest NAV of Every Mutual Fund Scheme
SELECT
    fm.amfi_code,
    fm.scheme_name,
    nh.date AS latest_nav_date,
    nh.nav AS latest_nav
FROM fund_master fm
JOIN nav_history nh
    ON fm.amfi_code = nh.amfi_code
WHERE nh.date = (
    SELECT MAX(nh2.date)
    FROM nav_history nh2
    WHERE nh2.amfi_code = fm.amfi_code
)
ORDER BY nh.nav DESC;


-- QUERY 7: Sector-Wise Portfolio Allocation
SELECT
    sector,
    COUNT(*) AS number_of_holdings,
    ROUND(SUM(weight_pct), 2) AS total_weight_pct,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- QUERY 8: Risk and Return Comparison
SELECT
    scheme_name,
    category,
    return_3yr_pct,
    std_dev_ann_pct,
    max_drawdown_pct,
    sharpe_ratio,
    risk_grade
FROM scheme_performance
ORDER BY sharpe_ratio DESC
LIMIT 10;


-- QUERY 9: Investor Demographic Analysis
SELECT
    state,
    city_tier,
    age_group,
    gender,
    COUNT(DISTINCT investor_id) AS unique_investors,
    SUM(amount_inr) AS total_transaction_amount_inr
FROM investor_transactions
GROUP BY state, city_tier, age_group, gender
ORDER BY unique_investors DESC
LIMIT 20;


-- QUERY 10: Benchmark Index Performance
WITH index_dates AS (
    SELECT
        index_name,
        MIN(date) AS first_date,
        MAX(date) AS last_date
    FROM benchmark_indices
    GROUP BY index_name
)
SELECT
    d.index_name,
    d.first_date,
    d.last_date,
    ROUND(first.close_value, 2) AS starting_value,
    ROUND(last.close_value, 2) AS latest_value,
    ROUND(
        ((last.close_value - first.close_value)
        / first.close_value) * 100,
        2
    ) AS total_return_pct
FROM index_dates d
JOIN benchmark_indices first
    ON first.index_name = d.index_name
    AND first.date = d.first_date
JOIN benchmark_indices last
    ON last.index_name = d.index_name
    AND last.date = d.last_date
ORDER BY total_return_pct DESC;
