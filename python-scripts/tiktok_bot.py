nom = input("Comment tu t'appelles ? ")
print("Bonjour " + nom + " !")
print("Tape 'quitter' pour arrêter le bot.\n")

# Counters — they start at zero and go up each time the user picks an option
compteur_abonnes = 0
compteur_likes = 0

# The loop keeps running until the user types 'quitter'
while True:
    action = input("Tu veux des abonnés, des likes, ou quitter ? ")

    if action == "abonnés":
        compteur_abonnes = compteur_abonnes + 1  # add 1 to the abonnés counter
        print("Super ! On va chercher des abonnés pour toi !")
    elif action == "likes":
        compteur_likes = compteur_likes + 1      # add 1 to the likes counter
        print("Cool ! On va booster tes likes !")
    elif action == "quitter":
        print("\nAu revoir " + nom + " ! À bientôt 👋")
        print("--- Résumé de ta session ---")
        print("Abonnés demandés :", compteur_abonnes, "fois")
        print("Likes demandés   :", compteur_likes, "fois")
        total = compteur_abonnes + compteur_likes
        print("Total de requêtes:", total)
        if compteur_abonnes > compteur_likes:
            print("Tu préfères les abonnés !")
        elif compteur_likes > compteur_abonnes:
            print("Tu préfères les likes !")
        else:
            print("Tu aimes autant les abonnés que les likes !")
        break  # "break" exits the loop
    else:
        print("Je comprends pas encore, je suis un bébé bot !")

    print()  # blank line between each round
