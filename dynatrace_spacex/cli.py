import click
import os
import dynatrace_spacex.queries as qu
import dynatrace_spacex.reports as reports
import dynatrace_spacex.charts as charts


@click.group()
def cli():
    pass


@cli.command()
@click.option('--csv/--stdout', default=False)
@click.option('--path', default='report.csv')
def report(csv, path):
    data = qu.get_launches_groupby_year()
    if csv:
        reports.report_launches_success_rate_by_year_csv(data, path)
    else:
        reports.report_launches_success_rate_by_year_stdout(data)


@cli.command()
def chart():
    data = qu.get_launches_groupby_year()
    figure = charts.get_success_rate_by_year_bar_chart(data)

    is_in_docker = os.environ.get('IS_IN_DOCKER', False)
    if is_in_docker:
        click.echo('Unable to print chart from CLI app inside container')
    else:
        figure.show()
