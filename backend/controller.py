import RPi.GPIO as GPIO
from utils import log

# GPIO Pins
FAN_PIN = 26
RED_PIN = 17
GREEN_PIN = 27
BLUE_PIN = 22

# Setup GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(FAN_PIN, GPIO.OUT)
GPIO.setup(RED_PIN, GPIO.OUT)
GPIO.setup(GREEN_PIN, GPIO.OUT)
GPIO.setup(BLUE_PIN, GPIO.OUT)

# Initialize PWM
fan_pwm = GPIO.PWM(FAN_PIN, 1000)   # 1 kHz for fan
red_pwm = GPIO.PWM(RED_PIN, 1000)   # 1 kHz for RGB
green_pwm = GPIO.PWM(GREEN_PIN, 1000)
blue_pwm = GPIO.PWM(BLUE_PIN, 1000)

fan_pwm.start(0)
red_pwm.start(0)
green_pwm.start(0)
blue_pwm.start(0)


# --- Fan Control ---
def control_fan(speed):
    """
    speed: 0 → OFF, 1 → Low, 2 → Medium, 3 → High
    """
    try:
        duty_cycle = int(speed) * 33  # 1 → 33%, 2 → 66%, 3 → 99%
        fan_pwm.ChangeDutyCycle(min(duty_cycle, 100))
        log(f"Fan speed set to {speed}")
    except Exception as e:
        log(f"Error controlling fan: {e}")


# --- RGB Control ---
def control_rgb(r, g, b):
    """
    r, g, b: 0-100 (PWM duty cycle %)
    Example: control_rgb(50, 0, 100) → Red half brightness, Blue full brightness
    """
    try:
        r_dc = min(max(int(r), 0), 100)
        g_dc = min(max(int(g), 0), 100)
        b_dc = min(max(int(b), 0), 100)

        red_pwm.ChangeDutyCycle(r_dc)
        green_pwm.ChangeDutyCycle(g_dc)
        blue_pwm.ChangeDutyCycle(b_dc)

        log(f"RGB PWM set to R:{r_dc}%, G:{g_dc}%, B:{b_dc}%")
    except Exception as e:
        log(f"Error controlling RGB: {e}")


# --- Cleanup ---
def cleanup():
    try:
        fan_pwm.stop()
        red_pwm.stop()
        green_pwm.stop()
        blue_pwm.stop()
        GPIO.cleanup()
        log("GPIO cleanup done")
    except Exception as e:
        log(f"Error during cleanup: {e}")
