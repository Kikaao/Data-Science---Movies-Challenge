"""

2. Customer storytelling — Why are customers leaving?

"""


import pandas as pd
import plotly.express as px
import streamlit as st


def customer_story():

    df = pd.read_csv("dataset/customers.csv")

    df["status"] = df["churn"].map({
        0: "Active",
        1: "Churned"
    })

    st.header("The customer retention story")

    churn_rate = df["churn"].mean() * 100

    st.metric("Customer Churn Rate", f"{churn_rate:.1f}%")

    st.write("Are dissatisfied customers more likely to leave?")

    fig = px.box(
        df,
        x="status",
        y="satisfaction",
        color="status",
        title="Customer satisfaction and churn"
    )

    st.plotly_chart(fig)

    st.write("Does the frequency of support calls matter?")

    fig = px.box(
        df,
        x="status",
        y="support_calls",
        color="status",
        title="Support calls and churn"
    )

    st.plotly_chart(fig)

    summary = df.groupby("status")[
        ["satisfaction", "support_calls"]
    ].mean()

    st.dataframe(summary)

    st.write(
        "Recommendation: Investigate whether low satisfaction "
        "and repeated support calls are useful churn indicators."
    )




import subprocess
import sys


if __name__ == "__main__":
    if st.runtime.exists():
        customer_story()
    else:
        subprocess.run(  [   sys.executable, "-m",  "streamlit",  "run",    __file__,   ],       check=False,  )