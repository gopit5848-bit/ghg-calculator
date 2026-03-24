import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Campus ghg emissions Calculator",
    page_icon="🌍",
    layout="wide"
)

# -------------------------------
# Custom CSS Styling
# -------------------------------
st.markdown("""
<style>
.main {
    background-color: #f4f6f9;
}

.header {
    background-color: #1f4fa3;
    padding: 20px;
    border-radius: 8px;
    color: white;
    text-align: center;
    font-size: 28px;
    font-weight: bold;
}

.sub-header {
    color: #555;
    text-align: center;
    margin-bottom: 20px;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0px 2px 6px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}

.metric-box {
    background-color: #eef2f7;
    padding: 15px;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
}

.green {
    background-color: #d4edda;
}

.orange {
    background-color: #fff3cd;
}

.blue {
    background-color: #d1ecf1;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# Header
# -------------------------------
st.markdown('<div class="header">Campus ghg emissions Calculator</div>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">NIT Warangal – Emissions Assessment & Mitigation Dashboard</p>', unsafe_allow_html=True)

# -------------------------------
# Emission Factors
# -------------------------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⚙ Emission Factors")

    EF_ELECTRICITY = 0.80   # kg CO2e / kWh
    EF_LPG = 3              # kg CO2e / kg

    st.write(f"• Electricity: **{EF_ELECTRICITY} kg CO₂e/kWh**")
    st.write(f"• LPG: **{EF_LPG} kg CO₂e/kg**")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Input Section
# -------------------------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🔢 Input Data")

    col1, col2, col3 = st.columns(3)

    with col1:
        electricity = st.number_input(
            "Annual Electricity Consumption (kWh)",
            min_value=0.0,
            step=10000.0
        )

    with col2:
        lpg = st.number_input(
            "Annual LPG Consumption (kg)",
            min_value=0.0,
            step=100.0
        )

    with col3:
        population = st.number_input(
            "Total Campus Population",
            min_value=1,
            step=100
        )

    calculate = st.button("📊 Calculate Emissions")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Calculations
# -------------------------------
if calculate:

    elec_emission = electricity * EF_ELECTRICITY
    lpg_emission = lpg * EF_LPG
    total_emission = elec_emission + lpg_emission
    per_capita = total_emission / population

    # -------------------------------
    # Emission Summary
    # -------------------------------
    st.subheader("📌 Emission Summary")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f'<div class="metric-box blue">⚡ Electricity<br>{elec_emission:,.0f} kg CO₂e</div>', unsafe_allow_html=True)

    with c2:
        st.markdown(f'<div class="metric-box orange">🔥 LPG<br>{lpg_emission:,.0f} kg CO₂e</div>', unsafe_allow_html=True)

    with c3:
        st.markdown(f'<div class="metric-box green">🌍 Total<br>{total_emission:,.0f} kg CO₂e</div>', unsafe_allow_html=True)

    with c4:
        st.markdown(f'<div class="metric-box">👤 Per Capita<br>{per_capita:.2f} kg CO₂e</div>', unsafe_allow_html=True)

    # -------------------------------
    # Scenario Analysis
    # -------------------------------
    st.subheader("📉 Mitigation Scenarios")

    total_s1 = (electricity * 0.9 * EF_ELECTRICITY) + lpg_emission
    total_s2 = (electricity * 0.8 * EF_ELECTRICITY) + lpg_emission
    total_s3 = elec_emission + (lpg * 0.85 * EF_LPG)

    df = pd.DataFrame({
        "Scenario": [
            "Baseline",
            "10% Electricity Reduction",
            "20% Solar Offset",
            "15% LPG Reduction"
        ],
        "Emissions (kg CO₂e/year)": [
            total_emission,
            total_s1,
            total_s2,
            total_s3
        ]
    })

    st.dataframe(df, use_container_width=True)

    # -------------------------------
    # Charts Section
    # -------------------------------
    colA, colB = st.columns(2)

    with colA:
        st.subheader("📊 Scenario Comparison")
        fig, ax = plt.subplots()
        ax.bar(df["Scenario"], df["Emissions (kg CO₂e/year)"], color="#1f77b4")
        ax.set_ylabel("kg CO₂e/year")
        plt.xticks(rotation=15)
        st.pyplot(fig)

    with colB:
        st.subheader("🧩 Emission Breakdown")
        fig2, ax2 = plt.subplots()
        ax2.pie(
            [elec_emission, lpg_emission],
            labels=["Electricity", "LPG"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax2.axis("equal")
        st.pyplot(fig2)

    # -------------------------------
    # Recommendations
    # -------------------------------
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🌱 Mitigation Recommendations")

        st.write("✔ Rooftop solar PV installations")
        st.write("✔ LED lighting and energy-efficient appliances")
        st.write("✔ Hostel and lab energy audits")
        st.write("✔ Efficient LPG cooking systems")
        st.write("✔ Sustainability awareness programs")
        st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption(
    "Developed as an M.Tech Minor Project | Environmental Engineering | NIT Warangal"
)
