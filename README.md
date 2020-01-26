# dynatrace-spacex

## Installation

## Usage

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
