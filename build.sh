#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt
python qrproject/manage.py collectstatic --no-input
