import sys
import time
import led
import threading
import hwconf
import subprocess
from dasbus.connection import SessionMessageBus
from dasbus.loop import EventLoop
from dasbus.server.interface import dbus_interface
import dasbus.typing

# 0: default state (led on),
# 1: door processes and monitor started (5 flashes)
# 2: ntp sychronized (4 flashes)
# 3: application started and running (2 flashes)
# 3 + no network: 3 flashes

state = 0
led = led.Led(hwconf.general["led"])
flashArray = [0, 5, 4, 2]
flashCount = 0
network = False

def checkNetwork():
    global network
    # check hostname -I returns a string with dots (ip address)
    ip = subprocess.run(['hostname', '-I'], stdout=subprocess.PIPE).stdout.decode('utf-8')
    val = (len(ip.split('.'))>1)
    if (val!=network):
        network = val
        updateFlashCount()
        if (network):
            print(f"Network RESTORED with IP: {ip}")
        else:
            print("Network LOST")
    threading.Timer(60, checkNetwork).start()

def flash():
    for _ in range(flashCount):
        led.on()
        time.sleep(0.2)
        led.off()
        time.sleep(0.3)
    threading.Timer(3, flash).start()

def updateFlashCount():
    global flashCount
    if (state==3 and not network):
        flashCount = 3
    else:
        flashCount = flashArray[state]

led.off()
led.on()
flash()
checkNetwork()

# busctl --user introspect henhouse.monitor /henhouse/monitor
@dbus_interface("henhouse.monitorInterface")
class Monitor:

    # busctl --user call henhouse.monitor /henhouse/monitor henhouse.monitorInterface GetState
    def GetState(self) -> dasbus.typing.Int:
        return state

    # busctl --user call henhouse.monitor /henhouse/monitor henhouse.monitorInterface SetState i 1
    def SetState(self, newState: dasbus.typing.Int) -> None:
        global state
        if (newState>0 and newState<4):
            state = newState
            updateFlashCount()

OBJECT_PATH = "/henhouse/monitor"
SERVICE_NAME = "henhouse.monitor"
bus = SessionMessageBus()
bus.publish_object(OBJECT_PATH, Monitor())
bus.register_service(SERVICE_NAME)
print(f"Monitor running as {SERVICE_NAME}")
EventLoop().run()


