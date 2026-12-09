def scegli_parola():
    parole = ["ciao", "casa", "contabile", "espresso", "allucinazioni"]
    segreto = random.choice(parole)
    return segreto

def mostra_parola(indovinate, segreto):
    trattini = 0
    
    for lettera in segreto:
        if lettera in indovinate:
            print(lettera, end=" ")
        else:
            print("_", end=" ") 
            trattini += 1
    print()
    return trattini    

def chiedi_lettera(segreto):
    while True:
        print(" _" * len(segreto))
        utente = input("inserisci la lettera: ").lower().strip()

        try:
            int(utente)
            print("non accetta numeri")
            continue
        except ValueError:
                   
            return utente

import random

rigioco = "y"

while rigioco == "y":
    
    vite = 0
    indovinate = []

    segreto = scegli_parola()
    trattini = len(segreto)
    print("la parola da indovinare è: ", segreto)

    while trattini > 0 and vite < 3:

        utente = chiedi_lettera(segreto)
        indovinate.append(utente)

        if utente in segreto:
            print("c'è")
        else:
            print("non c'è")
            vite += 1

        trattini = mostra_parola(indovinate,segreto)

        print("la lista finale: ", indovinate)


    if trattini == 0 and vite < 3:
        print("hai vinto")
    else:
        print("hai perso")

    rigioco = input("vuoi rigiocare y/n:  ").lower().strip()