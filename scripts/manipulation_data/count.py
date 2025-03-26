import pandas as pd

def count_medal_type(data: pd.DataFrame)-> tuple[int,int,int]:
    """
    Counts the number of medals earned from a given DataFrame by medal type (gold, silver, bronze).
    Parameters:
        df (pd.DataFrame): A DataFrame containing medal information, ideally a subset.
    Returns:
        tuple[int, int, int]: The number of gold, silver, and bronze medals.
    """
    
    medal_gold = data.loc[data['medal_type']=="gold medal"].shape[0]
    medal_silver = data.loc[data['medal_type']=="silver medal"].shape[0]
    medal_bronze = data.loc[data['medal_type']=="bronze medal"].shape[0]
    return(medal_gold, medal_silver, medal_bronze)
  
def count_rows(data: pd.DataFrame)-> int:
    """
    Counts the total number of medals earned from a given DataFrame.
    Parameters:
        data (pd.DataFrame): A DataFrame containing medal information, ideally a subset.
    Features:
      - Handles errors
    Returns:
        int: The total number of medals.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a DataFrame")
    return data.shape[0]


