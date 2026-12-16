def page32(gameState: dict) -> int:
    res: int = -2
    print("Dans un café de nuit, votre proche accepte de vous écouter.")
    if gameState["a_demande_aide"]:
        print("Vous lui expliquez la situation sans cacher la dette.")
        print("Il peut vous prêter 700 €, mais la mafia risque de retrouver sa trace.")
        print("1 - Accepter le prêt et exposer votre proche")
        print("2 - Refuser et tenter une course urgente et douteuse")
        choix: str = input("> ")
        if choix == "1":
            print("Il vous prête 700 € et vous demande de revenir le rembourser.")
            gameState["argent"] = gameState["argent"] + 700
            gameState["danger"] = gameState["danger"] + 1
            gameState["a_demande_aide"] = False
            res = 12
        elif choix == "2":
            print("Vous refusez l'argent et partez chercher une course.")
            gameState["a_demande_aide"] = False
            res = 34
        else:
            print("Choix invalide.")
            return 32
    else:
        print("Votre contact vous donne le nom d'une serveuse, Amina, qui connaît le quartier.")
    gameState["connait_contact"] = True
    print("Un détail l'inquiète : la mafia semble déjà savoir que vous avez quitté le casino.")
    if not gameState["a_demande_aide"] and res == -2:
        res = 12
    return res
