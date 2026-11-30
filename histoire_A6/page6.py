from OUTILS.casino import jouer_machine_a_sous


def page6(gameState: dict) -> int:
    res: int = -2

    print(f"Vous êtes devant la machine à sous. Votre argent : {gameState['argent']} €.")
    if gameState["argent"] > 0:
        jouer_machine_a_sous(gameState)
        minutes_restantes: int = round(gameState["heure_restante"] * 60)
        heures_restantes, minutes_restantes = divmod(minutes_restantes, 60)
        print(f"Temps restant : {heures_restantes} h {minutes_restantes:02d} min.")
    else:
        print("Vous n'avez plus d'argent pour jouer.")

    if gameState["heure_restante"] <= 0:
        gameState["exit_reason"] = "Le casino ferme."
        res = 10
    elif gameState["argent"] <= 0:
        print("Vous n’avez plus d’argent. Vous êtes obligé de quitter le casino.")
        gameState["exit_reason"] = "Plus d'argent."
        res = 10
    elif gameState["argent"] >= 3000:
        res = 11
    else:
        print("1 - Rejouer  2 - Retourner à la salle principale")
        choix: str = input("> ")

        while choix != "1" and choix != "2":
            print("Choix invalide.")
            choix = input("> ")

        if choix == "1":
            res = 6
        else:
            res = 2

    return res  