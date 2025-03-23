import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from manipulation_data.load import load_data


def list_podium(df: pd.DataFrame, type: str, variable: str, top:int) ->str:
    """
    Makes a podium for a given variable based on the number of medals earned.
    Parameters:
      df (pd.dataframe) : The dataframe containing medal information
      variable (str) : the name of the column to rank entities by 
      top (int) : the number of lines to display
    Features:
      - dissociates the count of all the medals and the count by medal type
      - Handles errors
    Returns :
      result (str) : a formatted string
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("L'entrée doit être un DataFrame")
    elif df.empty:
        return("This dataframe is empty")
    else:
        pivot = df.pivot_table(index=variable, columns='medal_type', aggfunc='size', fill_value=0)
        pivot['total']=pivot['gold medal'] + pivot['silver medal'] + pivot['bronze medal']
        result = []
        if type == "1":
            order = pivot.sort_values(by=['total'], ascending=[False]).reset_index()
            for i in range(top):
                result.append(f'Place {i+1} {order.loc[i,variable]} with {order.loc[i,"total"]} medals')
        else:
            order = pivot.sort_values(by=["gold medal", "silver medal", "bronze medal"], 
                                  ascending=[False, False, False]).reset_index()
            for i in range(top):
                result.append(f'Place {i+1} {order.loc[i,variable]} with {order.loc[i,"gold medal"]} gold medals, {order.loc[i,"silver medal"]} silver medals and {order.loc[i,"bronze medal"]} bronze medals')
    return "\n".join(result)
