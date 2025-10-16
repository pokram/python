# yl1
# Kirjuta programm, mis teisendab kasutaja poolt kroonides sisestatud summa eurodesse 
# ja väljastab ümardatud tulemuse. (round)
# küsime kasutajalt summa kroonides
# teisendame eurodesse
# väljastame tulemuse

# Esimene versioon

eek = input('EEK:')
eur = int(eek) / 15.6466
print('EUR:', round(eur, 2))

# Teine versioon

""" eek = float(input('Sisesta EEK: '))
eur = round(eek / 15.6466, 2)
print(f"{eur:.2f} €") """