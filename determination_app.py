import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="OrthoMed vs HaloMD", layout="wide")

# Data
buckets = ['0-30', '31-60', '61-90', '91-120', '121+']
orthomed = [4876, 3745, 1053, 1770, 1868]
halomd = [69909, 86471, 23088, 12553, 14470]

st.title("OrthoMed vs HaloMD Determination Time Distribution")
st.write("Year: 2025 | Quarter: Q2")

fig = go.Figure()

# Big back bar = HaloMD
fig.add_trace(go.Bar(
    x=buckets,
    y=halomd,
    name='HaloMD',
    width=[0.65] * len(buckets),
    opacity=0.85
))

# Small front bar = OrthoMed inside HaloMD
fig.add_trace(go.Bar(
    x=buckets,
    y=orthomed,
    name='OrthoMed',
    width=[0.32] * len(buckets),
    opacity=1.0
))

fig.update_layout(
    barmode='overlay',
    xaxis_title='Determination Time Bucket',
    yaxis_title='Number of Claims',
    height=650
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Data")
st.dataframe({
    "time_bucket": buckets,
    "orthomed_claims": orthomed,
    "halomd_claims": halomd
})