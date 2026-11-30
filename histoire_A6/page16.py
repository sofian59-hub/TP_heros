def page16(gameState: dict) -> int:
    res: int = -2
    print("Vous êtes devant le repaire de la mafia.")
    print(f"Argent disponible : {gameState['argent']} €.")
    print("1 - Rembourser directement")
    print("2 - Négocier un délai")
    print("3 - Chercher une personne pouvant vous aider")
    print("4 - Proposer une mission")
    print("5 - Essayer de fuir")
    print("6 - Utiliser l'information sur le parrain")
    print("7 - Prendre une décision désespérée")
    choix: str = input("> ")

    if choix == "1":
        res = 22
    elif choix == "2":
        res = 17
    elif choix == "3":
        res = 18
    elif choix == "4":
        res = 19
    elif choix == "5":
        res = 20
    elif choix == "6":
        res = 21
    elif choix == "7":
        res = 26
    else:
        print("Choix invalide.")
        res = 16

    return res
