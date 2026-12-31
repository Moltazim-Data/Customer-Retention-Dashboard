"""Synthetic customer-churn dataset for a Power BI portfolio dashboard.
Invented data (fictional telecom/internet provider in Austria), 2024-01 to 2026-12."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)

N = 7000
start, end = pd.Timestamp("2024-01-01"), pd.Timestamp("2026-12-31")
# join dates: some customers existed before 2024 (base), rest join over the period with growth
base = 2600
join_old = pd.to_datetime(rng.integers(pd.Timestamp("2020-01-01").value // 10**9,
                                       pd.Timestamp("2023-12-31").value // 10**9, base), unit="s")
days = (end - start).days
w = np.linspace(0.8, 1.3, days + 1); w /= w.sum()
join_new = start + pd.to_timedelta(rng.choice(days + 1, N - base, p=w), unit="D")
join = pd.DatetimeIndex(np.concatenate([join_old.values, join_new.values])).normalize()

regions = ["Wien", "Niederösterreich", "Oberösterreich", "Steiermark", "Tirol", "Salzburg", "Kärnten", "Vorarlberg", "Burgenland"]
rp = np.array([22, 19, 17, 14, 8.5, 6.3, 6.3, 4.4, 3.3]); rp /= rp.sum()
contract = rng.choice(["Month-to-month", "One year", "Two year"], N, p=[0.48, 0.28, 0.24])
internet = rng.choice(["Fiber", "Cable", "DSL", "Mobile only"], N, p=[0.38, 0.27, 0.22, 0.13])
payment = rng.choice(["Direct debit", "Credit card", "PayPal", "Bank transfer"], N, p=[0.42, 0.25, 0.18, 0.15])
channel = rng.choice(["Online", "Shop", "Partner", "Phone"], N, p=[0.46, 0.24, 0.18, 0.12])
gender = rng.choice(["Female", "Male", "Diverse"], N, p=[0.49, 0.49, 0.02])
age = rng.choice(["18-24", "25-34", "35-44", "45-54", "55-64", "65+"], N, p=[0.11, 0.24, 0.22, 0.18, 0.14, 0.11])
base_fee = {"Fiber": 49, "Cable": 39, "DSL": 29, "Mobile only": 24}
charge = np.round(np.array([base_fee[i] for i in internet]) + rng.normal(0, 6, N) +
                  np.where(contract == "Month-to-month", 5, 0), 2).clip(14, 95)
tickets = rng.poisson(np.where(internet == "DSL", 2.2, 1.2))
csat = np.clip(np.round(4.3 - 0.35 * tickets + rng.normal(0, 0.6, N)), 1, 5).astype(int)

# monthly churn hazard
h = 0.006 + np.where(contract == "Month-to-month", 0.020, np.where(contract == "One year", 0.007, 0.0))
h += np.where(internet == "DSL", 0.006, 0) + 0.004 * np.minimum(tickets, 4) + np.select([csat == 1, csat == 2, csat == 3], [0.016, 0.011, 0.004], 0)
h += np.where(payment == "Bank transfer", 0.003, 0) + np.where(age == "18-24", 0.004, 0)
h *= rng.uniform(0.7, 1.3, N)

churn_date = []
for j, hz in zip(join, h):
    m0 = max(j, start)
    months = (end.year - m0.year) * 12 + end.month - m0.month + 1
    t = rng.geometric(hz)
    if t <= months:
        ms = (m0 + pd.DateOffset(months=int(t - 1))).replace(day=1)
        d = ms + pd.Timedelta(days=int(rng.integers(0, 28)))
        if d <= j: d = j + pd.Timedelta(days=int(rng.integers(20, 40)))
        churn_date.append(d if d <= end else pd.NaT)
    else:
        churn_date.append(pd.NaT)
churn_date = pd.DatetimeIndex(churn_date)
churned = ~churn_date.isna()

reasons = np.array(["Competitor offer", "Price too high", "Network quality", "Customer service", "Moved / relocation", "Other"])
rsn = []
for i in range(N):
    if not churned[i]: rsn.append(""); continue
    p = np.array([0.27, 0.24, 0.16, 0.13, 0.12, 0.08])
    if internet[i] == "DSL": p[2] += 0.12
    if tickets[i] >= 3: p[3] += 0.12
    if charge[i] > 55: p[1] += 0.10
    rsn.append(rng.choice(reasons, p=p / p.sum()))

df = pd.DataFrame({
    "CustomerID": [f"C{100000+i}" for i in range(N)],
    "JoinDate": join.date, "ChurnDate": [d.date() if pd.notna(d) else None for d in churn_date],
    "Status": np.where(churned, "Churned", "Active"),
    "ChurnReason": rsn, "Gender": gender, "AgeGroup": age,
    "Region": rng.choice(regions, N, p=rp), "Contract": contract, "InternetService": internet,
    "PaymentMethod": payment, "SalesChannel": channel, "MonthlyCharge": charge,
    "SupportTickets": tickets, "SatisfactionScore": csat,
})
# keep only customers active at some point in 2024-2026
df = df[(df.ChurnDate.isna()) | (pd.to_datetime(df.ChurnDate) >= start)].reset_index(drop=True)
df.to_csv("data/Customers.csv", index=False)
print(len(df), df.Status.value_counts().to_dict())
