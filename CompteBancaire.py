solde = 5000
nbr_depot =0
nbr_retrait=0
nbr_virement=0
choix = 0

while choix != 6:
    print("\n")
    print("===== Menu Bancaire =====")
    print("  1. consulte le solde  ")
    print("  2. Faire un depot         ")
    print("  3. Faire un retrait       ")
    print("  4. Faire un un virement     ")    
    print("  5. voir le nombre d'operations     ")
    print("  6. quitter       ")
    
    choix = int(input("\nChoisissez une option: "))


    match choix:   
        case 1:
            print("Solde actuel :", solde, "gds" )
        case 2:
            montant = float(input("Entrez le montant a deposer: "))
            if montant <=0 :
                print ("Montant invalide")
            else:
                solde +=montant
                nbr_depot +=1
                print("Depot effectue!")
                print("Nouveau solde :", solde, "gds")
                print("\n")
        case 3:
            montant = float(input("Entrez le montant a retirer: "))
            if montant <=0:
                print("Montant invalide")
            elif montant > solde:
                print("Solde insuffisant")
            elif montant > 20000:
                print("Limite de retrait depasser")
            else:
                solde -= montant
                nbr_retrait +=1
                print("Retrait effectue!")
                print("Nouveau solde :", solde, "gds")
                print("\n")
        case 4:
            montant = float(input("Entrez le montant du virement: "))
            frais= montant*0.02
            if montant + frais > solde:
                print("Virement impossible")
            else:
                solde -= (montant+frais)
                nbr_virement+=1
                print("frais:", frais,"gds")
                print("Nouveau solde :", solde, "gds")
                print("\n")
        case 5:
            # nbr_depot +=1
            # nbr_retrait +=1
            # nbr_virement+=1
            print("Nombre depot reussi :", nbr_depot)
            print("Nombre retrait reussi :", nbr_retrait)
            print("Nombre virement reussi :", nbr_virement)
            print("\n")
        case 6:
            print("Voici le solde final :", solde, "gds")
            print("Merci d'avoir utiliser le prrogramme!!")
        case _:
                print("choix invalide.")
                print("\n")
                
        
            
            
            
            
            