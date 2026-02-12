import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(22,GPIO.OUT)
GPIO.setup(17,GPIO.OUT)
GPIO.setup(27,GPIO.OUT)
led=0
while True:
    
    led = led+1
    GPIO.output(22,GPIO.HIGH)
    time.sleep(1)
    GPIO.output(22,GPIO.LOW)
    #time.sleep(1)
   
    
    GPIO.output(27,GPIO.HIGH)
    time.sleep(1)
    GPIO.output(27,GPIO.LOW)
    #time.sleep(1)
    
    
    GPIO.output(17,GPIO.HIGH)
    time.sleep(1)
    GPIO.output(17,GPIO.LOW)
    #time.sleep(1) 
    
   
    GPIO.output(27,GPIO.HIGH)
    time.sleep(1)
    GPIO.output(27,GPIO.LOW)
    #time.sleep(1)
    
    
    GPIO.output(22,GPIO.HIGH)
    time.sleep(1)
    GPIO.output(22,GPIO.LOW)
    #time.sleep(1)
    print(led,end=', ')