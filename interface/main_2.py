############################################
## File:main.py
## Database : Paris Olympic Games 2024
## Description: Script that shows the total of medals earned by a Country 
## Date DDMMYYYY : 10/02/2025
## Version : 1
############################################
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
from menu import print_menu
from manipulation_data.search import search
from analyse_data.analyse import count_rows, count_medal_type, list_podium, list_top
from analyse_data.athlete import count_athlete

# Load CSV file from url
url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 

df = pd.read_csv(url, delimiter=';')

#Menu 

while True :
    choice = print_menu(["Number of medals by country","Medals count podium by country","Number of medals for an athlete", "Medals count podium by athlete"])

    if choice == "1": #Number of medals by country
        choice1 = print_menu(["Total","By discipline","By medal type"])
        if choice1 == "#":
            break

        #select a country
        (country_data, user_country)=search('Country') 
        if choice1 == "1" :     
            # Count the total medals of the chosen country 
            count_rows(country_data)
     
        elif choice1 == "2" : #medals by discipline
            choice2 = print_menu(["Total","By medal type"])
        
            if choice2 == "#" :
                break    

        #select a discipline
            (discipline_data, user_discipline)=search('Discipline')
            country_discipline_data=pd.merge(country_data,discipline_data, on='Discipline')
            if country_discipline_data.empty :
                    print(f"The country did not win any medals in this discipline")
                    break
            elif choice2 == "1" :    
            # Count the total medals of the chosen discipline 
                count_rows(country_discipline_data)
            
            elif choice2 == "2" :
            # count the medals by medal type in a discipline
                count_medal_type(country_discipline_data)
            

        elif choice1 == "3" :
        #count the medals by medal type
            count_medal_type(country_data)
 
    elif choice == "2":
        choice1 = print_menu(["By Gold medal","By total of medals"])

        if choice1 =="#":
            break
        else :
            list_podium(df,choice1,'Country',3)
        
    elif choice == "3":
      choice1=print_menu["All","By medal_type"]
      if choice1 == "#":
            break
      else :
        count_athlete(df, choice1)
    elif choice == "4":
        choice1 = print_menu(["By Gold medal","By total of medals"])

        if choice1 =="#":
            break
        else :
            list_top(df,choice1)
      
    elif choice == "#":
        break

    b = input("Quit(1) or continue(2) ? :")
    while b !="1" and b!="2" :
        b = input("Quit(1) or continue(2) ? :")
    if b == "1" :
        break
print("All the best")

#b
