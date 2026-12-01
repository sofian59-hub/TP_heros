def page33(gameState: dict) -> int:
    res: int = -2
    print("Dans l'appartement familial, vous trouvez une montre ancienne et une enveloppe.")
    if "Montre ancienne" not in gameState["inventaire"]:
        gameState["inventaire"].append("Montre ancienne")
        gameState["argent"] = gameState["argent"] + 400
        print("La montre peut être revendue pour 400 €. Vous gardez l'enveloppe.")
    else:
        print("Vous avez déjà vendu la montre; cette fois, vous examinez l'enveloppe.")
    gameState["indice_famille"] = True
    if "Lettre familiale" not in gameState["inventaire"]:
        gameState["inventaire"].append("Lettre familiale")
    print("La lettre mentionne un rendez-vous ancien avec une personne dont le nom a été arraché.")
    res = 12
    return res
