# =========================================================
# SMART FOOD WASTE MANAGEMENT DASHBOARD
# PREMIUM GREEN ENTERPRISE UI
# =========================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Smart Food Waste Management",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(16,185,129,0.10), transparent 30%),
        radial-gradient(circle at bottom right, rgba(34,197,94,0.08), transparent 30%),
        linear-gradient(
            135deg,
            #03110A 0%,
            #041B12 45%,
            #06140E 100%
        );
    color: #F0FDF4;
}

/* MAIN CONTAINER */

.block-container {
    padding-top: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1600px;
}

/* HIDE STREAMLIT */

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* TITLE */

.main-title{
    font-size:2.6rem;
    font-weight:800;
    color:#F8FAFC;
    margin-bottom:0.4rem;
}

.subtitle{
    color:#7FA78D;
    font-size:0.8rem;
    margin-bottom:2rem;
}

/* SECTION */

.section-box{
    background: rgba(4,20,14,0.78);
    border:1px solid rgba(34,197,94,0.08);
    border-radius:20px;
    padding:22px;
    margin-bottom:22px;
    backdrop-filter: blur(10px);
}

.section-title{
    color:#F8FAFC;
    font-size:0.95rem;
    font-weight:700;
    margin-bottom:1.3rem;
}

/* METRIC */

[data-testid="metric-container"]{
    background: transparent;
    border:none;
    box-shadow:none;
    padding:0;
}

[data-testid="metric-container"] label{
    color:#7FA78D !important;
    font-size:0.7rem !important;
    text-transform:uppercase;
}

[data-testid="stMetricValue"]{
    color:#F8FAFC !important;
    font-size:1.9rem !important;
    font-weight:700;
}

/* TABLE */

.stDataFrame{
    border-radius:14px;
    overflow:hidden;
}

/* FOOTER */

