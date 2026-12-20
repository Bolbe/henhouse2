import datetime
import threading
import math
import logging
import postman
import suntime

class Scheduler:

    log = logging.getLogger("henhouse")

    # Door is something that can open() and close()
    def __init__(self,
                name,
                latitude=48.8566,
                longitude=2.3522,
                open_offset=0,
                close_offset=0,
                min_hours=[0.0,0.0,0.0,0.0,0.0,0.0,0.0],
                door=None):
        self.__timer = None
        self.__status = {"scheduler": name, "expectedstate":"", "nextaction":"", "actiontime": "", "event":"", "offset":""}
        self.__door = door
        self.__open_offset = open_offset
        self.__close_offset = close_offset
        self.__latitude = latitude
        self.__longitude = longitude
        self.__min_hours = min_hours
        self.start_action_timer()

    def set_open_offset(self, open_offset):
        self.__open_offset = open_offset
        self.start_action_timer()

    def set_close_offset(self, close_offset):
        self.__close_offset = close_offset
        self.start_action_timer()

    def set_min_hours(self, min_hours):
        if len(min_hours)!=7:
            return
        self.__min_hours = min_hours
        self.start_action_timer()

    def config(self):
        return {"open_offset": self.__open_offset, "close_offset": self.__close_offset, "min_open_hours": self.__min_hours}

    def status(self):
        return self.__status

    # Make sure opening time is greater than lower limit. Lower limits are stored as decimal hour in minHour
    def floor_opening_time(self, opening_time):
        decimalHour = self.__min_hours[opening_time.weekday()]
        hours = math.floor(decimalHour)
        minutes = math.floor((decimalHour - hours)*60)
        minTime = opening_time.replace(hour=hours, minute=minutes, second=0, microsecond=0)
        return opening_time if minTime<opening_time else minTime

    # Get sun events for the day.
    # If now < sunrise, next event is sunrise,
    # else if now < sunset, next event is sunset
    # else next event is sunrise of tomorrow.
    def next_action(self, search_ref_time=datetime.datetime.now()):

        # Get sunrise and sunset of the day
        (sunrise_datetime, sunset_datetime) = suntime.sun_events(search_ref_time.date(), self.__latitude, self.__longitude)

        # Next event is this morning opening
        if (search_ref_time<sunrise_datetime+datetime.timedelta(minutes=self.__open_offset)):
            action_time = sunrise_datetime+datetime.timedelta(minutes=self.__open_offset)
            action_time = self.floor_opening_time(action_time)
            return {"action":"open", "time":action_time, "event":"sunrise", "offset": self.__open_offset}

        # Next event is this evening closing
        if (search_ref_time<sunset_datetime+datetime.timedelta(minutes=self.__close_offset)):
            action_time = sunset_datetime+datetime.timedelta(minutes=self.__close_offset)
            return {"action":"close", "time":action_time, "event":"sunset", "offset": self.__close_offset}

        # Next event is tomorrow morning opening
        tomorrow = search_ref_time.date()+datetime.timedelta(days=1)
        (sunrise_datetime, sunset_datetime) = suntime.sun_events(tomorrow, self.__latitude, self.__longitude)
        action_time = sunrise_datetime+datetime.timedelta(minutes=self.__open_offset)
        action_time = self.floor_opening_time(action_time)
        return {"action":"open", "time":action_time, "event":"sunrise", "offset": self.__open_offset}

    def action(self, action_name):
        if action_name=="open" and self.__door!=None:
            self.__door.open()
        elif action_name=="close" and self.__door!=None:
            self.__door.close()

        # program next action
        self.start_action_timer()


    def start_action_timer(self):

        if (self.__timer!=None):
            self.__timer.cancel()

        now = datetime.datetime.now()

        # Get next action. use now + 3 min in order to be sure not get to the current action again.
        search_ref_time = now + datetime.timedelta(minutes=3)
        action = self.next_action(search_ref_time)
        action_name = action["action"]
        action_time = action["time"].isoformat()
        self.__status["actiontime"] = action_time
        self.__status["event"] = action["event"]
        self.__status["offset"] = action["offset"]
        self.__status["nextaction"] = action_name
        if action_name=="open":
            self.__status["expectedstate"] = "close"
        else:
            self.__status["expectedstate"] = "open"

        ref = action["time"]-now

        self.__timer = threading.Timer(ref.seconds, self.action,  [action_name])
        self.__timer.start()

        hours = math.floor(ref.seconds/3600)
        strhours = str(hours).rjust(2, '0')
        minutes = str(math.floor((ref.seconds-hours*3600)/60)).rjust(2, '0')
        strminutes = str(minutes).rjust(2, '0')

        name = self.__status["scheduler"]
        self.log.info(f"[Scheduler][{name}] Action [{action_name}] scheduled in {strhours} h {strminutes} min ({action_time})")


