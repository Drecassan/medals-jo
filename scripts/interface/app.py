import sys
import os



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from interface.menu import print_menu

from manipulation_data.search import search, cut_data
from analyse_data.country import podium_country, count_country, count_country_discipline
from analyse_data.athlete import podium_athlete, count_athlete
from manipulation_data.load import load_data



df=load_data()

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
  
  choice = print_menu(["Statistics by Country", "Statistics by Athlete", 
                        "Statistics by gender", "General statistics"])
    
  if choice == "3" : #Statistics by Gender
    choice1 = print_menu(["Men","Women"])
    if choice1 == 1: #Men
      df2=cut_data(df, 'gender', 'M')
    else :
      df2=cut_data(df, 'gender','W')
      
    choice2 = print_menu(["Number of medals","Medals count podium"])
    if choice2 == "1" : #Number of medal
      choice3 = print_menu(["Just by Gender","by Discipline"])
      if choice3 == "1" :
        print(count_country(df2))
      else : #by Discipline
        print(count_country_discipline(df2))
    else : #Podium
      print(podium_country(df2))
  
  else : 
    choice1 = print_menu(["Number of medals","Medals count podium"])
    
    if choice == "1" : #Statistics by Country
      if choice1 == "1": #Number of medals
        choice2 = print_menu(["Just by Country","by Discipline"])
        if choice2 == "1" :
          print(count_country(df))
        else : #by Discipline
          print(count_country_discipline(df))
      else : #Podium
        print(podium_country(df))
    
  if choice == "4" : #General statistics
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
