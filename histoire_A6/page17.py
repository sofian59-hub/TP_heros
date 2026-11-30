def page17(gameState: dict) -> int:
    res: int = -2
    print("Le chef accepte peut-être une négociation.")
    print("1 - Proposer immédiatement une mission en échange du délai")
    print("2 - Menacer de quitter")
    choix: str = input("> ")

    if choix == "1":
        gameState["relation_mafia"] = gameState["relation_mafia"] - 1
        res = 19
    elif choix == "2":
        print("La menace fait monter la colère de la mafia.")
        gameState["danger"] = gameState["danger"] + 2
        res = 27
    else:
        print("Choix invalide.")
        res = 17

    return res
