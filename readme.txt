<<<<<<< HEAD
sudo raspi-config (setup timezone, WLAN country (to enable rfkill))
Activate SSH interface
Activate I2C interface

Setup wifi:
sudo nano /etc/wpa_supplicant/wpa_supplicant.conf
cat /etc/wpa_supplicant/wpa_supplicant.conf

    ctrl_interface=DIR=/var/run/wpa_supplicant GROUP=netdev
    update_config=1
    country=FR

    network={
	    ssid="littleking2"
	    psk="xxxxx"
    }

    network={
	    ssid="littleking"
	    psk="xxxxx"
    }

sudo wpa_supplicant -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf -d
sudo wpa_cli -i wlan0 terminate
sudo systemctl restart dhcpcd
sudo systemctl restart networking

sudo apt update
sudo apt install git python3-gpiozero python3-pip python3-pigpio python3-gi dasbus
pip install CherryPy mako adafruit-circuitpython-bme680 adafruit-circuitpython-ads1x15
sudo pip install pythonping

To use pigpio factory instead of default factory:
sudo pigpiod (start server)
GPIOZERO_PIN_FACTORY=pigpio python my_script.py
start deamon at boot:
sudo systemctl enable pigpiod


-------
Install Apple File Protocol (AFP) to mount folder:
sudo apt update
sudo apt install netatalk
sudo nano /etc/netatalk/afp.conf

To mount /home, add:
[Homes]
basedir regex = /home

then:
sudo systemctl restart netatalk

From Mac, connect to server:
afp://pi:raspberry@henhouse2.local/

-----------

-------------------
External Activity LED:
LED+330 ohm resistor connected to GPIO24 and ground
sudo nano /boot/config.txt
# Redirect activity LED to an external LED connected to GPI24
dtoverlay=pi3-act-led,gpio=24 #pi3
# xor
dtparam=act_led_gpio=24 #pi zero


=======
>>>>>>> origin/main
ssh pi@secondaryh.local
pwd: default

lay gate:
startservo.sh 6 FS5115M

busctl --user call henhouse.ServoControl_6 /henhouse/ServoControl_6 henhouse.servoInterface GoAngle i 0