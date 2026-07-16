import pandas as pd
import plotly.express as px
import streamlit as st

@st.cache_data
def load_data():
    return pd.read_csv("users.csv")


data = load_data()


# import streamlit as st

# st.set_page_config(page_title="Clair Limit Optimizer")

# st.title("💳 Clair Advance Limit Optimizer")

# income = st.number_input(
#     "Monthly Income",
#     min_value=1000,
#     max_value=10000,
#     value=5000
# )

# tenure = st.slider(
#     "Account Tenure (months)",
#     1,
#     36,
#     12
# )

# repayment_score = st.slider(
#     "Repayment Score",
#     50,
#     100,
#     90
# )

# current_limit = st.selectbox(
#     "Current Advance Limit",
#     [50, 75, 100, 125, 150]
# )

# if st.button("Calculate Recommendation"):

#     new_limit = current_limit

#     if repayment_score > 90:
#         new_limit += 50

#     if tenure > 6:
#         new_limit += 25

#     if income > 4000:
#         new_limit += 25

#     st.success(
#         f"Recommended Advance Limit: ${new_limit}"
#     )

#     st.write("Expected Impact:")
#     st.write("- Retention: +8%")
#     st.write("- Engagement: +10%")
#     st.write("- Risk Increase: +0.5%")

# iteration 2 

import streamlit as st

st.set_page_config(
    page_title="Clair Advance Limit Optimizer",
    page_icon="💳",
    layout="wide",
)

st.title("💳 Clair Advance Limit Optimizer")

st.write(
    """
    This product data science prototype recommends an earned wage advance limit
    while balancing user engagement, retention, and repayment risk.
    """
)

st.divider()

st.subheader("Enter User Information")

left_column, right_column = st.columns(2)

with left_column:
    monthly_income = st.number_input(
        "Monthly Income ($)",
        min_value=1000,
        max_value=15000,
        value=4500,
        step=100,
    )

    tenure_months = st.slider(
        "Account Tenure (Months)",
        min_value=1,
        max_value=36,
        value=8,
    )

    current_limit = st.selectbox(
        "Current Advance Limit ($)",
        options=[50, 75, 100, 125, 150, 200],
        index=2,
    )

with right_column:
    repayment_score = st.slider(
        "Repayment Score",
        min_value=50,
        max_value=100,
        value=90,
    )

    missed_repayments = st.selectbox(
        "Missed Repayments in the Last 90 Days",
        options=[0, 1, 2, 3],
        index=0,
    )

calculate_button = st.button(
    "Calculate Recommended Limit",
    type="primary",
)

if calculate_button:
    recommended_limit = current_limit
    reasons = []

    if repayment_score >= 90:
        recommended_limit += 50
        reasons.append("Excellent repayment history")
    elif repayment_score >= 80:
        recommended_limit += 25
        reasons.append("Strong repayment history")
    else:
        reasons.append("Repayment score requires a conservative limit")

    if tenure_months >= 12:
        recommended_limit += 25
        reasons.append("Established account tenure")
    elif tenure_months >= 6:
        recommended_limit += 10
        reasons.append("Consistent account usage")

    if monthly_income >= 5000:
        recommended_limit += 25
        reasons.append("Strong monthly income")
    elif monthly_income >= 3500:
        recommended_limit += 10
        reasons.append("Stable monthly income")

    if missed_repayments >= 2:
        recommended_limit -= 50
        reasons.append("Limit reduced because of multiple missed repayments")
    elif missed_repayments == 1:
        recommended_limit -= 25
        reasons.append("Conservative adjustment because of a missed repayment")

    recommended_limit = max(
        50,
        min(recommended_limit, 300),
    )

    limit_change = recommended_limit - current_limit

    if missed_repayments >= 2 or repayment_score < 70:
        risk_level = "High"
        risk_change = 1.8
    elif missed_repayments == 1 or repayment_score < 85:
        risk_level = "Medium"
        risk_change = 0.7
    else:
        risk_level = "Low"
        risk_change = 0.2

    retention_lift = max(
        0,
        min(12, limit_change / 10),
    )

    st.divider()
    st.subheader("Recommendation")

    metric_one, metric_two, metric_three = st.columns(3)

    metric_one.metric(
        "Recommended Limit",
        f"${recommended_limit}",
        f"${limit_change:+}",
    )

    metric_two.metric(
        "Estimated Retention Lift",
        f"{retention_lift:.1f}%",
    )

    metric_three.metric(
        "Risk Segment",
        risk_level,
    )

    st.write("### Why this recommendation was made")

    for reason in reasons:
        st.write(f"✅ {reason}")

    st.info(
        f"Estimated repayment-risk increase: "
        f"{risk_change:.1f} percentage points."
    )

    if risk_level == "High":
        st.warning(
            "Recommendation: Do not increase the user's limit until "
            "repayment behavior improves."
        )
    elif risk_level == "Medium":
        st.warning(
            "Recommendation: Test only a small limit increase and monitor "
            "missed repayment rates."
        )
    else:
        st.success(
            "Recommendation: User is eligible for a controlled limit increase."
        )



st.divider()

st.divider()
st.subheader("Product Opportunity")

metric_one, metric_two, metric_three, metric_four = st.columns(4)

metric_one.metric(
    "Users Analyzed",
    f"{len(data):,}",
)

metric_two.metric(
    "Eligible Users",
    "42%",
)

metric_three.metric(
    "Projected D30 Retention",
    "+8.1%",
)

metric_four.metric(
    "Projected Risk Increase",
    "+0.5 pp",
)

st.caption(
    "Product impact estimates are simulated for portfolio demonstration."
)

limit_distribution = (
    data.groupby("current_limit")
    .size()
    .reset_index(name="number_of_users")
)

limit_chart = px.bar(
    limit_distribution,
    x="current_limit",
    y="number_of_users",
    title="Current Advance Limit Distribution",
    labels={
        "current_limit": "Current Advance Limit ($)",
        "number_of_users": "Number of Users",
    },
)

st.plotly_chart(
    limit_chart,
    use_container_width=True,
)

#second chart - 
data["repayment_segment"] = pd.cut(
    data["repayment_score"],
    bins=[49, 69, 79, 89, 100],
    labels=[
        "High Risk",
        "Moderate Risk",
        "Good",
        "Excellent",
    ],
)

retention_by_segment = (
    data.groupby(
        "repayment_segment",
        observed=False,
    )["retained_30d"]
    .mean()
    .mul(100)
    .reset_index()
)

retention_chart = px.bar(
    retention_by_segment,
    x="repayment_segment",
    y="retained_30d",
    title="30-Day Retention by Repayment Segment",
    labels={
        "repayment_segment": "Repayment Segment",
        "retained_30d": "Retention Rate (%)",
    },
)

st.plotly_chart(
    retention_chart,
    use_container_width=True,
)

st.subheader("Proposed A/B Test")

st.write(
    """
    **Control group:** Keep the existing advance limit.

    **Treatment group:** Apply the recommended advance limit.

    **Primary metric:** 30-day user retention.

    **Secondary metrics:** Advance utilization, repeat usage, and advances per user.

    **Guardrail metrics:** Missed repayment rate, default rate, charge-offs,
    and customer support contacts.
    """
)

st.success(
    """
    Success criteria: Increase 30-day retention by at least 5% while keeping
    the missed repayment-rate increase below 0.5 percentage points.
    """
)

st.caption(
    "This prototype uses simulated rules and impact estimates for portfolio purposes."
)