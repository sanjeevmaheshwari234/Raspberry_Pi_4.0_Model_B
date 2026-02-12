import RPi.GPIO as GPIO
import time

pluse = 29
negativ = 31
btn = 37

GPIO.setmode(GPIO.BOARD)
GPIO.setup(pluse,GPIO.OUT)
GPIO.setup(negativ,GPIO.OUT)
GPIO.setup(btn,GPIO.IN,pull_up_down=GPIO.PUD_UP)

try :
    while True:
        
    
#     Clock Wise
        if GPIO.input(btn) == 1:
            GPIO.output(pluse,GPIO.HIGH)
            GPIO.output(negativ,GPIO.LOW)
            print("Clock wise Run Motor ")
            time.sleep(0.4)
            while GPIO.input(btn) == 1 :
                pass
#     2 Secind off Time
        elif GPIO.input(btn) == 1 :
            GPIO.output(pluse,GPIO.LOW)
            GPIO.output(negativ,GPIO.LOW)
            print(" Motor OFF  ")
            time.sleep(0.3)
            while GPIO.input(btn) == 1 :
                pass
#     Anti Clockwise
        
        elif GPIO.input(btn) == 1:
            GPIO.output(pluse,GPIO.LOW)
            GPIO.output(negativ,GPIO.HIGH)
            print("Anti Clock wise Run Motor ")
            time.sleep(0.4)
            while GPIO.input(btn) == 1:
                pass
        
# #     time.sleep(3)
#     GPIO.output(pluse,GPIO.LOW)
#     GPIO.output(negativ,GPIO.LOW)
#     print(" Off Motor ")
#     time.sleep(1)
except KeyboardInterrupt:
    print()
    
finally:
    GPIO.cleanup()
    