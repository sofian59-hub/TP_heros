def page10(gameState: dict) -> int:
    res: int = -2
    print("Vous quittez définitivement le casino.")
    print(f"Motif : {gameState['exit_reason']}")
    print(f"Argent visible : {gameState['argent']} €.")
    gain_net: int = gameState.get("gain_net_blackjack", 0)
    defaites: int = gameState.get("defaites_consecutives_blackjack", 0)

    if gain_net > 0:
        print("Le croupier vous voit partir avec vos gains et essaie de vous cracher dessus.")
        print("Il rate complètement. Visiblement, la chance n'est pas non plus de son côté.")
    elif defaites > 0:
        print("Le croupier vous retient une seconde : « Donnez-moi votre réseau social. »")
        print("Vous comprenez qu'il veut surtout que vous reveniez perdre davantage.")
        print("1 - Lui donner un faux réseau social")
        print("2 - L'insulter et partir")
        choix_croupier: str = input("> ")
        if choix_croupier == "1":
            print("Le croupier note « perdant_du_mardi » avec enthousiasme.")
            gameState["defaites_consecutives_blackjack"] = defaites + 1
        elif choix_croupier == "2":
            print("Le croupier hausse les épaules : « On se reverra, la banque est comme ça. »")
        else:
            print("Choix invalide. Vous partez sans lui donner de réponse.")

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
