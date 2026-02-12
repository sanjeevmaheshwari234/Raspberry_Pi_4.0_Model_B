import RPi.GPIO as GPIO
import time

in1 = 22
in2 = 25

GPIO.setmode(GPIO.BCM)
GPIO.setup([in1,in2],GPIO.OUT, initial = GPIO.LOW) # pin 22 , 25
GPIO.setup(18,GPIO.OUT) # enable pin 18
pwm = GPIO.PWM(18,1000)
pwm.start(0)

try:
    while True:
        for speed in range (0,101,10):
            pwm.ChangeDutyCycle(speed)
            GPIO.output(in1,GPIO.HIGH)
            print(f"Speed = {speed} %")
            time.sleep(3)
        for speed in range (100,-1,-10):
            pwm.ChangeDutyCycle(speed)
            GPIO.output(in1,GPIO.HIGH)
            print(f"Speed = {speed} %")
            time.sleep(3)
            
except KeyboardInterrupt:
    print("Key press , Exiting......")
finally:
    GPIO.cleanup()