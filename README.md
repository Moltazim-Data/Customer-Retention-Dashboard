# Customer Retention & Churn Dashboard

Interactive dashboard that answers one business question: **why do customers leave, and what is it worth to keep them?**

**▶ Live demo:** open `index.html` in your browser, or visit the GitHub Pages link of this repository.

![Dashboard demo](assets/demo.gif)

## Business questions

| Question | Where in the dashboard |
|---|---|
| How many customers do we have, gain and lose each year? | KPI cards with change vs previous year |
| Is churn getting better or worse over time? | Monthly active customers & churn rate trend |
| Which contracts, regions and services churn most? | Donut, region and service charts (click to filter) |
| Why do customers leave? | Top churn reasons |
| What drives churn? | Churn Drivers page: contract × age, support tickets, satisfaction |
| How long do customers stay? | Cohort retention table by join quarter |
| What would a lower churn rate be worth? | What-if slider: customers and yearly revenue kept |

## Key insights (2026)

| Insight | Recommended action |
|---|---|
| Month-to-month customers churn **2.2×** more than two-year contracts | Offer contract upgrades with a small discount |
| Customers with 3+ support tickets churn **~32%** vs **~17%** with none | Faster issue resolution, proactive follow-up |
| DSL churn **28%** vs Fiber **20%** | Migrate DSL customers to fiber |
| Satisfaction score 1–2 → **~33%** churn | Trigger retention calls after low scores |
| Churn rate fell from **22.8% to 21.7%** | Keep focus on contract and service-quality levers |

## Features

- Filters: year, region, contract, internet service
- Cross-filtering: click any bar, donut slice or legend item
- Year-over-year comparison on every KPI
- What-if analysis slider
- Two pages: Overview and Churn Drivers
- Insights recalculate for every filter
- Responsive layout, works offline (single HTML file)

## Screenshots

| Overview | Churn Drivers |
|---|---|
| ![Overview](assets/overview.png) | ![Churn drivers](assets/churn-drivers.png) |

## KPI definitions

| KPI | Formula |
|---|---|
| Active customers | Customers active at the end of the period |
| Churn rate | Churned in period ÷ (active at start + new in period) |
| Monthly churn rate | Churned in month ÷ active at start of month |
| Revenue lost (annual) | Monthly charges of churned customers × 12 |
| Cohort retention | % of a join-quarter cohort still active after N months |

## Repository structure

```
index.html              Interactive dashboard (HTML, CSS, JavaScript, Chart.js)
data/Customers.csv      Dataset: 7,000 customers, 2024–2026
powerbi/DAX_Measures.dax   Same KPIs as DAX measures for Power BI
powerbi/Retention_Theme.json  Power BI report theme
scripts/generate_data.py   Python script that generates the dataset
assets/                 Screenshots and demo video
```

## Data

The dataset is **synthetic** (a fictional internet provider in Austria) and was generated with `scripts/generate_data.py` for portfolio purposes. Columns: CustomerID, JoinDate, ChurnDate, Status, ChurnReason, Gender, AgeGroup, Region, Contract, InternetService, PaymentMethod, SalesChannel, MonthlyCharge, SupportTickets, SatisfactionScore.

## Tools

HTML · CSS · JavaScript · Chart.js · Python (pandas, NumPy) · DAX / Power BI

## Author

**Abdelhamid Moltazim** · Data & Business Analyst, Vienna
[moltazimdata.com](https://moltazimdata.com) · [GitHub](https://github.com/Moltazim-Data)
