from datetime import datetime

class JournalTaches:
    def __enter__(self):
        self._fichier = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        self._fichier.write(f"{datetime.now().isoformat()} — {tache}\n")

    def __exit__(self, exc_type, exc, tb):
        self._fichier.close()

    def lire(self):
        with open("journal.txt", "r", encoding="utf-8") as f:
            lignes = f.readlines()
        for ligne in reversed(lignes):
            print(ligne.strip())
