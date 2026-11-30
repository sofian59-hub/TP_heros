def page12(gameState: dict) -> int:
    res: int = -2
    print("Vous sortez du casino dans une rue encore éclairée.")
    print(f"Deux individus suspects commencent à vous suivre. Vous avez {gameState['argent']} €. ")
    print("1 - Rejoindre une rue très fréquentée")
    print("2 - Prendre une ruelle")
    print("3 - Entrer dans un commerce encore ouvert")
    print("4 - Appeler une personne rencontrée auparavant")
    choix: str = input("> ")

    if choix == "1":
        res = 13
    elif choix == "2":
        res = 14
    elif choix == "3":
        res = 15
    elif choix == "4":
        if gameState["allie"]:
            print("Votre contact répond et vous indique une adresse sûre.")
            res = 19
        else:
            print("Vous ne connaissez personne qui puisse venir vous aider.")
            res = 12
    else:
        print("Choix invalide.")
        res = 12

    return res
