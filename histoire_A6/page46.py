def page46(gameState: dict) -> int:
    res: int = -2
    print("À l'approche de l'aube, le parrain exige une dernière décision.")
    print("Quelqu'un dit « longue nuit ». Personne ne rit, un blanc s'installe.")
    if (
        gameState["allie"]
        and gameState["indice_parrain"]
        and gameState["indice_famille"]
        and gameState["relation_mafia"] >= 1
        and not gameState["a_menti_mafia"]
    ):
        print("1 - Lui présenter ensemble la lettre familiale et la photo")
    if gameState["a_paye_mafia"]:
        print("2 - Réclamer la confirmation du remboursement")
    if gameState["negociation_reussie"] and not gameState["a_menti_mafia"]:
        print("3 - Faire appliquer l'accord provisoire")
    if gameState["mission_accomplie"]:
        print("4 - Remettre le dossier et réclamer l'annulation de la dette")
    if gameState["fuite_reussie"]:
        print("5 - Disparaître avant que les hommes du parrain arrivent")
    if gameState["a_menti_mafia"] and gameState["danger"] >= 2:
        print("6 - Tenter de quitter les lieux avant que votre mensonge soit découvert")
    print("7 - Retourner au repaire et chercher une autre issue")
    choix: str = input("> ")

    if (
        choix == "1"
        and gameState["allie"]
        and gameState["indice_parrain"]
        and gameState["indice_famille"]
        and gameState["relation_mafia"] >= 1
        and not gameState["a_menti_mafia"]
    ):
        res = 25
    elif choix == "2" and gameState["a_paye_mafia"]:
        res = 22
    elif choix == "3" and gameState["negociation_reussie"] and not gameState["a_menti_mafia"]:
        res = 40
    elif choix == "4" and gameState["mission_accomplie"]:
        res = 23
    elif choix == "5" and gameState["fuite_reussie"]:
        res = 24
    elif choix == "6" and gameState["a_menti_mafia"] and gameState["danger"] >= 2:
        if gameState["danger"] >= 4:
            res = 27
        else:
            res = 26
    elif choix == "7":
        res = 16
    else:
        print("Cette issue n'est pas disponible avec les éléments que vous possédez.")
        res = 46
    return res
