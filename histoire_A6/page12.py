def page12(gameState: dict) -> int:
    res: int = -2
    print("Dans la rue, deux individus commencent à vous suivre.")
    print("Ils marchent en silence. C'est peu discret pour des professionnels.")
    print(f"Vous avez {gameState['argent']} € visibles et {gameState['argent_cache']} € cachés.")
    print("1 - Rejoindre une rue très fréquentée")
    print("2 - Prendre une ruelle")
    print("3 - Entrer dans un commerce encore ouvert")
    if gameState["connait_contact"]:
        print("4 - Appeler le contact que vous connaissez")
    choix: str = input("> ")

    if choix == "1":
        res = 13
    elif choix == "2":
        res = 14
    elif choix == "3":
        res = 15
    elif choix == "4" and gameState["connait_contact"]:
        if gameState["allie"]:
            print("Amina répond et vous indique une adresse sûre.")
            res = 19
        else:
            print("Votre contact vous donne rendez-vous dans un café proche.")
            res = 32
    else:
        print("Choix invalide.")
        res = 12

    return res
