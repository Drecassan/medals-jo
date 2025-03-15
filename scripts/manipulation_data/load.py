import pandas as pd

def load_data() -> pd.Dataframe :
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

  #url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 
  df = pd.read_csv(data/Paris2024.csv, delimiter=';')
  df.columns = [col.lower() for col in df.columns]
  
  string_columns = df.select_dtypes(include='object').columns.tolist()
  for column in string_columns:
    df[column] = df[column].apply(lambda x: unidecode(x.strip().lower()) if isinstance(x, str) else x))
  return(df)
