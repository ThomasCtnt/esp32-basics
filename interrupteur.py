from machine import Pin
import time

bouton = Pin(14, Pin.IN, Pin.PULL_UP)
led = Pin(13, Pin.OUT)
is_on = False
was_pressed = bouton.value() == 0

while True:
    pressed = bouton.value() == 0
    
    if pressed and pressed != was_pressed:
        is_on = not is_on
        
        if is_on:
            led.on()
        else:
            led.off()
    
    time.sleep_ms(25)
    was_pressed = pressed