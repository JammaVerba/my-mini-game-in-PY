import random


rinizio = "y"


while rinizio == "y":
    valore = 0
    tentativo = 0

    numero = random.randint(1, 100)
    print("il valore random è: ", numero)

    while valore != numero:
        richiesta = input("prova a indovinare: ")
        try:
            valore = int(richiesta)
        except ValueError:
            print("numero sconosciuto")
            continue
        
        tentativo += 1
        
        if valore > numero:
            print("il valore è troppo alto")
        elif valore < numero:
            print("il valore è troppo basso")
        else:
    
            print("hai indovinato")

        


    print("i numeri di tentativi sono ", tentativo)
    rinizio = input("vuoi riniziare la partita? y/n. ").lower().strip()

print("grazie per aver giocato")

