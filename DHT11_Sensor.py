import time
import board
import adafruit_dht

dht = adafruit_dht.DHT11(board.D4,use_pulseio = False) # BCM Pin According

while True:
    try:
        
        temperature = dht.temperature
        humidity = dht.humidity
        
        if temperature is not None and humidity is not None:
            print(f"temperature  : {temperature: .2f} C Humidity : {humidity:.1f}%")
        else:
            print("Sensor Failure. check wiring")
            
            
            
            
    except RuntimeError as e:
        print(f"Reading error:",e)
        
    time.sleep(2) # dht is slow 