
import streamlit as st

st.title("Investment Freedom Calculator")

st.write("This app helps you calculate how much money you need invested to achieve financial independence using the 4% rule. By taking what you need in passive income every month you can find out how much money you need to invest to get a portfolio that can generate that income for you")

monthly_expenses = st.number_input("Enter your monthly expenses ($):", min_value=0.0, step=100.0)

annual_return = st.number_input("Expected annual return (%):", min_value=0.0, max_value=15.0, value=7.0)

years = st.slider("Years to reach your goal:", min_value=1, max_value=99, value=20)

if monthly_expenses > 0:
    annual_expenses = monthly_expenses * 12
    required_investment = annual_expenses / 0.04

  
    st.subheader("Results")

    st.write(f"Annual Expenses: ${annual_expenses:,.2f}")
    st.write(f"Required Investment (4% Rule): ${required_investment:,.2f}")

    future_value = required_investment / ((1 + annual_return/100) ** years)

    st.write(f"Amount you need to invest today to reach your goal: ${future_value:,.2f}")