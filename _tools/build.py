"""Génère index.html, une page par app, sitemap.xml et 404.html.

Usage :  python _tools/build.py      (depuis la racine du dépôt)
Pour ajouter une app : ajouter une entrée dans APPS ci-dessous (et ses
images dans images/), puis relancer le script.
"""
import datetime, html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://lecram42.github.io"
AUTHOR = "Florian Marcel"
TODAY = datetime.date.today().isoformat()
ASSETS = json.load(open(os.path.join(ROOT, "_tools", "assets.json"), encoding="utf-8"))

# ---------------------------------------------------------------------------
# Contenu. `features` = puces, `about` = paragraphes, `faq` = (question, réponse).
# ---------------------------------------------------------------------------
APPS = [
    {
        "slug": "grimpousse", "name": "Grimpousse", "id": None, "live": False,
        "subtitle": "Un jeu de plateforme en famille",
        "title": "Grimpousse — Jeu de plateforme pour toute la famille (iPhone)",
        "description": "Grimpousse : saute, plane et retrouve les quatre graines magiques volées par le Roi des limaces. Un jeu de plateforme gratuit pour petits et grands, sans compte.",
        "category": "GameApplication", "store_cat": "Jeux",
        "card": "Un jeu de plateforme : saute, plane et rapporte les graines magiques",
        "lead": "Un matin, plus une fleur au jardin : le Roi des limaces a volé les quatre graines magiques. Avec Marie, Elian ou Spike, le radis en bottes, saute d'île en île pour les rapporter et faire refleurir le jardin.",
        "about": [
            "Quatre îles à traverser, le potager, le verger, la nuit des limaces et le ciel, avec trois niveaux chacune, puis le combat contre le Roi dans son château. Saute par-dessus les trous et les ronces, écrase les limaces, ramasse les gouttes d'eau.",
            "Avec les gouttes, la boutique vend des pouvoirs pour aller plus loin : des bottes à ressort, une écharpe pour planer, le double saut, un arrosoir qui fait pousser des haricots jusqu'au ciel, et des chapeaux pour le plaisir. Des passages secrets cachent même des graines rares.",
            "Pensé pour jouer en famille : des commandes simples à deux pouces, des textes courts, et l'histoire racontée en images au premier lancement. Tout se joue sur le téléphone, sans compte ni connexion.",
        ],
        "features": [
            "4 îles et 13 niveaux, avec le combat contre le Roi des limaces",
            "3 héros au choix : une fille, un garçon ou un radis en bottes",
            "5 pouvoirs à acheter avec les gouttes, et des chapeaux",
            "Des passages secrets et des graines cachées",
            "Des commandes simples, à deux pouces",
            "Sans compte, même sans connexion",
            "En français et en anglais",
        ],
        "faq": [
            ("Grimpousse convient-il aux enfants ?", "Oui. C'est un jeu tout public, pensé pour jouer en famille : pas de violence, des textes courts et une histoire racontée en images."),
            ("Faut-il une connexion Internet ?", "Non. Tout le jeu tourne sur le téléphone, sans compte à créer."),
            ("Combien de niveaux y a-t-il ?", "Treize : trois dans chacune des quatre îles, plus le combat final contre le Roi des limaces."),
            ("Grimpousse est-il gratuit ?", "Oui, sans compte ni achat. Chaque nouvelle île s'ouvre une seule fois avec une courte vidéo publicitaire, trois tenues s'obtiennent aussi avec une vidéo, jamais pendant une partie, et sans connexion l'île s'ouvre quand même."),
        ],
        "keywords": "jeu de plateforme iPhone, jeu pour enfants, jeu en famille, jeu gratuit sans connexion, jeu de saut, jeu de radis, platformer",
        "legal": "Grimpousse-legal",
    },
    {
        "slug": "zigouigoui", "name": "Zigouigoui", "id": "6850777842",
        "subtitle": "Des parcours cachés près de toi",
        "title": "Zigouigoui — Des parcours de course qui dessinent (iPhone)",
        "description": "Zigouigoui fouille les rues autour de toi et trouve des parcours de course qui dessinent un cœur, un canard ou un prénom. Envoie-le à ta montre et cours.",
        "category": "HealthApplication", "store_cat": "Forme et santé",
        "card": "Des parcours de course qui dessinent un cœur, un canard ou un prénom",
        "lead": "Qu'est-ce qui se cache dans ton quartier ? Zigouigoui essaie des centaines de milliers de positions dans les rues autour de toi et te montre les parcours qui forment un dessin : un cœur, une étoile, un canard, une baleine, ou le prénom de ton choix.",
        "about": [
            "Tu choisis quoi dessiner (un cœur, un zizi, une étoile, des animaux, ou tout à la fois), où chercher, autour de toi ou dans n'importe quelle ville, et la distance maximale, de 5 km au marathon. L'appli scanne les rues et pose chaque dessin trouvé sur la carte, là où il se cache, du plus ressemblant au moins ressemblant.",
            "Le parcours suit de vraies rues praticables à pied, en boucle fermée : tu peux partir de n'importe quel point du tracé. Un geste et il part en fichier GPX vers ton appli de course ou ta montre, Komoot, Garmin Connect, Strava ou toute appli qui lit les GPX. Tu peux aussi le courir avec la carte de l'appli : tu te vois avancer sur le tracé, l'écran reste allumé. Une fois couru, il se range dans Mes parcours.",
            "Pas de compte : le calcul se fait sur ton téléphone, ta position n'est envoyée à personne pour le scan. Les rues viennent d'OpenStreetMap. Vérifie toujours le parcours avant de courir et respecte le code de la route.",
        ],
        "features": [
            "Des dessins cachés dans les rues autour de toi",
            "De 5 à 42 km, en boucle fermée, posés sur la carte",
            "Ton prénom ou un mot, écrit en courant",
            "Envoi en GPX vers Strava, Garmin, Komoot, ou suivi sur la carte",
            "Mes parcours : ceux que tu as courus et ceux à courir",
            "Le calcul se fait sur ton téléphone, sans compte",
            "En français et en anglais, avec un mode sombre",
        ],
        "faq": [
            ("Comment courir un parcours qui fait un dessin sur Strava ?", "Zigouigoui trouve dans les rues autour de toi des parcours qui forment un dessin, puis t'envoie le parcours en fichier GPX. Tu l'importes dans Strava, Garmin Connect ou Komoot, tu le suis en courant, et le dessin apparaît sur la carte de ta course."),
            ("Faut-il dessiner la forme soi-même ?", "Non. C'est l'inverse des applis de GPS art habituelles : Zigouigoui part de ton quartier, essaie des centaines de milliers de positions, de tailles et de rotations, et te montre les dessins qui marchent vraiment avec les rues."),
            ("Peut-on écrire un prénom en courant ?", "Oui. Tape un ou plusieurs prénoms : chaque lettre est calée sur les rues. Trois à cinq lettres se lisent bien à partir de 15 km."),
            ("Le parcours est-il sûr ?", "Il suit des voies praticables à pied d'OpenStreetMap, sans autoroutes ni voies privées. Ce tri réduit le risque sans le supprimer : vérifie toujours le parcours avant de partir et respecte le code de la route."),
        ],
        "keywords": "gps art course, parcours de course dessin, dessiner en courant, strava art, parcours en forme de cœur, écrire son prénom en courant, idée de parcours running, appli gps art iphone",
        "legal": "zigouigoui-legal",
    },
    {
        "slug": "cloche", "name": "Cloche", "id": "6847281335",
        "subtitle": "Carnet des restaurants étoilés",
        "title": "Cloche — Le carnet de tes restaurants étoilés (iPhone)",
        "description": "Cloche garde le souvenir de tes repas gastronomiques : plats en photo, vins, étoiles du jour, avec qui tu étais. Une carte, une cave, tes stats. Sans compte, sans pub.",
        "category": "LifestyleApplication", "store_cat": "Cuisine et boissons",
        "card": "Le carnet de tes grandes tables, plats, vins et étoiles",
        "lead": "Chaque repas gastronomique devient une belle fiche, comme une page de carnet de dégustation : les plats, les vins, les étoiles du restaurant ce jour-là, avec qui tu étais et ce qui t'a marqué.",
        "about": [
            "Au restaurant, Cloche te propose le nom des tables les plus proches : un geste et la fiche existe. Tu la complètes plus tard, tranquillement. Les plats en photo dans l'ordre du menu, le menu dégustation ou la carte, l'occasion, une note sur 10 et le prix par personne.",
            "Le vin a son vrai volet : photo de l'étiquette, domaine, appellation, millésime, note et accord mets-vins. Tous les vins goûtés se retrouvent dans ta cave. Tes restaurants s'affichent sur une carte avec leurs étoiles, et tes années se lisent en chiffres : tables, étoiles, villes, pays, et des repères comme ton premier trois étoiles.",
            "Pas de compte, pas de pub, pas de réseau social : ton carnet reste sur ton téléphone, et tu peux en exporter une sauvegarde complète. Tout est gratuit et sans limite ; Cloche Grand Cru, en achat unique, ajoute les statistiques détaillées, ton classement et les exports PDF mis en page comme un carnet.",
        ],
        "features": [
            "Une fiche en 30 secondes, avec le nom du restaurant proposé",
            "Les plats en photo, dans l'ordre du menu",
            "Les vins : étiquette, millésime, accord, et ta cave",
            "Tes restaurants étoilés sur une carte",
            "Tes années en chiffres : tables, étoiles, pays",
            "Sans compte ni pub, en français et en anglais",
        ],
        "faq": [
            ("Comment garder une trace des restaurants étoilés où j'ai mangé ?", "Avec Cloche, chaque repas devient une fiche : plats en photo, vins, étoiles du restaurant le jour de ta visite, avec qui tu étais. Tes tables s'affichent ensuite sur une carte et dans tes statistiques."),
            ("Cloche est-il un guide de restaurants ?", "Non. Cloche n'est ni un guide ni un classement public : c'est ton carnet personnel, il ne contient que les tables que tu as notées."),
            ("Mes données sont-elles partagées ?", "Non. Pas de compte ni de serveur : tes fiches et tes photos restent sur ton téléphone. La position sert uniquement à proposer le nom du restaurant quand tu ajoutes une table."),
            ("Cloche est-il gratuit ?", "Oui, sans limite de fiches. Cloche Grand Cru, en achat unique sans abonnement, débloque les statistiques détaillées, ton classement personnel et les exports PDF."),
        ],
        "keywords": "carnet de restaurants étoilés, journal gastronomique iphone, noter ses repas au restaurant, carnet de dégustation vin, souvenirs de repas gastronomiques, carte de mes restaurants, application gastronomie",
        "legal": "Cloche-legal",
    },
    {
        "slug": "bipradar", "name": "Bip Radar", "id": None, "live": False,
        "subtitle": "Le radar de jeu entre amis",
        "title": "Bip Radar — Le radar de tes jeux vidéo, en vrai (iPhone)",
        "description": "Bip Radar transforme les iPhone de tes amis en radars : cache-cache, chat, duel ou infection, chacun voit les autres à distance réelle grâce à la puce Ultra Wideband. Sans Internet, sans compte.",
        "category": "GameApplication", "store_cat": "Jeux",
        "card": "Cache-cache et chat avec un vrai radar, d'iPhone à iPhone",
        "lead": "Le radar des jeux vidéo, mais dans ton jardin. Chaque joueur a son iPhone en main ; la puce Ultra Wideband mesure la distance et la direction des autres au centimètre près, et l'écran les affiche comme sur un radar de console.",
        "about": [
            "Un joueur crée la partie, les autres la voient apparaître à côté d'eux et la rejoignent en un tap, ou avec un QR code. Jusqu'à 8 iPhone, sans Internet ni réseau : tout passe directement d'un téléphone à l'autre.",
            "Plusieurs modes : le Chat (celui qui est touché devient le chat), le Cache-cache radar (les chercheurs reçoivent un ping toutes les 15 secondes), le Duel à deux et, avec le Pack Opérations, l'Infection, la Balise à capturer et tes propres règles. Pour toucher quelqu'un, il faut rester à moins de 50 cm de lui pendant 2 secondes : le radar arbitre.",
            "Quand tu ne vois plus rien, passe en vue détecteur : un grand chiffre, des bips qui s'accélèrent et des vibrations qui montent à mesure qu'on approche. Un entraînement solo, contre des bots, permet de découvrir le jeu sans personne. Pas de compte, pas de pub : rien ne sort des téléphones.",
        ],
        "features": [
            "Un vrai radar : distance et direction des autres joueurs",
            "Chat, cache-cache radar et duel, gratuits",
            "Jusqu'à 8 joueurs, sans Internet ni Wi-Fi",
            "Vue détecteur avec bips et vibrations",
            "Le téléphone arbitre les touches, pas de triche",
            "Entraînement solo contre des bots",
        ],
        "faq": [
            ("Quels iPhone sont compatibles ?", "Il faut la puce Ultra Wideband : iPhone 11 ou plus récent, sauf les iPhone SE. Chaque joueur a besoin de son iPhone avec l'app."),
            ("Faut-il Internet pour jouer ?", "Non. Les iPhone se parlent directement entre eux, en Bluetooth et Wi-Fi local, même au fond d'un jardin ou d'une forêt."),
            ("À quelle distance le radar fonctionne-t-il ?", "Jusqu'à une dizaine de mètres en terrain dégagé, un peu moins à travers les murs. Le jeu est fait pour un jardin, une maison ou un parc."),
            ("Bip Radar est-il gratuit ?", "Oui : le Chat, le Cache-cache radar et le Duel sont gratuits. Le Pack Opérations, en achat unique, débloque l'Infection, la Balise et les règles personnalisées."),
        ],
        "keywords": "jeu cache-cache iphone, jeu de chat entre amis, radar uwb iphone, jeu en extérieur avec téléphone, jeu multijoueur sans internet, jeu d'anniversaire enfants iphone, laser game sans matériel",
        "legal": "BipRadar-legal",
    },
    {
        "slug": "cessio", "name": "Cessio", "id": "6846683150",
        "subtitle": "Entreprises à reprendre",
        "title": "Cessio — Entreprises à reprendre près de chez toi (iPhone)",
        "description": "Cessio repère chaque jour les entreprises mises en vente par un tribunal autour de chez toi, les trie par score et te dit qui contacter. Gratuit, sans compte.",
        "category": "BusinessApplication", "store_cat": "Économie et entreprise",
        "card": "Les entreprises mises en vente par le tribunal, près de chez toi",
        "lead": "Tu cherches une entreprise à reprendre, un atelier, un fonds, des machines ? Chaque jour, Cessio lit les annonces officielles du BODACC, garde les redressements et liquidations judiciaires autour de ta ville qui collent à ton profil, et les classe par intérêt.",
        "about": [
            "Tu choisis une ville, un rayon, des secteurs, un effectif et un chiffre d'affaires minimum. Le flux du jour ne montre que les procédures qui correspondent, avec les nouveautés depuis ta dernière visite bien en vue.",
            "Chaque entreprise a sa fiche : la procédure en cours et le tribunal, l'administrateur ou le liquidateur nommé dans l'annonce, les chiffres publiés sur les derniers exercices et la chronologie des annonces, avec le lien vers chaque source. Un score sur 100 combine rentabilité passée, taille, adéquation à ton profil, ancienneté et temps restant ; chaque critère est détaillé.",
            "Tu suis les dossiers qui t'intéressent, ou une entreprise saine (concurrent, fournisseur, cible). Tu notes la date limite de dépôt des offres, Cessio te prévient 7 jours avant. Pas de compte, pas de serveur, pas de pub : ton profil, tes suivis et tes notes restent sur ton téléphone. Les données viennent du BODACC et de l'annuaire des entreprises (Licence Ouverte Etalab 2.0).",
        ],
        "features": [
            "Le flux du jour des redressements et liquidations autour de ta ville",
            "Filtres par secteur, rayon, effectif et chiffre d'affaires",
            "Qui contacter : l'administrateur ou le liquidateur de l'annonce",
            "Un score sur 100, critère par critère, pour trier vite",
            "Chiffres publiés et chronologie BODACC, sources à l'appui",
            "Suivi, date limite des offres et alertes sur l'iPhone",
        ],
        "faq": [
            ("Où trouver les entreprises en liquidation ou en redressement près de chez moi ?", "Les jugements sont publiés au BODACC. Cessio les lit chaque jour, garde ceux de ta zone et de tes secteurs, et te les présente triés par intérêt."),
            ("Comment reprendre une entreprise en redressement judiciaire ?", "On dépose une offre de reprise auprès de l'administrateur judiciaire (ou du liquidateur), avant la date limite qu'il fixe. Cessio te dit qui il est et te rappelle la date ; la reprise elle-même se prépare avec un professionnel."),
            ("D'où viennent les données ?", "Du BODACC (DILA) et de l'annuaire des entreprises de l'État, sous Licence Ouverte. Cessio est indépendant de l'administration."),
            ("Cessio est-il gratuit ?", "Oui, sans compte et sans pub. Tout est calculé sur ton téléphone."),
        ],
        "keywords": "entreprise à reprendre, entreprise en liquidation judiciaire, redressement judiciaire liste, reprise entreprise tribunal, bodacc procédure collective, racheter une entreprise en difficulté, offre de reprise administrateur judiciaire",
        "legal": "cessio-legal",
    },
    {
        "slug": "huisclos", "name": "Huis Clos", "id": "6844752710",
        "subtitle": "Réunions transcrites en privé",
        "title": "Huis Clos — Transcrire tes réunions sans rien envoyer (iPhone)",
        "description": "Huis Clos enregistre tes réunions, les transcrit et sépare les voix, entièrement sur ton iPhone. Rien n'est envoyé. Copie le texte pour l'IA en un geste.",
        "category": "BusinessApplication", "store_cat": "Productivité",
        "card": "Tes réunions transcrites, sans que rien ne sorte de la pièce",
        "lead": "Tu poses ton iPhone sur la table, tu lances l'enregistrement, tu oublies. À la fin, Huis Clos te rend le texte de la réunion, découpé par voix, avec qui a dit quoi et à quel moment. Tout est calculé sur ton téléphone : ni l'audio ni le texte ne partent sur un serveur.",
        "about": [
            "L'enregistrement continue écran verrouillé et survit à un appel ou à une coupure. Pendant la réunion, un geste marque un moment important. À l'arrêt, la transcription d'Apple et un modèle de séparation des voix tournent sur l'appareil, puis le texte arrive en paragraphes, chacun attribué à une voix que tu nommes en un tap.",
            "Tu corriges un mot, tu changes la voix d'un paragraphe, tu fusionnes deux voix, tu réécoutes un passage. Puis « Copier pour l'IA » met la transcription dans le presse-papiers avec la consigne de ton choix (compte rendu, décisions et actions, résumé court), prête à coller dans Claude, ChatGPT ou Notes. Le mail, le partage et le fichier .txt sont là aussi.",
            "Sur un iPhone compatible Apple Intelligence, Huis Clos écrit aussi le résumé de la réunion, les décisions, les tâches avec leur responsable et la date de la prochaine réunion, toujours sans rien envoyer. Le panneau de statistiques montre qui a parlé, combien de temps, et les passages de désaccord ou d'enthousiasme repérés dans le texte. Tu retrouves tout ce qu'une personne a dit sur un sujet, dans toutes tes réunions.",
            "Pas de compte, pas de serveur, pas de pub. L'audio, le texte et les voix connues restent sur ton téléphone, hors des sauvegardes iCloud. Tu peux supprimer l'audio et garder le texte pour libérer de la place.",
        ],
        "features": [
            "Transcription et séparation des voix 100 % sur l'iPhone",
            "Résumé, décisions et tâches calculés sur l'iPhone",
            "Statistiques : temps de parole, mots, climat par personne",
            "Recherche par personne dans toutes tes réunions",
            "Catégories, lexique personnel, traduction sur l'appareil",
            "Verrou Face ID, « hors micro », import d'un fichier audio",
            "« Copier pour l'IA » ou partage par Messages, WhatsApp, Mail",
            "Tâches vers Rappels, prochaine réunion dans Calendrier",
        ],
        "faq": [
            ("Comment transcrire une réunion sans envoyer l'audio dans le cloud ?", "Huis Clos transcrit sur ton iPhone avec la reconnaissance vocale intégrée d'Apple et sépare les voix avec un modèle local. Aucun audio ni texte n'est envoyé à un serveur."),
            ("Huis Clos fonctionne-t-il sans connexion ?", "Oui, une fois les modèles téléchargés au premier lancement. Ensuite tout se fait hors ligne, même en avion."),
            ("Comment faire un compte rendu de réunion avec l'IA ?", "Ouvre la réunion, touche « Copier pour l'IA » : le texte part dans le presse-papiers avec la consigne choisie. Colle-le dans ton assistant, c'est toi qui décides lequel."),
            ("Faut-il prévenir les participants ?", "Oui. Huis Clos te le rappelle avant chaque enregistrement : enregistrer quelqu'un sans son accord est interdit."),
        ],
        "keywords": "transcription réunion iphone, transcrire réunion sans cloud, compte rendu réunion ia, enregistrer réunion iphone, dictaphone transcription hors ligne, qui a dit quoi réunion, transcription locale privée",
        "legal": "Huis-Clos-legal",
    },
    {
        "slug": "sofar", "name": "So Far", "id": "6841194966",
        "subtitle": "Cumuls de pas, km et sommeil",
        "title": "So Far — Tes pas, km et sommeil depuis toujours (iPhone)",
        "description": "So Far additionne tout ce qu'Apple Santé a enregistré depuis le premier jour : km marchés, pas, sommeil, battements, en cumuls et comparaisons. Gratuit.",
        "category": "HealthApplication", "store_cat": "Forme et santé",
        "card": "Tout ce que ton corps a fait depuis toujours",
        "lead": "Jusqu'ici, tu as marché combien de kilomètres ? Dormi combien d'années ? Grimpé combien d'Everest ? So Far additionne tout ce qu'Apple Santé a enregistré depuis le premier jour, et te le raconte en chiffres qui parlent. Aucune saisie : tu ouvres, tu découvres.",
        "about": [
            "Distance à pied et en courant, pas, étages, sommeil (le temps endormi, pas le temps au lit), battements de cœur estimés, énergie active, temps de sport et son au casque : chaque compteur remonte jusqu'à ta première donnée, et la distance avance sur une route vers la Lune.",
            "Les chiffres deviennent des comparaisons qui changent à chaque ouverture : des tours de la Terre, des Everest, des pizzas ou des Boléro de Ravel. Tes records (meilleure journée, plus longue nuit, plus grande série) et une quarantaine de jalons, de Paris–Marseille à la Lune, se partagent en images soignées.",
            "So Far lit Apple Santé, n'y écrit jamais, et tes données de santé ne quittent jamais ton téléphone : pas de compte, pas de serveur, jamais dans iCloud. Ce n'est pas un dispositif médical : des cumuls et des comparaisons, jamais de conseils.",
        ],
        "features": [
            "Tes cumuls depuis le premier jour : km, pas, étages, sommeil, cœur",
            "Ta route vers la Lune, à pied, depuis ta première donnée",
            "Des comparaisons renouvelées à chaque ouverture, en huit packs",
            "Records, séries et une quarantaine de jalons à franchir",
            "Widgets écran d'accueil et images à partager",
            "Lecture seule d'Apple Santé, rien ne quitte ton téléphone",
        ],
        "faq": [
            ("Combien de kilomètres ai-je marché dans ma vie ?", "So Far additionne la distance à pied et en courant enregistrée par ton iPhone et ta montre dans Apple Santé, depuis la toute première donnée, souvent plusieurs années en arrière."),
            ("D'où viennent les chiffres ?", "D'Apple Santé, en lecture seule. Le sommeil et la fréquence cardiaque viennent surtout d'une montre ; quand ces données sont trop rares, So Far masque le compteur, et tu peux l'afficher quand même."),
            ("Mes données de santé sont-elles envoyées quelque part ?", "Non. Tout est calculé sur ton téléphone : pas de compte, pas de serveur, jamais dans iCloud."),
            ("So Far est-il gratuit ?", "Oui, et sans pub pour l'instant. Si une petite bannière arrive un jour, elle ne s'affichera jamais sur tes cumuls et ne recevra aucune donnée de santé."),
        ],
        "keywords": "combien de km ai-je marché, nombre de pas total, cumul pas vie, statistiques apple santé, podomètre total, distance terre lune à pied, temps de sommeil total",
        "legal": "So-Far-legal",
    },
    {
        "slug": "tchakdarts", "name": "Tchak Darts", "id": "6837669349",
        "subtitle": "Compteur de points + écran TV",
        "title": "Tchak Darts — Compteur de points fléchettes, Cricket et 501 (iPhone)",
        "description": "Tchak Darts compte les points de tes parties de fléchettes : Cricket, 301, 501, Killer, Shanghai. Partie en direct sur la télé, stats par joueur. Gratuit.",
        "category": "SportsApplication", "store_cat": "Sports",
        "card": "Le compteur de fléchettes, avec la partie sur la télé",
        "lead": "Tu tapes les touches, Tchak Darts s'occupe du reste : il connaît l'ordre des joueurs, passe le tour tout seul après 3 fléchettes, et ne te coupe jamais avec une pub en pleine partie. À la maison ou au bar, de 1 à 8 joueurs.",
        "about": [
            "Cricket et Cricket cut-throat, 301, 501 et 701 avec entrée et sortie simple ou double et le finish proposé dès 170, mais aussi Killer, Shanghai, Tour de l'horloge et Score max. La saisie s'adapte à ta façon de jouer : une touche par fléchette, la volée entière en un seul total, ou un tap sur le dessin de la cible. Une erreur ? Annule, ou corrige n'importe quelle volée dans le journal.",
            "Ouvre la page TV sur une télé connectée, un ordinateur ou une tablette, scanne le QR code : la partie s'affiche en grand, en direct, et les copains peuvent la suivre sur leur téléphone. En fin de soirée, le classement et un récap à partager ; au fil des parties, l'historique et les stats de chaque joueur : moyenne, MPR, % de finish, records, face-à-face.",
            "Pas de compte : tes joueurs, tes parties et tes stats restent sur ton téléphone. Des annonces vocales commentent les volées, et tu peux même enregistrer ta propre voix.",
        ],
        "features": [
            "Cricket, 301, 501, 701, Killer, Shanghai, Tour de l'horloge, Score max",
            "De 1 à 8 joueurs, le tour passe tout seul après 3 fléchettes",
            "Saisie par fléchette, par total de volée ou sur la cible",
            "La partie en direct sur la télé, via un QR code",
            "Stats par joueur : moyenne, MPR, % de finish, face-à-face",
            "Sans compte, et jamais de pub en pleine partie",
        ],
        "faq": [
            ("Comment compter les points au Cricket ?", "Chaque joueur doit fermer le 15 au 20 et le bull en touchant trois fois chaque numéro (un double compte deux, un triple trois). Une fois un numéro fermé, il rapporte des points tant que l'adversaire ne l'a pas fermé. Tchak Darts tient les marques et le score pour toi."),
            ("Comment afficher la partie sur la télé ?", "Ouvre la page TV dans le navigateur d'une télé connectée, d'un ordinateur ou d'une tablette, puis scanne son QR code avec l'app : la partie s'affiche en direct."),
            ("L'app propose-t-elle le finish au 501 ?", "Oui, dès 170 points restants, en sortie simple ou double."),
            ("Tchak Darts est-il gratuit ?", "Oui. Une bannière reste en bas de l'écran, hors de la zone de saisie, et aucune pub n'interrompt une partie. Un achat unique, Tchak Premium, retire la bannière et débloque tout."),
        ],
        "keywords": "compteur fléchettes, application fléchettes, score cricket fléchettes, compteur 501, règles cricket fléchettes, jeu de fléchettes entre amis, killer fléchettes",
        "legal": "TchakDarts-legal",
    },
    {
        "slug": "objectifj", "name": "Objectif J", "id": "6840433115",
        "subtitle": "Ton plan jusqu'au jour J",
        "title": "Objectif J — Ton plan sport et santé jusqu'au jour J (iPhone)",
        "description": "Objectif J trace ton plan jusqu'au jour J : course, vélo, poids, pas. Courbe prévue, courbe réelle lue dans Apple Santé, stats et conseils. Sans pub. Gratuit.",
        "category": "HealthApplication", "store_cat": "Forme et santé",
        "card": "Ton objectif sport ou santé face à son jour J",
        "lead": "Un semi-marathon dans 4 mois, 8 kilos à perdre d'ici l'été, 8 000 pas chaque jour : Objectif J trace le chemin jusqu'à ton jour J et te montre, semaine après semaine, si tu es dans les temps.",
        "about": [
            "Choisis un modèle, une cible et une date. Objectif J dessine la courbe prévue, puis ta courbe réelle par-dessus : tu vois tout de suite si tu es en avance ou en retard, de combien, et où tu arriveras au jour J à ton rythme actuel. Si tu as pris du retard, une courbe ajustée repart de ton niveau d'aujourd'hui et te dit quoi faire la semaine prochaine.",
            "Six modèles couvrent l'essentiel : course (10 km, semi, marathon, avec un plan par phases), vélo, natation, poids, pas (moyenne ou minimum chaque jour, avec séries) et forme (fréquence cardiaque au repos ou VO2max). Tes séances, pesées, pas et ta fréquence cardiaque arrivent tout seuls depuis Apple Santé, alimenté par ta montre, Strava ou ta balance.",
            "Des statistiques de coach (km par semaine, allure, charge d'entraînement, zones cardiaques, tendance du poids), un conseil pour la semaine, des alertes quand le volume monte trop vite et une estimation de ton temps de course. Tout reste sur ton téléphone : pas de compte, pas de serveur, pas de publicité.",
        ],
        "features": [
            "Courbe prévue, courbe réelle et projection au jour J",
            "Course, vélo, natation, poids, pas et forme, plusieurs objectifs en parallèle",
            "Séances, poids, pas et fréquence cardiaque lus dans Apple Santé",
            "Stats de coach : charge, allures, zones cardiaques, tendances",
            "Conseil de la semaine, alertes et estimation de ton temps de course",
            "Widget, bilan du dimanche soir et carte à partager ; 100 % local, sans pub",
        ],
        "faq": [
            ("Objectif J remplace-t-il Strava ou ma montre ?", "Non. Il lit les séances qu'ils enregistrent dans Apple Santé et les replace face à ta date d'objectif, avec des statistiques et des conseils."),
            ("Que se passe-t-il si je prends du retard ?", "Une courbe ajustée repart de ton niveau d'aujourd'hui, sans changer ni la cible ni la date, et te dit quoi faire la semaine prochaine."),
            ("Mes données de santé sont-elles envoyées quelque part ?", "Non. L'accès à Apple Santé est en lecture seule et rien ne quitte ton téléphone : pas de compte, pas de serveur, pas de publicité, rien dans iCloud."),
            ("Objectif J est-il gratuit ?", "Oui, gratuit, sans publicité et sans achat intégré."),
        ],
        "keywords": "objectif marathon, plan semi-marathon, suivi objectif sportif, compte à rebours course, objectif poids, objectif pas par jour, apple santé, préparation marathon débutant",
        "legal": "ObjectifJ-legal",
    },
    {
        "slug": "ploufboat", "name": "PloufBoat", "id": "6835605650",
        "subtitle": "Bataille navale entre amis",
        "title": "PloufBoat — Bataille navale entre amis, sans Internet (iPhone)",
        "description": "PloufBoat : la bataille navale qui se joue autour de la table, jusqu'à 8 iPhone, sans Internet ni compte. Mode solo, défi du jour. Gratuit.",
        "category": "GameApplication", "store_cat": "Jeux",
        "card": "La bataille navale autour de la table, sans Internet",
        "lead": "Chacun sur son iPhone, tous dans la même pièce : l'hôte crée la partie, les autres scannent son QR code, et la bataille commence. Pas besoin d'Internet, ni de compte.",
        "about": [
            "À deux, c'est le duel classique, tour par tour. À trois ou plus, la partie devient une mêlée : choisis ta cible parmi les flottes adverses, ou joue en mode « Tout le monde », où chaque tir frappe la même case sur toutes les grilles. En mode simultané, tout le monde tire en même temps et les tirs sont révélés ensemble.",
            "Les téléphones se trouvent tout seuls, en Bluetooth et en Wi-Fi local : parfait en vacances, dans le train ou au camping. Seul, affronte l'ordinateur sur trois niveaux, ou tente le défi du jour : une flotte cachée, la même pour tout le monde, à couler en un minimum de tirs.",
        ],
        "features": [
            "2 à 8 joueurs sur des iPhone proches, sans Internet",
            "On rejoint la partie en scannant le QR code de l'hôte",
            "Tour par tour ou tirs simultanés, cible au choix ou tout le monde",
            "Défi du jour : la même flotte pour tous, avec série et partage du score",
            "Seul contre l'ordinateur : trois niveaux",
            "Score de la soirée et revanche en un tap",
        ],
        "faq": [
            ("Faut-il Internet pour jouer à plusieurs ?", "Non. Les iPhone se connectent directement entre eux, en Bluetooth et en Wi-Fi local. Il suffit d'être dans la même pièce."),
            ("Combien de joueurs peuvent jouer ensemble ?", "De 2 à 8, chacun sur son iPhone. L'hôte crée la partie et les autres scannent son QR code."),
            ("Peut-on jouer seul ?", "Oui : contre l'ordinateur, sur trois niveaux, ou avec le défi du jour, une flotte à couler en un minimum de tirs."),
            ("PloufBoat est-il gratuit ?", "Oui. L'app est gratuite, avec une bannière sur l'écran d'accueil et une publicité de temps en temps entre deux parties. Pas de compte."),
        ],
        "keywords": "bataille navale, jeu bataille navale iPhone, bataille navale multijoueur, jeu entre amis sans internet, jeu de soirée, touché coulé",
        "legal": "PloufBoat-legal",
    },
    {
        "slug": "doneso", "name": "Doneso", "id": "6835148086",
        "subtitle": "Liste de tâches et widget",
        "title": "Doneso — Liste de tâches simple, avec un widget cochable (iPhone)",
        "description": "Doneso : une liste de tâches ultra simple, rangée par sections, qu'on coche d'un swipe ou directement depuis le widget de l'écran d'accueil. Gratuit, sans compte.",
        "category": "ProductivityApplication", "store_cat": "Productivité",
        "card": "Ta liste de tâches, cochable depuis le widget",
        "lead": "Tout ce qui est affiché est à faire, et tu l'enlèves au fur et à mesure. Aussi rapide qu'un bout de papier, avec le plaisir de cocher en plus.",
        "about": [
            "Doneso ne te demande pas de planifier ta journée. Tu notes tes tâches au fil de l'eau, rangées par sections (Travail, Bricolage, Perso, ou les tiennes), et tu les fais disparaître une à une : un swipe vers la droite pour cocher, vers la gauche pour supprimer.",
            "Le widget de l'écran d'accueil montre ta liste à chaque déverrouillage, et tu peux cocher une tâche directement dessus, sans ouvrir l'app. L'onglet Bilan te montre, sans pression, ce que tu as bouclé cette semaine, ta série de jours et les tâches qui traînent.",
        ],
        "features": [
            "Saisie instantanée : le champ d'ajout est toujours en bas de l'écran",
            "Sections avec couleurs, ordre réglable par glisser",
            "Swipe pour cocher ou supprimer, appui long pour réordonner",
            "Widget d'écran d'accueil cochable sans ouvrir l'app (iOS 17+)",
            "Bilan : tâches faites sur 7 jours, série avec joker, délai moyen",
            "Pas de compte, pas de serveur : tout reste sur ton téléphone",
        ],
        "faq": [
            ("Peut-on cocher une tâche depuis le widget ?", "Oui, à partir d'iOS 17 : touche le rond d'une tâche dans le widget, elle est cochée sans ouvrir l'app. L'app enregistre l'heure du tap."),
            ("Doneso gère-t-il les dates d'échéance et les rappels ?", "Non, volontairement : pas de planning ni de notifications. L'ordre de ta liste suffit, c'est ce qui la garde rapide."),
            ("Doneso est-il gratuit ?", "Oui. Une seule petite bannière publicitaire, dans les Réglages uniquement, jamais sur la liste ni dans le widget."),
            ("Mes tâches sont-elles envoyées sur un serveur ?", "Non. Pas de compte ni de synchronisation : tes tâches restent sur ton téléphone."),
        ],
        "keywords": "liste de tâches, todo, to-do list, checklist, widget tâches iPhone, pense-bête, liste de choses à faire",
        "legal": "Doneso-legal",
    },
    {
        "slug": "countedtime", "name": "CountedTime", "id": "6832680999",
        "subtitle": "Ta vie en semaines, en widget",
        "title": "CountedTime — Ta vie en semaines : le temps qui reste, en widget (iPhone)",
        "description": "CountedTime montre ta vie en semaines et le temps qui te reste selon l'espérance de vie de ton pays : grille des semaines, sablier, widget en direct sur l'écran verrouillé. Gratuit, sans compte.",
        "category": "LifestyleApplication", "store_cat": "Style de vie",
        "card": "Ta vie en semaines, en widget",
        "lead": "Ce n'est pas un compte à rebours de la fin. C'est un rappel de tout ce qui reste : ta vie en semaines, et le temps devant toi, d'un coup d'œil.",
        "about": [
            "Entre ta date de naissance et ton pays : CountedTime estime une espérance de vie moyenne (données Banque mondiale / ONU) et te montre le temps qui reste de six façons : une grille d'une case par semaine, un compteur en années, jours ou secondes, tes anniversaires à venir, un sablier, la courbe de ta vie et une phrase pour chaque semaine.",
            "Le widget affiche les jours et les secondes qui défilent en direct sur l'écran verrouillé, l'écran d'accueil ou en mode En veille. Ajoute aussi tes proches : CountedTime estime combien de visites il vous reste et te propose de les appeler tout de suite.",
            "Une moyenne de population, pas une prédiction : CountedTime ne dit pas combien de temps tu vivras, il t'aide à ne pas oublier que ce temps est précieux.",
        ],
        "features": [
            "Ta vie en semaines : une case par semaine, celle d'aujourd'hui pulse",
            "Le temps qui reste en années, jours, heures ou secondes",
            "Widget en direct : écran verrouillé, écran d'accueil, mode En veille",
            "Une phrase de la semaine, nouvelle chaque lundi",
            "Tes proches : les visites qu'il vous reste, et un raccourci pour les appeler",
            "Pas de compte, pas de serveur : tout reste sur ton téléphone",
        ],
        "faq": [
            ("Comment CountedTime calcule-t-il le temps qui reste ?", "À partir de ta date de naissance et de l'espérance de vie moyenne de ton pays (et de ton sexe si tu le précises), d'après les données 2024 de la Banque mondiale et de l'ONU. Tu peux aussi saisir ta propre valeur."),
            ("Est-ce une prédiction de ma mort ?", "Non. C'est une moyenne de population, pas une prédiction individuelle : l'idée est de rendre le temps visible, pas de faire peur."),
            ("CountedTime est-il gratuit ?", "Oui. Une seule petite bannière publicitaire, dans les Réglages uniquement, permet à l'app de rester gratuite."),
            ("Mes données sont-elles envoyées ?", "Non. Pas de compte ni de serveur : ta date de naissance et tes proches restent sur ton téléphone."),
        ],
        "keywords": "vie en semaines, quatre mille semaines, memento mori, espérance de vie, compte à rebours de vie, widget temps qui reste, life in weeks",
        "legal": "CountedTime-legal",
    },
    {
        "slug": "souffly", "name": "Souffly", "id": "6804810131",
        "subtitle": "Bougies & cotillons de fête",
        "title": "Souffly — Souffle sur des bougies d'anniversaire virtuelles (iPhone)",
        "description": "Souffly : souffle dans le micro de ton iPhone pour éteindre des bougies d'anniversaire, dérouler un sifflet de fête ou faire tourner un moulin à vent. Gratuit, sans compte.",
        "category": "EntertainmentApplication", "store_cat": "Divertissement",
        "card": "Souffle sur des bougies d'anniversaire",
        "lead": "Des bougies d'anniversaire, un sifflet de fête et un moulin à vent qui réagissent à ton souffle, en temps réel, grâce au micro de ton iPhone.",
        "about": [
            "Pas de gâteau sous la main, un anniversaire à distance, ou juste envie d'amuser les enfants ? Souffly transforme ton téléphone en accessoire de fête : allume les bougies, souffle fort… et regarde-les s'éteindre une à une.",
            "Choisis le nombre de bougies, ajoute une photo, puis partage le moment sur Messages, WhatsApp ou Instagram. Le sifflet de fête (la « langue de belle-mère ») se déroule quand tu souffles, et le moulin à vent tourne avec une vraie inertie.",
        ],
        "features": [
            "Bougies d'anniversaire virtuelles : nombre réglable, photo personnalisée",
            "Sifflet de fête qui se déroule à chaque souffle",
            "Moulin à vent à six pales avec inertie réaliste",
            "Détection du souffle en temps réel via le micro",
            "Partage en un tap sur Messages, WhatsApp, Instagram",
            "Aucun compte, rien n'est envoyé sur un serveur",
        ],
        "faq": [
            ("Comment éteindre les bougies dans Souffly ?", "Il suffit de souffler vers le micro de l'iPhone, comme sur un vrai gâteau. Plus le souffle est fort, plus les flammes vacillent et s'éteignent vite."),
            ("Souffly est-il gratuit ?", "Oui. L'app est gratuite ; le sifflet et le moulin se débloquent définitivement après une courte publicité."),
            ("Le son du micro est-il enregistré ?", "Non. Le micro sert uniquement à mesurer l'intensité du souffle sur l'appareil ; aucun son n'est enregistré ni envoyé."),
        ],
        "keywords": "bougies d'anniversaire virtuelles, souffler bougie application, gâteau d'anniversaire iPhone, sifflet de fête, langue de belle-mère, moulin à vent",
        "legal": "Souffly-legal",
    },
    {
        "slug": "meuhbox", "name": "MeuhBox", "id": "6820679499",
        "subtitle": "Retourne ton tél, il meugle !",
        "title": "MeuhBox — La boîte à meuh dans ton iPhone : retourne-le, il meugle",
        "description": "MeuhBox transforme ton iPhone en boîte à meuh : retourne-le et il meugle. 16 boîtes à collectionner, de la vache de Paris au mouton des alpages. Gratuit.",
        "category": "EntertainmentApplication", "store_cat": "Divertissement",
        "card": "Retourne ton téléphone, il meugle",
        "lead": "Le jouet de notre enfance, version iPhone : retourne ton téléphone comme une boîte à meuh… et il meugle.",
        "about": [
            "MeuhBox reproduit le geste de la boîte à meuh : retourne ton iPhone… et il meugle. Le capteur de mouvement fait tout, il n'y a aucun bouton à presser.",
            "Collectionne 16 boîtes illustrées venues du monde entier, de la vache de Paris au bêlement des alpages, chacune avec son animal, son décor et son « accent ». Certains sons sont de vrais enregistrements.",
        ],
        "features": [
            "Retourne le téléphone pour faire meugler la boîte",
            "16 boîtes illustrées à collectionner",
            "Sons réels pour certains animaux",
            "Fonctionne même en mode silencieux, avec vibration",
            "Sensibilité du retournement réglable",
            "La boîte de Paris est offerte, les autres se débloquent avec une vidéo",
        ],
        "faq": [
            ("Comment fonctionne MeuhBox ?", "Retourne ton iPhone comme une vraie boîte à meuh : l'accéléromètre détecte le mouvement et la boîte meugle."),
            ("MeuhBox est-elle gratuite ?", "Oui. La boîte de Paris est disponible immédiatement, les autres se débloquent en regardant une courte vidéo."),
            ("Faut-il créer un compte ?", "Non, aucun compte n'est nécessaire."),
        ],
        "keywords": "boîte à meuh, boite a meuh application, meuh iPhone, jouet vache, son de vache, retourner téléphone",
        "legal": "meuhbox-legal",
    },
    {
        "slug": "phoneopener", "name": "PhoneOpener", "id": "6807761733",
        "subtitle": "Fais sauter des capsules !",
        "title": "PhoneOpener — Décapsuleur virtuel : fais sauter des capsules (iPhone)",
        "description": "PhoneOpener : tire le décapsuleur, fais sauter des capsules et complète ta collection de 24 modèles. Jeu gratuit pour iPhone, sans achat ni abonnement.",
        "category": "GameApplication", "store_cat": "Divertissement",
        "card": "Décapsule et collectionne",
        "lead": "Tire le décapsuleur, fais sauter la capsule… et complète ta collection de 24 modèles.",
        "about": [
            "PhoneOpener est un petit jeu de décapsulage : glisse le doigt pour tirer le décapsuleur et fais sauter des capsules de bouteille. Chaque capsule rejoint ta collection, des plus courantes aux plus rares.",
            "Monte dans les six rangs, consulte tes statistiques et partage tes trouvailles sur WhatsApp ou par SMS. Sept décapsuleurs différents sont à débloquer.",
            "Les bouteilles et capsules sont virtuelles : n'utilise jamais ton téléphone pour ouvrir une vraie bouteille.",
        ],
        "features": [
            "24 capsules à collectionner, dont des rares",
            "6 rangs à gravir",
            "7 décapsuleurs à débloquer",
            "Écran de collection avec statistiques",
            "Partage sur WhatsApp ou par SMS",
            "Aucun achat, aucun abonnement",
        ],
        "faq": [
            ("PhoneOpener ouvre-t-il de vraies bouteilles ?", "Non. Tout est virtuel : c'est un jeu de collection. N'utilise jamais ton téléphone comme décapsuleur."),
            ("Combien y a-t-il de capsules ?", "24 capsules, réparties de la plus commune à la plus rare."),
        ],
        "keywords": "décapsuleur, capsule de bouteille, jeu de collection, décapsuleur virtuel, collection de capsules",
        "legal": "PhoneOpener-legal",
    },
    {
        "slug": "tiltboat", "name": "TiltBoat", "id": "6796813347",
        "subtitle": "Ton bateau qui tangue au tilt",
        "title": "TiltBoat — Incline ton iPhone et fais tanguer ton bateau",
        "description": "TiltBoat, jouet relaxant pour iPhone et iPad : incline le téléphone pour faire tanguer ton bateau. Débloque voiliers, équipage, baleines et tempêtes. Gratuit.",
        "category": "GameApplication", "store_cat": "Simulation",
        "card": "Ton bateau qui tangue au tilt",
        "lead": "Incline ton téléphone et regarde ton bateau tanguer sur la mer, comme une maquette que tu tiendrais entre tes mains.",
        "about": [
            "TiltBoat est un petit jouet numérique pour se détendre. Grâce aux capteurs de mouvement, chaque inclinaison fait vraiment bouger le bateau : pas de bouton, pas d'objectif, juste toi et la mer. Un pavé tactile permet aussi de simuler l'inclinaison du bout du doigt.",
            "Du petit radeau au paquebot, en passant par le voilier, la barque ou le sous-marin : débloque ta flotte, ajoute un équipage (matelot, bouée canard, sirène…), de la faune (tortue, baleine, requin) et change la météo (tempête, neige, arc-en-ciel).",
        ],
        "features": [
            "Contrôle par inclinaison (gyroscope) ou pavé tactile",
            "Une flotte de bateaux à débloquer",
            "Équipage, faune marine et météo personnalisables",
            "Bonus quotidien de pièces, sans pression",
            "iPhone et iPad, en français, anglais et espagnol",
            "Aucun compte, aucune donnée envoyée",
        ],
        "faq": [
            ("TiltBoat est-il un jeu ?", "C'est plutôt un jouet relaxant : il n'y a ni score ni objectif, on incline le téléphone et on regarde le bateau réagir."),
            ("Faut-il payer pour débloquer les bateaux ?", "Non : les pièces se gagnent avec le bonus quotidien ou en regardant une publicité facultative."),
        ],
        "keywords": "jeu bateau, jouet relaxant, inclinaison téléphone, gyroscope, voilier, mer, tempête, application anti-stress",
        "legal": "tiltboat-legal",
    },
    {
        "slug": "weave", "name": "Weave", "id": "6807174206",
        "subtitle": "Esquive le trafic à moto",
        "title": "Weave — Jeu de moto arcade : esquive le trafic (iPhone)",
        "description": "Weave, jeu d'arcade gratuit pour iPhone : ta moto file sur une route à deux voies, esquive voitures, nids-de-poule et flaques d'huile. Un seul geste, vitesse croissante.",
        "category": "GameApplication", "store_cat": "Jeux · Action",
        "card": "Esquive le trafic à moto",
        "lead": "Ta moto avance toute seule : à toi de basculer à gauche ou à droite pour esquiver le trafic, de plus en plus vite.",
        "about": [
            "Weave est un jeu d'arcade en vue du dessus. Sur une route à deux voies, esquive voitures, nids-de-poule et flaques d'huile d'un simple tap ou swipe. La vitesse ne fait qu'augmenter : combien de mètres tiendras-tu ?",
            "Style flat design coloré, prise en main immédiate, une seconde chance par partie, et de l'équipement cosmétique à débloquer gratuitement : moto, blouson, casque, traînée de vitesse.",
        ],
        "features": [
            "Un seul geste : gauche ou droite",
            "Difficulté et vitesse qui augmentent avec la distance",
            "Record affiché sur l'écran d'accueil et partageable",
            "Une seconde chance par partie",
            "Motos, blousons et casques à débloquer gratuitement",
            "Aucun compte, aucune donnée collectée",
        ],
        "faq": [
            ("Weave est-il gratuit ?", "Oui, entièrement. Les éléments cosmétiques se débloquent en regardant des publicités facultatives."),
            ("Peut-on jouer hors connexion ?", "Oui, la partie fonctionne sans connexion."),
        ],
        "keywords": "jeu de moto, jeu arcade, esquiver voitures, jeu de course, jeu simple, endless runner",
        "legal": "Weave-legal",
    },
    {
        "slug": "cornall", "name": "CornAll", "id": "6805999212",
        "subtitle": "Comptage cornhole & tournois",
        "title": "CornAll — Compteur de points cornhole et tournois (iPhone)",
        "description": "CornAll compte les points de cornhole en solo, duo ou mêlée et gère des tournois de 3 à 8 joueurs sur plusieurs planches. Historique, stats, hors ligne. Gratuit.",
        "category": "SportsApplication", "store_cat": "Sports",
        "card": "Compteur de points cornhole & tournois",
        "lead": "Le compteur de points pour le cornhole : solo, duo ou mêlée, et un vrai mode tournoi sur plusieurs planches.",
        "about": [
            "Fini le calcul de tête et les disputes sur le score : CornAll applique les règles du cornhole (sac sur la planche, sac dans le trou, annulation des points) et affiche le score de chaque manche.",
            "Organise un tournoi de 3 à 8 joueurs sur plusieurs planches en parallèle, retrouve l'historique de tes parties et tes statistiques, puis partage la carte de résultat avec les joueurs.",
        ],
        "features": [
            "Six formats de partie : solo, duo, mêlée…",
            "Mode tournoi de 3 à 8 joueurs, multi-planches",
            "Historique des parties et statistiques",
            "Export et import de l'historique",
            "Carte de résultat à partager",
            "Hors ligne, sans compte, thème clair ou sombre",
        ],
        "faq": [
            ("Comment compter les points au cornhole ?", "Un sac sur la planche vaut 1 point, un sac dans le trou vaut 3 points, et les points des deux équipes s'annulent à chaque manche. CornAll fait ce calcul pour toi."),
            ("CornAll gère-t-il les tournois ?", "Oui, de 3 à 8 joueurs, avec plusieurs planches en parallèle."),
            ("Faut-il une connexion Internet ?", "Non, l'app fonctionne entièrement hors ligne."),
        ],
        "keywords": "cornhole, compteur de points cornhole, règles cornhole, tournoi cornhole, score cornhole, jeu de sacs",
        "legal": "Cornall-legal",
    },
    {
        "slug": "bonnedatemeteo", "name": "BonneDateMétéo", "id": "6809931304",
        "subtitle": "Météo historique événements",
        "title": "BonneDateMétéo — Choisir la date de son mariage selon la météo historique",
        "description": "Mariage, anniversaire, festival en extérieur : BonneDateMétéo analyse 20 ans de météo réelle pour trouver le jour le plus sûr, même un an à l'avance. Gratuit, sans compte.",
        "category": "WeatherApplication", "store_cat": "Météo",
        "card": "Choisir sa date selon la météo historique",
        "lead": "Mariage, anniversaire, fête en plein air : choisis la date qui a le plus de chances d'être ensoleillée, grâce à 20 ans d'historique météo.",
        "about": [
            "Personne ne peut prévoir la météo d'un 15 juin un an à l'avance. Mais on peut savoir que, ces quinze dernières années, il a fait beau ce jour-là 12 fois sur 15 à cet endroit. C'est exactement ce que montre BonneDateMétéo.",
            "Indique un lieu et une période : l'app consulte 20 ans de données réelles (pluie, température, vent) et colore chaque jour en vert, orange ou rouge selon la proportion d'années où tes critères ont été respectés. À l'approche de la date, la vraie prévision prend le relais.",
        ],
        "features": [
            "20 ans de données météo réelles par lieu",
            "Calendrier vert / orange / rouge jour par jour",
            "Profils Standard, Tolérant, Exigeant ou critères sur mesure",
            "Prévision réelle affichée à moins de 15 jours",
            "Rappels automatiques avant l'événement",
            "Rapport partageable avec le wedding planner ou les invités",
        ],
        "faq": [
            ("Comment choisir la date d'un mariage en fonction de la météo ?", "Les prévisions ne vont pas au-delà de 15 jours. Pour une date lointaine, le plus fiable est de regarder la météo réelle de ce jour sur les années passées : c'est ce que calcule BonneDateMétéo sur 20 ans."),
            ("BonneDateMétéo prédit-elle la météo ?", "Non. Elle affiche des statistiques historiques, puis la vraie prévision quand la date est à moins de 15 jours."),
            ("Mes données sont-elles envoyées ?", "Non, aucun compte n'est nécessaire et tes événements restent sur ton téléphone."),
        ],
        "keywords": "météo mariage, choisir date mariage, météo historique, statistiques météo, quel jour fera beau, fête en extérieur",
        "legal": "bonnedatemeteo-legal",
    },
    {
        "slug": "countit", "name": "CountIt", "id": "6790743817",
        "play": "app.countit.mobile",
        "subtitle": "Carnet intime & prévention",
        "title": "CountIt — Carnet intime privé et chiffré, santé sexuelle et prévention",
        "description": "CountIt, carnet intime 100 % local et chiffré : note tes rencontres sans jugement, suis tes statistiques et garde les bons réflexes de prévention IST/VIH. iPhone et Android.",
        "category": "LifestyleApplication", "store_cat": "Style de vie",
        "card": "Carnet intime privé & prévention",
        "lead": "Le carnet privé et chiffré pour garder une trace de tes rencontres, sans jugement, sans cloud, avec la prévention intégrée.",
        "about": [
            "CountIt n'est pas un réseau social : pas de profil, pas de fil, pas de swipe. Juste un carnet où noter chaque rencontre en quelques secondes, avec ton ressenti, la protection utilisée et une note libre.",
            "Toutes les données restent sur ton téléphone, chiffrées avec une clé dérivée de ton mot de passe, et se déverrouillent avec Face ID ou l'empreinte digitale. Un onglet prévention rappelle les bons réflexes (dépistage IST/VIH, PEP) et des ressources fiables.",
        ],
        "features": [
            "Données 100 % locales et chiffrées, sans cloud",
            "Déverrouillage Face ID / empreinte digitale",
            "Statistiques et graphique d'activité",
            "Badges qui récompensent la régularité et la prévention",
            "Onglet prévention IST/VIH avec ressources fiables",
            "Export, import et suppression complète en un geste",
        ],
        "faq": [
            ("Mes données sont-elles envoyées sur un serveur ?", "Non. Tout est stocké et chiffré sur ton téléphone ; même le développeur n'y a pas accès."),
            ("CountIt est-il gratuit ?", "Le carnet est gratuit ; les statistiques se débloquent par un achat unique à vie, sans abonnement."),
            ("À qui s'adresse CountIt ?", "Aux personnes de 18 ans et plus. Ce n'est pas un service médical : en cas de doute, consulte un professionnel de santé."),
        ],
        "keywords": "carnet intime, journal intime privé, santé sexuelle, prévention IST, dépistage VIH, application chiffrée",
        "legal": "countit-legal",
    },
]

