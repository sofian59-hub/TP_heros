def page17(gameState: dict) -> int:
    res: int = -2
    print("Le chef écoute votre proposition, mais veut une garantie concrète.")
    if gameState["argent"] + gameState["argent_cache"] >= 500:
        print("1 - Verser 500 € comme premier paiement")
    print("2 - Proposer un service en échange d'un délai")
    print("3 - Mentir sur l'argent caché et gagner du temps")
    choix: str = input("> ")

    if choix == "1" and gameState["argent"] + gameState["argent_cache"] >= 500:
        if gameState["argent"] >= 500:
            gameState["argent"] = gameState["argent"] - 500
        else:
            gameState["argent_cache"] = gameState["argent_cache"] - 500 + gameState["argent"]
            gameState["argent"] = 0
        gameState["negociation_reussie"] = True
        gameState["relation_mafia"] = gameState["relation_mafia"] + 1
        print("Le chef accepte un délai provisoire après ce premier versement.")
        res = 38
    elif choix == "2":
        print("La mafia veut d'abord vérifier que vous êtes capable de tenir parole.")
        res = 19
    elif choix == "3":
        gameState["a_menti_mafia"] = True
        gameState["danger"] = gameState["danger"] + 1
        res = 45
    else:
        print("Choix invalide ou somme insuffisante.")
        res = 17

    return res
