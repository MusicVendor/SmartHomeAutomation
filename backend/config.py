import os

WRITE_API_KEY = os.getenv("WRITE_API_KEY")
READ_API_KEY = os.getenv("READ_API_KEY")
THINGSPEAK_READ_URL = os.getenv("THINGSPEAK_READ_URL")
THINGSPEAK_WRITE_URL = os.getenv("THINGSPEAK_WRITE_URL")

HOME_LATITUDE = 22.7195687
HOME_LONGITUDE = 75.8577258

THRESHOLD_TEMPERATURE = 18.0

dataFile = {
    "latitude": 22.7195687,
    "longitude": 75.8577258,
    "fanSpeed": 1,
    "red": 0,
    "blue": 45,
    "green": 16,
    "save_point": 0,
}