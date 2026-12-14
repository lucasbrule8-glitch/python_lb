'''c = float(input("la température est de  ?   °C "))
F = c * 9 / 5 + 32
print("La température est de", F,"degrés Fahreneit" )
c = 0
for i in range (3):
    c = c + float(input("la température est de   ?   °C "))
moyenne = c / 3
print("La température est en moyenne de",moyenne,"degrés Fahreneit" )'''



temps = float(input("la durée est de   ?   secondes. "))
heure = int(temps // 3600)
minutes = int((temps % 3600) // 60)
secondes = int((temps % 3600) % 60)
print("La durée est de",heure,"heures",minutes,"minutes",secondes,"secondes." )