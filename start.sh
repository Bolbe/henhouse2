#!/bin/bash
# Start lay door servo process
echo "Starting servo FS5115M process on pin GPIO6"
GPIOZERO_PIN_FACTORY=pigpio python servocontrol.py 6 --type FS5115M &

echo "Starting push button control for laying door"
python layingdoorbutton.py &

echo "Starting Main door controller"
python maindoorcontrol.py &

echo "Starting monitor"
python monitor.py &
echo "Waiting for monitor..."
sleep 5
# Keep executing busctl --user call henhouse.monitor /henhouse/monitor henhouse.monitorInterface GetState until it returns 0
while [ "$(busctl --user call henhouse.monitor /henhouse/monitor henhouse.monitorInterface GetState 2>/dev/null | grep -Eo '[0-9]+')" != "0" ]; do
    echo "Monitor not ready yet. Retrying after 2 sec..."
    sleep 2
done

# Send state 1 to monitor (processes started)
echo "Switching monitor to state 1"
busctl --user call henhouse.monitor /henhouse/monitor henhouse.monitorInterface SetState i 1

# Wait for NTP sync
while [ $(timedatectl status | grep 'System clock synchronized' | grep -Eo '(yes|no)') = no ]; do
    echo "Waiting for NTP sync..."
    sleep 2
done

# Send state 2 to monitor (ntp sync)
echo "Switching monitor to state 2"
busctl --user call henhouse.monitor /henhouse/monitor henhouse.monitorInterface SetState i 2

#echo "Turn off LED"
#echo 0 | sudo tee /sys/class/leds/led0/brightness > /dev/null

