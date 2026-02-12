# LED ON OFF / Street Light
import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(26,GPIO.IN)  # LDR 
GPIO.setup(27,GPIO.OUT) # Led
GPIO.setup(22,GPIO.OUT) # Led
GPIO.setup(6,GPIO.OUT) # BUZZER





while True:
    ldr = GPIO.input(26)
    if ldr == 1:
        GPIO.output(27,GPIO.HIGH)
        GPIO.output(22,GPIO.HIGH) 
        print("LED ON")
        GPIO.output(6,GPIO.HIGH) # buzzer
        time.sleep(3)
        GPIO.output(6,GPIO.LOW)
        while GPIO.input(26):
            time.sleep(0.5)
            
    else :
        GPIO.output(27,GPIO.LOW)
        GPIO.output(22,GPIO.LOW)
        GPIO.output(6,GPIO.LOW)
        print("LED OFF")
    
    