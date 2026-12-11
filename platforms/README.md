# Versions plateforme de MUTINY

- `itch/` : à zipper et envoyer sur itch.io (projet HTML, joué dans le navigateur, 1280 × 720, bouton plein écran).
- `crazygames/` : à zipper et envoyer sur CrazyGames (HTML5, multijoueur, salons 4 à 16, SDK intégré).

Les deux versions se connectent au serveur Render (`<meta name="mutiny-server">`).
Après chaque modification de `mutiny/public/index.html`, régénérer :

    python3 tools/build_platforms.py https://mutiny-jup3.onrender.com itch
    python3 tools/build_platforms.py https://mutiny-jup3.onrender.com crazygames
