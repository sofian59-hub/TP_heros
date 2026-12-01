def page32(gameState: dict) -> int:
    res: int = -2
    print("Dans un café de nuit, votre proche accepte de vous écouter.")
    if gameState["a_demande_aide"]:
        print("Vous lui expliquez la situation sans cacher la dette.")
        print("Il vous prête 700 €, mais vous demande de revenir le rembourser.")
        gameState["argent"] = gameState["argent"] + 700
        gameState["a_demande_aide"] = False
    else:
        print("Votre contact vous donne le nom d'une serveuse, Amina, qui connaît le quartier.")
    gameState["connait_contact"] = True
    print("Un détail l'inquiète : la mafia semble déjà savoir que vous avez quitté le casino.")
    res = 12
    return res
