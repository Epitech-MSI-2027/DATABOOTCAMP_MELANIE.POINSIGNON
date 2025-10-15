#Documentation du projet Rush3

#But du programme 

Ce programme permet d'utiliser les deux méthodes de régression : la régression logistique (logis) et la méthode K nearest neighbors (knn)
Ces méthodes ci-dessus sont utilisées dans le but de prédire si un client est un "bon" ou "mauvais" client

#Contenu du programme 

Entrées : 
                - Les méthodes de régression (régression logistique et la méthode knn)
                - Le montant du crédit en nombre entier (credit_amount)
                - La taille du test compris entre 0 et 1 (logis) soit le revenu (income) en nombre entier (knn)
                - La "graine" compris entre 0 et 100 en nombre entier (logis) soit le nombre k d'échantillons d'apprentissage entre 0 et la taille du jeu de données en nombre entier (knn)

Sorties : 
               - Un graphique qui représente soit la courbe ROC, affiche l'indice AUC et indique si le client est bon (0) ou mauvais (1) si on choisit (logis)
               - Un graphique qui représente un nuage de points (violet pour les bons client, jaune pour les mauvais,cyan pour le client) et indique si le client est bon (0) ou mauvais (1) si on choisit (knn)

#Interface du programme 

Une fenêtre créée avec la bibliothèque tkinter qui contient deux radiobuttons, trois inputs ainsi qu'un button Submit

#Execution du programme rush3_final.py

Taper 'python rush3_final.py' dans l'invite de commande

#Amélioration du programme 
- Changer le label des inputs lorsqu'on change de méthode
- Importer n'importe quel tableau Excel 
- Choisir les colonnes que l'on veut utiliser avec une dropdownbox au lieu de les avoir en dur dans le code
- Gérer les erreurs d'entrées et de sorties
- Embellir l'interface avec tkinter custom