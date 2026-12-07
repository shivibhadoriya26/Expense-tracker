#  Expense Tracker

A web-based expense tracking application that helps students and individuals record daily expenses, categorize spending, monitor monthly budgets, and visualize spending patterns.

Built entirely using **Python**, without writing HTML, CSS, or JavaScript manually.

## 🎯 Problem Statement

Many students and individuals find it difficult to track their daily expenses and manage their monthly budgets. This project provides a simple web application to record expenses, categorize spending, monitor monthly budgets, and visualize spending patterns to improve financial management.

##  Features

- Add expenses with date, category, amount, and description.
- Search, filter, delete, and export expenses (CSV).
- Set monthly budgets with progress bars and over-budget alerts.
- Dashboard displaying total spent, remaining budget, and category breakdown.
- Visualize spending through:
  - Category pie chart
  - Daily spending bar chart
  - Monthly spending trend line

## 🛠️ Tech Stack

| Purpose | Technology |
|---|---|
| Programming Language | Python 3.9+ |
| Database | SQLite |
| Data Analysis | Pandas |
| Data Visualization | Matplotlib |
| Web Framework | Streamlit |

## 📁 Project Structure

```text
Expense-tracker/
│
├── app.py
├── database.py
├── analytics.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/shivibhadouriya26/Expense-tracker.git
```

**2. Navigate to the project directory**

```bash
cd Expense-tracker
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment (Windows)**

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

##  Future Improvements

- User authentication
- Improved dashboard and analytics
- Additional expense reports






