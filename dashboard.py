import streamlit as st
import plotly.express as px
from query import (
    total_succesful_orders, Customers_demography, 
    Monthly_Orders, top_5_states_rev, customer_retention,
    top_sellers_by_revenue, low_rated_categ, payement_analysis,
    customer_seg, _time,high_rated_categ
)

st.set_page_config(page_title="E-Commerce Analysis", layout="wide")
st.title("🛒 Brazilian E-Commerce Analysis")

# ── KPI Cards ──────────────────────────────────────
col1, col2, col3 = st.columns(3)

with col1:
    total = total_succesful_orders()
    st.metric("✅ Successful Orders", f"{total.iloc[0,0]:,}")

with col2:
    retention = customer_retention()
    st.metric("🔄 Retention Rate", f"{retention.iloc[0]['retention_rate']}%")

with col3:
    payment = payement_analysis()
    delivered = payment[payment['order_status'] == 'delivered']['total_payments'].values[0]
    st.metric("💰 Total Revenue (Delivered)", f"R$ {delivered:,.0f}")

st.divider()

# ── Monthly Orders + Payment Pie ───────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Monthly Orders 2017")
    df = Monthly_Orders()
    fig = px.bar(df, x='month_name', y='total_orders',
                 color='total_orders', color_continuous_scale='Blues',
                 labels={'month_name': 'Month', 'total_orders': 'Orders'})
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    st.caption("📌 November peak — Black Friday effect")

with col2:
    st.subheader("📦 Revenue by Order Status")
    df = payement_analysis()
    fig = px.pie(df, names='order_status', values='total_payments',
                 color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ── Top States ─────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("🗺️ Top 5 States by Revenue")
    df = top_5_states_rev()
    fig = px.bar(df, x='customer_state', y='total_payments',
                 text='percentage_of_total',
                 color='total_payments', color_continuous_scale='Greens',
                 labels={'customer_state': 'State', 'total_payments': 'Revenue'})
    fig.update_traces(texttemplate='%{text}%', textposition='outside')
    st.plotly_chart(fig, use_container_width=True)
    st.caption("📌 SP alone = 37% of total revenue — high concentration risk")

with col2:
    st.subheader("👥 Top 5 States by Customers")
    df = Customers_demography()
    fig = px.bar(df, x='customer_state', y='count_of_customers',
                 color='count_of_customers', color_continuous_scale='Purples',
                 labels={'customer_state': 'State', 'count_of_customers': 'Customers'})
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ── Sellers + Low Rated ────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 10 Sellers by Revenue")
    df = top_sellers_by_revenue()
    fig = px.bar(df, x='ranks', y='total_revenue',
                 hover_data=['seller'],
                 color='total_revenue', color_continuous_scale='Oranges',
                 labels={'ranks': 'Rank', 'total_revenue': 'Revenue'})
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("⭐ Lowest Rated Categories")
    df = low_rated_categ()
    fig = px.bar(df, x='avg_review_score',
                 y='product_category_name_english',
                 orientation='h',
                 color='avg_review_score',
                 color_continuous_scale='Reds_r',
                 labels={'product_category_name_english': 'Category',
                         'avg_review_score': 'Avg Score'})
    st.plotly_chart(fig, use_container_width=True)
st.subheader("top_products")
top_r=high_rated_categ()
fig = px.bar(top_r, x='avg_review_score',
                 y='product_category_name_english',
                 orientation='h',
                 color='avg_review_score',
                 color_continuous_scale='Reds_r',
                 labels={'product_category_name_english': 'Category',
                         'avg_review_score': 'Avg Score'})
st.plotly_chart(fig, use_container_width=True)


st.divider()

# ── Delivery Time + Avg Order Value ───────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("🚚 Slowest Delivery States")
    df = _time()
    fig = px.bar(df, x='avg_delivery_days', y='customer_state',
                 orientation='h',
                 color='avg_delivery_days', color_continuous_scale='Reds',
                 labels={'customer_state': 'State',
                         'avg_delivery_days': 'Avg Days'})
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig, use_container_width=True)
    st.caption("📌 High delivery time = low review scores")

with col2:
    st.subheader("💳 Avg Order Value by State")
    df = customer_seg()
    fig = px.bar(df, x='customer_state', y='avg_order_value',
                 color='avg_order_value', color_continuous_scale='Teal',
                 labels={'customer_state': 'State',
                         'avg_order_value': 'Avg Order Value'})
    st.plotly_chart(fig, use_container_width=True)
    