import streamlit as st
import joblib
import json
import numpy as np

model = joblib.load('linear_mmm_model.pkl')
with open('mmm_model_features.json', 'r') as f:
    feature_names = json.load(f)

st.set_page_config(page_title="MMM Budget Optimizer", layout="wide")
st.title("Marketing Mix Modeling — Budget Simulator")
st.markdown("Adjust your marketing spend and see the predicted revenue impact.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Paid Spend")
    google_paid = st.slider("Google Paid Search Spend ($)", 0, 500000, 50000, step=1000)
    google_shopping = st.slider("Google Shopping Spend ($)", 0, 500000, 20000, step=1000)
    google_pmax = st.slider("Google PMax Spend ($)", 0, 500000, 15000, step=1000)
    meta_facebook = st.slider("Meta Facebook Spend ($)", 0, 500000, 30000, step=1000)
    meta_instagram = st.slider("Meta Instagram Spend ($)", 0, 500000, 25000, step=1000)

with col2:
    st.subheader("Organic & Other Clicks")
    email_clicks = st.slider("Email Clicks", 0, 100000, 5000, step=500)
    organic_clicks = st.slider("Organic Search Clicks", 0, 100000, 8000, step=500)
    direct_clicks = st.slider("Direct Clicks", 0, 100000, 3000, step=500)
    branded_clicks = st.slider("Branded Search Clicks", 0, 100000, 2000, step=500)

st.subheader("Time Period")
tcol1, tcol2, tcol3 = st.columns(3)
with tcol1:
    year = st.selectbox("Year", [2024, 2025, 2026], index=2)
with tcol2:
    month = st.selectbox("Month", list(range(1, 13)), index=4)
with tcol3:
    day_of_week = st.selectbox("Day of Week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], index=5)
    day_map = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}

st.divider()

inputs = {
    "GOOGLE_PAID_SEARCH_SPEND": google_paid,
    "GOOGLE_SHOPPING_SPEND": google_shopping,
    "GOOGLE_PMAX_SPEND": google_pmax,
    "META_FACEBOOK_SPEND": meta_facebook,
    "META_INSTAGRAM_SPEND": meta_instagram,
    "EMAIL_CLICKS": email_clicks,
    "ORGANIC_SEARCH_CLICKS": organic_clicks,
    "DIRECT_CLICKS": direct_clicks,
    "BRANDED_SEARCH_CLICKS": branded_clicks,
    "year": year,
    "month": month,
    "day_of_week": day_map[day_of_week],
}

X = np.array([inputs[f] for f in feature_names]).reshape(1, -1)
predicted_revenue = model.predict(X)[0]

total_spend = google_paid + google_shopping + google_pmax + meta_facebook + meta_instagram
roi = predicted_revenue / (total_spend + 1)

mcol1, mcol2, mcol3 = st.columns(3)
mcol1.metric("Predicted Revenue", f"${predicted_revenue:,.0f}")
mcol2.metric("Total Ad Spend", f"${total_spend:,.0f}")
mcol3.metric("Estimated ROI", f"{roi:.2f}x")

st.subheader("Channel Spend Breakdown")
channel_data = {
    "Google Paid Search": google_paid,
    "Google Shopping": google_shopping,
    "Google PMax": google_pmax,
    "Meta Facebook": meta_facebook,
    "Meta Instagram": meta_instagram,
}
st.bar_chart(channel_data)
