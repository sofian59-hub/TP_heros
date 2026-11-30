def page19(gameState: dict) -> int:
    res: int = -2
    print("La mafia vous propose de récupérer un dossier compromettant.")
    print("1 - Accepter la mission")
    print("2 - Refuser")
    choix: str = input("> ")

    if choix == "1":
        print("Vous rendez le dossier au chef. Votre dette est annulée.")
        gameState["relation_mafia"] = gameState["relation_mafia"] + 2
        res = 23
    elif choix == "2":
        print("Votre refus est mal pris.")
        gameState["danger"] = gameState["danger"] + 1
        res = 16
    else:
        print("Choix invalide.")
        res = 19

    return res
