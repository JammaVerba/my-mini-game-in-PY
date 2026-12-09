import random 

rigioco = "y"

while rigioco == "y":
    computer = 0
    utente = 0
    contatore_utente = 0
    contatore_computer = 0


    while contatore_utente < 2 and contatore_computer < 2:
        computer = random.choice(["carta", "forbice", "sasso"])
        print("cosa ha scelto il computer è ", computer)
        utente = input("inserisci la mossa: ").lower().strip()

        if utente != "carta" and utente != "forbice" and utente != "sasso":
            print("valore non rivelato")
            continue

        if utente == computer:
            print("pareggio")
        elif utente == "sasso" and computer == "forbice":
            print("hai vinto")
            contatore_utente += 1
        elif utente == "forbice" and computer == "carta":
            print("hai vinto")   
            contatore_utente += 1
        elif utente == "carta" and computer == "sasso":
            print("hai vinto")
            contatore_utente += 1
        else:
            print("hai perso")
            contatore_computer += 1
    if contatore_utente > contatore_computer:
        print("sei il vincitore")
    elif contatore_utente == contatore_computer:
        print("avete pareggiato")
    else:
        print("sei il perdente")

    print("punteggio dell'utente: ", contatore_utente)
    print("punteggio del computer: ", contatore_computer)
    rigioco = input("vuoi rigiocare y/n: ").lower().strip()

