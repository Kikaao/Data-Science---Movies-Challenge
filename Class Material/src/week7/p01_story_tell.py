
"""

What happened? → Where did it happen? → Why might it have happened? → What should we do?


1. Financial storytelling — Where is profitability concentrated?


"""

import pandas as pd
import plotly.express as px
import streamlit as st


def financial_story():

    df = pd.read_csv("dataset/transactions.csv")

    regional = df.groupby("region", as_index=False)[
        ["revenue", "cost", "profit"]
    ].sum()

    regional["margin"] = (
        100 * regional["profit"] / regional["revenue"]
    )

    worst = regional.loc[regional["margin"].idxmin()]

    st.header("The profitability story")

    st.write("NovaTel generates revenue across five regions.")
    st.metric("Total Revenue", f"€{df.revenue.sum():,.0f}")

    fig = px.bar(
        regional,
        x="region",
        y="revenue",
        title="Where does our revenue come from?"
    )

    st.plotly_chart(fig)

    fig = px.bar(
        regional,
        x="region",
        y="margin",
        color="margin",
        title="Which regions are actually profitable?"
    )

    st.plotly_chart(fig)

    st.warning(
        f"{worst.region} has the lowest profit margin "
        f"({worst.margin:.1f}%)."
    )

    st.write(
        "Recommendation: Investigate operating costs "
        "and pricing in this region."
    )





import subprocess
import sys


if __name__ == "__main__":
    if st.runtime.exists():
        financial_story()
    else:
        subprocess.run(  [   sys.executable, "-m",  "streamlit",  "run",    __file__,   ],       check=False,  )
   