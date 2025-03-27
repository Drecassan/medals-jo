import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.analyse_data.podium import list_podium
from scripts.manipulation_data.load import load_data

class TestListPodium(unittest.TestCase):


    def setUp(self):
        self.df_correct = load_data()
        self.df_badType = ["This is a list or string"]
        self.df_empty = pd.DataFrame()
    
    def test_empty_dataframe(self):
        expected = "This dataframe is empty"
        result = list_podium(self.df_empty, type = '1', variable = 'discipline', top = 5)
        self.assertEqual(expected,result)
    
    def test_other_type(self):
        with self.assertRaises(TypeError):
            list_podium(self.df_badType,type = '1', variable = 'discipline', top = 5)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_good_type(self, mock_stdout):
        """We want here the podium of the variable medal_type so the function gives us the podium of medal with the number of medal for each lines
        """
        top = 3
        type = '1'
        vari = 'medal_type'
        excpected_outpout = "Place 1 bronze medal with 385 medals\nPlace 2 silver medal with 330 medals\nPlace 3 gold medal with 329 medals"
        out = list_podium(self.df_correct, type, vari, top)
        self.assertEqual(excpected_outpout,out)

if __name__ == "__main__" :
    unittest.main()
