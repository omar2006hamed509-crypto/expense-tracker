import math
import streamlit as st

CATEGORIES = ["Food", "Transport", "Bills", "Study", "Other"]


# Turn text into a positive number. Returns None if the input is wrong.
def parse_amount(text):
    try:
        value = float(text.strip().replace(",", "."))
    except ValueError:
        return None
    if not math.isfinite(value) or value <= 0:
        return None
    return value


# Add up the amounts of each category in a dictionary
def totals_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["Category"]
        totals[category] = totals.get(category, 0) + expense["Amount"]
    return totals


# Find the category with the biggest total
def highest_category(totals):
    best_name = ""
    best_total = 0
    for name, total in totals.items():
        if total > best_total:
            best_name = name
            best_total = total
    return best_name, best_total


st.title("Smart Expense Tracker")

# session_state keeps the list while the page reruns
if "expenses" not in st.session_state:
    st.session_state.expenses = []

budget_text = st.text_input("Monthly budget (JOD)", "300")
name = st.text_input("Expense name").strip().title()
category = st.selectbox("Category", CATEGORIES)
amount_text = st.text_input("Amount (JOD)")

if st.button("Add expense"):
    amount = parse_amount(amount_text)
    if name == "":
        st.error("Please enter the expense name.")
    elif amount is None:
        st.error("Amount must be a number greater than 0.")
    else:
        st.session_state.expenses.append(
            {"Name": name, "Category": category, "Amount": amount})
        st.success(name + " added.")

expenses = st.session_state.expenses

if len(expenses) == 0:
    st.info("No expenses yet.")
else:
    # Number the rows using a while loop
    rows = []
    i = 0
    while i < len(expenses):
        row = {"No": i + 1}
        row.update(expenses[i])
        rows.append(row)
        i += 1
    st.table(rows)

    totals = totals_by_category(expenses)
    total = sum(totals.values())
    top_name, top_total = highest_category(totals)

    st.write(f"Total spent: {total:.2f} JOD")
    st.write(f"Highest category: {top_name} ({top_total:.2f} JOD)")
    st.bar_chart(totals)

    budget = parse_amount(budget_text)
    if budget is None:
        st.error("Budget must be a number greater than 0.")
    elif total > budget:
        st.warning(f"You exceeded your budget by {total - budget:.2f} JOD!")
    else:
        st.write(f"Remaining: {budget - total:.2f} JOD")

    if st.button("Clear all"):
        st.session_state.expenses = []
        st.rerun()
