import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyse_data.country import count_country, count_country_discipline, podium_country
from manipulation_data.clean import clean_data

class Testcount_country(unittest.TestCase):
    def setUp(self):
        self.df_correct = clean_data()
        self.df_badType = ["Ceci n'est pas un dataFrame mais une list[str]"]
        self.df_incorrect = pd.DataFrame()
    
    def test_empty_dataframe(self):
        expected = "This dataframe is empty"
        result = count_country(self.df_incorrect)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        with self.assertRaises(TypeError):
            count_country(self.df_badType)
    
    @patch('builtins.input', side_effect=['Singapore','1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_good_data_frame_1(self, mock_input, mock_stdout):
        expected = 'Singapore won 1 medal(s)'
        result = count_country(self.df_correct)
        self.assertEqual(result.strip(), expected.strip())
    
    @patch('builtins.input', side_effect=['Singapore','2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        expected_output = (
            "Singapore earned 0 gold medal(s)\n"
            "Singapore earned 0 silver medal(s)\n"
            "Singapore earned 1 bronze medal(s)"
        )
        result = count_country(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())




class TestPodiumCountry(unittest.TestCase) :
    #fonction a continuer ulterieurement genre demain
    def setUp(self):
        self.df = clean_data()

if __name__ == "__main__":
    unittest.main()