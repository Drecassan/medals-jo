import pandas as pd


def list_podium(df: pd.DataFrame, type: str, variable: str, top:int):
    pivot = df.pivot_table(index=variable, columns='medal_type', aggfunc='size', fill_value=0)
    pivot['total']=pivot['Gold Medal'] + pivot['Silver Medal'] + pivot['Bronze Medal']
    result = []
    if type == "1":
        order = pivot.sort_values(by=['total'], ascending=[False]).reset_index()
        for i in range(top):
            result.append(f'Place {i+1} {order.loc[i,variable]} with {order.loc[i,"total"]} medals')
    else:
        order = pivot.sort_values(by=["Gold Medal", "Silver Medal", "Bronze Medal"], 
                              ascending=[False, False, False]).reset_index()
        for i in range(top):
            result.append(f'Place {i+1} {order.loc[i,variable]} with {order.loc[i,"Gold Medal"]} gold medals, {order.loc[i,"Silver Medal"]} silver medals and {order.loc[i,"Bronze Medal"]} bronze medals')
    return result
