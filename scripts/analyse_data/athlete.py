
import pandas as pd
import sys
import os



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from interface.menu import print_menu

from manipulation_data.search import search
from manipulation_data.load import load_data
from manipulation_data.count import count_rows, count_medal_type
from analyse_data.podium import list_podium



import pandas as pd

def count_athlete(data: pd.DataFrame) -> str:
  """count the number of medals earned by an athlete 
  takes a dataframe as an argument
  dissociates the count of all the medals and the count by medal type
  and return the result as a string
  deals with errors"""

  if not isinstance(data, pd.DataFrame):
        raise TypeError("L'entrée doit être un DataFrame")
  elif data.empty:
    return("This dataframe is empty")
  else:
    athlete_data, user_athlete=search(data, 'name')
    choice = print_menu(["Total","By medal type"])
  
    if choice == "1" : #total
      total = count_rows(athlete_data)
      return(f'{user_athlete} earned {total} medal(s)')
    else : #by medal type
      medal_gold, medal_silver, medal_bronze  = count_medal_type(athlete_data)
      return(f'{user_athlete} earned {medal_gold} gold medal(s)\n{user_athlete} earned {medal_silver} silver medal(s)\n{user_athlete} earned {medal_bronze} bronze medal(s)')
    

def podium_athlete(data: pd.DataFrame)-> str :
  """make a podium of athlete based on the number of medals earned 
  takes a dataframe as an argument
  dissociates the count of all the medals and the count by medal type
  and return the result as a string
  deals with errors
  """
  if not isinstance(data, pd.DataFrame):
    raise TypeError("L'entrée doit être un DataFrame")
  elif data.empty:
    return("This dataframe is empty")
  else:
    k=0
    top =0
    while k < 15 and (top > 50 or top <= 0):
        try:
            top = int(input("How many athletes do you want to see (integer) ? :"))
        except ValueError:
            top = 0  # Gère le cas où l'utilisateur entre autre chose qu'un entier
        k += 1
    if k==15:
      exit("Too many errors")
    else:
      choice = print_menu(["Total","By medal type"])
      result = list_podium(data, choice, 'name', top)
      return result
  
