#!/bin/bash

# Wait for NTP sync
while (($(timedatectl status | grep 'System clock synchronized' | grep -Eo '(yes|no)') = yes)) 
do
    echo "Waiting..."
    sleep 2
done

