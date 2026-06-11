# import streamlit as st
# import pandas as pd
# from math import pow
# from datetime import datetime
# from dateutil.relativedelta import relativedelta

# st.set_page_config(page_title="Advanced Home Loan Calculator", layout="wide")

# st.title("🏠 Advanced Home Loan EMI Calculator")

# # =====================================================
# # INPUTS
# # =====================================================

# loan_amount = st.number_input(
#     "Loan Amount",
#     value=2500000.0
# )

# interest_rate = st.number_input(
#     "Interest Rate (%)",
#     value=8.0
# )

# tenure_years = st.number_input(
#     "Tenure (Years)",
#     value=10
# )

# start_date = st.date_input(
#     "Loan Start Date",
#     value=datetime(2026, 6, 1)
# )

# # =====================================================
# # MULTIPLE PREPAYMENTS
# # =====================================================

# st.subheader("💰 Prepayment Options")

# num_prepayments = st.number_input(
#     "Number of Prepayments",
#     min_value=0,
#     max_value=20,
#     value=1,
#     step=1
# )

# prepayments = []

# for i in range(num_prepayments):

#     c1, c2 = st.columns(2)

#     with c1:
#         prepay_month = st.text_input(
#             f"Prepayment Month {i+1} (Example: Dec-2027)",
#             key=f"month_{i}"
#         )

#     with c2:
#         prepay_amount = st.number_input(
#             f"Prepayment Amount {i+1}",
#             min_value=0.0,
#             value=0.0,
#             key=f"amount_{i}"
#         )

#     if prepay_month.strip() != "" and prepay_amount > 0:
#         prepayments.append({
#             "month": prepay_month,
#             "amount": prepay_amount
#         })

# # =====================================================
# # EMI FUNCTION
# # =====================================================

# def calculate_schedule(
#     loan_amount,
#     interest_rate,
#     tenure_years,
#     start_date,
#     prepayments=None
# ):

#     if prepayments is None:
#         prepayments = []

#     monthly_rate = interest_rate / 12 / 100

#     total_months = int(tenure_years * 12)

#     emi = (
#         loan_amount
#         * monthly_rate
#         * pow(1 + monthly_rate, total_months)
#     ) / (
#         pow(1 + monthly_rate, total_months) - 1
#     )

#     balance = loan_amount

#     current_date = datetime(
#         start_date.year,
#         start_date.month,
#         1
#     )

#     schedule = []

#     month_no = 1

#     while balance > 0:

#         interest_paid = balance * monthly_rate

#         principal_paid = emi - interest_paid

#         emi_payment = emi

#         if principal_paid > balance:
#             principal_paid = balance
#             emi_payment = balance + interest_paid

#         balance -= principal_paid

#         # =============================================
#         # PREPAYMENT
#         # =============================================
#         extra_payment = 0

#         current_month_name = current_date.strftime("%b-%Y")

#         for p in prepayments:

#             if current_month_name == p["month"]:

#                 extra_payment += p["amount"]

#                 balance -= p["amount"]

#         if balance < 0:
#             balance = 0

#         schedule.append({
#             "Month No": month_no,
#             "EMI Month": current_month_name,
#             "EMI Amount": round(emi_payment, 2),
#             "Interest Paid": round(interest_paid, 2),
#             "Principal Paid": round(principal_paid, 2),
#             "Pre Payment": round(extra_payment, 2),
#             "Remaining Balance": round(balance, 2)
#         })

#         if balance <= 0:
#             break

#         current_date += relativedelta(months=1)

#         month_no += 1

#     df = pd.DataFrame(schedule)

#     total_interest = df["Interest Paid"].sum()

#     total_payment = (
#         df["EMI Amount"].sum()
#         + df["Pre Payment"].sum()
#     )

#     return df, emi, total_interest, total_payment

# # =====================================================
# # CALCULATE BUTTON
# # =====================================================

# if st.button("Calculate Loan"):

#     # WITHOUT PREPAYMENT
#     base_df, base_emi, base_interest, base_total = calculate_schedule(
#         loan_amount,
#         interest_rate,
#         tenure_years,
#         start_date,
#         prepayments=[]
#     )

