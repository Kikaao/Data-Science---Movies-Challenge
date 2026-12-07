
import pandas as pd
import plotly.graph_objects as go



def thrid():

    transactions = pd.read_csv("dataset/transactions.csv")
    customers = pd.read_csv("dataset/customers.csv")

    base = transactions.groupby("month")[
        ["revenue", "profit"]
    ].sum().mean() / 1000

    churn = customers.churn.mean() * 100

    budget = 60

    x = list(range(0, 61, 2))
    y = list(range(0, 61, 2))

    # Simulated profit surface
    z = [
        [
            base.profit
            + 1.2*m - 0.012*m**2
            + 0.7*s - 0.008*s**2
            if m + s <= budget else None
            for m in x
        ]
        for s in y
    ]

    # Simulated customer churn
    risk = [
        [max(0, churn - 0.08*s) for m in x]
        for s in y
    ]

    fig = go.Figure(
        go.Surface(
            x=x,
            y=y,
            z=z,
            surfacecolor=risk,
            colorscale="RdYlGn_r",
            colorbar=dict(title="Churn %")
        )
    )

    fig.update_layout(
        template="plotly_dark",
        title="NovaTel | Strategy Simulation Landscape",
        scene=dict(
            xaxis_title="Marketing (€k)",
            yaxis_title="Service (€k)",
            zaxis_title="Monthly profit (€k)"
        )
    )

    return fig 






if __name__ == "__main__":
    thrid().show()