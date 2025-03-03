import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch

# Ajouter le dossier parent (mon_projet) au sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyse_data.athlete import count_athlete, podium_athlete
from manipulation_data.clean import clean_data


class TestCountAthlete(unittest.TestCase):

    def setUp(self):
        df = clean_data()
        self.df = df
        self.df_bad = pd.DataFrame() # it is empty
        self.not_df = "Hello world"
    
    def test_empty_dataframe(self):
        expected = "This dataframe is empty"
        result = count_athlete(self.df_bad)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        with self.assertRaises(TypeError):
            count_athlete(self.not_df)
    
    @patch('builtins.input', side_effect=['Jade CAREY','1'])
    def test_good_data_frame_1(self, mock_input):
        expected = 'Jade CAREY earned 1 medal(s)'
        result = count_athlete(self.df)
        self.assertEqual(expected,result)



if __name__ == "__main__" :
    unittest.main()