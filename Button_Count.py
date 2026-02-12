import RPi.GPIO as GPIO
import time

# GPIO pin numbers (BOARD mode)
btn = 37

GPIO.setmode(GPIO.BOARD)

# Setup pins
GPIO.setup(btn, GPIO.IN, pull_up_down=GPIO.PUD_UP)

count = 0  # button press counter

try:
    while True:
        if GPIO.input(btn) == GPIO.HIGH:
            count += 1
            print(count)

            # wait until button is released (prevents multiple counts)
            while GPIO.input(btn) == GPIO.HIGH:
                time.sleep(0.05)

        time.sleep(0.05)

except KeyboardInterrupt:
    GPIO.cleanup()
