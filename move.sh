#!/bin/bash

source /root/manager-backend/venv/bin/activate

pip install -r /root/manager-backend/requirements.txt

deactivate

sudo systemctl restart manager-backend.service
