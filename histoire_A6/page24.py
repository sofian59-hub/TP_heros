def page24(gameState: dict) -> int:
    res: int = -2
    if gameState["fuite_reussie"]:
        print("Fin fuite : vous disparaissez avec l'aide d'Amina avant l'aube.")
        print("La mafia ne parvient plus à retrouver votre trace.")
        res = 0
    else:
        print("La fuite n'a pas encore été préparée.")
        res = 20
    return res
