#!/bin/sh
# Mac and Linux:  sh start_here.sh
cd "$(dirname "$0")" || exit 1
command -v python3 >/dev/null || { echo "STOP: Python was not found. DO THIS: install Python 3.12 from python.org"; exit 1; }
python3 -m pip install -q -r requirements.txt || { echo "STOP: the packages could not be installed. Check the internet. If it says 'externally managed', first: python3 -m venv .venv && . .venv/bin/activate"; exit 1; }
python3 get_ready.py
