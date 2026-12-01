def page26(gameState: dict) -> int:
    res: int = -2
    if gameState["a_menti_mafia"] and gameState["danger"] >= 2:
        print("Fin trahison : votre contact révèle à la mafia le mensonge que vous avez répété.")
        print("Vous échappez aux hommes du parrain, mais perdez votre argent et tous vos soutiens.")
        res = 0
    else:
        print("Vous n'avez pas encore atteint le point de non-retour.")
        res = 46
    return res
