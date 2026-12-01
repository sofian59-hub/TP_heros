def page36(gameState: dict) -> int:
    res: int = -2
    print("L'intermédiaire vous conduit à un petit restaurant et disparaît.")
    print("La serveuse, Amina, vous reconnaît et accepte de vous mettre à l'abri.")
    gameState["allie"] = True
    gameState["connait_contact"] = True
    gameState["indice_parrain"] = True
    print("Elle ne révèle pas pourquoi elle connaît le parrain, mais garde une vieille photo serrée contre elle.")
    res = 12
    return res
