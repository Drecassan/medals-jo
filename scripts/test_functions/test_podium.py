import pandas as pd
import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyse_data.country import count_country, count_country_discipline, podium_country
from manipulation_data.clean import clean_data
