import os
from google import genai

# --- SETUP GEMINI ---
# Load the API key from the environment (stored securely in Replit Secrets)
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("Erreur : la clé GEMINI_API_KEY est introuvable.")
    print("Assure-toi de l'avoir ajoutée dans les secrets Replit.")
    exit()

client = genai.Client(api_key=api_key)

# Give the AI a TikTok personality for comment replies
SYSTEM_PROMPT = (
    "Tu es un assistant TikTok sympa et motivant. "
    "Tu aides les créateurs à répondre aux commentaires de leur audience. "
    "Tes réponses sont courtes (1-2 phrases max), positives, et adaptées au style TikTok. "
    "Tu réponds toujours en français."
)

# Prompt for suggesting trending video ideas on a topic
TENDANCE_PROMPT = (
    "Tu es un stratégiste de contenu TikTok. "
    "À partir d'un sujet donné, propose exactement 3 idées de vidéos TikTok tendance en français. "
    "Chaque idée doit être originale, accrocheuse, et adaptée au format court de TikTok. "
    "Format de réponse (respecte exactement ce format) :\n"
    "Idée 1 : <titre court et accrocheur>\n"
    "→ <description en 1 phrase de ce que montre la vidéo>\n\n"
    "Idée 2 : <titre court et accrocheur>\n"
    "→ <description en 1 phrase de ce que montre la vidéo>\n\n"
    "Idée 3 : <titre court et accrocheur>\n"
    "→ <description en 1 phrase de ce que montre la vidéo>\n\n"
    "Sujet : "
)

# Prompt for generating captions with hashtags
VIBE_PROMPT = (
    "Tu es un expert en marketing TikTok. "
    "À partir d'une idée de vidéo, génère une légende TikTok accrocheuse en français. "
    "La légende doit faire 2-3 phrases maximum, être énergique et donner envie de regarder. "
    "Ensuite, ajoute une ligne avec 5 à 8 hashtags pertinents et tendance. "
    "Format de réponse :\n"
    "Légende : <ta légende ici>\n"
    "Hashtags : <tes hashtags ici>\n\n"
    "Idée de vidéo : "
)

nom = input("Comment tu t'appelles ? ")

# Check if this user has visited before
nom_fichier = nom + "_session.txt"

if os.path.exists(nom_fichier):
    print("\nBienvenue de retour, " + nom + " ! 🎉")
    print("Voici ta dernière session :\n")
    with open(nom_fichier, "r") as fichier:
        contenu = fichier.read()
    print(contenu)
else:
    print("Bonjour " + nom + " ! C'est ta première visite 👋")

print("Commandes : 'abonnés', 'likes', 'commenter', 'vibe', 'tendance', ou 'quitter'\n")

# Counters
compteur_abonnes = 0
compteur_likes = 0
compteur_commentaires = 0
compteur_vibes = 0
compteur_tendances = 0

# The main loop
while True:
    action = input("Que veux-tu faire ? ")

    if action == "abonnés":
        compteur_abonnes = compteur_abonnes + 1
        print("Super ! On va chercher des abonnés pour toi !")

    elif action == "likes":
        compteur_likes = compteur_likes + 1
        print("Cool ! On va booster tes likes !")

    elif action == "commenter":
        # Ask what comment they want to reply to
        commentaire = input("Quel commentaire veux-tu que je t'aide à répondre ? ")

        print("Gemini réfléchit... ⏳")
        try:
            # Send the comment to Gemini with the system prompt
            reponse = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=SYSTEM_PROMPT + "\n\nCommentaire reçu : " + commentaire
            )
            print("Réponse suggérée : " + reponse.text)
            compteur_commentaires = compteur_commentaires + 1
        except Exception as e:
            print("Erreur avec Gemini : " + str(e))

    elif action == "vibe":
        # Ask for the video idea
        idee = input("Décris ton idée de vidéo en quelques mots : ")

        print("Gemini crée ta légende... ✍️")
        try:
            reponse = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=VIBE_PROMPT + idee
            )
            print("\n" + reponse.text)
            compteur_vibes = compteur_vibes + 1
        except Exception as e:
            print("Erreur avec Gemini : " + str(e))

    elif action == "tendance":
        # Ask for the topic
        sujet = input("Sur quel sujet veux-tu des idées de vidéos ? ")

        print("Gemini cherche des idées tendance... 🔥")
        try:
            reponse = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=TENDANCE_PROMPT + sujet
            )
            print("\n" + reponse.text)
            compteur_tendances = compteur_tendances + 1
        except Exception as e:
            print("Erreur avec Gemini : " + str(e))

    elif action == "quitter":
        print("\nAu revoir " + nom + " ! À bientôt 👋")

        total = compteur_abonnes + compteur_likes + compteur_commentaires + compteur_vibes + compteur_tendances

        if compteur_abonnes > compteur_likes:
            preference = "Tu préfères les abonnés !"
        elif compteur_likes > compteur_abonnes:
            preference = "Tu préfères les likes !"
        else:
            preference = "Tu aimes autant les abonnés que les likes !"

        resume = (
            "--- Résumé de ta session ---\n"
            "Utilisateur           : " + nom + "\n"
            "Abonnés demandés      : " + str(compteur_abonnes) + " fois\n"
            "Likes demandés        : " + str(compteur_likes) + " fois\n"
            "Commentaires aidés    : " + str(compteur_commentaires) + " fois\n"
            "Légendes générées     : " + str(compteur_vibes) + " fois\n"
            "Idées tendance        : " + str(compteur_tendances) + " fois\n"
            "Total de requêtes     : " + str(total) + "\n"
            + preference + "\n"
        )

        print(resume)

        # Save summary to file
        with open(nom_fichier, "w") as fichier:
            fichier.write(resume)

        print("Résumé sauvegardé dans '" + nom_fichier + "' !")
        break

    else:
        print("Je comprends pas encore, je suis un bébé bot !")

    print()
