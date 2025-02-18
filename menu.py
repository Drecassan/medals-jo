############################################
## File:menu.py
## Database : Paris Olympic Games 2024
## Description: fonctions menu of the algorithm 
## Date DDMMYYYY : 13/02/2025
## Version : 1
############################################ 

def print_menu(option) :
  list = [range(1,len(option))]+["#"]
  k=0
  choice=0
  for i in range(len(option)-1) :
    print(f"{i+1}. {option[i]}")
  while choice not in list and k<15:
    choice = input("Please select an option, (if you want to quit, please press hash) :")
    k+=1
    if choice not in list :
      print("That is not an option.")
  if k==15 :
    print("Too many errors")
    choice = "#"
  return(choice)
