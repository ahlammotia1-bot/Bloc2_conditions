premier_nombre = float(input("premier nombre: ")) 
deuxieme_nombre = float(input("deuxieme nombre:"))
if premier_nombre==0 or deuxieme_nombre==0 :
    print("produit nul")
elif premier_nombre<0 or deuxieme_nombre<0 :
    print("produit negative")   
else :
    print("produit positive")    
