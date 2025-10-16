# Kirjuta programm, mis leiab kahest kasutaja poolt sisestatud arvust miinimumi 
# (ära kasuta min funktsiooni). (muutuja - variable, tingimus - condition, 
# if-lause - if statement)

#  Esimene versioon
""" a = input('Sisesta esimene arv:')
b = input('Sisesta teine arv:')

if a < b:
    minimum = a
else:
    minimum = b

print('Väikseim arv on:', minimum) """


# Teine versioon
a = int(input('Sisesta esimene arv: '))
b = int(input('Sisesta teine arv: '))

if a == b:
    print('Arvud on võrdsed:', a)

elif a < b:
    print('Väiksem arv on esimene sisestatud arv:', a)

else:
    print('Väiksem arv on teine sisestatud arv:', b)
