def page41(gameState: dict) -> int:
    res: int = -2
    print("Le dossier se trouve dans une réserve attenante au club où la mafia tient ses comptes.")
    if gameState["allie"]:
        print("1 - Suivre l'itinéraire discret qu'Amina connaît")
    print("2 - Entrer seul par la porte de service")
    choix: str = input("> ")

    if choix == "1" and gameState["allie"]:
        print("Amina vous guide jusqu'à la réserve sans alerter les gardes.")
        res = 45
    elif choix == "2":
        print("Vous entrez par la porte de service, mais un garde vous aperçoit.")
        gameState["danger"] = gameState["danger"] + 1
        res = 45
    else:
        print("Choix invalide.")
        res = 41
    return res
