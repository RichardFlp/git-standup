#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON=$(which python3)

if [ -z "$PYTHON" ]; then
  echo "Python 3 is required but not found."
  exit 1
fi

echo "git-standup is ready."
echo "Run it with: python3 $SCRIPT_DIR/standup.py"
echo ""

read -p "Set up a daily cron job at 9am? (y/n): " CRON_CONFIRM
if [ "$CRON_CONFIRM" = "y" ]; then
  CRON_JOB="0 9 * * 1-5 $PYTHON $SCRIPT_DIR/standup.py >> $SCRIPT_DIR/standup.log 2>&1"
  (crontab -l 2>/dev/null; echo "$CRON_JOB") | crontab -
  echo "Cron job added. Standup will run Monday-Friday at 9am."
  echo "Output will be saved to $SCRIPT_DIR/standup.log"
fi

echo ""
echo "Edit config.json to set your author name, repo paths, and output format."
