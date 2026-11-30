def page20(gameState: dict) -> int:
    res: int = -2
    print("Vous cherchez une sortie discrète.")
    print("1 - Utiliser l'adresse d'Amina")
    print("2 - Traverser seul les quais")
    choix: str = input("> ")

    if choix == "1" and gameState["allie"]:
        print("Amina vous fait quitter la ville sans être vu.")
        res = 24
    elif choix == "2":
        print("Vous êtes rapidement repéré.")
        gameState["danger"] = gameState["danger"] + 2
        res = 27
    else:
        print("Vous n'avez aucune cachette sûre.")
        res = 16

    return res
