import streamlit as st
import pandas as pd
from math import pow
from datetime import datetime
from dateutil.relativedelta import relativedelta

st.set_page_config(page_title="Advanced Home Loan Calculator", layout="wide")

st.title("🏠 Advanced Home Loan EMI Calculator")

# =====================================================
# INPUTS
# =====================================================

loan_amount = st.number_input(
    "Loan Amount",
    value=2500000.0
)

interest_rate = st.number_input(
    "Interest Rate (%)",
    value=8.0
)

tenure_years = st.number_input(
    "Tenure (Years)",
    value=10
)

start_date = st.date_input(
    "Loan Start Date",
    value=datetime(2026, 6, 1)
)

# =====================================================
# MULTIPLE PREPAYMENTS
# =====================================================

st.subheader("💰 Prepayment Options")

num_prepayments = st.number_input(
    "Number of Prepayments",
    min_value=0,
    max_value=20,
    value=1,
    step=1
)

prepayments = []

for i in range(num_prepayments):

    c1, c2 = st.columns(2)

    with c1:
        prepay_month = st.text_input(
            f"Prepayment Month {i+1} (Example: Dec-2027)",
            key=f"month_{i}"
        )

    with c2:
        prepay_amount = st.number_input(
            f"Prepayment Amount {i+1}",
            min_value=0.0,
            value=0.0,
            key=f"amount_{i}"
        )

    if prepay_month.strip() != "" and prepay_amount > 0:
        prepayments.append({
            "month": prepay_month,
            "amount": prepay_amount
        })

# =====================================================
# EMI FUNCTION
# =====================================================

def calculate_schedule(
    loan_amount,
    interest_rate,
    tenure_years,
    start_date,
    prepayments=None
):

    if prepayments is None:
        prepayments = []

    monthly_rate = interest_rate / 12 / 100

    total_months = int(tenure_years * 12)

    emi = (
        loan_amount
        * monthly_rate
        * pow(1 + monthly_rate, total_months)
    ) / (
        pow(1 + monthly_rate, total_months) - 1
    )

    balance = loan_amount

    current_date = datetime(
        start_date.year,
        start_date.month,
        1
    )

    schedule = []

    month_no = 1

    while balance > 0:

        interest_paid = balance * monthly_rate

        principal_paid = emi - interest_paid

        emi_payment = emi

        if principal_paid > balance:
            principal_paid = balance
            emi_payment = balance + interest_paid

        balance -= principal_paid

        # =============================================
        # PREPAYMENT
        # =============================================
        extra_payment = 0

        current_month_name = current_date.strftime("%b-%Y")

        for p in prepayments:

            if current_month_name == p["month"]:

                extra_payment += p["amount"]

                balance -= p["amount"]

        if balance < 0:
            balance = 0

        schedule.append({
            "Month No": month_no,
            "EMI Month": current_month_name,
            "EMI Amount": round(emi_payment, 2),
            "Interest Paid": round(interest_paid, 2),
            "Principal Paid": round(principal_paid, 2),
            "Pre Payment": round(extra_payment, 2),
            "Remaining Balance": round(balance, 2)
        })

        if balance <= 0:
            break

        current_date += relativedelta(months=1)

        month_no += 1

    df = pd.DataFrame(schedule)

    total_interest = df["Interest Paid"].sum()

    total_payment = (
        df["EMI Amount"].sum()
        + df["Pre Payment"].sum()
    )

    return df, emi, total_interest, total_payment

# =====================================================
# CALCULATE BUTTON
# =====================================================

if st.button("Calculate Loan"):

    # WITHOUT PREPAYMENT
    base_df, base_emi, base_interest, base_total = calculate_schedule(
        loan_amount,
        interest_rate,
        tenure_years,
        start_date,
        prepayments=[]
    )

    # WITH PREPAYMENT
    pre_df, pre_emi, pre_interest, pre_total = calculate_schedule(
        loan_amount,
        interest_rate,
        tenure_years,
        start_date,
        prepayments=prepayments
    )

    interest_saved = base_interest - pre_interest

    months_saved = len(base_df) - len(pre_df)

    # =====================================================
    # SUMMARY
    # =====================================================

    st.subheader("📊 Loan Summary Comparison")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Monthly EMI",
        f"₹{base_emi:,.2f}"
    )

    col2.metric(
        "Interest Before Prepayment",
        f"₹{base_interest:,.2f}"
    )

    col3.metric(
        "Interest After Prepayment",
        f"₹{pre_interest:,.2f}"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Interest Saved",
        f"₹{interest_saved:,.2f}"
    )

    col5.metric(
        "Months Saved",
        f"{months_saved} Months"
    )

    col6.metric(
        "Loan Closure Month",
        pre_df.iloc[-1]["EMI Month"]
    )

    # =====================================================
    # EMI TABLE
    # =====================================================

    st.subheader("📅 EMI Schedule")

    st.dataframe(
        pre_df,
        use_container_width=True
    )

    # =====================================================
    # DOWNLOAD
    # =====================================================

    csv = pre_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download EMI Schedule CSV",
        data=csv,
        file_name="emi_schedule.csv",
        mime="text/csv"
    )