import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(26,GPIO.IN) #  PIR SENSOR
GPIO.setup(22,GPIO.OUT)#  LED
GPIO.setup(27,GPIO.OUT) # LED

while True:
    Pessiv = GPIO.input(26)# PIR SENSOR  
    if Pessiv == 1:
        GPIO.output(22,GPIO.HIGH)
        GPIO.output(27,GPIO.LOW)
        print("on")
        
    else:
        GPIO.output(27,GPIO.HIGH)
        GPIO.output(22,GPIO.LOW)
        print("Off")
        