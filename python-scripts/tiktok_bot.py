nom = input("Comment tu t'appelles ? ")

# Check if this user has visited before by looking for their session file
# "os.path.exists()" returns True if the file is found, False if not
import os

nom_fichier = nom + "_session.txt"

if os.path.exists(nom_fichier):
    print("\nBienvenue de retour, " + nom + " ! 🎉")
    print("Voici ta dernière session :\n")
    # "r" means read mode — opens the file and lets us read its contents
    with open(nom_fichier, "r") as fichier:
        contenu = fichier.read()  # reads the entire file as a string
    print(contenu)
else:
    print("Bonjour " + nom + " ! C'est ta première visite 👋")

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

        total = compteur_abonnes + compteur_likes

        if compteur_abonnes > compteur_likes:
            preference = "Tu préfères les abonnés !"
        elif compteur_likes > compteur_abonnes:
            preference = "Tu préfères les likes !"
        else:
            preference = "Tu aimes autant les abonnés que les likes !"

        # Build the summary as a single block of text
        resume = (
            "--- Résumé de ta session ---\n"
            "Utilisateur       : " + nom + "\n"
            "Abonnés demandés  : " + str(compteur_abonnes) + " fois\n"
            "Likes demandés    : " + str(compteur_likes) + " fois\n"
            "Total de requêtes : " + str(total) + "\n"
            + preference + "\n"
        )

        # Print the summary to the screen
        print(resume)

        # Save the summary to a file
        # "w" means write mode — creates the file if it doesn't exist, overwrites if it does
        nom_fichier = nom + "_session.txt"
        with open(nom_fichier, "w") as fichier:
            fichier.write(resume)

        print("Résumé sauvegardé dans '" + nom_fichier + "' !")
        break  # "break" exits the loop
    else:
        print("Je comprends pas encore, je suis un bébé bot !")

    print()  # blank line between each round
