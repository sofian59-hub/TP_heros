def page22(gameState: dict) -> int:
    res: int = -2
    if gameState["argent"] >= 3000:
        gameState["argent"] = gameState["argent"] - 3000
        print("Vous rendez les 3000 €.")
        print("Victoire classique : votre dette est remboursée.")
        res = 0
    else:
        print("Vous n'avez pas assez d'argent pour rembourser la dette.")
        res = 26

    return res
