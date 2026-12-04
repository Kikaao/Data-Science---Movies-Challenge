"""

3. Network storytelling — Discover a hidden incident

"""


import pandas as pd
import plotly.express as px
import streamlit as st


def network_story():

    df = pd.read_csv(
        "dataset/network.csv",
        parse_dates=["date"]
    )

    st.header("The network performance story")

    daily = df.groupby("date", as_index=False)[
        "latency_ms"
    ].mean()

    st.write("Is our network performing consistently?")

    fig = px.line(
        daily,
        x="date",
        y="latency_ms",
        title="Overall network performance"
    )

    st.plotly_chart(fig)

    st.write("Which region is responsible for the worst observation?")

    fig = px.line(
        df.sort_values("date"),
        x="date",
        y="latency_ms",
        color="region",
        title="Regional network performance"
    )

    st.plotly_chart(fig)

    worst = df.loc[df["latency_ms"].idxmax()]

    st.error(
        f"Maximum latency: {worst.latency_ms:.1f} ms "
        f"in {worst.region} on {worst.date:%d/%m/%Y}."
    )

    st.write("Investigate the affected region.")

    region_data = df[df["region"] == worst.region]

    fig = px.scatter(
        region_data,
        x="traffic_gb",
        y="latency_ms",
        color="availability_pct",
        title="Traffic, latency and availability"
    )

    st.plotly_chart(fig)

    st.write(
        "Recommendation: Investigate network congestion, "
        "equipment failures and capacity limitations."
    )



import subprocess
import sys


if __name__ == "__main__":
    if st.runtime.exists():
        network_story()
    else:
        subprocess.run(  [   sys.executable, "-m",  "streamlit",  "run",    __file__,   ],       check=False,  )