import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import glob

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Air Quality Analytics",
    page_icon="🌫️",
    layout="wide"
)

# =========================
# LOAD DATA
# =========================

files = glob.glob("air-quality-data/*.csv")

dfs = []

for file in files:
    df = pd.read_csv(file)
    dfs.append(df)

all_df = pd.concat(dfs, ignore_index=True)


# =========================
# CREATE TEMPERATURE GROUP
# =========================

bins = [-np.inf, 0, 10, 20, 30, 40, np.inf]

labels = [
    "< 0°C",
    "0-10°C",
    "10-20°C",
    "20-30°C",
    "30-40°C",
    "> 40°C"
]

all_df["temp_group"] = pd.cut(
    all_df["TEMP"],
    bins=bins,
    labels=labels
)

# =========================
# CREATE WIND GROUP
# =========================

bins = [-np.inf, 1, 3, 5, np.inf]

labels = [
    "Low",
    "Medium",
    "High",
    "Very High"
]

all_df["wind_group"] = pd.cut(
    all_df["WSPM"],
    bins=bins,
    labels=labels
)

# =========================
# HEADER
# =========================

st.title("🌫️ Air Quality Analytics Dashboard")
st.markdown(
    """
    Explore air quality patterns across monitoring stations
    in Beijing based on PM2.5 and other air pollutants.
    """
)

stations = sorted(all_df["station"].dropna().unique())
selected_station = st.sidebar.selectbox(
    "Station",
    ["All Stations"] + stations
)

years = sorted(all_df["year"].dropna().unique())
selected_year = st.sidebar.selectbox(
    "Year",
    ["All Years"] + years
)

months = sorted(all_df["month"].dropna().unique())
selected_month = st.sidebar.selectbox(
    "Month",
    ["All Months"] + months
)

filtered_df = all_df.copy()

if selected_station != "All Stations":
    filtered_df = filtered_df[
        filtered_df["station"] == selected_station
    ]

if selected_year != "All Years":
    filtered_df = filtered_df[
        filtered_df["year"] == selected_year
    ]

if selected_month != "All Months":
    filtered_df = filtered_df[
        filtered_df["month"] == selected_month
    ]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

st.caption(
    f"Showing {len(filtered_df):,} observations"
)

avg_pm25 = filtered_df["PM2.5"].mean()
avg_pm10 = filtered_df["PM10"].mean()
avg_no2 = filtered_df["NO2"].mean()
avg_o3 = filtered_df["O3"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average PM2.5",
    f"{avg_pm25:.2f} µg/m³"
)

col2.metric(
    "Average PM10",
    f"{avg_pm10:.2f} µg/m³"
)

col3.metric(
    "Average NO₂",
    f"{avg_no2:.2f} µg/m³"
)

col4.metric(
    "Average O₃",
    f"{avg_o3:.2f} µg/m³"
)

# =========================
# Q1 - PM2.5 BY STATION
# =========================

st.subheader("PM2.5 by Station")

pm25_by_station = (
    filtered_df.groupby("station")["PM2.5"]
    .mean()
    .sort_values(ascending=True)
)

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(
    pm25_by_station.index,
    pm25_by_station.values
)

ax.set_title("Average PM2.5 Concentration by Station")
ax.set_xlabel("Average PM2.5 (µg/m³)")
ax.set_ylabel("Station")

plt.tight_layout()

st.pyplot(fig)

highest_station = pm25_by_station.idxmax()
highest_pm25 = pm25_by_station.max()

st.info(
    f"**Highest PM2.5:** {highest_station} "
    f"with an average concentration of "
    f"{highest_pm25:.2f} µg/m³."
)

# =========================
# Q2 - PM2.5 BY HOUR
# =========================

st.subheader("PM2.5 by Hour")

pm25_by_hour = (
    filtered_df.groupby("hour")["PM2.5"]
    .mean()
    .sort_index()
)

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    pm25_by_hour.index,
    pm25_by_hour.values,
    marker="o"
)

ax.set_title("Average PM2.5 Concentration by Hour")
ax.set_xlabel("Hour")
ax.set_ylabel("Average PM2.5 (µg/m³)")
ax.set_xticks(range(24))

plt.tight_layout()

st.pyplot(fig)

highest_hour = pm25_by_hour.idxmax()
highest_hour_pm25 = pm25_by_hour.max()

st.info(
    f"**Highest PM2.5:** {highest_hour:02d}:00 "
    f"with an average concentration of "
    f"{highest_hour_pm25:.2f} µg/m³."
)

# =========================
# Q3 & Q4
# =========================

col1, col2 = st.columns(2)

# =========================
# Q3 - PM2.5 BY TEMPERATURE
# =========================

