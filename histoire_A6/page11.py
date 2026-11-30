def page11(gameState: dict) -> int:
    res: int = -2
    print("Votre argent atteint au moins 3000 €.")
    print(f"Vous possédez actuellement {gameState['argent']} €.")
    print("Vous pouvez sécuriser cet argent ou continuer à prendre des risques.")
    print("1 - Quitter le casino  2 - Continuer à jouer")
    choix: str = input("> ")

    if choix == "1":
        gameState["exit_reason"] = "Argent sécurisé."
        res = 12
    elif choix == "2":
        print("Vous retournez à la salle principale.")
        res = 2
    else:
        print("Choix invalide.")
        res = 11

    return res