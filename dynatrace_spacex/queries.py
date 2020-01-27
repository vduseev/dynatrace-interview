from spacex_py import launches
from functools import lru_cache


@lru_cache(maxsize=4)
def get_launches_groupby_year():
    all_launches, _ = launches.get_launches()

    years = dict()
    for l in all_launches:
        year = l['launch_year']
        successful = l['launch_success']

        if successful is None:
            # Skip the launch all together
            continue

        if year not in years:
            # Initialize a record
            years[year] = {'success': 0, 'failure': 0}

        if successful:
            years[year]['success'] += 1
        else:
            years[year]['failure'] += 1

    for year in years:
        rate = years[year]['success'] / (years[year]['success'] + years[year]['failure']) * 100
        years[year]['rate'] = int(rate)
        years[year]['success'] = 'yes' if rate == 100 else 'no'

    return years
   