def page16(gameState: dict) -> int:
    res: int = -2
    print("Vous êtes devant le repaire de la mafia.")
    print("Même le bouton de la porte semble avoir signé un contrat.")
    fonds: int = gameState["argent"] + gameState["argent_cache"]
    print(f"Argent disponible : {fonds} € ({gameState['argent']} € visibles).")
    if fonds >= 3000 and not gameState["a_paye_mafia"]:
        print("1 - Présenter les 3000 €")
    print("2 - Négocier un délai ou un paiement partiel")
    print("3 - Demander de l'aide")
    print("4 - Proposer un service à la mafia")
    if gameState["allie"]:
        print("5 - Tenter une fuite avec l'aide d'Amina")
    if gameState["indice_parrain"]:
        print("6 - Présenter les indices trouvés")
    print("7 - Mentir ou tenter une manœuvre désespérée")
    choix: str = input("> ")

    if choix == "1" and fonds >= 3000 and not gameState["a_paye_mafia"]:
        res = 22
    elif choix == "2":
        res = 17
    elif choix == "3":
        if gameState["allie"]:
            res = 18
        elif gameState["connait_contact"]:
            res = 36
        else:
            res = 32
    elif choix == "4":
        res = 19
    elif choix == "5" and gameState["allie"]:
        res = 20
    elif choix == "6" and gameState["indice_parrain"]:
        res = 21
    elif choix == "7":
        gameState["a_menti_mafia"] = True
        gameState["danger"] = gameState["danger"] + 1
        res = 45
    else:
        print("Choix invalide.")
        res = 16

    return res
