import random

#esercizio 1
def saluta():
    print("ciao")

saluta()
saluta()
saluta()

#esercizio 2
def dammi_numero():

    return 7

print(dammi_numero())

#esercizio 3
def scegli_parola():
    parole =["casa", "ciao", "frase"]
    segreto = random.choice(parole)
    return segreto

segreto = scegli_parola()
print("la parola è: ", segreto)

#esercizio 4

def raddoppio(numero):
    risultato = numero * 2
    return risultato

numero = input("inserisci il numero: ")

try:
    risultato = int(numero)
except ValueError:
    print("numero non valido")
    
numero = raddoppio(risultato)
print("il risultato è: ", numero)

#esercizio 5

def chiedi_password():
    while True:
        utente = input("inserisci la parola: ")
        if utente == "pizza":
            return utente
        else:
            print("parola sbagliata")  

utente = chiedi_password()
print("la parola inserita è: ", utente)

