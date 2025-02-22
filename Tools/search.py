import pandas as pd

def search(variable):
    k=0
    user_choice = "blah blah" #condition to enter the loop
    while (df[df[variable] == user_choice].empty) and (k<15) :
    #Ask the User to choose a value 
        print(df[variable].unique())
        user_choice = input(f"Choose a {variable} :" )
    # filter the variables by the input of the user
        choice_data = df[df[variable] == user_choice]
        if df[df[variable] == user_choice].empty :
            print(f"There's no {variable} named like this in this database")
        k+=1
    if k==15:
        print("Too many errors")
        exit()
    return(choice_data,user_choice)