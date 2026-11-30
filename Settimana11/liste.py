numeri = [ 5, 6, -10, 12 ]

# costruisco una lista in cui ci sono i numeri positivi incrementati di 1

numeri1 = []
for n in numeri:
    if n>=0:
        numeri1.append( n+1 )

print(numeri1)

numeri1 = [ n+1 for n in numeri if n>=0 ]

print(numeri1)


quadrati = [ x**2  for x in range(1,11) ]

print(quadrati)

quadrati_t = tuple( x**2  for x in range(1,11) )
print(quadrati_t)

quadrati_s = { x**2  for x in range(1,11) }
print(quadrati_s)


settimana = [ 'Lunedì', 'Martedì', 'Mercoledì', 'Giovedì', 
             'Venerdì', 'Sabato', 'Domenica']

lungh_giorni = [ len(giorno) for giorno in settimana ]

print(settimana)
print(lungh_giorni)

# dizionario chiave -> valore
# chiave: stringa = nome del giorno della settimana
# valore: int = lunghezza di tale stringa
diz_lunghezze = {}
for giorno in settimana:
    diz_lunghezze[giorno] = len(giorno)

diz_lunghezze = { giorno:len(giorno) for giorno in settimana }

print(diz_lunghezze)

# QUIZ
diz_lunghezze_q = {}
for giorno in settimana:
    diz_lunghezze_q[len(giorno)] = giorno
print(diz_lunghezze_q)
# dizionario lunghezza -> nome
# chiave : int = lunghezza
# valore : str = nome

# dizionario lunghezza -> tutti i nomi
# chiave : int = lunghezza
# valore : list(str) = lista delle stringhe, ciascuna è un nome
diz_lista = {}
for giorno in settimana:
    lun = len(giorno)
    if lun in diz_lista:
        # diz_lista[lun] = diz_lista[lun] + [ giorno ]
        diz_lista[lun].append(giorno)
    else:
        diz_lista[lun] = [ giorno ]

print(diz_lista)

# diz_lista.get(lun, [])
# diz_lista[lun]

diz_lista = {}
for giorno in settimana:
    lun = len(giorno)
    diz_lista[lun] = diz_lista.get(lun, []) + [ giorno ]

print(diz_lista)