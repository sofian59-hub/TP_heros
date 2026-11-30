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
    }
    print(f"Bienvenue, {nom} ! Argent : {gameState['argent']}, Heure restante : {gameState['heure_restante']}\n")
    return gameState
