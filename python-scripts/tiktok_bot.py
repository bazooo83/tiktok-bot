nom = input("Comment tu t'appelles ? ")
print("Bonjour " + nom + " !")

action = input("Tu veux des abonnés ou des likes ? ")

if action == "abonnés":
    print("Super ! On va chercher des abonnés pour toi !")
elif action == "likes":
    print("Cool ! On va booster tes likes !")
else:
    print("Je comprends pas encore, je suis un bébé bot !")
