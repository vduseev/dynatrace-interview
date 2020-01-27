import plotly.graph_objects as go


def get_success_rate_by_year_bar_chart(data):
    fig = go.Figure([go.Bar(
        x=list(data.keys()), y=[data[year]['rate'] for year in data]
    )])
    return fig
 