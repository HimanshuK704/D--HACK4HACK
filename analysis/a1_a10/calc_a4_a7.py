import pandas as pd
import numpy as np

orders = pd.read_parquet('data/processed/clean_orders.parquet')
orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])
customers = pd.read_parquet('data/processed/clean_customers.parquet')
customers['signup_ts_ist'] = pd.to_datetime(customers['signup_ts_ist'])

# --- A4: July 2026 cohort retention ---
# Cohort: customers who signed up >= 1 Apr 2026 AND whose first delivered order was in July 2026
signup_cutoff = pd.Timestamp('2026-04-01')
first_order = orders[orders['status'] == 'delivered'].groupby('customer_id')['order_ts_ist'].min().reset_index()
first_order.columns = ['customer_id', 'first_order_ts']
first_order = first_order.merge(customers[['customer_id', 'signup_ts_ist']], on='customer_id', how='left')
cohort = first_order[(first_order['signup_ts_ist'] >= signup_cutoff) & 
                     (first_order['first_order_ts'] >= '2026-07-01') & 
                     (first_order['first_order_ts'] <= '2026-07-31 23:59:59')]
print(f"A4 cohort size: {len(cohort)}")

# Repeat within 720 hours: second delivered order within 720h of first
repeat_count = 0
for _, row in cohort.iterrows():
    cust_orders = orders[(orders['customer_id'] == row['customer_id']) & (orders['status'] == 'delivered')]
    if len(cust_orders) >= 2:
        second = cust_orders.sort_values('order_ts_ist').iloc[1]['order_ts_ist']
        hours_diff = (second - row['first_order_ts']).total_seconds() / 3600
        if hours_diff <= 720:
            repeat_count += 1
print(f"A4 repeat within 720h: {repeat_count} ({round(repeat_count/len(cohort)*100, 2)}%)")

# --- A5: Late vs on-time first order repeat rate ---
# First delivered order between 1 Apr - 31 Aug 2026
first_orders = first_order[(first_order['first_order_ts'] >= '2026-04-01') & 
                           (first_order['first_order_ts'] <= '2026-08-31 23:59:59')]
# Get delivered_minutes and promised_minutes for first order
first_order_details = orders[orders['status'] == 'delivered'].sort_values('order_ts_ist').groupby('customer_id').first().reset_index()
first_orders = first_orders.merge(first_order_details[['customer_id', 'delivered_minutes', 'promised_minutes']], on='customer_id', how='left')
first_orders['late'] = first_orders['delivered_minutes'] > (first_orders['promised_minutes'] + 5)

late_customers = first_orders[first_orders['late']]['customer_id'].tolist()
ontime_customers = first_orders[~first_orders['late']]['customer_id'].tolist()

def repeat_rate_90d(customer_list, first_order_df):
    repeat = 0
    for cid in customer_list:
        fo = first_order_df[first_order_df['customer_id'] == cid]['first_order_ts'].iloc[0]
        cutoff = fo + pd.Timedelta(days=90)
        cust_orders = orders[(orders['customer_id'] == cid) & (orders['status'] == 'delivered') & (orders['order_ts_ist'] > fo) & (orders['order_ts_ist'] <= cutoff)]
        if len(cust_orders) > 0:
            repeat += 1
    return repeat / len(customer_list) * 100 if customer_list else 0

late_rate = repeat_rate_90d(late_customers, first_orders)
ontime_rate = repeat_rate_90d(ontime_customers, first_orders)
print(f"A5 late first order repeat rate (90d): {round(late_rate, 2)}%")
print(f"A5 on-time first order repeat rate (90d): {round(ontime_rate, 2)}%")

# --- A6: Store with highest late delivery share in November 2026 ---
nov = orders[(orders['status'] == 'delivered') & (orders['order_ts_ist'] >= '2026-11-01') & (orders['order_ts_ist'] <= '2026-11-30 23:59:59')]
nov['late'] = nov['delivered_minutes'] > (nov['promised_minutes'] + 5)
late_share = nov.groupby('store_id').apply(lambda x: (x['late'].sum() / len(x) * 100)).sort_values(ascending=False)
print(f"A6 top store by late share: {late_share.index[0]} ({round(late_share.iloc[0], 2)}%)")
# First week late share exceeded 25% - find Monday date
store_id = late_share.index[0]
store_nov = nov[nov['store_id'] == store_id]
# Week starts
store_nov['week_start'] = store_nov['order_ts_ist'].dt.to_period('W-MON').dt.start_time.dt.date
week_late = store_nov.groupby('week_start').apply(lambda x: (x['late'].sum() / len(x) * 100))
print(f"Weekly late share for {store_id}:")
print(week_late.to_string())
# First week where late share exceeded 25%
first_week_25 = week_late[week_late > 25]
if len(first_week_25) > 0:
    print(f"A6 first week exceeded 25%: {first_week_25.index[0]}")

# --- A7: Refund abuse group ---
# Riders with >= 5 late deliveries where refund was issued, refund amount >= 2x rider payout
# This needs investigation - let's look at rider refund patterns
refunds_full = refunds.copy()
# Join refunds to orders
refund_orders = refunds.merge(orders[['order_id', 'rider_id', 'delivered_minutes', 'promised_minutes', 'gmv', 'payment_method']], on='order_id', how='left')
print(f"\nA7: Total refunds joined to orders: {len(refund_orders)}")
# Late delivery refunds
refund_orders['late'] = refund_orders['delivered_minutes'] > (refund_orders['promised_minutes'] + 5)
late_refunds = refund_orders[refund_orders['late']]
print(f"Late delivery refunds: {len(late_refunds)}")
print(f"Unique riders with late refunds: {late_refunds['rider_id'].nunique()}")
# Rider payout for those orders
late_refunds['rider_payout'] = 32.0 + 1.50 * late_refunds['delivered_minutes']
# Group by rider
rider_groups = late_refunds.groupby('rider_id').agg(
    refund_count=('refund_id', 'count'),
    total_refund=('amount_inr', 'sum'),
    total_payout=('rider_payout', 'sum'),
    unique_customers=('order_id', lambda x: orders[orders['order_id'].isin(x)]['customer_id'].nunique())
).reset_index()
# Filter: >= 5 late refunds, total_refund >= 2 * total_payout
abuse = rider_groups[(rider_groups['refund_count'] >= 5) & (rider_groups['total_refund'] >= 2 * rider_groups['total_payout'])]
print(f"\nA7 abuse candidates: {len(abuse)}")
print(abuse.to_string())
