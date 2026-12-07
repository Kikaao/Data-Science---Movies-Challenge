import pandas as pd
import plotly.express as px

def anim2():

    df = pd.read_csv('dataset/network.csv', parse_dates=['date'])
    df['month'] = df.date.dt.strftime('%Y-%m')
    df = df.groupby(['month','region'],as_index=False).agg(
        latency=('latency_ms','mean'), traffic=('traffic_gb','sum'),
        availability=('availability_pct','mean'))
    # Representative regional centres, not actual network infrastructure.
    locations = pd.DataFrame([
        ('Attica',37.98,23.73),('Macedonia',40.64,22.94),
        ('Crete',35.34,25.13),('Central Greece',38.90,22.43),
        ('Peloponnese',37.51,22.37)],columns=['region','lat','lon'])
    df = df.merge(locations,on='region',validate='many_to_one')
    fig = px.scatter_geo(df,lat='lat',lon='lon',size='traffic',color='latency',
        animation_frame='month',animation_group='region',hover_name='region',
        hover_data=['availability'],size_max=45,color_continuous_scale='RdYlGn_r',
        range_color=[df.latency.min(),df.latency.max()],
        title='NovaTel | Network Operations Replay')
    fig.update_geos(lataxis_range=[34,42],lonaxis_range=[19,29],showland=True,
        landcolor='#243447',showocean=True,oceancolor='#101827',showcountries=True)
    fig.update_layout(template='plotly_dark',height=700)
    return fig


if __name__ == "__main__":
    anim2().show()