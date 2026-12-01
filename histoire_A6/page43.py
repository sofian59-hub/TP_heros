def page43(gameState: dict) -> int:
    res: int = -2
    print("À l'adresse du reçu, une ancienne comptable confirme que votre dette a été manipulée.")
    print("Elle ne peut pas effacer la dette, mais accepte de témoigner si Amina l'accompagne.")
    if gameState["allie"]:
        print("1 - Demander à Amina de confirmer son témoignage")
    print("2 - Garder le document et retourner seul au repaire")
    if "Reçu de livraison" in gameState["inventaire"]:
        print("3 - Montrer le reçu de livraison pour confirmer votre bonne foi")
    choix: str = input("> ")

    if choix == "1" and gameState["allie"]:
        gameState["relation_mafia"] = gameState["relation_mafia"] + 1
        gameState["indice_parrain"] = True
        if "Témoignage de la comptable" not in gameState["inventaire"]:
            gameState["inventaire"].append("Témoignage de la comptable")
        res = 21
    elif choix == "2":
        if "Registre de la dette" not in gameState["inventaire"]:
            gameState["inventaire"].append("Registre de la dette")
        res = 46
    elif choix == "3" and "Reçu de livraison" in gameState["inventaire"]:
        gameState["indice_parrain"] = True
        gameState["relation_mafia"] = gameState["relation_mafia"] + 1
        res = 46
    else:
        print("Choix invalide.")
        res = 43
    return res
