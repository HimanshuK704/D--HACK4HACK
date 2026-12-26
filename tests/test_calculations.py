import pytest
import pandas as pd
import numpy as np
import os

@pytest.fixture
def load_processed_data():
    data_dir = "D:/HACK4HACK/data/processed"
    if not os.path.exists(os.path.join(data_dir, "clean_orders.parquet")):
        pytest.skip("Processed data not available")
    orders = pd.read_parquet(os.path.join(data_dir, "clean_orders.parquet"))
    refunds = pd.read_parquet(os.path.join(data_dir, "clean_refunds.parquet"))
    return orders, refunds

def test_a1_delivered_orders_count(load_processed_data):
    orders, _ = load_processed_data
    orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])
    delivered = orders[orders['status'] == 'delivered']
    start = pd.Timestamp('2026-04-01')
    end = pd.Timestamp('2026-11-30 23:59:59')
    a1 = delivered[(delivered['order_ts_ist'] >= start) & (delivered['order_ts_ist'] <= end)]
    assert len(a1) == 473660, f"Expected 473,660 delivered orders, got {len(a1)}"

def test_a2_net_revenue(load_processed_data):
    orders, _ = load_processed_data
    orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])
    delivered = orders[orders['status'] == 'delivered']
    oct_orders = delivered[(delivered['order_ts_ist'] >= '2026-10-01') & (delivered['order_ts_ist'] <= '2026-10-31 23:59:59')]
    nr = oct_orders['gmv'] - oct_orders['discount'] + oct_orders['delivery_fee']
    assert round(nr.sum(), 0) == 24441777, f"Expected 24,441,777, got {round(nr.sum(), 0)}"

def test_a3_contribution_margin(load_processed_data):
    orders, refunds = load_processed_data
    orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])
    delivered = orders[orders['status'] == 'delivered']

    def compute_cm(df, refunds_df):
        df = df.copy()
        df['net_revenue'] = df['gmv'] - df['discount'] + df['delivery_fee']
        df['cogs'] = 0.76 * df['gmv']
        df['rider_payout'] = 32.0 + 1.50 * df['delivered_minutes']
        df['packaging'] = 6.0
        df['pg'] = np.where(df['payment_method'].isin(['UPI', 'card']), 0.018 * df['net_revenue'], 0.0)
        refund_map = refunds_df.groupby('order_id')['amount_inr'].sum().to_dict()
        df['refund_amount'] = df['order_id'].map(refund_map).fillna(0.0)
        df['cm'] = df['net_revenue'] - df['cogs'] - df['rider_payout'] - df['packaging'] - df['pg'] - df['refund_amount']
        return df

    sep_orders = delivered[(delivered['order_ts_ist'] >= '2026-09-01') & (delivered['order_ts_ist'] <= '2026-09-30 23:59:59')]
    nov_orders = delivered[(delivered['order_ts_ist'] >= '2026-11-01') & (delivered['order_ts_ist'] <= '2026-11-30 23:59:59')]

    sep_cm = compute_cm(sep_orders, refunds)
    nov_cm = compute_cm(nov_orders, refunds)

    assert round(sep_cm['cm'].mean(), 2) == 18.13, f"Sep CM expected 18.13, got {round(sep_cm['cm'].mean(), 2)}"
    assert round(nov_cm['cm'].mean(), 2) == -69.92, f"Nov CM expected -69.92, got {round(nov_cm['cm'].mean(), 2)}"
