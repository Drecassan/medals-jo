# Analysis of a database about Medals in the 2024 Olympic games 

## Projet Objective 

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
• __scripts__ : repertory of the functions :     
  - *analyse_data*, analysis functions  
    • `athlete.py` : functions of the node Athlete  
    • `country.py` : functions of the node Country  
    • `podium.py` : function podium  

  - *interface*, interface functions :      
    • `app.py` : main function  
    • `menu.py`: create menus  
    • `welcom` : welcom message  

  - *manipulation_data*, manipulation functions :  
    • `search.py` : search into the database   
    • `clean.py`: clean the database  
    • `count.py`: count the rows of a subset  
    
  - `main.py`, main script   

• __tests__ :  repertory of the function tests :  
  - *test_analyse_data*, analysis functions  
    • `test_athlete.py` : functions of the node Athlete  
    • `test_country.py` : functions of the node Country  
    • `test_podium.py` : function podium  

  - *test_interface*, interface functions :      
    • `test_app.py` : main function  
    • `test_menu.py`: create menus  
    • `test_welcome` : welcom message  

  - *test_manipulation_data*, manipulation functions :  
    • `test_search.py` : search into the database   
    • `test_load.py`: clean the database  
    • `test_count.py`: count the rows of a subset   
 - `tests.py`  

• `Rapport.odt`, report of the project  

• `.gitignore`

• `Requirements.txt` Fichire .txt où est inscrit toutes les différentes librairies externes utilisées pour ce projet.


## Configuration et utilisation
Avant d’utiliser notre programme, assurez-vous d’avoir la configuration suivante :
- **Exigences **
Python 3.x 🐍: Téléchargez et installez à partir de Python.org.

-** Installation**
1. Clonez le dépôt Git sur votre machine locale :
`https://gitlab-mi.univ-reims.fr/arvo0004/managlent-proj-digit.git`
2. Naviguez jusqu’au répertoire cloné :
`cd managlent-proj-digit`
3. Installer ou mettre à jour pip :
`python -m pip install --upgrade pip`
4. Installez les dépendances requises à l’aide de pip :
`pip install -r requirements.txt` 
## Usage
### Operation
Our algorithm is organised like a decision tree. At each step, the user must choose from several options to determine the perfect analysis they want. 
They can quit the programm at any time and do as much analysis as they want.

### Demonstration
You can run the demo to have an example of our algorithm. 

## Authors
This project is a part of the "Management de projet digital" course of the SEP master at URCA, class of 2024-2025 and was carried out by :

- ALLAWAN Oumar
- ARVOIS Matthis
- GRILO Cassandre
- OUSALEM Nathan
