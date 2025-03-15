import pandas as pd
import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from interface.menu import print_menu
from manipulation_data.search import search
from manipulation_data.count import count_rows, count_medal_type
from analyse_data.podium import list_podium

from manipulation_data.load import load_data


def count_country(df: pd.DataFrame) -> str:
  """count the number of medals earned by a country 
  takes a dataframe as an argument
  dissociates the count of all the medals and the count by medal type
  and return the result as a string
  deals with errors"""
  
  if not isinstance(df, pd.DataFrame):
        raise TypeError("L'entrée doit être un DataFrame")
  elif df.empty:
    return("This dataframe is empty")
  else:
    (country_data, user_country)=search(df, 'country')
    choice = print_menu(["Total","By medal type"])
  
    if choice == "1" : #total
      total = count_rows(country_data)
      return(f"{user_country} won {total} medal(s)")
  
    elif choice == "2": #by medal type
     medal_gold, medal_silver, medal_bronze =  count_medal_type(country_data)
     return(f'{user_country} earned {medal_gold} gold medal(s)\n{user_country} earned {medal_silver} silver medal(s)\n{user_country} earned {medal_bronze} bronze medal(s)')
  


def count_country_discipline(df: pd.DataFrame) -> str:
  """count the number of medals earned by a country in a specfic discipline
  takes a dataframe as an argument
  dissociates the count of all the medals and the count by medal type
  and return the result as a string
  deals with errors"""
  
  if not isinstance(df, pd.DataFrame):
        raise TypeError("L'entrée doit être un DataFrame")
  elif df.empty:
    return("This dataframe is empty")
  else:
    (country_data, user_country) = search(df, 'country')
    (discipline_data, user_discipline) = search(df, 'discipline')
    country_discipline_data = pd.merge(country_data,discipline_data, on='discipline')
  
    if country_discipline_data.empty :
      return(f"The country did not win any medals in this discipline")
  
    choice = print_menu(["Total","By medal type"])
    if choice == "1": #total
     total= count_rows(country_discipline_data)
     result = f'{user_country} won {total} medal(s) in {user_discipline}'
     return result
    
    else : #by medal type
      medals=count_medal_type(country_discipline_data)
      result = (f'{user_country} earned {medals[0]} gold medal(s) in {user_discipline}\n{user_country} earned {medals[0]} silver medal(s) in {user_discipline}\n{user_country} earned {medals[0]} bronze medal(s) in {user_discipline}')
      return "\n".join(result)


def podium_country(df: pd.DataFrame) -> str :
  """make a podium of country based on the number of medals earned 
  takes a dataframe as an argument
  dissociates the count of all the medals and the count by medal type
  and return the result as a string
  deals with errors
  """
  if not isinstance(df, pd.DataFrame):
    raise TypeError("L'entrée doit être un DataFrame")
  elif df.empty:
    return("This dataframe is empty")
  else:
    choice = print_menu(["Total","By medal type"])
    list_podium(df, choice, 'country', 3)
    result = list_podium(df, choice, 'name', top=3)
    return result
