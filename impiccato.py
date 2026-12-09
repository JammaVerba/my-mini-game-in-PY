import random

rigioco = "y"

while rigioco == "y":
    
    vite = 0
    indovinate = []
    parole = ["ciao", "casa", "contabile", "espresso", "allucinazioni"]

    segreto = random.choice(parole)
    trattini = len(segreto)
    print("la parola da indovinare è: ", segreto)

    while trattini > 0 and vite < 3:
        print(" _" * len(segreto))
        utente = input("inserisci la lettera: ").lower().strip()

        try:
            int(utente)
            print("non accetta numeri")
            continue
        except ValueError:
            indovinate.append(utente)
    


        if utente in segreto:
            print("c'è")
        else:
            print("non c'è")
            vite += 1

        trattini = 0

        for lettera in segreto:
            if lettera in indovinate:
                print(lettera, end=" ")
            else:
                print("_", end=" ") 
                trattini += 1
        print()

        print("la lista finale: ", indovinate)


    if trattini == 0 and vite < 3:
        print("hai vinto")
    else:
        print("hai perso")

    rigioco = input("vuoi rigiocare y/n:  ").lower().strip()