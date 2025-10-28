import Adafruit_DHT
from utils import log

DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4

def read_environment():
    humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
    if humidity is not None and temperature is not None:
        log(f"Temp: {temperature}°C, Humidity: {humidity}%")
        return temperature
    else:
        log("Sensor read failed")
        return None
