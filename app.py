
import streamlit as st

st.set_page_config(
    page_title="Bank Savings Calculator",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Bank Savings Calculator")
st.write("Calculate your savings and future returns.")

# INPUT
principal = st.number_input(
    "Amount of money (VND)",
    min_value=0,
    value=100000000,
    step=1000000
)

months = st.number_input(
    "Term / Duration (months)",
    min_value=1,
    value=12,
    step=1
)

rate = st.number_input(
    "Annual interest rate (%)",
    min_value=0.0,
    value=5.5,
    step=0.1
)

interest_type = st.radio(
    "Interest type",
    ["Simple Interest", "Compound Interest"]
)

# CALCULATION
if st.button("Calculate", type="primary"):

    r = rate / 100
    t = months / 12

    if interest_type == "Simple Interest":
        total = principal * (1 + r * t)
    else:
        n = 12
        total = principal * (1 + r / n) ** (n * t)

    interest = total - principal

    # OUTPUT
    st.divider()
    st.subheader("Savings Results")

    col1, col2 = st.columns(2)

    col1.metric(
        "Principal",
        f"{principal:,.0f} VND"
    )

    col2.metric(
        "Interest Earned",
        f"{interest:,.0f} VND"
    )

    st.success(
        f"Total Received: {total:,.0f} VND"
    )

    st.bar_chart({
        "Amount (VND)": {
            "Principal": principal,
            "Interest": interest,
            "Total": total
        }
    })

st.caption(
    "Compound interest is calculated monthly. "
    "Actual bank returns may vary."
)