#     # WITH PREPAYMENT
#     pre_df, pre_emi, pre_interest, pre_total = calculate_schedule(
#         loan_amount,
#         interest_rate,
#         tenure_years,
#         start_date,
#         prepayments=prepayments
#     )

#     interest_saved = base_interest - pre_interest

#     months_saved = len(base_df) - len(pre_df)

#     # =====================================================
#     # SUMMARY
#     # =====================================================

#     st.subheader("📊 Loan Summary Comparison")

#     col1, col2, col3 = st.columns(3)

#     col1.metric(
#         "Monthly EMI",
#         f"₹{base_emi:,.2f}"
#     )

#     col2.metric(
#         "Interest Before Prepayment",
#         f"₹{base_interest:,.2f}"
#     )

#     col3.metric(
#         "Interest After Prepayment",
#         f"₹{pre_interest:,.2f}"
#     )

#     col4, col5, col6 = st.columns(3)

#     col4.metric(
#         "Interest Saved",
#         f"₹{interest_saved:,.2f}"
#     )

#     col5.metric(
#         "Months Saved",
#         f"{months_saved} Months"
#     )

#     col6.metric(
#         "Loan Closure Month",
#         pre_df.iloc[-1]["EMI Month"]
#     )

#     # =====================================================
#     # EMI TABLE
#     # =====================================================

#     st.subheader("📅 EMI Schedule")

#     st.dataframe(
#         pre_df,
#         use_container_width=True
#     )

#     # =====================================================
#     # DOWNLOAD
#     # =====================================================

#     csv = pre_df.to_csv(index=False).encode("utf-8")

#     st.download_button(
#         label="Download EMI Schedule CSV",
#         data=csv,
#         file_name="emi_schedule.csv",
#         mime="text/csv"
#     )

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
    "Total Sanctioned Loan Amount (₹)",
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
# PROPERTY TYPE DROPDOWN
# =====================================================

st.subheader("🏗️ Property Type")

PROPERTY_READY        = "Ready To Move Property"
PROPERTY_UC_EMI_NOW   = "Under Construction – EMI Starts Immediately"
PROPERTY_UC_PRE_EMI   = "Under Construction – Pre EMI Until Final Disbursement"

property_type = st.selectbox(
    "Select Property Type",
    options=[PROPERTY_READY, PROPERTY_UC_EMI_NOW, PROPERTY_UC_PRE_EMI]
)

# =====================================================
# STAGED DISBURSEMENT INPUTS  (shown for UC options)
# =====================================================

disbursements = []

if property_type in [PROPERTY_UC_EMI_NOW, PROPERTY_UC_PRE_EMI]:

    if property_type == PROPERTY_UC_EMI_NOW:
        st.info(
            "💡 **EMI Starts Immediately:** Full EMI (principal + interest) is charged "
            "from Month 1 on the full sanctioned amount, even though the bank releases "
            "the loan in stages. The Released Amount column shows each tranche for reference."
        )
    else:
        st.info(
            "💡 **Pre-EMI Mode:** Only interest on the disbursed balance is charged each "
            "month until the final stage is released. Full EMI begins the month after the "
            "last disbursement."
        )

    num_stages = st.number_input(
        "Number of Disbursement Stages",
        min_value=1,
        max_value=20,
        value=3,
        step=1
    )

    st.markdown("**Enter each stage's release month and amount:**")

    total_disbursed_input = 0.0

    for i in range(int(num_stages)):

        c1, c2 = st.columns(2)

        with c1:
            stage_month = st.text_input(
                f"Stage {i+1} – Release Month (e.g. Jun-2026)",
                key=f"stage_month_{i}"
            )

        with c2:
            stage_amount = st.number_input(
                f"Stage {i+1} – Release Amount (₹)",
                min_value=0.0,
                value=0.0,
                key=f"stage_amount_{i}"
            )

        if stage_month.strip() != "" and stage_amount > 0:
            disbursements.append({
                "month": stage_month.strip(),
                "amount": stage_amount
            })
            total_disbursed_input += stage_amount

    if disbursements:
        st.write(f"**Total Staged Amount Entered:** ₹{total_disbursed_input:,.2f}")

        if abs(total_disbursed_input - loan_amount) > 1:
            st.warning(
                f"⚠️ Staged amounts (₹{total_disbursed_input:,.2f}) "
                f"do not match sanctioned loan (₹{loan_amount:,.2f}). "
                "Please verify your inputs."
            )

