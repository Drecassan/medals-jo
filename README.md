# Analysis of a database about Medals in the 2024 Olympic games

## Project Objective 

The goal of this project is to make database analyses accessible to anyone who wants to extract information about the 2024 Olympic Games. Our goal is to simplify the interpretation of results so that they are understandable by everyone, regardless of their level of data science.


## Dataset
### Data Source
The dataset we used in this project is extracted from this link :
https://www.data.gouv.fr/fr/datasets/paris-2024-resultats-des-medailles-pour-chaque-discipline-olympique/

It lists all the medals earned during the Olympic games 

### Description
The dataset contains 11 variables and 1045 observations. 
* Medal_type : Gold / Silver / Bronze
* Medal_code : Respectively 1 / 2 / 3
* Medal_date : Date of the event
* Name : First name and LAST NAME of the athlete
* Gender : M for Men and W for Women
* Discipline : Event discipline in which the athlete won their medal
* Code_Discipline : 3 letters 
* Event : category in wich the athlete won their medal
* url_event : url of the event
* Country : Country the athlete represents
* Country_code : 3 letters representing the country

All the categories and values are in english in this data base. 


## Repository Structure 
The repository is organized as follows : 
• __data__ : contains the dataset   

• __scripts__ : repertory of the functions :     
  - *analyse_data*, analysis functions  
    • `athlete.py` : functions of the node Athlete  
    • `country.py` : functions of the node Country  
    • `general_statistics.py` : functions of the node General Statistics
    • `podium.py` : makes several podiums  

  - *interface*, interface functions :      
    • `app.py` : main function  
    • `menu.py`: creates menus  
    • `welcome.py` : welcome message

  - *manipulation_data*, manipulation functions :  
    • `constants.py` : file with all the constants used   
    • `count.py`: counts the rows of a subset  
    • `load.py`: loads and cleans the database   
    • `search.py` : searches into the database    
    
  - `main.py`, main script   

• __tests__ :  repertory of the function tests :  
  - *test_analyse_data* :  
    • `test_athlete.py`   
    • `test_country.py`  
    • `test_general_statistics.py`  
    • `test_podium.py` 

  - *test_interface* :       
    • `test_menu.py`     

  - *test_manipulation_data* :  
    • `test_count.py`  
    • `test_search.py`         


• `.gitignore`

• `requirements.txt`


## Setup and Usage
Before using our program, make sure you have the following setup:

### Requirements

Python 3.x : Download and install it from Python.org.

### Installation

Clone the Git repository to your local machine:  
`https://gitlab-mi.univ-reims.fr/arvo0004/managlent-proj-digit.git`

Navigate to the cloned directory in your terminal:  
```cd managlent-proj-digit```

Install or upgrade pip:  
```python -m pip install --upgrade pip```

Install the required dependencies using pip:  
```pip install -r requirements.txt```

### Usage
Run this line of code  to launch the application :  
```python ./scripts/main.py```

### Operation
Our algorithm is organised like a decision tree. At each step, the user must choose from several options to determine the perfect analysis they want. 
They can quit the programm at any time and do as much analysis as they want.

## Authors
This project is a part of the "Management de projet digital" course of the SEP master at URCA, class of 2024-2025 and was carried out by :

- ALLAWAN Oumar
- ARVOIS Matthis
- GRILO Cassandre
- OUSALEM Nathan

## Project Closing Note
This project, carried out during the first year of our master’s program, was our first experience with the agile method and taught us how to structure a Git repository. 

As with any learning process, there were mistakes — such as the absence of branches and some unnecessary or irrelevant commits — which deserve some indulgence.  

Despite these imperfections, the work remains functional, clean, and of good quality, and it clearly sets the stage for future projects to be handled with greater mastery.
