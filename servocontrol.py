from dasbus.connection import SessionMessageBus
import argparse
from dasbus.loop import EventLoop
from dasbus.server.interface import dbus_interface
import dasbus.typing
import time
import gpiozero
import threading

# servos needs to be controlled by a specific process because there started with GPIOZERO_PIN_FACTORY=pigpio env variable
parser = argparse.ArgumentParser()
parser.add_argument("pin", help="Pin number to which the servo is connected")
parser.add_argument('--type', default="", help="Optional: [angular, FS5115M, HS645MG]")
args = parser.parse_args()

pin_arg = int(args.pin)
servo_type_arg = args.type

class Servo:

    def __init__(self, pin, servo_type=""):
        self.__servo = None
        self.__timer = None
        self.__current_angle = -1
        self.__servo_type = servo_type
        self.__pin = pin

    def __attach_servo(self):
        if (self.__servo!=None):
            return
        if (self.__servo_type=="FS5115M"):
            self.__servo = gpiozero.AngularServo(self.__pin, initial_angle=None, min_angle=0, max_angle=160, min_pulse_width=0.0005, max_pulse_width=0.0023)
        elif (self.__servo_type=="HS645MG"):
            self.__servo = gpiozero.AngularServo(self.__pin, initial_angle=None, min_angle=-97, max_angle=96, min_pulse_width=0.0005, max_pulse_width=0.0026)
        elif (self.__servo_type=="angular"):
            self.__servo = gpiozero.AngularServo(self.__pin)
        else:
            self.__servo = gpiozero.Servo(self.__pin)

    def detach_servo(self):
        if (self.__timer!=None):
            self.__timer.cancel()
            self.__timer = None
        if (self.__servo!=None):
            self.__servo.detach()
            self.__servo = None

    def break_servo(self):
        if (self.__servo!=None):
            self.__servo.mid()
            time.sleep(0.25)
        self.detach_servo()

    def go_max(self, duration=0.0):
        self.__attach_servo()
        self.__servo.max()
        if (duration>0):
            self.__timer = threading.Timer(duration, self.break_servo)
            self.__timer.start()

    def go_min(self, duration=0.0):
        self.__attach_servo()
        self.__servo.min()
        if (duration>0):
            self.timer = threading.Timer(duration, self.break_servo)
            self.timer.start()

    def go_angle(self, angle, duration=5):
        if self.__servo_type:
            # Cancel all timers
            self.detach_servo()
            self.__attach_servo()
            self.__current_angle = angle
            self.__servo.angle = self.__current_angle
            self.timer = threading.Timer(duration, self.detach_servo)
            self.timer.start()

    def toggle(self, angle1, angle2):
        if self.__servo_type:
            angle = angle2 if self.__current_angle==angle1 else angle1
            self.go_angle(angle)

    # Lock servo. Need to call detach to unlock later on.
    def lock_angle(self, duration=0):
        if self.__current_angle>-1:
            self.go_angle(self.__current_angle, duration)

    def current_angle(self):
        return self.__current_angle

s = Servo(pin_arg, servo_type_arg)

# busctl --user introspect henhouse.Servo_1 /henhouse/Servo_1

@dbus_interface("henhouse.servoInterface")
class ServoControl:

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface Break
    def Break(self):
        print(f"Break")
        s.break_servo()

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface Detach
    def Detach(self):
        print(f"Detach")
        s.detach_servo()

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface Go_max
    def GoMax(self):
        print(f"Go max")
        s.go_max()

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface Go_min
    def GoMin(self):
        print(f"Go min")
        s.go_min()

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface Toggle i 1 i 2
    def Toggle(self, angle1: dasbus.typing.Int, angle2: dasbus.typing.Int):
        print(f"Toggle: {angle1} <-> {angle2}")
        s.toggle(angle1, angle2)

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface GoAngle i 90
    def GoAngle(self, angle: dasbus.typing.Int):
        print(f"Go angle: {angle}")
        s.go_angle(angle)

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface LockAngle d 5.5
    def LockAngle(self, duration: dasbus.typing.Double):
        print(f"Lock angle: {duration}")
        s.lock_angle(duration)

    # busctl --user call henhouse.Servo_1 /henhouse/Servo_1 henhouse.servoInterface GetAngle
    def GetAngle(self) -> dasbus.typing.Int:
        print(f"Current angle: {s.current_angle()}")
        return s.current_angle()

SERVICE_NAME = "henhouse.Servo_" + str(pin_arg)
OBJECT_PATH = "/henhouse/Servo_" + str(pin_arg)

bus = SessionMessageBus()
bus.publish_object(OBJECT_PATH, ServoControl())
bus.register_service(SERVICE_NAME)

print("Servo control running as " + SERVICE_NAME + " on interface henhouse.servoInterface")
EventLoop().run()
