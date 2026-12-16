def page28(gameState: dict) -> int:
    res: int = -2
    print("Vous n'avez plus un euro. La dette et l'heure limite n'ont pas disparu.")
    print("Vous vérifiez une dernière fois vos poches. Elles sont trouées.")
    print("1 - Appeler un proche sans lui mentir")
    print("2 - Rentrer chercher un objet de valeur")
    print("3 - Accepter une course urgente et douteuse")
    print("4 - Aller demander un délai à la mafia")
    choix: str = input("> ")

    if choix == "1":
        gameState["a_demande_aide"] = True
        res = 32
    elif choix == "2":
        res = 33
    elif choix == "3":
        res = 34
    elif choix == "4":
        res = 17
    else:
        print("Choix invalide.")
        res = 28
    return res
