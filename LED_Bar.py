import RPi.GPIO as GPIO
import time
import math

led = [11,13,15,29,31]



GPIO.setmode(GPIO.BOARD)
# GPIO.setup(led0,GPIO.OUT)
# GPIO.setup(led1,GPIO.OUT)
# GPIO.setup(led2,GPIO.OUT)
# GPIO.setup(led3,GPIO.OUT)
# GPIO.setup(led4,GPIO.OUT)
GPIO.setup(led,GPIO.OUT)

while True:
     for n in range (0,5):
         GPIO.output(led[n],GPIO.HIGH)
         time.sleep(0.1)
         GPIO.output(led[n],GPIO.LOW)
    
    
#     GPIO.output(led4,GPIO.HIGH)
#     time.sleep(0.1)
#     GPIO.output(led3,GPIO.HIGH)
#     time.sleep(0.1)
#     GPIO.output(led2,GPIO.HIGH)
#     time.sleep(0.1)
#     GPIO.output(led1,GPIO.HIGH)
#     time.sleep(0.1)
#     GPIO.output(led0,GPIO.HIGH)
#     time.sleep(0.1)
#     time.sleep(0.1)
#     GPIO.output(led4,GPIO.LOW)
#     time.sleep(0.1)
#     GPIO.output(led3,GPIO.LOW)
#     time.sleep(0.1)
#     GPIO.output(led2,GPIO.LOW)
#     time.sleep(0.1)
#     GPIO.output(led1,GPIO.LOW)
#     time.sleep(0.1)
#     GPIO.output(led0,GPIO.LOW)
#     time.sleep(0.1)
    