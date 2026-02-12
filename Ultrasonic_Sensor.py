import RPi.GPIO as GPIO
import time

trig = 11
echo = 13
buzzer = 37
led = 29
led1 = 31

GPIO.setmode(GPIO.BOARD)
GPIO.setup(trig,GPIO.OUT)
GPIO.setup(echo,GPIO.IN)
GPIO.setup(buzzer,GPIO.OUT)
GPIO.setup(led,GPIO.OUT)   # green led
GPIO.setup(led1,GPIO.OUT)# BUZZER
startTime = 0
endTime  = 0

while True:
  
    GPIO.output(trig,GPIO.LOW)
    time.sleep(0.00001)
    GPIO.output(trig,GPIO.HIGH)
    time.sleep(0.00001)
    while GPIO.input(echo) == 0:
        startTime = time.time()
            
    while GPIO.input(echo) == 1:
        endTime = time.time()
    
    totalTime = endTime - startTime
    distance = (totalTime * 34300)/2
    distancem = round(distance,2)
    
    if distancem <= 100 :
        GPIO.output(led,GPIO.HIGH) # green led
        GPIO.output(led1,GPIO.LOW)
        time.sleep(distancem/100)
        GPIO.output(buzzer,GPIO.HIGH)
        time.sleep(distancem/100)
        GPIO.output(buzzer,GPIO.LOW)
        
#     elif 10 <= distancem and distancem <= 100 :
#         print(f" Distance in {distancem}  cm")              #   <- Car parking Logic
#         GPIO.output(led,GPIO.HIGH) # green led
#         GPIO.output(led1,GPIO.LOW)
#         time.sleep(distancem/100)
#         GPIO.output(buzzer,GPIO.HIGH)
#         time.sleep(distancem/100)
#         GPIO.output(buzzer,GPIO.LOW)
    else:
        GPIO.output(led,GPIO.LOW)
        GPIO.output(buzzer,GPIO.LOW)
        GPIO.output(led1,GPIO.HIGH)
   
    print(f" Distance in {distancem}  cm")
    time.sleep(0.1)
    
    