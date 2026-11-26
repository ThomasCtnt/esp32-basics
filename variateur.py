from machine import Pin, ADC, PWM
import time

alim = Pin(27, Pin.OUT)
alim.on()

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)

led = PWM(Pin(13), freq=1000)

while True:
    valeur = pot.read()
    luminosite = valeur // 4
    led.duty(luminosite)
    time.sleep(0.02)