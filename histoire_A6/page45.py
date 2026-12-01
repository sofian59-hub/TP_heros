def page45(gameState: dict) -> int:
    res: int = -2
    if gameState["a_accepte_mission"]:
        print("Dans la réserve, vous trouvez le dossier compromettant.")
        print("1 - Le remettre au parrain sans l'ouvrir")
        print("2 - En garder une copie pour vous protéger")
        choix: str = input("> ")
        if choix == "1":
            gameState["mission_accomplie"] = True
            gameState["inventaire"].append("Dossier remis")
            gameState["relation_mafia"] = gameState["relation_mafia"] + 1
            res = 46
        elif choix == "2":
            gameState["mission_accomplie"] = True
            gameState["inventaire"].append("Copie du dossier")
            gameState["danger"] = gameState["danger"] + 1
            res = 46
        else:
            print("Choix invalide.")
            res = 45
    else:
        print("L'homme du repaire vous confronte à une contradiction dans votre récit.")
        print("1 - Reconnaître le mensonge")
        print("2 - Maintenir votre version")
        choix = input("> ")
        if choix == "1":
            gameState["a_menti_mafia"] = False
            gameState["danger"] = max(0, gameState["danger"] - 1)
            gameState["relation_mafia"] = gameState["relation_mafia"] + 1
            res = 46
        elif choix == "2":
            gameState["danger"] = gameState["danger"] + 1
            res = 46
        else:
            print("Choix invalide.")
            res = 45
    return res
