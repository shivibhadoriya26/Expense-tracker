"""Expense Tracker: a Streamlit web app.

Run with:  streamlit run app.py
"""
import datetime as dt

import streamlit as st

import analytics as an
import database as db

CURRENCY = "₹"

st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="wide")
db.init_db()

st.sidebar.title("💰 Expense Tracker")
page = st.sidebar.radio(
    "Go to", ["Dashboard", "Add Expense", "Manage Expenses", "Set Budget"]
)

today = dt.date.today()
current_month = an.month_key(today)


# ---------------------------------------------------------------- Add Expense
if page == "Add Expense":
    st.header("➕ Add Expense")
    with st.form("add_expense_form", clear_on_submit=True):
        date = st.date_input("Date", today)
        category = st.selectbox("Category", db.CATEGORIES)
        amount = st.number_input(f"Amount ({CURRENCY})", min_value=0.0, step=10.0)
        description = st.text_input("Description (optional)")
        submitted = st.form_submit_button("Save Expense")

    if submitted:
        if amount <= 0:
            st.error("Amount must be greater than 0.")
        else:
            db.add_expense(date, category, amount, description)
            st.success(f"Saved {CURRENCY}{amount:,.2f} under {category}.")


# ------------------------------------------------------------ Manage Expenses
elif page == "Manage Expenses":
    st.header("📋 Manage Expenses")
    df = db.get_expenses()

    if df.empty:
        st.info("No expenses recorded yet.")
    else:
        col1, col2 = st.columns(2)
        cat_filter = col1.multiselect("Filter by category", db.CATEGORIES)
        search = col2.text_input("Search description")

        view = df.copy()
        if cat_filter:
            view = view[view["category"].isin(cat_filter)]
        if search:
            view = view[view["description"].fillna("").str.contains(search, case=False)]

        st.dataframe(view, use_container_width=True, hide_index=True)
        st.caption(f"{len(view)} records, total {CURRENCY}{view['amount'].sum():,.2f}")

        st.download_button(
            "⬇️ Download as CSV",
            view.to_csv(index=False).encode("utf-8"),
            file_name="expenses.csv",
            mime="text/csv",
        )

        st.subheader("Delete an expense")
        to_delete = st.selectbox(
            "Select expense",
            df["id"],
            format_func=lambda i: (
                f"#{i} | {df.loc[df.id == i, 'date'].iloc[0]:%d %b %Y} | "
                f"{df.loc[df.id == i, 'category'].iloc[0]} | "
                f"{CURRENCY}{df.loc[df.id == i, 'amount'].iloc[0]:,.2f}"
            ),
        )
        if st.button("Delete selected"):
            db.delete_expense(to_delete)
            st.success("Expense deleted.")
            st.rerun()


# ----------------------------------------------------------------- Set Budget
elif page == "Set Budget":
    st.header("🎯 Set Monthly Budget")
    month = st.text_input("Month (YYYY-MM)", value=current_month)
    existing = db.get_budget(month)
    amount = st.number_input(
        f"Budget ({CURRENCY})", min_value=0.0, step=500.0, value=float(existing or 0)
    )
    if st.button("Save Budget"):
        try:
            dt.datetime.strptime(month, "%Y-%m")
        except ValueError:
            st.error("Month must be in YYYY-MM format, e.g. 2026-12.")
        else:
            if amount <= 0:
                st.error("Budget must be greater than 0.")
            else:
                db.set_budget(month, amount)
                st.success(f"Budget for {month} set to {CURRENCY}{amount:,.2f}.")


# ------------------------------------------------------------------ Dashboard
else:
    st.header("📊 Dashboard")
    df = db.get_expenses()
    months = an.available_months(df, extra=current_month)
    month = st.selectbox("Month", months)

    month_df = an.filter_month(df, month)
    spent = month_df["amount"].sum() if not month_df.empty else 0.0
    budget = db.get_budget(month)
    status = an.budget_status(spent, budget)

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Spent", f"{CURRENCY}{spent:,.2f}")
    c2.metric("Budget", f"{CURRENCY}{budget:,.2f}" if budget else "Not set")
    c3.metric(
        "Remaining",
        f"{CURRENCY}{status['remaining']:,.2f}" if budget else "-",
    )

    if budget:
        st.progress(min(status["percent"] / 100, 1.0))
        msg = f"{status['status']} ({status['percent']:.0f}% used)"
        if status["status"] == "Over budget":
            st.error(msg)
        elif status["status"].startswith("Warning"):
            st.warning(msg)
        else:
            st.success(msg)
    else:
        st.info("No budget set for this month. Add one from 'Set Budget'.")

    if month_df.empty:
        st.info("No expenses recorded for this month.")
    else:
        left, right = st.columns(2)
        left.pyplot(an.plot_category_pie(month_df))
        right.pyplot(an.plot_daily_spending(month_df))

        st.subheader("Category Breakdown")
        st.dataframe(an.category_summary(month_df), use_container_width=True, hide_index=True)

    if df["date"].dt.strftime("%Y-%m").nunique() > 1:
        st.subheader("Monthly Trend")
        st.pyplot(an.plot_monthly_trend(df))
