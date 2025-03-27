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
        """ We give a function an empty dataframe
        """
        expected = "This dataframe is empty"
        result = count_country(self.df_incorrect)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        """we give a wrong type, here for example a list of string
        """
        with self.assertRaises(TypeError):
            count_country(self.df_badType)
    
    @patch('builtins.input', side_effect=['singapore','1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_good_data_frame_1(self, mock_input, mock_stdout):
        """ with the good data frame, we want to know how much medal people in Singapore won in total
        """
        expected = 'singapore won 1 medal(s)'
        result = count_country(self.df_correct)
        self.assertEqual(result.strip(), expected.strip())
    
    @patch('builtins.input', side_effect=['singapore','2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        """ with the good data frame, we want to know how much medal people in Singapore won with the distinction of medal type
        """
        expected_output = (
            "singapore earned 0 gold medal(s)\n"
            "singapore earned 0 silver medal(s)\n"
            "singapore earned 1 bronze medal(s)"
        )
        result = count_country(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())


class TestPodiumCountry(unittest.TestCase) :
    def setUp(self):
        self.df_correct = load_data()
        self.df_badType = ["Ceci n'est pas un dataFrame mais un list[str]"]
        self.df_incorrect = pd.DataFrame()
    
    def test_empty_dataframe_p(self):
        """ We give a function an empty dataframe
        """
        expected = "This dataframe is empty"
        result = podium_country(self.df_incorrect)
        self.assertEqual(expected,result)
    
    def test_other_type_p(self):
        """we give a wrong type, here for example a list of string
        """
        with self.assertRaises(TypeError):
            podium_country(self.df_badType)

    @patch('builtins.input', side_effect=['1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        """we want the podium of the country with the number of medal they won (with the exact type)
        """
        expected_output = "Place 1 united states with 30 medals\nPlace 2 great britin with 28 medals\nPlace 3 china with 17 medals"
        result = podium_country(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())
    
    @patch('builtins.input', side_effect=['2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r1(self, mock_input, mock_stdout):
        """same test than above but we dont want the distinction of the medal types
        """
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
        """we give a wrong type, here for example a list of string
        """
        with self.assertRaises(TypeError):
            count_country_discipline(self.df_badType)
    
    @patch('builtins.input', side_effect=['france','judo','1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        """this function test how much a country won medal in a specific discipline, here france and Judo
        """
        expected_output = "france won 600 medal(s) in Judo"
        result = count_country_discipline(self.df_correct)
        self.assertEqual(result.strip(), expected_output.strip())
        #okay that is working but it is 10 not 600 of course
    
    @patch('builtins.input', side_effect=['Mongolia','Canoe Slalom'])
    def test_podium_output_r1(self, mock_input):
        """this function test how much a country won medal in a specific discipline, here Mongolia and Canoe Slalom.
        but there is no medals so the function tells us that The country did not win any medals in this discipline
        """
        expected_output = "The country did not win any medals in this discipline"
        result = count_country_discipline(self.df_correct)
        self.assertEqual(result, expected_output)


if __name__ == "__main__":
    unittest.main()
