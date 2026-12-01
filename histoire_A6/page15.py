def page15(gameState: dict) -> int:
    res: int = -2
    print("Vous entrez dans un petit restaurant encore ouvert.")
    print("La serveuse, Amina, reconnaît les hommes qui vous suivent.")
    print("Elle vous cache dans sa réserve et vous donne une information sur le parrain.")
    gameState["allie"] = True
    gameState["connait_contact"] = True
    gameState["indice_parrain"] = True
    gameState["inventaire"].append("Adresse d'Amina")
    gameState["danger"] = 0
    res = 16
    return res
