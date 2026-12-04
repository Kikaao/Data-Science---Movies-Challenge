import pandas as pd
import plotly.graph_objects as go

def cal():

    df = pd.read_csv('dataset/network.csv',parse_dates=['date'])
    fig = go.Figure()
    regions = sorted(df.region.unique())
    for i,region in enumerate(regions):
        d = df[df.region == region].copy()
        d['week'] = ((d.date - pd.Timestamp('2024-12-30')).dt.days // 7) + 1
        d['weekday'] = d.date.dt.dayofweek
        z = d.pivot(index='weekday',columns='week',values='latency_ms').reindex(range(7))
        dates = d.pivot(index='weekday',columns='week',values='date').reindex(range(7))
        fig.add_trace(go.Heatmap(z=z.values,x=z.columns,y=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],
            customdata=dates.apply(lambda col: col.dt.strftime('%Y-%m-%d')).values,
            coloraxis='coloraxis',visible=i==0,xgap=3,ygap=3,
            hovertemplate='%{customdata}<br>Latency: %{z:.1f} ms<extra></extra>'))
    fig.update_layout(template='plotly_dark',height=450,
        title='NovaTel | Network Anomaly Calendar',
        coloraxis=dict(colorscale='RdYlGn_r',cmin=df.latency_ms.min(),cmax=df.latency_ms.max(),colorbar=dict(title='ms')),
        updatemenus=[dict(buttons=[dict(label=r,method='update',args=[{'visible':[j==i for j in range(len(regions))]}]) for i,r in enumerate(regions)],x=0,y=1.18)],
        xaxis_title='Week of 2025',yaxis=dict(autorange='reversed'))
    return fig


if __name__ == "__main__":
    cal().show()
