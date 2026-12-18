
'''temperature = float(input("votre température en °C : "))
humidité = float(input("votre humidité en % : "))

if 19 < temperature < 24 and 40 < humidité < 60:
    print("La salle est confortable")
elif temperature >= 24 and humidité >= 60:
    print("La température est trop élevée et L'humidité est trop élevée")
elif 19 >= temperature and 40 >= humidité:
    print("La température est trop faible et L'humidité est trop faible")
elif 19 >= temperature and humidité >= 60:
    print("La température est trop faible and L'humidité est trop élevée")
elif temperature >= 24 and 40 >= humidité:
    print("La température est trop élevée et L'humidité est trop faible")
elif 19 >= temperature:
    print("La température est trop faible")
elif temperature >= 24:
    print("La température est trop élevée")    
elif 40 >= humidité:
    print("L'humidité est trop faible")
else humidité >= 60:
    print("L'humidité est trop élevée")'''

annee = int(input("votre année : "))
if (annee % 4 == 0 and annee % 100 > 0) or annee % 400 == 0:
    print("L'année est bissextile")
else :
    print("L'année n'est pas bissextile")
