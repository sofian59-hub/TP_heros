def page18(gameState: dict) -> int:
    res: int = -2
    if gameState["allie"]:
        print("Amina accepte de venir témoigner auprès du parrain.")
        print("1 - Accepter son aide  2 - Refuser et repartir")
        choix: str = input("> ")
        if choix == "1":
            gameState["relation_mafia"] = gameState["relation_mafia"] + 1
            res = 21
        elif choix == "2":
            res = 16
        else:
            print("Choix invalide.")
            res = 18
    else:
        print("Vous n'avez encore rencontré aucune personne capable de vous aider.")
        print("Retournez au repaire pour prendre une autre décision.")
        res = 16

    return res
