def page21(gameState: dict) -> int:
    res: int = -2
    if (
        gameState["allie"]
        and gameState["indice_parrain"]
        and gameState["relation_mafia"] >= 1
    ):
        print("Vous apprenez que Amina est liée indirectement au parrain.")
        print("Votre dette devient un accord inattendu.")
        res = 25
    else:
        print("Vous ne possédez pas assez d'informations pour convaincre le parrain.")
        res = 16

    return res
