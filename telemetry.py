
drone_location = "Main Gate"
drone_altitude = 20
drone_speed = 5
drone_battery = 85
drone_time = "12:00 PM"


def get_telemetry():

    telemetry_data = {
        "location": drone_location,
        "altitude": drone_altitude,
        "speed": drone_speed,
        "battery": drone_battery,
        "time": drone_time
    }

    return telemetry_data
