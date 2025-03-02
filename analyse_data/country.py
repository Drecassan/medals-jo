import pandas as pd
import sys
import os



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from menu import print_menu

from manipulation_data.search import search, cut_data
from analyse_data.country import podium_country, count_country, count_country_discipline
from analyse_data.athlete import podium_athlete, count_athlete
from manipulation_data.clean import clean_data

def count_country(df: pd.DataFrame) -> None :
  (country_data, user_country)=search(df, 'country')
  choice = print_menu(["Total","By medal type"])
  
  if choice == "1" : #total
    total = count_rows(country_data)
    print(f '{user_country} won {total} medal(s)')
  
  else : #by medal type
    count_medal_type(country_data)
    print(f'{user_country} earned {medals[0]} gold medal(s)')
    print(f'{user_country} earned {medals[0]} silver medal(s)')
    print(f'{user_country} earned {medals[0]} bronze medal(s)')
  
def count_country_discipline(df: pd.DataFrame) -> None :
  (country_data, user_country)=search(df, 'country')
  (discipline_data, user_discipline)=search(df, 'discipline')
  country_disipline_data=pd.merge(country_data,discipline_data, on='Discipline')
  
  if country_discipline_data.empty :
    print(f"The country did not win any medals in this discipline")
    break
  
  choice = print_menu(["Total","By medal type"])
  if choice == "1" #total
    total= count_rows(country_discipline_data)
    print(f '{user_country} won {total} medal(s) in {user_discipline}')
    
  else : #by medal type
    medals=count_medal_type(country_discipline_data)
    print(f'{user_country} earned {medals[0]} gold medal(s) in {user_discipline')
    print(f'{user_country} earned {medals[0]} silver medal(s) in {user_discipline}')
    print(f'{user_country} earned {medals[0]} bronze medal(s) in {user_discipline}')


def podium_country(df: pd.DataFrame) -> None:
  choice = print_menu(["Total","By medal type"])
    list_podium(df, choice, 'country', 3)

  
    
        
