import pandas as pd
import sys
import os
import matplotlib.pyplot as plt

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from interface.menu import print_menu
from manipulation_data.search import search, cut_data
from manipulation_data.load import load_data
from manipulation_data.count import count_rows, count_medal_type
from analyse_data.podium import list_podium
from manipulation_data.constants import EUROPE, ASIA, OCEANIA, REFUGEE, AFRICA, AMERICA, INDEPENDENT

def calculate_average_total(df : pd.DataFrame, choice : str ='ask') -> str:
  """
  Calculates the average number of medals earned by countries with the option to 
  differentiate between medal types (gold, silver, bronze).
  Parameters :
    data (pd.DataFrame): the input dataframe
    choice (str) : a parameter that determines the type of calculation (requested
                  if not specified)
  Features :
    - Handles errors
    - Can calculate with the total of the medals or 
      differentiates between gold, silver and bronze medals
  Returns :
    str: A formatted string showing the average number of medals or the average 
        of each medal type
  """
  if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a DataFrame")
  elif df.empty:
        return("This dataframe is empty")
  else:

    if choice == 'ask':
     choice = print_menu(["All medal types combined","By medal type"])    
    #All medal types combined
    if choice == "1":
      agg = df.groupby('country').size().reset_index(name='medals')
      result = round(agg['medals'].mean())
      return(f'On average, countries earned {result} medals')
    #By medal type
    else :
      pivot = df.pivot_table(index='country', columns='medal_type', aggfunc='size', fill_value=0)
      gold = round(pivot['gold medal'].mean())
      silver = round(pivot['silver medal'].mean())
      bronze = round(pivot['bronze medal'].mean())
      return(f'On average, countries earned {gold} gold medals, {silver} silver medals and {bronze} bronze medals')

def calculate_average_continent(data : pd.DataFrame) -> str:
  """
  Calculates the average number of medals earned by continent with the option to 
  differentiate between medal types (gold, silver, bronze).
  Parameters :
    data (pd.DataFrame): the input dataframe
  Features :
    - Handles errors
    - Can calculate with the total of the medals or 
      differentiates between gold, silver and bronze medals
  Returns :
    str: A formatted string showing the average number of medals or the average 
        of each medal type
  """
  if not isinstance(data, pd.DataFrame):
        raise TypeError("L'entrée doit être un DataFrame")
  elif data.empty:
        return("This dataframe is empty")
  else:
    choice = '1'
    eu = cut_data(data, 'country', EUROPE)
    result_eu = calculate_average_total(eu, choice)
  
    asi = cut_data(data, 'country', ASIA)
    result_as = calculate_average_total(asi, choice)
  
    am = cut_data(data, 'country', AMERICA)
    result_am = calculate_average_total(am, choice)
  
    oc = cut_data(data, 'country', OCEANIA)
    result_oc = calculate_average_total(oc, choice)
  
    ref = cut_data(data, 'country', REFUGEE)
    result_ref = calculate_average_totalge_total(ref, choice)
  
    ind = cut_data(data, 'country', INDEPENDENT)
    result_ind = calculate_average_total(ind, choice)
  
    africa = cut_data(data, 'country', AFRICA)
    result_af = calculate_average_total(africa, choice)
  
    return(f'In Europe : \n {result_eu}\nIn Asia: \n{result_as}\nIn America: \n {result_am}\nIn Oceania: \n {result_oc}\nIn Africa: \n {result_af}\nFor the Refugees: \n {result_ref}\nFor the independents: \n {result_ind}')

def show_graph_continent(data : pd.DataFrame) -> None:
  """
  Shows the number of medals earned by continent with the option to 
  differentiate between medal types (gold, silver, bronze) as a chart.
  Parameters :
    data (pd.DataFrame): the input dataframe
  Features :
    - Handles errors
    - Can show the total of the medals or 
      differentiates between gold, silver and bronze medals
  """

  data['cont']=data['country'].apply(lambda x: 'europe' if x in (EUROPE) else 
                                     ('america' if x in (AMERICA) else
                                     ('asia' if x in (ASIA) else
                                     ('africa' if x in (AFRICA) else
                                     ('oceania' if x in (OCEANIA) else
                                     ('refugee' if x in (REFUGEE) else 'independent'))))))
  
  choice = print_menu(["All medal types combined","By medal type"])
  #All medal types combined
  if choice =="1":
    agg = data.groupby('cont').size().reset_index(name='medals')
    plt.pie(agg['medals'], labels=agg['cont'])
    plt.title("Medals earned by continent")
    plt.show()
  #By medal type
  else :
    pivot = data.pivot_table(index='cont', columns='medal_type', aggfunc='size', fill_value=0).reset_index()
    plt.subplot(131)
    plt.pie(pivot['gold medal'], labels=pivot['cont'])
    plt.title("Gold medals earned by continent")
    plt.subplot(132)
    plt.pie(pivot['silver medal'], labels=pivot['cont'])
    plt.title("Silver medals earned by continent")
    plt.subplot(133)
    plt.pie(pivot['bronze medal'], labels=pivot['cont'])
    plt.title("Bronze medals earned by continent")
    plt.show()

