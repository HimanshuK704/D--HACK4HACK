import pandas as pd
import numpy as np

orders = pd.read_parquet('data/processed/clean_orders.parquet')
sessions = pd.read_parquet('data/processed/sessions.parquet')

# --- A8: App version conversion directly from sessions.parquet, no order-level join ---
print("=== A8: App Version Conversion from sessions.parquet ===")

sessions_ist_dt = pd.to_datetime(sessions['date_ist'])
sessions_sn = sessions[
    (sessions_ist_dt >= '2026-09-01') &
    (sessions_ist_dt <= '2026-11-30')
]
print(f"Sep-Nov sessions total: {len(sessions_sn)}")

v49 = sessions_sn[sessions_sn['app_version'] == 4.9]
v50 = sessions_sn[sessions_sn['app_version'] == 5.0]

v49_sessions_sum = int(v49['sessions'].sum())
v49_orders_sum = int(v49['orders_placed'].sum())
v50_sessions_sum = int(v50['sessions'].sum())
v50_orders_sum = int(v50['orders_placed'].sum())

v49_conversion = round(v49_orders_sum / v49_sessions_sum * 100, 3) if v49_sessions_sum > 0 else 0
v50_conversion = round(v50_orders_sum / v50_sessions_sum * 100, 3) if v50_sessions_sum > 0 else 0

print(f"v4.9 conversion: {v49_conversion}%")
print(f"v5.0 conversion: {v50_conversion}%")

city_diffs = []
for city in sorted(v49['city'].unique()):
    v49_city = v49[v49['city'] == city]
    v50_city = v50[v50['city'] == city]

    city_v49_orders = int(v49_city['orders_placed'].sum())
    city_v49_sessions = int(v49_city['sessions'].sum())
    city_v50_orders = int(v50_city['orders_placed'].sum())
    city_v50_sessions = int(v50_city['sessions'].sum())

    if city_v49_sessions > 0 and city_v50_sessions > 0:
        conv49_city = round(city_v49_orders / city_v49_sessions * 100, 3)
        conv50_city = round(city_v50_orders / city_v50_sessions * 100, 3)
        diff = round(conv50_city - conv49_city, 3)
        city_diffs.append((city, conv49_city, conv50_city, diff, city_v49_sessions))
        print(f"  {city}: v4.9={conv49_city:.3f}%, v5.0={conv50_city:.3f}%, diff={diff}pp")

if city_diffs:
    total_w49 = sum(d[4] for d in city_diffs)
    weighted_diff = round(sum(d[3] * d[4] for d in city_diffs) / total_w49, 3)
    print(f"\nWeighted within-city diff (v5.0-v4.9): {weighted_diff}pp")
    for d in city_diffs:
        print(f"  {d[0]}: diff={d[3]}pp weight={d[4]} sessions")

# --- A9: FEST50 analysis ---
print("\n=== A9: FEST50 Existing-Customer Share ===")

fest50 = orders[orders['coupon_code'] == 'FEST50']
print(f"Total FEST50 orders: {len(fest50)}")

fest50_delivered = fest50[fest50['status'] == 'delivered']
print(f"FEST50 delivered orders: {len(fest50_delivered)}")

first_delivered = orders[orders['status'] == 'delivered'].groupby('customer_id')['order_ts_ist'].min().reset_index()
first_delivered.columns = ['customer_id', 'first_order_ts']
existing_before_oct = set(first_delivered[first_delivered['first_order_ts'] < '2026-10-01']['customer_id'])

fest50_delivered_customers = fest50_delivered.merge(
    first_delivered[['customer_id', 'first_order_ts']],
    on='customer_id'
)
existing_fest50 = fest50_delivered_customers[fest50_delivered_customers['customer_id'].isin(existing_before_oct)]
non_existing_fest50 = fest50_delivered_customers[~fest50_delivered_customers['customer_id'].isin(existing_before_oct)]

print(f"FEST50 delivered from existing customers: {len(existing_fest50)}")
print(f"FEST50 delivered from new customers: {len(non_existing_fest50)}")
fest50_existing_pct = round(len(existing_fest50) / len(fest50_delivered) * 100, 2)
print(f"FEST50 existing-customer share: {fest50_existing_pct}%")

oct_nov_delivered = orders[(orders['status'] == 'delivered') &
                           (orders['order_ts_ist'] >= '2026-10-01') &
                           (orders['order_ts_ist'] <= '2026-11-30 23:59:59')]
oct_nov_delivered_customers = oct_nov_delivered.merge(
    first_delivered[['customer_id', 'first_order_ts']],
    on='customer_id'
)
existing_all = oct_nov_delivered_customers[oct_nov_delivered_customers['customer_id'].isin(existing_before_oct)]
non_existing_all = oct_nov_delivered_customers[~oct_nov_delivered_customers['customer_id'].isin(existing_before_oct)]

