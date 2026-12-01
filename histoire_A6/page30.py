def page30(gameState: dict) -> int:
    res: int = -2
    print("Vous pouvez rembourser la dette, mais la rue est dangereuse et la mafia se méfie.")
    print("1 - Vous rendre au rendez-vous sans détour")
    print("2 - Mettre une partie de l'argent à l'abri")
    if gameState["argent"] >= 3500:
        print("3 - Acheter une information à un prêteur")
    print("4 - Appeler un proche avant d'agir")
    choix: str = input("> ")

    if choix == "1":
        res = 16
    elif choix == "2":
        res = 35
    elif choix == "3" and gameState["argent"] >= 3500:
        res = 39
    elif choix == "4":
        gameState["a_demande_aide"] = True
        res = 32
    else:
        print("Choix invalide.")
        res = 30
    return res
