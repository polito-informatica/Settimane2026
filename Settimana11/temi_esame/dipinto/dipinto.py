# Esempio di dizionario come MAPPA ASSOCIATIVA:
# la tela è { (riga, colonna) : valore_pixel }


# Crea una tela altezza x larghezza con tutti i pixel a 9 (sfondo).
def prepara_tela(altezza, larghezza):
    tela = dict()

    for i in range(altezza):                    # i = riga
        for j in range(larghezza):              # j = colonna
            tela[(i,j)] = 9                     # chiave = tupla di coordinate

    return tela, altezza, larghezza             # restituisco anche le dimensioni


# Stampa la tela riga per riga.
def visualizza_tela(tela, altezza, larghezza):
    for i in range(altezza):
        for j in range(larghezza):
            print(tela[(i,j)], end= " ")        # end=" ": resta sulla stessa riga
        print()                                 # a capo a fine riga
    print()                                     # riga vuota dopo la tela


# Legge input.txt: ogni riga è "file_immagine x y".
# Restituisce una LISTA di tuple (file_immagine, x, y), nell'ordine del file.
# La lista ammette ripetizioni: la stessa immagine può essere incollata più volte.
def leggi_istruzioni(path_file_input):
    istruzioni = []
    with open(path_file_input, "r", encoding="utf-8") as f:
        righe = f.readlines()
        for riga in righe:
            riga = riga.rstrip()
            riga = riga.split()                 # split() senza argomenti: divide sugli spazi
            path_immagine = riga[0]
            pixel_iniziale_x = int(riga[1])     # riga di partenza sulla tela
            pixel_iniziale_y = int(riga[2])     # colonna di partenza sulla tela
            istruzioni.append((path_immagine, pixel_iniziale_x, pixel_iniziale_y))
    print(istruzioni)                           # debug
    return istruzioni

# --- Versione vista in aula: dizionario { file_immagine : (x, y) } ---
# RISCHIO: le chiavi di un dizionario sono uniche. Se input.txt contiene
#     stella.txt 0 0
#     stella.txt 5 5
# la seconda riga SOVRASCRIVE la prima: resta solo (5, 5) e la stella
# viene incollata una volta sola, senza nessun errore segnalato.
#
# def leggi_istruzioni(path_file_input):
#     istruzioni = dict()
#     with open(path_file_input, "r", encoding="utf-8") as f:
#         righe = f.readlines()
#         for riga in righe:
#             riga = riga.rstrip()
#             riga = riga.split()
#             path_immagine = riga[0]
#             pixel_iniziale_x = int(riga[1])
#             pixel_iniziale_y = int(riga[2])
#             istruzioni[path_immagine]=(pixel_iniziale_x, pixel_iniziale_y)
#     print(istruzioni.values())
#     return istruzioni


# Incolla ogni immagine sulla tela a partire dalle sue coordinate.
# Le immagini vengono applicate nell'ordine del file: le ultime coprono le prime.
def dipingi(tela, istruzioni, altezza, larghezza):

    for path_immagine, x_inizio, y_inizio in istruzioni:   # spacchetto la tupla
        immagine = elabora_immagine(path_immagine)          # { (i,j) : carattere }
        for x_pixel, y_pixel in immagine.keys():            # spacchetto la tupla chiave
            # posizione sulla tela = inizio + spostamento dentro l'immagine;
            # scarto i pixel che uscirebbero dalla tela
            if (x_inizio + x_pixel) < altezza and (y_inizio + y_pixel) < larghezza:
                tela[(x_inizio + x_pixel, y_inizio + y_pixel)] = immagine[(x_pixel, y_pixel)]

    return tela

# --- Versione vista in aula (da abbinare al leggi_istruzioni con dizionario) ---
# def dipingi(tela, istruzioni, altezza, larghezza):
#     for istruzione in istruzioni.items():       # ogni item è (path_immagine, (x, y))
#         coordinate_inizio = istruzione[1]
#         x_inizio = coordinate_inizio[0]
#         y_inizio = coordinate_inizio[1]
#         immagine = elabora_immagine(istruzione[0])
#         for x_pixel, y_pixel in immagine.keys():
#             if (x_inizio + x_pixel) < altezza and (y_inizio + y_pixel) < larghezza:
#                 tela[(x_inizio + x_pixel, y_inizio + y_pixel)] = immagine[(x_pixel, y_pixel)]
#     return tela


# Legge un file immagine (griglia di caratteri) e la trasforma in
# { (riga, colonna) : carattere }. La "X" è trasparente: quei pixel non vengono
# salvati, così sulla tela resta ciò che c'era sotto.
def elabora_immagine(path_file_immagine):
    immagine = dict()
    with open(path_file_immagine, "r", encoding="utf-8") as f:
        pixel = f.readlines()
        for i in range(len(pixel)):             # i = riga dell'immagine
            riga = pixel[i].rstrip()
            for j in range(len(riga)):          # j = colonna dell'immagine
                if riga[j] != "X":              # salto i pixel trasparenti
                    immagine[(i,j)] = riga[j]
    print(immagine.keys())                      # debug
    return immagine


# --- Programma principale ---
tela, altezza, larghezza = prepara_tela(10, 10)  # tela 10x10 vuota
visualizza_tela(tela, altezza, larghezza)
istruzioni = leggi_istruzioni("input.txt")       # quali immagini e dove
tela = dipingi(tela, istruzioni, altezza, larghezza)
visualizza_tela(tela, altezza, larghezza)        # tela finale