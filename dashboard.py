import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Mutual Fund Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_FOLDER = Path(__file__).resolve().parent
DATA_FOLDER = BASE_FOLDER / "data" / "cleaned"

# ==========================================
# 2. LOAD DATASETS
# ==========================================

@st.cache_data
def load_data(pattern):
    files = list(DATA_FOLDER.glob(pattern))

    if not files:
        raise FileNotFoundError(
            f"Dataset not found: {pattern}"
        )

    return pd.read_csv(files[0])


try:
    fund_master = load_data("*fund*master*.csv")
    nav = load_data("*nav*history*.csv")
    aum = load_data("*aum*by*fund*house*.csv")
    sip = load_data("*monthly*sip*.csv")
    category_inflows = load_data("*category*inflows*.csv")
    folios = load_data("*industry*folio*.csv")
    performance = load_data("*scheme*performance*.csv")
    investors = load_data("*investor*transactions*.csv")
    portfolio = load_data("*portfolio*holdings*.csv")
    benchmark = load_data("*benchmark*indices*.csv")

except Exception as e:
    st.error(f"Error loading datasets: {e}")
    st.stop()


# ==========================================
# 3. DATA PREPARATION
# ==========================================

nav["date"] = pd.to_datetime(nav["date"])
aum["date"] = pd.to_datetime(aum["date"])
sip["month"] = pd.to_datetime(sip["month"])
category_inflows["month"] = pd.to_datetime(
    category_inflows["month"]
)
folios["month"] = pd.to_datetime(folios["month"])
investors["transaction_date"] = pd.to_datetime(
    investors["transaction_date"]
)
portfolio["portfolio_date"] = pd.to_datetime(
    portfolio["portfolio_date"]
)
benchmark["date"] = pd.to_datetime(benchmark["date"])


# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

st.title("📊 Mutual Fund Analytics Dashboard")

st.markdown(
    """
    **Bluestock Fintech Capstone Project**

    An interactive analytics platform for exploring
    mutual fund schemes, NAV, AUM, SIP inflows,
    investor behaviour, portfolio holdings and benchmarks.
    """
)

st.divider()


# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🔍 Dashboard Filters")

categories = sorted(
    fund_master["category"].dropna().unique()
)

fund_houses = sorted(
    fund_master["fund_house"].dropna().unique()
)

selected_category = st.sidebar.selectbox(
    "Select Fund Category",
    ["All"] + categories
)

selected_house = st.sidebar.selectbox(
    "Select Fund House",
    ["All"] + fund_houses
)

filtered_funds = fund_master.copy()

if selected_category != "All":
    filtered_funds = filtered_funds[
        filtered_funds["category"] == selected_category
    ]

if selected_house != "All":
    filtered_funds = filtered_funds[
        filtered_funds["fund_house"] == selected_house
    ]


# ==========================================
# 6. KEY PERFORMANCE INDICATORS
# ==========================================

st.header("📌 Dashboard Overview")

total_schemes = len(filtered_funds)
total_investors = investors["investor_id"].nunique()
total_fund_houses = filtered_funds["fund_house"].nunique()
total_nav_records = len(nav)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Schemes", total_schemes)
c2.metric("Unique Investors", f"{total_investors:,}")
c3.metric("Fund Houses", total_fund_houses)
c4.metric("NAV Records", f"{total_nav_records:,}")

c5, c6, c7, c8 = st.columns(4)

total_transaction = investors["amount_inr"].sum() / 10000000
latest_sip = sip.sort_values("month")["sip_inflow_crore"].iloc[-1]
latest_aum_date = aum["date"].max()

latest_total_aum = aum[
    aum["date"] == latest_aum_date
]["aum_lakh_crore"].sum()

c5.metric(
    "Transaction Value",
    f"₹{total_transaction:.2f} Cr"
)

c6.metric(
    "Latest Monthly SIP",
    f"₹{latest_sip:,.0f} Cr"
)

c7.metric(
    "Latest Total AUM",
    f"₹{latest_total_aum:.2f} Lakh Cr"
)

c8.metric(
    "Portfolio Holdings",
    f"{len(portfolio):,}"
)

st.divider()


# ==========================================
# 7. FUND DISTRIBUTION
# ==========================================

