import board
import time
import busio
import adafruit_tcs34725


i2c = busio.I2C(board.SCL,board.SDA)
sensor = adafruit_tcs34725.TCS34725(i2c)
sensor.integration_time = 100 # Convert Analog to Digital 100 MicroSecond, 1000 (1 Second)
sensor.gain = 4 # 1x ,2x ,4x, 8x Zoom



print("Sensor Running.......!")



while True:
    try:
        r,g,b,light = sensor.color_raw
        print(f"Red = {r}, Green = {g}, Blue = {b}, Light = {light}")
        time.sleep(1)
        if 1200<r<3000:
            print("Red Object ")
        elif 1200<g<3000:
            print("Grenn Object ")
        elif 1200<b<3000:
            print("Blue Object ")
        
    except: 
        print("interrupted")
    
        


