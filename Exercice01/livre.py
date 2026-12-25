from collections import namedtuple
from dataclasses import FrozenInstanceError, asdict, dataclass, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte: str) -> "Livre":
        return cls(**json.loads(texte))

    def promo(self, prix_reduit: float) -> "Livre":
        if not 0 <= prix_reduit <= self.prix:
            raise ValueError("Le prix réduit doit être entre 0 et le prix actuel")
        return replace(self, prix=prix_reduit)

    # Ordre selon le prix uniquement ; == compare toujours tous les champs
    def __lt__(self, autre):
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix

    def __le__(self, autre):
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix <= autre.prix


if __name__ == "__main__":
    livre = Livre("Le Pain nu", "Mohamed Choukri", 1982, 75.0)
    print(livre.to_json())

    # Promotion : l'original reste inchangé
    solde = livre.promo(60.0)
    print(solde.prix, livre.prix)

    # Aller-retour JSON
    print(Livre.from_json(livre.to_json()) == livre)

    # Tri par prix
    autre = Livre("Le fils du pauvre", "Mouloud Feraoun", 1950, 70.0)
    print([l.titre for l in sorted([livre, autre, solde])])

    # Immutabilité
    try:
        livre.prix = 0
    except FrozenInstanceError:
        print("Modification refusée")

    # Comparaison avec namedtuple
    LivreNT = namedtuple("LivreNT", "titre auteur annee prix")
    nt = LivreNT("Antigone", "Jean Anouilh", 1944, 40.0)
    print(nt == ("Antigone", "Jean Anouilh", 1944, 40.0))