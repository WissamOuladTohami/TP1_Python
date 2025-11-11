from contact import Contact

class Carnet:
    def __init__(self):
        self._contacts = []

    def ajouter(self, contact: Contact):
        self._contacts.append(contact)

    def recherche(self, fragment: str):
        f = fragment.lower()
        return [c for c in self._contacts if f in c.nom.lower()]

    def afficher_tous(self):
        for c in self._contacts:
            print(f"{c.nom} — {c.telephone} — {c.email}")

    def nombre_contacts(self):
        return len(self._contacts)
