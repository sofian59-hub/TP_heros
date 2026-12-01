def page37(gameState: dict) -> int:
    res: int = -2
    print("Le paquet contient des médicaments destinés à une clinique de garde.")
    print("Vous livrez le paquet sans l'ouvrir; le coursier vous paie 500 €.")
    gameState["argent"] = gameState["argent"] + 500
    gameState["inventaire"].append("Reçu de livraison")
    gameState["connait_contact"] = True
    print("Le reçu porte l'adresse d'Amina au dos.")
    gameState["indice_parrain"] = True
    res = 12
    return res
