import random


def calculer_score(cartes: list[int]) -> int:
    res: int = sum(cartes)
    as_restants: int = cartes.count(11)

    while res > 21 and as_restants > 0:
        res = res - 10
        as_restants = as_restants - 1

    return res


def avancer_temps(gameState: dict, heures: float) -> None:
    gameState["heure_restante"] = round(gameState["heure_restante"] - heures, 10)
    if gameState["heure_restante"] < 0:
        gameState["heure_restante"] = 0
    gameState["heure restante"] = gameState["heure_restante"]


def jouer_blackjack(gameState: dict) -> int:
    res: int = 0
    mise_texte: str = input("Combien souhaitez-vous miser ? ")
    while (
        not mise_texte.isdecimal()
        or int(mise_texte) <= 0
        or int(mise_texte) > gameState["argent"]
    ):
        print("Entrez une mise entière positive, au plus égale à votre argent.")
        mise_texte = input("Combien souhaitez-vous miser ? ")
    mise: int = int(mise_texte)

    gameState["argent"] = gameState["argent"] - mise
    avancer_temps(gameState, 0.5)
    paquet: list[int] = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
    random.shuffle(paquet)

    main_joueur: list[int] = [paquet.pop(), paquet.pop()]
    main_croupier: list[int] = [paquet.pop(), paquet.pop()]

    print(f"Votre mise est de {mise} €.")
    print(f"Vos cartes : {main_joueur} (total : {calculer_score(main_joueur)})")
    print(f"Carte visible du croupier : {main_croupier[0]}")

    choix: str = ""
    joueur_continue: bool = True
    while joueur_continue and calculer_score(main_joueur) < 21:
        choix = input("1 - Tirer une carte  2 - Rester : ")
        if choix == "1":
            main_joueur.append(paquet.pop())
            print(f"Vos cartes : {main_joueur} (total : {calculer_score(main_joueur)})")
        elif choix == "2":
            joueur_continue = False
        else:
            print("Choix invalide.")

    if calculer_score(main_joueur) <= 21:
        while calculer_score(main_croupier) < 17:
            main_croupier.append(paquet.pop())

    score_joueur: int = calculer_score(main_joueur)
    score_croupier: int = calculer_score(main_croupier)
    print(f"Cartes du croupier : {main_croupier} (total : {score_croupier})")

    if score_joueur > 21:
        print("Vous avez dépassé 21 : vous perdez.")
        res = -mise
    elif score_croupier > 21 or score_joueur > score_croupier:
        print("Vous gagnez !")
        gameState["argent"] = gameState["argent"] + mise * 2
        res = mise
    elif score_joueur == score_croupier:
        print("Égalité : votre mise vous est rendue.")
        gameState["argent"] = gameState["argent"] + mise
        res = 0
    else:
        print("Le croupier gagne.")
        res = -mise

    print(f"Il vous reste {gameState['argent']} €.")
    return res


def jouer_machine_a_sous(gameState: dict) -> int:
    res: int = 0
    mise_texte: str = input("Combien souhaitez-vous miser ? ")
    while (
        not mise_texte.isdecimal()
        or int(mise_texte) <= 0
        or int(mise_texte) > gameState["argent"]
    ):
        print("Entrez une mise entière positive, au plus égale à votre argent.")
        mise_texte = input("Combien souhaitez-vous miser ? ")
    mise: int = int(mise_texte)

    gameState["argent"] = gameState["argent"] - mise
    avancer_temps(gameState, 0.25)
    symboles: list[str] = ["Cerise", "Citron", "Cloche", "Étoile", "7"]
    resultat: list[str] = [
        random.choice(symboles),
        random.choice(symboles),
        random.choice(symboles),
    ]

    print(f"Résultat : {' | '.join(resultat)}")
    gain: int = 0
    if resultat[0] == resultat[1] and resultat[1] == resultat[2]:
        if resultat[0] == "7":
            gain = mise * 10
        else:
            gain = mise * 5
    elif resultat[0] == resultat[1] or resultat[0] == resultat[2] or resultat[1] == resultat[2]:
        gain = mise * 2

    gameState["argent"] = gameState["argent"] + gain
    if gain > 0:
        print(f"Vous gagnez {gain} € !")
        res = gain - mise
    else:
        print("Aucun symbole ne correspond : vous perdez votre mise.")
        res = -mise

    print(f"Il vous reste {gameState['argent']} €.")
    return res


def jouer_a_la_roulette(gameState: dict) -> int:
    res: int = 0
    mise_texte: str = input("Combien souhaitez-vous miser ? ")
    while (
        not mise_texte.isdecimal()
        or int(mise_texte) <= 0
        or int(mise_texte) > gameState["argent"]
    ):
        print("Entrez une mise entière positive, au plus égale à votre argent.")
        mise_texte = input("Combien souhaitez-vous miser ? ")
    mise: int = int(mise_texte)

    gameState["argent"] = gameState["argent"] - mise
    avancer_temps(gameState, 0.25)
    print("Choisissez un numéro entre 0 et 36 :")
    numero_texte: str = input("> ")
    while not numero_texte.isdecimal() or int(numero_texte) > 36:
        print("Numéro invalide. Choisissez un numéro entre 0 et 36 :")
        numero_texte = input("> ")
    numero_choisi: int = int(numero_texte)

    numero_gagnant: int = random.randint(0, 36)
    print(f"Le numéro gagnant est : {numero_gagnant}")
    if numero_choisi == numero_gagnant:
        gain: int = mise * 36
        gameState["argent"] = gameState["argent"] + gain
        print("Félicitations ! Vous gagnez 35 fois votre mise, plus votre mise rendue.")
        res = gain - mise
    elif numero_choisi != 0 and numero_gagnant != 0 and numero_choisi % 2 == numero_gagnant % 2:
        gain = mise * 2
        gameState["argent"] = gameState["argent"] + gain
        print("Même parité : votre mise est doublée.")
        res = gain - mise
    else:
        print("Désolé, vous perdez votre mise.")
        res = -mise

    print(f"Il vous reste {gameState['argent']} €.")
    return res
