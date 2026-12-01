def page31(gameState: dict) -> int:
    res: int = -2
    print(f"Votre sac contient {gameState['argent']} €. Une telle somme vous rend suspect.")
    print("1 - Aller au rendez-vous et régler votre dette")
    print("2 - Acheter une information avant de rencontrer la mafia")
    print("3 - Cacher une somme importante")
    print("4 - Acheter une fausse identité à un intermédiaire")
    choix: str = input("> ")

    if choix == "1":
        res = 16
    elif choix == "2" and gameState["argent"] >= 3500:
        res = 39
    elif choix == "3":
        res = 35
    elif choix == "4" and gameState["argent"] >= 1000:
        gameState["argent"] = gameState["argent"] - 1000
        gameState["inventaire"].append("Fausse identité")
        gameState["connait_contact"] = True
        res = 36
    else:
        print("Choix invalide ou somme insuffisante.")
        res = 31
    return res
