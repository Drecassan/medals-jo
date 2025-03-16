import pandas as pd
from unidecode import unidecode

def search(df: pd.DataFrame, variable: str) -> tuple[pd.Dataframe, str]:
  """ 
  Searches for a value in a given columns and returns a filtered subset of 
  the Dataframe
  Parameters :
    df (pd.DataFrame) : The unput DataFrame
    variable (str) : The column name inn wich to search for a value
  Features :
    Handles errors
  Returns :
    tuple[pd.DataFrame, str]: 
      - A subset of the Dataframe filtered by the chose value
      - The value chosen by the user 
  """
    k=0
    user_choice = None #condition to enter the loop
    while (df[df[variable] == user_choice].empty) and (k<15) :
    #Ask the User to choose a value  
        print(df[variable].unique())
        user_choice = input(f"Choose a {variable} :" )
        user_choice=unidecode(user_choice.strip().lower()) #no case sensitive
    # filter the variables by the input of the user
        choice_data = cut_data(df,variable, user_choice)
        if df[df[variable] == user_choice].empty :
            print(f"There's no {variable} named like this in this database")
        k+=1
    if k==15:
        return("Too many errors")
    return(choice_data,user_choice)
  
def cut_data(df: pd.DataFrame, variable:str, user_choice:str) ->dataframe:
  """ 
  Cuts the dataframe in a subset based on a given variable and user choice.
  Parameters :
    df (pd.DataFrame): the input DataFrame
    variable (str) : the column name the filter by.
    user_choice (str) :the value to filter for in the specified column.
  Features :
    - Handles errors
    - Takes charge of lists and strings
  Returns :
    choice_data (pd.DataFrame) : A subset of the original DataFrame containing 
                                only the rows where the specified column matches
                                the given value. 
  """
  if isinstance(user_choice, str) :
    choice_data = df[df[variable] == user_choice]
  elif isinstance(user_choice, list):
    choice_data = df[df[variable].isin(user_choice)]
  return(choice_data)
  
