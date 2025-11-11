from article import Article

a1 = Article("A1", "Clavier", 75.0, 10)
a2 = Article("A2", "Souris", 25.0, 20)
a3 = Article("A3", "Écran", 150.0, 5)

articles = [a1, a2, a3]

for a in articles:
    print(a)

total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")

a1.approvisionner(5)
a3.approvisionner(2)
