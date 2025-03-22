import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch

# Ajouter le dossier parent (mon_projet) au sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scripts.manipulation_data.search import search, cut_data
from scripts.manipulation_data.clean import clean_data

url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 
df_jeu_maj = pd.read_csv(url, delimiter=';')
df_jeu = clean_data()

class TestSearchFunction(unittest.TestCase):

    def setUp(self):
        """Création d'un DataFrame de test."""
        self.df = df_jeu_maj
    

    @patch('builtins.input', side_effect=['Judo'])
    def test_valid_input_1(self, mock_input):
        """Teste une entrée correcte du premier coup."""
        result, choice = search(self.df, 'Discipline')
        expected = self.df[self.df['Discipline'] == 'Judo']
        pd.testing.assert_frame_equal(result, expected)
        self.assertEqual(choice, 'Judo')

    @patch('builtins.input', side_effect=['Wrong', 'Judo'])
    def test_correct_input_after_error_1(self, mock_input):
        """Teste une correction d'entrée après une erreur initiale."""
        result, choice = search(self.df, 'Discipline')
        expected = self.df[self.df['Discipline'] == 'Judo']
        pd.testing.assert_frame_equal(result, expected)
        self.assertEqual(choice, 'Judo')

    @patch('builtins.input', side_effect=['Wrong'] * 15)
    def test_too_many_errors_1(self, mock_input):
        """Teste le cas où trop d'erreurs sont commises."""
        result = search(self.df, 'Discipline')
        self.assertEqual(result, "Too many errors") 


class Test_cut(unittest.TestCase) :
    """
    class de fonction qui va tester la fonctiion cut_data
    """
    def setUp(self):
        """Prépare un DataFrame de test."""
        self.df = df_jeu
        

    def test_valid_selection(self):
        """Test si la sélection est correcte pour une valeur existante."""
        result = cut_data(self.df, 'discipline', 'Judo')
        expected = self.df[self.df['discipline'] == 'Judo']
        pd.testing.assert_frame_equal(result, expected)

    def test_no_match(self):
        """Test si la fonction retourne un DataFrame vide quand aucune valeur ne correspond."""
        result = cut_data(self.df, 'discipline', 'le bascket')
        self.assertTrue(result.empty)

    def test_non_existent_column(self):
        """Test si une erreur est levée si la colonne n'existe pas."""
        with self.assertRaises(KeyError):
            cut_data(self.df, 'C', 'Judo')

    def test_empty_dataframe(self):
        """Test sur un DataFrame vide."""
        empty_df = pd.DataFrame(columns=['discipline', 'medal_type'])
        result = cut_data(empty_df, 'discipline', 'Judo')
        self.assertTrue(result.empty)


if __name__ == "__main__":
    unittest.main()