import time

for i in range(10):
    print("Clignotement", i + 1, "Pair" if (i + 1) % 2 == 0 else "Impair")
    time.sleep(0.25)
    
print("Terminé")