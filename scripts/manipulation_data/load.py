import pandas as pd
import sys
import os
from unidecode import unidecode

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

#from manipulation_data.constants import URL

def load_data() -> pd.DataFrame :
  """ 
  Load CSV file from the 'data' directory, rename the columns to lowercase and
  clean string columns by removing accents, whitespace and coverting text 
  to lowercase
  Features :
    - This function assumes the file 'Paris2024.csv' is located in the 'data' 
      directory. 
    - The columns of the CSV file are renamed to lowercase to standardize 
      the column names.
    - All string columns are cleaned : accents and whitespace are removed and all
      characters are converted to lowercase.
  Returns
  df (pd.dataframe) : the loaded DataFrame with columns renamed to lowercase and 
                      cleaned string columns. 
  """

  df = pd.read_csv('data/Paris2024.csv', delimiter=';')
  df.columns = [col.lower() for col in df.columns]
  
  string_columns = df.select_dtypes(include='object').columns.tolist()
  for column in string_columns:
    df[column] = df[column].apply(lambda x: unidecode(x.strip().lower()) if isinstance(x, str) else x)
   
  df=df.loc[~df["name"].isin(df["country"])]
  return(df)
