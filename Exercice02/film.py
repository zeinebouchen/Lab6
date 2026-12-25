from dataclasses import asdict, dataclass
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        for texte in (self.titre, self.realisateur):
            if not isinstance(texte, str):
                raise TypeError("Titre et réalisateur doivent être des chaînes")
            if not texte.strip():
                raise ValueError("Titre et réalisateur ne peuvent pas être vides")
        # bool est un sous-type de int, on le refuse explicitement
        if not isinstance(self.annee, int) or isinstance(self.annee, bool):
            raise TypeError("L'année doit être un entier")
        if self.annee < 1888:  # premiers films
            raise ValueError("Année invalide")
        if not isinstance(self.note, (int, float)) or isinstance(self.note, bool):
            raise TypeError("La note doit être un nombre")
        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être entre 0 et 10")
        # frozen=True : il faut passer par object.__setattr__
        object.__setattr__(self, "note", float(self.note))

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte: str) -> "Film":
        donnees = json.loads(texte)
        if not isinstance(donnees, dict):
            raise TypeError("Le JSON doit être un objet")
        return cls(**donnees)

    def est_classique(self) -> bool:
        return self.annee < 2000

    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    def __le__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note <= autre.note


def favoris_to_json(films: list[Film]) -> str:
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)


def favoris_from_json(texte: str) -> list[Film]:
    donnees = json.loads(texte)
    if not isinstance(donnees, list):
        raise TypeError("Le JSON doit être une liste")
    return [Film(**d) for d in donnees]