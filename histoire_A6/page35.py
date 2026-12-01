def page35(gameState: dict) -> int:
    res: int = -2
    if gameState["argent_cache"] > 0:
        print(f"Vous avez déjà caché {gameState['argent_cache']} €.")
        print("1 - Rejoindre la rue principale")
        print("2 - Aller au rendez-vous")
        choix: str = input("> ")
        if choix == "1":
            res = 12
        elif choix == "2":
            res = 16
        else:
            print("Choix invalide.")
            res = 35
    elif gameState["argent"] <= 0:
        print("Vous n'avez rien à cacher; vous devez choisir une autre solution.")
        res = 28
    else:
        gameState["argent_cache"] = min((gameState["argent"] + 1) // 2, 3000)
        gameState["argent"] = gameState["argent"] - gameState["argent_cache"]
        print(f"Vous dissimulez {gameState['argent_cache']} € dans une consigne.")
        print("1 - Rejoindre la rue principale")
        print("2 - Aller au rendez-vous")
        choix: str = input("> ")
        if choix == "1":
            res = 12
        elif choix == "2":
            res = 16
        else:
            print("Choix invalide.")
            res = 35
    return res
