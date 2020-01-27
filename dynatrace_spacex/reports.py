import csv


def report_launches_success_rate_by_year_csv(data, path):
    with open(path, 'w') as csvfile:
        fields = ['year', 'rate', 'success']
        writer = csv.DictWriter(csvfile, fieldnames=fields)

        writer.writeheader()
        for year in data:
            writer.writerow({
                'year': year,
                'rate': data[year]['rate'],
                'success': data[year]['success']
            })


def report_launches_success_rate_by_year_stdout(data):
    print('year:'.ljust(6), 'rate:'.ljust(6), 'success:'.ljust(10))
    for year in data:
        rate = data[year]['rate']
        success = data[year]['success']
        print(f'{year: <6} {rate: <6} {success: <10}')
