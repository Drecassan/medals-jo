import sys
import os



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from interface.menu import print_menu

from manipulation_data.search import search, cut_data
from analyse_data.country import podium_country, count_country, count_country_discipline
from analyse_data.athlete import podium_athlete, count_athlete
from manipulation_data.load import load_data
from analyse_data.stat_g import calculate_avg_tot, calculate_avg_cont, show_graph_cont



def app() -> None:
  """ 
  Main function of the application that serves as the user interface 
    for selecting statistics.
  This function displays a menu interface where users can select 
    various statistics related to the dataset, such as statistics by country, 
    athlete, or gender.
  Features :
    Handles errors
  Workflow:
    - Displays the main menu with options for Statistics by Country, Athlete, 
      or Gender.
    - Based on the user's choice, additional sub-menus are displayed 
      to allow further filtering.
    - The user can continue or quit the program at any moment.
    - After each statistic, the user is asked whether they want to continue or 
      quit the application.
  """
  df=load_data()
  gender = print_menu(["Statistics by Gender","No Disctinction"])
  if gender == "1" : #Statistics by Gender
    g = print_menu(["Men","Women"])
    if g == 1: #Men
      df=cut_data(df, 'gender', 'm')
    else :
      df=cut_data(df, 'gender','w')
      
  choice = print_menu(["Statistics by Country", "Statistics by Athlete", 
                         "General statistics"])
  
  
    
  if choice == "1" : #Statistics by Country
    choice1 = print_menu(["Number of medals","Medals count podium"])
    
    if choice1 == "1": #Number of medals
      choice2 = print_menu(["Just by Country","by Discipline"])
      if choice2 == "1" :
        print(count_country(df))
      else : #by Discipline
        print(count_country_discipline(df))
    else : #Podium
      print(podium_country(df))
    
  if choice == "3" : #General statistics
    choice1 = print_menu(["Average number of medals won","Medals by continent"])
    if choice1 == "1":
      choice2 = print_menu(["Total","By contninent"])
      if choice2 == "1":
        print(calculate_avg_tot(df))
      else :
        print(calculate_avg_cont(df))
    else :
      print(show_graph_cont(df))
        
  else : #Statistics by athlete
      choice1 = print_menu(["Number of medals","Medals count podium"])
      if choice1 == "1" : #Number of medals
        print(count_athlete(df))
      else : #Podium
        print(podium_athlete(df))
    
  #end of the program
  b = input("Quit(1) or continue(2) ? :")
  while b !="1" and b!="2" and k<15:
      b = input("Quit(1) or continue(2) ? :")
      k=k+1
  if b=="2":
    app()
  print("All the best")
