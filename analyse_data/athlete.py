import pandas as pd

def count_athlete(data: pd.Data.Frame, type : int) -> None:
  (athlete_data, user_athlete)=search(data, 'Name')
  choice = print_menu(["Total","By medal type"])
  
  if choice == "1" : #total
    total = count_rows(athlete_data)
    print(f '{user_athlete} earned {total} medal(s)')
  
  else : #by medal type
    count_medal_type(country_data)
    print(f'{user_athlete} earned {medals[0]} gold medal(s)')
    print(f'{user_athlete} earned {medals[0]} silver medal(s)')
    print(f'{user_athlete} earned {medals[0]} bronze medal(s)')
    

def podium_athlete(data: pd.Data.Frame, type: str, top: int)-> None:
  k=0
  while k<15:
    try:
        top = int(input("How many athletes do you want (integer) ? "))
        break
    except ValueError:
        print("Please enter a valid number (integer).")
        k=k+1
  if k==15:
    print("Too many errors")
    exit()   
    
  choice = print_menu(["Total","By medal type"])
  list_podium(df, choice, 'Name', top)
