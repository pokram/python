# Kirjuta programm, mis küsib kasutajalt täisarvu n vahemikus 1-9. 
# Arvuta n + nn + nnn väärtus ja väljasta see. (Näiteks kui kasutaja sisestab 2, 
# siis on vaja väljastada tulemus 2 + 	22 + 222 = 246). Ära kasuta korrutamistehet. 
# Ülesanne on lahendatav ainult liitmise operaatorit kasuades.

# Esimene versioon
""" n = input("Sisesta täisarv vahemikus 1–9: ")

if n.isdigit() and 1 <= int(n) <= 9:

    answer = int(n) + int(n + n) + int(n + n + n)

    print('Vastus sisestatud arv', n , 'puhul on:', n, '+',n,n, '+',n,n,n, '=', answer)

else:
    print('Sisestada tohib vaid täisarvu vahemikus 1-9!') """

# Teine versioon

n = input('Sisesta täisarv vahemikus 1-9: ')
nn = n + n
nnn = n + n + n

total = int(n) + int(nnn) + int(nnn)

print(n, '+', nn, '+', nnn, '=', total)

res = n + ' + ' + nn + ' + ' + nnn + ' = ' + str(total)

print(res)
