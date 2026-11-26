from machine import Pin
import time

led = Pin(13, Pin.OUT)

def eclair(duree):
    led.on()
    time.sleep(duree)
    led.off()
    time.sleep(0.2)
    
def lettre(input_lettre):
    duree_lettre = 0.2 if input_lettre == "s" else 1
    
    for i in range(3):
        eclair(duree_lettre)
        
def repetition(count):
    for i in range(count):
        lettre("s")
        time.sleep(0.5)
        lettre("o")
        time.sleep(0.5)
        lettre("s")
        time.sleep(1)
        
repetition(3)        