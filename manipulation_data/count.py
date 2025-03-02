import pandas as pd

def count_medal_type(data: pd.DataFrame):
    medal_gold = data[data['medal_type']=="Gold Medal"].shape[0]
    medal_silver = data[data['medal_type']=="Silver Medal"].shape[0]
    medal_bronze = data[data['medal_type']=="Bronze Medal"].shape[0]
    return(medal_gold, medal_silver, medal_bronze)
  
def count_rows(data: pd.DataFrame):
    if not isinstance(data, pd.DataFrame):
        raise TypeError("L'entrée doit être un DataFrame")
    return data.shape[0]


