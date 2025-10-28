import requests
import time
import threading
from utils import calculate_distance, log
from controller import control_fan, control_rgb
from sensor import read_environment
from config import *

lock = threading.Lock()

def readData():
    global dataFile
    while True:
        try:
            res = requests.get(THINGSPEAK_READ_URL)
            if res.status_code == 200:
                data = res.json()
                feeds = data.get("feeds", [])

                if feeds:
                    latest = feeds[0]
                    try:
                        lat = float(latest.get("field1", HOME_LATITUDE))
                        lon = float(latest.get("field2", HOME_LONGITUDE))
                    except ValueError:
                        log("Invalid coordinates received")
                        continue

                    fanSpeed = latest.get("field3", "1")
                    red = latest.get("field4", "0")
                    blue = latest.get("field5", "0")
                    green = latest.get("field6", "0")
                    save_point = latest.get("field7", "0")

                    distance = calculate_distance(HOME_LATITUDE, HOME_LONGITUDE, lat, lon)
                    log(f"Coordinates: ({lat}, {lon}) | Distance from home: {distance:.2f} km | Save Point: {save_point}")

                    with lock:
                        # --- Manual Override ---
                        if save_point == "1":
                            dataFile.update({
                                "fanSpeed": fanSpeed,
                                "red": red,
                                "blue": blue,
                                "green": green,
                            })
                            control_fan(int(fanSpeed))
                            control_rgb(int(red), int(green), int(blue))
                            log(f"[Manual Override] Fan: {fanSpeed}, RGB: ({red}, {green}, {blue})")

                        # --- Geo-based + Temperature Automation ---
                        elif distance < 0.3:
                            temperature = read_environment()
                            log(f"[Automation] Temperature read: {temperature}°C")
                            if temperature > THRESHOLD_TEMPERATURE:
                                if temperature > 30:
                                    dataFile.update({"fanSpeed": 3, "red": 100, "green": 0, "blue": 0})
                                    control_fan(3)
                                    control_rgb(100, 0, 0)
                                    log("[Automation] Hot (>30°C): Fan 3, RGB Red")
                                elif temperature > 25:
                                    dataFile.update({"fanSpeed": 2, "red": 0, "green": 100, "blue": 0})
                                    control_fan(2)
                                    control_rgb(0, 100, 0)
                                    log("[Automation] Warm (25-30°C): Fan 2, RGB Green")
                                else:
                                    dataFile.update({"fanSpeed": 1, "red": 0, "green": 0, "blue": 100})
                                    control_fan(1)
                                    control_rgb(0, 0, 100)
                                    log("[Automation] Mild (THRESHOLD-25°C): Fan 1, RGB Blue")
                            else:
                                dataFile.update({"fanSpeed": 0, "red": 0, "green": 50, "blue": 100})
                                control_fan(0)
                                control_rgb(0, 50, 100)
                                log("[Automation] Cold (<THRESHOLD): Fan 0, RGB Cyan")
                        else:
                            # User away → turn off devices
                            dataFile.update({"fanSpeed": 0, "red": 0, "green": 0, "blue": 0})
                            control_fan(0)
                            control_rgb(0, 0, 0)
                            log("[Automation] User away: Fan OFF, RGB OFF")

                else:
                    log("No feed data found.")
            else:
                log(f"Failed to fetch data: {res.status_code}")

        except Exception as e:
            log(f"Error in readData: {e}")

        time.sleep(5)


def writeData():
    global dataFile
    while True:
        try:
            with lock:
                payload = {
                    "field1": dataFile["latitude"],
                    "field2": dataFile["longitude"],
                    "field3": dataFile["fanSpeed"],
                    "field4": dataFile["red"],
                    "field5": dataFile["blue"],
                    "field6": dataFile["green"],
                    "field7": dataFile["save_point"],
                }

            res = requests.get(THINGSPEAK_WRITE_URL, params=payload)
            if res.status_code == 200:
                log("Data written successfully to ThingSpeak")
            else:
                log(f"Failed to write data: {res.status_code}")

        except Exception as e:
            log(f"Error in writeData: {e}")

        time.sleep(30)