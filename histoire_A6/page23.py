def page23(gameState: dict) -> int:
    res: int = -2
    if gameState["mission_accomplie"]:
        print("Fin service : le dossier remis permet au parrain d'annuler votre dette.")
        res = 0
    else:
        print("Vous n'avez pas accompli la mission promise.")
        res = 19
    return res
