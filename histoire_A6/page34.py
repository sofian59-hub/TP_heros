def page34(gameState: dict) -> int:
    res: int = -2
    print("Un coursier vous propose une livraison payée au comptant avant l'aube.")
    print("Vous ne savez pas ce que contient le paquet.")
    print("1 - Accepter la course")
    print("2 - Refuser et rejoindre le quartier de la mafia")
    choix: str = input("> ")

    if choix == "1":
        res = 37
    elif choix == "2":
        res = 12
    else:
        print("Choix invalide.")
        res = 34
    return res
