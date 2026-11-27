from machine import Pin, PWM
import time
import random

buzzer = PWM(Pin(25))
buzzer.duty(0)

button_player_1 = Pin(14, Pin.IN, Pin.PULL_UP)
button_player_2 = Pin(27, Pin.IN, Pin.PULL_UP)

led = Pin(13, Pin.OUT)

def note(frequence, duration):
    buzzer.freq(frequence)
    buzzer.duty(512)
    time.sleep(duration)
    buzzer.duty(0)
    time.sleep(0.05)

def random_led_on():
    time.sleep(random.uniform(2, 6))
    led.on()
    debut_led_on = time.ticks_ms()
    return debut_led_on

time_start_led_on = random_led_on()

while True:
    pressed_player_1 = button_player_1.value() == 0
    pressed_player_2 = button_player_2.value() == 0
    
    if pressed_player_1:
        winner = 1
        break
    elif pressed_player_2:
        winner = 2
        break

time_elapsed_before_led_off = time.ticks_diff(time.ticks_ms(), time_start_led_on)

print("Gagnant : joueur", winner, "a appuyé sur le bouton en", time_elapsed_before_led_off, "ms")
led.off()

winner_frequency = 262 if winner == 1 else 523

note(winner_frequency, 0.5)
    