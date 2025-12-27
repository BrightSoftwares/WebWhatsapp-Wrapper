# Install the automation

For easy installation and isolation from the other projects, we suggest to use a python virtualenv.

## Create a virtualenv

> virtualenv .venv -p python3.8

## Activate the virtualenv

> . .venv/bin/activate

## Install the dependencies 

> pip install -r requirements.txt

## Update the database.csv file

Edit the database.csv file : one line per user and password.

## Start the bot

> python power_automator.py
