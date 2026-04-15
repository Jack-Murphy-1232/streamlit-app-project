import streamlit as st
import pandas as pd


st.title("Investment Freedom Calculator")


st.write(
    "Calculate how much you need to invest to achieve financial independence using the 4% rule. "
    "Adjust your expenses, return rate, and timeline to see your investment goals."
)

st.caption("Based on the 4% rule (safe withdrawal rate)")

monthly_expenses = st.number_input("Monthly Expenses ($)", min_value=0.0, step=100.0)
annual_return = st.slider("Expected Annual Return (%)", 0.0, 12.0, 7.0)
years = st.slider("Years to Reach Goal", 1, 50, 20)
current_savings = st.number_input("Current Savings ($)", min_value=0.0, step=500.0)

if monthly_expenses > 0:
    annual_expenses = monthly_expenses * 12
    required_investment = annual_expenses / 0.04

    st.subheader("Results")

    st.write(f"Annual Expenses: ${annual_expenses:,.2f}")
    st.write(f"Investment Needed (4% Rule): ${required_investment:,.2f}")

    r = annual_return / 100
    monthly_r = r / 12
    months = years * 12

    future_savings = current_savings * ((1 + r) ** years)
    st.write(f"Future Value of Current Savings: ${future_savings:,.2f}")

    remaining = required_investment - future_savings

    if remaining > 0:
        monthly_investment = remaining * monthly_r / ((1 + monthly_r) ** months - 1)
        st.warning(f"You are short by: ${remaining:,.2f}")
        st.write(f"Required Monthly Investment: ${monthly_investment:,.2f}")
    else:
        monthly_investment = 0
        st.success("You are on track to reach your goal!")

    st.markdown("---")
    st.subheader("Investment Growth Over Time")

    balances = []
    balance = current_savings

    for year in range(1, years + 1):
        if remaining > 0:
            balance = balance * (1 + r) + (monthly_investment * 12)
        else:
            balance = balance * (1 + r)

        balances.append(balance)

    df = pd.DataFrame({
        "Year": list(range(1, years + 1)),
        "Balance": balances
    })

    st.line_chart(df.set_index("Year"))
    st.caption("Projected growth based on your inputs")

    st.markdown("---")
    st.subheader("Historical Market Comparison")

    st.write("Estimated monthly investment based on historical average returns:")

    sp500_return = 0.10
    nasdaq_return = 0.12
    schd_return = 0.11

    def monthly_needed(goal, current, rate, months):
        monthly_r = rate / 12
        future_current = current * ((1 + rate) ** years)
        remaining_local = goal - future_current

        if remaining_local <= 0:
            return 0

        return remaining_local * monthly_r / ((1 + monthly_r) ** months - 1)

    sp500_monthly = monthly_needed(required_investment, current_savings, sp500_return, months)
    nasdaq_monthly = monthly_needed(required_investment, current_savings, nasdaq_return, months)
    schd_monthly = monthly_needed(required_investment, current_savings, schd_return, months)

    st.write("### Monthly Investment Needed")
    st.write(f"S&P 500 (~10%): ${sp500_monthly:,.2f}/month")
    st.write(f"NASDAQ (~12%): ${nasdaq_monthly:,.2f}/month")
    st.write(f"SCHD (~11%): ${schd_monthly:,.2f}/month")

   
    st.markdown("---")
    st.subheader("Example ETF Options")

    st.write("S&P 500 ETFs:")
    st.write("- SPY")
    st.write("- VOO")
    st.write("- IVV")

    st.write("NASDAQ ETFs:")
    st.write("- QQQ")
    st.write("- QQQM")

    st.write("Dividend ETFs (SCHD-style):")
    st.write("- SCHD")
    st.write("- VYM")
    st.write("- DGRO")

 
    st.markdown("---")
    st.subheader("Tips")

    if monthly_expenses > 5000:
        st.write("Consider reducing expenses to reach your goal faster.")
    else:
        st.write("Your expenses are manageable. Stay consistent with investing!")

    st.caption("Historical returns are averages and not guaranteed.")

    
