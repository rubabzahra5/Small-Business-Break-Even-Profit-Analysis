# Small Business Break-Even & Profit Analysis

A friendly, interactive Streamlit app for a Real Analysis academic project. It shows how linear cost, revenue, and profit functions help a small business understand:

- fixed and variable costs
- contribution margin
- break-even quantity and break-even revenue
- monthly revenue, total cost, profit, and loss
- the graphical intersection of revenue and total-cost functions
- how price, cost, fixed expenses, and sales volume affect profitability

## Features

- Home and project overview
- Three-step break-even calculator
- Bakery, coffee shop, and clothing-store sample presets
- Eight-indicator KPI dashboard
- Five interactive Plotly charts
- Editable hypothetical bakery case study
- Mathematical analysis with LaTeX and live substitution
- Dynamic insights and a ±10% sensitivity table
- Input validation, including selling price less than or equal to variable cost
- Reset buttons
- CSV and PDF report downloads

All sample business figures are hypothetical and illustrative.

## Run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Streamlit will normally open the app at `http://localhost:8501`.

## Project files

- `streamlit_app.py` — Streamlit user interface
- `finance.py` — separate financial calculation logic
- `requirements.txt` — Python packages needed by Streamlit Community Cloud
- `test_finance.py` — calculation tests
- `DEPLOY.md` — beginner-friendly deployment instructions

## Default bakery example

- Fixed costs: Rs. 240,000
- Selling price: Rs. 450
- Variable cost: Rs. 260
- Expected quantity: 1,800 items
- Contribution margin: Rs. 190
- Break-even: 1,264 items
- Monthly profit: Rs. 102,000
