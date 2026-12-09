
mappa = [
    [1,1,1,1,1],
    [1,0,0,0,1],
    [1,0,1,0,1],
    [1,0,0,0,1],
    [1,1,1,1,1]
]    

giocatore_righe = 1
giocatore_colonne = 1

while True:
    nuova_riga = giocatore_righe
    nuova_colonna = giocatore_colonne
    for numero_righe, riga in enumerate(mappa):
        for colonna, valore in enumerate(riga):
            if numero_righe == giocatore_righe and colonna== giocatore_colonne:
                print(" P", end="")
            elif valore == 1:
                print(" #", end="")
            else:
                print(" .", end="" )
        print()
    mossa = input("muoviti: ")
    if mossa == "d":
        nuova_colonna +=1 
    elif mossa == "w":
        nuova_riga -= 1
    elif mossa == "a":
        nuova_colonna -= 1
    elif mossa == "s":
        nuova_riga += 1
    if mappa[nuova_riga][nuova_colonna] == 0:
        giocatore_righe = nuova_riga
        giocatore_colonne = nuova_colonna
    else:
        print("MURO")
    