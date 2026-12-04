import pandas as pd
import plotly.express as px


def paral():

    df = pd.read_csv('dataset/customers.csv').sample(2000, random_state=42)
    fig = px.parallel_coordinates(df, color='churn',
        dimensions=['tenure_months','monthly_fee','support_calls','satisfaction','churn'],
        color_continuous_scale=[(0,'#22c55e'),(.499,'#22c55e'),(.5,'#ef4444'),(1,'#ef4444')],
        range_color=[0,1], title='NovaTel | Customer Behaviour Explorer')
    fig.update_layout(template='plotly_dark', height=650,
        coloraxis_colorbar=dict(tickvals=[0,1],ticktext=['Retained','Churned']))
    return fig


if __name__ == "__main__":
    paral().show()