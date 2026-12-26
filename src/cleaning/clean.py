import pandas as pd
import numpy as np
from datetime import timedelta

# --- IST timezone conversion ---
IST_OFFSET = timedelta(hours=5, minutes=30)

def utc_to_ist(series):
    """Convert UTC datetime series to IST."""
    dt = pd.to_datetime(series, utc=True)
    return dt.dt.tz_convert('Asia/Kolkata')

def to_ist_naive(series):
    """Convert UTC to IST and return naive datetime."""
    dt = pd.to_datetime(series, utc=True)
    return dt.dt.tz_convert('Asia/Kolkata').dt.tz_localize(None)

def load_raw():
    orders = pd.read_csv('data/raw/orders.csv')
    customers = pd.read_csv('data/raw/customers.csv')
    refunds = pd.read_csv('data/raw/refunds.csv')
    stores = pd.read_csv('data/raw/stores.csv')
    marketing = pd.read_csv('data/raw/marketing_spend.csv')
    sessions = pd.read_csv('data/raw/app_sessions_daily.csv')
    return orders, customers, refunds, stores, marketing, sessions

def clean_customers(df):
    df = df.copy()
    # Remove QA accounts
    df = df[~df['customer_id'].str.startswith('QA')]
    # Convert signup to IST
    df['signup_ts_ist'] = to_ist_naive(df['signup_ts_utc'])
    df['signup_date_ist'] = df['signup_ts_ist'].dt.date
    return df

def clean_orders(df, customers_df):
    df = df.copy()
    # Remove exact duplicates
    df = df.drop_duplicates()
    # Exclude QA accounts
    df = df[~df['customer_id'].str.startswith('QA')]
    # Exclude S000 store
    df = df[df['store_id'] != 'S000']
    # Convert timestamps to IST
    df['order_ts_ist'] = to_ist_naive(df['order_ts_utc'])
    df['order_date_ist'] = df['order_ts_ist'].dt.date
    df['order_month_ist'] = df['order_ts_ist'].dt.to_period('M').astype(str)
    df['order_week_ist'] = df['order_ts_ist'].dt.to_period('W').dt.start_time.dt.date
    # Monday-based week start
    df['week_start_ist'] = df['order_ts_ist'].dt.to_period('W-MON').dt.start_time.dt.date

    # Currency normalization: P stores (P01, P02, P03) recorded GMV, discount, delivery_fee
    # in paise (100x) starting Sep 15 2026 00:00 IST due to POS billing system change.
    p_stores = ['P01', 'P02', 'P03']
    currency_cutoff = pd.Timestamp('2026-09-15 00:00:00')
    mask = df['store_id'].isin(p_stores) & (df['order_ts_ist'] >= currency_cutoff)
    for col in ['gmv', 'discount', 'delivery_fee']:
        df.loc[mask, col] = df.loc[mask, col] / 100.0
    return df

def clean_refunds(df):
    df = df.copy()
    df['refund_ts_ist'] = to_ist_naive(df['refund_ts_utc'])
    return df

def investigate_currency(orders):
    """Check if any stores have abnormally high GMV (suggesting cents/paise units)."""
    stats = orders.groupby('store_id')['gmv'].agg(['mean', 'median', 'max'])
    # Stores with mean GMV > 10x typical (typical ~400) might be in different units
    print("Store GMV means:")
    print(stats.sort_values('mean', ascending=False))
    return stats

if __name__ == '__main__':
    orders, customers, refunds, stores, marketing, sessions = load_raw()
    print(f"Raw orders: {len(orders)}")
    orders_clean = clean_orders(orders, customers)
    print(f"Clean orders: {len(orders_clean)}")
    customers_clean = clean_customers(customers)
    print(f"Clean customers: {len(customers_clean)}")
    refunds_clean = clean_refunds(refunds)
    print(f"Refunds: {len(refunds_clean)}")
    # Save
    orders_clean.to_parquet('data/processed/clean_orders.parquet', index=False)
    customers_clean.to_parquet('data/processed/clean_customers.parquet', index=False)
    refunds_clean.to_parquet('data/processed/clean_refunds.parquet', index=False)
    stores.to_parquet('data/processed/stores.parquet', index=False)
    marketing.to_parquet('data/processed/marketing.parquet', index=False)
    sessions.to_parquet('data/processed/sessions.parquet', index=False)
    print("Saved processed data")
    investigate_currency(orders_clean)
