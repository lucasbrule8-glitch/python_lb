'''nombre = int(input("votre nombre entier : "))
if nombre % 2 == 1 : 
    parité = "impair"
else :
    parité = "pair"

print("votre nombre est :", parité)'''

temperature1 = float(input("votre temerature en °C : "))
temperature2 = float(input("votre temerature en °C : "))
temperature3 = float(input("votre temerature en °C : "))
reference = 0
if temperature1 > reference : 
    reference = temperature1
if temperature2 > reference : 
    reference = temperature2
if temperature3 > reference : 
    reference = temperature3


print("votre température max est :", reference)