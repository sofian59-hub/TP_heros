import random


def page14(gameState: dict) -> int:
    res: int = -2
    print("La ruelle semble abandonnée, mais elle est un piège.")
    vol: int = random.randint(1, 2)

    if vol == 1:
        gameState["argent"] = gameState["argent"] // 2
        print(f"On vous vole la moitié de votre argent. Il vous reste {gameState['argent']} €.")
    else:
        gameState["argent"] = 0
        print("On vous vole tout votre argent.")
    gameState["danger"] = gameState["danger"] + 1
    res = 16
    return res
