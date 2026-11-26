from machine import Pin, PWM
import time

buzzer = PWM(Pin(25))

partition = [(262, 0.3), (262, 0.3), (262, 0.3), (294, 0.3),
             (330, 0.6), (294, 0.6), (262, 0.3), (330, 0.3),
             (294, 0.3), (294, 0.3), (262, 0.6)]

def note(frequence, duration):
    buzzer.freq(frequence)
    buzzer.duty(512)
    time.sleep(duration)
    buzzer.duty(0)
    time.sleep(0.05)
    
def melody(partition):
    for freq, duration in partition:
        note(freq, duration)
        
melody(partition)