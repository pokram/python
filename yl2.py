# Kirjuta programm, 
# mis küsib kasutajalt raadiuse ja arvutab ringi pindala ja ümbermõõdu. (math.pi)

import math
radius = float(input('Sisesta ringi raadius: '))
area = radius * math.pi ** 2
circum = radius * 2 * math.pi

print('Ringi pindala:', area)
print('Ringi ümbermööt:', circum)