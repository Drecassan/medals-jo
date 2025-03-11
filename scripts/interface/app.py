import sys
import os



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from interface.menu import print_menu

from manipulation_data.search import search, cut_data
from analyse_data.country import podium_country, count_country, count_country_discipline
from analyse_data.athlete import podium_athlete, count_athlete
from interface.welcome import write_welcome
from manipulation_data.clean import clean_data



df=clean_data()

#Menu 
def app() -> None:
  write_welcome() 
  
  choice = print_menu(["Statistics by Country", "Statistics by Athlete", "Statistics by gender"])
    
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
