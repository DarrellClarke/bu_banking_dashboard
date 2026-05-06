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

    .stApp {
        background-color: #FFFFFF;
        color: #130303;
    }

    html, body, [class*="css"] {
        color: #130303;
        font-family: "Segoe UI", sans-serif;
    }

    header,
    [data-testid="stHeader"],
    .stAppToolbar {
        background-color: #2E8B57 !important;
        border-bottom: 4px solid #D4AF37 !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);
    }

    [data-testid="stTopNav"] {
        background-color: #2E8B57 !important;
    }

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

    [data-testid="stTopNavLink"] p,
    [data-testid="stTopNavLink"] span,
    [data-testid="stTopNavLink"] div {
        color: #D4AF37 !important;
        font-weight: 700 !important;
        font-size: 1.08rem !important;
    }

    [data-testid="stTopNavLink"] [data-testid="stIconEmoji"] {
        color: #D4AF37 !important;
        font-size: 1.08rem !important;
    }

    [data-testid="stTopNavLink"]:hover {
        background-color: rgba(255, 255, 255, 0.14) !important;
    }

    [data-testid="stTopNavLink"]:hover p,
    [data-testid="stTopNavLink"]:hover span,
    [data-testid="stTopNavLink"]:hover div,
    [data-testid="stTopNavLink"]:hover [data-testid="stIconEmoji"] {
        color: #FFFFFF !important;
    }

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

    .st-emotion-cache-14vh5up,
    .st-emotion-cache-1j22a0y {
        background-color: #2E8B57 !important;
    }

    h1 {
        color: #1F5E3B !important;
        border-bottom: 3px solid #D4AF37;
        padding-bottom: 0.3rem;
        margin-bottom: 1rem;
    }

    h2, h3 {
        color: #1F5E3B !important;
    }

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

    .streamlit-expanderHeader {
        color: #1F5E3B !important;
        font-weight: 600;
    }

    hr {
        border: none;
        height: 2px;
        background: linear-gradient(to right, #2E8B57, #D4AF37);
        margin: 1.5rem 0;
    }

    .element-container {
        margin-bottom: 1.2rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
PAGE_CONFIG = {
    "Demographics": {
        "icon": "👥",
        "subtitle": "Customer profile analysis used to inform segmentation, accessibility, onboarding, and personalisation requirements before app development.",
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
        "subtitle": "Balance and loan analysis used to inform account summaries, low-balance alerts, savings nudges, and affordability-aware features.",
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
        "subtitle": "Engagement analysis used to inform notification strategy, support journeys, and user interaction design.",
        "figures": [
            "fig_subscription_distribution",
            "fig_campaign_vs_subscription",
            "fig_duration_vs_subscription",
            "fig_conversion_by_age",
        ],
    },
    "Spending Habits": {
        "icon": "🛒",
        "subtitle": "Transaction behaviour analysis used to inform spending insights, category summaries, transaction filtering, and high-value alerts.",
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
        "subtitle": "Fraud-risk analysis used to inform card controls, suspicious activity alerts, risk scoring, and step-up authentication requirements.",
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
        "subtitle": "Prioritised functional and non-functional requirements derived from the pre-development analytics phase.",
        "figures": [],
    },
}


REQUIREMENT_HINTS = {
    "Demographics": [
        "The demographic analysis supports segmentation requirements by showing clear differences across age, occupation, education, and marital status.",
        "The age distribution supports accessibility and onboarding requirements, ensuring the interface remains clear for both younger and older users.",
        "Occupation and education patterns support future personalisation requirements, including tailored financial guidance and financial-literacy-aware content.",
        "Marital status distribution supports potential household finance requirements, such as joint account management or shared budgeting.",
    ],
    "Financial Health": [
        "The skewed balance distribution supports the need for personalised financial health indicators rather than simple average-based advice.",
        "Negative and zero balances support requirements for low-balance alerts, overdraft-style warnings, and budgeting support.",
        "Balance variation by age, occupation, education, and loan exposure supports segment-aware financial guidance.",
        "Loan exposure supports affordability-aware features, repayment support, credit-health information, and savings nudges.",
    ],
    "Customer Engagement": [
        "Low conversion rates suggest the app should prioritise relevant, targeted communication rather than excessive notifications.",
        "The limited value of repeated contact supports requirements for notification controls and reduced engagement fatigue.",
        "Engagement quality supports the inclusion of clear support journeys, FAQs, and chatbot assistance.",
        "Variation by age supports future personalisation of messages, prompts, and support content.",
    ],
    "Spending Habits": [
        "Highly skewed spending supports category-level budgeting, spending insights, and outlier-aware transaction analytics.",
        "The gap between mean and median transaction values supports separating everyday spending from major purchases.",
        "Payment method and channel variation supports consistent transaction journeys across card, online, mobile, and in-store payments.",
        "Customer spend concentration supports merchant-level breakdowns, high-value transaction alerts, and loyalty or premium-service requirements.",
    ],
    "Fraud Analysis": [
        "The low fraud rate and strong class imbalance support precision-focused fraud monitoring to reduce false positives.",
        "Higher fraud transaction values support amount-based risk scoring and high-value payment checks.",
        "Category and amount-band variation support category-aware and value-aware fraud rules.",
        "Fraud findings support requirements for suspicious activity alerts, card freezing, explainable warnings, and step-up authentication.",
    ],
}


KEY_INSIGHTS = {
    "Demographics": {
        "title": "Key Requirement Insight",
        "text": (
            "The demographic analysis identified a customer base dominated by working-age individuals, with clear variation by occupation, education, and marital status. "
            "Before app development, these findings supported requirements for accessible onboarding, customer segmentation, and future personalisation. "
            "Although demographic features were not the highest-priority requirements, they provided useful evidence for designing an app that could adapt to different customer groups, including students, working professionals, older users, and household customers."
        ),
    },
    "Financial Health": {
        "title": "Key Requirement Insight",
        "text": (
            "The financial health analysis showed that customer balances were highly uneven, with a much lower median than mean and a visible group of customers with low, zero, or negative balances. "
            "These findings supported requirements for clear account summaries, low-balance warnings, financial health indicators, savings nudges, and affordability-aware guidance. "
            "Loan exposure also provided evidence for repayment support, credit-health information, and spending-control features."
        ),
    },
    "Customer Engagement": {
        "title": "Key Requirement Insight",
        "text": (
            "The engagement analysis showed that increased contact frequency did not necessarily improve customer response, while interaction quality appeared more meaningful. "
            "Before app development, this supported requirements for targeted notifications, reduced alert fatigue, clear help journeys, and user support features such as FAQs or chatbot assistance. "
            "The findings also suggested that communication should be relevant and behaviour-driven rather than repetitive."
        ),
    },
    "Spending Habits": {
        "title": "Key Requirement Insight",
        "text": (
            "The spending analysis provided one of the strongest foundations for the app requirements. "
            "Highly skewed transaction values, category differences, and concentrated customer spending supported requirements for transaction history, spending insights, category summaries, merchant-level breakdowns, transaction filtering, and high-value transaction alerts. "
            "The spread of payment methods and channels also supported the need for a consistent experience across debit card, credit card, online, mobile, and in-store transactions."
        ),
    },
    "Fraud Analysis": {
        "title": "Key Requirement Insight",
        "text": (
            "The fraud analysis provided a strong basis for security and card-control requirements. "
            "Although fraud was rare, fraudulent transactions were higher value and varied by category and amount band. "
            "This supported requirements for transaction risk scoring, suspicious activity alerts, explainable fraud warnings, card freeze controls, and step-up authentication for unusual or high-risk payments."
        ),
    },
}


FUNCTIONAL_REQUIREMENTS = [
    "The app shall display account summaries including current balance, available balance, account type, and key account indicators.",
    "The app shall allow users to switch between current, savings, and credit accounts.",
    "The app shall provide a transaction history for each account.",
    "The app shall allow users to filter transactions by search term, date range, transaction direction, and transaction status.",
    "The app shall group transactions by date to improve readability and navigation.",
    "The app shall display transaction details including amount, merchant, category, payment type, status, and reference information.",
    "The app shall provide category-level spending summaries to help users understand where their money is going.",
    "The app shall distinguish everyday spending from unusually large or high-value transactions.",
    "The app shall trigger or display alerts for unusually large or potentially risky transactions.",
    "The app shall provide merchant-level or item-level spending breakdowns where transaction data is available.",
    "The app shall provide visual spending insights using charts, summaries, and category breakdowns.",
    "The app shall support round-up savings by allowing users to select a round-up amount and enable or disable the feature.",
    "The app shall provide savings nudges for users with low, irregular, or limited savings behaviour.",
    "The app shall provide low-balance or overdraft-style warnings when account balances fall below safe thresholds.",
    "The app shall support credit-account insights such as credit limit, available credit, minimum payment, and payment due date.",
    "The app shall allow users to set or edit card spending limits.",
    "The app shall allow users to freeze and unfreeze cards.",
    "The app shall allow users to cancel and replace a card.",
    "The app shall support secure reveal controls for sensitive card information such as CVV.",
    "The app shall calculate or display fraud-risk indicators using transaction amount, category, and behavioural context.",
    "The app shall trigger suspicious activity alerts for elevated-risk transactions.",
    "The app shall support step-up authentication or additional confirmation for suspicious or high-value transactions.",
    "The app shall provide explainable fraud notifications that indicate why a transaction may have been flagged.",
    "The app shall allow users to confirm, reject, or report suspicious transactions.",
    "The app shall provide notifications for important account, card, payment, or security events.",
    "The app shall provide support features including FAQs and chatbot-style help.",
    "The app shall allow users to transfer money between accounts or to another payee.",
    "The app shall allow users to request payments.",
    "The app shall provide scheduled payment visibility and management.",
    "The app shall generate or display account statements.",
    "The app shall provide transaction location context or map-based details where merchant location data is available.",
    "The app should personalise financial insights based on customer behaviour and account activity.",
    "The app should personalise notifications to avoid unnecessary or repetitive contact.",
    "The app should provide affordability-aware guidance where loan or credit exposure is known.",
    "The app should identify high-value customers based on spending behaviour and provide enhanced support or loyalty features.",
    "The app should support payment method and channel-based insights across card, online, mobile, and in-store transactions.",
    "The app should support future demographic-based personalisation where age, occupation, education, or household data is available.",
    "The app should support future household-level features such as joint account views and shared budgeting.",
]


NON_FUNCTIONAL_REQUIREMENTS = [
    "The system shall load account summaries and transaction data efficiently to support a responsive dashboard experience.",
    "The system shall process transaction filtering and grouping without noticeable delay for typical customer transaction histories.",
    "The system shall render spending insight charts efficiently without reducing visual clarity.",
    "The system shall evaluate fraud-risk and alert conditions with low latency to support near-real-time warnings.",
    "The system shall scale to support high-volume transaction monitoring workloads.",
    "The system shall protect sensitive card details such as CVV using reveal controls and authenticated access.",
    "The system shall ensure card actions such as freezing, unfreezing, limit changes, and replacement requests are handled securely.",
    "The system shall protect personal, account, transaction, and payment data from unauthorised access.",
    "The system shall ensure suspicious activity alerts are clear, timely, and linked to the relevant transaction.",
    "The system shall minimise exposure of sensitive information within transaction, card, and statement views.",
    "The application shall present account and transaction information clearly using readable labels, summaries, and grouped layouts.",
    "The application shall maintain a consistent user experience across current, savings, and credit account journeys.",
    "The application shall communicate financial risk indicators clearly without causing unnecessary user anxiety.",
    "The application shall communicate fraud warnings urgently without overwhelming the user.",
    "The application shall minimise unnecessary notifications to reduce alert fatigue.",
    "The application shall support accessibility across different user groups through clear typography, contrast, and simple navigation.",
    "The system shall handle skewed spending and balance distributions using robust summaries such as medians, percentiles, and category breakdowns.",
    "The application shall distinguish everyday spending from outlier purchases in visual insights.",
    "The application shall explain why a transaction, card event, or account condition may require user attention.",
    "The system shall maintain consistency and accuracy when calculating account, spending, credit, and fraud indicators.",
    "The application shall present analytical insights in a way that supports user understanding and decision-making.",
]


PRIORITY_FEATURES = [
    ("High", "Transaction history and filtering"),
    ("High", "Category-level spending insights"),
    ("High", "Account balance summaries"),
    ("High", "Low-balance and financial health warnings"),
    ("High", "Card freeze and unfreeze controls"),
    ("High", "Card spending limit controls"),
    ("High", "High-value transaction alerts"),
    ("High", "Suspicious activity and fraud alerts"),
    ("High", "Round-up savings controls"),
    ("High", "Support chatbot and FAQs"),
    ("Medium", "Payment method and channel-based insights"),
    ("Medium", "Merchant-level transaction details"),
    ("Medium", "Transaction location/map context"),
    ("Medium", "Notifications panel"),
    ("Medium", "Credit score or credit-health page"),
    ("Medium", "Statement generation"),
    ("Medium", "Scheduled payments"),
    ("Medium", "Transfer and request-payment journeys"),
    ("Medium", "Affordability-aware guidance"),
    ("Medium", "Premium support for high-value customers"),
    ("Low / Future", "Demographic personalisation"),
    ("Low / Future", "Occupation-aware financial guidance"),
    ("Low / Future", "Education-level financial guidance"),
    ("Low / Future", "Household or joint budgeting"),
    ("Low / Future", "Campaign conversion optimisation"),
    ("Low / Future", "Call-duration engagement insights"),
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
            bgcolor="rgba(255,255,255,0.85)",
        ),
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
        unsafe_allow_html=True,
    )


def render_insight_block(title: str, text: str):
    st.markdown(
        f"""
        <div class="insight-box">
            <div class="insight-title">{title}</div>
            <p class="insight-text">{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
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
        unsafe_allow_html=True,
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
        st.warning(
            f"{fig_name} is not a supported figure type: {type(fig_obj).__name__}"
        )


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
            render_kpi_card(
                "Most Common Job",
                str(df["job"].mode().iloc[0]).title(),
                "green",
            )
        with col4:
            render_kpi_card(
                "Top Education",
                str(df["education"].mode().iloc[0]).title(),
                "gold",
            )

    elif page_name == "Financial Health":
        with col1:
            render_kpi_card("Average Balance", f"£{df['balance'].mean():,.0f}", "green")
        with col2:
            render_kpi_card("Median Balance", f"£{df['balance'].median():,.0f}", "gold")
        with col3:
            render_kpi_card(
                "Housing Loan %",
                f"{(df['housing'].eq('yes').mean() * 100):.1f}%",
                "gold",
            )
        with col4:
            render_kpi_card(
                "Personal Loan %",
                f"{(df['loan'].eq('yes').mean() * 100):.1f}%",
                "gold",
            )

    elif page_name == "Customer Engagement":
        conversion_rate = df["y"].eq("yes").mean() * 100

        with col1:
            render_kpi_card("Conversion Rate", f"{conversion_rate:.2f}%", "green")
        with col2:
            render_kpi_card(
                "Average Call Duration",
                f"{df['duration'].mean():.0f}s",
                "gold",
            )
        with col3:
            render_kpi_card("Average Contacts", f"{df['campaign'].mean():.1f}", "gold")
        with col4:
            render_kpi_card(
                "Previously Contacted %",
                f"{(df['previous'].gt(0).mean() * 100):.1f}%",
                "green",
            )

    elif page_name == "Spending Habits":
        with col1:
            render_kpi_card("Transactions", f"{len(sp_df):,}", "green")
        with col2:
            render_kpi_card(
                "Total Spend",
                f"£{sp_df['Total Spent'].sum():,.0f}",
                "green",
            )
        with col3:
            render_kpi_card(
                "Median Transaction",
                f"£{sp_df['Total Spent'].median():.2f}",
                "gold",
            )
        with col4:
            render_kpi_card(
                "Top Category",
                str(sp_df["Category"].mode().iloc[0]),
                "gold",
            )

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
        fraud_rate = (int(bs_df["fraud"].sum()) / len(bs_df)) * 100

        with col1:
            render_kpi_card("Functional Reqs", f"{len(FUNCTIONAL_REQUIREMENTS)}", "green")
        with col2:
            render_kpi_card(
                "Non-Functional Reqs",
                f"{len(NON_FUNCTIONAL_REQUIREMENTS)}",
                "gold",
            )
        with col3:
            render_kpi_card("High Priority Features", "10", "green")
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
        "The pre-development analytics phase showed that the strongest requirements were linked to spending behaviour, fraud risk, and financial health. "
        "These areas provided direct evidence for transaction history, spending insights, account summaries, low-balance warnings, savings nudges, card controls, spending limits, suspicious activity alerts, and support features. "
        "Demographic and engagement findings were still useful, but were ranked as supporting evidence for accessibility, personalisation, onboarding, and notification strategy rather than as the core functional focus.",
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
        [
            "Spending Habits",
            "Strongest evidence source. Informed requirements for transaction history, filtering, category summaries, merchant details, spending insights, and high-value alerts.",
        ],
        [
            "Fraud Analysis",
            "Strong evidence source. Informed requirements for suspicious activity alerts, risk scoring, card controls, explainable warnings, and step-up authentication.",
        ],
        [
            "Financial Health",
            "Strong evidence source. Informed requirements for account summaries, low-balance warnings, savings nudges, credit information, and spending controls.",
        ],
        [
            "Customer Engagement",
            "Moderate evidence source. Informed requirements for targeted notifications, support journeys, FAQs, chatbot support, and reduced alert fatigue.",
        ],
        [
            "Demographics",
            "Supporting evidence source. Informed requirements for accessibility, onboarding, segmentation, and future personalisation.",
        ],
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