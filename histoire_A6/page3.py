def page3(gameState: dict) -> int:
    res: int = -2   # par défaut : cas non prévu
    if gameState["heure_restante"] <= 0:
        print("Le casino est fermé, vous devez partir.")
        gameState["exit_reason"] = "Le casino ferme."
        res = 10
    elif gameState["argent"] <= 0:
        print("Vous n'avez plus d'argent. Vous devez quitter le casino.")
        gameState["exit_reason"] = "Plus d'argent."
        res = 10
    elif gameState["argent"] >= 3000:
        print("Vous avez assez d'argent. Voulez-vous quitter maintenant ?")
        print("1 - Quitter le casino  2 - Continuer à jouer")
        choix: str = input("> ")
        if choix == "1":
            gameState["exit_reason"] = "Argent sécurisé."
            res = 12
        elif choix == "2":
            res = 2
        else:
            print("Choix invalide.")
            res = 3
    elif gameState["argent"] == 1000:
        print("Vous avez 1000 euros. Êtes-vous sûr de vouloir partir ?")
        print("1 - Entrer  2 - Partir")
        choix: str = input("> ")
        
        if choix == "1":
            print(f"Vous retournez dans le casino avec {gameState['argent']} euros.")
            res = 2
        elif choix == "2":
            gameState["exit_reason"] = "Parti volontairement."
            res = 12
        else:
            print("Choix invalide.")
            res = 3                  # on reste sur cette page
    elif gameState["argent"] > 1000:
        print("Vous avez gagné de l'argent. Êtes-vous sûr de vouloir partir ?")
        print("1 - Entrer  2 - Partir")
        choix: str = input("> ")
        
        if choix == "1":
            print(f"Vous entrez dans le casino, vous avez {gameState['argent']} euros.")
            res = 2
        elif choix == "2":
            gameState["exit_reason"] = "Parti volontairement."
            res = 12
        else:
            print("Choix invalide.")
            res = 3                  # on reste sur cette page
    else:
        print("Vous avez perdu de l'argent. Êtes-vous sûr de vouloir partir ?")
        print("1 - Entrer  2 - Partir")
        choix: str = input("> ")    
        if choix == "1":
            print(f"Vous entrez dans le casino, vous avez {gameState['argent']} euros.")
            res = 2
        elif choix == "2":
            gameState["exit_reason"] = "Parti volontairement."
            res = 12
        else:
            print("Choix invalide.")
            res = 3                  # on reste sur cette page

    return res