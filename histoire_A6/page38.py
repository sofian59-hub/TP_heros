def page38(gameState: dict) -> int:
    res: int = -2
    if gameState["a_paye_mafia"]:
        print("Le collecteur habituel a disparu. Un autre homme affirme que le sac a été échangé.")
    else:
        print("Après votre acompte, le chef prétend ne plus se souvenir de l'accord.")
    if gameState["a_ete_volee"]:
        print("Votre passage dans la ruelle est connu; vous avez perdu l'effet de surprise.")
        gameState["danger"] = gameState["danger"] + 1
    print("1 - Exiger un reçu et vérifier les registres")
    print("2 - Accuser l'homme de vous tendre un piège")
    if gameState["indice_famille"]:
        print("3 - Montrer la lettre trouvée chez vous")
    choix: str = input("> ")

    if choix == "1":
        print("Le reçu mène à une adresse où quelqu'un pourra confirmer votre histoire.")
        gameState["relation_mafia"] = gameState["relation_mafia"] + 1
        res = 43
    elif choix == "2":
        print("L'homme se braque; vous devez trouver une preuve avant le prochain rendez-vous.")
        gameState["danger"] = gameState["danger"] + 1
        res = 45
    elif choix == "3" and gameState["indice_famille"]:
        print("L'homme reconnaît le sceau de la lettre, mais refuse d'expliquer son origine.")
        res = 21
    else:
        print("Choix invalide.")
        res = 38
    return res
