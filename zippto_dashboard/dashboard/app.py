from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", layout="wide")

@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "data.csv.gz")

df = load()
st.title("Zippto Night Owl: do late-night orders make money?")

st.sidebar.header("Filters")
since = st.sidebar.checkbox("Since launch only (28 Sep 2026)", value=True)
if since:
    df = df[df.since_launch]

def pick(label, col):
    chosen = st.sidebar.multiselect(label, sorted(df[col].dropna().unique()), placeholder="All")
    return df[df[col].isin(chosen)] if chosen else df

df = pick("City", "city")
df = pick("Day / Night", "period")
df = pick("Hour band (IST)", "hour_band")
df = pick("Week starting", "week")
df = pick("Experiment group", "group")

if df.empty:
    st.warning("No orders match these filters.")
    st.stop()

k = st.columns(6)
k[0].metric("Orders", f"{len(df):,}")
k[1].metric("GMV", f"₹{df.gmv.sum() / 1e7:.2f} cr")
k[2].metric("AOV", f"₹{df.gmv.mean():.2f}")
k[3].metric("Margin / order", f"₹{df.margin.mean():.2f}")
k[4].metric("Repeat rate", f"{(df.customer_id.value_counts() >= 2).mean():.2%}")
k[5].metric("On-time", f"{df.on_time.mean():.2%}")

def summary(by):
    g = df.groupby(by)
    t = g.agg(orders=("gmv", "size"), gmv=("gmv", "sum"), aov=("gmv", "mean"),
              margin_per_order=("margin", "mean"), on_time_pct=("on_time", "mean"))
    t["on_time_pct"] *= 100
    per_customer = df.groupby([by, "customer_id"]).size()
    t["repeat_pct"] = (per_customer >= 2).groupby(level=0).mean() * 100
    return t.round(2)

left, right = st.columns(2)
left.subheader("Margin per order by hour band")
left.bar_chart(df.groupby("hour_band").margin.mean())
right.subheader("Margin per order by city")
right.bar_chart(df.groupby("city").margin.mean())

st.subheader("Weekly orders by experiment group")
st.line_chart(df.groupby(["week", "group"]).size().unstack())
st.subheader("Weekly margin per order")
st.line_chart(df.groupby("week").margin.mean())

st.subheader("Drill-down: city → store → week")
st.dataframe(summary("city"))
city = st.selectbox("Choose a city", sorted(df.city.unique()))
df = df[df.city == city]
st.dataframe(summary("store_id"))
store = st.selectbox("Choose a store", sorted(df.store_id.unique()))
df = df[df.store_id == store]
st.dataframe(summary("week"))

st.caption("Margin = 22% of (GMV − discount) + delivery fee − rider − packaging − night store cost. "
           "Store cost is averaged over each city's night orders since launch. Refunds are not deducted. "
           "Repeat rate = % of customers with 2 or more orders within the current filters.")
