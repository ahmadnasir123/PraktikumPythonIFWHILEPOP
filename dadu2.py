# Program dua dadu oleh NIM 7312511005 

import random
lempar_1 = random.randint(1, 6)
lempar_2 = random.randint(1, 6)
while not (lempar_1 == 6 and lempar_2 == 6):
    lempar_1 = random.randint(1,6)
    lempar_2 = random.randint(1,6)

    print ("Dadu no 1 = {0}, Dadu no 2 = {1}". format(lempar_1, lempar_2))

    # {0}-> akan diisi lempar_1, dan {1} akan diisi dengan lempar_2

print("Double SIX !!!")