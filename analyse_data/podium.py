import pandas as pd


def list_podium(df: pd.DataFrame, type: str, variable: str, top:int) -> None:
    pivot = df.pivot_table(index=variable, columns='Medal_type', aggfunc='size', fill_value=0)
    pivot['Total']=pivot['Gold Medal'] + pivot['Silver Medal'] + pivot['Bronze Medal']
    if type == "1":
        order = pivot.sort_values(by=['Total'], ascending=[False]).reset_index()
        for i in range(top):
        print(f"Place {i+1} {order.loc[i,variable]} with {order.loc[i,Total]} medals")
    else:
        order = pivot.sort_values(by=["Gold Medal", "Silver Medal", "Bronze Medal"], 
                              ascending=[False, False, False]).reset_index()
        for i in range(top):
        print(f'Place {i+1} {order.loc[i,variable]} with {order.loc[i,"Gold Medal"]} gold medals, {order.loc[i,"Silver Medal"]} silver medals and {order.loc[i,"Bronze Medal"] bronze medals}')

  
