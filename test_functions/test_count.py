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

class TestCount(unittest.TestCase) :


    def setUp(self):
        """Création d'un DataFrame de test."""
        self.df = df_jeu

    def test_bon_data_frame(self) :
        """ 
        Test si le data frame est le bon
        """
        expected_1 = self.df[self.df['medal_type']=="Gold Medal"].shape[0]
        expected_2 = self.df[self.df['medal_type']=="Silver Medal"].shape[0]
        expected_3 = self.df[self.df['medal_type']=="Bronze Medal"].shape[0]
        expected = (expected_1,expected_2,expected_3)
        result =  count_medal_type(self.df)
        pd.testing.assert_frame_equal(result, expected)

if __name__ == "__main__":
    unittest.main()