# Clair Advance Limit Optimizer

A Product Data Science prototype that recommends personalized earned wage
advance limits while balancing retention, engagement, and repayment risk.

## Product Problem

Increasing advance limits may improve retention and product usage, but it can
also increase missed repayments and credit losses.

## Solution

The application uses account tenure, income, repayment score, missed
repayments, and current advance limits to recommend a new limit.

## Experiment Design

The proposed A/B test compares:

- Control: Existing advance limit
- Treatment: Recommended advance limit

Primary metric:

- 30-day retention

Guardrail metrics:

- Missed repayment rate
- Default rate
- Charge-offs
- Customer-support contacts

## Tools

- Python
- Pandas
- Streamlit
- Plotly

## Disclaimer

The dataset and product-impact estimates are synthetic and created for
portfolio demonstration.