import pygame
pygame.init()

schermo = pygame.display.set_mode((500, 400))
font = pygame.font.Font(None, 30)
in_game = True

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

finito = False
contatore_giri = 0
have_key = False
casella = 50
x = 50
y = 50
lato = 30
velocita = 3
tempo = pygame.time.Clock()

def disegno_mappa(mappa, schermo):
    for numero_righe, riga in enumerate(mappa):
            for colonna, valore in enumerate(riga):                
                if valore == 1:
                    pygame.draw.rect(schermo,(128, 0, 128),(colonna * casella,numero_righe * casella, casella,casella)) # muri, posizione e colore 
                elif valore == 2:
                    pygame.draw.rect(schermo,(100, 50, 80),(colonna * casella,numero_righe * casella, 30, 30)) # oggetto chiave, posizione e colore 
                elif valore == 3:
                    pygame.draw.rect(schermo,(50, 100, 90),(colonna * casella,numero_righe * casella, casella, casella)) # uscita, posizione e colore 
                else:
                    pygame.draw.rect(schermo,(25, 25, 112),(colonna * casella,numero_righe * casella, casella, casella)) # corridoio, posizione e colore 
            print()
            

def uscita(mappa, colonna, riga, have_key): # funzione per l'uscita e fine gioco 
    finito = False
    if mappa[riga][colonna] == 2: # se sono in "2" quindi dove c'è la chiave, allora la ottengo 
        have_key = True
        print("hai trovato la chiave!!!")
        mappa[4][6] = 0  
    if mappa[riga][colonna] == 3: # se sono in "3", quindi dove c'è l'uscita, allora la chiave si attiva e il gioco finisce
        if have_key == True:
            print("sei scappato!!")
            finito = True
        else: 
            print("ti serve la chiave")
    return have_key, finito

while in_game:
    tasti = pygame.key.get_pressed() # blocco che mi legge tutta la tastiera 
    for event in pygame.event.get(): # condizione che legge se sto premendo un tasto o meno
        if event.type == pygame.QUIT:
            in_game = False
    if tasti[pygame.K_w]: # definire il tasto che va su "W"
        nuova_y = y - velocita # definisco quanto va su velocemente 
        riga = nuova_y // casella # trasforma la posizione dove vado in pixel
        colonna_alta = x // casella # trasformo il pixel nella posizione del personaggio in basso
        colonna_basso = (x + lato - 1) // casella # trasformo il pixel nella posizione del personaggio in basso
        if mappa[riga][colonna_alta] != 1 and mappa[riga][colonna_basso] != 1: # condizione che permette di non incastrarsi nei muri
            y = nuova_y
    if tasti[pygame.K_s]:
        nuova_y = y + velocita 
        riga = (nuova_y + lato -1) // casella
        colonna_alta = x // casella 
        colonna_basso = (x + lato - 1) // casella
        if mappa[riga][colonna_alta] != 1 and mappa[riga][colonna_basso] != 1:
            y = nuova_y
    if tasti[pygame.K_a]:
        nuova_x = x - velocita 
        colonna = nuova_x // casella 
        riga_alto = y // casella 
        riga_basso = (y + lato - 1) // casella
        if mappa[riga_alto][colonna] != 1 and mappa[riga_basso][colonna] != 1:
            x = nuova_x
    if tasti[pygame.K_d]:
        nuova_x = x + velocita    
        colonna = (nuova_x + lato -1) // casella 
        riga_alto = y // casella
        riga_basso = (y + lato - 1) // casella 
        if mappa[riga_alto][colonna] != 1 and mappa[riga_basso][colonna] != 1:
            x = nuova_x
    schermo.fill((25, 25, 112)) # colore della pagina (blu)
    disegno_mappa(mappa, schermo) 
    pygame.draw.rect(schermo,(255, 0, 0),(x,y,30,30))
    colonna = x // casella
    riga = y // casella
    have_key, finito = uscita(mappa, colonna, riga, have_key)
    if finito == True:
            testo = font.render("sei scappato!!!, vuoi rigiocare? y/n", True, (255,255,255))
            schermo.blit(testo, (10,10))
            if tasti[pygame.K_y]:
                contatore_giri = 0
                have_key = False
                casella = 50
                x = 50
                y = 50
                mappa[4][6] = 2
            elif tasti[pygame.K_n]:
                in_game = False
    elif have_key == True:
        contatore_giri += 1
        if contatore_giri < 120:   
            testo = font.render("hai trovato la chiave!!", True, (255,255,255))
        else:
            testo = font.render("trova l'uscita!!", True, (255,255,255))
        schermo.blit(testo, (10,10))
    else:
        testo = font.render("trova la chiave!!", True, (255,255,255))
        schermo.blit(testo, (10,10))
    
    print(colonna, riga)
    tempo.tick(60)
    pygame.display.flip()

pygame.quit()


    