with col1:

    st.subheader("PM2.5 by Temperature Group")

    pm25_by_temp = (
        filtered_df
        .groupby("temp_group", observed=True)["PM2.5"]
        .mean()
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    ax.bar(
        pm25_by_temp.index,
        pm25_by_temp.values
    )

    ax.set_title("Average PM2.5 by Temperature Group")
    ax.set_xlabel("Temperature Group")
    ax.set_ylabel("Average PM2.5 (µg/m³)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)

    highest_temp_group = pm25_by_temp.idxmax()
    highest_temp_pm25 = pm25_by_temp.max()

    st.info(
        f"**Highest:** {highest_temp_group} "
        f"({highest_temp_pm25:.2f} µg/m³)"
    )


# =========================
# Q4 - PM2.5 BY WIND SPEED
# =========================

with col2:

    st.subheader("PM2.5 by Wind Speed")

    pm25_by_wind = (
        filtered_df
        .groupby("wind_group", observed=True)["PM2.5"]
        .mean()
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    ax.bar(
        pm25_by_wind.index,
        pm25_by_wind.values
    )

    ax.set_title("Average PM2.5 by Wind Speed")
    ax.set_xlabel("Wind Speed Group")
    ax.set_ylabel("Average PM2.5 (µg/m³)")

    plt.tight_layout()

    st.pyplot(fig)

    highest_wind_group = pm25_by_wind.idxmax()
    highest_wind_pm25 = pm25_by_wind.max()

    st.info(
        f"**Highest:** {highest_wind_group} "
        f"({highest_wind_pm25:.2f} µg/m³)"
    )

# =========================
# Q5 - RELATIVE POLLUTANT CONCENTRATION
# =========================

st.subheader("Relative Pollutant Concentration by Station")

pollutants = [
    "PM2.5",
    "PM10",
    "SO2",
    "NO2",
    "CO",
    "O3"
]

pollutant_relative = (
    filtered_df.groupby("station")[pollutants]
    .mean()
)

# Normalisasi terhadap rata-rata masing-masing polutan
pollutant_relative = (
    pollutant_relative
    / pollutant_relative.mean()
)

fig, ax = plt.subplots(figsize=(14, 6))

pollutant_relative.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Relative Pollutant Concentration by Station")
ax.set_xlabel("Station")
ax.set_ylabel("Relative Concentration")
ax.legend(title="Pollutant")

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

dominant_pollutant = pollutant_relative.idxmax(axis=1)

result_q5 = pd.DataFrame({
    "Dominant Pollutant": dominant_pollutant
})

st.dataframe(result_q5)

# =========================
# GEOSPATIAL ANALYSIS
# =========================

st.subheader("Geographical Distribution of Average PM2.5")

station_location = pd.DataFrame({
    "station": [
        "Aotizhongxin",
        "Changping",
        "Dingling",
        "Dongsi",
        "Guanyuan",
        "Huairou",
        "Nongzhanguan",
        "Shunyi",
        "Tiantan",
        "Wanliu",
        "Wanshouxigong"
    ],
    "latitude": [
        39.982,
        40.217,
        40.292,
        39.929,
        39.929,
        40.328,
        39.937,
        40.127,
        39.886,
        39.987,
        39.878
    ],
    "longitude": [
        116.397,
        116.230,
        116.220,
        116.417,
        116.339,
        116.628,
        116.461,
        116.655,
        116.407,
        116.287,
        116.352
    ]
})

geo_df = (
    filtered_df
    .groupby("station")["PM2.5"]
    .mean()
    .reset_index()
    .merge(
        station_location,
        on="station",
        how="left"
    )
)

fig, ax = plt.subplots(figsize=(10, 7))

scatter = ax.scatter(
    geo_df["longitude"],
    geo_df["latitude"],
    c=geo_df["PM2.5"],
    s=150
)

for _, row in geo_df.iterrows():
    ax.text(
        row["longitude"],
        row["latitude"],
        row["station"],
        fontsize=8
    )

plt.colorbar(
    scatter,
    label="Average PM2.5 (µg/m³)"
)

ax.set_title(
    "Geographical Distribution of Average PM2.5"
)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

plt.tight_layout()

st.pyplot(fig)

st.subheader("Key Findings")

st.markdown(
    f"""
    - **{highest_station}** memiliki rata-rata PM2.5 tertinggi.
    - Konsentrasi PM2.5 tertinggi berdasarkan jam terjadi pada **{highest_hour:02d}:00**.
    - PM2.5 menunjukkan kecenderungan lebih tinggi pada kondisi temperatur yang lebih rendah.
    - PM2.5 cenderung lebih rendah ketika kecepatan angin meningkat.
    - Polutan dominan berbeda antar station.
    - Konsentrasi PM2.5 menunjukkan variasi antar lokasi monitoring station.
    """
)