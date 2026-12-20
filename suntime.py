import spa
import datetime
from time import time
import math

def utc_offset_in_sec():
    ts = time()
    return (datetime.datetime.fromtimestamp(ts) - datetime.datetime.fromtimestamp(ts, datetime.timezone.utc)).total_seconds()

# mydate is datetime.date. Date of the day to get sunrise and sunset times.
# Returns the event times in local time zone.
def sun_events(latitude, longitude, mydate=datetime.date.today()):
    data = spa.Data()
    data.year = mydate.year
    data.month = mydate.month
    data.day = mydate.day
    data.latitude = latitude
    data.longitude = longitude

    spa.calculate(data)

    # Correct with utc offset
    offset = utc_offset_in_sec() / 3600
    sunrise_fraction = data.sunrise + offset
    sunset_fraction = data.sunset + offset

    sunrise_hour = math.floor(sunrise_fraction)
    sunrise_minute = max(0, min(round((sunrise_fraction - sunrise_hour)*60), 59))  # make sure it is in 0..59
    sunset_hour = math.floor(sunset_fraction)
    sunset_minute = max(0, min(round((sunset_fraction - sunset_hour)*60), 59))

    return (datetime.datetime(mydate.year, mydate.month, mydate.day, sunrise_hour, round(sunrise_minute)), 
            datetime.datetime(mydate.year, mydate.month, mydate.day, sunset_hour, round(sunset_minute)))

