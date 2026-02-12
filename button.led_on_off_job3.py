import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(22,GPIO.OUT)  # led
GPIO.setup(27,GPIO.OUT)  # led
GPIO.setup(26,GPIO.IN,pull_up_down = GPIO.PUD_UP)
GPIO.setup(19,GPIO.IN,pull_up_down = GPIO.PUD_UP)


while True :
    
    button  = GPIO.input(26)
    button1 = GPIO.input(19)

#     if button == 0 :
#         GPIO.output(22,GPIO.HIGH)   
#     else:
#         GPIO.output(22,GPIO.LOW)


#   using two button Led On off

    if button == 0 :
         GPIO.output(22,GPIO.HIGH)
         GPIO.output(27,GPIO.HIGH)

    elif button1 == 0 :
         GPIO.output(22,GPIO.LOW)
         GPIO.output(27,GPIO.LOW)
    

        
