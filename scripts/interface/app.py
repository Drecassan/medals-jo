import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from interface.menu import print_menu
from manipulation_data.search import search, cut_data
from manipulation_data.load import load_data
from analyse_data.country import podium_country, count_country, count_country_discipline
from analyse_data.athlete import podium_athlete, count_athlete
from analyse_data.general_statistics import calculate_average_total, calculate_average_continent, show_graph_continent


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

  #Statistics by Gender
  gender = print_menu(["Statistics by Gender","No Disctinction"])
  if gender == "1" : 
    g = print_menu(["Men","Women"])
    if g == "1": #Men
      df=cut_data(df, 'gender', 'm')
    else :
      df=cut_data(df, 'gender','w')

  #Beginning of the tree structure    
  choice = print_menu(["Statistics by Country", "Statistics by Athlete", 
                         "General Statistics"])
   
  #Statistics by Country  
  if choice == "1" : 
    choice1 = print_menu(["Number of medals","Medals count podium"])
    
    #Number of medals
    if choice1 == "1": 
      choice2 = print_menu(["All disciplines combined","by Discipline"])
      #all the medals
      if choice2 == "1" :
        print(count_country(df)) 
      #separated by Discipline
      else : 
        print(count_country_discipline(df))
    
    #Podium of countries
    else : 
      print(podium_country(df))

  #General statistics
  elif choice == "3" : 
    choice1 = print_menu(["Average number of medals won","Medals by continent"])

    #Average number of medals
    if choice1 == "1":
      choice2 = print_menu(["All continents combined","By continent"])
      #all the medals
      if choice2 == "1":
        print(calculate_average_total(df))
      #separated by continent
      else :
        print(calculate_average_continent(df))
    
    #Podium of continents
    else :
      show_graph_continent(df)

  #Statistics by athlete      
  else : 
      choice1 = print_menu(["Number of medals","Medals count podium"])
      #Number of medals
      if choice1 == "1" : 
        print(count_athlete(df))
      #Podium of athletes
      else : 
        print(podium_athlete(df))
    
  #end of the program
  b = input("\n Quit(1) or continue(2) ? : ")
  k=0
  while b !="1" and b!="2" and k<15:
      b = input("Quit(1) or continue(2) ? :")
      k=k+1
  if b=="2":
    app()
  exit("All the best")