# =====================================================
# PREPAYMENT INPUTS
# =====================================================

st.subheader("💰 Prepayment Options")

num_prepayments = st.number_input(
    "Number of Prepayments",
    min_value=0,
    max_value=20,
    value=0,
    step=1
)

prepayments = []

for i in range(int(num_prepayments)):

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
            "month": prepay_month.strip(),
            "amount": prepay_amount
        })


# =====================================================
# HELPER
# =====================================================

def parse_month(month_str):
    try:
        return datetime.strptime(month_str, "%b-%Y")
    except ValueError:
        return None

def build_lookup(items, key_field, val_field):
    lookup = {}
    for item in items:
        k = item[key_field]
        lookup[k] = lookup.get(k, 0) + item[val_field]
    return lookup


# =====================================================
# MODE 1 – READY TO MOVE  (standard full EMI)
# =====================================================

def calculate_ready_schedule(loan_amount, interest_rate, tenure_years, start_date, prepayments=None):

    if prepayments is None:
        prepayments = []

    monthly_rate   = interest_rate / 12 / 100
    total_months   = int(tenure_years * 12)

    emi = (
        loan_amount * monthly_rate * pow(1 + monthly_rate, total_months)
    ) / (pow(1 + monthly_rate, total_months) - 1)

    prepay_lookup = build_lookup(prepayments, "month", "amount")

    balance      = loan_amount
    current_date = datetime(start_date.year, start_date.month, 1)
    schedule     = []
    month_no     = 1

    while balance > 0.01:

        month_key     = current_date.strftime("%b-%Y")
        interest_paid = balance * monthly_rate
        principal_paid = emi - interest_paid
        emi_payment   = emi

        if principal_paid >= balance:
            principal_paid = balance
            emi_payment    = balance + interest_paid

        balance -= principal_paid

        prepay_amt = prepay_lookup.get(month_key, 0.0)
        balance   -= prepay_amt
        if balance < 0:
            balance = 0.0

        schedule.append({
            "Month No":          month_no,
            "EMI Month":         month_key,
            "Phase":             "Full EMI",
            "Released Amount":   0.0,
            "EMI Amount":        round(emi_payment, 2),
            "Interest Paid":     round(interest_paid, 2),
            "Principal Paid":    round(principal_paid, 2),
            "Pre Payment":       round(prepay_amt, 2),
            "Remaining Balance": round(balance, 2)
        })

        if balance <= 0:
            break

        current_date += relativedelta(months=1)
        month_no     += 1

    df             = pd.DataFrame(schedule)
    total_interest = df["Interest Paid"].sum()
    total_payment  = df["EMI Amount"].sum() + df["Pre Payment"].sum()

    return df, emi, total_interest, total_payment


# =====================================================
# MODE 2 – UC EMI STARTS IMMEDIATELY
# Interest charged only on cumulative disbursed amount.
# Principal repayment reduces the outstanding loan balance.
# EMI is fixed on full sanctioned amount from day 1,
# but split as: Interest (on disbursed) + Principal (remainder).
# =====================================================

