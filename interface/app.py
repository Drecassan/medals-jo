import pandas as pd
from menu import print_menu
from ..manipulation_data/search import search, cut_data
from ..analyse_data/country import podium_country, count_country, count_countr_discipline
from ..analyse_data/athlete import podium_athlete, count_athlete
from welcom import write_welcom

# Load CSV file from url
url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 

df = pd.read_csv(url, delimiter=';')

#Menu 
def app() -> None:
  write_welcom() 
  
  choice = print_menu(["Statistics by Country", "Statistics by Athlete", "Statistics by gender"])
    
  if choice == "3" : #Statistics by Gender
    choice1 = print_menu(["Men","Women"])
    if choice1 == 1: #Men
      df2=cut_data(df, 'Gender', 'M')
    else :
      df2=cut_data(df, 'Gender','W')
      
    choice2 = print_menu(["Number of medals","Medals count podium"])
    if choice2 == "1" #Number of medals
      choice3 = print_menu(["Just by Gender","by Discipline"])
        if choice3 == "1" :
          count_country(df2)
        else : #by Discipline
          count_country_discipline(df2)
    else : #Podium
      podium_country(df2)
  
  else : 
    choice1 = print_menu(["Number of medals","Medals count podium"])
    
    if choice == "1" : #Statistics by Country
      if choice1 == "1" #Number of medals
        choice2 = print_menu(["Just by Country","by Discipline"])
          if choice2 == "1" :
            count_country(df)
          else : #by Discipline
            count_country_discipline(df)
      else : #Podium
        podium_country(df)
        
    else : #Statistics by athlete
      if choice1 == "1" #Number of medals
        count_athlete(df)
      else : #Podium
        podium_athlete(df)
    
    #end of the program
    b = input("Quit(1) or continue(2) ? :")
    while b !="1" and b!="2" and k<15:
        b = input("Quit(1) or continue(2) ? :")
        k=k+1
    if b == "1" or k==15 :
        break
print("All the best")
      
    
