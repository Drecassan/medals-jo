##############################
# Fichier test pour le fichier count.py            
##############################
import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from manipulation_data.count import count_medal_type, count_rows
from manipulation_data.clean import clean_data

df_jeu = clean_data()

class TestCountMedal(unittest.TestCase) :
    """
    Test pour la fonction count_medal_type
    """

    def setUp(self):
        """Création d'un DataFrame de test."""
        self.df = df_jeu

        self.df_incorrect = pd.DataFrame({
            'wrong_column': ["Gold Medal", "Silver Medal", "Bronze Medal"]
        })


    def test_bon_data_frame(self):
        """Test si le data frame est le bon"""
        expected_1 = self.df[self.df['medal_type'] == "Gold Medal"].shape[0]
        expected_2 = self.df[self.df['medal_type'] == "Silver Medal"].shape[0]
        expected_3 = self.df[self.df['medal_type'] == "Bronze Medal"].shape[0]
        
        result_1, result_2, result_3 = count_medal_type(self.df)
        
        self.assertEqual(result_1, expected_1)
        self.assertEqual(result_2, expected_2)
        self.assertEqual(result_3, expected_3) 

    def test_mauvais_data_frame(self):
        """
        Renvoie d'une erreur si le fata frame est mauvais
        """
        with self.assertRaises(KeyError):
            count_medal_type(self.df_incorrect)



class TestCountRows(unittest.TestCase):
    """
    Test pour la fonction count_rows
    """

    def setUp(self):
        """Création d'un DataFrame de test."""
        self.df = df_jeu
        self.autre_type = ["pas de data frame mais liste"]
    
    def test_bon_data_frame_row(self):
        """Test si le data frame est le bon"""
        expected_1 = self.df.shape[0]
        result = count_rows(self.df)
        self.assertEqual(result, expected_1) 

    def test_mauvais_data_frame_row(self):
        """
        Renvoie d'un zero si il n'y a pas de data frame
        """
        with self.assertRaises(TypeError):
            count_rows(self.autre_type)

        
if __name__ == "__main__":
    unittest.main()