def calculate_uc_emi_immediate_schedule(
    loan_amount, interest_rate, tenure_years, start_date,
    disbursements, prepayments=None
):

    if prepayments is None:
        prepayments = []

    monthly_rate  = interest_rate / 12 / 100
    total_months  = int(tenure_years * 12)

    # Fixed EMI calculated on full sanctioned amount from day 1
    emi = (
        loan_amount * monthly_rate * pow(1 + monthly_rate, total_months)
    ) / (pow(1 + monthly_rate, total_months) - 1)

    # Build disbursement lookup
    parsed_disb = []
    for d in disbursements:
        dt = parse_month(d["month"])
        if dt:
            parsed_disb.append({"date": dt, "amount": d["amount"]})
    parsed_disb.sort(key=lambda x: x["date"])

    disb_lookup = {}
    for d in parsed_disb:
        key = d["date"].strftime("%b-%Y")
        disb_lookup[key] = disb_lookup.get(key, 0) + d["amount"]

    # Determine last disbursement month
    last_disb_date = parsed_disb[-1]["date"] if parsed_disb else datetime(start_date.year, start_date.month, 1)

    prepay_lookup = build_lookup(prepayments, "month", "amount")

    outstanding_balance = loan_amount   # full loan principal tracker (reduces via principal payments)
    disbursed_amount    = 0.0           # cumulative amount actually released by bank so far
    current_date        = datetime(start_date.year, start_date.month, 1)
    schedule            = []
    month_no            = 1

    while outstanding_balance > 0.01:

        month_key           = current_date.strftime("%b-%Y")

        # Add this month's disbursement to the running disbursed total
        released_this_month  = disb_lookup.get(month_key, 0.0)
        disbursed_amount    += released_this_month

        # Cap disbursed amount at outstanding balance (safety guard)
        if disbursed_amount > outstanding_balance:
            disbursed_amount = outstanding_balance

        # Interest accrues ONLY on the disbursed (released) amount
        interest_paid  = disbursed_amount * monthly_rate

        # Principal = EMI minus interest (fixed EMI keeps schedule on track)
        principal_paid = emi - interest_paid
        emi_payment    = emi

        # Last month adjustment
        if principal_paid >= outstanding_balance:
            principal_paid = outstanding_balance
            emi_payment    = outstanding_balance + interest_paid

        outstanding_balance -= principal_paid
        disbursed_amount    -= principal_paid   # principal repaid reduces disbursed balance too
        if disbursed_amount < 0:
            disbursed_amount = 0.0

        # Prepayment
        prepay_amt           = prepay_lookup.get(month_key, 0.0)
        outstanding_balance -= prepay_amt
        disbursed_amount    -= prepay_amt
        if outstanding_balance < 0:
            outstanding_balance = 0.0
        if disbursed_amount < 0:
            disbursed_amount = 0.0

        # Phase label: during disbursement window = "Disbursement", after = "Full EMI"
        phase = "Disbursement" if current_date <= last_disb_date else "Full EMI"

        schedule.append({
            "Month No":          month_no,
            "EMI Month":         month_key,
            "Phase":             phase,
            "Released Amount":   round(released_this_month, 2),
            "EMI Amount":        round(emi_payment, 2),
            "Interest Paid":     round(interest_paid, 2),
            "Principal Paid":    round(principal_paid, 2),
            "Pre Payment":       round(prepay_amt, 2),
            "Remaining Balance": round(outstanding_balance, 2)
        })

        if outstanding_balance <= 0:
            break

        current_date += relativedelta(months=1)
        month_no     += 1

    df             = pd.DataFrame(schedule)
    total_interest = df["Interest Paid"].sum()
    total_payment  = df["EMI Amount"].sum() + df["Pre Payment"].sum()

    return df, emi, total_interest, total_payment


# =====================================================
# MODE 3 – UC PRE-EMI UNTIL FINAL DISBURSEMENT
# Interest-only on disbursed balance during pre-EMI.
# Full EMI starts month after last disbursement.
# =====================================================

