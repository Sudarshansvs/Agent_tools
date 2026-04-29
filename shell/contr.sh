#!/bin/bash

set -x   # DEBUG MODE (important)

PYTHON_SCRIPT="shell/scirpt.py"
PYTHON_CMD=".venv/bin/python3"
LOG_FILE="shell/app_controller.log"

START_HOUR=14
STOP_HOUR=15

CURRENT_HOUR=$(date +%H)
echo "Current hour: $CURRENT_HOUR" >> $LOG_FILE

PID=$(pgrep -f "$PYTHON_SCRIPT")
echo "PID found: $PID" >> $LOG_FILE

if [[ $CURRENT_HOUR -ge $START_HOUR && $CURRENT_HOUR -lt $STOP_HOUR ]]; then
    if [[ -z "$PID" ]]; then
        echo "$(date) Starting Python script" >> $LOG_FILE
        nohup $PYTHON_CMD $PYTHON_SCRIPT >> $LOG_FILE 2>&1 &
    fi
else
    if [[ -n "$PID" ]]; then
        echo "$(date) Stopping Python script" >> $LOG_FILE
        kill $PID
    fi
fi
