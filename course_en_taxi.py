prix = float(input("prix au compteur: "))
heure = int(input("Heure(0-23): "))
if prix<0 or heure<0 or heure>23 :
    print("Erreur: donnees invalides")
elif heure >= 20 or heure<6 :
    prix = prix*1.5
    print(f"A payer : {prix:.2f} dh")
else :
    print(f"A payer : {prix:.2f} dh")    

