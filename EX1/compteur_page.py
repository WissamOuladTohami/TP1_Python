class CompteurPage :
    total_visites = 0
    def __init__(self, url: str):
        self.url = url
        CompteurPage.total_visites += 1
        self.visite_par_pages = 0
        
    def enregistrer_lecture(self):
        self.visite_par_pages += 1    

    def afficher_stats(self) -> str :
        return (f"Page {self.url} — visites page : {self.visite_par_pages} - visites globales : {CompteurPage.total_visites}")
    
    
    