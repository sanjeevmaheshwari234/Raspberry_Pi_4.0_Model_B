import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(26,GPIO.IN,pull_up_down = GPIO.PUD_UP) # SPDT Button
GPIO.setup(27,GPIO.OUT) # Led
GPIO.setup(22,GPIO.OUT) # Led

count = 0
while True:
    
    button = GPIO.input(26)
    
    if button == 0:
        count+= 1
        if count == 1: 
            GPIO.output(27,GPIO.HIGH)
            GPIO.output(22,GPIO.HIGH)
            print("On")
            while GPIO.input(26) == 0:
                pass
            while GPIO.input(26) == 1:
                pass
            count+= 1
        
        if count == 2 :
            GPIO.output(27,GPIO.LOW)
            GPIO.output(22,GPIO.LOW)
            print("Off")
            while GPIO.input(26) == 1:
                pass
            while GPIO.input(26) == 0:
                pass
            count = 0
        
