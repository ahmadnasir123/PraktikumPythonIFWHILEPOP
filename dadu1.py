# Program dua dadu oleh NIM 7312511005 

import random
for x in range (1, 11): #simulasi 10 kali lemparan
    lempar_1 = random.randint(1, 6)
    lempar_2 = random.randint(1, 6)
    total = lempar_1 + lempar_2
    print(total)
    if total == 7:
        print("lemparam angka 7")
    if total == 11:
        print("Lemaparan angka 11")
    if lempar_1 == lempar_2:
        print("Lemaparan angka DOUBLE")