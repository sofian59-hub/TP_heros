def page10(gameState: dict) -> int:
    res: int = -2
    print("Vous quittez définitivement le casino.")
    print(f"Motif : {gameState['exit_reason']}")
    print(f"Argent restant : {gameState['argent']} €.")
    print("Dans la rue, deux silhouettes vous observent.")
    res = 12
    return res
