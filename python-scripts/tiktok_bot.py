nom = input("Comment tu t'appelles ? ")
print("Bonjour " + nom + " !")
print("Tape 'quitter' pour arrêter le bot.\n")

# The loop keeps running until the user types 'quitter'
while True:
    action = input("Tu veux des abonnés, des likes, ou quitter ? ")

    if action == "abonnés":
        print("Super ! On va chercher des abonnés pour toi !")
    elif action == "likes":
        print("Cool ! On va booster tes likes !")
    elif action == "quitter":
        print("Au revoir " + nom + " ! À bientôt 👋")
        break  # "break" exits the loop
    else:
        print("Je comprends pas encore, je suis un bébé bot !")

    print()  # blank line between each round
