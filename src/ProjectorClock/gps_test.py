
import machine
from time import sleep
from gps import MicroPythonGPS

# Define the UART pins and create a UART object
mpy_gps = MicroPythonGPS()
gps_serial = machine.UART(1, baudrate=9600, tx=4, rx=5)

print('Initialised')

while True:
    try:
        while gps_serial.any():
            data = gps_serial.read()
            print(data)
            for byte in data:
                stat = mpy_gps.update(chr(byte))
            if stat is not None:
                # Print parsed GPS data
                print('UTC Timestamp:', mpy_gps.timestamp)
                print('Date:', mpy_gps.date_string('long'))
                print('Latitude:', mpy_gps.latitude_string())
                print('Longitude:', mpy_gps.longitude_string())
                print('Altitude:', mpy_gps.altitude)
                print('Satellites in use:', mpy_gps.satellites_in_use)
                print('Horizontal Dilution of Precision:', mpy_gps.hdop)
                print()

    except Exception as e:
        print(f"An error occurred: {e}")
    # sleep(10)