print(f"All Oct-Nov delivered from existing customers: {len(existing_all)}")
print(f"All Oct-Nov delivered from new customers: {len(non_existing_all)}")
all_existing_pct = round(len(existing_all) / len(oct_nov_delivered) * 100, 2)
print(f"All Oct-Nov existing-customer share: {all_existing_pct}%")

existing_cust_orders = orders[orders['customer_id'].isin(existing_before_oct)]

aug_sep_existing = existing_cust_orders[
    (existing_cust_orders['order_ts_ist'] >= '2026-08-01') &
    (existing_cust_orders['order_ts_ist'] <= '2026-08-31 23:59:59')
]
oct_nov_existing = existing_cust_orders[
    (existing_cust_orders['order_ts_ist'] >= '2026-10-01') &
    (existing_cust_orders['order_ts_ist'] <= '2026-11-30 23:59:59')
]

aug_sep_avg_gmv = round(aug_sep_existing['gmv'].mean(), 2) if len(aug_sep_existing) > 0 else 0
oct_nov_avg_gmv = round(oct_nov_existing['gmv'].mean(), 2) if len(oct_nov_existing) > 0 else 0
change = round(oct_nov_avg_gmv - aug_sep_avg_gmv, 2)
pct_change = round((oct_nov_avg_gmv - aug_sep_avg_gmv) / aug_sep_avg_gmv * 100, 2) if aug_sep_avg_gmv != 0 else 0

print(f"\nExisting-customer GMV:")
print(f"  Aug-Sep 2026: {aug_sep_avg_gmv}")
print(f"  Oct-Nov 2026: {oct_nov_avg_gmv}")
print(f"  Change: {change} ({pct_change}%)")

# --- A10: CAC per channel for Oct 2026 ---
print("\n=== A10: CAC per Channel (Oct 2026) ===")

marketing = pd.read_parquet('data/processed/marketing.parquet')
marketing['date_ist_dt'] = pd.to_datetime(marketing['date_ist'])

oct_marketing = marketing[
    (marketing['date_ist_dt'] >= '2026-10-01') &
    (marketing['date_ist_dt'] <= '2026-10-31')
]

spend_by_channel = oct_marketing.groupby('channel')['spend_inr'].sum()
print("Oct 2026 Marketing Spend by Channel:")
for ch in spend_by_channel.index:
    s = spend_by_channel[ch]
    print(f"  {ch}: {s:.2f}")

customers = pd.read_parquet('data/processed/clean_customers.parquet')
customers['signup_ts_ist_dt'] = pd.to_datetime(customers['signup_ts_ist'])

oct_new_customers = customers[
    (customers['signup_ts_ist_dt'] >= '2026-10-01') &
    (customers['signup_ts_ist_dt'] <= '2026-10-31')
]

new_cust_by_channel = oct_new_customers.groupby('acquisition_channel').size()
print("\nNew Oct 2026 Customers by Channel:")
for ch in sorted(new_cust_by_channel.index):
    n = new_cust_by_channel[ch]
    print(f"  {ch}: {n}")

print("\nCAC per Channel:")
cac_results = {}
for ch in spend_by_channel.index:
    if ch in new_cust_by_channel.index and new_cust_by_channel[ch] > 0:
        cac = round(spend_by_channel[ch] / new_cust_by_channel[ch], 2)
    else:
        cac = 0
    cac_results[ch] = cac
    print(f"  {ch}: {cac:.2f}")

output_lines = [
    f"A8: v4.9 conversion = {v49_conversion}%, v5.0 conversion = {v50_conversion}%",
]
if city_diffs:
    output_lines.append(f"A8: Weighted within-city diff (v5.0-v4.9) = {weighted_diff}pp")
output_lines.extend([
    f"A9: FEST50 existing-customer share = {fest50_existing_pct}%",
    f"A9: All Oct-Nov existing-customer share = {all_existing_pct}%",
    f"A9: Existing-customer GMV Aug-Sep = {aug_sep_avg_gmv}, Oct-Nov = {oct_nov_avg_gmv}, Change = {change} ({pct_change}%)",
])
for ch, cac in cac_results.items():
    output_lines.append(f"A10: {ch} CAC = {cac:.2f}")

with open('analysis/a1_a10/a8_a10_results.txt', 'w', encoding='utf-8') as f:
    for line in output_lines:
        f.write(line + '\n')

print("\n=== Results written to analysis/a1_a10/a8_a10_results.txt ===")
print("Done.")
