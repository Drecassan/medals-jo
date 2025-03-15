import pandas as pd

def load_data() -> pd.Dataframe :
  """ Load CSV file from the data directory, rename columns
  return a dataframe """

  #url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 
  df = pd.read_csv(data/Paris2024.csv, delimiter=';')
  df.columns = [col.lower() for col in df.columns]
  return(df)
