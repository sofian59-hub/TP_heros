def page19(gameState: dict) -> int:
    res: int = -2
    print("La mafia vous propose de récupérer un dossier compromettant.")
    print("1 - Accepter la mission")
    print("2 - Refuser")
    choix: str = input("> ")

    if choix == "1":
        print("Le chef vous donne jusqu'à l'aube pour récupérer un dossier compromettant.")
        gameState["a_accepte_mission"] = True
        res = 41
    elif choix == "2":
        print("Votre refus est mal pris.")
        gameState["danger"] = gameState["danger"] + 1
        res = 16
    else:
        print("Choix invalide.")
        res = 19

    return res
