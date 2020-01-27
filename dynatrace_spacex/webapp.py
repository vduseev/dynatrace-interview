from flask import Flask, render_template
import dynatrace_spacex.queries as qu
import dynatrace_spacex.charts as charts

app = Flask(__name__)

@app.route('/')
def root():
    return f'Dynatrace-SpaceX App. Try /reports or /charts'


@app.route('/reports')
def get_reports():
    title = 'Report: launches success rate by year'
    data = qu.get_launches_groupby_year()

    return render_template(
        'report.html',
        title=title,
        data=data
    )


@app.route('/charts')
def get_charts():
    data = qu.get_launches_groupby_year()
    chart_html = charts.get_success_rate_by_year_bar_chart(data).to_html()

    return chart_html
