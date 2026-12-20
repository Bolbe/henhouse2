import cherrypy
import datetime
import settings
import suntime
import subprocess
from mako.template import Template
from mako.lookup import TemplateLookup
import location

month_name = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
day_name = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
lookup = TemplateLookup(directories=['html'])
password = settings.data["network"]["password"]

def datestr(dt):
    month = month_name[dt.month-1]
    weekday = day_name[dt.weekday()]
    return dt.strftime(f"{weekday} %d {month} à %H:%M")

def datestr2(dt):
    month = month_name[dt.month-1]
    return dt.strftime(f"%d {month} %Y, %H:%M")

class HttpHenhouse(object):

    def __init__(self, maindoor, mainscheduler, laydoor, layscheduler, voltage_function):
        self.__maindoor = maindoor
        self.__mainscheduler = mainscheduler
        self.__laydoor = laydoor
        self.__layscheduler = layscheduler
        self.__voltage = voltage
        self.__ip = subprocess.run(['hostname', '-I'], stdout=subprocess.PIPE).stdout.decode('utf-8').split(' ')[0]
        self.__commit = subprocess.run(['git', 'log', '-1', '--format=%cd'], stdout=subprocess.PIPE).stdout.decode('utf-8').split('\n')[0]


    @cherrypy.expose
    def index(self):

        mainscheduler_status = self.__mainscheduler.status()
        layscheduler_status = self.__layscheduler.status()
        maindoor_status = self.__maindoor.status()
        laydoor_status = self.__laydoor.status()

        maindoor_label = "???"
        if (maindoor_status["topstop"]==0 and maindoor_status["bottomstop"]==1):
            maindoor_label = "FERMEE"
        if (maindoor_status["topstop"]==1 and maindoor_status["bottomstop"]==0):
            maindoor_label = "OUVERTE"
        maindoor_action = "???"
        if (mainscheduler_status["nextaction"]=="open"):
            maindoor_action = "OUVERTURE"
        if (mainscheduler_status["nextaction"]=="close"):
            maindoor_action = "FERMETURE"
        dt1 = datetime.datetime.fromisoformat(mainscheduler_status["actiontime"])
        maindoor_time = datestr(dt1)

        laydoor_label = "???"
        if laydoor_status=="close":
            laydoor_label = "FERMEE"
        if laydoor_status=="open":
            laydoor_label = "OUVERTE"
        laydoor_action = "???"
        if (layscheduler_status["nextaction"]=="open"):
            laydoor_action = "OUVERTURE"
        if (layscheduler_status["nextaction"]=="close"):
            laydoor_action = "FERMETURE"
        dt2 = datetime.datetime.fromisoformat(layscheduler_status["actiontime"])
        laydoor_time = datestr(dt2)
        today = datetime.date.today()
        (sunrise, sunset) = suntime.sun_events(today, location.latitude, location.longitude)
        (voltage, relay) = ipc.send(35022, "status")
        bme = bme680.data()
        dataval = {
            "title": settings.data["title"],
            "ip": self.__ip,
            "commit": self.__commit,
            "maindoor_label": maindoor_label,
            "maindoor_action": maindoor_action,
            "maindoor_time":maindoor_time,
            "laydoor_label": laydoor_label,
            "laydoor_action": laydoor_action,
            "laydoor_time":laydoor_time,
            "current_time":datestr(datetime.datetime.now()),
            "sunrise":sunrise.time().isoformat('minutes'),
            "sunset":sunset.time().isoformat('minutes'),
            "temperature":"{:.1f}".format(bme["temperature"]),
            "pressure":"{:.1f}".format(bme["pressure"]),
            "humidity":"{}".format(int(bme["humidity"])),
            "voltage":"{:.1f}".format(voltage)
        }
        tmpl = lookup.get_template("index.html")
        return tmpl.render(status=dataval)

    @cherrypy.expose
    @cherrypy.tools.json_out()
    def status(self):

        today = datetime.date.today()
        (sunrise, sunset) = suntime.sun_events(today, location.latitude, location.longitude)
        print(f"[HTTP] Status requested. {today}.")
        data = {}
        data["title"] = settings.data["title"]
        data["email"] = settings.data["email"]
        data["current_time"] = datestr2(datetime.datetime.now())
        data["mainscheduler"] = self.__mainscheduler.status()
        data["layscheduler"] = self.__layscheduler.status()
        data["maindoor"] = self.__maindoor.status()
        data["laydoor"] = self.__laydoor.status()
        data["mainscheduler_config"] = self.__mainscheduler.config()
        data["layscheduler_config"] = self.__layscheduler.config()
        data["sun"] = {"rise":sunrise.time().isoformat('minutes'), "set":sunset.time().isoformat('minutes')}
        (voltage, relay) = ipc.send(35022, "status")
        data["battery"] = {"voltage": voltage, "relay": relay}
        self.log.info(f"[HTTP] status = {data}")
        cherrypy.response.status = 200
        return data


    @cherrypy.expose
    @cherrypy.tools.json_out()
    def report(self):
        print(f"[HTTP] Report requested.")
        data = {}
        data["message"] = self.__mainscheduler.checkAlarm()
        print(f"[HTTP] report = {data}")
        cherrypy.response.status = 200
        return data

    @cherrypy.expose
    def closemaindoor(self):
        print("[HTTP] Closing main door requested")
        self.__maindoor.close()
        cherrypy.response.status = 204
        return ""

    @cherrypy.expose
    def openmaindoor(self):
        print("[HTTP] Opening main door requested")
        self.__maindoor.open()
        cherrypy.response.status = 204
        return ""

    @cherrypy.expose
    def closelaydoor(self):
        print("[HTTP] Closing lay door requested")
        self.__laydoor.close()
        cherrypy.response.status = 204
        return ""

    @cherrypy.expose
    def openlaydoor(self):
        print("[HTTP] Opening lay door requested")
        self.__laydoor.open()
        cherrypy.response.status = 204
        return ""

    @cherrypy.expose
    @cherrypy.tools.json_in()
    def config(self):
        if (cherrypy.request.method=="POST"):
            print("[HTTP] Setting scheduler config")
            jsonData = cherrypy.request.json
            print(f"[HTTP] config = {jsonData}")
            needToSave = False
            if "email" in jsonData:
                value = jsonData['email']
                print(f"[HTTP] Setting alert email: {value}")
                settings.data['email'] = value
                needToSave = True
            if "mainscheduler" in jsonData:
                if "open_time_offset" in jsonData['mainscheduler']:
                    value = jsonData['mainscheduler']['open_time_offset']
                    print(f"[HTTP] Setting open time offset for main scheduler: {value}")
                    self.__mainscheduler.set_open_offset(value)
                    settings.data['mainscheduler']['open_time_offset'] = value
                    needToSave = True
                if "close_time_offset" in jsonData['mainscheduler']:
                    value = jsonData['mainscheduler']['close_time_offset']
                    print(f"[HTTP] Setting close time offset for main scheduler: {value}")
                    self.__mainscheduler.set_close_offset(value)
                    settings.data['mainscheduler']['close_time_offset'] = value
                    needToSave = True
                if "min_open_hours" in jsonData['mainscheduler']:
                    value = jsonData['mainscheduler']['min_open_hours']
                    print(f"[HTTP] Setting min open hour array for main scheduler: {value}")
                    self.__mainscheduler.set_min_hours(value)
                    settings.data['mainscheduler']['min_open_hours'] = value
                    needToSave = True
            if "layscheduler" in jsonData:
                if "open_time_offset" in jsonData['layscheduler']:
                    value = jsonData['layscheduler']['open_time_offset']
                    print(f"[HTTP] Setting open time offset for lay scheduler: {value}")
                    self.__layscheduler.set_open_offset(value)
                    settings.data['layscheduler']['open_time_offset'] = value
                    needToSave = True
                if "close_time_offset" in jsonData['layscheduler']:
                    value = jsonData['layscheduler']['close_time_offset']
                    print(f"[HTTP] Setting close time offset for lay scheduler: {value}")
                    self.__layscheduler.set_close_offset(value)
                    settings.data['layscheduler']['close_time_offset'] =value
                    needToSave = True

            if needToSave:
                settings.save()
            cherrypy.response.status = 204
            return ""
        else:
            print("[HTTP] Method not allowed")
            cherrypy.response.status = 405

