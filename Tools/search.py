import pandas as pd

url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 

df = pd.read_csv(url, delimiter=';')


def search(variable: str):
    """
    research 
    """
    k=0
    user_choice = "initialisation for loop" #condition to enter the loop
    while (df[df[variable] == user_choice].empty) and (k<15) :
    #Ask the User to choose a value 
        print(df[variable].unique())
        user_choice = input(f"Choose a {variable} :" )
    # filter the variables by the input of the user
        choice_data = df[df[variable] == user_choice]
        if variable not in df.columns :
            print(f"There's no {variable} named like this in this database")
        k+=1
    if k==15:
        print("Too many errors")
        exit()
    return(choice_data,user_choice)





def search_2(variable : str) :
    while variable not in df.columns :
        print(df.columns)
        variable = input(f"There is no variable named {variable} in this data frame.\n Please select a good one :")
    var_vals = df[variable].unique()
    print(df[variable].unique())
    user_choice = input(f"Choose a variable in the list above : ")
    while user_choice not in var_vals :
        user_choice = input(f"Error, please select a good value : ")
    choice_data = df[df[variable] == user_choice]
    return(choice_data, user_choice)    

print(search_2('Coucou'))