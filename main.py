############################################
## File:main.py
## Database : Paris Olympic Games 2024
## Description: Script that shows the total of medals earned by a Country 
## Date DDMMYYYY : 10/02/2025
## Version : 1
############################################

import pandas as pd
from menu import print_menu

# Load CSV file from url 
url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 

df = pd.read_csv(url, delimiter=';')

#Menu 

while True :
    print("What would you like to do ?")
    print("1. Number of medals by country")
    print("2. Medals count podium")
    print("3. Quit")
    choice = print_menu(["Number of medals by country","Medals count podium","Quit"])
    choice = input("Please select an option : ")

    if choice == "1": #Number of medals by country
        print("1. total")
        print("2. by discipline")
        print("3. by medal type")
        print("4. Quit")
        choice1 = input("Please select an option : ")
        while choice1 != "1" and choice1 !="2" and choice1 !="3" and choice1 !="4" :
            choice1 = input("Please select an option : ")

        if choice1 == "4":
            break

        #select a country
        user_country = "blah blah" #condition to enter the loop
        while df[df['Country'] == user_country].empty :
            #Ask the User to choose a Country 
            user_country = input("Choose a Country :" )
            # filter Country by the input of the user
            country_data = df[df['Country'] == user_country]
            if df[df['Country'] == user_country].empty :
                print(f"There's no Country named like this in this database")
             
        if choice1 == "1" :     
            # Count the total medals of the chosen country 
            total_medals = country_data.shape[0]
            print(f"Total medals for {user_country}: {total_medals}")
         
        elif choice1 == "2" : #medals by discipline
            print("1. total")
            print("2. by medal type")
            print("3. Quit")
            choice2 = input("Please select an option : ")
            while choice2 != "1" and choice2 != "2" and choice2 != "3" :
                choice2 = input("Please select an option : ")
            
            if choice2 == "3" :
                break    

            #select a discipline
            user_discipline = "blah blah"
            while df[df['Discipline'] == user_discipline].empty :
                #Ask the User to choose a Discipline 
                print(df['Discipline'].unique())
                user_discipline = input("Choose a discipline :" )
                # filter discipline by the input of the user
                discipline_data = df[df['Discipline'] == user_discipline]
                if df[df['Discipline'] == user_discipline].empty :
                    print(df['Discipline'].unique())
                    print(f"There's no Discipline named like this in this database")

            if country_data[country_data['Discipline'] == user_discipline].empty :
                    print(f"The country did not win any medals in this discipline")
                    break
            elif choice2 == "1" :    
                # Count the total medals of the chosen discipline 
                total_medals = discipline_data.shape[0]
                print(f"Total medals for {user_country} in {user_discipline}: {total_medals}")
            
            elif choice2 == "2" :
                # count the medals by medal type in a discipline
                medal_gold = discipline_data[discipline_data['Medal_type']=="Gold Medal"].shape[0]
                medal_silver = discipline_data[discipline_data['Medal_type']=="Silver Medal"].shape[0]
                medal_bronze = discipline_data[discipline_data['Medal_type']=="Bronze Medal"].shape[0]
                print(f"Total gold medals for {user_country} in {user_discipline}: {medal_gold}")
                print(f"Total silver medals for {user_country} in {user_discipline}: {medal_silver}")
                print(f"Total bronze medals for {user_country} in {user_discipline}: {medal_bronze}")
            

        elif choice1 == "3" :
            #count the medals by medal type
            medal_gold = country_data[country_data['Medal_type']=="Gold Medal"].shape[0]
            medal_silver = country_data[country_data['Medal_type']=="Silver Medal"].shape[0]
            medal_bronze = country_data[country_data['Medal_type']=="Bronze Medal"].shape[0]
            print(f"Total gold medals for {user_country} : {medal_gold}")
            print(f"Total silver medals for {user_country} : {medal_silver}")
            print(f"Total bronze medals for {user_country} : {medal_bronze}")
 
 
    elif choice == "2":
        print("1. by Gold medal")
        print("2. by total")
        print("3. Quit")
        choice1 = input("Please select an option : ")
        
        while choice1 != "1" and choice1 != "2" and choice1 !="3" :
            choice1 = input("Please select an option : ")
        
        if choice1 =="3":
            break
            
        pivot = df.pivot_table(index='Country', columns='Medal_type', aggfunc='size', fill_value=0)
        pivot['Total']=pivot['Gold Medal'] + pivot['Silver Medal'] + pivot['Bronze Medal']

        if choice1 == "1":
            order = pivot.sort_values(by=['Total'], ascending=[False]).reset_index()
            print(f"First place {order.loc[0,'Country']}")
            print(f"Second place {order.loc[1,'Country']}")
            print(f"Third place {order.loc[2,'Country']}")
        
        elif choice1 == "2":
            order = pivot.sort_values(by=["Gold Medal", "Silver Medal", "Bronze Medal"], 
                                  ascending=[False, False, False]).reset_index()
            print(f"First place {order.loc[0,'Country']}")
            print(f"Second place {order.loc[1,'Country']}")
            print(f"Third place {order.loc[2,'Country']}")
        

    elif choice == "3":
        break
    
    else:
        print("invalid choice")
        continue 

    b = input("Quit(1) or continue(2) ? ")
    while b !="1" and b!="2" :
        b = input("Quit(1) or continue(2) ? ")
    if b == "1" :
        break

print("All the best")
