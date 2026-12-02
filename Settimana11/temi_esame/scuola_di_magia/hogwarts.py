import csv
import sys

# Due usi tipici del dizionario:

# 1) Mappa associativa: chiave -> valore (es. coordinate -> numero)
# {
#   (x,y) : 9
#   (x,y) : 8
#   ....
# }

# 2) Record di dati: una lista di dizionari, uno per riga (campo -> valore)
# [
#   {"nome" : "Harry", "cognome" : "Potter", ...},
#   {"nome" : "Hermione", "cognome" : "Granger", ...},
#   .....
# ]


# PUNTO 1
# Legge un CSV e restituisce una lista di record (dizionari).
# Le chiavi di ogni record sono i nomi delle colonne presi dall'intestazione.
# Se il file non si apre, open() solleva un'eccezione (gestita nel main).
def leggi_dati(path_file_csv):
    with open(path_file_csv, "r", newline="", encoding="utf-8") as f:
        # csv.DictReader usa la prima riga come intestazione e restituisce
        # ogni riga già come dizionario {colonna: valore} (valori = stringhe).
        lettore = csv.DictReader(f)
        risultati = []
        for record in lettore:
            risultati.append(record)
        return risultati
        # (equivalente in una riga: return list(csv.DictReader(f)))

    # --- Versione "artigianale" vista a lezione, senza modulo csv ---
    # (non gestisce campi con virgole tra virgolette, che DictReader invece gestisce)
    #
    # with open(path_file_csv, "r") as f:
    #     righe = f.readlines()                         # tutte le righe del file
    #     intestazione = righe[0]                       # prima riga = nomi delle colonne
    #     intestazione = intestazione.rstrip()          # tolgo lo "\n" finale
    #     campi_intestazione = intestazione.split(",")  # es. ["nome", "cognome", ...]
    #     risultati = []
    #     for riga in righe[1:]:                        # salto l'intestazione
    #         record = dict()
    #         riga = riga.rstrip()
    #         campi = riga.split(",")                   # valori della riga
    #         for i in range(len(campi_intestazione)):
    #             record[campi_intestazione[i]] = campi[i]  # colonna i -> valore i
    #
    #         # Equivalente "a mano" del ciclo qui sopra (funziona solo con 5 colonne):
    #         #record = {
    #         #    campi_intestazione[0] : campi[0],
    #         #    campi_intestazione[1] : campi[1],
    #         #    campi_intestazione[2] : campi[2],
    #         #    campi_intestazione[3] : campi[3],
    #         #    campi_intestazione[4] : campi[4]
    #         #}
    #
    #         # Versione con nomi delle colonne scritti a mano (legata a questo CSV):
    #         #record = {
    #         #    "nome" : campi[0],
    #         #    "cognome" : campi[1],
    #         #    "casata" : campi[2],
    #         #    "materia" : campi[3],
    #         #    "punti" : campi[4]
    #         #}
    #         risultati.append(record)
    #
    #     return risultati


# Raggruppa i punti per casata: { casata : [punti, punti, ...] }
def elabora_casate(dati):
    dati_casate = dict()
    for record in dati:
        casata = record["casata"]
        if casata in dati_casate.keys():            # casata già vista: aggiungo
            dati_casate[casata].append(record["punti"])
        else:                                       # prima volta: creo la lista
            dati_casate[casata] = [record["punti"]]

    return dati_casate


# Stessa logica, ma raggruppando per cognome (studente).
# Il codice è identico a elabora_casate: cambia solo la colonna -> si può generalizzare.
def elabora_studenti(dati):
    dati_casate = dict()
    for record in dati:
        casata = record["cognome"]
        if casata in dati_casate.keys():
            dati_casate[casata].append(record["punti"])
        else:
            dati_casate[casata] = [record["punti"]]

    return dati_casate


# Versione generale delle due precedenti: la colonna di raggruppamento è un parametro.
# Restituisce { valore_colonna : [punti, punti, ...] }
def elabora_dati(dati, colonna):
    dati_colonna = dict()
    for record in dati:
        chiave = record[colonna]                    # chiave di raggruppamento
        if chiave in dati_colonna.keys():
            dati_colonna[chiave].append(record["punti"])
        else:
            dati_colonna[chiave] = [record["punti"]]

    return dati_colonna


# Da { entità : [punti, ...] } a { entità : media dei punti }
def calcolo_media(dati):
    medie = dict()
    for entita in dati.keys():                      # itero sulle entità (casate, studenti, materie)
        valori_singoli = dati[entita]               # lista dei punteggi dell'entità
        somma = 0
        numero_valori = len(valori_singoli)
        for valore in valori_singoli:
            somma += float(valore)                  # dal CSV arrivano stringhe: converto
        media = somma / numero_valori

        medie[entita] = media                       # associo la media all'entità

    return medie


# PUNTO 2
# Stampa il dizionario ordinato per chiave (ordine alfabetico), media con 2 decimali.
def stampa_in_ordine(mappa):
    chiavi_ordinate = sorted(mappa)                 # sorted su un dict ordina le chiavi
    # print(chiavi_ordinate)                        # (debug visto a lezione)
    for chiave in chiavi_ordinate:
        print(f"- {chiave}: {mappa[chiave]:.2f}")   # :.2f = due cifre decimali


# PUNTI 3 e 4
# Restituisce la chiave con il valore massimo (ricerca del massimo "a mano").
def chiave_max(mappa):
    migliore = None
    for chiave in mappa:
        if migliore is None or mappa[chiave] > mappa[migliore]:
            migliore = chiave
    return migliore
    # alternativa compatta: return max(mappa, key=mappa.get)


# Come sopra, ma cerca il minimo.
def chiave_min(mappa):
    peggiore = None
    for chiave in mappa:
        if peggiore is None or mappa[chiave] < mappa[peggiore]:
            peggiore = chiave
    return peggiore
    # alternativa compatta: return min(mappa, key=mappa.get)


# --- Programma principale ---

# Punto 1: lettura con gestione dell'eccezione sull'apertura del file
try:
    dati = leggi_dati("risultati.csv")              # lista di record
except OSError as e:                                # include FileNotFoundError, PermissionError
    print("Errore nell'apertura del file:", e)
    sys.exit(1)

# Punto 2: media per casata, in ordine alfabetico
dati_casate = elabora_dati(dati, "casata")          # punti raggruppati per casata
medie_casate = calcolo_media(dati_casate)           # media per casata
print("Media dei punti per casata:")
stampa_in_ordine(medie_casate)

# Punto 3: studente con la media più alta.
# Il solo cognome non basta come chiave (es. due fratelli Weasley):
# aggiungo a ogni record una colonna "studente" = "nome cognome" e riuso elabora_dati.
for record in dati:
    record["studente"] = record["nome"] + " " + record["cognome"]

dati_studenti = elabora_dati(dati, "studente")      # punti raggruppati per studente
medie_studenti = calcolo_media(dati_studenti)       # media per studente
migliore = chiave_max(medie_studenti)
print(f"\nStudente con la media più alta: {migliore} ({medie_studenti[migliore]:.2f})")

# Punto 4: materia più facile (media max) e più difficile (media min)
dati_materie = elabora_dati(dati, "materia")
medie_materie = calcolo_media(dati_materie)
facile = chiave_max(medie_materie)
difficile = chiave_min(medie_materie)
print(f"\nMateria più facile: {facile} ({medie_materie[facile]:.2f})")
print(f"\nMateria più difficile: {difficile} ({medie_materie[difficile]:.2f})")