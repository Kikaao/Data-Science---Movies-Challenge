import pandas as pd
import plotly.express as px


def anim():
    network = pd.read_csv('dataset/network.csv', parse_dates=['date'])
    network['month'] = network['date'].dt.strftime('%Y-%m')
    df = network.groupby(['month', 'region'], as_index=False).agg(
        latency=('latency_ms', 'mean'),
        availability=('availability_pct', 'mean'),
        traffic=('traffic_gb', 'sum'))

    fig = px.scatter(df, x='latency', y='availability', size='traffic',
                    color='region', animation_frame='month', animation_group='region',
                    hover_name='region', size_max=75,
                    range_x=[0, df.latency.max()*1.15],
                    range_y=[df.availability.min()-0.5, 100.1],
                    labels={'latency': 'Latency (ms)', 'availability': 'Availability (%)'},
                    title='NovaTel | Network Performance Time Machine')
    fig.update_layout(template='plotly_dark')
    return fig

if __name__ == "__main__":
    anim().show()