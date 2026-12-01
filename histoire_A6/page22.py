def page22(gameState: dict) -> int:
    res: int = -2
    if gameState["a_paye_mafia"]:
        print("Le parrain confirme que les 3000 € ont été reçus.")
        print("Après les vérifications et les épreuves de la nuit, il vous laisse partir.")
        res = 0
    elif gameState["argent"] + gameState["argent_cache"] >= 3000:
        dette: int = 3000
        paiement_visible: int = min(gameState["argent"], dette)
        gameState["argent"] = gameState["argent"] - paiement_visible
        dette = dette - paiement_visible
        gameState["argent_cache"] = gameState["argent_cache"] - dette
        gameState["a_paye_mafia"] = True
        print("Vous remettez les 3000 €, en puisant aussi dans votre cachette si nécessaire.")
        print("Le collecteur habituel est absent. Un autre homme vous demande de le suivre.")
        res = 38
    else:
        print("Vous n'avez pas les 3000 € nécessaires pour payer maintenant.")
        res = 17

    return res
