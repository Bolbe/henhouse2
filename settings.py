import json
import os

data = {

    "title": "Henhouse",
    "network": {
        "port": 35001,
        "password": "cotcotcodec"
    },
    "solar": False,
    "mainscheduler": {
        "open_time_offset": -45,
        "close_time_offset": 35,
        "min_open_hours": [0.0,0.0,0.0,0.0,0.0,0.0,0.0]
    },
    "layscheduler": {
        "open_time_offset": 0,
        "close_time_offset": 0
    },
}

def save():
    with open("settings.json", 'w') as f:
        json.dump(data, f, indent=4)

if os.path.exists("settings.json"):
    with open("settings.json") as f:
        data_read = json.load(f)
        for key in data_read:
            if (key in data):
                data[key] = data_read[key]
else:
    save()

