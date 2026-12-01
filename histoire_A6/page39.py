def page39(gameState: dict) -> int:
    res: int = -2
    if gameState["argent"] < 3500:
        print("Après cette dépense, il ne vous reste pas assez pour payer l'informateur.")
        res = 30
    else:
        gameState["argent"] = gameState["argent"] - 500
        gameState["indice_parrain"] = True
        gameState["inventaire"].append("Carnet du prêteur")
        print("Le carnet révèle que le rendez-vous de la mafia a été déplacé par un homme du parrain.")
        print("Vous ne comprenez pas encore pourquoi votre nom apparaît dans la marge.")
        res = 16
    return res
