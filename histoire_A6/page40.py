def page40(gameState: dict) -> int:
    res: int = -2
    if gameState["negociation_reussie"] and not gameState["a_menti_mafia"]:
        print("Fin négociation : le premier versement et votre parole obtiennent un accord durable.")
        print("La mafia annule le reste de la dette en échange d'un échéancier que vous pourrez tenir.")
        res = 0
    else:
        print("L'accord n'est pas assez solide pour vous protéger.")
        res = 16
    return res
