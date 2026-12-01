def page20(gameState: dict) -> int:
    res: int = -2
    print("Vous cherchez une sortie discrète.")
    if gameState["allie"]:
        print("1 - Demander à Amina de vous aider à disparaître")
    print("2 - Traverser seul les quais")
    choix: str = input("> ")

    if choix == "1" and gameState["allie"]:
        print("Amina vous conduit jusqu'à une cachette, mais la route est surveillée.")
        res = 47
    elif choix == "2":
        print("Vous êtes repéré, mais les quais vous offrent encore une chance.")
        gameState["danger"] = gameState["danger"] + 2
        res = 47
    else:
        print("Vous n'avez aucune cachette sûre.")
        res = 16

    return res
