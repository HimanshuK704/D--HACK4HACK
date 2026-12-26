import pandas as pd
import numpy as np

orders = pd.read_parquet('data/processed/clean_orders.parquet')
orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])

# --- A1: Clean delivered orders, 1 Apr - 30 Nov 2026 IST ---
delivered = orders[(orders['status'] == 'delivered')]
start = pd.Timestamp('2026-04-01')
end = pd.Timestamp('2026-11-30 23:59:59')
a1 = delivered[(delivered['order_ts_ist'] >= start) & (delivered['order_ts_ist'] <= end)]
print(f"A1: {len(a1)}")

# --- A2: October 2026 net revenue (IST) ---
oct_orders = delivered[(delivered['order_ts_ist'] >= '2026-10-01') & (delivered['order_ts_ist'] <= '2026-10-31 23:59:59')]
# Net Revenue = GMV - Discount + Delivery Fee
nr = oct_orders['gmv'] - oct_orders['discount'] + oct_orders['delivery_fee']
print(f"A2: {round(nr.sum(), 0)}")

# --- A3: Avg CM/order September vs November 2026 ---
refunds = pd.read_parquet('data/processed/clean_refunds.parquet')
refunds['refund_ts_ist'] = pd.to_datetime(refunds['refund_ts_ist'])

def compute_cm(df, refunds_df):
    # df: delivered orders dataframe
    df = df.copy()
    # Net Revenue
    df['net_revenue'] = df['gmv'] - df['discount'] + df['delivery_fee']
    # COGS = 76% * GMV
    df['cogs'] = 0.76 * df['gmv']
    # Rider Payout = 32 + 1.50 * delivered_minutes
    df['rider_payout'] = 32.0 + 1.50 * df['delivered_minutes']
    # Packaging = 6
    df['packaging'] = 6.0
    # Payment Gateway: 1.8% * Net Revenue for UPI/card, 0 for COD
    df['pg'] = np.where(df['payment_method'].isin(['UPI', 'card']), 0.018 * df['net_revenue'], 0.0)
    # Refunds: sum from refunds.csv, counted in order's month
    # Map refunds to orders
    refund_map = refunds_df.groupby('order_id')['amount_inr'].sum().to_dict()
    df['refund_amount'] = df['order_id'].map(refund_map).fillna(0.0)
    # CM = Net Revenue - COGS - Rider Payout - Packaging - PG - Refunds
    df['cm'] = df['net_revenue'] - df['cogs'] - df['rider_payout'] - df['packaging'] - df['pg'] - df['refund_amount']
    return df

sep_orders = delivered[(delivered['order_ts_ist'] >= '2026-09-01') & (delivered['order_ts_ist'] <= '2026-09-30 23:59:59')]
nov_orders = delivered[(delivered['order_ts_ist'] >= '2026-11-01') & (delivered['order_ts_ist'] <= '2026-11-30 23:59:59')]

sep_cm = compute_cm(sep_orders, refunds)
nov_cm = compute_cm(nov_orders, refunds)

print(f"A3 Sep avg CM/order: {round(sep_cm['cm'].mean(), 2)}")
print(f"A3 Nov avg CM/order: {round(nov_cm['cm'].mean(), 2)}")
