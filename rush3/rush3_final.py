#Importe la bibliothèque tkinter pour créer des interfaces graphiques (GUI)
from tkinter import *

#Importe la bibliothèque pandas pour la manipulation et l’analyse de données
import pandas as pd

#Importe la bibliothèque matplotlib pour pouvoir créer des graphiques
import matplotlib.pyplot as plt

#Importe la bibliothèque scipy pour résoudre des calculs complexes
from scipy import stats

#Importe la bibliothèque numpy pour manipuler des tableaux multidimensionnels
import numpy as np

#Importe la bibliothèque train_test_split pour évaluer la performance du jeu de données
from sklearn.model_selection import train_test_split

#Importe la bibliothèque LogisticRegressions pour utiliser la méthode régression logistique
from sklearn.linear_model import LogisticRegression

#Importe la bibliothèque KNeighborsClassifier pour utiliser la méthode K-Nearest Neighbors (KNN)
from sklearn.neighbors import KNeighborsClassifier

#Importe la bibliothèque metrics pour pouvoir afficher la courbe ROC (Receiver Operating Characteristic) et la valeur AUC (Area Under the Curve)
from sklearn import metrics

#Créé une fenêtre tkinter avec son titre et sa dimension
root = Tk()
root.title("Rush3")
root.geometry("500x200")

#Affiche les radio buttons Régression logistique et Méthode knn
Label(root, text="Méthode de prédiction").grid(row=0, column=0, padx=10, pady=5)
method_var = StringVar(value="regre_logis")
Radiobutton(root, text="Régression logistique", variable=method_var, value="regre_logis").grid(row=0, column=1)
Radiobutton(root, text="Méthode knn", variable=method_var, value="knn").grid(row=0, column=2)

#Affiche l'input et le label du montant du crédit (credit_amounts)
Label(root, text="Montant du crédit").grid(row=1, column=0, padx=10, pady=5)
abs_entry = Entry(root)
abs_entry.grid(row=1, column=1, padx=10, pady=5)

#Affiche l'input et le label du Revenus (income) ou de la taille du test compris entre 0 et 1
Label(root, text="Revenus(knn)/taille du test(logis)").grid(row=2, column=0, padx=10, pady=5)
ord_entry = Entry(root)
ord_entry.grid(row=2, column=1, padx=10, pady=5)

#Affiche l'input et le label de k ou de la graine
Label(root, text="Nombre k(knn),graine (logis)").grid(row=3, column=0, padx=10, pady=5)
nb_entry = Entry(root)
nb_entry.grid(row=3, column=1, padx=10, pady=5)

#Fonction du formulaire de création des graphiques et des résultats
def submit_form():
    
    #Si le radio button est sur Régression logistique
    if method_var.get() == "regre_logis":

        x = pd.read_excel('Rush3.xlsx',usecols=['credit_amount'])

        y = pd.read_excel('Rush3.xlsx',usecols=['bad_client_target'])

        X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=float(ord_entry.get()), random_state=int(nb_entry.get()))

        logreg = LogisticRegression()

        logreg.fit(X_train, y_train.to_numpy().flatten())

        y_pred = logreg.predict(X_test)

        log_odds = logreg.coef_ 
        odds = np.exp(log_odds)

        print(odds)

        predicted = logreg.predict([[int(abs_entry.get())]])
        print(predicted)

        y_pred_proba = logreg.predict_proba(X_test)[::,1]
        
        fpr, tpr, _ = metrics.roc_curve(y_test,  y_pred_proba)
        
        auc = metrics.roc_auc_score(y_test, y_pred_proba)
        
        plt.plot(fpr,tpr,label="auc="+str(auc)+", odds"+str(odds)+f", predicted : {predicted[0]}")
        
        plt.legend(loc=4)
        
        plt.show()

    #Si le radio button est sur Méthode knn
    elif method_var.get() == "knn":

        x = pd.read_excel('Rush3.xlsx',usecols=['credit_amount']).to_numpy().flatten()

        y = pd.read_excel('Rush3.xlsx',usecols=['income']).to_numpy().flatten()

        classes = pd.read_excel('Rush3.xlsx',usecols=['bad_client_target']).to_numpy().flatten()

        data = list(zip(x, y))

        knn = KNeighborsClassifier(n_neighbors=int(nb_entry.get()))

        knn.fit(data, classes)

        new_x = int(abs_entry.get())

        new_y = int(ord_entry.get())

        new_point = [(new_x, new_y)]

        prediction = knn.predict(new_point)

        plt.scatter(x, y, c=classes)

        plt.scatter(new_x, new_y, c='#88c999')
        
        plt.text(x=250000, y=400000, s=f"predicted : {prediction[0]}")

        plt.show()

    else:
        print("Erreur dans la sélection")

#Bouton d'execution du formulaire
Button(root, text="Submit", command=submit_form).grid(row=4, columnspan=2, pady=20)

#Fenêtre ouverte tant qu'on la ferme pas
root.mainloop()