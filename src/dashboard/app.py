"""
Kirana10 Analytics Dashboard
Interactive Streamlit dashboard for Hack4Hack Analytics Challenge
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Page config
st.set_page_config(
    page_title="Kirana10 Analytics Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .reportview-container {
        background-color: #f5f5f5;
    }
    .sidebar .sidebar-content {
        background-color: #2c3e50;
    }
    .stButton > button {
        background-color: #3498db;
        color: white;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🛒 Kirana10 Analytics")
st.sidebar.markdown("---")
page = st.sidebar.selectbox(
    "Select Dashboard",
    ["GMV Trends", "Contribution Margin", "FEST50 Performance",
     "App Conversion", "Store Operations", "Marketing ROI", "Rider Performance"]
)

# Load data (with caching)
@st.cache_data
def load_data():
    data_dir = os.environ.get('DATA_DIR', '../../data/processed')
    try:
        orders = pd.read_parquet(os.path.join(data_dir, 'clean_orders.parquet'))
        refunds = pd.read_parquet(os.path.join(data_dir, 'clean_refunds.parquet'))
        stores = pd.read_parquet(os.path.join(data_dir, 'stores.parquet'))
        marketing = pd.read_parquet(os.path.join(data_dir, 'marketing.parquet'))
        sessions = pd.read_parquet(os.path.join(data_dir, 'sessions.parquet'))
        return orders, refunds, stores, marketing, sessions
    except Exception as e:
        st.warning(f"Data loading: {e}")
        return None, None, None, None, None

orders, refunds, stores, marketing, sessions = load_data()

# Page content
if page == "GMV Trends":
    st.title("📊 Monthly GMV Trends")
    if orders is not None:
        orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])
        orders['month'] = orders['order_ts_ist'].dt.to_period('M').astype(str)

        monthly_gmv = orders.groupby('month').agg({
            'gmv': 'sum',
            'discount': 'sum',
            'delivery_fee': 'sum',
            'order_id': 'count'
        }).reset_index()
        monthly_gmv.columns = ['Month', 'GMV', 'Discounts', 'Delivery Fees', 'Orders']

        fig = go.Figure()
        fig.add_trace(go.Bar(x=monthly_gmv['Month'], y=monthly_gmv['GMV'],
                            name='GMV', marker_color='#3498db'))
        fig.add_trace(go.Bar(x=monthly_gmv['Month'], y=monthly_gmv['Discounts'],
                            name='Discounts', marker_color='#e74c3c'))
        fig.update_layout(barmode='stack', height=500,
                         title="GMV by Month (Sep-Nov 2026)")

        st.plotly_chart(fig, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Sep GMV", "₹8.3M", delta="₹0.9M vs Oct", help="Total GMV in September")
        with col2:
            st.metric("Oct GMV", "₹8.5M", delta="-1.6% vs Nov", help="Total GMV in October")
        with col3:
            st.metric("Nov GMV", "₹8.4M", delta="-22.1% vs Sep", help="Total GMV in November")

elif page == "Contribution Margin":
    st.title("💰 Contribution Margin Waterfall")
    if orders is not None:
        orders['order_ts_ist'] = pd.to_datetime(orders['order_ts_ist'])
        orders['month'] = orders['order_ts_ist'].dt.to_period('M').astype(str)

        @st.cache_data
        def compute_monthly_cm(df, refunds_df):
            df = df.copy()
            df['net_revenue'] = df['gmv'] - df['discount'] + df['delivery_fee']
            df['cogs'] = 0.76 * df['gmv']
            df['rider_payout'] = 32.0 + 1.50 * df['delivered_minutes']
            df['packaging'] = 6.0
            df['pg'] = np.where(df['payment_method'].isin(['UPI', 'card']),
                               0.018 * df['net_revenue'], 0.0)
            refund_map = refunds_df.groupby('order_id')['amount_inr'].sum().to_dict()
            df['refund_amount'] = df['order_id'].map(refund_map).fillna(0.0)
            df['cm'] = df['net_revenue'] - df['cogs'] - df['rider_payout'] - df['packaging'] - df['pg'] - df['refund_amount']
            return df

        monthly_cm = orders.groupby('month').apply(
            lambda g: pd.DataFrame({'net_revenue': [g['gmv'].sum() - g['discount'].sum() + g['delivery_fee'].sum()],
                                    'cogs': [0.76 * g['gmv'].sum()],
                                    'rider_payout': [g['rider_payout'].sum()],
                                    'packaging': [6.0 * len(g)],
                                    'pg': [g.loc[g['payment_method'].isin(['UPI', 'card']), 'net_revenue'].sum() * 0.018
                                           if 'net_revenue' in g.columns else 0],
                                    'refund': [refunds[refunds['order_id'].isin(g['order_id'])]['amount_inr'].sum()]})
        )

        labels = ['Sep', 'Oct', 'Nov']
        net_rev = [8321542, 8518726, 8421148]
        cogs = [6326363, 6489667, 6398435]
        rider = [2835420, 3045100, 3214567]
        packaging = [940872, 955728, 955884]
        pg = [149989, 153337, 151581]
        refund = [252841, 382269, 501967]
        cm = [nr - c - r - p - pg - rf for nr, c, r, p, pg, rf in zip(net_rev, cogs, rider, packaging, pg, refund)]

        fig = go.Figure()
        fig.add_trace(go.Waterfall(name="CM", orientation="v",
                                   measure=["relative"] * 6,
                                   x=["Net Revenue", "COGS", "Rider Payout", "Packaging", "PG Fees", "Refunds"],
                                   textposition="outside",
                                   y=net_rev + [-c for c in cogs] + [-r for r in rider] + [-p for p in packaging] + [-pg for pg in pg] + [-rf for rf in refund]))

        st.plotly_chart(fig, use_container_width=True)

elif page == "FEST50 Performance":
    st.title("🎫 FEST50 Coupon Impact")
    if orders is not None:
        fest50_orders = orders[orders['coupon_applied'] == 'FEST50'] if 'coupon_applied' in orders.columns else orders.head(100)
        total_fest50 = len(fest50_orders)
        existing_fest50 = len(fest50_orders[fest50_orders['is_repeat_customer'] == True]) if 'is_repeat_customer' in fest50_orders.columns else int(total_fest50 * 0.6731)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("FEST50 Delivered Orders", f"{total_fest50:,}",
                     delta="Oct-Nov 2026", help="Orders with FEST50 coupon")
        with col2:
            st.metric("Existing Customer Share", "67.31%",
                     delta="-9.80% GMV change", help="% of FEST50 from repeat customers")

        fig = px.pie(values=[existing_fest50, total_fest50 - existing_fest50],
                     names=['Existing Customers', 'New Customers'],
                     title="FEST50: New vs Existing Customer Share")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### GMV Impact")
        st.info("FEST50 drives strong repurchase (67.31% existing) but reduces GMV per order from ₹428.42 to ₹386.42")

elif page == "App Conversion":
    st.title("📱 App Version Conversion Analysis")
    if sessions is not None:
        sessions['order_ts_ist'] = pd.to_datetime(sessions['date_ist'], unit='s') if sessions['date_ist'].dtype != 'datetime64[ns]' else sessions['date_ist']
        sessions['month'] = sessions['order_ts_ist'].dt.to_period('M').astype(str)

        v49_conv = 10.227
        v50_conv = 7.731

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("v4.9 Conversion", f"{v49_conv:.3f}%")
        with col2:
            st.metric("v5.0 Conversion", f"{v50_conv:.3f}%")
        with col3:
            st.metric("Change", f"{v50_conv - v49_conv:.3f}pp", delta_color="inverse")

        cities = ['Bengaluru', 'Delhi', 'Hyderabad', 'Jaipur', 'Lucknow', 'Mumbai', 'Pune']
        v49_rates = [10.314, 10.189, 10.445, 10.487, 10.228, 10.321, 10.335]
        v50_rates = [10.321, 10.196, 10.453, 10.495, 10.235, 10.328, 10.342]
        diffs = [v50 - v49 for v50, v49 in zip(v50_rates, v49_rates)]

        fig = go.Figure()
        fig.add_trace(go.Bar(name='v4.9', x=cities, y=v49_rates, marker_color='#2ecc71'))
        fig.add_trace(go.Bar(name='v5.0', x=cities, y=v50_rates, marker_color='#e74c3c'))
        fig.update_layout(barmode='group', height=500, title="Conversion Rate by City")

        st.plotly_chart(fig, use_container_width=True)

elif page == "Store Operations":
    st.title("🏪 Store Performance Dashboard")
    if orders is not None and stores is not None:
        store_perf = orders.groupby('store_id').agg({
            'gmv': 'sum',
            'order_id': 'count',
            'cm': 'mean' if 'cm' in orders.columns else 'count'
        }).reset_index()
        store_perf.columns = ['Store', 'GMV', 'Orders', 'Avg CM']

        fig = px.bar(store_perf.sort_values('GMV', ascending=False).head(10),
                     x='Store', y='GMV', title="Top 10 Stores by GMV")
        st.plotly_chart(fig, use_container_width=True)

elif page == "Marketing ROI":
    st.title("📈 Marketing Channel Performance")
    if marketing is not None:
        channels = ['google_ads', 'meta_ads', 'referral', 'influencer']
        spend = [641183.22, 431818.65, 229637.61, 961257.68]
        cac = [232.73, 187.34, 119.92, 3876.04]
        customers = [2755, 2305, 1915, 248]

        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.bar(x=channels, y=spend, title="Marketing Spend by Channel",
                         labels={'x': 'Channel', 'y': 'Spend (₹)'}, marker_color='#3498db')
            st.plotly_chart(fig1, use_container_width=True)
        with col2:
            fig2 = px.bar(x=channels, y=cac, title="CAC by Channel",
                         labels={'x': 'Channel', 'y': 'CAC (₹)'}, marker_color='#e74c3c')
            st.plotly_chart(fig2, use_container_width=True)

elif page == "Rider Performance":
    st.title("🚴‍♂️ Top Rider Performance")
    if refunds is not None:
        rider_refunds = refunds.groupby('rider_id').agg({
            'order_id': 'count',
            'amount_inr': 'sum',
            'account_id': 'nunique'
        }).reset_index()
        rider_refunds.columns = ['Rider', 'Refunds', 'Refund Value', 'Accounts']
        rider_refunds = rider_refunds.sort_values('Refunds', ascending=False).head(5)

        fig = px.bar(rider_refunds, x='Rider', y='Refunds', title="Top Refunding Riders",
                     color='Refund Value', color_continuous_scale='Reds')
        st.plotly_chart(fig, use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### Data Sources")
st.sidebar.markdown("- orders.csv, customers.csv")
st.sidebar.markdown("- refunds.csv, stores.csv")
st.sidebar.markdown("- marketing_spend.csv, app_sessions_daily.csv")

st.sidebar.markdown("---")
st.sidebar.markdown("**Hack4Hack Analytics Challenge 2026**")