def calculate_pre_emi_schedule(
    loan_amount, interest_rate, tenure_years, start_date,
    disbursements, prepayments=None
):

    if prepayments is None:
        prepayments = []

    monthly_rate = interest_rate / 12 / 100
    total_months = int(tenure_years * 12)

    # Sort disbursements
    parsed_disb = []
    for d in disbursements:
        dt = parse_month(d["month"])
        if dt:
            parsed_disb.append({"date": dt, "amount": d["amount"]})
    parsed_disb.sort(key=lambda x: x["date"])

    last_disb_date = parsed_disb[-1]["date"] if parsed_disb else datetime(start_date.year, start_date.month, 1)

    disb_lookup = {}
    for d in parsed_disb:
        key = d["date"].strftime("%b-%Y")
        disb_lookup[key] = disb_lookup.get(key, 0) + d["amount"]

    prepay_lookup = build_lookup(prepayments, "month", "amount")

    schedule         = []
    current_date     = datetime(start_date.year, start_date.month, 1)
    disbursed_balance = 0.0
    month_no         = 1

    # ── PRE-EMI PHASE ─────────────────────────────────────
    temp_date = current_date

    while temp_date <= last_disb_date:

        month_key           = temp_date.strftime("%b-%Y")
        released_this_month = disb_lookup.get(month_key, 0.0)
        disbursed_balance  += released_this_month

        pre_emi_interest = disbursed_balance * monthly_rate

        prepay_amt        = prepay_lookup.get(month_key, 0.0)
        disbursed_balance -= prepay_amt
        if disbursed_balance < 0:
            disbursed_balance = 0.0

        schedule.append({
            "Month No":          month_no,
            "EMI Month":         month_key,
            "Phase":             "Pre-EMI",
            "Released Amount":   round(released_this_month, 2),
            "EMI Amount":        round(pre_emi_interest, 2),
            "Interest Paid":     round(pre_emi_interest, 2),
            "Principal Paid":    0.0,
            "Pre Payment":       round(prepay_amt, 2),
            "Remaining Balance": round(disbursed_balance, 2)
        })

        temp_date += relativedelta(months=1)
        month_no  += 1

    # ── FULL EMI PHASE ─────────────────────────────────────
    emi_balance = disbursed_balance

    if emi_balance > 0:
        emi = (
            emi_balance * monthly_rate * pow(1 + monthly_rate, total_months)
        ) / (pow(1 + monthly_rate, total_months) - 1)
    else:
        emi = 0.0

    current_date = temp_date   # month right after pre-EMI phase

    while emi_balance > 0.01:

        month_key      = current_date.strftime("%b-%Y")
        interest_paid  = emi_balance * monthly_rate
        principal_paid = emi - interest_paid
        emi_payment    = emi

        if principal_paid >= emi_balance:
            principal_paid = emi_balance
            emi_payment    = emi_balance + interest_paid

        emi_balance -= principal_paid

        prepay_amt   = prepay_lookup.get(month_key, 0.0)
        emi_balance -= prepay_amt
        if emi_balance < 0:
            emi_balance = 0.0

        schedule.append({
            "Month No":          month_no,
            "EMI Month":         month_key,
            "Phase":             "Full EMI",
            "Released Amount":   0.0,
            "EMI Amount":        round(emi_payment, 2),
            "Interest Paid":     round(interest_paid, 2),
            "Principal Paid":    round(principal_paid, 2),
            "Pre Payment":       round(prepay_amt, 2),
            "Remaining Balance": round(emi_balance, 2)
        })

        if emi_balance <= 0:
            break

        current_date += relativedelta(months=1)
        month_no     += 1

    df             = pd.DataFrame(schedule)
    total_interest = df["Interest Paid"].sum()
    total_payment  = df["EMI Amount"].sum() + df["Pre Payment"].sum()

    return df, emi, total_interest, total_payment


# =====================================================
# DISPATCHER  – picks the right function based on mode
# =====================================================

def run_calculation(property_type, loan_amount, interest_rate, tenure_years,
                    start_date, disbursements, prepayments):

    if property_type == PROPERTY_READY:
        return calculate_ready_schedule(
            loan_amount, interest_rate, tenure_years, start_date, prepayments
        )

    elif property_type == PROPERTY_UC_EMI_NOW:
        return calculate_uc_emi_immediate_schedule(
            loan_amount, interest_rate, tenure_years, start_date,
            disbursements, prepayments
        )

    else:   # PROPERTY_UC_PRE_EMI
        return calculate_pre_emi_schedule(
            loan_amount, interest_rate, tenure_years, start_date,
            disbursements, prepayments
        )


