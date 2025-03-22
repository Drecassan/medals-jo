# Test file for g_stat.py file


import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.manipulation_data.load import load_data
from scripts.analyse_data.stat_g import calculate_avg_tot, calculate_avg_cont

class TestCalculateTot(unittest.TestCase):
    def setUp(self):
        df = load_data()
        self.df = df
        self.df_bad = pd.DataFrame() # it is empty
        self.not_df = "Hello world" #it is not a dataframe
    
    def test_empty_dataframe(self):
        expected = "This dataframe is empty"
        result = calculate_avg_tot(self.df_bad,'1')
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        with self.assertRaises(TypeError):
            calculate_avg_tot(self.not_df,'1')
    
    def test_good_data_frame_1(self):
        expected = 'On average, countries earned 11 medals'
        result = calculate_avg_tot(self.df,'1')
        self.assertEqual(expected,result)
    
    @patch('builtins.input', side_effect=['2'])
    def test_good_data_frame_2(self,mock_input):
        expected = 'On average, countries earned 4 gold medals, 4 silver medals and 4 bronze medals'
        result = calculate_avg_tot(self.df,'ask')
        self.assertEqual(expected,result)


class TestCalculateCont(unittest.TestCase):
    def setUp(self):
        df = load_data()
        self.df = df
        self.df_bad = pd.DataFrame() # it is empty
        self.not_df = "Hello world" #it is not a dataframe
    
    def test_empty_dataframe(self):
        expected = "This dataframe is empty"
        result = calculate_avg_cont(self.df_bad)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        with self.assertRaises(TypeError):
            calculate_avg_cont(self.not_df)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_good_data_frame_1(self, mock_stdout):
        expected = "In Europe On average, countries earned 14 medals\nIn Asia On average, countries earned 8 medals\nIn America On average, countries earned 12 medals\nIn Oceania On average, countries earned 10 medals\nIn Africa On average, countries earned 3 medals\nFor the Refugees On average, countries earned 1 medals\nFor the independents On average, countries earned 5 medals"
        result = calculate_avg_cont(self.df)
        self.assertEqual(expected.strip(),result.strip())







if __name__ == "__main__" :
    unittest.main()