import threading
from thingspeak_io import readData, writeData
from config import dataFile
from utils import log
from controller import cleanup

if __name__ == "__main__":
    log("Starting Home Automation System...")

    try:
        # Start threads
        t1 = threading.Thread(target=readData, daemon=True)
        t2 = threading.Thread(target=writeData, args=(dataFile,), daemon=True)
        t1.start()
        t2.start()

        # Keep main thread alive while workers run
        while True:
            pass

    except KeyboardInterrupt:
        log("Keyboard Interrupt detected. Shutting down...")

    finally:
        # Ensure all GPIO resources are freed safely
        cleanup()
        log("Home Automation System stopped safely.")