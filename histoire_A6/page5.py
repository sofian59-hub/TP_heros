def page5(gameState: dict) -> int:
    res: int = -2

    print("=== LES REGLES DU BLACKJACK ===")
    print("Le but du jeu est d'obtenir un total de points le plus proche possible de 21 sans dépasser.")
    print("Les cartes numérotées valent leur valeur, les figures valent 10, et l'as vaut 1 ou 11.")
    print("Vous pouvez tirer des cartes ou vous arrêter à tout moment.")
    print("Si vous dépasser 21, vous perdez.")
    print("Si le croupier dépasse 21, vous gagnez.")
    print("Si vous et le croupier avez le même total, c'est une égalité.")
    print("1 - Jouer  2 - Retourner à la salle principale ")
    choix: str = input("> ")
    
    if choix == "1":
        print("Vous vous dirigez vers la table de Blackjack.")
        res = 4
    elif choix == "2":
        res = 2
    else:
        print("Choix invalide.")
        res = 5
    
    return res
    