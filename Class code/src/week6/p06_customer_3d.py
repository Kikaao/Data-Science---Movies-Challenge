import pandas as pd
import plotly.express as px


def cust():

    df = pd.read_csv('dataset/customers.csv').sample(2500, random_state=42)
    df['status'] = df.churn.map({0:'Retained',1:'Churned'})
    fig = px.scatter_3d(df, x='satisfaction', y='support_calls', z='tenure_months',
        color='status', size='monthly_fee', size_max=12,
        color_discrete_map={'Retained':'#22d3ee','Churned':'#fb7185'},
        hover_data=['customer_id','region','segment'], opacity=.65,
        title='NovaTel | 3D Customer Churn Landscape')
    fig.update_layout(template='plotly_dark', height=750)
    return fig 


if __name__ == "__main__":
    cust().show()