#!/bin/bash

USAGE=$(df -h / | grep "/" | awk '{print$5}')

THRESHOLD=80

echo "Current Disk usuage : $USAGE%"
if ["$USAGE%" -gt "$THRESHOLD%"]; then
echo "warning : Disk Usage is above $THRESHOLD%!"
else
echo "Disk Uage is normal"
fi

