'''temperature = float(input("votre temerature en °C : "))
if temperature < 0:
    print("gel")
elif temperature <= 25:
    print("normal")
elif temperature <= 35:
    print("chaud")
else:
    print("canicule")'''


batterie = float(input("votre batterie en % : "))
if 100 >= batterie >= 80:
    print("pleine")
elif 100 >= batterie >= 30:
    print("moyenne")
elif 100 >= batterie >= 10:
    print("faible")
elif 100 >= batterie >= 0:
    print("critique")    
else:
    print("Valeur invalide")