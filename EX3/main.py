from carnet import Carnet
from contact import Contact

c = Carnet()
c.ajouter(Contact("Abdelhadi ElMezouari", "0612345678", "abdelhadi@example.com"))
c.ajouter(Contact("Soukaina Imaghri", "0699988877", "soukaina@example.com"))
c.ajouter(Contact("Hamza Founti", "0677001122", "hamza@example.com"))

print("Tous les contacts :")
c.afficher_tous()

print("\nRésultats de recherche pour 'sa' :")
resultat = c.recherche("sa")
for contact in resultat:
    print(contact.nom, contact.telephone)

print("\nNombre total de contacts :", c.nombre_contacts)
