def page27(gameState: dict) -> int:
    res: int = -2
    if gameState["danger"] >= 4 and gameState["a_menti_mafia"]:
        print("GAME OVER : après plusieurs mensonges et prises de risque, la mafia vous retrouve.")
        res = -1
    else:
        print("Le danger est sérieux, mais une dernière issue existe encore.")
        res = 46
    return res
