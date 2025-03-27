import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.analyse_data.athlete import count_athlete, podium_athlete
from scripts.manipulation_data.load import load_data


class TestCountAthlete(unittest.TestCase):
    def setUp(self):
        df = load_data()
        self.df = df
        self.df_bad = pd.DataFrame() # it is empty
        self.not_df = "Hello world" #it is not a dataframe
    
    def test_empty_dataframe(self):
        """ We give a function an empty dataframe
        """
        expected = "This dataframe is empty"
        result = count_athlete(self.df_bad)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        """we give a wrong type, here for example a string = "hello world"
        """
        with self.assertRaises(TypeError):
            count_athlete(self.not_df)
    
    @patch('builtins.input', side_effect=['jade carey','1'])
    def test_good_data_frame_1(self, mock_input):
        """ with the good data frame, we want to know how much medal Jade Carey won in total
        """
        expected = 'jade carey earned 1 medal(s)'
        result = count_athlete(self.df)
        self.assertEqual(expected,result)
    
    @patch('builtins.input', side_effect=['jade carey','2'])
    def test_good_data_frame_2(self, mock_input):
        """ Here with the second choice we want to know exactly what type of medal did she win
        """
        expected ='jade carey earned 0 gold medal(s)\njade carey earned 0 silver medal(s)\njade carey earned 1 bronze medal(s)'
        result = count_athlete(self.df)
        self.assertEqual(expected,result)
    
class TestPodiumAthlete(unittest.TestCase):
    def setUp(self):
        df = load_data()
        self.df = df
        self.df_bad = pd.DataFrame() # it is empty
        self.not_df = "Hello world" #it is not a dataframe
    
    def test_empty_dataframe_p(self):
        expected = "This dataframe is empty"
        result = podium_athlete(self.df_bad)
        self.assertEqual(expected,result)
    
    def test_other_type_p(self):
        with self.assertRaises(TypeError):
            podium_athlete(self.not_df)

    @patch('builtins.input', side_effect=['2','2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r2(self, mock_input, mock_stdout):
        """we want the podium of the country with the number of medal they won (with the exact type)
        """
        expected_output = "Place 1 united states with 13 gold medals, 10 silver medals and 7 bronze medals\nPlace 2 china with 9 gold medals, 4 silver medals and 4 bronze medals"
        result = podium_athlete(self.df)
        self.assertEqual(result.strip(), expected_output.strip())
    
    @patch('builtins.input', side_effect=['2','1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_podium_output_r1(self, mock_input, mock_stdout):
        """same test than above but we dont want the distinction of the medal types
        """
        expected_output = "Place 1 united states with 30 medals\nPlace 2 great britain with 28 medals"
        result = podium_athlete(self.df)
        self.assertEqual(result.strip(), expected_output.strip())

if __name__ == "__main__" :
    unittest.main()