import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch

# Ajouter le dossier parent (mon_projet) au sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from Tools.search import search

url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 
df_jeu = pd.read_csv(url, delimiter=';')

class TestSearchFunction(unittest.TestCase):

    def setUp(self):
        """Créer un DataFrame factice pour les tests"""
        self.df = df_jeu

    @patch("builtins.input", side_effect=["Discipline", "Judo"])  # Simule choix d'une colonne et d'une valeur valide
    def test_valid_value(self, mock_input):
        """Test si la fonction filtre correctement sur une valeur existante"""
        result_df, user_choice = search(self.df, "Discipline")
        self.assertEqual(user_choice, "Judo")
        self.assertTrue((result_df["Discipline"] == "Judo").all())

    @patch("builtins.input", side_effect=["fejhfzj", "Discipline", "Judo"])  # Simule mauvais choix de colonne puis correction
    def test_invalid_column_then_valid(self, mock_input):
        """Test si la fonction gère un mauvais nom de colonne puis une correction"""
        result_df, user_choice = search(self.df, "fejhfzj")  # "Ville" n'existe pas
        self.assertEqual(user_choice, "Judo")
        self.assertTrue((result_df["Discipline"] == "Judo").all())

    @patch("builtins.input", side_effect=["Discipline", "holala", "Judo"])  # Simule un mauvais choix de valeur puis correction
    def test_invalid_value_then_valid(self, mock_input):
        """Test si la fonction gère une valeur incorrecte puis une correction"""
        result_df, user_choice = search(self.df, "Discipline")
        self.assertEqual(user_choice, "Judo")
        self.assertTrue((result_df["Discipline"] == "Judo").all())



if __name__ == "__main__":
    unittest.main()