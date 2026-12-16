from OUTILS.casino import jouer_blackjack


def page4(gameState: dict) -> int:
    res: int = -2

    print(f"Vous êtes à la table de Blackjack. Votre argent : {gameState['argent']} €.")
    if gameState["argent"] > 0:
        resultat_partie: int = jouer_blackjack(gameState)
        gain_net: int = gameState.get("gain_net_blackjack", 0)
        defaites: int = gameState.get("defaites_consecutives_blackjack", 0)
        pertes: int = gameState.get("pertes_blackjack", 0)

        if resultat_partie > 0:
            gain_net = gain_net + resultat_partie
            defaites = 0
            print("Le croupier serre les dents. Il avait parié que vous n'auriez pas ce réflexe.")
        elif resultat_partie < 0:
            perte: int = -resultat_partie
            gain_net = gain_net - perte
            defaites = defaites + 1
            pertes = pertes + 1

            if defaites == 1:
                print("Le croupier ricane légèrement. « Première fois ? »")
            elif defaites == 2:
                print("Le croupier vous demande si tout se passe bien à la maison.")
            elif defaites == 3:
                print("Le croupier vous remercie chaleureusement de faire du bénéfice au casino.")
            elif defaites == 4:
                print("Le croupier vous dit que la mafia a probablement déjà réservé votre place.")
            elif defaites == 5:
                print("Le croupier demande, très sérieux : « Vous avez encore de l'argent à perdre ? »")
            else:
                print("Le croupier éclate de rire : « Même la carte d'une pêche est plus stratégique que vous. »")

        gameState["gain_net_blackjack"] = gain_net
        gameState["defaites_consecutives_blackjack"] = defaites
        gameState["pertes_blackjack"] = pertes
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
            res = 4
        else:
            res = 2
    return res