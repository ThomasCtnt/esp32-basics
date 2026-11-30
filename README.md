# ESP32 basics

Small MicroPython programs written while learning electronics with an ESP32.
Each file is a standalone exercise, from a blinking LED to a two-player reflex game.

## Hardware

- ESP32 DevKit (30 pins, ESP32-WROOM-32D)
- Breadboard and jumper wires
- Red LED and 150 Ω resistor
- 2 push buttons
- 10 kΩ potentiometer
- Passive buzzer (KY-006)

## Programs

| File | What it does |
| --- | --- |
| `clignotement.py` | Blinks the on-board LED |
| `sos.py` | Sends SOS in Morse code with a LED |
| `interrupteur.py` | Uses a push button as a toggle switch |
| `variateur.py` | Dims a LED with a potentiometer (PWM) |
| `melodie.py` | Plays a melody on a passive buzzer |
| `reflexes_game_v1.py` | Creates a reflexes game with sound played for fastest player to press button after led is on |
| `reflex_game_final.py` | Two-player reflex game, first to 3 points |

## Reflex game

The LED turns on after a random delay. The first player to press wins the round.
Pressing before the LED turns on is a false start and gives the point to the other player.

### Wiring

| Component | ESP32 pin |
| --- | --- |
| LED (through a 150 Ω resistor) | D13 |
| Buzzer signal | D25 |
| Player 1 button | D14 |
| Player 2 button | D27 |
| All grounds | GND |

## How to run

1. Flash MicroPython on the ESP32.
2. Open a file in Thonny and press Run.
3. To start a program at power-up, save it on the board as `main.py`.