# Accueil : les apps par thème (chaque app doit figurer dans un thème).
THEMES = [
    ("Jeux", [
        ("grimpousse", "un jeu de plateforme pour toute la famille"),
    ]),
    ("Jouets qui réagissent", [
        ("souffly", "souffle sur des bougies d'anniversaire virtuelles"),
        ("meuhbox", "retourne ton téléphone, il meugle"),
        ("tiltboat", "un petit bateau qui tangue avec l'iPhone"),
        ("weave", "esquive le trafic à moto"),
        ("phoneopener", "décapsule et collectionne"),
    ]),
    ("À plusieurs", [
        ("ploufboat", "la bataille navale entre amis, sans Internet"),
        ("bipradar", "un cache-cache avec un vrai radar"),
        ("tchakdarts", "les points de fléchettes, en direct sur la télé"),
        ("cornall", "les points et les tournois de cornhole"),
    ]),
    ("Au quotidien", [
        ("doneso", "une liste de tâches à cocher depuis le widget"),
        ("countedtime", "ta vie en semaines, en widget"),
        ("countit", "un carnet intime chiffré"),
        ("bonnedatemeteo", "la date d'un mariage selon la météo historique"),
        ("cloche", "le carnet de tes restaurants étoilés"),
    ]),
    ("Corps et santé", [
        ("objectifj", "un objectif sport ou santé face à son jour J"),
        ("sofar", "tout ce que ton corps a fait depuis toujours"),
        ("zigouigoui", "des parcours de course qui dessinent un cœur ou un prénom"),
    ]),
    ("Travail", [
        ("huisclos", "tes réunions transcrites, sans que rien ne sorte de la pièce"),
        ("cessio", "les entreprises à reprendre près de chez toi"),
    ]),
]

