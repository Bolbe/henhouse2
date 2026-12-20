import board
from adafruit_ads1x15 import ADS1015, AnalogIn, ads1x15

chan0 = AnalogIn(ADS1015(board.I2C()), ads1x15.Pin.A0)

def value(self):
    # Over 100 samples, 22447 corresponds to 14.07 V
    return chan0.value * 14.07 / 22447
