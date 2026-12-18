'''
Père Noël  Père Noël --> égalité
Père Noël  renne --> renne win
Père Noël  bonhomme de neige --> Père Noël, win
renne  renne --> égalité
renne  bonhomme de neige --> bonhomme de neige win
bonhomme de neige  bonhomme de neige --> égalité
'''
from random import *
from time import *

print("Le titre en faitheu.")

score_ordi = 0
score_joueur = 0

while score_joueur < 3 or score_ordi < 3:
    
    choix = int(input("choisissez entre : 1 = bonhomme de neige, 2 = renne et 3 = Père Noël "))
    while 3 < choix or choix < 1:
        print("valeur invalide")
        choix = int(input("choisissez entre : 1 = bonhomme de neige, 2 = renne et 3 = Père Noël "))
    
    ordi = randint(1, 3)
    choix1 = "bonhomme de neige" 
    choix2 = "renne" 
    choix3 = "Père Noël"

    if ordi == 1:
        ordi = choix1
    elif ordi == 2:
        ordi = choix2
    else:
        ordi = choix3

    if choix == 1:
        choix = choix1
        print("votre choix :", choix1)
    elif choix == 2:
        choix = choix2
        print("votre choix :", choix2)
    else:
        choix = choix3
        print("votre choix :", choix3)

    print("l'ordinateur a pris aléatoirement :", ordi)
    sleep(1)

    if choix == ordi:
        print("Après un long combat, c'est une égalité.")

    elif choix == choix1 and ordi == choix3:
        score_ordi += 1
        print("Par son sourire chaleureux le Père Noël fait fondre votre bonhomme de neige. L'ordinateur gagne.")
    
    elif choix == choix3 and ordi == choix1:
        score_joueur += 1
        print("Par son sourire chaleureux votre Père Noël fait fondre le bonhomme de neige. Vous gagnez.")
    
    elif choix == choix3 and ordi == choix2:
        score_ordi += 1
        print("Le renne vole les cadeaux de votre Père Noël. L'ordinateur gagne.")
    
    elif choix == choix2 and ordi == choix3:
        score_joueur += 1
        print("Votre renne vole les cadeaux du Père Noël. Vous gagnez.")
    
    elif choix == choix2 and ordi == choix1:
        score_ordi += 1
        print("Le bonhomme de neige assomme votre renne d'un coup de carotte. L'ordinateur gagne.")
    
    else:
        score_joueur += 1
        print("Votre bonhomme de neige assomme le renne d'un coup de carotte. Vous gagnez.")
    
    sleep(2)
    
    print("Votre score est de", score_joueur, "Et  le score de l'ordi est de", score_ordi)

    sleep(1)

    print("Plus que", (3 - score_joueur)," points avant de gagner, et", (3 - score_ordi), "points avant la défaite.")
    
    sleep(1)

if score_joueur == 3:
    print("Bravo, vous avez gagné !")
else:
    print("Dommage, vous avez perdu :( ")