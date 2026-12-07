<<<<<<< HEAD
# 💰 Expense Tracker

A web-based expense tracking app that helps students and individuals record daily expenses, categorize spending, monitor monthly budgets, and visualize spending patterns.

Built entirely in **Python** (no HTML, CSS or JavaScript written by hand).

## Problem Statement
Many students and individuals find it difficult to track their daily expenses and manage their monthly budgets. This project provides a simple web application to record expenses, categorize spending, monitor monthly budgets, and visualize spending patterns to improve financial management.

## Features
- Add expenses with date, category, amount and description
- Search, filter, delete and export expenses (CSV)
- Set a monthly budget, with progress bar and over-budget alerts
- Dashboard with total spent, remaining budget and category breakdown
- Charts: category pie chart, daily spending bar chart, monthly trend line

## Tech Stack
| Purpose | Tool |
|---|---|
| Language | Python 3.9+ |
| Database | SQLite (`sqlite3`) |
| Data analysis | pandas |
| Visualization | matplotlib |
| Web interface | Streamlit (pure Python UI) |

## Project Structure
```
expense-tracker/
├── app.py            # Streamlit web interface
├── database.py       # SQLite operations (CRUD, budgets)
├── analytics.py      # pandas analysis + matplotlib charts
├── requirements.txt
└── README.md
```

## Installation & Run
```bash
git clone https://github.com/<your-username>/expense-tracker.git
cd expense-tracker
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
streamlit run app.py
```
The app opens at http://localhost:8501. The SQLite database (`expenses.db`) is created automatically on first run.

## Database Schema
**expenses**: `id`, `date`, `category`, `amount`, `description`
**budgets**: `month` (YYYY-MM, primary key), `amount`

## Future Improvements
- User login and multiple accounts
- Recurring expenses
- Export reports to PDF/Excel
- Custom categories

## License
MIT
=======
# Expense-tracker
A Python-based expense tracking application built using Streamlit, SQLite, Pandas and Matplotlib.
>>>>>>> 4b42e9ce91c83a1bfb88fbcb68e6637e63a34419
