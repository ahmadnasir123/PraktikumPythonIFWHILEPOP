# Program tiga dadu oleh NIM 7312511005 

import random

print("Simulasi Lempar 3 Dadu (20 Kali)")
print("--------------------------------")

for i in range (1, 21):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    d3 = random.randint(1, 6)

    print(f"Lemparan ke-{i}: D1={d1}, D2={d2}, D3={d3}")

    # Cek kondisi triple one
    if d1 == 1 and d2 == 1 and d3 == 1:
        print(">>TRIPLE ONE!!")

    # Cek kondisi Triple Six
    elif d1 == 6 and d2 == 6 and d3 == 6:
        print(">> TRIPLE SIX!!")
    
    # Cek kondisi Double Dice (minimal 2 yang sama)
    elif d1 == d2 or d1 == d3 or d2 == d3:
        print(">> DOUBLE DICE!!")
    
    print()

print("Selesai")