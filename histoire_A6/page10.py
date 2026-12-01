def page10(gameState: dict) -> int:
    res: int = -2
    print("Vous quittez définitivement le casino.")
    print(f"Motif : {gameState['exit_reason']}")
    print(f"Argent visible : {gameState['argent']} €.")
    if gameState["argent"] <= 0:
        print("Sans argent, vous devez trouver une aide ou une solution immédiate.")
        res = 28
    elif gameState["argent"] < 3000:
        print("Vous avez encore un peu d'argent, mais pas de quoi régler votre dette.")
        res = 29
    elif gameState["argent"] < 6000:
        print("Vous pouvez rembourser la dette, mais la rencontre avec la mafia reste incertaine.")
        res = 30
    else:
        print("Votre grosse somme attire autant les opportunités que les soupçons.")
        res = 31
    return res
