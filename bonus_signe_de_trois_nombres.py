
a = float(input("a : "))
b = float(input("b : "))
c = float(input("c : "))

if a == 0 or b == 0 or c == 0:
    print("nul")
else:
    compteur = 0

    if a < 0:
        compteur = compteur + 1

    if b < 0:
        compteur = compteur + 1

    if c < 0:
        compteur = compteur + 1

    if compteur == 0 or compteur == 2:
        print("positif")
    else:
        print("négatif")

