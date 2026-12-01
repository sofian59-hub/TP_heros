def page25(gameState: dict) -> int:
    res: int = -2
    if (
        gameState["allie"]
        and gameState["indice_parrain"]
        and gameState["indice_famille"]
        and gameState["relation_mafia"] >= 1
        and not gameState["a_menti_mafia"]
    ):
        print("Fin spéciale : le parrain reconnaît dans la lettre le nom de sa sœur.")
        print("Amina révèle enfin qu'elle est sa fille; il annule la dette et vous laisse partir.")
        res = 0
    else:
        print("Les indices ne suffisent pas à établir la vérité.")
        res = 46
    return res
