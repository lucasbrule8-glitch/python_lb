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
essai = 1
while guess != nombre:
    if guess < nombre:
        print("plus haut")
    else:
        print("plus bas")
    essai += 1
    guess = int(input("votre guess : "))
print("bravo ! En", essai, "essais")
# %%
temperature = float(input("votre temperature en °C"))
max = temperature
min = temperature
moyenne = temperature
for i in range(4):
    temperature = float(input("votre temperature en °C"))
    if temperature < min:
        min = temperature
    if temperature > max:
        max = temperature
    moyenne += temperature
print("la moyenne est de", moyenne / 5 , "°C", "votre temperature min est de", min ,"°C", "votre temperature max est de", max, "°C")


# %%
entier = int(input("votre entier est"))
for i in range(entier):
    if entier % (entier - i) == 0:
        print((entier - i), "est un diviseur.")
# %%
