############################################
## File:menu.py
## Database : Paris Olympic Games 2024
## Description: fonctions menu of the algorithm 
## Date DDMMYYYY : 13/02/2025
## Version : 1
############################################ 

def print_menu(option : list[str]) -> str :
  """print a choice menu.
  takes a list of options (str) as an argument and returns an int (the choice) as s string.
  if the user makes too many errors or chooses to exit, the function quits the app"""
  
  list = [f"{i}" for i in range(1,len(option)+1)]+['#']
  k=0
  choice=0
  for i in range(len(option)) :
    print(f"{i+1}. {option[i]}")
  while (choice not in list) and (k<15):
    choice = input("Please select an option, (if you want to quit, please press #) :")
    k= k+1
    if choice not in list:
      print("this is not an option")
  if k>=15 :
    exit("Too many errors")
  elif choice == "#":
    exit("All the best")
  else:
    return(choice)
