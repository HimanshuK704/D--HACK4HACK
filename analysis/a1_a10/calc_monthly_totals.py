import pandas as pd
import numpy as np

orders = pd.read_parquet("data/processed/clean_orders.parquet")
refunds = pd.read_parquet("data/processed/clean_refunds.parquet")

orders["order_month_ist"] = pd.to_datetime(orders["order_ts_ist"]).dt.to_period("M").astype(str)
delivered = orders[orders["status"] == "delivered"].copy()
refund_map = refunds.groupby("order_id")["amount_inr"].sum()
delivered["refund_amount"] = delivered["order_id"].map(refund_map).fillna(0.0)

delivered["net_revenue"] = delivered["gmv"] - delivered["discount"] + delivered["delivery_fee"]
delivered["cogs"] = 0.76 * delivered["gmv"]
delivered["rider_payout"] = 32 + 1.5 * delivered["delivered_minutes"]
delivered["packaging"] = 6.0
pg = np.where(delivered["payment_method"].isin(["UPI", "card"]), 0.018 * delivered["net_revenue"], 0.0)
delivered["gateway"] = pg
delivered["cm"] = (delivered["net_revenue"] - delivered["cogs"] - delivered["rider_payout"]
                   - delivered["packaging"] - delivered["gateway"] - delivered["refund_amount"])

rows = []
for m in ["2026-09", "2026-10", "2026-11"]:
    g = delivered[delivered["order_month_ist"] == m]
    n = len(g)
    row = {
        "month": m, "n": n,
        "gmv": g["gmv"].sum(), "discount": g["discount"].sum(), "delivery_fee": g["delivery_fee"].sum(),
        "net_rev": g["net_revenue"].sum(), "cogs": g["cogs"].sum(), "rider": g["rider_payout"].sum(),
        "packaging": g["packaging"].sum(), "gateway": g["gateway"].sum(), "refunds": g["refund_amount"].sum(),
        "cm": g["cm"].sum(),
    }
    for k in ["gmv", "discount", "delivery_fee", "net_rev", "cogs", "rider", "packaging", "gateway", "refunds", "cm"]:
        row[k + "_po"] = row[k] / n
    rows.append(row)

df = pd.DataFrame(rows)
with open("analysis/a1_a10/monthly_totals.txt", "w", encoding="utf-8") as f:
    f.write(df.to_string(float_format=lambda x: f"{x:,.2f}"))
print("done")
