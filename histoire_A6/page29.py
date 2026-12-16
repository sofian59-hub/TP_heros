def page29(gameState: dict) -> int:
    res: int = -2
    print(f"Il vous reste {gameState['argent']} € : assez pour tenter quelque chose, pas pour rembourser.")
    print("Votre portefeuille fait pitié.")
    print("1 - Cacher une partie de votre argent")
    if gameState["argent"] >= 250:
        print("2 - Payer un intermédiaire pour obtenir un contact")
        print("3 - Chercher un travail urgent")
        print("4 - Proposer un paiement partiel à la mafia")
    else:
        print("2 - Chercher un travail urgent")
        print("3 - Demander un délai à la mafia")
    choix: str = input("> ")

    if choix == "1":
        res = 35
    elif gameState["argent"] >= 250 and choix == "2":
        gameState["argent"] = gameState["argent"] - 250
        gameState["connait_contact"] = True
        res = 36
    elif gameState["argent"] >= 250 and choix == "3":
        res = 34
    elif gameState["argent"] >= 250 and choix == "4":
        res = 17
    elif gameState["argent"] < 250 and choix == "2":
        res = 34
    elif gameState["argent"] < 250 and choix == "3":
        res = 17
    else:
        print("Choix invalide.")
        res = 29
    return res
