def page1(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print(f"{gameState['nom']}, il est 20 h 00, vous êtes à l'entrée d'un casino.")
    print(f"Vous devez de l'argent à une organisation criminelle et vous avez jusqu'à 12h 00 pour rembourser votre dette.")
    print(f"Il vous reste 1000 € sur votre compte. Vous devez gagner encore {3000 - gameState['argent']} €.")
    print(f"Le casino est ouvert jusqu'à 06h00.")
    print("Le croupier vous regarde à la fenêtre et vous fait signe d'entrer avec son costume rouge diable")
    print("Vous décidez poliment de l'ignorer.")
    print("Entrée dans le casino ?")
    print("1 - Entrer  2 - Partir ")
    choix: str = input("> ")

    if choix == "1":
        res = 2
    elif choix == "2":
        print("Êtes-vous vraiment sûr de vouloir partir sans entrer au casino ?")
        print("1 - Oui, abandonner")
        print("2 - Non, entrer au casino")
        confirmation: str = input("> ")

        if confirmation == "1":
            print("Vous refusez d'aller au casino.")
            print("Vous n'avez pas tenté de rembourser la mafia avant la deadline.")
            gameState["exit_reason"] = "Refus obligatoire du casino"
            res = -1
        elif confirmation == "2":
            res = 2
        else:
            print("Choix invalide.")
            res = 1
    else:
        print("Choix invalide.")
        res = 1                  # on reste sur cette page

    if res == 2:
        print(f"Vous avez {gameState['argent']} €. Il vous reste {gameState['heure_restante']} heures.")

    return res
