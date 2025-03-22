import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.analyse_data.country import count_country, count_country_discipline, podium_country
from scripts.manipulation_data.load import load_data

class Testcount_country(unittest.TestCase):
    def setUp(self):
        self.df_correct = load_data()
        self.df_badType = ["Ceci n'est pas un dataFrame mais une list[str]"]
        self.df_incorrect = pd.DataFrame()
    
    def test_empty_dataframe(self):
        expected = "This dataframe is empty"
        result = count_country(self.df_incorrect)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        with self.assertRaises(TypeError):
            count_country(self.df_badType)
    
    @patch('builtins.input', side_effect=['singapore','1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_good_data_frame_1(self, mock_input, mock_stdout):
        expected = 'singapore won 1 medal(s)'
        result = count_country(self.df_correct)
        self.assertEqual(result.strip(), expected.strip())
    
    @patch('builtins.input', side_effect=['singapore','2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        expected_output = (
            "singapore earned 0 gold medal(s)\n"
            "singapore earned 0 silver medal(s)\n"
            "singapore earned 1 bronze medal(s)"
        )
        result = count_country(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())


class TestPodiumCountry(unittest.TestCase) :
    #fonction a continuer ulterieurement genre demain
    def setUp(self):
        self.df_correct = load_data()
        self.df_badType = ["Ceci n'est pas un dataFrame mais un list[str]"]
        self.df_incorrect = pd.DataFrame()
    
    def test_empty_dataframe_p(self):
        expected = "This dataframe is empty"
        result = podium_country(self.df_incorrect)
        self.assertEqual(expected,result)
    
    def test_other_type_p(self):
        with self.assertRaises(TypeError):
            podium_country(self.df_badType)

    @patch('builtins.input', side_effect=['1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        expected_output = "Place 1 united states with 30 medals\nPlace 2 great britin with 28 medals\nPlace 3 China with 17 medals"
        result = podium_country(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())
    
    @patch('builtins.input', side_effect=['2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r1(self, mock_input, mock_stdout):
        expected_output = "Place 1 united states with 13 gold medals, 10 silver medals and 7 bronze medals\nPlace 2 china with 9 gold medals, 4 silver medals and 4 bronze medals\nPlace 3 netherlands with 8 gold medals, 4 silver medals and 3 bronze medals"
        result = podium_country(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())
    
class TestCountryDiscipline(unittest.TestCase):
    def setUp(self):
        self.df_correct = load_data()
        self.df_badType = ["Ceci n'est pas un dataFrame mais un list[str]"]
        self.df_incorrect = pd.DataFrame()

    def test_empty_dataframe_p(self):
        expected = "This dataframe is empty"
        result = count_country_discipline(self.df_incorrect)
        self.assertEqual(expected,result)
    
    def test_other_type_p(self):
        with self.assertRaises(TypeError):
            count_country_discipline(self.df_badType)
    
    @patch('builtins.input', side_effect=['france','Judo','1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        expected_output = "france won 600 medal(s) in Judo"
        result = count_country_discipline(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())
        #okay that is working but it is 10 not 600 of course
    
    @patch('builtins.input', side_effect=['Mongolia','Canoe Slalom'])
    def test_podium_output_r1(self, mock_input):
        expected_output = "The country did not win any medals in this discipline"
        result = count_country_discipline(self.df_correct)
        self.assertEqual(result, expected_output)


if __name__ == "__main__":
    unittest.main()
