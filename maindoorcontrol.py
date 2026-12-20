import hwconf
import datetime
import threading
import gpiozero
from enum import IntEnum
from dasbus.connection import SessionMessageBus
from dasbus.loop import EventLoop
from dasbus.server.interface import dbus_interface
import json

class MotorOp(IntEnum):
    IDLE = 0
    CLOSING = 1
    OPENING = 2
    INTERRUPTED = 3


class MainDoorControl:
    def __init__(self):
        self.operating_timer = None
        self.motor_op = MotorOp.IDLE
        self.operating_duration = int(hwconf.arm["operating_duration"])

        self.arm_switch_up = gpiozero.OutputDevice(pin=int(hwconf.arm["switch_up"]), active_high=False, initial_value=False)
        self.arm_sensor_top = gpiozero.DigitalInputDevice(pin=int(hwconf.arm["top_sensor"]), pull_up=True)

        self.arm_switch_down = gpiozero.OutputDevice(pin=int(hwconf.arm["switch_down"]), active_high=False, initial_value=False)
        self.arm_sensor_bottom = gpiozero.DigitalInputDevice(pin=int(hwconf.arm["bottom_sensor"]), pull_up=True)

        self.ir_sensor = gpiozero.DigitalInputDevice(pin=int(hwconf.arm["ir_sensor"]))
        self.ir_sensor.when_activated = lambda: self.sensor_activated()
        self.ir_sensor.when_deactivated = lambda: self.sensor_deactivated()
        self.interruped_by_sensor_at = ""

    def status(self):
        return {
            "topstop": self.arm_sensor_top.value,
            "bottomstop": self.arm_sensor_bottom.value,
            "motor": int(self.motor_op),
            "irsensor": self.ir_sensor.value,
            "interrupted": self.interruped_by_sensor_at
        }

    def open(self):
        self.stop()
        if self.arm_sensor_top.value==1:
            print(f"[arm] Sensor top is active. Door already open.")
            return

        self.arm_switch_down.value = 0
        self.arm_switch_up.value = 1
        self.motor_op = MotorOp.OPENING
        print(f"[arm] Opening")
        self.operating_timer = threading.Timer(self.operating_duration, self.stop)
        self.operating_timer.start()

    def close(self):
        self.stop()
        if self.arm_sensor_bottom.value==1:
            print(f"[arm] Sensor bottom is active. Door already closed.")
            return

        # Close the door only if sensor does not detect anything
        if (self.ir_sensor.value==0):
            self.arm_switch_down.value = 1
            self.arm_switch_up.value = 0
            self.motor_op = MotorOp.CLOSING
            print(f"[arm] Closing")
            self.operating_timer = threading.Timer(self.operating_duration, self.stop)
            self.operating_timer.start()
        else:
            print(f"[arm] Sensor is active. Do not close the door. But set the status as interrupted.")
            self.motor_op = MotorOp.INTERRUPTED
            self.interruped_by_sensor_at = str(datetime.datetime.now())

    def stop(self):
        self.arm_switch_down.value = 0
        self.arm_switch_up.value = 0
        self.motor_op = MotorOp.IDLE
        if (self.operating_timer!=None):
            self.operating_timer.cancel()
            self.operating_timer = None

    # Stop closing if sensor is activated
    def sensor_activated(self):
        if (self.motor_op==MotorOp.CLOSING):
            print(f"[arm] Sensor activated ! Stop closing !")
            self.stop()
            self.motor_op = MotorOp.INTERRUPTED
            self.interruped_by_sensor_at = str(datetime.datetime.now())

    # If sensor is deactivated, resume closing
    def sensor_deactivated(self):
        if (self.motor_op==MotorOp.INTERRUPTED):
            print(f"[arm] Sensor deactivated ! Resume closing !")
            self.close()

