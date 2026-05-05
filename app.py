from pathlib import Path
import pickle

import matplotlib.figure
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# ---------------------------------------------------
# PAGE SETUP
# ---------------------------------------------------
st.set_page_config(
    page_title="Banking Analytics Dashboard",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

COFFEE_BEAN = "#130303"
GREEN = "#2E8B57"
DARK_GREEN = "#1F5E3B"
GOLD = "#D4AF37"
PINK = "#F76F8E"
WHITE = "#FFFFFF"

FIGURE_FILE = Path("exported_figures.pkl")
DATA_DIR = Path("exported_data")


st.markdown(
    """
    <style>

    /* -------------------------
       GLOBAL
    ------------------------- */
    .stApp {
        background-color: #FFFFFF;
        color: #130303;
    }

    html, body, [class*="css"] {
        color: #130303;
        font-family: "Segoe UI", sans-serif;
    }

    /* -------------------------
       FULL HEADER / NAV BAR
    ------------------------- */
    header,
    [data-testid="stHeader"],
    .stAppToolbar {
        background-color: #2E8B57 !important;
        border-bottom: 4px solid #D4AF37 !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);
    }

    /* Top nav area */
    [data-testid="stTopNav"] {
        background-color: #2E8B57 !important;
    }

    /* -------------------------
       TOP NAV LINKS
    ------------------------- */
    [data-testid="stTopNavLinkContainer"] {
        background-color: transparent !important;
    }

    [data-testid="stTopNavLink"] {
        background-color: transparent !important;
        border-radius: 8px !important;
        padding: 0.45rem 0.85rem !important;
        transition: all 0.2s ease !important;
        text-decoration: none !important;
    }

    /* Text inside top nav links */
    [data-testid="stTopNavLink"] p,
    [data-testid="stTopNavLink"] span,
    [data-testid="stTopNavLink"] div {
        color: #D4AF37 !important;
        font-weight: 700 !important;
        font-size: 1.08rem !important;
    }

    /* Emoji/icons in navbar */
    [data-testid="stTopNavLink"] [data-testid="stIconEmoji"] {
        color: #D4AF37 !important;
        font-size: 1.08rem !important;
    }

    /* Hover state */
    [data-testid="stTopNavLink"]:hover {
        background-color: rgba(255, 255, 255, 0.14) !important;
    }

    [data-testid="stTopNavLink"]:hover p,
    [data-testid="stTopNavLink"]:hover span,
    [data-testid="stTopNavLink"]:hover div,
    [data-testid="stTopNavLink"]:hover [data-testid="stIconEmoji"] {
        color: #FFFFFF !important;
    }

    /* Active/current page */
    [data-testid="stTopNavLink"][aria-current="page"] {
        background-color: #D4AF37 !important;
        border-radius: 8px !important;
    }

    [data-testid="stTopNavLink"][aria-current="page"] p,
    [data-testid="stTopNavLink"][aria-current="page"] span,
    [data-testid="stTopNavLink"][aria-current="page"] div,
    [data-testid="stTopNavLink"][aria-current="page"] [data-testid="stIconEmoji"] {
        color: #1F5E3B !important;
        font-weight: 800 !important;
    }

    /* -------------------------
       OPTIONAL: HIDE DEFAULT EXTRA HEADER TINTS
    ------------------------- */
    .st-emotion-cache-14vh5up,
    .st-emotion-cache-1j22a0y {
        background-color: #2E8B57 !important;
    }

    /* -------------------------
       HEADINGS
    ------------------------- */
    h1 {
        color: #1F5E3B !important;
        border-bottom: 3px solid #D4AF37;
        padding-bottom: 0.3rem;
        margin-bottom: 1rem;
    }

    h2, h3 {
        color: #1F5E3B !important;
    }

    /* -------------------------
       KPI CARDS
    ------------------------- */
    .kpi-card {
        background-color: #ffffff;
        border-radius: 14px;
        padding: 16px 18px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        margin-bottom: 0.75rem;
        min-height: 92px;
    }

    .kpi-card.green {
        border-left: 6px solid #2E8B57;
        border: 1px solid rgba(46,139,87,0.18);
    }

    .kpi-card.gold {
        border-left: 6px solid #D4AF37;
        border: 1px solid rgba(212,175,55,0.22);
    }

    .kpi-card.pink {
        border-left: 6px solid #F76F8E;
        border: 1px solid rgba(247,111,142,0.22);
    }

    .kpi-label {
        font-size: 0.90rem;
        color: #130303;
        margin-bottom: 0.35rem;
        font-weight: 600;
    }

    .kpi-value {
        font-size: 1.5rem;
        font-weight: 800;
        line-height: 1.2;
    }

    .kpi-value.green {
        color: #1F5E3B;
    }

    .kpi-value.gold {
        color: #A07E16;
    }

    .kpi-value.pink {
        color: #C94F6C;
    }

    /* -------------------------
       INSIGHT BLOCK
    ------------------------- */
    .insight-box {
        background: rgba(46,139,87,0.06);
        border-left: 5px solid #2E8B57;
        border-radius: 10px;
        padding: 14px 16px;
        margin: 0.5rem 0 1.25rem 0;
    }

    .insight-title {
        color: #1F5E3B;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    .insight-text {
        color: #130303;
        margin: 0;
        line-height: 1.5;
    }

    /* -------------------------
       REQUIREMENTS CARDS
    ------------------------- */
    .req-card {
        background-color: #ffffff;
        border: 1px solid rgba(46,139,87,0.15);
        border-left: 6px solid #2E8B57;
        border-radius: 12px;
        padding: 14px 16px;
        margin-bottom: 0.8rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.04);
    }

    .req-card h4 {
        margin-top: 0;
        margin-bottom: 0.45rem;
        color: #1F5E3B;
    }

    .req-list {
        margin: 0;
        padding-left: 1.1rem;
    }

    .req-list li {
        margin-bottom: 0.35rem;
        color: #130303;
    }

    /* -------------------------
       EXPANDER
    ------------------------- */
    .streamlit-expanderHeader {
        color: #1F5E3B !important;
        font-weight: 600;
    }

    /* -------------------------
       DIVIDER
    ------------------------- */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(to right, #2E8B57, #D4AF37);
        margin: 1.5rem 0;
    }

    /* -------------------------
       SPACING
    ------------------------- */
    .element-container {
        margin-bottom: 1.2rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)
# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
PAGE_CONFIG = {
    "Demographics": {
        "icon": "👥",
        "subtitle": "Customer profile structure to support segmentation, onboarding, and personalised UX.",
        "figures": [
            "fig_age_distribution",
            "fig_job_distribution",
            "fig_education_distribution",
            "fig_marital_distribution",
            "fig_age_by_job",
            "fig_education_job_matrix",
        ],
    },
    "Financial Health": {
        "icon": "💷",
        "subtitle": "Financial position and loan exposure to inform eligibility logic, affordability checks, and account features.",
        "figures": [
            "fig_balance_distribution",
            "fig_balance_by_job",
            "fig_balance_by_education",
            "fig_balance_age_band",
            "fig_loan_product_distribution",
            "fig_balance_by_loan_group",
        ],
    },
    "Customer Engagement": {
        "icon": "📞",
        "subtitle": "Campaign response and behavioural signals to guide CRM logic, nudges, and engagement strategy.",
        "figures": [
            "fig_subscription_distribution",
            "fig_campaign_vs_subscription",
            "fig_duration_vs_subscription",
            "fig_conversion_by_age",
        ],
    },
    "Spending Habits": {
        "icon": "🛒",
        "subtitle": "Transaction behaviour and value patterns to inform budgeting tools, alerts, and digital payment UX.",
        "figures": [
            "fig_spending_by_category",
            "fig_avg_spending_by_category",
            "fig_payment_method_donut",
            "fig_transaction_channel_donut",
            "fig_transaction_amount_ecdf",
            "fig_top_items_by_category",
            "fig_customer_spend_pareto",
        ],
    },
    "Fraud Analysis": {
        "icon": "🛡️",
        "subtitle": "Fraud risk signals to support transaction monitoring, step-up authentication, and fraud-response workflows.",
        "figures": [
            "fig_fraud_overview",
            "fig_fraud_amount_box",
            "fig_fraud_rate_by_amount_band",
            "fig_fraud_by_category",
            "fig_fraud_pareto",
            "fig_fraud_by_customer_activity",
        ],
    },
    "Requirements Summary": {
        "icon": "📋",
        "subtitle": "Consolidated functional and non-functional requirements derived from the analytics.",
        "figures": [],
    },
}

REQUIREMENT_HINTS = {
    "Demographics": [
        "Customer distribution is heavily concentrated in working-age and workforce segments, supporting segmentation-driven UX and financial features.",
        "Occupation and education patterns indicate the need for tailored financial guidance based on income stability, career stage, and financial literacy.",
        "Age variation across occupations supports differentiated experiences (e.g., students vs retirees).",
        "Marital status distribution supports household-level financial features such as joint accounts and family budgeting.",
    ],
    "Financial Health": [
        "The skewed balance distribution supports personalised financial health indicators rather than one-size-fits-all advice.",
        "Negative and zero-balance customers indicate a need for overdraft warnings, low-balance alerts, and budgeting support.",
        "Balance differences by age, occupation, education, and loan exposure support segment-aware financial guidance.",
        "Lower balances among personal-loan customers support loan-sensitive affordability cues and repayment support features.",
    ],
    "Customer Engagement": [
        "Low overall conversion rates support improving engagement strategies rather than increasing contact volume.",
        "Call duration strongly influences conversion, supporting quality-driven interaction design.",
        "Minimal difference in contact frequency suggests reducing excessive or repetitive customer outreach.",
        "Significant variation in conversion by age supports targeted campaign strategies for different demographic groups.",
    ],
    "Spending Habits": [
        "Highly skewed spending supports category-level budgeting, high-value transaction alerts, and outlier-aware analytics.",
        "The gap between mean and median transaction values indicates the need to distinguish everyday spending from major purchases.",
        "Balanced payment method and channel usage supports consistent UX across card, cash, digital wallet, online, in-store, and mobile journeys.",
        "Customer spend concentration supports premium support, loyalty features, and personalised insights for high-value customers.",
    ],
    "Fraud Analysis": [
        "The low fraud rate and strong class imbalance require precision-focused fraud detection to avoid excessive false positives.",
        "Higher fraud values support transaction amount as a key input into fraud risk scoring.",
        "High-risk categories such as Leisure and Travel support category-aware transaction monitoring.",
        "High-risk amount bands support step-up authentication for unusually large or suspicious payments.",
        "Fraud variation by customer activity supports behaviour-aware monitoring rather than static rules only.",
],
}

KEY_INSIGHTS = {
    "Demographics": {
        "title": "Key Insight",
        "text": (
            "The customer base is dominated by working-age individuals (30–44), with a median age of 39. "
            "Occupational distribution is concentrated in blue-collar, management, and technical roles, "
            "which together account for nearly 60% of customers. Education levels are primarily secondary "
            "(51.3%) and tertiary (29.4%), while most customers are married (60.2%). "
            "Age varies meaningfully across occupations, with students forming the youngest segment and "
            "retired individuals the oldest. These patterns indicate a workforce-driven customer base "
            "with clear demographic segmentation opportunities for personalised financial services."
        ),
    },
        "Financial Health": {
        "title": "Key Insight",
        "text": (
            "Customer balances are highly uneven, with a mean balance of £1,171.55 but a much lower median "
            "of £385.28, indicating a positively skewed distribution shaped by a smaller number of high-balance "
            "customers. Around 8.3% of customers have negative balances and 7.8% have zero balances, showing a "
            "clear need for overdraft warnings and financial health support. Balance levels also vary by age, "
            "occupation, education, and loan exposure: older customers, retired customers, tertiary-educated "
            "customers, and customers with no loans tend to hold higher median balances, while customers with "
            "personal loans show the lowest median balances."
        ),
    },
    "Customer Engagement": {
        "title": "Key Insight",
        "text": (
            "Customer conversion is low at 11.7%, with the majority of customers not subscribing (88.3%). "
            "Campaign contact frequency shows minimal difference between groups, indicating that increased contact "
            "does not significantly improve outcomes. In contrast, call duration is a strong differentiator, with "
            "subscribed customers having a much higher median duration (426 seconds vs 164 seconds). "
            "Conversion also varies significantly by age, with the highest rates among older customers (65+) "
            "and younger customers (18–24), and the lowest among mid-age groups (35–54). "
            "This suggests that engagement quality and customer segment targeting are more important than contact volume."
        ),
    },
    "Spending Habits": {
        "title": "Key Insight",
        "text": (
            "Spending is highly skewed, with Shopping accounting for 89.4% of total spend, largely driven "
            "by high-value purchases such as cars. Although the mean transaction value is £1,977.11, the "
            "median is only £68.73, showing that most transactions are relatively low value while a small "
            "number of large transactions heavily influence total spend. Payment methods and channels are "
            "evenly distributed, with Digital Wallets, Credit Cards, Cash, and Debit Cards all close to 25%, "
            "and In-store, Online, and Mobile App transactions each around one-third. Customer spending is "
            "also concentrated, with the top 20% of customers generating 55.0% of total spend."
        ),
    },
    "Fraud Analysis": {
        "title": "Key Insight",
        "text": (
            "Fraud is rare but highly significant, representing only 1.21% of transactions, creating a strong "
            "class imbalance of roughly 1 fraud case for every 82 non-fraud transactions. Fraudulent transactions "
            "have a much higher median value (£274.49) than non-fraud transactions (£22.88), showing that fraud risk "
            "is strongly linked to transaction amount. Risk also varies sharply by category and amount band, with "
            "Leisure (95.0%) and Travel (79.4%) showing the highest fraud rates, and transactions between £500 and "
            "£1,000 reaching a 95.8% fraud rate. This supports a risk-scored fraud system using amount, category, "
            "and customer activity patterns to trigger real-time alerts and step-up authentication."
        ),
    },
}

FUNCTIONAL_REQUIREMENTS = [
    # --- DEMOGRAPHICS-DRIVEN FEATURES ---
    "The app shall segment customers based on age, occupation, education, and marital status to enable personalised experiences.",
    "The app shall tailor dashboard content and financial insights based on customer demographic segments.",
    "The app shall provide occupation-aware financial guidance reflecting income patterns and financial behaviour.",
    "The app shall provide education-level-aware financial guidance to support varying levels of financial literacy.",
    "The app shall support differentiated user journeys for distinct groups such as students, working professionals, and retirees.",
    "The app shall provide household-level features such as joint account management and shared budgeting for married users.",
    "The app shall provide personalised financial health indicators based on balance, age, occupation, education, and loan exposure.",
    "The app shall detect negative and zero account balances and provide low-balance or overdraft warnings.",
    "The app shall provide affordability-aware guidance for customers with loan exposure.",
    "The app shall distinguish between customers with no loans, housing loans, personal loans, and both loan types when generating financial insights.",
    "The app shall provide repayment support and financial guidance for customers with personal loans.",
    "The app shall provide savings nudges for customers with low or irregular balances.",
    # --- CUSTOMER ENGAGEMENT FEATURES ---
    "The app shall prioritise high-quality customer interactions over increasing contact frequency.",
    "The app shall use behavioural indicators such as call duration to inform engagement strategies.",
    "The app shall personalise campaign targeting based on customer demographic segments such as age.",
    "The app shall reduce unnecessary or repeated customer contact to avoid engagement fatigue.",
    "The app shall identify high-conversion customer segments and prioritise them in campaign strategies.",
    "The app shall provide insights into campaign performance, including conversion rates and engagement metrics.",
    # --- SPENDING HABITS FEATURES ---
    "The app shall provide category-level spending summaries and budgeting tools.",
    "The app shall distinguish everyday transactions from high-value purchases in spending insights.",
    "The app shall trigger alerts for unusually large or outlier transactions.",
    "The app shall provide transaction insights across payment methods including digital wallet, credit card, debit card, and cash.",
    "The app shall provide channel-based spending summaries across online, in-store, and mobile app transactions.",
    "The app shall identify high-value customers based on spending concentration and support loyalty or premium service features.",
    "The app shall provide item-level or merchant-level spending breakdowns for major spending categories.",
    # --- FRAUD ANALYSIS FEATURES ---
    "The app shall calculate transaction risk scores using transaction amount, category, and customer activity patterns.",
    "The app shall trigger real-time fraud alerts for elevated-risk transactions.",
    "The app shall support step-up authentication for suspicious or high-risk transactions.",
    "The app shall apply category-aware fraud monitoring for high-risk transaction categories such as Leisure and Travel.",
    "The app shall apply amount-band-based fraud rules for high-risk transaction values.",
    "The app shall provide explainable fraud notifications that indicate why a transaction was flagged.",
    "The app shall allow users to confirm, reject, or report suspicious transactions.",
]

NON_FUNCTIONAL_REQUIREMENTS = [
    # --- DEMOGRAPHICS SYSTEM QUALITY ---
    "The system shall support efficient segmentation processing for large and diverse customer populations.",
    "The application shall maintain accessibility across age groups, including older users with simplified interface options.",
    "The system shall present demographic insights clearly to support interpretability and decision-making.",
    "The application shall ensure consistent performance when rendering multi-dimensional demographic visualisations.",
    # --- FINANCIAL HEALTH SYSTEM QUALITY ---
    "The system shall calculate financial health indicators consistently across different demographic and loan segments.",
    "The application shall present skewed balance distributions using clear visual methods such as percentiles, medians, and zoomed views.",
    "The system shall process balance and loan indicators efficiently to support timely financial alerts.",
    "The application shall communicate financial risk indicators clearly without causing unnecessary user anxiety.",
    # --- ENGAGEMENT SYSTEM QUALITY ---
    "The system shall process customer interaction data efficiently to support timely engagement decisions.",
    "The application shall present engagement metrics clearly to support interpretability and campaign optimisation.",
    "The system shall maintain consistency and accuracy when tracking conversion and engagement behaviour.",
    "The application shall minimise unnecessary notifications or contact attempts to preserve user experience quality.",
    # --- SPENDING HABITS SYSTEM QUALITY ---
    "The system shall handle skewed transaction distributions using robust summary statistics such as medians, percentiles, and ECDFs.",
    "The application shall render large transaction datasets efficiently without reducing visual clarity.",
    "The system shall maintain consistent user experience across different transaction channels and payment methods.",
    "The application shall present high-value transaction insights clearly without obscuring everyday spending behaviour.",
    # --- FRAUD ANALYSIS SYSTEM QUALITY ---
    "The system shall process fraud-risk evaluation with low latency to support near-real-time alerts.",
    "The system shall prioritise precision in fraud detection to reduce false positives and unnecessary customer friction.",
    "The system shall handle highly imbalanced fraud datasets using appropriate evaluation and monitoring methods.",
    "The application shall communicate fraud warnings clearly and urgently without overwhelming users.",
    "The system shall scale to high-volume transaction monitoring workloads.",
]

PRIORITY_FEATURES = [
    ("High", "Demographic-based personalisation engine"),
    ("Medium", "Occupation-aware financial insights"),
    ("Medium", "Education-based financial guidance"),
    ("Medium", "Household and joint account features"),
    ("High", "Low-balance and overdraft warnings"),
    ("High", "Loan-aware affordability support"),
    ("Medium", "Personalised financial health score"),
    ("Medium", "Savings nudges for low-balance customers"),
    ("High", "Conversion-driven engagement optimisation"),
    ("High", "Call-quality (duration-based) engagement insights"),
    ("Medium", "Age-targeted campaign personalisation"),
    ("Medium", "Contact frequency optimisation to reduce fatigue"),
    ("High", "Category-level budgeting and spending summaries"),
    ("High", "High-value transaction alerts"),
    ("Medium", "Payment method and channel-based insights"),
    ("Medium", "Premium support for high-value customers"),
    ("High", "Risk-scored fraud detection and real-time alerts"),
    ("High", "Step-up authentication for high-risk transactions"),
    ("High", "Explainable fraud notifications"),
    ("Medium", "Category-aware fraud monitoring"),
    ("Medium", "Amount-band fraud risk rules"),
]


# ---------------------------------------------------
# LOADERS
# ---------------------------------------------------
@st.cache_resource
def load_figures(path: str):
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(
            f"Could not find {file_path}. Run the notebook figure export cell first."
        )
    with file_path.open("rb") as f:
        return pickle.load(f)


@st.cache_resource
def load_data(data_dir: str):
    data_path = Path(data_dir)

    if not data_path.exists():
        raise FileNotFoundError(
            f"Could not find {data_path}. Run the notebook data export cell first."
        )

    df_path = data_path / "df.csv"
    sp_df_path = data_path / "sp_df.csv"
    bs_df_path = data_path / "bs_df.csv"

    missing = [p.name for p in [df_path, sp_df_path, bs_df_path] if not p.exists()]
    if missing:
        raise FileNotFoundError(
            f"Missing exported data files: {', '.join(missing)}"
        )

    return {
        "df": pd.read_csv(df_path),
        "sp_df": pd.read_csv(sp_df_path),
        "bs_df": pd.read_csv(bs_df_path),
    }


# ---------------------------------------------------
# FIGURE HELPERS
# ---------------------------------------------------
def get_figure_title(fig_obj, fallback_name: str) -> str:
    try:
        if isinstance(fig_obj, go.Figure):
            title = fig_obj.layout.title.text
            return title if title else fallback_name

        if isinstance(fig_obj, matplotlib.figure.Figure):
            if getattr(fig_obj, "_suptitle", None):
                return fig_obj._suptitle.get_text()
            if fig_obj.axes:
                ax_title = fig_obj.axes[0].get_title()
                if ax_title:
                    return ax_title
    except Exception:
        pass

    return fallback_name.replace("_", " ").title()


def enforce_plotly_style(fig: go.Figure) -> go.Figure:
    fig = go.Figure(fig)

    fig.update_layout(
        font=dict(color=COFFEE_BEAN),
        title_font=dict(color=COFFEE_BEAN),
        paper_bgcolor="white",
        plot_bgcolor="white",
        legend=dict(
            font=dict(color=COFFEE_BEAN),
            title=dict(font=dict(color=COFFEE_BEAN)),
            bgcolor="rgba(255,255,255,0.85)"
        )
    )

    fig.update_xaxes(
        color=COFFEE_BEAN,
        title_font=dict(color=COFFEE_BEAN),
        tickfont=dict(color=COFFEE_BEAN),
    )

    fig.update_yaxes(
        color=COFFEE_BEAN,
        title_font=dict(color=COFFEE_BEAN),
        tickfont=dict(color=COFFEE_BEAN),
    )

    if fig.layout.annotations:
        for ann in fig.layout.annotations:
            if ann.font is None:
                ann.font = dict(color=COFFEE_BEAN)
            else:
                ann.font.color = COFFEE_BEAN

    for trace in fig.data:
        if hasattr(trace, "textfont") and trace.textfont is not None:
            trace.textfont = dict(color=COFFEE_BEAN)

    return fig


def render_kpi_card(label: str, value: str, tone: str = "green"):
    st.markdown(
        f"""
        <div class="kpi-card {tone}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value {tone}">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_insight_block(title: str, text: str):
    st.markdown(
        f"""
        <div class="insight-box">
            <div class="insight-title">{title}</div>
            <p class="insight-text">{text}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_req_card(title: str, items: list[str]):
    lis = "".join([f"<li>{item}</li>" for item in items])
    st.markdown(
        f"""
        <div class="req-card">
            <h4>{title}</h4>
            <ul class="req-list">{lis}</ul>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_figure(fig_name: str, figures: dict):
    fig_obj = figures.get(fig_name)

    if fig_obj is None:
        st.warning(f"{fig_name} was not found in the exported figure file.")
        return

    title = get_figure_title(fig_obj, fig_name)
    st.markdown(f"#### {title}")

    if isinstance(fig_obj, go.Figure):
        fig_obj = enforce_plotly_style(fig_obj)
        st.plotly_chart(fig_obj, use_container_width=True)
    elif isinstance(fig_obj, matplotlib.figure.Figure):
        st.pyplot(fig_obj)
    else:
        st.warning(f"{fig_name} is not a supported figure type: {type(fig_obj).__name__}")


# ---------------------------------------------------
# METRIC HELPERS
# ---------------------------------------------------
def render_metric_row(page_name: str, data: dict):
    df = data["df"]
    sp_df = data["sp_df"]
    bs_df = data["bs_df"]

    col1, col2, col3, col4 = st.columns(4)

    if page_name == "Demographics":
        with col1:
            render_kpi_card("Customers", f"{len(df):,}", "green")
        with col2:
            render_kpi_card("Average Age", f"{df['age'].mean():.1f}", "gold")
        with col3:
            render_kpi_card("Most Common Job", str(df["job"].mode().iloc[0]).title(), "green")
        with col4:
            render_kpi_card("Top Education", str(df["education"].mode().iloc[0]).title(), "gold")

    elif page_name == "Financial Health":
        with col1:
            render_kpi_card("Average Balance", f"£{df['balance'].mean():,.0f}", "green")
        with col2:
            render_kpi_card("Median Balance", f"£{df['balance'].median():,.0f}", "gold")
        with col3:
            render_kpi_card("Housing Loan %", f"{(df['housing'].eq('yes').mean() * 100):.1f}%", "gold")
        with col4:
            render_kpi_card("Personal Loan %", f"{(df['loan'].eq('yes').mean() * 100):.1f}%", "gold")

    elif page_name == "Customer Engagement":
        conversion_rate = (df["y"].eq("yes").mean()) * 100
        with col1:
            render_kpi_card("Conversion Rate", f"{conversion_rate:.2f}%", "green")
        with col2:
            render_kpi_card("Average Call Duration", f"{df['duration'].mean():.0f}s", "gold")
        with col3:
            render_kpi_card("Average Contacts", f"{df['campaign'].mean():.1f}", "gold")
        with col4:
            render_kpi_card("Previously Contacted %", f"{(df['previous'].gt(0).mean() * 100):.1f}%", "green")

    elif page_name == "Spending Habits":
        with col1:
            render_kpi_card("Transactions", f"{len(sp_df):,}", "green")
        with col2:
            render_kpi_card("Total Spend", f"£{sp_df['Total Spent'].sum():,.0f}", "green")
        with col3:
            render_kpi_card("Average Transaction", f"£{sp_df['Total Spent'].mean():.2f}", "gold")
        with col4:
            render_kpi_card("Top Category", str(sp_df["Category"].mode().iloc[0]), "gold")

    elif page_name == "Fraud Analysis":
        total_tx = len(bs_df)
        fraud_tx = int(bs_df["fraud"].sum())
        fraud_rate = (fraud_tx / total_tx) * 100
        fraud_value = bs_df.loc[bs_df["fraud"] == 1, "amount"].sum()

        with col1:
            render_kpi_card("Transactions", f"{total_tx:,}", "gold")
        with col2:
            render_kpi_card("Fraud Cases", f"{fraud_tx:,}", "pink")
        with col3:
            render_kpi_card("Fraud Rate", f"{fraud_rate:.3f}%", "pink")
        with col4:
            render_kpi_card("Fraud Value", f"£{fraud_value:,.0f}", "pink")

    elif page_name == "Requirements Summary":
        conversion_rate = (df["y"].eq("yes").mean()) * 100
        fraud_rate = (int(bs_df["fraud"].sum()) / len(bs_df)) * 100
        with col1:
            render_kpi_card("Functional Reqs", f"{len(FUNCTIONAL_REQUIREMENTS)}", "green")
        with col2:
            render_kpi_card("Non-Functional Reqs", f"{len(NON_FUNCTIONAL_REQUIREMENTS)}", "gold")
        with col3:
            render_kpi_card("Conversion Rate", f"{conversion_rate:.2f}%", "green")
        with col4:
            render_kpi_card("Fraud Rate", f"{fraud_rate:.3f}%", "pink")


# ---------------------------------------------------
# PAGE RENDERERS
# ---------------------------------------------------
def render_page(page_name: str):
    st.title(page_name)
    st.caption(PAGE_CONFIG[page_name]["subtitle"])

    render_metric_row(page_name, st.session_state["data"])
    st.markdown(" ")

    insight = KEY_INSIGHTS[page_name]
    render_insight_block(insight["title"], insight["text"])

    st.markdown("---")

    with st.expander("Requirement implications", expanded=True):
        for item in REQUIREMENT_HINTS[page_name]:
            st.write(f"• {item}")

    st.subheader("Insights")
    figures = st.session_state["figures"]
    figure_names = PAGE_CONFIG[page_name]["figures"]

    for i in range(0, len(figure_names), 2):
        cols = st.columns(2)
        for col, fig_name in zip(cols, figure_names[i:i + 2]):
            with col:
                render_figure(fig_name, figures)


def requirements_summary_page():
    st.title("Requirements Summary")
    st.caption(PAGE_CONFIG["Requirements Summary"]["subtitle"])

    render_metric_row("Requirements Summary", st.session_state["data"])
    st.markdown(" ")

    render_insight_block(
        "Key Insight",
        "Across demographics, financial health, engagement, spending, and fraud patterns, "
        "the analytics support a banking app that is personalised, risk-aware, behaviour-driven, "
        "and designed for both customer usability and operational reliability."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        render_req_card("Functional Requirements", FUNCTIONAL_REQUIREMENTS)

    with col2:
        render_req_card("Non-Functional Requirements", NON_FUNCTIONAL_REQUIREMENTS)

    st.subheader("Priority Features")
    priority_df = pd.DataFrame(PRIORITY_FEATURES, columns=["Priority", "Feature"])
    st.dataframe(priority_df, use_container_width=True, hide_index=True)

    st.subheader("Requirements Rationale by Section")
    rationale_rows = [
        ["Demographics", "Supports segmentation, onboarding personalisation, and targeted UX flows."],
        ["Financial Health", "Supports affordability logic, account insights, and loan-aware guidance."],
        ["Customer Engagement", "Supports smarter outreach, reduced contact fatigue, and improved conversion design."],
        ["Spending Habits", "Supports budgeting tools, transaction summaries, and premium-value customer support."],
        ["Fraud Analysis", "Supports real-time fraud alerts, risk scoring, and step-up authentication."],
    ]
    rationale_df = pd.DataFrame(rationale_rows, columns=["Section", "Why it matters"])
    st.dataframe(rationale_df, use_container_width=True, hide_index=True)


# ---------------------------------------------------
# PAGE FUNCTIONS
# ---------------------------------------------------
def demographics_page():
    render_page("Demographics")


def financial_health_page():
    render_page("Financial Health")


def customer_engagement_page():
    render_page("Customer Engagement")


def spending_habits_page():
    render_page("Spending Habits")


def fraud_analysis_page():
    render_page("Fraud Analysis")


# ---------------------------------------------------
# MAIN
# ---------------------------------------------------
def main():
    st.session_state["figures"] = load_figures(str(FIGURE_FILE))
    st.session_state["data"] = load_data(str(DATA_DIR))

    pages = [
        st.Page(demographics_page, title="Demographics", icon="👥", default=True),
        st.Page(financial_health_page, title="Financial Health", icon="💷"),
        st.Page(customer_engagement_page, title="Customer Engagement", icon="📞"),
        st.Page(spending_habits_page, title="Spending Habits", icon="🛒"),
        st.Page(fraud_analysis_page, title="Fraud Analysis", icon="🛡️"),
        st.Page(requirements_summary_page, title="Requirements Summary", icon="📋"),
    ]

    pg = st.navigation(pages, position="top")
    pg.run()


if __name__ == "__main__":
    main()