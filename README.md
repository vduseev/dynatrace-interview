# dynatrace-spacex

## Installation

### Docker

Build image

```shell
docker build -t dspacex .
```

### On your localhost

*Note*: Poetry and pyenv are required to build the app locally. However, pyenv is not a strict requirement, because any python version above 3.7.2 will suffice. Poetry can be replaced with DepHell which supports `pyproject.toml` format.

Set up pyenv environment

```shell
pyenv install 3.7.2
```

Set up a virtual environment using Poetry

```shell
poetry install
```

## Usage

### Using CLI

#### Print report to stdout

**Docker:**

```shell
docker run --rm dspacex poetry run spacex-reports report
```

**Local:**

```shell
poetry run spacex-reports report
```

**Results:**

```
year:  rate:  success:  
2006   0      no
2007   0      no
2008   50     no
2009   100    yes
2010   100    yes
2012   100    yes
2013   100    yes
2014   100    yes
2015   85     no
2016   88     no
2017   100    yes
2018   100    yes
2019   100    yes
2020   100    yes
```

#### Save report to CSV

*Note 1:* generates `report.csv` in current directory or /app/ dir in docker container.

*Note 2:* optionally specify `--path` flag to save to different path.

**Docker:**

```shell
docker run --rm dspacex poetry run spacex-reports report --csv
```

**Local:**

```shell
poetry run spacex-reports report --csv
poetry run spacex-reports report --csv --path othername.csv
```

#### Show bar chart

Will render an interactive bar chart in default browser.

**Docker:**
Not available for docker CLI

**Local:**

```shell
poetry run spacex-reports chart
```

**Results:**

![Bar Chart](https://i.ibb.co/mBRWKxF/Screen-Shot-2020-01-27-at-1-43-07-PM.png)

## Software specification requirements

### Features

* `FE-1` Generate CSV report for launches

  Generate aggregated launch info by year. One row per year. Two columns must be present: percentage of successful launches and 'status' being 'successful' or 'failing'.

* [ ] `FE-2` Provide CLI interface
* [ ] `FE-3` Launch in Docker
* [ ] `FE-4` Support being packaged into a python package and provide an API for other programs
* [ ] `FE-5` Generate chart image depicting statistics of the launch success fruquency
* [ ] `FE-6` Use statistics methods to predict success rate during the next year
* [ ] `FE-7` Setup a CI/CD pipeline

### Interfaces/IO

* `IO-1` CLI

  * `1.a` `report <type>` command

    Generate a report aggregated by year.

    * `1.a.i` `--csv` flag

      Print the report to the CSV file in the current directory.

    * `1.a.ii` no flags

      Print the report to the stdout.

  * `1.b` `chard <type>` command

    Generate a chart image of specific type and save it into the current directory.

* `IO-2` http service

### Business logic

## Notes
