import json

from bibliotheque import Livre, Magazine


class Bibliotheque:
    def __init__(self):
        self.documents = []

    def ajouter(self, document):
        self.documents.append(document)

    def rechercher(self, titre):
        return [d for d in self.documents if titre.lower() in d.titre.lower()]

    def vers_json(self):
        donnees = [{"type": type(d).__name__, **vars(d)} for d in self.documents]
        return json.dumps(donnees, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    biblio = Bibliotheque()
    biblio.ajouter(Livre("1984", 1949, "George Orwell"))
    biblio.ajouter(Magazine("Science & Vie", 2023, 456))

    for d in biblio.rechercher("science"):
        d.afficher()
        print("Récent :", d.est_recent())

    print(biblio.vers_json())