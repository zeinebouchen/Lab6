from dataclasses import FrozenInstanceError
import unittest

from film import Film, favoris_from_json, favoris_to_json


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Hadouta Masriya", "Youssef Chahine", 1982 , 8.8)

    def test_json_aller_retour(self):
        self.assertEqual(Film.from_json(self.film.to_json()), self.film)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 5

    def test_classique(self):
        self.assertTrue(Film("A", "B", 1999, 5).est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())

    def test_notes_limites(self):
        self.assertEqual(Film("A", "B", 2000, 0).note, 0.0)
        self.assertEqual(Film("A", "B", 2000, 10).note, 10.0)
        for note in (-0.1, 10.1, float("nan")):
            with self.assertRaises(ValueError):
                Film("A", "B", 2000, note)

    def test_valeurs_nulles(self):
        for args in ((None, "B", 2000, 5), ("A", None, 2000, 5),
                     ("A", "B", None, 5), ("A", "B", 2000, None)):
            with self.assertRaises(TypeError):
                Film(*args)
        with self.assertRaises(ValueError):
            Film("  ", "B", 2000, 5)

    def test_types_invalides(self):
        for args in ((1, "B", 2000, 5), ("A", "B", "2000", 5),
                     ("A", "B", 2000, "5"), ("A", "B", 2000, True)):
            with self.assertRaises(TypeError):
                Film(*args)

    def test_json_invalide(self):
        with self.assertRaises(ValueError):
            Film.from_json("pas du json")
        with self.assertRaises(TypeError):
            Film.from_json('{"titre": "A"}')
        with self.assertRaises(TypeError):
            Film.from_json("null")

    def test_tri_par_note(self):
        faible = Film("A", "B", 2000, 3)
        self.assertEqual(sorted([self.film, faible]), [faible, self.film])

    def test_favoris(self):
        favoris = [self.film, Film("A", "B", 1990, 7)]
        self.assertEqual(favoris_from_json(favoris_to_json(favoris)), favoris)
        self.assertEqual(favoris_from_json("[]"), [])


if __name__ == "__main__":
    unittest.main()