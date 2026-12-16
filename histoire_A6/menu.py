def menu() -> dict:
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    gameState: dict = {
        "nom": nom,
        "argent": 1000,
        "heure_restante": 10,
        "heure restante": 10,
        "inventaire": [],
        "debt": 3000,
        "relation_mafia": 0,
        "allie": False,
        "indice_parrain": False,
        "danger": 0,
        "exit_reason": "",
        "a_demande_aide": False,
        "a_paye_mafia": False,
        "a_ete_volee": False,
        "connait_contact": False,
        "argent_cache": 0,
        "a_accepte_mission": False,
        "mission_accomplie": False,
        "a_menti_mafia": False,
        "indice_famille": False,
        "negociation_reussie": False,
        "fuite_reussie": False,
        "gain_net_blackjack": 0,
        "defaites_consecutives_blackjack": 0,
        "pertes_blackjack": 0,
    }
    print(f"Bienvenue, {nom} ! Argent : {gameState['argent']}, Heure restante : {gameState['heure_restante']}\n")
    return gameState
