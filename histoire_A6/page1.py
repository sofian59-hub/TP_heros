def page1(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print(f"{gameState['nom']}, il est 20 h 00, vous êtes à l'entrée d'un casino.")
    print(f"Vous devez de l'argent à une organisation criminelle et vous avez jusqu'à 12h 00 pour rembourser votre dette.")
    print(f"Il vous reste 1000 € sur votre compte. Vous devez gagner encore {3000 - gameState['argent']} €.")
    print(f"Le casino est ouvert jusqu'à 06h00.")
    print("Entrée dans le casino ?")
    print("1 - Entrer  2 - Partir ")
    choix: str = input("> ")

    if choix == "1":
        print(f"Vous avez {gameState['argent']} €. Il vous reste {gameState['heure_restante']} heures.")
        res = 2
    elif choix == "2":
        print("Vous décidez de ne pas entrer dans le casino.")
        gameState["exit_reason"] = "Refus du casino."
        res = 12
    else:
        print("Choix invalide.")
        res = 1                  # on reste sur cette page

    return res