OS_LABEL = {"countit": "iPhone & Android", "tiltboat": "iPhone & iPad", "bonnedatemeteo": "iPhone & iPad"}

e = html.escape


def store_url(a):
    return f"https://apps.apple.com/fr/app/id{a['id']}"


def live(a):
    """False tant que l'app n'est pas publiée : pas de lien App Store, bouton « Bientôt »."""
    return a.get("live", True) and bool(a.get("id"))


def cta(a, label):
    if live(a):
        return f'<a class="cta" href="{store_url(a)}">{APPLE_SVG}{label}</a>'
    return f'<span class="cta soon" aria-disabled="true">{APPLE_SVG}Bientôt sur l’App Store</span>'


def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


CSS = """
:root{--bg:#f6f7f9;--card:#fff;--text:#1a1d23;--muted:#5d636e;--border:#e3e6ea;--accent:#3a6df0;--on-accent:#fff;--radius:16px}
@media (prefers-color-scheme:dark){:root{--bg:#121417;--card:#1c1f24;--text:#f0f1f3;--muted:#9ba1ab;--border:#2b2f36;--accent:#6c93ff}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent)}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
.top{padding-top:18px;padding-bottom:18px;font-size:.92rem}
.top a{color:var(--muted);text-decoration:none}
.top a:hover{color:var(--text)}
h1,h2{line-height:1.2;text-wrap:balance}
h2{font-size:1.3rem;margin:44px 0 12px}
.hero{display:flex;gap:22px;align-items:center;padding:28px 0 8px}
.hero img{width:112px;height:112px;border-radius:26px;flex-shrink:0;box-shadow:0 6px 24px -8px rgba(0,0,0,.35)}
.hero h1{font-size:2.1rem;margin:0 0 4px}
.hero .sub{margin:0;color:var(--muted);font-size:1.05rem}
.lead{font-size:1.15rem;margin:22px 0}
.meta{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px;padding:0;list-style:none}
.meta li{font-size:.82rem;padding:4px 10px;border:1px solid var(--border);border-radius:99px;color:var(--muted)}
.cta{display:inline-flex;align-items:center;gap:10px;background:var(--app,var(--accent));color:var(--on-app,var(--on-accent));text-decoration:none;font-weight:650;padding:13px 22px;border-radius:12px}
.cta:hover{filter:brightness(1.08)}
.cta.soon{opacity:.75;cursor:default}
.cta.soon:hover{filter:none}
.cta svg{width:20px;height:20px;fill:currentColor}
.ctas{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:0}
.cta.play{background:#1a1d23;color:#fff}
@media (prefers-color-scheme:dark){.cta.play{background:#f0f1f3;color:#1a1d23}}
.shots{display:flex;gap:14px;overflow-x:auto;padding:6px 2px 14px;margin:30px 0 0;scroll-snap-type:x mandatory}
.shots img{height:420px;width:auto;border-radius:18px;border:1px solid var(--border);scroll-snap-align:start;flex-shrink:0}
.shots.land img{height:260px}
.shots.square img{height:240px;border:0}
ul.feat{padding-left:1.2em}
ul.feat li{margin:4px 0}
details{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:14px 16px;margin:8px 0}
summary{font-weight:600;cursor:pointer}
details p{margin:10px 0 0;color:var(--muted)}
.grid{display:grid;grid-template-columns:1fr;gap:12px;padding:0;margin:0;list-style:none}
@media (min-width:560px){.grid{grid-template-columns:1fr 1fr}}
.card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:16px;display:flex;align-items:center;gap:14px;text-decoration:none;color:inherit;height:100%;transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--accent);transform:translateY(-1px)}
.card img{width:56px;height:56px;border-radius:13px;flex-shrink:0}
.card h3{font-size:1.05rem;margin:0 0 2px}
.card p{font-size:.86rem;color:var(--muted);margin:0;line-height:1.4}
.intro{text-align:center;padding:56px 0 28px}
.intro h1{font-size:2rem;margin:0 0 10px}
.intro p{color:var(--muted);margin:0 auto;max-width:560px}
.about{color:var(--muted)}
.themes{display:grid;grid-template-columns:1fr;gap:12px;margin:18px 0}
@media (min-width:560px){.themes{grid-template-columns:1fr 1fr}}
.theme{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:14px 16px}
.theme h3{font-size:.8rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:0 0 8px}
.theme ul{list-style:none;padding:0;margin:0}
.theme li{margin:6px 0;line-height:1.4;color:var(--muted)}
.theme li a{font-weight:600;color:var(--text,inherit);text-decoration:none}
.theme li a:hover{text-decoration:underline}
footer{padding-top:48px;padding-bottom:48px;color:var(--muted);font-size:.85rem;text-align:center}
footer a{color:var(--muted)}
@media (max-width:520px){.hero{flex-direction:column;align-items:flex-start}.hero h1{font-size:1.8rem}.shots img{height:360px}}
"""

PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.2 2.4c-.2.2-.3.6-.3 1v17.2c0 .4.1.8.3 1l9.7-9.6L4.2 2.4zm10.9 10.8 2.6 2.6-11.9 6.8 9.3-9.4zm0-2.4-9.3-9.4 11.9 6.8-2.6 2.6zm3.7-2.1 2.6 1.5c.8.5.8 1.2 0 1.7l-2.6 1.5-2.8-2.4 2.8-2.3z"/></svg>'
APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.37 12.62c-.02-2.3 1.88-3.4 1.96-3.46-1.07-1.56-2.73-1.78-3.32-1.8-1.41-.14-2.76.83-3.48.83-.72 0-1.82-.81-3-.79-1.54.02-2.96.9-3.76 2.27-1.6 2.78-.41 6.9 1.15 9.16.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.58-.74 2.97-.74 1.38 0 1.78.74 2.99.72 1.24-.02 2.02-1.12 2.77-2.23.87-1.28 1.23-2.52 1.25-2.58-.03-.01-2.4-.92-2.42-3.66zM14.1 5.88c.63-.77 1.06-1.83.94-2.9-.91.04-2.02.61-2.67 1.37-.58.67-1.1 1.76-.96 2.8 1.02.08 2.06-.52 2.69-1.27z"/></svg>'


