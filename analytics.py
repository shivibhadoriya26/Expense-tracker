"""Pandas analysis and matplotlib charts for the Expense Tracker."""
import matplotlib

matplotlib.use("Agg")  # non-interactive backend, safe for web servers
import matplotlib.pyplot as plt
import pandas as pd


def month_key(d):
    """Convert a date to 'YYYY-MM'."""
    return d.strftime("%Y-%m")


def filter_month(df, month):
    """Rows of df that fall in the given 'YYYY-MM' month."""
    if df.empty:
        return df
    return df[df["date"].dt.strftime("%Y-%m") == month]


def available_months(df, extra=None):
    """Sorted (newest first) list of months present in data, plus optional extras."""
    months = set(df["date"].dt.strftime("%Y-%m")) if not df.empty else set()
    if extra:
        months.add(extra)
    return sorted(months, reverse=True)


def category_summary(df):
    """Total, count and share (%) per category."""
    if df.empty:
        return pd.DataFrame(columns=["category", "total", "count", "share_%"])
    out = (
        df.groupby("category")["amount"]
        .agg(total="sum", count="count")
        .reset_index()
        .sort_values("total", ascending=False)
    )
    out["share_%"] = (out["total"] / out["total"].sum() * 100).round(1)
    return out.reset_index(drop=True)


def budget_status(spent, budget):
    """Return remaining amount, percent used and a status label."""
    if not budget:
        return {"remaining": None, "percent": None, "status": "No budget set"}
    percent = spent / budget * 100
    if percent > 100:
        status = "Over budget"
    elif percent >= 80:
        status = "Warning: nearing limit"
    else:
        status = "On track"
    return {"remaining": budget - spent, "percent": percent, "status": status}


def plot_category_pie(df):
    """Pie chart of spending by category."""
    summary = category_summary(df)
    if summary.empty:
        return None
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.pie(summary["total"], labels=summary["category"], autopct="%1.1f%%", startangle=90)
    ax.set_title("Spending by Category")
    fig.tight_layout()
    return fig


def plot_daily_spending(df):
    """Bar chart of total spending per day."""
    if df.empty:
        return None
    daily = df.groupby(df["date"].dt.date)["amount"].sum()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar([d.strftime("%d %b") for d in daily.index], daily.values, color="#4C78A8")
    ax.set_title("Daily Spending")
    ax.set_xlabel("Date")
    ax.set_ylabel("Amount")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    return fig


def plot_monthly_trend(df):
    """Line chart of total spending per month across all data."""
    if df.empty:
        return None
    monthly = df.groupby(df["date"].dt.strftime("%Y-%m"))["amount"].sum().sort_index()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(monthly.index, monthly.values, marker="o", color="#E45756")
    ax.set_title("Monthly Spending Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.grid(alpha=0.3)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    return fig
