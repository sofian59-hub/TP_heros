import random


def page14(gameState: dict) -> int:
    res: int = -2
    print("La ruelle semble abandonnée, mais elle est un piège.")
    if gameState["argent"] > 0:
        vol: int = random.randint(1, 2)
        gameState["a_ete_volee"] = True
        if vol == 1:
            gameState["argent"] = gameState["argent"] // 2
            print(f"On vous vole la moitié de votre argent visible. Il vous reste {gameState['argent']} €.")
        else:
            gameState["argent"] = 0
            print("On vous vole tout l'argent que vous aviez sur vous.")
        if gameState["argent_cache"] > 0:
            print(f"Votre cachette protège {gameState['argent_cache']} €.")
    else:
        print("Ils fouillent vos poches vides; vous n'avez rien à perdre.")
    gameState["danger"] = gameState["danger"] + 1
    res = 16
    return res
