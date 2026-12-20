import hwconf
import threading
from dasbus.connection import SessionMessageBus

class LayingDoorControl:

    bus = SessionMessageBus()
    servo_proxy = bus.get_proxy("henhouse.Servo_6", "/henhouse/Servo_6")
    close_angle = int(hwconf.layingdoor["close_angle"])
    open_angle = int(hwconf.layingdoor["open_angle"])

    def __init__(self):
        # every 3600s, check if the door needs to be kept open
        threading.Timer(3600, self.keep_open_if_needed).start()

    def open(self):
        print("[LayingDoor] Sending command to open door...")
        LayingDoorControl.servo_proxy.GoAngle(LayingDoorControl.open_angle)

    def close(self):
        print("[LayingDoor] Sending command to close door...")
        LayingDoorControl.servo_proxy.GoAngle(LayingDoorControl.close_angle)

    def lock_angle(self, duration=3):
        print("[LayingDoor] Sending command to lock door...")
        LayingDoorControl.servo_proxy.LockAngle(duration)

    def status(self):
        angle = LayingDoorControl.servo_proxy.CurrentAngle()
        if (angle==LayingDoorControl.open_angle):
            return "open"
        elif (angle==LayingDoorControl.close_angle):
            return "close"
        else:
            return "unknown"

    # every hour, keep it open if it is supposed to be
    def keep_open_if_needed(self):
        print("[LayingDoor] Make sure the door is open if it is supposed to be.")
        if (self.status()=="open"):
            self.open()
        threading.Timer(3600, self.keep_open_if_needed).start()


