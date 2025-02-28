import pandas as pd

from manipulation_data/search import search

def count_rows(data: pd.DataFrame) -> None :
  
    total=data.shape[0]
    if total==1:
        print(f"There is {total} medal earned")
    else :
        print(f"There are {total} medals earned")

def count_medal_type(data: pd.DataFrame) -> None:
    medal_gold = data[data['Medal_type']=="Gold Medal"].shape[0]
    medal_silver = data[data['Medal_type']=="Silver Medal"].shape[0]
    medal_bronze = data[data['Medal_type']=="Bronze Medal"].shape[0]
    print(f"Total gold medals earned : {medal_gold}")
    print(f"Total silver medals earned : {medal_silver}")
    print(f"Total bronze medals earned : {medal_bronze}")

def list_podium(df: pd.DataFrame,type: int, variable: str, top:int) -> None:
    pivot = df.pivot_table(index=variable, columns='Medal_type', aggfunc='size', fill_value=0)
    pivot['Total']=pivot['Gold Medal'] + pivot['Silver Medal'] + pivot['Bronze Medal']
    if type == "1":
        order = pivot.sort_values(by=['Total'], ascending=[False]).reset_index()
        for i in range(top):
        print(f"Place {i+1} {order.loc[i,variable]}")
    else:
        order = pivot.sort_values(by=["Gold Medal", "Silver Medal", "Bronze Medal"], 
                              ascending=[False, False, False]).reset_index()
        for i in range(top):
        print(f"Place {i+1} {order.loc[i,variable]}")
        
def count_medal_athlete(data: pd.Data.Frame, type : int) -> None:
  Name=search('Name')
  #select an athlete
  (athlete_data, user_athlete)=search('Name')
  if athlete_data.empty :
    print(f"The athlete did not win any medals in this discipline")
    break
  elif type == "1" :
    count_rows(athlete_data)
  else :
    count_medal_type(athlete_data)
    
    
def list_top(data: pd.Data.Frame, type: int, top: int)-> None:


  top = input("How many athlete do you want ? ")
  list_podium(data,type,'Name', top)
  
    
        

#sert plus à rien