import pandas as pd
import plotly.graph_objects as go



def sank():
    sales = pd.read_csv('dataset/transactions.csv')
    df = sales.groupby('region')[['revenue', 'cost', 'profit']].sum()
    n = len(df)
    fig = go.Figure(go.Sankey(
        node=dict(label=['Total revenue', *df.index, 'Operating costs', 'Profit'],
                color=['#38bdf8'] + ['#6366f1']*n + ['#f97316', '#22c55e'], pad=25),
        link=dict(source=[0]*n + list(range(1,n+1))*2,
                target=list(range(1,n+1)) + [n+1]*n + [n+2]*n,
                value=[*df.revenue, *df.cost, *df.profit],
                color=['rgba(56,189,248,.3)']*n + ['rgba(249,115,22,.35)']*n + ['rgba(34,197,94,.35)']*n),
        valueformat=',.0f', valuesuffix=' EUR'))
    fig.update_layout(template='plotly_dark', title='NovaTel | Follow the Money', height=650)
    return fig


if __name__ == "__main__":
    sank().show()
