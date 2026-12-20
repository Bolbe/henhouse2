import hwconf
import signal
import gpiozero
from dasbus.connection import SessionMessageBus

bus = SessionMessageBus()
servo_proxy = bus.get_proxy("henhouse.Servo_6", "/henhouse/Servo_6")

close_angle = int(hwconf.layingdoor["close_angle"])
open_angle = int(hwconf.layingdoor["open_angle"])
pin_button = int(hwconf.layingdoor["push_button"])

def toggle():
    print(f"Button {pin_button} Toggling...")
    servo_proxy.Toggle(open_angle, close_angle)

button = gpiozero.Button(pin_button)
button.when_pressed = toggle

print(f"Button control on pin {pin_button} for laying door servo GPIO 6 is running...")

signal.pause()