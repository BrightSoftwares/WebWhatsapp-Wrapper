#!/usr/bin/env bash

pip install ./
pip list
#python sample/remote.py

cd python_automation
pip install -r requirements.txt
python power_automator.py
