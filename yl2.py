# Kirjuta programm, 
# mis küsib kasutajalt raadiuse ja arvutab ringi pindala ja ümbermõõdu. (math.pi)

""" eek = int(input('EEK'))
eur = round(eek / 15.6466)
print(eur)

eek = input('EEK:')
eur = int(eek) / 15.6466
print('EUR:', round(eur, 2))

eek = float(input('Sisesta EEK: '))
eur = round(eek / 15.6466, 2)
print(f"{eur:.2f} €") """

import math
radius = float(input('Sisesta ringi raadius: '))
area = radius * math.pi ** 2
circum = radius * 2 * math.pi

print('Ringi pindala:', area)
print('Ringi ümbermööt:', circum)