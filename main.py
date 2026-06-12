produits = [
    {"Article": "PC_HP", "Stock": 5, "Prix": 120000},
    {"Article": "PC_Dell", "Stock": 5, "Prix": 90000},
    {"Article": "Souris", "Stock": 15, "Prix": 5000},
    {"Article": "Clavier", "Stock": 10, "Prix": 4000},
    {"Article": "USB", "Stock": 20, "Prix": 3000},
    {"Article": "Chargeur", "Stock": 7, "Prix": 6000},
]
 
#Recherche de produit 

print("======Bienvenue à TechNew+=====")
print(f"Voici nos Produits : {produits}")
recherche = input("Quel article vous interesse ?")
trouve =False
produit_trouve = None 

    
for produit in produits : 
                      if produit["Article"] == recherche:
                          produit_trouve = produit 
                          print(f"Produit trouvé :{produit_trouve}")
                          trouve = True
if trouve == False :
    print("Produit introuvable")

# Vente 
if trouve == True :
   try :
    quantite = int(input("Quelle quantité voulez vous ?"))

   except ValueError :
      print("Veuillez entrer un nombre entier naturel")
      quantite = 0


   if quantite <= produit_trouve["Stock"]:
    montant = produit_trouve["Prix"] * quantite 
    print(f"Le total du est : {montant}")
    
    produit_trouve["Stock"] = produit_trouve["Stock"] - quantite
    print(f"Après mise à jour des informations suite à la vente voici la présentation de ce produit dans le système :{produit_trouve}")


   if quantite > produit_trouve["Stock"] :
    print("Nous ne disposons pas d'une telle quantité")
    
    
   if quantite <= 0    :
    print("Veillez entrer une valeur positive")
    
  # Ajout d'un nouveau produit     
nouveau = input("Voulez vous enrégistrer un nouveau produit?usb")
if nouveau == "oui" : 
    try : 
         article = str(input("article :"  ))
         stock = int(input("Stock :"))
         prix = int(input("Prix :"))
    
         nouveau_produit = {
        "Article" : article,
        "Stock" : stock,
        "Prix" : prix
            }
         produits.append (nouveau_produit)
    except ValueError :
      print("Veillez entrez un e")         
if nouveau == "non" :
    print("OK")
 
    #Trie par prix des produits
print("Ici les produits sont triés par prix du plus petit au plus grand")
produits_tries = sorted(produits, key = lambda produit : produit["Prix"])                  
print(produits_tries)

print(f"Le nombre total de produits disponible à la boutique est : {len(produits)}")
