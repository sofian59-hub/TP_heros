def page47(gameState: dict) -> int:
    res: int = -2
    print("Au bord des quais, les véhicules de la mafia fouillent les rues.")
    if gameState["allie"]:
        print("1 - Faire confiance à Amina et suivre son passage souterrain")
    if "Fausse identité" in gameState["inventaire"]:
        print("2 - Utiliser la fausse identité achetée plus tôt")
    print("3 - Attendre que la surveillance se déplace")
    choix: str = input("> ")

    if choix == "1" and gameState["allie"]:
        gameState["fuite_reussie"] = True
        gameState["danger"] = max(0, gameState["danger"] - 1)
        print("Amina vous fait sortir du quartier; vous devrez encore décider quoi faire de votre dette.")
        res = 46
    elif choix == "2" and "Fausse identité" in gameState["inventaire"]:
        gameState["fuite_reussie"] = True
        print("Le faux nom détourne les recherches pour quelques heures.")
        res = 46
    elif choix == "3":
        gameState["danger"] = gameState["danger"] + 1
        print("La surveillance s'éloigne, mais votre marge de manœuvre diminue.")
        res = 46
    else:
        print("Choix invalide.")
        res = 47
    return res
