import gpiozero
import time
import threading

class Led():

    def __init__(self, pin1=23):
        self.__timer = None
        self.__led = None
        try:
            self.__led = gpiozero.LED(pin1)
        except:
            print(f"[Led] Cannot use gpiozero on pin {pin1}")

    def on(self):
        self.__led.on()

    def off(self):
        self.__led.off()

    def flashOn(self):
        if self.__led!=None:
            self.__led.on()
            time.sleep(0.2)
            self.__led.off()
            self.__timer = threading.Timer(3, self.flashOn)
            self.__timer.start()

    def flashOff(self):
        if self.__timer!=None:
            self.__timer.cancel()



