import serial
import time
import atexit
import hid
import sys
import argparse

# initialize parser
parser = argparse.ArgumentParser()

# device identification
parser.add_argument("-d", "--device", default="CM108B", help="Target chip. Can be: CM108AH, CM119A, CM119B, CM108B, AIOC. Defaults to CM108B.")
parser.add_argument("-v","--vid", help="Target device VID. Overrides chip selection.")
parser.add_argument("-p","--pid", help="Target device PID. Overrides chip selection.")

#listener parameters
parser.add_argument("-s", "--serial", help="Serial port to use.")
parser.add_argument("-g", "--gpio", default=3, help="GPIO pin to use. Can be: 1, 2, 3, 4. Defaults to 3.")
parser.add_argument("-q", "--query_ms", default=5, help="Query delay in ms. Defaults to 5.")
parser.add_argument("-n", "--no_message", action="store_true", help="PTT ON and PTT OFF messages")

args = parser.parse_args()

#check we have a serial port defined
if args.serial is None:
    print("No serial port defined! Exiting now.")
    sys.exit() 

if (args.vid is not None) and (args.pid is not None):
    CM1XX_VID = int(args.vid, 16)
    CM1XX_PID = int(args.pid, 16)
elif args.device == "CM108B":
    CM1XX_VID = 0x0D8C
    CM1XX_PID = 0x0012
elif args.device == "CM108AH":
    CM1XX_VID = 0x0D8C
    CM1XX_PID = 0x0139
elif args.device == "CM119A":
    CM1XX_VID = 0x0D8C
    CM1XX_PID = 0x013a
elif args.device == "CM119B":
    CM1XX_VID = 0x0D8C
    CM1XX_PID = 0x0013
elif args.device == "AIOC":
    CM1XX_VID = 0x1209
    CM1XX_PID = 0x7388
elif args.device == "SSS1621":
    CM1XX_VID = 0x0C76
    CM1XX_PID = 0x1605
else:
    print("Unrecognised chip type! Exiting now.")
    sys.exit()

GPIO = args.gpio
serial_port = args.serial
delay_ms = args.query_ms/1000

message_PTT_start = [bytearray(b'\x00\x00\x01\x01\x00'),bytearray(b'\x00\x00\x02\x02\x00'),bytearray(b'\x00\x00\x04\x04\x00'),bytearray(b'\x00\x00\x08\x08\x00')]
PTT_status = False

ser = serial.Serial(serial_port, rtscts=True)

CM1XX_USB = hid.device()
CM1XX_USB.open(CM1XX_VID, CM1XX_PID)

print("Starting PTT monitoring!")

def exit_handler():
    ser.close()
    CM1XX_USB.close()

atexit.register(exit_handler)

while 1:
    cts_status = ser.cts

    if cts_status and not PTT_status:
        CM1XX_USB.write(message_PTT_start[GPIO-1])
        PTT_status = True
        if not(args.no_message): print("PTT ON")

    if not cts_status and PTT_status:
        CM1XX_USB.write(bytearray(b'\x00\x00\x00\x00\x00'))
        PTT_status = False
        if not(args.no_message): print("PTT OFF")   
    
    time.sleep(delay_ms)