eleves = []

while True:
    print("1.Ajouter")
    print("2.Afficher")
    print("3.Moyenne")
    print("4.Quitter")

    choix = input("entrez votre choix : ")

    if choix== "1":
            prenom = input("entrez le nom : ")
            note = float(input("entrez la note sur 20: "))
            eleve = {"prenom": prenom , "note" : note }
            eleves.append(eleve)
    
    elif choix == "2":
        if len(eleves) == 0:
                print("Aucune élève")
        else:
                for d in eleves :
                    if d['note'] >= 10 :
                        print(f"{d['prenom']} - {d['note']} - Admis")
                    else:
                        print(f"{d['prenom']} - {d['note']} - Recalé")
                
                        

    
    elif choix == "3" :
        if len(eleves) == 0:
               print("Aucun élève pour calculer la moyenne")
        else:
            total = 0
            for d in eleves:
                total += d['note']
            moyenne = total / len(eleves)
              
            print(f"la moyenne est : {moyenne}")

    elif choix == "4" :
            print("Au revoir")
            break 
    
    else:
            print("choix invalide") 
        