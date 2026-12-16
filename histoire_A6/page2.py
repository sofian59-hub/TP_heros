def page2(gameState: dict) -> int:
    res: int = -2

    if gameState["heure_restante"] <= 0:
        print("Même le croupier bâille : techniquement, il est trop tard.")
        gameState["exit_reason"] = "Le casino ferme."
        res = 10
    elif gameState["argent"] <= 0:
        print("Vous n’avez plus d'argent. Vous êtes obligé de quitter le casino.")
        gameState["exit_reason"] = "Plus d'argent."
        res = 10
    elif gameState["argent"] >= 3000:
        print("Vous avez atteint ou dépassé les 3000 €.")
        print("1 - Quitter immédiatement  2 - Continuer à jouer")
        choix_casino: str = input("> ")
        if choix_casino == "1":
            gameState["exit_reason"] = "Argent sécurisé."
            res = 10
        elif choix_casino == "2":
            print("Vous prenez le risque de continuer.")
            res = -2
        else:
            print("Choix invalide.")
            res = 2

    if res == -2:
        print("Bienvenue au casino sosso !")
        print("Vous vous dirigez vers la salle principale, à quoi voulez vous jouer ?")
        print("1 - Blackjack  2 - Machine à sous  3 - Roulette  4 - Partir ")
        choix: str = input("> ")

        if choix == "1":
            print("Connaissez vous les règles du Blackjack ?")
            print("1 - Oui  2 - Non ")
            choix = input("> ")
            if choix == "1":
                print("Vous vous dirigez vers la table de Blackjack.")
                res = 4
            elif choix == "2":
                print("Nous allons vous expliquer les règles.")
                res = 5
            else:
                print("Choix invalide.")
                res = 2
        elif choix == "4":
            res = 3
        elif choix == "2":
            print("Connaissez vous les règles de la machine à sous ?")
            print("1 - Oui  2 - Non ")
            choix = input("> ")
            if choix == "1":
                print("Vous vous dirigez vers la machine à sous.")
                res = 6
            elif choix == "2":
                print("Nous allons vous expliquer les règles.")
                res = 8
            else:
                print("Choix invalide.")
                res = 2
        elif choix == "3":
            print("Connaissez vous les règles de la roulette ?")
            print("1 - Oui  2 - Non ")
            choix = input("> ")
            if choix == "1":
                print("Vous vous dirigez vers la table de roulette.")
                res = 7
            elif choix == "2":
                print("Nous allons vous expliquer les règles.")
                res = 9
            else:
                print("Choix invalide.")
                res = 2
        else:
            print("Choix invalide.")
            res = 2
    return res
