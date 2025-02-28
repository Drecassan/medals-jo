import pandas as pd

url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 

df = pd.read_csv(url, delimiter=';')

def search(variable : str) :
    """
    filter on a specifioc value from a specific variable
    
    ----
    enter : 'variable' is the name of one of the columns in the data frame

    The program asks us a value that the variable can take

    then this function returns the data frame with thiss filter (user_choice) and

    the value that the user choose (user_choice)

    """
    while variable not in df.columns :
        print(df.columns)
        variable = input(f"There is no variable named {variable} in this data frame.\n Please select a good one :")
    var_vals = df[variable].unique()
    print(df[variable].unique())
    user_choice = input(f"Choose a variable in the list above : ")
    while user_choice not in var_vals :
        print(df[variable].unique())
        user_choice = input(f"Error, please select a good value : ")
    choice_data = df[df[variable] == user_choice]
    return(choice_data, user_choice)    