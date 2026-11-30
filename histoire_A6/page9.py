def page9(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    print("=== LES REGLES DE LA ROULETTE ===")
    print("Choisissez un numéro entre 0 et 36.")
    print("Le numéro exact rapporte 35 fois la mise, plus la mise rendue.")
    print("Sinon, une même parité (pair ou impair) double la mise ; 0 n'a pas de parité.")
    print("1 - Jouer  2 - Retourner à la salle principale ")
    choix: str = input("> ")
    
    if choix == "1":
        print("Vous vous dirigez vers la table de Roulette.")
        res = 7
    elif choix == "2":
        res = 2
    else:
        print("Choix invalide.")
        res = 9                  # on reste sur cette page

    return res

    