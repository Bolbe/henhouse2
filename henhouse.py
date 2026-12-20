import sys
import settings
import hwconf
import scheduler
import layingdoorcontrol
import maindoorcontrol
import location
import voltage
import cherrypy
from dasbus.connection import SessionMessageBus

laying_door = layingdoorcontrol.LayingDoorControl()

laying_scheduler = scheduler.Scheduler("Laying door",
                                   latitude=location.latitude,
                                   longitude=location.longitude,
                                   open_offset=settings.data["layscheduler"]["open_time_offset"],
                                   close_offset=settings.data["layscheduler"]["close_time_offset"],
                                   door=laying_door)

expectedLayState = laying_scheduler.status()["expectedstate"]
log.info(f"[Main] Expected state for lay door: {expectedLayState}")
if (expectedLayState=="open"):
    laying_door.open()
elif (expectedLayState=="close"):
    laying_door.close()

main_door = maindoorcontrol.MainDoorController()

maindoor_scheduler = scheduler.Scheduler("Main door",
                                   latitude=location.latitude,
                                   longitude=location.longitude,
                                   open_offset=settings.data["mainscheduler"]["open_time_offset"],
                                   close_offset=settings.data["mainscheduler"]["close_time_offset"],
                                   min_hours=settings.data["mainscheduler"]["min_open_hours"],
                                   door=main_door)

expectedState = maindoorscheduler.status()["expectedstate"]
log.info(f"[Main] Expected state for maindoor: {expectedState}")
if (expectedState=="open"):
    main_door.open()
elif (expectedState=="close"):
    main_door.close()

# Send state 3 to monitor (app started)
monitor_proxy = bus.get_proxy("/henhouse/monitor", "henhouse.monitor")
monitor_proxy.SetState(3)

cherryPort = settings.data["network"]["port"]
cherrypy.config.update({'server.socket_port': cherryPort})

cherrypy.quickstart(httphenhouse.HttpHenhouse(main_door,
                                              maindoor_scheduler,
                                              laying_door,
                                              laying_scheduler,
                                              voltage.value),
                    '/',
                    "cherry.conf")
