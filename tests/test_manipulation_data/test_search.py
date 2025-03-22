import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch

# Ajouter le dossier parent (mon_projet) au sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.manipulation_data.search import search, cut_data
from scripts.manipulation_data.load import load_data


df_jeu = load_data()

class TestSearchFunction(unittest.TestCase):

    def setUp(self):
        """Création d'un DataFrame de test."""
        self.df = df_jeu
    

    @patch('builtins.input', side_effect=['judo'])
    def test_valid_input_1(self, mock_input):
        """Teste une entrée correcte du premier coup."""
        result, choice = search(self.df, 'discipline')
        expected = self.df[self.df['discipline'] == 'judo']
        pd.testing.assert_frame_equal(result, expected)
        self.assertEqual(choice, 'judo')

    @patch('builtins.input', side_effect=['Wrong', 'judo'])
    def test_correct_input_after_error_1(self, mock_input):
        """Teste une correction d'entrée après une erreur initiale."""
        result, choice = search(self.df, 'discipline')
        expected = self.df[self.df['discipline'] == 'judo']
        pd.testing.assert_frame_equal(result, expected)
        self.assertEqual(choice, 'judo')

    @patch('builtins.input', side_effect=['Wrong'] * 15)
    def test_too_many_errors_1(self, mock_input):
        """Teste le cas où trop d'erreurs sont commises."""
        result = search(self.df, 'discipline')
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
        result = cut_data(self.df, 'discipline', 'judo')
        expected = self.df[self.df['discipline'] == 'judo']
        pd.testing.assert_frame_equal(result, expected)

    def test_no_match(self):
        """Test si la fonction retourne un DataFrame vide quand aucune valeur ne correspond."""
        result = cut_data(self.df, 'discipline', 'le bascket')
        self.assertTrue(result.empty)

    def test_non_existent_column(self):
        """Test si une erreur est levée si la colonne n'existe pas."""
        with self.assertRaises(KeyError):
            cut_data(self.df, 'C', 'judo')

    def test_empty_dataframe(self):
        """Test sur un DataFrame vide."""
        empty_df = pd.DataFrame(columns=['discipline', 'medal_type'])
        result = cut_data(empty_df, 'discipline', 'judo')
        self.assertTrue(result.empty)


if __name__ == "__main__":
    unittest.main()
