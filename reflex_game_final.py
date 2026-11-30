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

def start_led_on():
    led.on()
    debut_led_on = time.ticks_ms()
    return debut_led_on

def play_round():
    wait_ms = random.uniform(2, 6) * 1000
    wait_start = time.ticks_ms()
    false_start = 0
    
    while time.ticks_diff(time.ticks_ms(), wait_start) < wait_ms:
        pressed_1 = button_player_1.value() == 0
        pressed_2 = button_player_2.value() == 0
        
        if pressed_1:
            false_start = 1
            winner = 2
            break
        elif pressed_2:
            false_start = 2
            winner = 1
            break

    if false_start == 0:
        time_start_led_on = start_led_on()
        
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
    else:
        print("Faux départ du joueur", false_start)
        
    winner_frequency = 262 if winner == 1 else 523
    note(winner_frequency, 0.5)
    return winner

score_player_1 = 0
score_player_2 = 0

while score_player_1 < 3 and score_player_2 < 3:
    winner = play_round()
    
    if winner == 1:
        score_player_1 += 1
    else:
        score_player_2 += 1
        
    print("Scores :", score_player_1, "-", score_player_2)
    time.sleep(2)
    
final_winner = "Joueur 1" if score_player_1 == 3 else "Joueur 2"

print("Fin de la partie, le gagnant est le", final_winner)