def head(title, desc, path, og_image, extra=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{AUTHOR}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121417" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{AUTHOR} — Applications">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/{og_image}">
{extra}<style>{CSS}</style>
</head>
"""


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>\n"


PERSON = {"@type": "Person", "@id": SITE + "/#florian", "name": AUTHOR, "url": SITE + "/",
          "jobTitle": "Développeur indépendant d'applications mobiles",
          "sameAs": ["https://apps.apple.com/fr/developer/florian-marcel/id6790743819", "https://github.com/Lecram42"]}


def card(a, prefix=""):
    return (f'<li><a class="card" href="{prefix}{a["slug"]}/">'
            f'<img src="{prefix}images/{a["slug"]}-160.webp" alt="Icône de {e(a["name"])}" width="56" height="56" loading="lazy" decoding="async">'
            f'<div><h3>{e(a["name"])}</h3><p>{e(a["card"])}</p></div></a></li>')


FOOTER = f"""<footer class="wrap"><p>© {datetime.date.today().year} {AUTHOR} · Applications conçues et développées en France<br>
<a href="/">Toutes les applications</a> · <a href="https://apps.apple.com/fr/developer/florian-marcel/id6790743819">Page développeur App Store</a></p></footer>
"""


def app_page(a):
    meta = ASSETS[a["slug"]]
    accent = meta["accent"]
    on = "#111" if lum(accent) > 0.55 else "#fff"
    path = f"/{a['slug']}/"
    shots = meta["shots"]
    shape = "land" if shots[0]["w"] > shots[0]["h"] else ("square" if shots[0]["w"] == shots[0]["h"] else "")
    app_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "MobileApplication", "name": a["name"], "alternateName": f"{a['name']} — {a['subtitle']}",
             "description": a["description"], "url": SITE + path, **({"installUrl": store_url(a)} if live(a) else {}),
             "operatingSystem": "iOS" + (", Android" if a.get("play") else ""),
             "applicationCategory": a["category"], "image": f"{SITE}/images/{a['slug']}-512.png",
             "screenshot": [SITE + "/" + s["src"] for s in shots],
             "inLanguage": "fr", "author": {"@id": PERSON["@id"]},
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Applications", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": a["name"], "item": SITE + path}]},
            PERSON,
        ],
    }
    extra = (f'<meta name="keywords" content="{e(a["keywords"])}">\n'
             + (f'<meta name="apple-itunes-app" content="app-id={a["id"]}">\n' if live(a) else "") + ld(app_ld))
    others = "".join(card(o, "../") for o in APPS if o is not a)
    play = (f'<a class="cta play" href="https://play.google.com/store/apps/details?id={a["play"]}&amp;hl=fr">{PLAY_SVG}Disponible sur Google Play</a>'
            if a.get("play") else "")
    legal = (f'<p class="about">Liens utiles : <a href="/{a["legal"]}/support.html">Support</a> · '
             f'<a href="/{a["legal"]}/privacy-policy.html">Politique de confidentialité</a></p>') if a.get("legal") else ""
    return head(a["title"], a["description"], path, f"images/og/{a['slug']}.png", extra) + f"""<body style="--app:{accent};--on-app:{on}">
<nav class="wrap top" aria-label="Fil d'Ariane"><a href="/">← Toutes les applications de {AUTHOR}</a></nav>
<main class="wrap">
<header class="hero">
<img src="../images/{a['slug']}-512.png" alt="Icône de l'application {e(a['name'])}" width="112" height="112">
<div><h1>{e(a['name'])}</h1><p class="sub">{e(a['subtitle'])}</p></div>
</header>
<p class="lead">{e(a['lead'])}</p>
<ul class="meta"><li>Gratuit</li><li>{OS_LABEL.get(a['slug'], 'iPhone')}</li><li>{e(a['store_cat'])}</li><li>Sans compte</li></ul>
<div class="ctas">{cta(a, "Télécharger sur l'App Store")}{play}</div>
<div class="shots {shape}">{''.join(f'<img src="../{s["src"]}" alt="Capture d’écran {i} de {e(a["name"])}" width="{s["w"]}" height="{s["h"]}" loading="lazy" decoding="async">' for i, s in enumerate(shots, 1))}</div>
<h2>Qu'est-ce que {e(a['name'])} ?</h2>
{''.join(f'<p>{e(p)}</p>' for p in a['about'])}
<h2>Fonctionnalités</h2>
<ul class="feat">{''.join(f'<li>{e(f)}</li>' for f in a['features'])}</ul>
<div class="ctas">{cta(a, "Obtenir " + e(a['name']) + " gratuitement")}{play}</div>
<h2>Questions fréquentes</h2>
{''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in a['faq'])}
{legal}
<h2>Autres applications</h2>
<ul class="grid">{others}</ul>
</main>
{FOOTER}</body>
</html>
"""


def themes_html():
    names = {a["slug"]: a["name"] for a in APPS}
    listed = [slug for _, items in THEMES for slug, _ in items]
    missing = set(names) - set(listed)
    assert not missing, f"apps absentes de THEMES : {missing}"
    return "".join(
        f'<section class="theme"><h3>{e(t)}</h3><ul>'
        + "".join(f'<li><a href="{slug}/">{e(names[slug])}</a> · {e(txt)}</li>' for slug, txt in items)
        + "</ul></section>" for t, items in THEMES)


def index_page():
    title = f"{AUTHOR} — Applications iPhone gratuites : jeux, jouets et outils"
    desc = ("Applications iPhone gratuites créées par Florian Marcel, développeur indépendant : bougies d'anniversaire à souffler, "
            "boîte à meuh, ta vie en semaines en widget, compteur de cornhole, météo pour choisir la date d'un mariage, liste de tâches avec widget, bataille navale entre amis, jeu de plateforme pour toute la famille, suivi d'objectif sport et santé, parcours de course qui dessinent un cœur ou un prénom, compteur de fléchettes, cumuls de toute une vie lus dans Apple Santé, transcription de réunions sur l'iPhone, entreprises à reprendre près de chez toi, carnet de restaurants étoilés, jeux de moto et de bateau.")
    data = {"@context": "https://schema.org", "@graph": [
        dict(PERSON, description=desc),
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": f"{AUTHOR} — Applications", "inLanguage": "fr",
         "publisher": {"@id": PERSON["@id"]}},
        {"@type": "ItemList", "name": "Applications de Florian Marcel", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": f"{SITE}/{a['slug']}/", "name": a["name"]} for i, a in enumerate(APPS, 1)]},
    ]}
    return head(title, desc, "/", "images/og/site.png", ld(data)) + f"""<body>
