############################################
## File:menu.py
## Database : Paris Olympic Games 2024
## Description: fonctions menu of the algorithm 
## Date DDMMYYYY : 13/02/2025
## Version : 1
############################################ 

def print_menu(option : list[str]) -> str :
  """
  Prints a choice menu with a list of options and returns the user's selection 
  as a string.
  Parameters :
    options (list[str]) : A list of options (strings) from which the user can choose.
  Features :
    - The user can quit by entering "#" (exits the app).
    - If the user makes too many invalid attempts (15), the app exits.
  Returns :
    choice (str) : The user's selected option as a string (the corresponding number or "#").
  """
  
  list = [f"{i}" for i in range(1,len(option)+1)]+['#']
  k=0
  choice=0
  for i in range(len(option)) :
    print(f"{i+1}. {option[i]}")
  while (choice not in list) and (k<15):
    choice = input("Please select an option, (if you want to quit, please press #) : ")
    print()
    k= k+1
    if choice not in list:
      print("this is not an option")
  if k>=15 :
    return("Too many errors")
  elif choice == "#":
    return("All the best")
  else:
    return(choice)
