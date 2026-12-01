def page21(gameState: dict) -> int:
    res: int = -2
    if (
        gameState["allie"]
        and gameState["indice_parrain"]
        and gameState["indice_famille"]
        and gameState["relation_mafia"] >= 1
        and not gameState["a_menti_mafia"]
    ):
        print("Les dates de la lettre familiale correspondent à celles de la vieille photo d'Amina.")
        print("Vous comprenez qu'un lien existe avec le parrain, sans encore savoir lequel.")
        res = 46
    else:
        print("Il manque encore des preuves ou la confiance nécessaire pour convaincre le parrain.")
        res = 16

    return res
