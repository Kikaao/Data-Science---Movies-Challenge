
import pandas as pd
import plotly.express as px
from plotly.graph_objects import Figure



def sunbu() -> Figure:
    customers = pd.read_csv("dataset/customers.csv")
    transactions = pd.read_csv("dataset/transactions.csv")

    df = transactions.merge(
        customers[["customer_id", "segment"]],
        on="customer_id"
    )

    df = df.groupby(
        ["region", "segment"], as_index=False
    )[["revenue", "profit"]].sum()

    df["margin"] = 100 * df["profit"] / df["revenue"]

    fig = px.sunburst(
        df,
        path=["region", "segment"],
        values="revenue",
        color="margin",
        color_continuous_scale="RdYlGn",
        hover_data=["profit", "margin"],
        title="NovaTel | Revenue & Profitability Explorer"
    )

    fig.update_layout(template="plotly_dark")
    return fig


if __name__ == "__main__":
    sunbu().show()