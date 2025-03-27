##############################
# File tests for the file menu#          
##############################
import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.interface.menu import print_menu


class Test_print_menu(unittest.TestCase):
    """
    Tester tous les cas possible de la fonction print_menu
    """
    def setUp(self):
        self.option_correct = ['Option A','Option B']
        self.option_incorrect = 89
    
    def test_good_type(self):
        with self.assertRaises(TypeError):
            print_menu(self.option_incorrect)
    
    @patch('builtins.input', side_effect=['1'])
    def test_good_type_good_input(self,mock_input):
        """good menu with a good option, here option 1 for the options : ['Option A','Option B']
        """
        expected = '1'
        result = print_menu(self.option_correct)
        self.assertEqual(expected,result)
    
    @patch('builtins.input', side_effect=['3']*15)
    def test_good_type_bad_inputs(self,mock_input):
        """ test if we put 15 bad inputs
        """
        expected = "Too many errors"
        result = print_menu(self.option_correct)
        self.assertEqual(expected,result)
    
    @patch('builtins.input', side_effect=['#'])
    def test_good_type_charp(self,mock_input):
        """test if the function ends if we put a # insted of a number for an option
        """
        expected = "All the best"
        result = print_menu(self.option_correct)
        self.assertEqual(expected,result)
    

    

        
if __name__ == "__main__":
    unittest.main()