<main class="wrap">
<header class="intro">
<h1>{AUTHOR}</h1>
<p>Développeur indépendant, je crée des applications iPhone simples et gratuites : petits jeux, jouets qui réagissent au souffle ou au mouvement, et outils pratiques. Sans compte, sans collecte de données.</p>
</header>
<ul class="grid">{''.join(card(a) for a in APPS)}</ul>
<section class="about">
<h2>Les apps par usage</h2>
<p>Des jouets qui réagissent au souffle ou au mouvement, des jeux à plusieurs et des outils du quotidien.</p>
<div class="themes">{themes_html()}</div>
<p>Toutes les apps sont gratuites, fonctionnent sans inscription et gardent tes données sur ton téléphone.</p>
</section>
</main>
{FOOTER}</body>
</html>
"""


def not_found():
    return head("Page introuvable — Florian Marcel", "Cette page n'existe pas.", "/404.html", "images/og/site.png",
                '<meta name="robots" content="noindex">\n') + f"""<body><main class="wrap"><header class="intro"><h1>Page introuvable</h1>
<p>Cette page n'existe pas (ou plus). Voici les applications disponibles :</p></header>
<ul class="grid">{''.join(card(a, "/") for a in APPS)}</ul></main>{FOOTER}</body></html>
"""


def sitemap():
    urls = [("/", "1.0")] + [(f"/{a['slug']}/", "0.8") for a in APPS]
    body = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


write("index.html", index_page())
for a in APPS:
    write(f"{a['slug']}/index.html", app_page(a))
write("404.html", not_found())
write("sitemap.xml", sitemap())
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("ok:", len(APPS), "apps")