.footer{
    text-align:center;
    color:#6B8A74;
    font-size:0.75rem;
    padding-top:20px;
    padding-bottom:10px;
    line-height:1.8;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# COLORS
# =========================================================

PRIMARY   = "#22D3EE"
GREEN     = "#22C55E"
ACCENT    = "#84CC16"

TEXT      = "#F0FDF4"
MUTED     = "#7FA78D"

# =========================================================
# MATPLOTLIB STYLE
# =========================================================

plt.rcParams.update({

    "figure.facecolor": "#06140E",
    "axes.facecolor": "#06140E",

    "axes.edgecolor": "#103322",

    "axes.labelcolor": MUTED,

    "axes.spines.top": False,
    "axes.spines.right": False,

    "text.color": TEXT,

    "xtick.color": MUTED,
    "ytick.color": MUTED,

    "grid.color": "#103322",
    "grid.linestyle": "--",
    "grid.alpha": 0.25,

    "font.size": 10,
})

# =========================================================
# AXIS STYLE
# =========================================================

def style_ax(ax):

    ax.grid(True)

    ax.spines['left'].set_color("#103322")
    ax.spines['bottom'].set_color("#103322")

    ax.tick_params(length=0)

# =========================================================
# LOAD DATASET
# =========================================================

try:

    df = pd.read_csv("enhanced_smart_waste_dataset_v1.csv")

except:

    # fallback dummy dataset
    df = pd.DataFrame({

        "ItemName":[
            "Bingo Mad Angles","Multigrain Cookies","Nestle Yogurt 150g",
            "Tomato 1kg","Banana 6pcs","Lays Chips 100g",
            "Mutton Mince 250g","Amul Milk 500ml","Chicken Breast 500g"
        ],

        "Category":[
            "Snacks","Bakery","Dairy","Produce",
            "Produce","Snacks","Meat","Dairy","Meat"
        ],

        "StockQty":[
            92,224,201,204,154,232,220,120,180
        ],

        "SpoilageChance":[
            1.0,1.0,1.0,1.0,1.0,0.96,0.48,0.26,0.57
        ],

        "SuggestedAction":[
            "donate","donate","donate","donate",
            "donate","donate","monitor","safe","safe"
        ],

        "StoreLocation":[
            "Jakarta","Bandung","Surabaya","Jakarta",
            "Malang","Bandung","Jakarta","Bali","Surabaya"
        ]
    })

# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="main-title">
Smart Food Waste Management
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="subtitle">
Enterprise Architecture Dashboard · Circular Economy ·
Supply Chain Optimization · AI Prediction · Sustainability Analytics
</div>
""", unsafe_allow_html=True)

# =========================================================
# EXECUTIVE KPI
# =========================================================

st.markdown('<div class="section-box">', unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Executive KPI</div>',
    unsafe_allow_html=True
)

total_stock    = df["StockQty"].sum()
avg_spoilage   = df["SpoilageChance"].mean()
total_products = df["ItemName"].nunique()

recycling_rate = 68
cost_saving    = 12_000_000

c1,c2,c3,c4,c5 = st.columns(5)

c1.metric("Total Stock", f"{total_stock:,}")
c2.metric("Average Spoilage", f"{avg_spoilage:.2f}")
c3.metric("Products", total_products)
c4.metric("Recycling Rate", f"{recycling_rate}%")
c5.metric("Cost Saving", f"Rp {cost_saving:,}")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# CIRCULAR ECONOMY KPI
# =========================================================

st.markdown('<div class="section-box">', unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Circular Economy KPI</div>',
    unsafe_allow_html=True
)

waste_collected = 5200
waste_landfill  = 1300
recovery_rate   = 74

a,b,c = st.columns(3)

a.metric("Waste Collected", f"{waste_collected} kg")
b.metric("Waste to Landfill", f"{waste_landfill} kg", "-26%")
c.metric("Recovery Rate", f"{recovery_rate}%", "+6%")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# SUPPLY CHAIN
# =========================================================

st.markdown('<div class="section-box">', unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Supply Chain Monitoring</div>',
    unsafe_allow_html=True
)

pickup_locations = df["StoreLocation"].nunique()

distance = 850
vehicles = 14
delivery = 82

s1,s2,s3,s4 = st.columns(4)

s1.metric("Pickup Locations", pickup_locations)
s2.metric("Total Distance", f"{distance} km", "-350 km")
s3.metric("Vehicles", vehicles)
s4.metric("Completed Delivery", f"{delivery}%")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# CHARTS
# =========================================================

left,right = st.columns(2)

# =========================================================
# SPOILAGE ANALYSIS
# =========================================================

with left:

    st.markdown('<div class="section-box">', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Spoilage Analysis</div>',
        unsafe_allow_html=True
    )

    spoilage = (
        df.groupby("Category")["SpoilageChance"]
        .mean()
        .sort_values()
    )

    fig,ax = plt.subplots(figsize=(6,4))

    cats = spoilage.index
    vals = spoilage.values

    ax.plot(
        cats,
        vals,
        color="#22D3EE",
        linewidth=2.8,
        marker='o',
        markersize=5
    )

    ax.fill_between(
        cats,
        vals,
        alpha=0.15,
        color="#22D3EE"
    )

    for i,v in enumerate(vals):

        ax.text(
            i,
            v+0.03,
            f"{v:.2f}",
            ha='center',
            color='white',
            fontsize=9
        )

    ax.set_ylabel("Spoilage Probability")

    style_ax(ax)

    st.pyplot(fig)

    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# COST ANALYSIS
# =========================================================

with right:

    st.markdown('<div class="section-box">', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Cost Analysis</div>',
        unsafe_allow_html=True
    )

    before_ai = 45
    after_ai  = 32

    labels = ["Before AI","After AI"]
    values = [before_ai,after_ai]

    fig2,ax2 = plt.subplots(figsize=(6,4))

    ax2.plot(
        labels,
        values,
        color=GREEN,
        linewidth=3,
        marker='o'
    )

    ax2.fill_between(
        labels,
        values,
        alpha=0.15,
        color=GREEN
    )

    for i,v in enumerate(values):

        ax2.text(
            i,
            v+1,
            f"Rp {v}M",
            ha='center',
            color='white',
            fontsize=9
        )

    ax2.set_ylabel("Cost (Million Rp)")

    style_ax(ax2)

    st.pyplot(fig2)

    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# AI PREDICTION PANEL
# =========================================================

st.markdown('<div class="section-box">', unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">AI Prediction Panel</div>',
    unsafe_allow_html=True
)

np.random.seed(42)

days = np.arange(1,31)

prediction = np.random.randint(120,220,size=30)
actual = prediction + np.random.randint(-18,18,size=30)

fig3,ax3 = plt.subplots(figsize=(12,4))

ax3.plot(
    days,
    prediction,
    color="#22D3EE",
    linewidth=2.5,
    label="Prediction"
)

ax3.plot(
    days,
    actual,
    color="#84CC16",
    linewidth=1.8,
    linestyle="--",
    label="Actual"
)

ax3.fill_between(
    days,
    prediction,
    alpha=0.10,
    color="#22D3EE"
)

ax3.set_xlabel("Day")
ax3.set_ylabel("Waste Amount (kg)")

style_ax(ax3)

legend = ax3.legend(frameon=False)

for text in legend.get_texts():
    text.set_color(TEXT)

st.pyplot(fig3)

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# ROUTE OPTIMIZATION
# =========================================================

st.markdown('<div class="section-box">', unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Route Optimization</div>',
    unsafe_allow_html=True
)

route_before = 1200
route_after  = 850

labels = ["Before Optimization","After Optimization"]
values = [route_before,route_after]

fig4,ax4 = plt.subplots(figsize=(10,4))

ax4.plot(
    labels,
    values,
    color="#22D3EE",
    linewidth=3,
    marker='o'
)

ax4.fill_between(
    labels,
    values,
    alpha=0.15,
    color="#22D3EE"
)

for i,v in enumerate(values):

    ax4.text(
        i,
        v+40,
        f"{v} km",
        ha='center',
        color='white',
        fontsize=10
    )

ax4.set_ylabel("Distance (km)")

style_ax(ax4)

st.pyplot(fig4)

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# TABLES
# =========================================================

left_table,right_table = st.columns(2)

# =========================================================
# HIGH RISK PRODUCTS
# =========================================================

with left_table:

    st.markdown('<div class="section-box">', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">High Risk Products</div>',
        unsafe_allow_html=True
    )

    high_risk = df[df["SpoilageChance"] > 0.7]

    st.dataframe(
        high_risk[
            [
                "ItemName",
                "Category",
                "StockQty",
                "SpoilageChance",
                "SuggestedAction"
            ]
        ],
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# AI RECOMMENDATION
# =========================================================

with right_table:

    st.markdown('<div class="section-box">', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">AI Recommendation</div>',
        unsafe_allow_html=True
    )

    df["Recommendation"] = df["SpoilageChance"].apply(

        lambda x:
        "Reduce Stock"
        if x > 0.7
        else "Safe"

    )

    st.dataframe(
        df[
            [
                "ItemName",
                "SpoilageChance",
                "Recommendation"
            ]
        ].head(10),
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# DATASET PREVIEW
# =========================================================

with st.expander("Dataset Preview"):

    st.dataframe(
        df.head(20),
        use_container_width=True
    )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">

Enterprise Architecture Project<br>

AI-Based Food Waste Supply Chain Optimization

</div>
""", unsafe_allow_html=True)