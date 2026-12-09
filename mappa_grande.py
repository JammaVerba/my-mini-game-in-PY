mappa = [
    [1,1,1,1,1,1,1,1,3,1],
    [1,0,0,0,0,0,1,1,0,1],
    [1,0,1,0,1,0,0,0,0,1],
    [1,0,1,0,1,1,1,1,0,1],
    [1,0,1,0,0,1,2,0,0,1],
    [1,0,1,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1]
]

giocatore_righe = 1
giocatore_colonne = 1

have_key = False

def disegno_mappa(mappa, giocatore_righe, giocatore_colonne):
    for numero_righe, riga in enumerate(mappa):
        for colonna, valore in enumerate(riga):
            if numero_righe == giocatore_righe and colonna== giocatore_colonne:
                print(" P", end="")
            elif valore == 1:
                print(" #", end="")
            elif valore == 2:
                print(" K", end="")
            elif valore == 3:
                print(" E", end="")
            else:
                print(" .", end="" )
        print()

def calcolo_mossa(mappa, giocatore_righe, giocatore_colonne):
    nuova_riga = giocatore_righe
    nuova_colonna = giocatore_colonne
    
    mossa = input("muoviti: ").lower().strip()
    if mossa == "d":
        nuova_colonna +=1 
    elif mossa == "w":
        nuova_riga -= 1
    elif mossa == "a":
        nuova_colonna -= 1
    elif mossa == "s":
        nuova_riga += 1
    if mappa[nuova_riga][nuova_colonna] != 1:
        giocatore_righe = nuova_riga
        giocatore_colonne = nuova_colonna
    else:
        print("MURO")
    
    return giocatore_colonne, giocatore_righe

def uscita(mappa, giocatore_colonne, giocatore_righe, have_key):
    finito = False
    if mappa[giocatore_righe][giocatore_colonne] == 2:
        have_key = True
        print("hai trovato la chiave!!!")
        mappa[4][6] = 0
    if mappa[giocatore_righe][giocatore_colonne] == 3:
        if have_key == True:
            print("sei scappato!!")
            finito = True
        else: 
            print("ti serve la chiave")
    return have_key, finito
    
while True:
    

    disegno_mappa(mappa, giocatore_righe, giocatore_colonne)
    
    giocatore_colonne, giocatore_righe = calcolo_mossa(mappa, giocatore_righe,giocatore_colonne)
    
    have_key, finito = uscita(mappa, giocatore_colonne, giocatore_righe, have_key)
    
    if finito:
        break
                