st.header("1. Mutual Fund Distribution")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Category Distribution")

    st.bar_chart(
        filtered_funds["category"].value_counts()
    )

with col2:
    st.subheader("Fund House Distribution")

    st.bar_chart(
        filtered_funds["fund_house"].value_counts()
    )

st.subheader("Fund Master Details")

st.dataframe(
    filtered_funds,
    use_container_width=True
)

st.divider()


# ==========================================
# 8. NAV ANALYSIS
# ==========================================

st.header("2. NAV Trend Analysis")

if not filtered_funds.empty:

    scheme_options = filtered_funds[
        ["amfi_code", "scheme_name"]
    ].drop_duplicates()

    selected_scheme = st.selectbox(
        "Choose Mutual Fund Scheme",
        scheme_options["scheme_name"].tolist()
    )

    scheme_code = scheme_options.loc[
        scheme_options["scheme_name"] == selected_scheme,
        "amfi_code"
    ].iloc[0]

    scheme_nav = nav[
        nav["amfi_code"] == scheme_code
    ].sort_values("date")

    if not scheme_nav.empty:

        col1, col2 = st.columns(2)

        col1.metric(
            "Latest NAV",
            f"₹{scheme_nav['nav'].iloc[-1]:,.2f}"
        )

        col2.metric(
            "NAV Records",
            len(scheme_nav)
        )

        st.line_chart(
            scheme_nav.set_index("date")["nav"]
        )

    else:
        st.warning("NAV data not available for this scheme.")

else:
    st.warning("No schemes match the selected filters.")

st.divider()


# ==========================================
# 9. SCHEME PERFORMANCE
# ==========================================

st.header("3. Scheme Performance Analysis")

performance_filtered = performance.copy()

if selected_category != "All":
    performance_filtered = performance_filtered[
        performance_filtered["category"] == selected_category
    ]

if selected_house != "All":
    performance_filtered = performance_filtered[
        performance_filtered["fund_house"] == selected_house
    ]

performance_columns = [
    "scheme_name",
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

st.subheader("Top 10 Schemes by 1-Year Return")

top_performers = performance_filtered.sort_values(
    "return_1yr_pct",
    ascending=False
).head(10)

st.dataframe(
    top_performers[performance_columns],
    use_container_width=True
)

st.subheader("Average Returns by Scheme Category")

category_returns = performance.groupby("category")[
    ["return_1yr_pct", "return_3yr_pct", "return_5yr_pct"]
].mean()

st.bar_chart(category_returns)

st.divider()


# ==========================================
# 10. AUM ANALYSIS
# ==========================================

st.header("4. Assets Under Management (AUM)")

latest_aum_date = aum["date"].max()

latest_aum = aum[
    aum["date"] == latest_aum_date
]

col1, col2 = st.columns(2)

with col1:
    st.subheader("Latest AUM by Fund House")

    st.bar_chart(
        latest_aum.set_index("fund_house")[
            "aum_lakh_crore"
        ]
    )

with col2:
    st.subheader("AUM Growth Trend")

    aum_pivot = aum.pivot(
        index="date",
        columns="fund_house",
        values="aum_lakh_crore"
    )

    st.line_chart(aum_pivot)

st.dataframe(
    latest_aum.sort_values(
        "aum_lakh_crore",
        ascending=False
    ),
    use_container_width=True
)

st.divider()


# ==========================================
# 11. SIP INFLOW ANALYSIS
# ==========================================

st.header("5. Monthly SIP Inflows")

sip = sip.sort_values("month")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Latest SIP Inflow",
        f"₹{sip['sip_inflow_crore'].iloc[-1]:,.0f} Cr"
    )

with col2:
    st.metric(
        "Average Monthly SIP",
        f"₹{sip['sip_inflow_crore'].mean():,.2f} Cr"
    )

st.line_chart(
    sip.set_index("month")["sip_inflow_crore"]
)

st.subheader("SIP Dataset")

st.dataframe(sip, use_container_width=True)

st.divider()


# ==========================================
# 12. CATEGORY INFLOW ANALYSIS
# ==========================================

st.header("6. Category-wise Inflows")

category_pivot = category_inflows.pivot_table(
    index="month",
    columns="category",
    values="net_inflow_crore",
    aggfunc="sum"
)

