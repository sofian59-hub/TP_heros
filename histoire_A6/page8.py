def page8(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    print("=== LES REGLES DE LA MACHINE A SOUS ===")
    print("Le but est d'obtenir des symboles identiques sur les trois rouleaux.")
    print("Trois symboles identiques rapportent 5 fois la mise (10 fois avec trois 7).")
    print("Deux symboles identiques rapportent 2 fois la mise.")
    print("1 - Jouer  2 - Retourner à la salle principale ")
    choix: str = input("> ")
    
    if choix == "1":
        print("Vous vous dirigez vers la machine à sous.")
        res = 6
    elif choix == "2":
        res = 2
    else:
        print("Choix invalide.")
        res = 8                  # on reste sur cette page

    return res