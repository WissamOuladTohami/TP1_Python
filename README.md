# Exercice 1 — Compteur de visites de pages
- Créer la classe `CompteurPage` avec un **attribut de classe** `total_visites`.
- Incrémenter `total_visites` à chaque instanciation.
- Méthode `afficher_stats()` pour afficher l’URL et le nombre global de visites.
- Extension : ajouter un **attribut d’instance** `visites_par_page` et une méthode `enregistrer_lecture()`.

### Le Résultat du Programme Main :

<img width="1375" height="327" alt="EX1" src="https://github.com/user-attachments/assets/b0841e39-96bb-4e38-9c69-7f44420a3f6e" />




---

# Exercice 2 — Gestion d’inventaire d’articles
- Créer la classe `Article` avec `reference`, `designation`, `prix_ht` et `stock`.
- Méthode `valeur_stock()` pour calculer la valeur du stock.
- Méthode `__str__()` pour afficher les informations de l’article.
- Extension : méthode `approvisionner(qte)` pour augmenter le stock et journaliser l’opération.

### Le Résultat du Programme Main :
<img width="1478" height="332" alt="EX2" src="https://github.com/user-attachments/assets/370cebc1-a037-4979-a7e4-8971772ace34" />

---

# Exercice 3 — Carnet d’adresses minimal
- Créer la classe `Contact` avec `nom`, `telephone`, `email`.
- Propriété `initiale` retournant la première lettre du nom en majuscule.
- Créer la classe `Carnet` avec `_contacts` (liste privée).
- Méthodes : `ajouter(contact)`, `recherche(fragment)` insensible à la casse, `afficher_tous()`.
- Extension : propriété en lecture seule `nombre_contacts`.

### Le Résultat du Programme Main :

<img width="1438" height="392" alt="EX3" src="https://github.com/user-attachments/assets/764a579d-fca3-49bb-a202-0db2716ad1b3" />

### Aussi la Génration du fichier : Mouvements.log

<img width="346" height="612" alt="EX3 - 2" src="https://github.com/user-attachments/assets/ab55fb5d-c2ed-45ce-8993-9cae5be84576" />


---

# Exercice 4 — Calculatrice géométrique pour cercles
- Créer la classe `Cercle` avec attribut privé `_rayon`.
- Propriété `rayon` avec contrôle (erreur si valeur ≤ 0).
- Propriétés calculées `perimetre` et `surface`.
- Extension : méthode `agrandir(pourcentage)` pour augmenter le rayon.

### Le Résultat du Programme Main :

<img width="1477" height="337" alt="EX4" src="https://github.com/user-attachments/assets/42ab5716-c36a-411c-8aff-1142c6d9f1be" />

---

# Exercice 5 — Journal de tâches avec gestion de contexte
- Créer la classe `JournalTaches` avec méthodes spéciales `__enter__` et `__exit__`.
- Méthode `enregistrer(tache)` pour écrire une tâche horodatée dans un fichier.
- Extension : méthode `lire()` pour afficher l’historique dans l’ordre inverse.

### Le Résultat du Programme Main :

<img width="1436" height="432" alt="EX5-1" src="https://github.com/user-attachments/assets/607b4627-e7a7-457a-9c27-4a958ecf3f25" />

### Aussi La Géneration du fichier : journal.txt

<img width="327" height="382" alt="EX5-2" src="https://github.com/user-attachments/assets/a1b5b93b-f697-48ac-a8e0-37173c247102" />



---

# Exercice 6 — Convertisseur de devises
- Créer la classe `Convertisseur` avec **attribut de classe** `taux_eur_dh`.
- Méthode statique `vers_dh(euros)` pour convertir des euros en dirhams.
- Méthode de classe `mettre_a_jour_taux(cls, nv_taux)` pour modifier le taux.
- Extension : méthode statique `vers_eur(dirhams)` pour conversion inverse.

### Le Résultat du Programme Main :

<img width="1438" height="252" alt="EX6" src="https://github.com/user-attachments/assets/57af6582-df1b-453e-89c4-3ff532db18c7" />