# =====================================================
# CALCULATE BUTTON
# =====================================================

if st.button("Calculate Loan"):

    uc_mode = property_type in [PROPERTY_UC_EMI_NOW, PROPERTY_UC_PRE_EMI]

    if uc_mode and len(disbursements) == 0:
        st.error("Please enter at least one disbursement stage with a valid month and amount.")

    else:

        # ── BASE (no prepayment) ──────────────────────────
        base_df, base_emi, base_interest, base_total = run_calculation(
            property_type, loan_amount, interest_rate, tenure_years,
            start_date, disbursements, prepayments=[]
        )

        # ── WITH PREPAYMENT ───────────────────────────────
        pre_df, pre_emi, pre_interest, pre_total = run_calculation(
            property_type, loan_amount, interest_rate, tenure_years,
            start_date, disbursements, prepayments=prepayments
        )

        interest_saved = base_interest - pre_interest
        months_saved   = len(base_df) - len(pre_df)

        # ── PRE-EMI PHASE SUMMARY  (Pre-EMI mode only) ────
        if property_type == PROPERTY_UC_PRE_EMI:

            pre_emi_rows  = pre_df[pre_df["Phase"] == "Pre-EMI"]
            full_emi_rows = pre_df[pre_df["Phase"] == "Full EMI"]

            st.subheader("🏗️ Pre-EMI Phase Summary")

            p1, p2, p3 = st.columns(3)

            p1.metric("Pre-EMI Duration",
                      f"{len(pre_emi_rows)} Months")

            p2.metric("Total Pre-EMI Interest Paid",
                      f"₹{pre_emi_rows['Interest Paid'].sum():,.2f}")

            p3.metric("Full EMI Starts From",
                      full_emi_rows.iloc[0]["EMI Month"] if len(full_emi_rows) > 0 else "N/A")

        # ── DISBURSEMENT SUMMARY  (EMI Immediately mode) ──
        if property_type == PROPERTY_UC_EMI_NOW:

            disb_rows = pre_df[pre_df["Released Amount"] > 0]

            st.subheader("🏗️ Disbursement Summary")

            p1, p2, p3 = st.columns(3)

            p1.metric("Total Stages Entered",   f"{len(disbursements)}")
            p2.metric("Total Amount Released",  f"₹{disb_rows['Released Amount'].sum():,.2f}")
            p3.metric("Last Release Month",
                      disb_rows.iloc[-1]["EMI Month"] if len(disb_rows) > 0 else "N/A")

        # ── MAIN SUMMARY ──────────────────────────────────
        st.subheader("📊 Loan Summary Comparison")

        col1, col2, col3 = st.columns(3)

        emi_label = "Monthly Full EMI" if property_type != PROPERTY_UC_PRE_EMI else "Monthly Full EMI (Post Construction)"

        col1.metric(emi_label,                    f"₹{pre_emi:,.2f}")
        col2.metric("Interest Before Prepayment", f"₹{base_interest:,.2f}")
        col3.metric("Interest After Prepayment",  f"₹{pre_interest:,.2f}")

        col4, col5, col6 = st.columns(3)

        col4.metric("Interest Saved",   f"₹{interest_saved:,.2f}")
        col5.metric("Months Saved",     f"{months_saved} Months")
        col6.metric("Loan Closure Month", pre_df.iloc[-1]["EMI Month"])

        # ── EMI TABLE ─────────────────────────────────────
        st.subheader("📅 EMI Schedule")

        def highlight_phase(row):
            if row["Phase"] == "Pre-EMI":
                return ["background-color: #fff3cd"] * len(row)   # yellow – interest only
            if row["Phase"] == "Disbursement":
                return ["background-color: #d1ecf1"] * len(row)   # blue   – staged release
            return [""] * len(row)

        st.dataframe(
            pre_df.style.apply(highlight_phase, axis=1),
            use_container_width=True
        )

        # ── DOWNLOAD ──────────────────────────────────────
        csv = pre_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download EMI Schedule CSV",
            data=csv,
            file_name="emi_schedule.csv",
            mime="text/csv"
        )
