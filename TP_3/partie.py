#%%
for i in range(10, -1, -1):
    print(i)
print("Démarrage de la station")
# %%
n = int(input("votre nombre entier"))
for i in range(10):
    print(n, "X", i + 1 ,"=", n * (i + 1))
# %%
n = int(input("votre nombre entier"))
somme = 0
for i in range(1, n + 1):
    somme += i
print(somme)
# %%
humidité = int(input("votre humidité en %"))
while not 100 >= humidité >= 0:
    print("valeur invalide")
    humidité = int(input("votre humidité en %"))
# %%
from random import *
nombre = randint(1, 50)
guess = int(input("votre guess : "))
essai = 0
while guess != nombre:
    if guess < nombre:
        print("plus haut")
    else:
        print("plus bas")
    essai += 1
    guess = int(input("votre guess : "))
print("bravo ! En", essai, "essais")
# %%