st.line_chart(category_pivot)

category_totals = category_inflows.groupby(
    "category"
)["net_inflow_crore"].sum().sort_values(
    ascending=False
)

st.subheader("Total Inflows by Category")

st.bar_chart(category_totals)

st.divider()


# ==========================================
# 13. INDUSTRY FOLIO ANALYSIS
# ==========================================

st.header("7. Mutual Fund Industry Folios")

folios = folios.sort_values("month")

folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

st.line_chart(
    folios.set_index("month")[folio_columns]
)

latest_folio = folios.iloc[-1]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Folios",
    f"{latest_folio['total_folios_crore']:.2f} Cr"
)

col2.metric(
    "Equity Folios",
    f"{latest_folio['equity_folios_crore']:.2f} Cr"
)

col3.metric(
    "Debt Folios",
    f"{latest_folio['debt_folios_crore']:.2f} Cr"
)

st.divider()


# ==========================================
# 14. INVESTOR TRANSACTION ANALYSIS
# ==========================================

st.header("8. Investor Transaction Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Transaction Type Distribution")

    st.bar_chart(
        investors["transaction_type"].value_counts()
    )

with col2:
    st.subheader("Age Group Distribution")

    st.bar_chart(
        investors["age_group"].value_counts()
    )

col1, col2 = st.columns(2)

with col1:
    st.subheader("Gender Distribution")

    st.bar_chart(
        investors["gender"].value_counts()
    )

with col2:
    st.subheader("Payment Mode Distribution")

    st.bar_chart(
        investors["payment_mode"].value_counts()
    )

st.subheader("KYC Status")

st.bar_chart(
    investors["kyc_status"].value_counts()
)

st.subheader("Monthly Transaction Trend")

monthly_transactions = investors.groupby(
    investors["transaction_date"].dt.to_period("M")
)["amount_inr"].sum()

monthly_transactions.index = monthly_transactions.index.astype(str)

st.line_chart(monthly_transactions)

st.divider()


# ==========================================
# 15. PORTFOLIO HOLDINGS ANALYSIS
# ==========================================

st.header("9. Portfolio Holdings Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Sector-wise Holdings")

    st.bar_chart(
        portfolio["sector"].value_counts()
    )

with col2:
    st.subheader("Average Portfolio Weight")

    sector_weights = portfolio.groupby(
        "sector"
    )["weight_pct"].mean().sort_values()

    st.bar_chart(sector_weights)

st.subheader("Top 10 Stocks by Market Value")

top_stocks = portfolio.groupby(
    "stock_name"
)["market_value_cr"].sum().sort_values(
    ascending=False
).head(10)

st.bar_chart(top_stocks)

st.subheader("Portfolio Holdings Details")

st.dataframe(
    portfolio.sort_values(
        "market_value_cr",
        ascending=False
    ),
    use_container_width=True
)

st.divider()


# ==========================================
# 16. BENCHMARK INDICES ANALYSIS
# ==========================================

st.header("10. Benchmark Index Analysis")

benchmark_pivot = benchmark.pivot(
    index="date",
    columns="index_name",
    values="close_value"
).sort_index()

st.subheader("Benchmark Closing Value Trends")

st.line_chart(benchmark_pivot)

st.subheader("Normalized Benchmark Performance")

normalized_benchmark = (
    benchmark_pivot
    .div(benchmark_pivot.iloc[0])
    * 100
)

st.line_chart(normalized_benchmark)

benchmark_returns = (
    (benchmark_pivot.iloc[-1] / benchmark_pivot.iloc[0]) - 1
) * 100

st.subheader("Total Point-to-Point Returns")

st.bar_chart(
    benchmark_returns.sort_values(ascending=False)
)

st.divider()


# ==========================================
# 17. FOOTER
# ==========================================

st.success(
    "All 10 mutual fund datasets loaded and analysed successfully!"
)

st.markdown(
    """
    ---
    **Bluestock Fintech Capstone Project – Mutual Fund Analytics**

    Developed using Python, Pandas, Matplotlib and Streamlit.

    *This dashboard presents historical dataset analysis for educational
    and analytical purposes. It does not provide investment advice.*
    """
)